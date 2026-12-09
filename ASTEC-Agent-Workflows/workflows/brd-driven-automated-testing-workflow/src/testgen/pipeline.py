"""Điều phối 4 bước. Mỗi bước lưu JSON vào thư mục run; chạy lại sẽ bỏ qua bước đã có file
(tiết kiệm chi phí khi chỉ sửa bước sau). Xóa file của bước nào để chạy lại bước đó."""
from __future__ import annotations

import json
import logging
from pathlib import Path

from pydantic import BaseModel, TypeAdapter

from . import checks
from .agents import analyzer, designer, exporter, reviewer
from .config import Config
from .llm import LLM, UsageLog
from .preprocess import load_spec
from .schemas import AnalysisResult, DesignResult, Finding, RunBundle, Severity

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


def run(spec_paths: list[Path], run_dir: Path, cfg: Config) -> RunBundle:
    run_dir.mkdir(parents=True, exist_ok=True)
    spec = load_spec(spec_paths)
    (run_dir / "spec_tagged.md").write_text(spec.text, encoding="utf-8")
    llm = LLM(cfg=cfg, spec=spec, usage_log=UsageLog(run_dir / "usage.jsonl"))

    # ---- Agent 1 ----
    p = run_dir / "analysis.json"
    if p.exists():
        analysis = AnalysisResult.model_validate_json(p.read_text(encoding="utf-8"))
        log.info("Bỏ qua Agent 1 (đã có analysis.json)")
    else:
        log.info("Agent 1: phân tích yêu cầu...")
        analysis = analyzer.run(llm)
        _save(p, analysis)
    log.info("  %d requirement, %d câu hỏi mở", len(analysis.requirements), len(analysis.open_questions))

    # ---- Agent 2 ----
    p = run_dir / "designs_round0.json"
    if p.exists():
        designs = _designs_adapter.validate_json(p.read_text(encoding="utf-8"))
        log.info("Bỏ qua Agent 2 (đã có designs_round0.json)")
    else:
        log.info("Agent 2: thiết kế test cho %d requirement...", len(analysis.requirements))
        designs = designer.design_many(llm, analysis.requirements, analysis)
        _save(p, designs)

    # ---- Agent 3 + vòng làm lại ----
    req_module = {r.id: r.module for r in analysis.requirements}
    llm_findings: list[Finding] = []
    reviewed_modules: set[str] | None = None  # None = rà tất cả
    for rnd in range(cfg.max_review_rounds + 1):
        auto = checks.run_checks(analysis, designs, spec.paragraph_ids)
        only = None if reviewed_modules is None else {
            r.id for r in analysis.requirements if r.module in reviewed_modules
        }
        log.info("Agent 3: rà soát vòng %d (%s)...", rnd, "tất cả" if only is None else f"{len(only)} requirement")
        new = reviewer.review(llm, analysis, designs, auto, only)
        # Giữ finding cũ của module không rà lại
        keep = [f for f in llm_findings if only is not None and f.req_id not in only]
        llm_findings = keep + new
        findings = checks.number_findings(auto + llm_findings)
        _save(run_dir / f"review_round{rnd}.json", findings)

        major_reqs = sorted({f.req_id for f in findings if f.severity == Severity.major and f.req_id in req_module})
        log.info("  %d finding (%d requirement có lỗi major)", len(findings), len(major_reqs))
        if not major_reqs or rnd == cfg.max_review_rounds:
            break

        log.info("Agent 2: làm lại %d requirement...", len(major_reqs))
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

    bundle = RunBundle(analysis=analysis, designs=designs, findings=findings)
    _save(run_dir / "bundle.json", bundle)

    # ---- Agent 4 ----
    export(run_dir)
    return bundle


def export(run_dir: Path) -> None:
    bundle = RunBundle.model_validate_json((run_dir / "bundle.json").read_text(encoding="utf-8"))
    x = exporter.export_excel(bundle, run_dir / "testcases.xlsx")
    m = exporter.export_markdown_checklist(bundle, run_dir / "checklist.md")
    log.info("Đã xuất: %s, %s", x, m)
    summarize_usage(run_dir)


def summarize_usage(run_dir: Path) -> None:
    p = run_dir / "usage.jsonl"
    if not p.exists():
        return
    rows = [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    tot = {k: sum(r.get(k) or 0 for r in rows) for k in ("input", "output", "cache_write", "cache_read")}
    log.info("Usage: %d lời gọi | input %s | output %s | cache_write %s | cache_read %s",
             len(rows), tot["input"], tot["output"], tot["cache_write"], tot["cache_read"])
