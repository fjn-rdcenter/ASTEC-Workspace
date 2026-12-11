"""So sánh tất định hai run (bản mới với baseline legacy): `tgkit compare <run> --baseline <run>`.

Cả hai có `bundle.json` cùng định dạng. Số requirement và số BR/AC phụ thuộc cách tách requirement nên
không so trực tiếp được; chỉ số so được là các chỉ số theo ĐOẠN SPEC (ID đoạn giống nhau ở hai bên):
tỉ lệ đoạn được requirement trích dẫn và tỉ lệ đoạn được test case trích dẫn.

`usage.json` (tùy chọn, trong thư mục run): {"calls", "cost_usd", "input_tokens", "output_tokens",
"cache_read_tokens", "cache_write_tokens", "seconds"}: do script đo chi phí ghi ra.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

from .schemas import RunBundle, Severity, TCType

NEEDS_CONFIRM = "[CẦN XÁC NHẬN]"


def _load(run_dir: Path) -> RunBundle:
    p = run_dir / "bundle.json"
    if not p.exists():
        raise FileNotFoundError(f"Không thấy {p}")
    return RunBundle.model_validate_json(p.read_text(encoding="utf-8"))


def _pct(a: int, b: int) -> float:
    return round(a / b, 3) if b else 0.0


def metrics(bundle: RunBundle, spec_id: str | None = None) -> dict[str, Any]:
    """Chỉ số của cả bundle (spec_id None) hoặc của một spec trong project."""
    reqs = bundle.analysis.requirements
    if spec_id is not None:
        ids = next((set(s.req_ids) for s in bundle.specs if s.spec_id == spec_id), set())
        reqs = [r for r in reqs if r.id in ids]
    req_ids = {r.id for r in reqs}
    tcs = [tc for tc in bundle.all_test_cases() if tc.req_ids and tc.req_ids[0] in req_ids]
    paras = bundle.paragraph_ids
    if spec_id:
        paras = [p for p in paras if p.startswith(f"§{spec_id}.")]
    pset = set(paras)
    by_req = {p for r in reqs for p in r.source_refs} & pset
    by_tc = {p for tc in tcs for p in tc.source_refs} & pset
    crit = [c for r in reqs for c in (*r.business_rules, *r.acceptance_criteria)]
    covered = {c for tc in tcs for c in tc.covers}
    gaps = [g for g in bundle.coverage.gaps if spec_id is None or set(g.req_ids) & req_ids]
    findings = [f for f in bundle.findings if spec_id is None or f.req_id in req_ids]
    questions = [q for q in bundle.analysis.open_questions
                 if spec_id is None or set(q.impacted_req_ids) & req_ids or q.id.startswith(f"Q-{spec_id}-")]
    types = Counter(tc.type.value for tc in tcs)
    return {
        "requirements": len(reqs),
        "criteria": len(crit),
        "criteria_per_req": round(len(crit) / len(reqs), 2) if reqs else 0,
        "criteria_covered": _pct(sum(1 for c in crit if c.id in covered), len(crit)),
        "test_cases": len(tcs),
        "tc_per_req": round(len(tcs) / len(reqs), 2) if reqs else 0,
        "tc_by_type": {t.value: types.get(t.value, 0) for t in TCType},
        "tc_needs_confirm": sum(1 for tc in tcs if NEEDS_CONFIRM in tc.expected_result
                                or any(NEEDS_CONFIRM in s.expected for s in tc.steps)),
        "paragraphs": len(paras),
        "paragraphs_by_req": _pct(len(by_req), len(paras)),
        "paragraphs_by_tc": _pct(len(by_tc), len(paras)),
        "paragraphs_missed_by_tc": sorted(pset - by_tc),
        "gaps": len(gaps),
        "gaps_major": sum(1 for g in gaps if g.severity == Severity.major),
        "gaps_by_kind": dict(Counter(g.kind.value for g in gaps)),
        "findings": len(findings),
        "findings_major": sum(1 for f in findings if f.severity == Severity.major),
        "open_questions": len(questions),
    }


def _usage(run_dir: Path) -> dict[str, Any] | None:
    p = run_dir / "usage.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def _cross_links(run_dir: Path) -> int | None:
    p = run_dir / "consolidation.json"
    if not p.exists():
        return None
    return len(json.loads(p.read_text(encoding="utf-8")).get("cross_links", []))


def compare(run_dir: Path, baseline_dir: Path) -> dict[str, Any]:
    new, base = _load(run_dir), _load(baseline_dir)
    spec_ids = [s.spec_id for s in base.specs if s.spec_id] or [None]
    out: dict[str, Any] = {"run": str(run_dir), "baseline": str(baseline_dir), "specs": {}}
    for sid in spec_ids:
        if sid is not None and sid not in {s.spec_id for s in new.specs}:
            continue
        out["specs"][sid or "-"] = {"new": metrics(new, sid), "baseline": metrics(base, sid)}
    out["total"] = {"new": metrics(new), "baseline": metrics(base)}
    out["total"]["new"]["cross_links"] = _cross_links(run_dir)
    out["total"]["baseline"]["cross_links"] = _cross_links(baseline_dir)
    out["usage"] = {"new": _usage(run_dir), "baseline": _usage(baseline_dir)}
    return out


# Dòng của bảng markdown: (nhãn, khóa, định dạng)
_ROWS = [
    ("Requirement", "requirements", "{}"),
    ("BR/AC (trung bình mỗi requirement)", None, None),
    ("BR/AC được phủ", "criteria_covered", "{:.0%}"),
    ("Test case", "test_cases", "{}"),
    ("Test case / requirement", "tc_per_req", "{}"),
    ("Đoạn spec được requirement trích dẫn", "paragraphs_by_req", "{:.0%}"),
    ("Đoạn spec được test case trích dẫn", "paragraphs_by_tc", "{:.0%}"),
    ("Test case còn [CẦN XÁC NHẬN]", "tc_needs_confirm", "{}"),
    ("Gap (major)", None, None),
    ("Finding còn lại (major)", None, None),
    ("Câu hỏi mở", "open_questions", "{}"),
]


def _cell(m: dict[str, Any], label: str, key: str | None, fmt: str | None) -> str:
    if label.startswith("BR/AC (trung"):
        return f"{m['criteria']} ({m['criteria_per_req']})"
    if label.startswith("Gap"):
        return f"{m['gaps']} ({m['gaps_major']})"
    if label.startswith("Finding"):
        return f"{m['findings']} ({m['findings_major']})"
    return fmt.format(m[key])


def to_markdown(rep: dict[str, Any]) -> str:
    cols = [(sid, d) for sid, d in rep["specs"].items()]
    if len(cols) > 1:
        cols.append(("Tổng", rep["total"]))
    head = "| Chỉ số | " + " | ".join(f"{sid} mới | {sid} legacy" for sid, _ in cols) + " |"
    lines = [head, "|---|" + "---|---|" * len(cols)]
    for label, key, fmt in _ROWS:
        cells = []
        for _, d in cols:
            cells += [_cell(d["new"], label, key, fmt), _cell(d["baseline"], label, key, fmt)]
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    t = rep["total"]
    if t["new"].get("cross_links") is not None or t["baseline"].get("cross_links") is not None:
        lines.append(f"\nLiên kết chéo giữa spec: mới {t['new'].get('cross_links')}, legacy {t['baseline'].get('cross_links')}.")
    u = rep["usage"]
    if u["new"] or u["baseline"]:
        lines.append("\n| Chi phí | Mới | Legacy |\n|---|---|---|")
        for label, key in [("Lời gọi LLM / subagent", "calls"), ("Chi phí (USD)", "cost_usd"),
                           ("Token output", "output_tokens"), ("Thời gian (phút)", "seconds")]:
            def v(x):
                if not x or x.get(key) is None:
                    return "?"
                return f"{x[key] / 60:.0f}" if key == "seconds" else (f"{x[key]:.2f}" if key == "cost_usd" else f"{x[key]:,}")
            lines.append(f"| {label} | {v(u['new'])} | {v(u['baseline'])} |")
    for sid, d in rep["specs"].items():
        for side in ("new", "baseline"):
            missed = d[side]["paragraphs_missed_by_tc"]
            if missed:
                lines.append(f"\n{sid} {'mới' if side == 'new' else 'legacy'}: đoạn không có test case trích dẫn: {', '.join(missed)}")
    return "\n".join(lines) + "\n"
