"""Test không gọi API: tiền xử lý, schema strict, kiểm tra tất định, xuất Excel và
toàn bộ pipeline với LLM giả."""
from __future__ import annotations

import json
from pathlib import Path

from openpyxl import load_workbook

from testgen import checks, pipeline
from testgen.config import Config
from testgen.llm import LLM, strict_schema
from testgen.preprocess import tag_paragraphs
from testgen.schemas import (
    AnalysisResult, DesignResult, FindingKind, NotApplicable, Requirement, ReviewResult,
    TCType, TestCase, TestStep,
)

ROOT = Path(__file__).resolve().parents[1]


def test_tag_paragraphs_uses_section_numbers():
    text, ids = tag_paragraphs("# 3.1 Đăng nhập\n\nĐoạn A\n\nĐoạn B\n\n## Khác\n\nĐoạn C")
    assert ids == ["§3.1-p1", "§3.1-p2", "§H2-p1"]
    assert "[§3.1-p2] Đoạn B" in text


def test_strict_schema_has_no_refs_and_is_closed():
    s = strict_schema(AnalysisResult)
    dumped = json.dumps(s)
    assert "$ref" not in dumped and "$defs" not in dumped
    # Trường tên "title" phải còn trong properties (không bị coi là metadata)
    req_schema = s["properties"]["requirements"]["items"]
    assert "title" in req_schema["properties"] and "title" in req_schema["required"]

    def walk(n):
        if isinstance(n, dict):
            if n.get("type") == "object":
                assert n["additionalProperties"] is False
                assert set(n["required"]) == set(n["properties"])
            for v in n.values():
                walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)
    walk(s)


def _req(rid="REQ-AUTH-001", refs=("§3.1-p1",)):
    return Requirement(
        id=rid, title="Đăng nhập", type="functional", module="AUTH", description="d",
        source_refs=list(refs), actors=["Admin"], preconditions=[], business_rules=["8-32 ký tự"],
        acceptance_criteria=[], related_req_ids=[], ambiguities=[],
    )


def _tc(tid, t, req="REQ-AUTH-001"):
    return TestCase(
        id=tid, title=f"case {t}", req_ids=[req], type=t, priority="high", technique="EP",
        preconditions=[], test_data=["a@b.com"], steps=[TestStep(action="Nhập", expected="")],
        expected_result="OK", source_refs=["§3.1-p1"],
    )


def test_checks_flag_missing_types_and_unknown_req():
    analysis = AnalysisResult(requirements=[_req()], role_matrix=[], open_questions=[])
    design = DesignResult(
        req_id="REQ-AUTH-001",
        test_cases=[_tc("TC-AUTH-001-01", "happy"), _tc("TC-X-01", "negative", req="REQ-NOPE-001")],
        not_applicable=[NotApplicable(type="exception", reason="n/a")],
    )
    f = checks.run_checks(analysis, [design], ["§3.1-p1"])
    kinds = {x.kind for x in f}
    assert FindingKind.missing_coverage in kinds   # thiếu boundary, authorization
    assert FindingKind.not_traceable in kinds      # REQ-NOPE-001
    missing = next(x for x in f if x.kind == FindingKind.missing_coverage)
    assert "boundary" in missing.detail and "exception" not in missing.detail


class FakeLLM:
    """Thay LLM.call: trả kết quả đóng sẵn theo agent."""

    def __init__(self):
        self.calls = []

    def __call__(self, llm_self, *, agent, task_instructions, payload, output_model, tag=""):
        self.calls.append((agent, tag))
        if output_model is AnalysisResult:
            return AnalysisResult(requirements=[_req()], role_matrix=[], open_questions=[])
        if output_model is DesignResult:
            return DesignResult(
                req_id=tag,
                test_cases=[_tc(f"TC-AUTH-001-0{i}", t) for i, t in enumerate(TCType, 1)],
                not_applicable=[],
            )
        if output_model is ReviewResult:
            return ReviewResult(findings=[])
        raise AssertionError(output_model)


def test_pipeline_end_to_end_offline(tmp_path, monkeypatch):
    fake = FakeLLM()
    monkeypatch.setattr(LLM, "call", lambda self, **kw: fake(self, **kw))
    monkeypatch.setattr("anthropic.Anthropic", lambda *a, **k: object())
    cfg = Config.load(ROOT / "config.yaml")

    bundle = pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)

    assert [a for a, _ in fake.calls] == ["analyzer", "designer", "reviewer"]
    assert len(bundle.all_test_cases()) == 5 and bundle.findings == []
    wb = load_workbook(tmp_path / "testcases.xlsx")
    assert wb.sheetnames == ["Requirements", "TestCases", "Checklist", "Traceability",
                             "OpenQuestions", "ReviewFindings"]
    assert wb["Traceability"]["C2"].value == 5
    assert (tmp_path / "checklist.md").exists()

    # Chạy lại: bỏ qua Agent 1 và 2 nhờ file đã lưu
    fake.calls.clear()
    pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)
    assert [a for a, _ in fake.calls] == ["reviewer"]
