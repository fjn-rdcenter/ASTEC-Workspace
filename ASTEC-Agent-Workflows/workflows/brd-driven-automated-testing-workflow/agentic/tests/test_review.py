"""Vòng duyệt (chép từ legacy test_review.py): next -> Excel -> QA sửa -> import -> approve. Không gọi LLM."""
from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from openpyxl import load_workbook

from test_tgkit import cfg, drive, fake_agent, run_dir  # noqa: F401  (fixture dùng chung)
from tgkit import cli, review
from tgkit.exporter import format_steps
from tgkit.review import ReviewImportError, parse_steps
from tgkit.run import Run
from tgkit.schemas import TestCase, TestStep
from tgkit.state import next_action

N_TC = 11   # fake_agent: 6 case AUTH (gồm 1 case bổ sung theo finding) + 5 case PROFILE


def agent_major_gap(pack: dict) -> dict:
    out = fake_agent(pack)
    if pack["agent"] == "testgen:coverage-analyst":
        out["gaps"][0]["severity"] = "major"
    return out


def _await(run_dir: Path, cfg) -> dict:  # noqa: F811
    """`tgkit next` như CLI: tới cổng duyệt thì tự xuất Excel và kèm tình trạng duyệt."""
    res = next_action(Run(run_dir), cfg)
    assert res["action"] == "await_approval", res
    return review.on_await_approval(run_dir, res)


@pytest.fixture
def rdir(run_dir, cfg) -> Path:  # noqa: F811
    drive(run_dir, cfg, agent=agent_major_gap)
    _await(run_dir, cfg)
    return run_dir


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
            exp.value = exp.value.replace("[CẦN XÁC NHẬN] ", "Hiện ")


def _answer_and_decide(xlsx):
    _edit(xlsx, "OpenQuestions", lambda ws, col: setattr(ws.cell(2, col["Trả lời (BA)"]), "value", "Sai mật khẩu"))

    def decide(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, col["Mức độ"]).value == "major":
                ws.cell(r, col["Quyết định QA"]).value = "Đã bổ sung TC"
    _edit(xlsx, "Coverage", decide)


def test_steps_roundtrip():
    tc = TestCase(id="TC-1", title="t", req_ids=["REQ-A-001"], covers=[], type="happy", priority="high",
                  technique="EP", preconditions=[], test_data=[], expected_result="OK", source_refs=[],
                  steps=[TestStep(action="Nhập email\nrồi bấm Đăng nhập", expected="Vào trang chủ")])
    assert parse_steps(format_steps(tc)) == [TestStep(action="Nhập email rồi bấm Đăng nhập", expected="Vào trang chủ")]
    # Khoảng trắng trong dữ liệu test được giữ nguyên (legacy gộp lại -> import báo case "đã sửa")
    tc.steps = [TestStep(action="Nhập Họ tên = '   ' và '  An  '", expected="")]
    assert parse_steps(format_steps(tc)) == tc.steps


def test_next_exports_excel_once(rdir, cfg):  # noqa: F811
    xlsx = rdir / "testcases.xlsx"
    assert xlsx.exists() and (rdir / "checklist.md").exists()
    wb = load_workbook(xlsx)
    assert wb.sheetnames == ["Summary", "Requirements", "TestCases", "Checklist", "Traceability", "Coverage",
                             "OpenQuestions", "ReviewFindings"]
    assert wb["TestCases"].max_row == N_TC + 1
    res = _await(rdir, cfg)
    assert "exported" not in res                   # bundle không đổi: không xuất lại, không đè file QA đang sửa
    assert res["review"]["blockers"][0].startswith("Chưa import")


def test_gate_blocks_until_review_complete_then_approves(rdir, cfg):  # noqa: F811
    xlsx = rdir / "testcases.xlsx"

    # Lần 1: import nguyên trạng -> mọi điều kiện đều chưa đạt
    review.import_review(rdir)
    text = "\n".join(review.check_gate(rdir).blockers)
    assert f"chưa duyệt ({N_TC})" in text and "Câu hỏi mở" in text and "GAP-S001" in text

    # Lần 2: duyệt hết nhưng quên sửa [CẦN XÁC NHẬN]
    def approve_but_keep_marker(ws, col):
        for r in range(2, ws.max_row + 1):
            ws.cell(r, col["Trạng thái duyệt"]).value = "Đã duyệt"
    _edit(xlsx, "TestCases", approve_but_keep_marker)
    review.import_review(rdir)
    assert any("CẦN XÁC NHẬN" in b for b in review.check_gate(rdir).blockers)

    # Lần 3: export lại (giữ trạng thái đã duyệt), QA sửa nốt, thêm 1 case, trả lời câu hỏi, quyết định gap
    review.export(rdir)
    ws = load_workbook(xlsx)["TestCases"]
    col = {c.value: i + 1 for i, c in enumerate(ws[1])}
    assert ws.cell(2, col["Trạng thái duyệt"]).value == "Đã duyệt"   # trạng thái được điền sẵn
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
    _answer_and_decide(xlsx)

    summary = review.import_review(rdir)
    assert summary["added"] == ["TC-AUTH-001-90"] and "TC-AUTH-001-02" in summary["changed"]
    assert review.check_gate(rdir).blockers == []
    assert _await(rdir, cfg)["action"] == "await_approval"    # đạt điều kiện nhưng chưa ai duyệt

    gate, path = review.approve(rdir, "QA Lead")
    assert path.name == "approved_spec_v1.json"
    spec = json.loads(path.read_text(encoding="utf-8"))
    assert spec["approved_by"] == "QA Lead" and len(spec["test_cases"]) == N_TC + 1
    assert spec["answers"] == {"Q-001": "Sai mật khẩu"}
    assert (rdir / "approved" / "approved_spec_v1.xlsx").exists()
    res = _await(rdir, cfg)
    assert res["action"] == "approved" and res["review"]["approved"]["version"] == 1

    # Duyệt lại khi không có thay đổi: không tạo version mới
    assert review.approve(rdir, "QA Lead")[1] is None

    # Loại một case rồi duyệt lại: version 2, bản v1 giữ nguyên
    def reject_new(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, col["TC ID"]).value == "TC-AUTH-001-90":
                ws.cell(r, col["Trạng thái duyệt"]).value = "Loại bỏ"
    _edit(xlsx, "TestCases", reject_new)
    review.import_review(rdir)
    _, path2 = review.approve(rdir, "QA Lead")
    assert path2.name == "approved_spec_v2.json"
    assert len(json.loads(path2.read_text(encoding="utf-8"))["test_cases"]) == N_TC
    assert len(json.loads(path.read_text(encoding="utf-8"))["test_cases"]) == N_TC + 1


def test_recomputed_gap_requires_real_coverage(rdir):
    """Bỏ hết case phủ BR/AC của một requirement: gap tính lại bằng code; 'Đã bổ sung TC' không đủ."""
    xlsx = rdir / "testcases.xlsx"
    _edit(xlsx, "TestCases", _approve_all)

    def drop_profile_covers(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, col["Requirement"]).value == "REQ-PROFILE-001":
                ws.cell(r, col["Phủ (BR/AC)"]).value = ""
    _edit(xlsx, "TestCases", drop_profile_covers)
    _answer_and_decide(xlsx)
    review.import_review(rdir)
    blockers = "\n".join(review.check_gate(rdir).blockers)
    assert "GAP-BR-PROFILE-001-1" in blockers and "GAP-AC-PROFILE-001-1" in blockers
    assert "GAP-S001" not in blockers


def test_recomputed_gap_listed_in_coverage_and_waivable(rdir):
    """Gap tính lại bằng code phải nằm trong sheet Coverage để QA ghi 'Chấp nhận bỏ qua' ngay trong Excel."""
    xlsx = rdir / "testcases.xlsx"
    _edit(xlsx, "TestCases", _approve_all)

    def drop_profile_covers(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, col["Requirement"]).value == "REQ-PROFILE-001":
                ws.cell(r, col["Phủ (BR/AC)"]).value = ""
    _edit(xlsx, "TestCases", drop_profile_covers)
    _answer_and_decide(xlsx)
    review.import_review(rdir)
    review.export(rdir)

    gap_ids = {"GAP-BR-PROFILE-001-1", "GAP-AC-PROFILE-001-1"}
    ws = load_workbook(xlsx)["Coverage"]
    assert gap_ids <= {ws.cell(r, 1).value for r in range(2, ws.max_row + 1)}

    def waive(ws, col):
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, 1).value in gap_ids:
                ws.cell(r, col["Quyết định QA"]).value = "Chấp nhận bỏ qua"
                ws.cell(r, col["Ghi chú QA"]).value = "Không kiểm thử hồ sơ ở đợt này"
    _edit(xlsx, "Coverage", waive)
    review.import_review(rdir)
    blockers = "\n".join(review.check_gate(rdir).blockers)
    assert not any(g in blockers for g in gap_ids)


def test_import_errors_write_nothing(rdir):
    def break_rows(ws, col):
        ws.cell(2, col["Trạng thái duyệt"]).value = "duyệt đại"
        ws.cell(3, col["Requirement"]).value = "REQ-KHONG-CO"
    _edit(rdir / "testcases.xlsx", "TestCases", break_rows)
    with pytest.raises(ReviewImportError) as e:
        review.import_review(rdir)
    assert len(e.value.errors) == 2
    assert not (rdir / "review.json").exists()


def test_deleted_rows_become_rejected(rdir):
    _edit(rdir / "testcases.xlsx", "TestCases", lambda ws, col: ws.delete_rows(2))
    summary = review.import_review(rdir)
    assert summary["removed_from_excel"] == ["TC-AUTH-001-01"]
    state = json.loads((rdir / "review.json").read_text(encoding="utf-8"))
    assert state["test_cases"]["TC-AUTH-001-01"]["status"] == "rejected"


def test_bundle_change_makes_review_stale_and_reexports_with_backup(rdir, cfg):  # noqa: F811
    xlsx = rdir / "testcases.xlsx"
    _edit(xlsx, "TestCases", _approve_all)
    review.import_review(rdir)
    b = rdir / "bundle.json"
    b.write_text(b.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert any("đã thay đổi" in x for x in review.check_gate(rdir).blockers)

    # QA đang sửa Excel (chưa import) thì bundle đổi: xuất lại nhưng sao lưu bản của QA
    st = xlsx.stat()
    os.utime(xlsx, (st.st_atime, st.st_mtime + 10))
    res = review.on_await_approval(rdir, {"action": "await_approval"})
    assert "backup" in res["exported"] and Path(res["exported"]["backup"]).exists()


def test_cli_approve(rdir, capsys):
    assert cli.main(["approve", str(rdir), "--check"]) == 1
    out = json.loads(capsys.readouterr().out)
    assert out["ok"] is False and out["blockers"]
    assert cli.main(["approve", str(rdir), "--by", "QA"]) == 1
    capsys.readouterr()

    xlsx = rdir / "testcases.xlsx"
    _edit(xlsx, "TestCases", _approve_all)
    _answer_and_decide(xlsx)
    assert cli.main(["import", str(rdir)]) == 0
    assert json.loads(capsys.readouterr().out)["blockers"] == []
    assert cli.main(["approve", str(rdir), "--by", "QA"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["created"] and out["version"] == 1 and out["test_cases"] == N_TC
    assert cli.main(["approve", str(rdir), "--by", "QA"]) == 0
    assert json.loads(capsys.readouterr().out)["created"] is False


def test_cli_import_error_lists_rows(rdir, capsys):
    _edit(rdir / "testcases.xlsx", "TestCases",
          lambda ws, col: setattr(ws.cell(2, col["Trạng thái duyệt"]), "value", "??"))
    assert cli.main(["import", str(rdir)]) == 1
    out = json.loads(capsys.readouterr().out)
    assert out["ok"] is False and "dòng 2" in out["errors"][0]
