"""Hợp đồng dữ liệu giữa subagent và tgkit (chép từ legacy/src/testgen/schemas.py).

Model subagent sinh ra kế thừa `LLMModel`: cấm trường thừa, mọi trường bắt buộc (không dùng
giá trị mặc định). Trường "không có" thì để list rỗng hoặc chuỗi rỗng.
Model do code tạo (CoverageReport, RunBundle...) được dùng giá trị mặc định.
"""
from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class LLMModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


# ---------- requirement-analyst ----------

class ReqType(str, Enum):
    functional = "functional"
    non_functional = "non_functional"
    constraint = "constraint"


class Criterion(LLMModel):
    """Một quy tắc nghiệp vụ hoặc tiêu chí chấp nhận, có ID để test case khai báo `covers`."""
    id: str = Field(description="Để chuỗi rỗng; tgkit tự đánh số (BR-... / AC-...)")
    text: str


class Requirement(LLMModel):
    id: str = Field(description="Dạng REQ-<MODULE>-<NNN>, ví dụ REQ-AUTH-001")
    title: str
    type: ReqType
    module: str = Field(description="Tên module/tính năng, viết HOA không dấu, ví dụ AUTH")
    description: str
    source_refs: list[str] = Field(description="ID đoạn trong spec, ví dụ ['§3.2-p4']")
    actors: list[str] = Field(description="Vai trò liên quan, ví dụ ['Admin', 'Guest']")
    preconditions: list[str]
    business_rules: list[Criterion] = Field(description="Quy tắc nghiệp vụ, ràng buộc dữ liệu, giới hạn số; mỗi mục một quy tắc")
    acceptance_criteria: list[Criterion] = Field(description="Tiêu chí chấp nhận; mỗi mục một điều kiện kiểm được")
    related_req_ids: list[str] = Field(description="Requirement có ảnh hưởng chéo")
    ambiguities: list[str] = Field(description="Điểm spec mơ hồ/thiếu liên quan đến requirement này")


class RolePermission(LLMModel):
    role: str
    allowed_actions: list[str]
    denied_actions: list[str]


class OpenQuestion(LLMModel):
    id: str = Field(description="Dạng Q-NNN")
    question: str
    source_refs: list[str]
    impacted_req_ids: list[str]


class AnalysisResult(LLMModel):
    requirements: list[Requirement]
    role_matrix: list[RolePermission]
    open_questions: list[OpenQuestion]


# ---------- test-designer ----------

class TCType(str, Enum):
    happy = "happy"
    negative = "negative"
    boundary = "boundary"
    authorization = "authorization"
    exception = "exception"


class Priority(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"


class TestStep(LLMModel):
    __test__ = False
    action: str
    expected: str = Field(description="Kết quả mong đợi của bước này; để chuỗi rỗng nếu chỉ kiểm ở cuối")


class TestCase(LLMModel):
    __test__ = False
    id: str = Field(description="Dạng TC-<REQ-ID không có tiền tố REQ->-<NN>, ví dụ TC-AUTH-001-03")
    title: str
    req_ids: list[str]
    covers: list[str] = Field(description="ID các BR-/AC- mà case này kiểm, lấy từ requirement đang xử lý hoặc requirement liên quan")
    type: TCType
    priority: Priority
    technique: str = Field(description="Kỹ thuật thiết kế: EP, BVA, decision table, state transition, error guessing...")
    preconditions: list[str]
    test_data: list[str]
    steps: list[TestStep]
    expected_result: str = Field(description="Kết quả cuối, phải quan sát/đo được")
    source_refs: list[str]


class NotApplicable(LLMModel):
    type: TCType
    reason: str


class DesignResult(LLMModel):
    req_id: str
    test_cases: list[TestCase]
    not_applicable: list[NotApplicable] = Field(description="Loại test không áp dụng cho requirement này, kèm lý do")


# ---------- test-reviewer ----------

class FindingKind(str, Enum):
    missing_coverage = "missing_coverage"
    duplicate = "duplicate"
    ambiguous = "ambiguous"
    contradicts_spec = "contradicts_spec"
    wrong_expected = "wrong_expected"
    not_traceable = "not_traceable"
    other = "other"


class Severity(str, Enum):
    major = "major"
    minor = "minor"


class Finding(LLMModel):
    id: str = Field(description="Để chuỗi rỗng; tgkit tự đánh số")
    kind: FindingKind
    severity: Severity
    req_id: str
    tc_ids: list[str]
    detail: str
    suggestion: str
    source_refs: list[str]


class ReviewResult(LLMModel):
    findings: list[Finding]


# ---------- coverage-analyst, spec-consolidator ----------

class GapKind(str, Enum):
    uncovered_criterion = "uncovered_criterion"        # code: BR/AC chưa có test case nào phủ
    unreferenced_paragraph = "unreferenced_paragraph"  # code: đoạn spec không requirement nào trỏ tới
    role_conflict = "role_conflict"                    # code: một hành động vừa được phép vừa bị cấm giữa các spec
    missing_scenario = "missing_scenario"              # LLM: scenario còn thiếu trong một spec
    cross_spec_flow = "cross_spec_flow"                # LLM: luồng E2E đi qua nhiều spec chưa được kiểm
    cross_spec_conflict = "cross_spec_conflict"        # LLM: các spec mâu thuẫn nhau
    cross_spec_duplicate = "cross_spec_duplicate"      # LLM: requirement trùng nhau giữa các spec


RECOMPUTED_GAP_KINDS = {GapKind.uncovered_criterion, GapKind.unreferenced_paragraph}


class CoverageGap(LLMModel):
    id: str = Field(description="Để chuỗi rỗng; tgkit tự đánh số")
    kind: GapKind
    severity: Severity
    req_ids: list[str]
    detail: str
    suggestion: str = Field(description="Scenario/test case cụ thể nên bổ sung")
    source_refs: list[str]


class CoverageResult(LLMModel):
    gaps: list[CoverageGap]


class CrossLink(LLMModel):
    req_id: str
    related_req_id: str
    reason: str


class ConsolidationResult(LLMModel):
    cross_links: list[CrossLink] = Field(description="Cặp requirement thuộc HAI spec khác nhau có ảnh hưởng chéo")
    gaps: list[CoverageGap]


# ---------- Do code tạo ----------

class CoverageStats(BaseModel):
    requirements: int = 0
    requirements_with_tc: int = 0
    criteria: int = 0
    criteria_covered: int = 0
    paragraphs: int = 0
    paragraphs_referenced: int = 0


class CoverageReport(BaseModel):
    stats: CoverageStats = Field(default_factory=CoverageStats)
    gaps: list[CoverageGap] = Field(default_factory=list)


class SpecInfo(BaseModel):
    spec_id: str = ""
    sources: list[str] = Field(default_factory=list)
    status: str = "done"            # done | failed
    error: str = ""
    req_ids: list[str] = Field(default_factory=list)


class RunBundle(BaseModel):
    """Kết quả cuối của AI: đầu vào của bước xuất và bước duyệt. Không chứa spec gốc."""
    analysis: AnalysisResult
    designs: list[DesignResult]
    findings: list[Finding]
    coverage: CoverageReport = Field(default_factory=CoverageReport)
    paragraph_ids: list[str] = Field(default_factory=list)
    specs: list[SpecInfo] = Field(default_factory=list)

    def all_test_cases(self) -> list[TestCase]:
        return [tc for d in self.designs for tc in d.test_cases]


# ---------- Human Approval ----------

class ReviewStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    needs_change = "needs_change"


class GapDecision(str, Enum):
    none = ""
    waived = "waived"        # QA chấp nhận bỏ qua (rủi ro được chấp nhận)
    resolved = "resolved"    # QA đã bổ sung test case


class TCReview(BaseModel):
    status: ReviewStatus = ReviewStatus.pending
    comment: str = ""


class GapReview(BaseModel):
    decision: GapDecision = GapDecision.none
    note: str = ""


class ReviewState(BaseModel):
    """Kết quả duyệt đọc từ Excel (`tgkit import`)."""
    base_bundle_sha256: str              # bundle.json lúc import; khác đi nghĩa là kết quả duyệt đã cũ
    source_file: str = ""
    imported_at: str = ""
    test_cases: dict[str, TCReview] = Field(default_factory=dict)
    answers: dict[str, str] = Field(default_factory=dict)
    gaps: dict[str, GapReview] = Field(default_factory=dict)


class ApprovedSpec(BaseModel):
    """Approved Test Specification: đầu vào duy nhất của Phase 2. Không sửa file đã tạo;
    muốn thay đổi thì duyệt lại để sinh version mới."""
    version: int
    approved_by: str
    approved_at: str
    base_bundle_sha256: str
    content_sha256: str
    specs: list[SpecInfo]
    analysis: AnalysisResult
    answers: dict[str, str]
    test_cases: list[TestCase]
    coverage: CoverageReport
    gap_decisions: dict[str, GapReview]


# ---------- Eval: chấm độ phủ chéo ----------

class Match(LLMModel):
    ref_id: str = Field(description="ID test case tham chiếu (lấy nguyên từ data.reference)")
    covered_by: list[str] = Field(description="ID test case trong data.candidates kiểm CÙNG ý; rỗng nếu không có")
    note: str = Field(description="Một câu lý do ngắn, nhất là khi covered_by rỗng hoặc chỉ phủ một phần")


class JudgeResult(LLMModel):
    matches: list[Match] = Field(description="Đúng một mục cho MỖI test case trong data.reference, giữ thứ tự")


# Output của từng subagent: tên file schema và model kiểm tra
AGENT_OUTPUT = {
    "requirement-analyst": ("analysis_result.json", AnalysisResult),
    "test-designer": ("design_result.json", DesignResult),
    "test-reviewer": ("review_result.json", ReviewResult),
    "coverage-analyst": ("coverage_result.json", CoverageResult),
    "spec-consolidator": ("consolidation_result.json", ConsolidationResult),
    "eval-judge": ("judge_result.json", JudgeResult),
}
