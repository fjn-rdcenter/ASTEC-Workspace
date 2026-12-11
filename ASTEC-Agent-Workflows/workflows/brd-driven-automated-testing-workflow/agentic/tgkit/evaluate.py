"""Eval: chấm độ phủ chéo giữa một run và bộ tham chiếu.

    tgkit eval <run> --reference <run legacy | golden.json> --out <thư mục eval>
    tgkit next <thư mục eval>        dispatch task cho testgen:eval-judge ... rồi `done` kèm báo cáo

Tham chiếu:
- thư mục run có `bundle.json` (vd baseline legacy): chấm hai chiều
  - recall:  mỗi case của tham chiếu có case nào của run kiểm CÙNG ý không (run có bỏ sót gì so với legacy);
  - reverse: mỗi case của run có trong tham chiếu không (run có thêm gì mà legacy không có);
- file golden `approved_testcases.json` ([{"id", "title", "expected_result"}]): chỉ chấm recall.

Ghép theo spec (mã spec của project) khi cả hai bên có mã spec; mỗi task chấm tối đa BATCH case tham chiếu
với TOÀN BỘ case ứng viên của spec đó. Phần LLM chỉ là phán đoán "cùng ý"; tỉ lệ và danh sách do code tính.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .compare import compare, to_markdown
from .config import Config
from .manifest import Manifest
from .run import Run, _write_if_changed
from .schemas import JudgeResult, RunBundle, TestCase

BATCH = 40

CONTEXT = """# Eval: chấm độ phủ chéo

Run eval không có spec. Dữ liệu cần chấm nằm trong `data` của input pack:
- `reference`: test case cần tìm (mỗi case một kết quả);
- `candidates`: toàn bộ test case ứng viên cùng spec.
"""


def _compact(tc: TestCase) -> dict[str, Any]:
    return {"id": tc.id, "title": tc.title, "type": tc.type.value, "preconditions": tc.preconditions,
            "test_data": tc.test_data, "expected_result": tc.expected_result}


def _groups(bundle: RunBundle) -> dict[str, list[dict[str, Any]]]:
    """Test case gom theo mã spec ("-" khi không có mã spec)."""
    spec_of = {rid: s.spec_id for s in bundle.specs if s.spec_id for rid in s.req_ids}
    out: dict[str, list[dict[str, Any]]] = {}
    for tc in bundle.all_test_cases():
        out.setdefault(spec_of.get(tc.req_ids[0], "-") if tc.req_ids else "-", []).append(_compact(tc))
    return out


def _load_bundle(run_dir: Path) -> RunBundle:
    return RunBundle.model_validate_json((run_dir / "bundle.json").read_text(encoding="utf-8"))


def prepare_eval(run_dir: Path, reference: Path, out: Path) -> dict[str, Any]:
    run_dir, reference, out = run_dir.resolve(), reference.resolve(), out.resolve()
    if not (run_dir / "bundle.json").exists():
        raise FileNotFoundError(f"Không thấy {run_dir / 'bundle.json'}: run chưa tới bước await_approval")
    if reference.is_dir():
        if not (reference / "bundle.json").exists():
            raise FileNotFoundError(f"Không thấy {reference / 'bundle.json'}")
        kind = "bundle"
    elif reference.suffix == ".json" and reference.exists():
        kind = "golden"
    else:
        raise FileNotFoundError(f"Tham chiếu phải là thư mục run có bundle.json hoặc file golden .json: {reference}")
    if out in (run_dir, reference) or run_dir in out.parents:
        raise ValueError("--out phải là thư mục riêng, không nằm trong run được chấm")
    (out / "context").mkdir(parents=True, exist_ok=True)
    _write_if_changed(out / "context" / "shared.md", CONTEXT)
    m = Manifest(out)
    m.set(mode="eval", run=str(run_dir), reference=str(reference), reference_kind=kind, status="prepared")
    return {"run_dir": str(out), "run": str(run_dir), "reference": str(reference), "reference_kind": kind}


def is_eval_run(run: Run) -> bool:
    return (run.dir / "manifest.json").exists() and run.manifest().data.get("mode") == "eval"


def _directions(m: dict[str, Any]) -> list[tuple[str, dict[str, list], dict[str, list]]]:
    """(tên chiều, nhóm case tham chiếu, nhóm case ứng viên)."""
    run_groups = _groups(_load_bundle(Path(m["run"])))
    if m["reference_kind"] == "golden":
        gold = json.loads(Path(m["reference"]).read_text(encoding="utf-8"))
        allc = [c for g in run_groups.values() for c in g]
        return [("recall", {"-": gold}, {"-": allc})]
    ref_groups = _groups(_load_bundle(Path(m["reference"])))
    if set(ref_groups) != set(run_groups):            # khác cách chia spec: chấm gộp
        ref_groups = {"-": [c for g in ref_groups.values() for c in g]}
        run_groups = {"-": [c for g in run_groups.values() for c in g]}
    return [("recall", ref_groups, run_groups), ("reverse", run_groups, ref_groups)]


def eval_next(run: Run, cfg: Config) -> dict[str, Any]:
    from .state import Planner, TaskSpec, _Stop, safe
    m = run.manifest().data
    dirs = _directions(m)
    tasks: list[TaskSpec] = []
    plan: list[tuple[str, str, str, list[dict]]] = []   # (task_id, chiều, spec, case tham chiếu)
    for name, refs, cands in dirs:
        for sid, items in refs.items():
            cand = cands.get(sid, [])
            for i in range(0, len(items), BATCH):
                chunk = items[i:i + BATCH]
                tid = f"{name}-{safe(sid)}-{i // BATCH + 1:02d}"
                tasks.append(TaskSpec(tid, "eval-judge", {"direction": name, "spec_id": sid,
                                                          "reference": chunk, "candidates": cand},
                                      with_spec=False))
                plan.append((tid, name, sid, chunk))
    try:
        res = Planner(run, cfg).need("judge", tasks, JudgeResult)
    except _Stop as s:
        return {"run_dir": str(run.dir), **s.result}

    report: dict[str, Any] = {"run": m["run"], "reference": m["reference"], "directions": {}}
    for tid, name, sid, chunk in plan:
        by_id = {x.ref_id: x for x in res[tid].matches}
        d = report["directions"].setdefault(name, {}).setdefault(sid, {"total": 0, "covered": 0, "missed": []})
        for c in chunk:
            mt = by_id[c["id"]]
            d["total"] += 1
            if mt.covered_by:
                d["covered"] += 1
            else:
                d["missed"].append({"id": c["id"], "title": c.get("title", ""), "note": mt.note})
    for name, specs in report["directions"].items():
        tot = sum(d["total"] for d in specs.values())
        cov = sum(d["covered"] for d in specs.values())
        for d in specs.values():
            d["rate"] = round(d["covered"] / d["total"], 3) if d["total"] else 0.0
        specs["_all"] = {"total": tot, "covered": cov, "rate": round(cov / tot, 3) if tot else 0.0}
    if m["reference_kind"] == "bundle":
        report["compare"] = compare(Path(m["run"]), Path(m["reference"]))
    rp = run.dir / "eval_report.json"
    rp.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    md = run.dir / "eval_report.md"
    md.write_text(report_markdown(report), encoding="utf-8")
    run.manifest().set(status="done")
    return {"run_dir": str(run.dir), "action": "done", "report": str(rp), "report_md": str(md),
            "summary": {name: {sid: f"{d['covered']}/{d['total']} ({d['rate']:.0%})" for sid, d in specs.items()}
                        for name, specs in report["directions"].items()},
            "message": "Eval xong. Đọc báo cáo trong report_md."}


_TITLES = {
    "recall": "Recall: case của tham chiếu được run phủ",
    "reverse": "Ngược lại: case của run có trong tham chiếu (phần còn lại là case run thêm mới)",
}


def report_markdown(report: dict[str, Any]) -> str:
    out = [f"# Báo cáo eval\n\n- Run: `{report['run']}`\n- Tham chiếu: `{report['reference']}`\n"]
    for name, specs in report["directions"].items():
        out.append(f"## {_TITLES.get(name, name)}\n\n| Spec | Phủ | Tỉ lệ |\n|---|---|---|")
        for sid, d in specs.items():
            out.append(f"| {'Tổng' if sid == '_all' else sid} | {d['covered']}/{d['total']} | {d['rate']:.0%} |")
        for sid, d in specs.items():
            if sid != "_all" and d.get("missed"):
                out.append(f"\n<details><summary>{sid}: {len(d['missed'])} case không được phủ</summary>\n")
                out += [f"- `{x['id']}` {x['title']}: {x['note']}" for x in d["missed"]]
                out.append("\n</details>")
        out.append("")
    if "compare" in report:
        out.append("## Chỉ số tất định (mới so với tham chiếu)\n")
        out.append(to_markdown(report["compare"]))
    return "\n".join(out)
