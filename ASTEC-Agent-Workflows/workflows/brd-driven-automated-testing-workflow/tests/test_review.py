"""Vòng duyệt: export -> QA sửa Excel -> import -> approve (không gọi API)."""
from __future__ import annotations

import json

import pytest
from openpyxl import load_workbook

from testgen import pipeline, review
from testgen.review import ReviewImportError, parse_steps
from testgen.agents.exporter import format_steps
from conftest import make_tc


@pytest.fixture
def run_dir(tmp_path, fake_llm, cfg):
    pipeline.run([cfg.samples_dir / "login_spec.md"], tmp_path, cfg)
    return tmp_path


def _edit(xlsx, sheet, fn):
    wb = load_workbook(xlsx)
    ws = wb[sheet]
    col = {c.value: i + 1 for i, c in enumerate(ws[1])}
    fn(ws, col)
    wb.save(xlsx)


def _approve_all(ws, col):
    for r in range(2, ws.max_row + 1):
        if ws.cell(r, col["TC ID"]).value:
            ws.cell(r, col["Trạng thái duyệt"]).value = "Đã duyệt"
            exp = ws.cell(r, col["Kết quả mong đợi"])
            exp.value = exp.value.replace("[CẦN XÁC NHẬN] ", "Hiện thông báo 'Sai mật khẩu'")


def test_steps_roundtrip():
    tc = make_tc("TC-1", "happy")
    tc.steps[0].action = "Nhập email\nrồi bấm Đăng nhập"
    tc.steps[0].expected = "Vào trang chủ"
    assert parse_steps(format_steps(tc)) == [type(tc.steps[0])(action="Nhập email rồi bấm Đăng nhập",
                                                               expected="Vào trang chủ")]


def test_gate_blocks_until_review_complete_then_approves(run_dir):
    xlsx = run_dir / "testcases.xlsx"
    assert "Chưa import" in review.check_gate(run_dir).blockers[0]

    # Lần 1: import nguyên trạng -> mọi điều kiện đều chưa đạt
    review.import_review(run_dir)
    text = "\n".join(review.check_gate(run_dir).blockers)
    assert "chưa duyệt (5)" in text and "Câu hỏi mở" in text and "GAP-S001" in text

    # Lần 2: duyệt hết nhưng quên sửa [CẦN XÁC NHẬN] ở một case
    def approve_but_keep_marker(ws, col):
        for r in range(2, ws.max_row + 1):
            ws.cell(r, col["Trạng thái duyệt"]).value = "Đã duyệt"
    _edit(xlsx, "TestCases", approve_but_keep_marker)
    review.import_review(run_dir)
    assert any("CẦN XÁC NHẬN" in b for b in review.check_gate(run_dir).blockers)

    # Lần 3: export lại (giữ trạng thái đã duyệt), QA sửa nốt, thêm 1 case mới, trả lời câu hỏi, quyết định gap
    pipeline.export(run_dir)
    wb = load_workbook(xlsx)
    assert wb["TestCases"]["M2"].value == "Đã duyệt"  # trạng thái được điền sẵn
    _edit(xlsx, "TestCases", _approve_all)

    def add_case(ws, col):
        r = ws.max_row + 1
        vals = {"TC ID": "TC-AUTH-001-90", "Requirement": "REQ-AUTH-001", "Tiêu đề": "Khóa sau 5 lần sai",
                "Loại": "negative", "Ưu tiên": "high", "Phủ (BR/AC)": "BR-AUTH-001-1",
                "Các bước": "1. Nhập sai 5 lần  → Báo lỗi\n2. Nhập đúng", "Kết quả mong đợi": "Tài khoản bị khóa",
                "Trạng thái duyệt": "Đã duyệt"}
        for k, v in vals.items():
            ws.cell(r, col[k]).value = v
    _edit(xlsx, "TestCases", add_case)
    _edit(xlsx, "OpenQuestions", lambda ws, col: setattr(ws.cell(2, col["Trả lời (BA)"]), "value", "Sai mật khẩu"))

    def decide(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, col["Mức độ"]).value == "major":
                ws.cell(r, col["Quyết định QA"]).value = "Đã bổ sung TC"
    _edit(xlsx, "Coverage", decide)

    summary = review.import_review(run_dir)
    assert summary["added"] == ["TC-AUTH-001-90"] and "TC-AUTH-001-02" in summary["changed"]
    assert review.check_gate(run_dir).blockers == []

    gate, path = review.approve(run_dir, "QA Lead")
    assert path.name == "approved_spec_v1.json"
    spec = json.loads(path.read_text(encoding="utf-8"))
    assert spec["approved_by"] == "QA Lead" and len(spec["test_cases"]) == 6
    assert spec["answers"] == {"Q-001": "Sai mật khẩu"}
    assert (run_dir / "approved" / "approved_spec_v1.xlsx").exists()

    # Duyệt lại khi không có thay đổi: không tạo version mới
    assert review.approve(run_dir, "QA Lead")[1] is None

    # Loại một case rồi duyệt lại: version 2, bản v1 giữ nguyên
    def reject_new(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, col["TC ID"]).value == "TC-AUTH-001-90":
                ws.cell(r, col["Trạng thái duyệt"]).value = "Loại bỏ"
    _edit(xlsx, "TestCases", reject_new)
    review.import_review(run_dir)
    _, path2 = review.approve(run_dir, "QA Lead")
    assert path2.name == "approved_spec_v2.json"
    assert len(json.loads(path2.read_text(encoding="utf-8"))["test_cases"]) == 5
    assert len(json.loads(path.read_text(encoding="utf-8"))["test_cases"]) == 6


def test_recomputed_gap_requires_waiver_not_just_claim(run_dir):
    """Bỏ case duy nhất phủ BR/AC: gap tính lại bằng code; ghi 'Đã bổ sung TC' không đủ, phải thật sự phủ."""
    xlsx = run_dir / "testcases.xlsx"
    _edit(xlsx, "TestCases", _approve_all)

    def drop_covers(ws, col):
        ws.cell(2, col["Phủ (BR/AC)"]).value = ""
    _edit(xlsx, "TestCases", drop_covers)
    _edit(xlsx, "OpenQuestions", lambda ws, col: setattr(ws.cell(2, col["Trả lời (BA)"]), "value", "x"))
    review.import_review(run_dir)
    blockers = "\n".join(review.check_gate(run_dir).blockers)
    assert "GAP-AC-AUTH-001-1" in blockers and "GAP-BR-AUTH-001-1" in blockers


def test_import_errors_write_nothing(run_dir):
    xlsx = run_dir / "testcases.xlsx"

    def break_rows(ws, col):
        ws.cell(2, col["Trạng thái duyệt"]).value = "duyệt đại"
        ws.cell(3, col["Requirement"]).value = "REQ-KHONG-CO"
    _edit(xlsx, "TestCases", break_rows)
    with pytest.raises(ReviewImportError) as e:
        review.import_review(run_dir)
    assert len(e.value.errors) == 2
    assert not (run_dir / "review.json").exists()


def test_deleted_rows_become_rejected(run_dir):
    _edit(run_dir / "testcases.xlsx", "TestCases", lambda ws, col: ws.delete_rows(2))
    summary = review.import_review(run_dir)
    assert summary["removed_from_excel"] == ["TC-AUTH-001-01"]
    state = json.loads((run_dir / "review.json").read_text(encoding="utf-8"))
    assert state["test_cases"]["TC-AUTH-001-01"]["status"] == "rejected"


def test_review_becomes_stale_when_bundle_changes(run_dir):
    _edit(run_dir / "testcases.xlsx", "TestCases", _approve_all)
    review.import_review(run_dir)
    b = run_dir / "bundle.json"
    b.write_text(b.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert any("đã thay đổi" in x for x in review.check_gate(run_dir).blockers)
