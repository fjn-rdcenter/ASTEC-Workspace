"""`tgkit next`: máy trạng thái của một spec (Phase 1).

    analysis -> design r0 -> review r0 ⇄ redesign r1.. (tối đa max_review_rounds) -> coverage -> bundle

Mỗi lần gọi, tgkit tính lại mọi bước code (nhanh, tất định) từ các output đã được chấp nhận, và
dừng ở việc đầu tiên cần subagent: trả `dispatch` với tối đa `max_parallel` task.

Không có hash riêng cho từng bước: input pack của mỗi task chứa mọi dữ liệu ảnh hưởng tới output
(kể cả hash của context/spec và của ví dụ mẫu). Hash task = hash(input pack, file chỉ dẫn agent).
Bất kỳ đầu vào nào đổi -> pack đổi -> task chạy lại -> các bước sau đổi theo.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pydantic import BaseModel, TypeAdapter

from . import checks, jsonschema
from .config import Config
from .ids import number_findings
from .manifest import fingerprint
from .run import Run, _write_if_changed
from .schemas import (
    AGENT_OUTPUT, AnalysisResult, CoverageResult, DesignResult, Finding, Requirement, ReviewResult,
    RunBundle, Severity, SpecInfo,
)

_designs = TypeAdapter(list[DesignResult])
_findings = TypeAdapter(list[Finding])


@dataclass
class TaskSpec:
    id: str
    agent: str                          # tên agent không có tiền tố, vd "test-designer"
    data: dict[str, Any]
    read: list[Path] = field(default_factory=list)
    extra_hash: str = ""                # hash của file được đọc ngoài pack (vd ví dụ mẫu)
    with_spec: bool = True              # False: không đọc toàn văn spec (spec-consolidator)


class _Stop(Exception):
    def __init__(self, result: dict[str, Any]):
        self.result = result


def safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]", "_", name)


def task_hash(pack_text: str, cfg: Config, agent: str) -> str:
    return fingerprint(pack_text, cfg.agent_file(agent))


class Planner:
    def __init__(self, run: Run, cfg: Config):
        self.run, self.cfg = run, cfg
        self.m = run.manifest()
        self.spec_id: str = self.m.data.get("spec_id", "")
        self.ctx = run.context_hash()

    # ---------- giao task ----------
    def need(self, step: str, tasks: list[TaskSpec], model: type[BaseModel]) -> dict[str, Any]:
        """Trả output đã chấp nhận của mọi task; nếu còn task chưa xong thì dừng với `dispatch`."""
        done: dict[str, Any] = {}
        pending: list[tuple[TaskSpec, int]] = []
        for t in tasks:
            pack_text = self._write_pack(t)
            h = task_hash(pack_text, self.cfg, t.agent)
            acc = self.run.accepted(t.id)
            if self.m.task_accepted(t.id, h) and acc.exists():
                done[t.id] = model.model_validate_json(acc.read_text(encoding="utf-8"))
                continue
            info = self.m.data["tasks"].get(t.id) or {}
            fails = info.get("failures", 0) if info.get("failed_hash") == h else 0
            if fails >= self.cfg.max_task_failures:
                raise _Stop({
                    "action": "error", "step": step, "task_id": t.id,
                    "message": f"Task {t.id} bị từ chối {fails} lần (tối đa {self.cfg.max_task_failures}). "
                               f"Lỗi gần nhất: {info.get('last_errors', [])[:5]}",
                })
            pending.append((t, fails))
        if pending:
            batch = pending[: max(1, self.cfg.max_parallel)]
            self.m.set(status="running", step=step)
            raise _Stop({
                "action": "dispatch", "step": step,
                "progress": {"done": len(tasks) - len(pending), "total": len(tasks)},
                "max_parallel": self.cfg.max_parallel,
                "tasks": [self._dispatch_entry(t, fails) for t, fails in batch],
            })
        return done

    def _write_pack(self, t: TaskSpec) -> str:
        schema_file, _ = AGENT_OUTPUT[t.agent]
        pack = {
            "task_id": t.id,
            "agent": f"testgen:{t.agent}",
            "run_dir": str(self.run.dir),
            "output": str(self.run.out(t.id)),
            "schema": str(self.cfg.schemas_dir / schema_file),
            "read": [str(self.run.shared), *([str(self.run.spec)] if t.with_spec else []), *[str(p) for p in t.read]],
            "spec_id": self.spec_id,
            "context_hash": self.ctx,
            "extra_hash": t.extra_hash,
            "data": t.data,
        }
        text = json.dumps(pack, ensure_ascii=False, indent=1)
        self.run.out(t.id).parent.mkdir(parents=True, exist_ok=True)
        p = self.run.pack(t.id)
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            stale = self.run.out(t.id)
            if stale.exists():
                stale.unlink()  # output cũ ứng với pack cũ: không được chấp nhận nhầm
        return text

    def _dispatch_entry(self, t: TaskSpec, fails: int) -> dict[str, Any]:
        pack, out = self.run.pack(t.id), self.run.out(t.id)
        prompt = (f"Task {t.id}.\nInput pack: {pack}\nOutput (ghi DUY NHẤT file này): {out}\n"
                  "Đọc input pack trước, rồi làm theo chỉ dẫn của bạn.")
        if fails:
            last = (self.m.data["tasks"].get(t.id) or {}).get("last_errors", [])
            prompt += "\n\nLần trước output bị từ chối vì:\n" + "\n".join(f"- {e}" for e in last[:20])
        label = f"{self.spec_id}/{t.id}" if self.spec_id else t.id
        return {"task_id": t.id, "label": label, "agent": f"testgen:{t.agent}", "input": str(pack), "output": str(out),
                "prompt": prompt, "previous_failures": fails}

    # ---------- các bước ----------
    def analysis(self) -> AnalysisResult:
        t = TaskSpec("analysis", "requirement-analyst",
                     data={"paragraph_count": len(self.run.paragraph_ids()),
                           "images": [str(p) for p in self.run.images()]},
                     read=self.run.images())
        a = self.need("analysis", [t], AnalysisResult)["analysis"]
        _write_if_changed(self.run.dir / "analysis.json", a.model_dump_json(indent=2))
        return a

    def design_tasks(self, rnd: int, reqs: list[Requirement], a: AnalysisResult,
                     previous: dict[str, DesignResult] | None = None,
                     findings: dict[str, list[Finding]] | None = None) -> list[TaskSpec]:
        examples = self.cfg.example_files()
        ex_hash = fingerprint(*examples) if examples else ""
        by_id = {r.id: r for r in a.requirements}
        tasks = []
        for r in reqs:
            roles = [rp for rp in a.role_matrix if not r.actors or rp.role in r.actors] or a.role_matrix
            data: dict[str, Any] = {
                "requirement": r.model_dump(mode="json"),
                "related_requirements": [by_id[x].model_dump(mode="json") for x in r.related_req_ids if x in by_id],
                "role_matrix": [rp.model_dump(mode="json") for rp in roles],
                "open_questions": [q.model_dump(mode="json") for q in a.open_questions if r.id in q.impacted_req_ids],
            }
            if previous is not None:
                data["rework"] = {
                    "current_design": previous[r.id].model_dump(mode="json"),
                    "findings": [f.model_dump(mode="json") for f in (findings or {}).get(r.id, [])],
                }
            tasks.append(TaskSpec(f"design-r{rnd}-{safe(r.id)}", "test-designer", data, examples, ex_hash))
        return tasks

    def review_tasks(self, rnd: int, modules: list[str], a: AnalysisResult,
                     designs: list[DesignResult], auto: list[Finding]) -> list[TaskSpec]:
        tasks = []
        for mod in modules:
            ids = {r.id for r in a.requirements if r.module == mod}
            data = {
                "module": mod,
                "requirements": [r.model_dump(mode="json") for r in a.requirements if r.id in ids],
                "designs": [d.model_dump(mode="json") for d in designs if d.req_id in ids],
                "automated_checks": [f.model_dump(mode="json") for f in auto if f.req_id in ids],
            }
            tasks.append(TaskSpec(f"review-r{rnd}-{safe(mod)}", "test-reviewer", data))
        return tasks

    def design_review(self, a: AnalysisResult) -> tuple[list[DesignResult], list[Finding]]:
        pids = self.run.paragraph_ids()
        reqs = a.requirements
        res = self.need("design r0", self.design_tasks(0, reqs, a), DesignResult)
        by_req = {r.id: res[f"design-r0-{safe(r.id)}"] for r in reqs}
        designs = [by_req[r.id] for r in reqs]
        self._save_designs("designs_round0.json", designs)

        req_module = {r.id: r.module for r in reqs}
        all_modules = sorted({r.module for r in reqs})
        modules = all_modules
        llm: dict[str, list[Finding]] = {}          # finding của reviewer theo module
        findings: list[Finding] = []
        for rnd in range(self.cfg.max_review_rounds + 1):
            auto = checks.run_checks(a, designs, pids)
            res = self.need(f"review r{rnd}", self.review_tasks(rnd, modules, a, designs, auto), ReviewResult)
            for mod in modules:
                llm[mod] = [f.model_copy(deep=True) for f in res[f"review-r{rnd}-{safe(mod)}"].findings]
            findings = number_findings(
                [f.model_copy(deep=True) for f in auto] + [f for mod in all_modules for f in llm.get(mod, [])],
                self.spec_id)
            _write_if_changed(self.run.dir / f"review_round{rnd}.json",
                              _findings.dump_json(findings, indent=2).decode())
            major = sorted({f.req_id for f in findings if f.severity == Severity.major and f.req_id in req_module})
            if not major or rnd == self.cfg.max_review_rounds:
                break
            fb: dict[str, list[Finding]] = defaultdict(list)
            for f in findings:
                fb[f.req_id].append(f)
            redo = [r for r in reqs if r.id in major]
            res = self.need(f"design r{rnd + 1}",
                            self.design_tasks(rnd + 1, redo, a, by_req, fb), DesignResult)
            for r in redo:
                by_req[r.id] = res[f"design-r{rnd + 1}-{safe(r.id)}"]
            designs = [by_req[r.id] for r in reqs]
            self._save_designs(f"designs_round{rnd + 1}.json", designs)
            modules = sorted({req_module[x] for x in major})
        self._save_designs("designs_final.json", designs)
        _write_if_changed(self.run.dir / "findings.json", _findings.dump_json(findings, indent=2).decode())
        return designs, findings

    def coverage(self, a: AnalysisResult, designs: list[DesignResult]):
        tcs = [tc for d in designs for tc in d.test_cases]
        cov = checks.compute_coverage(a, tcs, self.run.paragraph_ids())
        data = {
            "requirements": [r.model_dump(mode="json") for r in a.requirements],
            "role_matrix": [rp.model_dump(mode="json") for rp in a.role_matrix],
            "test_cases": [{"id": tc.id, "req_ids": tc.req_ids, "type": tc.type.value, "title": tc.title,
                            "covers": tc.covers, "expected_result": tc.expected_result} for tc in tcs],
            "code_gaps": [{"kind": g.kind.value, "req_ids": g.req_ids, "detail": g.detail} for g in cov.gaps],
        }
        res = self.need("coverage", [TaskSpec("coverage", "coverage-analyst", data)], CoverageResult)
        cov.gaps += res["coverage"].gaps
        _write_if_changed(self.run.dir / "coverage.json", cov.model_dump_json(indent=2))
        return cov

    def _save_designs(self, name: str, designs: list[DesignResult]) -> None:
        _write_if_changed(self.run.dir / name, _designs.dump_json(designs, indent=2).decode())


def _ensure_tooling(cfg: Config) -> dict[str, Any] | None:
    if not all((cfg.schemas_dir / f).exists() for f, _ in AGENT_OUTPUT.values()):
        jsonschema.write_all(cfg.schemas_dir)
    missing_agents = [a for a in AGENT_OUTPUT if not cfg.agent_file(a).exists()]
    if missing_agents:
        return {"action": "error", "message": f"Thiếu file chỉ dẫn agent trong {cfg.agents_dir}: {missing_agents}"}
    return None


def next_action(run: Run, cfg: Config) -> dict[str, Any]:
    from .project import is_project_run
    if is_project_run(run):
        return project_next(run, cfg)
    if not run.is_prepared():
        return {"action": "error", "message": f"Run chưa được chuẩn bị: chạy `tgkit prepare <spec...> --out {run.dir}`"}
    err = _ensure_tooling(cfg)
    if err:
        return err
    p = Planner(run, cfg)
    try:
        a = p.analysis()
        designs, findings = p.design_review(a)
        cov = p.coverage(a, designs)
    except _Stop as s:
        return {"run_dir": str(run.dir), **s.result}
    m = p.m
    bundle = RunBundle(
        analysis=a, designs=designs, findings=findings, coverage=cov, paragraph_ids=run.paragraph_ids(),
        specs=[SpecInfo(spec_id=p.spec_id, sources=m.data.get("sources", []), status="done",
                        req_ids=[r.id for r in a.requirements])],
    )
    bundle_path = run.dir / "bundle.json"
    _write_if_changed(bundle_path, bundle.model_dump_json(indent=2))
    m.set(status="awaiting_approval", step="bundle")
    s = cov.stats
    return {
        "run_dir": str(run.dir), "action": "await_approval", "bundle": str(bundle_path),
        "summary": {
            "requirements": len(a.requirements),
            "test_cases": len(bundle.all_test_cases()),
            "findings": len(findings),
            "findings_major": sum(1 for f in findings if f.severity == Severity.major),
            "criteria_covered": f"{s.criteria_covered}/{s.criteria}",
            "gaps": len(cov.gaps),
            "gaps_major": sum(1 for g in cov.gaps if g.severity == Severity.major),
            "open_questions": len(a.open_questions),
        },
        "message": "Phase 1 (AI) xong. Bước duyệt (export Excel / import / approve) sẽ có ở Giai đoạn 5.",
    }


def _summary(bundle: RunBundle) -> dict[str, Any]:
    cov = bundle.coverage
    return {
        "requirements": len(bundle.analysis.requirements),
        "test_cases": len(bundle.all_test_cases()),
        "findings": len(bundle.findings),
        "findings_major": sum(1 for f in bundle.findings if f.severity == Severity.major),
        "criteria_covered": f"{cov.stats.criteria_covered}/{cov.stats.criteria}",
        "gaps": len(cov.gaps),
        "gaps_major": sum(1 for g in cov.gaps if g.severity == Severity.major),
        "open_questions": len(bundle.analysis.open_questions),
    }


def project_next(run: Run, cfg: Config) -> dict[str, Any]:
    """Gom task của mọi spec chưa xong; khi tất cả xong: consolidation (≥ 2 spec) rồi gộp."""
    from .project import apply_consolidation, consolidation_data, merge
    from .schemas import ConsolidationResult
    err = _ensure_tooling(cfg)
    if err:
        return err
    m = run.manifest()
    specs = m.data.get("specs", [])
    results = {s["id"]: next_action(Run(run.dir / "specs" / s["id"]), cfg) for s in specs}
    progress: dict[str, str] = {}
    tasks: list[dict[str, Any]] = []
    for sid, r in results.items():
        if r["action"] == "dispatch":
            progress[sid] = f"{r['step']} {r['progress']['done']}/{r['progress']['total']}"
            tasks += r["tasks"]
        else:
            progress[sid] = r["action"]
    if tasks:
        m.set(status="running", step="specs")
        return {"run_dir": str(run.dir), "action": "dispatch", "step": "specs", "progress": progress,
                "max_parallel": cfg.max_parallel, "tasks": tasks[: max(1, cfg.max_parallel)]}
    errors = {sid: r.get("message", "") for sid, r in results.items() if r["action"] == "error"}
    if errors:
        m.set(status="partial", step="specs")
        return {"run_dir": str(run.dir), "action": "error", "progress": progress,
                "message": "Spec lỗi (các spec khác đã xong): "
                           + " | ".join(f"{k}: {v}" for k, v in errors.items())
                           + f". Sửa nguyên nhân, chạy `tgkit reset \"{run.dir}\"` rồi `tgkit next` lại."}

    bundles = {s["id"]: RunBundle.model_validate_json(
        (run.dir / "specs" / s["id"] / "bundle.json").read_text(encoding="utf-8")) for s in specs}
    depends = {s["id"]: s["depends_on"] for s in specs if s.get("depends_on")}
    cons = ConsolidationResult(cross_links=[], gaps=[])
    if len(bundles) >= 2:
        p = Planner(run, cfg)
        t = TaskSpec("consolidation", "spec-consolidator", consolidation_data(bundles, depends), with_spec=False)
        try:
            cons = p.need("consolidation", [t], ConsolidationResult)["consolidation"]
        except _Stop as s:
            return {"run_dir": str(run.dir), "progress": progress, **s.result}
    _write_if_changed(run.dir / "consolidation.json", cons.model_dump_json(indent=2))
    bundle = merge(bundles)
    apply_consolidation(bundle, cons)
    bundle_path = run.dir / "bundle.json"
    _write_if_changed(bundle_path, bundle.model_dump_json(indent=2))
    m.set(status="awaiting_approval", step="bundle")
    return {
        "run_dir": str(run.dir), "action": "await_approval", "bundle": str(bundle_path),
        "summary": {**_summary(bundle), "cross_links": len(cons.cross_links)},
        "specs": {sid: _summary(b) for sid, b in bundles.items()},
        "message": "Phase 1 (AI) xong cho cả project. Bước duyệt (export Excel / import / approve) sẽ có ở Giai đoạn 5.",
    }
