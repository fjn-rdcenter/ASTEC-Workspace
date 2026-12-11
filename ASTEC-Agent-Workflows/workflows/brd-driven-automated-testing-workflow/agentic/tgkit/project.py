"""Chế độ project (nhiều spec). Chép logic từ legacy/src/testgen/project.py.

<run>/                              run cấp project
  manifest.json                     mode=project, danh sách spec, depends_on
  context/shared.md                 context dùng chung (kể cả context_files của project)
  specs/<ID>/                       run của từng spec (giống run một spec, ID có mã spec)
  work/in|out|accepted/consolidation.json
  consolidation.json, bundle.json   kết quả gộp

`tgkit next` cấp project: gom task của mọi spec chưa xong (tổng ≤ max_parallel) → khi mọi spec xong:
spec-consolidator (nếu ≥ 2 spec) → gộp bằng code → await_approval. Spec lỗi không chặn spec khác.

project.yaml (đường dẫn tương đối tính từ thư mục chứa file):

    name: booking-portal
    context_files: [../../../ASTEC-Context/projects/<project>/overview.md]   # tùy chọn
    specs:
      - id: LOGIN                  # chữ HOA/số, bắt đầu bằng chữ, 2-16 ký tự
        files: [specs/login.md]
      - id: BOOKING
        files: [specs/booking.docx, specs/booking_wireframe.png]
        depends_on: [LOGIN]        # tùy chọn: gợi ý cho spec-consolidator
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from .config import Config
from .run import Run, _write_if_changed, build_shared_context, prepare
from .schemas import (
    AnalysisResult, ConsolidationResult, CoverageGap, CoverageReport, CoverageStats, GapKind,
    RolePermission, RunBundle, Severity,
)

SPEC_ID = re.compile(r"^[A-Z][A-Z0-9]{1,15}$")
ALLOWED_CROSS = {GapKind.cross_spec_flow, GapKind.cross_spec_conflict, GapKind.cross_spec_duplicate}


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
        return cls(name=str(data.get("name") or path.stem), specs=specs, context_files=ctx)


def is_project_file(path: Path) -> bool:
    return Path(path).suffix.lower() in {".yaml", ".yml"}


def prepare_project(project_file: Path, run_dir: Path, cfg: Config) -> dict[str, Any]:
    proj = Project.load(project_file)
    run = Run(run_dir)
    run.dir.mkdir(parents=True, exist_ok=True)
    _write_if_changed(run.shared, build_shared_context(cfg, proj.context_files))
    specs = []
    for s in proj.specs:
        info = prepare(s.files, run.dir / "specs" / s.id, cfg, spec_id=s.id, context_files=proj.context_files)
        specs.append({"id": s.id, "paragraphs": info["paragraphs"], "images": len(info["images"])})
    m = run.manifest()
    m.set(mode="project", project=proj.name, project_file=str(Path(project_file).resolve()),
          specs=[{"id": s.id, "files": [str(f) for f in s.files], "depends_on": s.depends_on} for s in proj.specs],
          status=m.data.get("status") if m.data.get("status") not in ("new", None) else "prepared")
    return {"run_dir": str(run.dir), "project": proj.name, "specs": specs}


def is_project_run(run: Run) -> bool:
    return run.manifest().data.get("mode") == "project" if (run.dir / "manifest.json").exists() else False


# ---------------- gộp kết quả (code) ----------------

def merge(bundles: dict[str, RunBundle]) -> RunBundle:
    """Gộp bundle các spec thành bundle cấp project. ID đã có mã spec nên không trùng."""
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
        paragraph_ids=pids, specs=specs,
    )


def merge_roles(bundles: dict[str, RunBundle]) -> tuple[list[RolePermission], list[CoverageGap]]:
    """Gộp ma trận vai trò theo tên; báo hành động vừa được phép (spec A) vừa bị cấm (spec B)."""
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


def consolidation_data(bundles: dict[str, RunBundle], depends_on: dict[str, list[str]]) -> dict[str, Any]:
    specs = []
    for sid, b in bundles.items():
        tc_count: dict[str, int] = {}
        for tc in b.all_test_cases():
            tc_count[tc.req_ids[0]] = tc_count.get(tc.req_ids[0], 0) + 1
        specs.append({
            "spec_id": sid,
            "role_matrix": [rp.model_dump(mode="json") for rp in b.analysis.role_matrix],
            "requirements": [
                {"id": r.id, "module": r.module, "type": r.type.value, "title": r.title,
                 "description": r.description, "actors": r.actors,
                 "business_rules": [c.text for c in r.business_rules],
                 "acceptance_criteria": [c.text for c in r.acceptance_criteria],
                 "source_refs": r.source_refs, "test_cases": tc_count.get(r.id, 0)}
                for r in b.analysis.requirements
            ],
        })
    return {"specs": specs, "depends_on": depends_on}


def normalize_consolidation(c: ConsolidationResult, data: dict[str, Any]) -> ConsolidationResult:
    """Chỉ giữ liên kết giữa HAI spec khác nhau, bỏ trùng; gap: lọc req_ids, ép kind, đánh ID."""
    owner = {r["id"]: s["spec_id"] for s in data.get("specs", []) for r in s["requirements"]}
    links, seen = [], set()
    for ln in c.cross_links:
        a, b = ln.req_id, ln.related_req_id
        if a in owner and b in owner and owner[a] != owner[b] and (a, b) not in seen:
            seen.add((a, b))
            links.append(ln)
    for i, g in enumerate(c.gaps, 1):
        g.req_ids = [x for x in g.req_ids if x in owner]
        if g.kind not in ALLOWED_CROSS:
            g.kind = GapKind.cross_spec_flow
        g.id = f"GAP-X{i:03d}"
    c.cross_links = links
    return c


def apply_consolidation(bundle: RunBundle, cons: ConsolidationResult) -> None:
    by_id = {r.id: r for r in bundle.analysis.requirements}
    for ln in cons.cross_links:
        for a, b in ((ln.req_id, ln.related_req_id), (ln.related_req_id, ln.req_id)):
            if a in by_id and b in by_id and b not in by_id[a].related_req_ids:
                by_id[a].related_req_ids.append(b)
    bundle.coverage.gaps += cons.gaps
