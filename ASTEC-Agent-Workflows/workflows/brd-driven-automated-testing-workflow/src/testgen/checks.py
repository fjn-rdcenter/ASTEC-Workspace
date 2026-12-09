"""Kiểm tra tất định (không dùng LLM). Chạy trước Reviewer; kết quả vừa là finding,
vừa được đưa cho Reviewer để nó tập trung vào phần cần phán đoán ngữ nghĩa."""
from __future__ import annotations

from collections import Counter

from .schemas import (
    AnalysisResult, DesignResult, Finding, FindingKind, ReqType, Severity, TCType,
)

ALL_TYPES = set(TCType)


def run_checks(
    analysis: AnalysisResult,
    designs: list[DesignResult],
    paragraph_ids: list[str] | None = None,
) -> list[Finding]:
    findings: list[Finding] = []
    req_ids = {r.id for r in analysis.requirements}
    known_refs = set(paragraph_ids or [])
    design_by_req = {d.req_id: d for d in designs}

    def add(kind, severity, req_id, detail, tc_ids=(), suggestion="", refs=()):
        findings.append(Finding(
            id="", kind=kind, severity=severity, req_id=req_id, tc_ids=list(tc_ids),
            detail=detail, suggestion=suggestion, source_refs=list(refs),
        ))

    # Requirement: trùng ID, source_ref không tồn tại
    for rid, n in Counter(r.id for r in analysis.requirements).items():
        if n > 1:
            add(FindingKind.duplicate, Severity.major, rid, f"ID requirement {rid} bị trùng {n} lần")

    for r in analysis.requirements:
        if known_refs:
            bad = [s for s in r.source_refs if s not in known_refs]
            if bad or not r.source_refs:
                add(FindingKind.not_traceable, Severity.minor, r.id,
                    f"source_refs không khớp đoạn nào trong spec: {bad or '(rỗng)'}")

        d = design_by_req.get(r.id)
        if d is None or not d.test_cases:
            add(FindingKind.missing_coverage, Severity.major, r.id, "Requirement chưa có test case nào",
                suggestion="Thiết kế test case cho requirement này")
            continue
        # Chỉ ép đủ 5 loại với requirement chức năng
        if r.type == ReqType.functional:
            covered = {tc.type for tc in d.test_cases} | {na.type for na in d.not_applicable}
            missing = ALL_TYPES - covered
            if missing:
                add(FindingKind.missing_coverage, Severity.major, r.id,
                    "Thiếu loại test (không có case, cũng không ghi not_applicable): "
                    + ", ".join(sorted(t.value for t in missing)),
                    suggestion="Bổ sung case hoặc ghi rõ lý do không áp dụng")

    # Test case: trùng ID, trỏ requirement không tồn tại, thiếu bước/kết quả
    all_tcs = [tc for d in designs for tc in d.test_cases]
    for tid, n in Counter(tc.id for tc in all_tcs).items():
        if n > 1:
            owner = next(tc.req_ids[0] for tc in all_tcs if tc.id == tid)
            add(FindingKind.duplicate, Severity.major, owner, f"ID test case {tid} bị trùng {n} lần", [tid])

    for tc in all_tcs:
        unknown = [x for x in tc.req_ids if x not in req_ids]
        if unknown:
            add(FindingKind.not_traceable, Severity.major, tc.req_ids[0],
                f"{tc.id} trỏ tới requirement không tồn tại: {unknown}", [tc.id])
        if not tc.steps or not tc.expected_result.strip():
            add(FindingKind.ambiguous, Severity.major, tc.req_ids[0],
                f"{tc.id} thiếu bước thực hiện hoặc kết quả mong đợi", [tc.id])
        if known_refs and any(s not in known_refs for s in tc.source_refs):
            add(FindingKind.not_traceable, Severity.minor, tc.req_ids[0],
                f"{tc.id} có source_refs không khớp spec", [tc.id])

    return findings


def number_findings(findings: list[Finding]) -> list[Finding]:
    for i, f in enumerate(findings, 1):
        f.id = f"F-{i:03d}"
    return findings
