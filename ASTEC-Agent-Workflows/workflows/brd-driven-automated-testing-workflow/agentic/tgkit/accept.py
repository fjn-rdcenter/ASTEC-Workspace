"""`tgkit accept <run> <task>`: kiểm output của subagent rồi chấp nhận hoặc từ chối.

Chấp nhận: output đúng schema (không trường thừa) và qua kiểm tra hợp đồng; tgkit đánh ID rồi lưu
vào work/accepted/<task>.json, ghi hash task vào manifest.
Từ chối: ghi lỗi và tăng số lần bị từ chối; `tgkit next` giao lại task kèm lỗi, quá
`max_task_failures` lần thì trả error.
"""
from __future__ import annotations

import json
from collections import Counter
from typing import Any

from pydantic import BaseModel, ValidationError

from .config import Config
from .ids import normalize_analysis, normalize_design, normalize_scenario_gaps
from .manifest import now
from .run import Run
from .project import normalize_consolidation
from .schemas import (
    AGENT_OUTPUT, AnalysisResult, ConsolidationResult, CoverageResult, DesignResult, JudgeResult, ReviewResult,
)
from .state import task_hash

MAX_ERRORS = 20


def _validation_errors(e: ValidationError) -> list[str]:
    out = []
    for err in e.errors():
        loc = ".".join(str(x) for x in err.get("loc", ()))
        out.append(f"{loc or '(gốc)'}: {err.get('msg')}")
    return out


def _contract_errors(agent: str, obj: BaseModel, pack: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if isinstance(obj, AnalysisResult):
        if not obj.requirements:
            errs.append("requirements rỗng: spec phải có ít nhất một requirement kiểm được")
        dup = [k for k, n in Counter(r.id for r in obj.requirements).items() if n > 1]
        if dup:
            errs.append(f"ID requirement bị trùng: {dup}")
        bad = [r.id for r in obj.requirements if not r.id.startswith("REQ-")]
        if bad:
            errs.append(f"ID requirement phải có dạng REQ-<MODULE>-<NNN>: {bad}")
        no_module = [r.id for r in obj.requirements if not r.module.strip()]
        if no_module:
            errs.append(f"requirement thiếu module: {no_module}")
    if isinstance(obj, JudgeResult):
        data = pack.get("data", {})
        want = [r["id"] for r in data.get("reference", [])]
        got = [m.ref_id for m in obj.matches]
        missing = [x for x in want if x not in got]
        extra = [x for x in got if x not in want]
        dup = [k for k, n in Counter(got).items() if n > 1]
        if missing:
            errs.append(f"Thiếu kết quả cho {len(missing)} test case tham chiếu: {missing[:30]}")
        if extra:
            errs.append(f"ref_id không có trong data.reference: {extra[:30]}")
        if dup:
            errs.append(f"ref_id bị lặp: {dup[:30]}")
        cand = {c["id"] for c in data.get("candidates", [])}
        bad = sorted({c for m in obj.matches for c in m.covered_by if c not in cand})
        if bad:
            errs.append(f"covered_by chứa ID không có trong data.candidates: {bad[:30]}")
    return errs


def _normalize(obj: BaseModel, pack: dict[str, Any]) -> BaseModel:
    spec_id = pack.get("spec_id", "")
    data = pack.get("data", {})
    if isinstance(obj, AnalysisResult):
        return normalize_analysis(obj, spec_id)
    if isinstance(obj, DesignResult):
        return normalize_design(data["requirement"]["id"], obj)
    if isinstance(obj, ReviewResult):
        for f in obj.findings:
            f.id = ""
        return obj
    if isinstance(obj, ConsolidationResult):
        return normalize_consolidation(obj, data)
    if isinstance(obj, CoverageResult):
        known = {r["id"] for r in data.get("requirements", [])}
        normalize_scenario_gaps(obj.gaps, known, spec_id)
        return obj
    return obj


def accept(run: Run, cfg: Config, task_id: str) -> dict[str, Any]:
    pack_path = run.pack(task_id)
    if not pack_path.exists():
        return {"ok": False, "task_id": task_id, "errors": [f"Không có task {task_id} (thiếu {pack_path})"]}
    pack_text = pack_path.read_text(encoding="utf-8")
    pack = json.loads(pack_text)
    agent = pack["agent"].removeprefix("testgen:")
    _, model = AGENT_OUTPUT[agent]
    h = task_hash(pack_text, cfg, agent)
    out = run.out(task_id)

    errors: list[str] = []
    obj = None
    if not out.exists():
        errors = [f"Không có output tại {out}. Subagent phải ghi đúng đường dẫn tuyệt đối này."]
    else:
        try:
            obj = model.model_validate_json(out.read_text(encoding="utf-8"))
        except ValidationError as e:
            errors = _validation_errors(e)
        if obj is not None:
            errors = _contract_errors(agent, obj, pack)

    m = run.manifest()
    t = m.task(task_id)
    if errors:
        if t.get("failed_hash") != h:
            t["failures"] = 0
        t.update(failed_hash=h, failures=t.get("failures", 0) + 1, last_errors=errors[:MAX_ERRORS],
                 last_failed_at=now())
        m.save()
        return {"ok": False, "task_id": task_id, "errors": errors[:MAX_ERRORS],
                "failures": t["failures"], "max_failures": cfg.max_task_failures}

    obj = _normalize(obj, pack)
    acc = run.accepted(task_id)
    acc.parent.mkdir(parents=True, exist_ok=True)
    acc.write_text(obj.model_dump_json(indent=2), encoding="utf-8")
    t.update(accepted_hash=h, accepted_at=now(), failures=0, last_errors=[])
    t.pop("failed_hash", None)
    m.save()
    return {"ok": True, "task_id": task_id, "accepted": str(acc)}
