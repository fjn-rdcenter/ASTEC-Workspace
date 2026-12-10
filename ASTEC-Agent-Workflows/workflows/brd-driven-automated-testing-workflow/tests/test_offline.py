"""Test không gọi API: tiền xử lý, schema strict, chuẩn hóa ID, kiểm tra tất định, coverage,
xuất Excel và toàn bộ pipeline với LLM giả."""
from __future__ import annotations

import json
import os

from conftest import make_req, make_tc
from openpyxl import load_workbook

from testgen import checks, pipeline
from testgen.agents import analyzer, designer
from testgen.llm import strict_schema
from testgen.preprocess import tag_paragraphs
from testgen.schemas import (
    AnalysisResult, DesignResult, FindingKind, GapKind, NotApplicable, OpenQuestion, TCType,
)

SHEETS = ["Summary", "Requirements", "TestCases", "Checklist", "Traceability", "Coverage",
          "OpenQuestions", "ReviewFindings"]


def test_tag_paragraphs_uses_section_numbers():
    text, ids = tag_paragraphs("# 3.1 Đăng nhập\n\nĐoạn A\n\nĐoạn B\n\n## Khác\n\nĐoạn C")
    assert ids == ["§3.1-p1", "§3.1-p2", "§H2-p1"]
    assert "[§3.1-p2] Đoạn B" in text


def test_tag_paragraphs_with_spec_prefix(tmp_path):
    from testgen.preprocess import load_spec
    f = tmp_path / "a.md"
    f.write_text("# 3.1 X\n\nĐoạn A", encoding="utf-8")
    assert load_spec([f], id_prefix="LOGIN").paragraph_ids == ["§LOGIN.3.1-p1"]


def test_strict_schema_has_no_refs_and_is_closed():
    s = strict_schema(AnalysisResult)
    dumped = json.dumps(s)
    assert "$ref" not in dumped and "$defs" not in dumped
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


def test_normalize_assigns_criterion_ids_and_spec_prefix():
    r1, r2 = make_req("REQ-AUTH-001"), make_req("REQ-AUTH-002")
    r2.related_req_ids = ["REQ-AUTH-001"]
    a = AnalysisResult(requirements=[r1, r2], role_matrix=[], open_questions=[
        OpenQuestion(id="Q-001", question="?", source_refs=[], impacted_req_ids=["REQ-AUTH-002"])])
    analyzer.normalize(a, "LOGIN")
    assert [r.id for r in a.requirements] == ["REQ-LOGIN-AUTH-001", "REQ-LOGIN-AUTH-002"]
    assert a.requirements[1].related_req_ids == ["REQ-LOGIN-AUTH-001"]
    assert a.requirements[0].business_rules[0].id == "BR-LOGIN-AUTH-001-1"
    assert a.requirements[0].acceptance_criteria[0].id == "AC-LOGIN-AUTH-001-1"
    assert a.open_questions[0].id == "Q-LOGIN-001"
    assert a.open_questions[0].impacted_req_ids == ["REQ-LOGIN-AUTH-002"]
    analyzer.normalize(a, "LOGIN")  # chạy lại không thêm prefix lần hai
    assert a.requirements[0].id == "REQ-LOGIN-AUTH-001"


def test_designer_fixes_bad_and_duplicate_tc_ids():
    d = DesignResult(req_id="REQ-AUTH-001", not_applicable=[], test_cases=[
        make_tc("TC-AUTH-001-01", "happy"), make_tc("TC-AUTH-001-01", "negative"), make_tc("XYZ", "boundary")])
    designer._fix_tc_ids("REQ-AUTH-001", d)
    assert [tc.id for tc in d.test_cases] == ["TC-AUTH-001-01", "TC-AUTH-001-02", "TC-AUTH-001-03"]


def _analysis():
    return analyzer.normalize(AnalysisResult(requirements=[make_req()], role_matrix=[], open_questions=[]))


def test_checks_flag_missing_types_unknown_req_and_uncovered_criteria():
    analysis = _analysis()
    design = DesignResult(
        req_id="REQ-AUTH-001",
        test_cases=[make_tc("TC-AUTH-001-01", "happy", covers=["BR-AUTH-001-1", "AC-NOPE-1"]),
                    make_tc("TC-X-01", "negative", req="REQ-NOPE-001")],
        not_applicable=[NotApplicable(type="exception", reason="n/a")],
    )
    f = checks.run_checks(analysis, [design], ["§3.1-p1"])
    details = [x.detail for x in f]
    missing = next(x for x in f if x.kind == FindingKind.missing_coverage and "Thiếu loại" in x.detail)
    assert "boundary" in missing.detail and "exception" not in missing.detail
    assert any("REQ-NOPE-001" in d for d in details)                      # trỏ requirement không tồn tại
    assert any("AC-AUTH-001-1" in d and "chưa có test case" in d for d in details)  # AC chưa phủ
    assert any("AC-NOPE-1" in d for d in details)                          # covers không tồn tại


def test_compute_coverage_counts_and_stable_gap_ids():
    analysis = _analysis()
    tcs = [make_tc("TC-AUTH-001-01", "happy", covers=["BR-AUTH-001-1"])]
    cov = checks.compute_coverage(analysis, tcs, ["§3.1-p1", "§3.1-p2"])
    assert (cov.stats.criteria, cov.stats.criteria_covered) == (2, 1)
    assert (cov.stats.paragraphs, cov.stats.paragraphs_referenced) == (2, 1)
    assert {g.id for g in cov.gaps} == {"GAP-AC-AUTH-001-1", "GAP-§3.1-p2"}
    assert {g.kind for g in cov.gaps} == {GapKind.uncovered_criterion, GapKind.unreferenced_paragraph}


def test_pipeline_end_to_end_offline(tmp_path, fake_llm, cfg, monkeypatch):
    bundle = pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)

    assert [a for a, _ in fake_llm.calls] == ["analyzer", "designer", "reviewer", "coverage"]
    assert len(bundle.all_test_cases()) == 5
    assert bundle.coverage.stats.criteria_covered == 2
    llm_gap = next(g for g in bundle.coverage.gaps if g.kind == GapKind.missing_scenario)
    assert llm_gap.id == "GAP-S001" and llm_gap.req_ids == []  # ID do code đánh, req không tồn tại bị bỏ
    wb = load_workbook(tmp_path / "testcases.xlsx")
    assert wb.sheetnames == SHEETS
    assert wb["Traceability"]["C2"].value == 5
    assert (tmp_path / "checklist.md").exists()
    assert json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))["status"] == "done"

    # Chạy lại: mọi bước được bỏ qua nhờ manifest
    fake_llm.calls.clear()
    pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)
    assert fake_llm.calls == []

    # Đổi hướng dẫn Designer: chạy lại từ Designer trở đi, không chạy lại Analyzer
    monkeypatch.setattr(designer, "INSTRUCTIONS", designer.INSTRUCTIONS + "\n- quy tắc mới")
    pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)
    assert [a for a, _ in fake_llm.calls] == ["designer", "reviewer", "coverage"]


def test_pipeline_records_failure_in_manifest(tmp_path, fake_llm, cfg):
    spec = tmp_path / "bad.md"
    spec.write_text("# 1 X\n\nFAIL_ME", encoding="utf-8")
    run_dir = tmp_path / "run"
    try:
        pipeline.run([spec], run_dir, cfg)
    except RuntimeError:
        pass
    m = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    assert m["status"] == "failed" and "lỗi giả lập" in m["error"]


def test_export_backs_up_excel_edited_after_last_export(tmp_path, fake_llm, cfg):
    pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)
    xlsx = tmp_path / "testcases.xlsx"
    st = xlsx.stat()
    os.utime(xlsx, (st.st_atime, st.st_mtime + 60))  # giả lập QA vừa sửa file
    pipeline.export(tmp_path)
    assert len(list(tmp_path.glob("testcases.*.bak.xlsx"))) == 1
    pipeline.export(tmp_path)  # không sửa gì thêm: không sao lưu nữa
    assert len(list(tmp_path.glob("testcases.*.bak.xlsx"))) == 1
