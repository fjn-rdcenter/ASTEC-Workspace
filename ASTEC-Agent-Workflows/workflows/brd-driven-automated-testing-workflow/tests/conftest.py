"""LLM giả dùng chung cho test offline: trả kết quả đóng sẵn theo loại đầu ra."""
from __future__ import annotations

from pathlib import Path

import pytest

from testgen.config import Config
from testgen.llm import LLM
from testgen.schemas import (
    AnalysisResult, ConsolidationResult, CoverageGap, CoverageResult, CrossLink, Criterion, DesignResult,
    OpenQuestion, Requirement, ReviewResult, RolePermission, TCType, TestCase, TestStep,
)

ROOT = Path(__file__).resolve().parents[1]


def make_req(rid="REQ-AUTH-001", refs=("§3.1-p1",)) -> Requirement:
    return Requirement(
        id=rid, title="Đăng nhập", type="functional", module="AUTH", description="d",
        source_refs=list(refs), actors=["Admin"], preconditions=[],
        business_rules=[Criterion(id="", text="Mật khẩu 8-32 ký tự")],
        acceptance_criteria=[Criterion(id="", text="Đăng nhập đúng thì vào trang chủ")],
        related_req_ids=[], ambiguities=[],
    )


def make_tc(tid, t, req="REQ-AUTH-001", covers=(), expected="OK") -> TestCase:
    return TestCase(
        id=tid, title=f"case {t}", req_ids=[req], covers=list(covers), type=t, priority="high",
        technique="EP", preconditions=[], test_data=["a@b.com"],
        steps=[TestStep(action="Nhập", expected="")], expected_result=expected, source_refs=["§3.1-p1"],
    )


class FakeLLM:
    def __init__(self):
        self.calls: list[tuple[str, str]] = []

    def __call__(self, llm_self, *, agent, task_instructions, payload, output_model, tag=""):
        self.calls.append((agent, tag))
        spec_text = llm_self.spec.text if llm_self.spec else ""
        if "FAIL_ME" in spec_text:
            raise RuntimeError("lỗi giả lập")
        if output_model is AnalysisResult:
            pid = llm_self.spec.paragraph_ids[0]
            role = RolePermission(role="Admin", allowed_actions=["xóa lịch"], denied_actions=[])
            if "CẤM XÓA" in spec_text:
                role = RolePermission(role="Admin", allowed_actions=[], denied_actions=["xóa lịch"])
            return AnalysisResult(
                requirements=[make_req(refs=(pid,))], role_matrix=[role],
                open_questions=[OpenQuestion(id="Q-001", question="Thông báo lỗi là gì?", source_refs=[pid],
                                             impacted_req_ids=["REQ-AUTH-001"])],
            )
        if output_model is DesignResult:
            tail = tag.removeprefix("REQ-")
            tcs = [make_tc(f"TC-{tail}-0{i}", t, req=tag) for i, t in enumerate(TCType, 1)]
            tcs[0].covers = [f"BR-{tail}-1", f"AC-{tail}-1"]
            tcs[1].expected_result = "[CẦN XÁC NHẬN] thông báo lỗi"
            return DesignResult(req_id=tag, test_cases=tcs, not_applicable=[])
        if output_model is ReviewResult:
            return ReviewResult(findings=[])
        if output_model is CoverageResult:
            return CoverageResult(gaps=[CoverageGap(
                id="x", kind="missing_scenario", severity="major", req_ids=["REQ-NOPE"],
                detail="Thiếu luồng khóa tài khoản", suggestion="Thêm case", source_refs=[])])
        if output_model is ConsolidationResult:
            reqs = [ln.split('"id": "')[1].split('"')[0] for ln in payload.splitlines() if '"id": "REQ-' in ln]
            return ConsolidationResult(
                cross_links=[CrossLink(req_id=reqs[0], related_req_id=reqs[-1], reason="dùng phiên đăng nhập")],
                gaps=[CoverageGap(id="", kind="cross_spec_flow", severity="major", req_ids=reqs,
                                  detail="Chưa có E2E đăng nhập -> đặt lịch", suggestion="Thêm E2E",
                                  source_refs=[])],
            )
        raise AssertionError(output_model)


@pytest.fixture
def fake_llm(monkeypatch):
    fake = FakeLLM()
    monkeypatch.setattr(LLM, "call", lambda self, **kw: fake(self, **kw))
    monkeypatch.setattr("anthropic.Anthropic", lambda *a, **k: object())
    return fake


@pytest.fixture
def cfg() -> Config:
    c = Config.load(ROOT / "config.yaml")
    c.backend = "claude_cli"
    return c
