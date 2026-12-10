"""Ràng buộc ID bằng code, không giao cho LLM.

Chép từ legacy: analyzer.normalize, designer._fix_tc_ids, ép req_ids trong designer.design_one,
checks.number_findings, phần hậu xử lý của coverage.find_gaps.
"""
from __future__ import annotations

from .schemas import AnalysisResult, CoverageGap, DesignResult, Finding, GapKind


def normalize_analysis(a: AnalysisResult, spec_id: str = "") -> AnalysisResult:
    """- spec_id: thêm mã spec vào ID (REQ-AUTH-001 -> REQ-LOGIN-AUTH-001, Q-001 -> Q-LOGIN-001),
      cập nhật mọi chỗ tham chiếu.
    - Đánh ID cho BR/AC: BR-<phần sau REQ->-<n>, AC-<...>-<n>."""
    ren: dict[str, str] = {}
    qren: dict[str, str] = {}
    if spec_id:
        for r in a.requirements:
            tail = r.id.removeprefix("REQ-")
            if not tail.startswith(f"{spec_id}-"):
                ren[r.id] = f"REQ-{spec_id}-{tail}"
        for q in a.open_questions:
            tail = q.id.removeprefix("Q-")
            if not tail.startswith(f"{spec_id}-"):
                qren[q.id] = f"Q-{spec_id}-{tail}"
    for r in a.requirements:
        r.id = ren.get(r.id, r.id)
        r.related_req_ids = [ren.get(x, x) for x in r.related_req_ids]
        tail = r.id.removeprefix("REQ-")
        for i, c in enumerate(r.business_rules, 1):
            c.id = f"BR-{tail}-{i}"
        for i, c in enumerate(r.acceptance_criteria, 1):
            c.id = f"AC-{tail}-{i}"
    for q in a.open_questions:
        q.id = qren.get(q.id, q.id)
        q.impacted_req_ids = [ren.get(x, x) for x in q.impacted_req_ids]
    return a


def normalize_design(req_id: str, d: DesignResult) -> DesignResult:
    """req_id đúng requirement được giao, đứng đầu req_ids của mọi case; ID case dạng
    TC-<phần sau REQ->-<NN>, không trùng. Case đúng dạng giữ ID (quan trọng khi làm lại)."""
    d.req_id = req_id
    for tc in d.test_cases:
        if req_id in tc.req_ids:
            tc.req_ids.remove(req_id)
        tc.req_ids.insert(0, req_id)
    prefix = "TC-" + req_id.removeprefix("REQ-") + "-"

    def num(tid: str) -> int | None:
        tail = tid[len(prefix):]
        return int(tail) if tid.startswith(prefix) and tail.isdigit() else None

    seen: set[str] = set()
    next_n = max((n for tc in d.test_cases if (n := num(tc.id)) is not None), default=0) + 1
    for tc in d.test_cases:
        if num(tc.id) is None or tc.id in seen:
            tc.id = f"{prefix}{next_n:02d}"
            next_n += 1
        seen.add(tc.id)
    return d


def number_findings(findings: list[Finding], spec_id: str = "") -> list[Finding]:
    p = f"{spec_id}-" if spec_id else ""
    for i, f in enumerate(findings, 1):
        f.id = f"F-{p}{i:03d}"
    return findings


def normalize_scenario_gaps(gaps: list[CoverageGap], known_req_ids: set[str], spec_id: str = "") -> list[CoverageGap]:
    p = f"{spec_id}-" if spec_id else ""
    for i, g in enumerate(gaps, 1):
        g.id = f"GAP-{p}S{i:03d}"
        g.kind = GapKind.missing_scenario
        g.req_ids = [x for x in g.req_ids if x in known_req_ids]
    return gaps
