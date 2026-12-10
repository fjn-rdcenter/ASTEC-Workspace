"""Orchestrator đa spec (code, không phải LLM).

    project.yaml ─► chạy pipeline từng spec song song (mỗi spec một thư mục specs/<ID>/)
                 ─► gộp kết quả (code) + Consolidation Agent (LLM, một lần)
                 ─► bundle.json + testcases.xlsx cấp project ─► duyệt như một run thường

Một spec lỗi không làm dừng spec khác; project được đánh dấu "partial" và cổng duyệt sẽ chặn
cho đến khi chạy lại thành công (chạy lại cùng --out: spec đã xong được bỏ qua nhờ manifest).

Định dạng project.yaml (đường dẫn tương đối tính từ thư mục chứa file):

    name: booking-portal
    spec_concurrency: 2            # tùy chọn, mặc định lấy từ config.yaml
    context_files:                 # tùy chọn: context dự án (tổng quan hệ thống, vai trò chung...)
      - ../../../ASTEC-Context/projects/<project>/overview.md
    specs:
      - id: LOGIN                  # chữ HOA/số, 2-16 ký tự; được gắn vào mọi ID của spec này
        files: [specs/login.md]
      - id: BOOKING
        files: [specs/booking.docx, specs/booking_wireframe.png]
        depends_on: [LOGIN]        # tùy chọn: gợi ý cho Consolidation Agent
"""
from __future__ import annotations

import json
import logging
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field, replace
from pathlib import Path

import yaml

from . import pipeline
from .agents import consolidator
from .config import Config
from .llm import LLM, UsageLog, build_shared_system
from .manifest import Manifest, fingerprint
from .schemas import (
    AnalysisResult, ConsolidationResult, CoverageGap, CoverageReport, CoverageStats, GapKind,
    RolePermission, RunBundle, Severity, SpecInfo,
)

log = logging.getLogger("testgen")

SPEC_ID = re.compile(r"^[A-Z][A-Z0-9]{1,15}$")


@dataclass
class ProjectSpec:
    id: str
    files: list[Path]
    depends_on: list[str] = field(default_factory=list)


@dataclass
class Project:
    name: str
    specs: list[ProjectSpec]
    context_files: list[Path] = field(default_factory=list)
    spec_concurrency: int | None = None

    @classmethod
    def load(cls, path: Path) -> "Project":
        path = Path(path).resolve()
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        base = path.parent

        def resolve(p: str) -> Path:
            q = Path(p)
            return q if q.is_absolute() else (base / q).resolve()

        errors: list[str] = []
        specs: list[ProjectSpec] = []
        for i, s in enumerate(data.get("specs") or [], 1):
            sid = str(s.get("id", "")).strip()
            if not SPEC_ID.match(sid):
                errors.append(f"specs[{i}].id {sid!r} không hợp lệ (chữ HOA/số, bắt đầu bằng chữ, 2-16 ký tự)")
            files = [resolve(f) for f in (s.get("files") or [])]
            if not files:
                errors.append(f"spec {sid}: thiếu files")
            errors += [f"spec {sid}: không thấy file {f}" for f in files if not f.exists()]
            specs.append(ProjectSpec(id=sid, files=files, depends_on=list(s.get("depends_on") or [])))
        ids = [s.id for s in specs]
        if not specs:
            errors.append("project.yaml chưa khai báo spec nào")
        errors += [f"spec id {x} bị trùng" for x in sorted({x for x in ids if ids.count(x) > 1})]
        for s in specs:
            errors += [f"spec {s.id}: depends_on {d} không tồn tại" for d in s.depends_on if d not in ids]
        ctx = [resolve(f) for f in (data.get("context_files") or [])]
        errors += [f"không thấy context file {f}" for f in ctx if not f.exists()]
        if errors:
            raise ValueError(f"{path.name} không hợp lệ:\n" + "\n".join(f"  - {e}" for e in errors))
        return cls(name=str(data.get("name") or path.stem), specs=specs, context_files=ctx,
                   spec_concurrency=data.get("spec_concurrency"))

    def context_text(self) -> str:
        return "\n\n".join(
            f"<file name=\"{p.name}\">\n{p.read_text(encoding='utf-8').strip()}\n</file>" for p in self.context_files
        )


def run_project(project_file: Path, out: Path, cfg: Config) -> RunBundle:
    proj = Project.load(project_file)
    pcfg = replace(cfg, project_context=proj.context_text())
    out.mkdir(parents=True, exist_ok=True)
    m = Manifest(out)
    m.set(status="running", project=proj.name, project_file=str(Path(project_file).resolve()), error="")
    workers = proj.spec_concurrency or cfg.spec_concurrency
    log.info("Project %s: %d spec, chạy song song %d spec, tối đa %d lời gọi LLM đồng thời",
             proj.name, len(proj.specs), workers, cfg.max_parallel_calls)

    def one(s: ProjectSpec) -> RunBundle:
        return pipeline.run(s.files, out / "specs" / s.id, pcfg, spec_id=s.id, do_export=False)

    results: dict[str, RunBundle] = {}
    failed: list[SpecInfo] = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futures = {s.id: (s, pool.submit(one, s)) for s in proj.specs}
        for sid, (s, fut) in futures.items():
            try:
                results[sid] = fut.result()
            except Exception as e:  # một spec lỗi không làm dừng các spec khác
                log.error("[%s] Lỗi: %s", sid, e)
                failed.append(SpecInfo(spec_id=sid, sources=[str(f) for f in s.files], status="failed",
                                       error=f"{type(e).__name__}: {e}"))
    m.set(specs={s.id: ("done" if s.id in results else "failed") for s in proj.specs})
    if not results:
        m.set(status="failed", error="Không spec nào chạy thành công")
        raise RuntimeError("Không spec nào chạy thành công; xem log từng spec trong " + str(out / "specs"))

    ordered = {s.id: results[s.id] for s in proj.specs if s.id in results}
    bundle = merge(ordered, failed)

    # ---- Consolidation Agent (chỉ có ý nghĩa khi có từ 2 spec) ----
    p_cs = out / "consolidation.json"
    if len(ordered) >= 2:
        depends = {s.id: s.depends_on for s in proj.specs if s.depends_on}
        h = fingerprint(build_shared_system(pcfg), pcfg.model, consolidator.INSTRUCTIONS,
                        pcfg.effort.get("consolidator"), json.dumps(depends, sort_keys=True),
                        *[(out / "specs" / sid / "bundle.json") for sid in ordered])
        reason = m.skip_reason("consolidation", h, p_cs)
        if reason is None:
            log.info("Bỏ qua consolidation (đầu vào không đổi)")
            cons = ConsolidationResult.model_validate_json(p_cs.read_text(encoding="utf-8"))
        else:
            log.info("Consolidation Agent: đối chiếu %d spec (%s)...", len(ordered), reason)
            llm = LLM(cfg=pcfg, spec=None, usage_log=UsageLog(out / "usage.jsonl"))
            links, gaps = consolidator.consolidate(llm, ordered, depends)
            cons = ConsolidationResult(cross_links=links, gaps=gaps)
            p_cs.write_text(cons.model_dump_json(indent=2), encoding="utf-8")
            m.step_done("consolidation", h, p_cs)
        apply_consolidation(bundle, cons)
        log.info("  %d liên kết chéo, %d gap giữa các spec", len(cons.cross_links), len(cons.gaps))

    (out / "bundle.json").write_text(bundle.model_dump_json(indent=2), encoding="utf-8")
    pipeline.export(out)
    status = "partial" if failed else "done"
    Manifest(out).set(status=status, error="; ".join(f"{f.spec_id}: {f.error}" for f in failed))
    if failed:
        log.warning("Project chưa hoàn tất: %d spec lỗi (%s). Chạy lại cùng --out để thử lại.",
                    len(failed), ", ".join(f.spec_id for f in failed))
    return bundle


def merge(bundles: dict[str, RunBundle], failed: list[SpecInfo] | None = None) -> RunBundle:
    """Gộp kết quả các spec thành một bundle cấp project. ID đã có mã spec nên không trùng."""
    reqs, questions, designs, findings, pids, specs = [], [], [], [], [], []
    stats = CoverageStats()
    gaps: list[CoverageGap] = []
    for b in bundles.values():
        reqs += b.analysis.requirements
        questions += b.analysis.open_questions
        designs += b.designs
        findings += b.findings
        pids += b.paragraph_ids
        specs += b.specs
        gaps += b.coverage.gaps
        for k in CoverageStats.model_fields:
            setattr(stats, k, getattr(stats, k) + getattr(b.coverage.stats, k))
    roles, role_gaps = merge_roles(bundles)
    return RunBundle(
        analysis=AnalysisResult(requirements=reqs, role_matrix=roles, open_questions=questions),
        designs=designs, findings=findings, coverage=CoverageReport(stats=stats, gaps=gaps + role_gaps),
        paragraph_ids=pids, specs=specs + list(failed or []),
    )


def merge_roles(bundles: dict[str, RunBundle]) -> tuple[list[RolePermission], list[CoverageGap]]:
    """Gộp ma trận vai trò theo tên vai trò; báo hành động vừa được phép (spec A) vừa bị cấm (spec B)."""
    merged: dict[str, RolePermission] = {}
    allowed_in: dict[tuple[str, str], set[str]] = {}
    denied_in: dict[tuple[str, str], set[str]] = {}
    for sid, b in bundles.items():
        for rp in b.analysis.role_matrix:
            key = rp.role.strip().lower()
            cur = merged.setdefault(key, RolePermission(role=rp.role.strip(), allowed_actions=[], denied_actions=[]))
            for act in rp.allowed_actions:
                if act not in cur.allowed_actions:
                    cur.allowed_actions.append(act)
                allowed_in.setdefault((key, act.strip().lower()), set()).add(sid)
            for act in rp.denied_actions:
                if act not in cur.denied_actions:
                    cur.denied_actions.append(act)
                denied_in.setdefault((key, act.strip().lower()), set()).add(sid)
    gaps = []
    for (role, act), a_specs in allowed_in.items():
        d_specs = denied_in.get((role, act), set())
        if d_specs:
            gaps.append(CoverageGap(
                id=f"GAP-ROLE-{len(gaps) + 1:03d}", kind=GapKind.role_conflict, severity=Severity.major,
                req_ids=[], detail=f"Vai trò '{merged[role].role}', hành động '{act}': được phép ở "
                                   f"{', '.join(sorted(a_specs))} nhưng bị cấm ở {', '.join(sorted(d_specs))}",
                suggestion="Xác nhận với BA quy định đúng, sửa test case phân quyền tương ứng", source_refs=[],
            ))
    return list(merged.values()), gaps


def apply_consolidation(bundle: RunBundle, cons: ConsolidationResult) -> None:
    by_id = {r.id: r for r in bundle.analysis.requirements}
    for ln in cons.cross_links:
        for a, b in ((ln.req_id, ln.related_req_id), (ln.related_req_id, ln.req_id)):
            if a in by_id and b in by_id and b not in by_id[a].related_req_ids:
                by_id[a].related_req_ids.append(b)
    bundle.coverage.gaps += cons.gaps
