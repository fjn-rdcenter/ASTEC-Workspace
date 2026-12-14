"""Test rtkit bằng unittest thuần. Chạy: python -m unittest tests/test_rtkit.py
(cần openpyxl; test `run` dùng RUNTC_ROBOT_PYTHON hoặc sys.executable nếu có robot)."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import rtkit  # noqa: E402

REAL = Path(r"C:\Users\nam-lyt\.claude\jobs\16eaee29\tmp\testcases-excel.xlsx")
ROBOT_PY = os.environ.get("RUNTC_ROBOT_PYTHON") or r"D:\Documents\Test\astec-robot\venv\Scripts\python.exe"

HEADER = ["TC ID", "Requirement", "Tiêu đề", "Loại", "Ưu tiên", "Kỹ thuật", "Phủ (BR/AC)", "Tiền điều kiện",
          "Dữ liệu test", "Các bước", "Kết quả mong đợi", "Nguồn", "Trạng thái duyệt", "Ghi chú QA lead"]


def call(*argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = rtkit.main([str(a) for a in argv])
    out = buf.getvalue().strip().splitlines()
    assert len(out) == 1, out
    return code, json.loads(out[0])


def make_xlsx(path, with_checklist=True):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "TestCases"
    ws.append(HEADER)

    def row(i, steps, exp, extra=""):
        r = [None] * len(HEADER)
        r[0], r[1], r[2] = i, "REQ-1", "Tiêu đề " + i
        r[7], r[8], r[9], r[10] = "Mở file" + extra, "x=1", steps, exp
        return r
    ws.append(row("TC-A-01", "1. Mở file → thấy file\n2. Gõ chữ\n   vào ô A1 → ô có chữ\n3. Lưu", "OK"))
    ws.append(row("TC-A-02", "1. Làm gì đó", "Hiển thị [CẦN XÁC NHẬN] giá trị"))
    ws.append(row("TC-B-01", "1. Bước", "Xong"))
    if with_checklist:
        cl = wb.create_sheet("Checklist")
        cl.append(["Module", "Requirement", "TC ID", "Mục kiểm tra", "Mong đợi", "Đạt (Y/N)"])
        cl.append(["M", "REQ-1", "TC-A-01", "Tiêu đề TC-A-01", "OK", None])
    wb.create_sheet("Other")["A1"] = "keep"
    wb.save(path)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.xlsx = self.tmp / "tc.xlsx"
        make_xlsx(self.xlsx)


class TestParse(Base):
    def test_steps_multiline_and_arrow_missing(self):
        code, r = call("list", self.xlsx, "--select", "TC-A-01")
        self.assertEqual(code, 0)
        steps = r["tcs"][0]["steps"]
        self.assertEqual([s["n"] for s in steps], [1, 2, 3])
        self.assertEqual(steps[1]["action"], "Gõ chữ\nvào ô A1")
        self.assertEqual(steps[1]["expected"], "ô có chữ")
        self.assertEqual(steps[2]["expected"], "")

    def test_select_and_confirm(self):
        _, r = call("list", self.xlsx)
        self.assertEqual(len(r["tcs"]), 3)
        _, r = call("list", self.xlsx, "--select", "TC-A")
        self.assertEqual([t["id"] for t in r["tcs"]], ["TC-A-01", "TC-A-02"])
        self.assertFalse(r["tcs"][0]["needs_confirmation"])
        self.assertTrue(r["tcs"][1]["needs_confirmation"])

    def test_bundle(self):
        b = self.tmp / "reviewed_bundle.json"
        b.write_text(json.dumps({"designs": [{"test_cases": [{
            "id": "X-1", "title": "t", "preconditions": ["a", "b"], "test_data": "d",
            "steps": [{"action": "A", "expected": "E"}], "expected_result": "[CẦN XÁC NHẬN] z"}]}]},
            ensure_ascii=False), encoding="utf-8")
        _, r = call("list", b)
        t = r["tcs"][0]
        self.assertEqual(t["preconditions"], "a\nb")
        self.assertEqual(t["steps"][0], {"n": 1, "action": "A", "expected": "E"})
        self.assertTrue(t["needs_confirmation"])

    def test_error_json(self):
        code, r = call("list", self.tmp / "nope.xlsx")
        self.assertEqual(code, 1)
        self.assertFalse(r["ok"])
        code, r = call("bogus")
        self.assertEqual(code, 1)
        self.assertFalse(r["ok"])


class TestWorkspaceReport(Base):
    def init(self):
        _, r = call("init", self.xlsx)
        self.assertTrue(r["ok"])
        return Path(r["workspace"]), r

    def test_init_set_status(self):
        ws, r = self.init()
        self.assertEqual(r["tc_count"], 3)
        self.assertTrue(any(Path(r["backup"]).glob("tc.xlsx")))
        call("set", ws, "TC-A-01", "--status", "PASS_HEALED", "--heal", "đổi locator")
        _, r = call("set", ws, "TC-A-01", "--status", "PASS_HEALED", "--heal", "thêm wait", "--note", "n")
        self.assertEqual(r["entry"]["attempts"], 2)
        call("set", ws, "TC-A-02", "--status", "NEEDS_REVIEW", "--inferred", "giá trị 5")
        _, r = call("status", ws)
        self.assertEqual(r["counts"]["PASS_HEALED"], 1)
        self.assertEqual(r["counts"]["NEEDS_REVIEW"], 1)
        code, r = call("set", ws, "TC-A-01", "--status", "WRONG")
        self.assertEqual(code, 1)

    def test_report_fills_checklist(self):
        ws, _ = self.init()
        call("set", ws, "TC-A-01", "--status", "PASS")
        call("set", ws, "TC-A-02", "--status", "FAIL_BUG", "--note", "sai")
        call("set", ws, "TC-B-01", "--status", "BLOCKED", "--note", "thiếu tiền điều kiện")
        code, r = call("report", ws, self.xlsx)
        self.assertEqual(code, 0, r)
        out = ws.parent
        md = (out / "runtc_report.md").read_text(encoding="utf-8")
        self.assertIn("TC-B-01", md)
        self.assertEqual(len(json.loads((out / "runtc_report.json").read_text(encoding="utf-8"))["tcs"]), 3)
        wb = openpyxl.load_workbook(self.xlsx)
        self.assertEqual(wb.sheetnames, ["TestCases", "Checklist", "Other"])
        cl = {row[2]: row for row in wb["Checklist"].iter_rows(min_row=2, values_only=True)}
        self.assertEqual(cl["TC-A-01"][5], "Y")
        self.assertEqual(cl["TC-A-02"][5], "N")
        self.assertEqual(cl["TC-B-01"][5], "N/A")
        self.assertEqual(cl["TC-B-01"][3], "Tiêu đề TC-B-01")
        self.assertEqual(len(cl), 3)

    def test_lock(self):
        ws, _ = self.init()
        call("set", ws, "TC-A-01", "--status", "PASS")
        (self.tmp / "~$tc.xlsx").write_bytes(b"x")
        code, r = call("report", ws, self.xlsx)
        self.assertEqual(code, 1)
        self.assertFalse(r["ok"])
        self.assertTrue(r["locked"])

    def test_empty_checklist_sheet(self):
        wb = openpyxl.load_workbook(self.xlsx)
        del wb["Checklist"]
        wb.create_sheet("Checklist")
        wb.save(self.xlsx)
        ws, _ = self.init()
        call("set", ws, "TC-B-01", "--status", "PASS")
        code, r = call("report", ws, self.xlsx)
        self.assertEqual(code, 0, r)
        rows = list(openpyxl.load_workbook(self.xlsx)["Checklist"].iter_rows(values_only=True))
        self.assertEqual(rows[1][2], "TC-B-01")
        self.assertEqual(rows[1][5], "Y")

    @unittest.skipUnless(REAL.is_file(), "không có file test thật")
    def test_real_file(self):
        p = self.tmp / "real.xlsx"
        shutil.copy(REAL, p)
        _, r = call("list", p)
        self.assertEqual(len(r["tcs"]), 20)


@unittest.skipUnless(Path(ROBOT_PY).is_file(), "không có python có robot")
class TestRun(Base):
    def test_run(self):
        os.environ["RUNTC_ROBOT_PYTHON"] = ROBOT_PY
        self.addCleanup(os.environ.pop, "RUNTC_ROBOT_PYTHON", None)
        _, r = call("init", self.xlsx)
        ws = Path(r["workspace"])
        _, r = call("run", ws, "TC-NONE")
        self.assertTrue(r["ok"] and r["missing"])
        (ws / "tests" / "TC-A-01.robot").write_text(
            "*** Test Cases ***\nOk\n    Log    hi\n", encoding="utf-8")
        (ws / "tests" / "TC-A-02.robot").write_text(
            "*** Test Cases ***\nBad\n    Should Be Equal    1    2    giá trị sai\n", encoding="utf-8")
        _, r = call("run", ws, "TC-A-01")
        self.assertTrue(r["passed"], r)
        self.assertEqual(r["failures"], [])
        _, r = call("run", ws, "TC-A-02")
        self.assertFalse(r["passed"])
        self.assertEqual(r["failures"][0]["test"], "Bad")
        self.assertIn("BuiltIn.Should Be Equal", r["failures"][0]["keyword"])
        self.assertIn("giá trị sai", r["failures"][0]["message"])
        self.assertTrue(Path(r["output_xml"]).is_file())


class TestWrapper(unittest.TestCase):
    def test_missing_openpyxl_message(self):
        wrapper = Path(__file__).resolve().parent.parent / "bin" / "rtkit"
        bash = shutil.which("bash")
        if not bash or not wrapper.is_file():
            self.skipTest("không có bash")
        venv = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, venv, True)
        r = subprocess.run([bash, str(wrapper), "status", "x"], capture_output=True, text=True,
                           encoding="utf-8", env=dict(os.environ, RUNTC_VENV=str(venv).replace("\\", "/")))
        data = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertFalse(data["ok"])


if __name__ == "__main__":
    unittest.main()
