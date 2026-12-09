"""Hợp đồng dữ liệu giữa các agent.

Các agent KHÔNG trao nhau hội thoại, chỉ trao các object dưới đây (lưu thành JSON
trong thư mục run). Muốn đổi định dạng đầu ra thì sửa ở đây trước.

Lưu ý cho structured outputs: không dùng giá trị mặc định (default) trong các model
mà LLM sinh ra; mọi trường đều bắt buộc. Trường "không có" thì để list rỗng hoặc chuỗi rỗng.
"""
from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


# ---------- Agent 1: Phân tích yêu cầu ----------

class ReqType(str, Enum):
    functional = "functional"
    non_functional = "non_functional"
    constraint = "constraint"


class Requirement(BaseModel):
    id: str = Field(description="Dạng REQ-<MODULE>-<NNN>, ví dụ REQ-AUTH-001")
    title: str
    type: ReqType
    module: str = Field(description="Tên module/tính năng, viết HOA không dấu, ví dụ AUTH")
    description: str
    source_refs: list[str] = Field(description="ID đoạn trong spec, ví dụ ['§3.2-p4']")
    actors: list[str] = Field(description="Vai trò liên quan, ví dụ ['Admin', 'Guest']")
    preconditions: list[str]
    business_rules: list[str] = Field(description="Quy tắc nghiệp vụ, ràng buộc dữ liệu, giới hạn số")
    acceptance_criteria: list[str]
    related_req_ids: list[str] = Field(description="Requirement có ảnh hưởng chéo")
    ambiguities: list[str] = Field(description="Điểm spec mơ hồ/thiếu liên quan đến requirement này")


class RolePermission(BaseModel):
    role: str
    allowed_actions: list[str]
    denied_actions: list[str]


class OpenQuestion(BaseModel):
    id: str = Field(description="Dạng Q-NNN")
    question: str
    source_refs: list[str]
    impacted_req_ids: list[str]


class AnalysisResult(BaseModel):
    requirements: list[Requirement]
    role_matrix: list[RolePermission]
    open_questions: list[OpenQuestion]


# ---------- Agent 2: Thiết kế test ----------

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


class TestStep(BaseModel):
    __test__ = False  # để pytest không nhầm là test class
    action: str
    expected: str = Field(description="Kết quả mong đợi của bước này; để chuỗi rỗng nếu chỉ kiểm ở cuối")


class TestCase(BaseModel):
    __test__ = False
    id: str = Field(description="Dạng TC-<REQ-ID không có tiền tố REQ->-<NN>, ví dụ TC-AUTH-001-03")
    title: str
    req_ids: list[str]
    type: TCType
    priority: Priority
    technique: str = Field(description="Kỹ thuật thiết kế: EP, BVA, decision table, state transition, error guessing...")
    preconditions: list[str]
    test_data: list[str]
    steps: list[TestStep]
    expected_result: str = Field(description="Kết quả cuối, phải quan sát/đo được")
    source_refs: list[str]


class NotApplicable(BaseModel):
    type: TCType
    reason: str


class DesignResult(BaseModel):
    req_id: str
    test_cases: list[TestCase]
    not_applicable: list[NotApplicable] = Field(
        description="Loại test không áp dụng cho requirement này, kèm lý do"
    )


# ---------- Agent 3: Rà soát ----------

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


class Finding(BaseModel):
    id: str = Field(description="Dạng F-NNN")
    kind: FindingKind
    severity: Severity
    req_id: str
    tc_ids: list[str]
    detail: str
    suggestion: str
    source_refs: list[str]


class ReviewResult(BaseModel):
    findings: list[Finding]


# ---------- Kết quả gộp của cả pipeline ----------

class RunBundle(BaseModel):
    """Tất cả những gì Agent 4 (xuất) cần. Không chứa spec gốc."""
    analysis: AnalysisResult
    designs: list[DesignResult]
    findings: list[Finding]

    def all_test_cases(self) -> list[TestCase]:
        return [tc for d in self.designs for tc in d.test_cases]
