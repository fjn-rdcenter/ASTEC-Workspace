"""Kiểm tra tất định (không dùng LLM). Chạy trước Reviewer; kết quả vừa là finding,
vừa được đưa cho Reviewer để nó tập trung vào phần cần phán đoán ngữ nghĩa."""
from __future__ import annotations

from collections import Counter

from .schemas import (
    AnalysisResult, CoverageGap, CoverageReport, CoverageStats, DesignResult, Finding, FindingKind,
    GapKind, ReqType, Requirement, Severity, TCType, TestCase,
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

    # BR/AC chưa có case nào khai báo phủ -> Designer làm lại ở vòng sau
    all_tcs = [tc for d in designs for tc in d.test_cases]
    covered_ids = {c for tc in all_tcs for c in tc.covers}
    for r in analysis.requirements:
        if r.id not in design_by_req or not design_by_req[r.id].test_cases:
            continue  # đã báo "chưa có test case nào" ở trên
        missing = [c.id for c in _criteria(r) if c.id not in covered_ids]
        if missing:
            add(FindingKind.missing_coverage, Severity.major, r.id,
                "Quy tắc/tiêu chí chưa có test case phủ: " + ", ".join(missing),
                suggestion="Bổ sung case kiểm các mục này và khai báo trong covers")

    known_criteria = {c.id for r in analysis.requirements for c in _criteria(r)}

    # Test case: trùng ID, trỏ requirement không tồn tại, thiếu bước/kết quả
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
        bad_covers = [c for c in tc.covers if c not in known_criteria]
        if bad_covers:
            add(FindingKind.not_traceable, Severity.minor, tc.req_ids[0],
                f"{tc.id} khai báo covers không tồn tại: {bad_covers}", [tc.id])
        if known_refs and any(s not in known_refs for s in tc.source_refs):
            add(FindingKind.not_traceable, Severity.minor, tc.req_ids[0],
                f"{tc.id} có source_refs không khớp spec", [tc.id])

    return findings


def _criteria(r: Requirement):
    return [*r.business_rules, *r.acceptance_criteria]


def number_findings(findings: list[Finding], prefix: str = "") -> list[Finding]:
    p = f"{prefix}-" if prefix else ""
    for i, f in enumerate(findings, 1):
        f.id = f"F-{p}{i:03d}"
    return findings


def compute_coverage(
    analysis: AnalysisResult,
    test_cases: list[TestCase],
    paragraph_ids: list[str] | None = None,
) -> CoverageReport:
    """Coverage tính hoàn toàn bằng code từ `covers`, `req_ids` và `source_refs`.
    Gọi lại được bất cứ lúc nào tập test case thay đổi (sau khi duyệt chỉ tính trên case đã duyệt).
    ID gap suy ra từ đối tượng bị thiếu (GAP-<ID BR/AC>, GAP-<ID đoạn>) nên ổn định giữa các lần tính."""
    covered = {c for tc in test_cases for c in tc.covers}
    reqs_with_tc = {rid for tc in test_cases for rid in tc.req_ids}
    gaps: list[CoverageGap] = []
    n_crit = n_cov = 0
    for r in analysis.requirements:
        for c in _criteria(r):
            n_crit += 1
            if c.id in covered:
                n_cov += 1
                continue
            gaps.append(CoverageGap(
                id=f"GAP-{c.id}", kind=GapKind.uncovered_criterion, severity=Severity.major,
                req_ids=[r.id], detail=f"{c.id} chưa có test case phủ: {c.text}",
                suggestion="Bổ sung test case kiểm mục này, hoặc ghi lý do chấp nhận bỏ qua",
                source_refs=list(r.source_refs),
            ))
    referenced = {s for r in analysis.requirements for s in r.source_refs}
    pids = list(paragraph_ids or [])
    for pid in pids:
        if pid not in referenced:
            gaps.append(CoverageGap(
                id=f"GAP-{pid}", kind=GapKind.unreferenced_paragraph, severity=Severity.minor,
                req_ids=[], detail=f"Đoạn {pid} không được requirement nào trích dẫn",
                suggestion="Kiểm tra đoạn này có chứa yêu cầu kiểm được không", source_refs=[pid],
            ))
    stats = CoverageStats(
        requirements=len(analysis.requirements),
        requirements_with_tc=sum(1 for r in analysis.requirements if r.id in reqs_with_tc),
        criteria=n_crit, criteria_covered=n_cov,
        paragraphs=len(pids), paragraphs_referenced=sum(1 for p in pids if p in referenced),
    )
    return CoverageReport(stats=stats, gaps=gaps)
