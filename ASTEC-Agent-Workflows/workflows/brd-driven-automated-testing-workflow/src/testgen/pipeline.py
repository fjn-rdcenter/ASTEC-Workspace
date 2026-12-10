"""Pipeline Phase 1 cho MỘT spec (một bộ tài liệu).

    Analyzer -> Designer (song song) ⇄ Reviewer -> Coverage -> bundle.json -> Excel/checklist

Mỗi bước lưu JSON vào thư mục run và ghi hash đầu vào vào manifest.json. Chạy lại cùng thư mục:
bước nào đã xong và đầu vào không đổi thì bỏ qua; sửa spec/rules/prompt thì bước đó và các bước
sau tự chạy lại. Muốn ép chạy lại một bước thì xóa file JSON của bước đó.
"""
from __future__ import annotations

import json
import logging
import shutil
from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, TypeAdapter

from . import checks
from .agents import analyzer, coverage, designer, exporter, reviewer
from .config import Config
from .llm import LLM, UsageLog, build_shared_system
from .manifest import Manifest, fingerprint
from .preprocess import load_spec
from .schemas import (
    AnalysisResult, CoverageReport, DesignResult, Finding, RunBundle, Severity, SpecInfo,
)

log = logging.getLogger("testgen")

_designs_adapter = TypeAdapter(list[DesignResult])
_findings_adapter = TypeAdapter(list[Finding])


def _save(path: Path, obj) -> None:
    if isinstance(obj, BaseModel):
        text = obj.model_dump_json(indent=2)
    elif isinstance(obj, list) and obj and isinstance(obj[0], DesignResult):
        text = _designs_adapter.dump_json(obj, indent=2).decode()
    else:
        text = _findings_adapter.dump_json(obj, indent=2).decode()
    path.write_text(text, encoding="utf-8")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def run(spec_paths: list[Path], run_dir: Path, cfg: Config, spec_id: str = "",
        do_export: bool = True) -> RunBundle:
    """spec_id: mã spec khi chạy trong project; được thêm vào mọi ID để không trùng giữa các spec."""
    run_dir.mkdir(parents=True, exist_ok=True)
    m = Manifest(run_dir)
    m.set(status="running", spec_id=spec_id, sources=[str(p) for p in spec_paths], error="")
    try:
        bundle = _run(spec_paths, run_dir, cfg, spec_id, m)
    except Exception as e:
        m.set(status="failed", error=f"{type(e).__name__}: {e}")
        raise
    if do_export:
        export(run_dir)
    Manifest(run_dir).set(status="done")  # đọc lại: export() vừa ghi manifest
    return bundle


def _run(spec_paths: list[Path], run_dir: Path, cfg: Config, spec_id: str, m: Manifest) -> RunBundle:
    spec = load_spec(spec_paths, id_prefix=spec_id)
    (run_dir / "spec_tagged.md").write_text(spec.text, encoding="utf-8")
    llm = LLM(cfg=cfg, spec=spec, usage_log=UsageLog(run_dir / "usage.jsonl"))
    tag = f"[{spec_id}] " if spec_id else ""
    # Phần chung của mọi bước: context dùng chung (rules, glossary, project context) + model + spec
    base = fingerprint(build_shared_system(cfg), cfg.model, cfg.output_language, spec.text, spec_id)

    def skip(step: str, h: str, *outs: Path) -> bool:
        reason = m.skip_reason(step, h, *outs)
        if reason is None:
            log.info("%sBỏ qua %s (đã có kết quả, đầu vào không đổi)", tag, step)
            return True
        log.info("%sChạy %s (%s)", tag, step, reason)
        return False

    # ---- Agent 1: Requirement Analysis ----
    p_an = run_dir / "analysis.json"
    h_an = fingerprint(base, analyzer.INSTRUCTIONS, cfg.effort.get("analyzer"))
    if skip("analysis", h_an, p_an):
        analysis = AnalysisResult.model_validate_json(_read(p_an))
    else:
        analysis = analyzer.run(llm, spec_id)
        _save(p_an, analysis)
        m.step_done("analysis", h_an, p_an)
    log.info("%s  %d requirement, %d câu hỏi mở", tag, len(analysis.requirements), len(analysis.open_questions))

    # ---- Agent 2: Test Design ----
    p_d0 = run_dir / "designs_round0.json"
    h_d0 = fingerprint(base, _read(p_an), designer.INSTRUCTIONS,
                       designer._load_examples(cfg.testcases_dir), cfg.effort.get("designer"))
    if skip("design", h_d0, p_d0):
        designs = _designs_adapter.validate_json(_read(p_d0))
    else:
        log.info("%sAgent 2: thiết kế test cho %d requirement...", tag, len(analysis.requirements))
        designs = designer.design_many(llm, analysis.requirements, analysis)
        _save(p_d0, designs)
        m.step_done("design", h_d0, p_d0)

    # ---- Agent 3: Review + vòng làm lại ----
    p_df, p_fd = run_dir / "designs_final.json", run_dir / "findings.json"
    h_rv = fingerprint(h_d0, _read(p_d0), reviewer.INSTRUCTIONS, cfg.max_review_rounds,
                       cfg.effort.get("reviewer"))
    if skip("review", h_rv, p_df, p_fd):
        designs = _designs_adapter.validate_json(_read(p_df))
        findings = _findings_adapter.validate_json(_read(p_fd))
    else:
        designs, findings = _review_loop(llm, analysis, designs, spec.paragraph_ids, run_dir, cfg, spec_id, tag)
        _save(p_df, designs)
        p_fd.write_text(_findings_adapter.dump_json(findings, indent=2).decode(), encoding="utf-8")
        m.step_done("review", h_rv, p_df, p_fd)

    # ---- Coverage Agent ----
    p_cv = run_dir / "coverage.json"
    h_cv = fingerprint(h_rv, _read(p_df), coverage.INSTRUCTIONS, cfg.effort.get("coverage"))
    if skip("coverage", h_cv, p_cv):
        cov = CoverageReport.model_validate_json(_read(p_cv))
    else:
        cov = checks.compute_coverage(analysis, [tc for d in designs for tc in d.test_cases], spec.paragraph_ids)
        log.info("%sCoverage Agent: tìm scenario còn thiếu...", tag)
        cov.gaps += coverage.find_gaps(llm, analysis, designs, cov.gaps, spec_id)
        _save(p_cv, cov)
        m.step_done("coverage", h_cv, p_cv)
    s = cov.stats
    log.info("%s  Coverage: %d/%d BR/AC được phủ, %d gap (%d major)", tag, s.criteria_covered, s.criteria,
             len(cov.gaps), sum(1 for g in cov.gaps if g.severity == Severity.major))

    bundle = RunBundle(
        analysis=analysis, designs=designs, findings=findings, coverage=cov,
        paragraph_ids=spec.paragraph_ids,
        specs=[SpecInfo(spec_id=spec_id, sources=spec.sources, status="done",
                        req_ids=[r.id for r in analysis.requirements])],
    )
    _save(run_dir / "bundle.json", bundle)
    return bundle


def _review_loop(llm, analysis, designs, paragraph_ids, run_dir, cfg, spec_id, tag):
    req_module = {r.id: r.module for r in analysis.requirements}
    llm_findings: list[Finding] = []
    reviewed_modules: set[str] | None = None  # None = rà tất cả
    for rnd in range(cfg.max_review_rounds + 1):
        auto = checks.run_checks(analysis, designs, paragraph_ids)
        only = None if reviewed_modules is None else {
            r.id for r in analysis.requirements if r.module in reviewed_modules
        }
        log.info("%sAgent 3: rà soát vòng %d (%s)...", tag, rnd,
                 "tất cả" if only is None else f"{len(only)} requirement")
        new = reviewer.review(llm, analysis, designs, auto, only)
        # Giữ finding cũ của module không rà lại
        keep = [f for f in llm_findings if only is not None and f.req_id not in only]
        llm_findings = keep + new
        findings = checks.number_findings(auto + llm_findings, spec_id)
        _save(run_dir / f"review_round{rnd}.json", findings)

        major_reqs = sorted({f.req_id for f in findings if f.severity == Severity.major and f.req_id in req_module})
        log.info("%s  %d finding (%d requirement có lỗi major)", tag, len(findings), len(major_reqs))
        if not major_reqs or rnd == cfg.max_review_rounds:
            break

        log.info("%sAgent 2: làm lại %d requirement...", tag, len(major_reqs))
        by_req = {d.req_id: d for d in designs}
        fb: dict[str, list[Finding]] = {}
        for f in findings:
            fb.setdefault(f.req_id, []).append(f)
        reqs = [r for r in analysis.requirements if r.id in major_reqs]
        redone = designer.design_many(llm, reqs, analysis, by_req, fb)
        for d in redone:
            by_req[d.req_id] = d
        designs = [by_req[r.id] for r in analysis.requirements if r.id in by_req]
        _save(run_dir / f"designs_round{rnd + 1}.json", designs)
        reviewed_modules = {req_module[r] for r in major_reqs}
    return designs, findings


def export(run_dir: Path) -> None:
    """Xuất Excel + checklist từ bundle.json. Nếu đã import kết quả duyệt, Excel được điền sẵn
    trạng thái duyệt/câu trả lời/quyết định gap để QA làm tiếp vòng sau."""
    from . import review

    bundle, state = review.working_for_export(run_dir)
    xlsx = run_dir / "testcases.xlsx"
    m = Manifest(run_dir)
    # QA có thể đang sửa file Excel trong thư mục run: không ghi đè mất phần đã sửa chưa import
    last = m.data.get("exported_mtime")
    if xlsx.exists() and last is not None and xlsx.stat().st_mtime > last + 1:
        backup = xlsx.with_name(f"testcases.{datetime.now():%Y%m%d-%H%M%S}.bak.xlsx")
        shutil.copy2(xlsx, backup)
        log.warning("testcases.xlsx đã bị sửa sau lần xuất trước; đã sao lưu sang %s", backup.name)
    try:
        exporter.export_excel(bundle, xlsx, state)
    except PermissionError as e:
        raise RuntimeError(f"Không ghi được {xlsx}: hãy đóng file trong Excel rồi chạy lại") from e
    md = exporter.export_markdown_checklist(bundle, run_dir / "checklist.md")
    m.set(exported_mtime=xlsx.stat().st_mtime)
    log.info("Đã xuất: %s, %s", xlsx, md)
    summarize_usage(run_dir)


def summarize_usage(run_dir: Path) -> None:
    rows = []
    for p in sorted(run_dir.rglob("usage.jsonl")):
        rows += [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not rows:
        return
    tot = {k: sum(r.get(k) or 0 for r in rows) for k in ("input", "output", "cache_write", "cache_read", "cost_usd")}
    log.info("Usage: %d lời gọi | input %s | output %s | cache_write %s | cache_read %s | cost_usd %.4f",
             len(rows), tot["input"], tot["output"], tot["cache_write"], tot["cache_read"], tot["cost_usd"])
