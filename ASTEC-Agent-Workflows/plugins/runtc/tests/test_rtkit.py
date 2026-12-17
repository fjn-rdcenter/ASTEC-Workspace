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

REAL = Path(os.environ.get("RUNTC_REAL_XLSX") or "__no_real_file__")  # file test case thật (tuỳ chọn)
ROBOT_PY = os.environ.get("RUNTC_ROBOT_PYTHON") or sys.executable
HAS_ROBOT = Path(ROBOT_PY).is_file() and subprocess.run(
    [ROBOT_PY, "-c", "import robot"], capture_output=True).returncode == 0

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
        code, r = call("show", self.xlsx, "TC-A-01")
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
        _, r = call("show", b, "all")
        t = r["tcs"][0]
        self.assertEqual(t["preconditions"], "a\nb")
        self.assertEqual(t["steps"][0], {"n": 1, "action": "A", "expected": "E"})
        self.assertTrue(t["needs_confirmation"])

    def test_list_is_compact(self):
        _, r = call("list", self.xlsx)
        self.assertEqual(r["count"], 3)
        self.assertEqual(set(r["tcs"][0]), {"id", "title", "steps", "needs_confirmation"})
        self.assertEqual(r["tcs"][0]["steps"], 3)
        _, r = call("list", self.xlsx, "--limit", "1")
        self.assertEqual(len(r["tcs"]), 1)
        self.assertEqual(r["next_offset"], 1)
        _, r = call("list", self.xlsx, "--full")
        self.assertIn("expected_result", r["tcs"][0])

    def test_show_paging(self):
        _, r = call("show", self.xlsx, "all", "--limit", "2")
        self.assertEqual([t["id"] for t in r["tcs"]], ["TC-A-01", "TC-A-02"])
        self.assertEqual(r["next_offset"], 2)
        _, r = call("show", self.xlsx, "all", "--offset", "2", "--limit", "2")
        self.assertEqual([t["id"] for t in r["tcs"]], ["TC-B-01"])
        self.assertIsNone(r["next_offset"])

    def test_flow_groups(self):
        p = self.tmp / "flow.xlsx"
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "TestCases"
        ws.append(HEADER)
        for i, (cell, val) in enumerate([("B2", "abc"), ("C7", "xyz"), ("D3", "12345")], 1):
            r = [None] * len(HEADER)
            r[0], r[2] = f"TC-F-0{i}", "t"
            r[9] = f'1. Chọn ô {cell}, nhập "{val}". → ok\n2. Lưu file. → ok'
            ws.append(r)
        r = [None] * len(HEADER)
        r[0], r[2], r[9] = "TC-G-01", "t", "1. Đổi màu nền ô B2. → vàng"
        ws.append(r)
        wb.save(p)
        _, r = call("list", p)
        self.assertEqual(r["flow_groups"], [["TC-F-01", "TC-F-02", "TC-F-03"]])
        self.assertEqual(r["tcs_in_shared_flows"], 3)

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

    def test_set_many_and_mode(self):
        _, r = call("init", self.xlsx, "--mode", "repeat")
        ws = Path(r["workspace"])
        self.assertEqual(r["mode"], "repeat")
        self.assertEqual(r["existing_scripts_matching"], 0)
        (ws / "tests" / "TC-A-01.robot").write_text("x", encoding="utf-8")
        _, r = call("init", self.xlsx)
        self.assertEqual(r["mode"], "once")
        self.assertEqual(r["existing_scripts_matching"], 1)
        _, r = call("set", ws, "TC-A-02", "TC-B-01", "--status", "BLOCKED", "--note", "thiếu")
        self.assertEqual(r["tcs"], ["TC-A-02", "TC-B-01"])
        _, r = call("status", ws)
        self.assertEqual(r["counts"]["BLOCKED"], 2)
        _, r = call("report", ws, self.xlsx)
        self.assertEqual(r["mode"], "once")

    def test_usage_per_tc(self):
        tr = self.tmp / "t.jsonl"
        tr.write_text("", encoding="utf-8")
        os.environ["RUNTC_TRANSCRIPT"] = str(tr)
        self.addCleanup(os.environ.pop, "RUNTC_TRANSCRIPT", None)

        def msg(mid, inp, out, ts=None):
            ts = ts or rtkit.utcnow().isoformat().replace("+00:00", "Z")
            line = {"type": "assistant", "timestamp": ts, "message": {"id": mid, "usage": {
                "input_tokens": inp, "output_tokens": out, "cache_read_input_tokens": 0,
                "cache_creation_input_tokens": 0}}}
            with tr.open("a", encoding="utf-8") as f:
                f.write(json.dumps(line) + "\n")

        import time
        ws, _ = self.init()
        time.sleep(1.1)
        msg("m0", 50, 5)                       # chuẩn bị -> overhead
        time.sleep(1.1)
        call("begin", ws, "TC-A-01")
        time.sleep(1.1)
        msg("m1", 100, 10)
        msg("m1", 100, 10)                     # cùng message ghi 2 dòng -> chỉ tính 1 lần
        msg("m2", 30, 60)
        time.sleep(1.1)
        _, r = call("set", ws, "TC-A-01", "--status", "PASS")
        self.assertEqual(r["entry"]["usage"]["total_tokens"], 200)
        self.assertGreaterEqual(r["entry"]["seconds"], 1)
        time.sleep(1.1)
        msg("m3", 40, 0)                       # không begin -> tính từ mốc TC trước, chia đều 2 TC
        time.sleep(1.1)
        call("set", ws, "TC-A-02", "TC-B-01", "--status", "BLOCKED", "--note", "x")
        _, r = call("report", ws, self.xlsx)
        self.assertTrue(r["usage"]["measured"])
        self.assertEqual(r["usage"]["overhead_tokens"], 55)
        self.assertEqual(r["usage"]["run_total_tokens"], 295)
        per = {x["id"]: x for x in r["per_tc"]}
        self.assertEqual(per["TC-A-01"]["tokens"], 200)
        self.assertEqual(per["TC-A-02"]["tokens"], 20)
        self.assertEqual(per["TC-A-01"]["pct"], round(100 * 200 / 295, 1))
        code, r = call("report", ws, self.xlsx, "--save")
        self.assertEqual(code, 0, r)
        res = openpyxl.load_workbook(ws.parent / "runtc_report.xlsx")["Results"]
        hdr = [c.value for c in res[1]]
        row = [c.value for c in res[2]]
        self.assertEqual(row[hdr.index("Tổng token")], 200)

    def test_report_fills_checklist(self):
        ws, _ = self.init()
        call("set", ws, "TC-A-01", "--status", "PASS")
        call("set", ws, "TC-A-02", "--status", "FAIL_BUG", "--note", "sai")
        call("set", ws, "TC-B-01", "--status", "BLOCKED", "--note", "thiếu tiền điều kiện")
        before = sorted(p.name for p in ws.parent.iterdir())
        mtime = self.xlsx.stat().st_mtime_ns
        # Mặc định: chỉ trả tóm tắt, KHÔNG tạo file nào, không đụng file test case
        code, r = call("report", ws, self.xlsx)
        self.assertEqual(code, 0, r)
        self.assertFalse(r["saved"])
        self.assertEqual([i["id"] for i in r["issues"]], ["TC-A-02", "TC-B-01"])
        self.assertEqual(sorted(p.name for p in ws.parent.iterdir()), before)
        self.assertEqual(self.xlsx.stat().st_mtime_ns, mtime)
        # --save: đúng MỘT file kết quả xlsx + Checklist
        code, r = call("report", ws, self.xlsx, "--save")
        self.assertEqual(code, 0, r)
        out = ws.parent
        self.assertEqual(sorted(set(p.name for p in out.iterdir()) - set(before)), ["runtc_report.xlsx"])
        rep = openpyxl.load_workbook(out / "runtc_report.xlsx")
        self.assertEqual(rep.sheetnames, ["Summary", "Results"])
        self.assertEqual([row[0] for row in rep["Results"].iter_rows(min_row=2, values_only=True)],
                         ["TC-A-01", "TC-A-02", "TC-B-01"])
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
        code, r = call("report", ws, self.xlsx, "--save")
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
        code, r = call("report", ws, self.xlsx, "--save")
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


@unittest.skipUnless(HAS_ROBOT, "không có python có robot (đặt RUNTC_ROBOT_PYTHON)")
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
        # Log Robot không để lại file nào trong workspace
        self.assertFalse((ws / "results").exists())
        self.assertNotIn("output_xml", r)

    def test_screenshots_kept_only_for_failures(self):
        ws, _ = self.init_ws()
        shots = ws / "screenshots" / "TC-A-01"
        shots.mkdir(parents=True)
        (shots / "TC-A-01-1.png").write_bytes(b"x")
        call("set", ws, "TC-A-01", "--status", "FAIL_BUG", "--note", "sai")
        _, r = call("report", ws, self.xlsx)
        self.assertEqual(len(r["issues"][0]["screenshots"]), 1)
        call("set", ws, "TC-A-01", "--status", "PASS_HEALED", "--heal", "đổi locator")
        self.assertFalse(shots.exists())

    def init_ws(self):
        _, r = call("init", self.xlsx)
        return Path(r["workspace"]), r


def pid_alive(pid):
    if os.name == "nt":
        r = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True)
        return str(pid) in r.stdout
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


class TestTimeout(unittest.TestCase):
    def test_timeout_kills_process_tree(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        pidfile = tmp / "child.pid"
        child = tmp / "child.py"
        child.write_text("import time\ntime.sleep(120)\n", encoding="utf-8")
        parent = tmp / "parent.py"
        parent.write_text(
            "import subprocess, sys, time\n"
            f"c = subprocess.Popen([sys.executable, r'{child}'])\n"
            f"open(r'{pidfile}', 'w').write(str(c.pid))\n"
            "time.sleep(120)\n", encoding="utf-8")
        import time
        t0 = time.time()
        rc, out, err, timed_out = rtkit.run_with_timeout([sys.executable, str(parent)], str(tmp), dict(os.environ), 3)
        self.assertTrue(timed_out)
        self.assertIsNone(rc)
        self.assertLess(time.time() - t0, 30)
        self.assertTrue(pidfile.is_file())
        cpid = int(pidfile.read_text())
        time.sleep(1)
        self.assertFalse(pid_alive(cpid), "tiến trình con vẫn sống sau khi kill cây")

    def test_no_timeout_returns_output(self):
        rc, out, err, timed_out = rtkit.run_with_timeout(
            [sys.executable, "-c", "print('hi')"], None, dict(os.environ), 30)
        self.assertEqual((rc, out.strip(), timed_out), (0, "hi", False))


@unittest.skipUnless(HAS_ROBOT, "không có python có robot (đặt RUNTC_ROBOT_PYTHON)")
class TestRunGuards(Base):
    def setUp(self):
        super().setUp()
        os.environ["RUNTC_ROBOT_PYTHON"] = ROBOT_PY
        self.addCleanup(os.environ.pop, "RUNTC_ROBOT_PYTHON", None)
        _, r = call("init", self.xlsx)
        self.ws = Path(r["workspace"])

    def robot(self, tc, body):
        (self.ws / "tests" / (tc + ".robot")).write_text(body, encoding="utf-8")

    def test_run_timeout_json(self):
        self.robot("TC-A-01", "*** Test Cases ***\nSlow\n    Sleep    60s\n")
        _, r = call("run", self.ws, "TC-A-01", "--timeout", "5")
        self.assertTrue(r["ok"])
        self.assertFalse(r["passed"])
        self.assertTrue(r["timed_out"])
        self.assertEqual(r["timeout"], 5)
        self.assertIn("Quá thời gian", r["failures"][0]["message"])

    def test_max_runs(self):
        self.robot("TC-A-01", "*** Test Cases ***\nOk\n    Log    hi\n")
        for i in (1, 2):
            _, r = call("run", self.ws, "TC-A-01", "--max-runs", "2")
            self.assertTrue(r["ok"] and r["passed"])
            self.assertEqual(r["runs"], i)
        code, r = call("run", self.ws, "TC-A-01", "--max-runs", "2")
        self.assertEqual(code, 1)
        self.assertFalse(r["ok"])
        self.assertIn("NEEDS_REVIEW", r["message"])
        # TC khác không bị ảnh hưởng
        self.robot("TC-A-02", "*** Test Cases ***\nOk\n    Log    hi\n")
        _, r = call("run", self.ws, "TC-A-02", "--max-runs", "2")
        self.assertTrue(r["passed"])

    def test_verified_tracking(self):
        self.robot("TC-A-01", "*** Test Cases ***\nBad\n    Should Be Equal    1    2\n")
        _, r = call("run", self.ws, "TC-A-01")
        self.assertFalse(r["passed"])
        self.assertFalse(r["verified_before"])
        self.assertIn("lỗi SCRIPT", r["hint"])
        self.robot("TC-A-01", "*** Test Cases ***\nOk\n    Log    hi\n")
        _, r = call("run", self.ws, "TC-A-01")
        self.assertTrue(r["passed"])
        self.assertFalse(r["verified_before"])  # lần PASS đầu tiên: trước đó chưa verified
        self.assertTrue(r["script_changed_since_last_run"])
        _, r = call("run", self.ws, "TC-A-01")
        self.assertTrue(r["verified_before"])  # replay thật
        self.assertFalse(r["script_changed_since_last_run"])
        st = json.loads((self.ws / "state.json").read_text(encoding="utf-8"))
        self.assertTrue(st["scripts"]["TC-A-01"]["verified"])
        self.assertEqual(len(st["scripts"]["TC-A-01"]["hash"]), 64)

    def test_hash_covers_keywords(self):
        self.robot("TC-A-01", "*** Test Cases ***\nOk\n    Log    hi\n")
        h1 = rtkit.script_hash(self.ws, "TC-A-01")
        (self.ws / "keywords" / "x.resource").write_text("*** Keywords ***\nK\n    Log    1\n", encoding="utf-8")
        self.assertNotEqual(h1, rtkit.script_hash(self.ws, "TC-A-01"))

    def test_pass_becomes_healed_when_script_changed(self):
        self.robot("TC-A-01", "*** Test Cases ***\nBad\n    Should Be Equal    1    2\n")
        _, r = call("run", self.ws, "TC-A-01")
        self.assertFalse(r["passed"])
        self.robot("TC-A-01", "*** Test Cases ***\nOk\n    Log    hi\n")
        _, r = call("run", self.ws, "TC-A-01")
        self.assertTrue(r["passed"])
        _, r = call("set", self.ws, "TC-A-01", "--status", "PASS")
        self.assertEqual(r["entry"]["status"], "PASS_HEALED")
        self.assertEqual(r["auto_healed"], ["TC-A-01"])
        self.assertIn("script đổi sau lần chạy đầu", r["entry"]["heals"][0])

    def test_pass_stays_pass_when_script_unchanged(self):
        self.robot("TC-A-01", "*** Test Cases ***\nOk\n    Log    hi\n")
        call("run", self.ws, "TC-A-01")
        call("run", self.ws, "TC-A-01")
        _, r = call("set", self.ws, "TC-A-01", "--status", "PASS")
        self.assertEqual(r["entry"]["status"], "PASS")
        self.assertNotIn("auto_healed", r)
        # TC chưa từng run (khám phá trực tiếp) vẫn PASS
        _, r = call("set", self.ws, "TC-B-01", "--status", "PASS")
        self.assertEqual(r["entry"]["status"], "PASS")

    def test_failure_phase(self):
        self.robot("TC-A-01", "*** Test Cases ***\nS\n    [Setup]    Fail    tiền điều kiện sai\n    Log    x\n")
        _, r = call("run", self.ws, "TC-A-01")
        self.assertEqual(r["failures"][0]["phase"], "setup")
        self.assertIn("tiền điều kiện sai", r["failures"][0]["message"])
        self.robot("TC-A-02", "*** Test Cases ***\nB\n    [Setup]    Log    ok\n    Fail    thân sai\n")
        _, r = call("run", self.ws, "TC-A-02")
        self.assertEqual(r["failures"][0]["phase"], "body")
        self.robot("TC-B-01", "*** Test Cases ***\nT\n    Log    ok\n    [Teardown]    Fail    dọn sai\n")
        _, r = call("run", self.ws, "TC-B-01")
        self.assertEqual(r["failures"][0]["phase"], "teardown")
        self.robot("TC-A-03", "*** Settings ***\nSuite Setup    Fail    mở app lỗi\n*** Test Cases ***\nX\n    Log    ok\n")
        _, r = call("run", self.ws, "TC-A-03")
        self.assertEqual(r["failures"][0]["phase"], "setup")

    def test_init_copies_ps1(self):
        self.assertTrue((self.ws / "keywords" / "desktop.resource").is_file())
        self.assertTrue((self.ws / "keywords" / "desktop_foreground.ps1").is_file())
        self.assertTrue((self.ws / "keywords" / "excel.resource").is_file())


class TestAttemptsAndUsage(Base):
    def setUp(self):
        super().setUp()
        self.tr = self.tmp / "t.jsonl"
        self.tr.write_text("", encoding="utf-8")
        os.environ["RUNTC_TRANSCRIPT"] = str(self.tr)
        self.addCleanup(os.environ.pop, "RUNTC_TRANSCRIPT", None)

    def msg(self, mid, inp, out, model=None):
        ts = rtkit.utcnow().isoformat().replace("+00:00", "Z")
        m = {"id": mid, "usage": {"input_tokens": inp, "output_tokens": out,
                                  "cache_read_input_tokens": 1000, "cache_creation_input_tokens": 0}}
        if model:
            m["model"] = model
        with self.tr.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"type": "assistant", "timestamp": ts, "message": m}) + "\n")

    def test_set_accumulates_attempts(self):
        import time
        _, r = call("init", self.xlsx)
        ws = Path(r["workspace"])
        time.sleep(1.1)
        call("begin", ws, "TC-A-01")
        time.sleep(1.1)
        self.msg("m1", 10, 5, "haiku")
        time.sleep(1.1)
        _, r = call("set", ws, "TC-A-01", "--status", "ERROR", "--note", "lần 1")
        e1 = r["entry"]
        self.assertEqual(e1["attempts"], 1)
        self.assertEqual(e1["usage"]["total_tokens"], 1015)
        time.sleep(1.1)
        self.msg("m2", 20, 5, "sonnet")           # lần thử 2, không begin lại
        time.sleep(1.1)
        _, r = call("set", ws, "TC-A-01", "--status", "PASS_HEALED", "--heal", "đổi locator")
        e = r["entry"]
        self.assertEqual(e["attempts"], 2)
        self.assertEqual(len(e["attempts_log"]), 2)
        self.assertEqual([x["status"] for x in e["attempts_log"]], ["ERROR", "PASS_HEALED"])
        self.assertEqual(e["attempts_log"][1]["usage"]["total_tokens"], 1025)  # không tính trùng lần 1
        self.assertEqual(e["usage"]["total_tokens"], 2040)                      # tổng, không bị ghi đè
        self.assertAlmostEqual(e["seconds"], sum(x["seconds"] for x in e["attempts_log"]), places=1)
        self.assertEqual(set(e["usage"]["by_model"]), {"haiku", "sonnet"})
        # begin lại không làm mất số liệu cũ
        time.sleep(1.1)
        call("begin", ws, "TC-A-01")
        st = json.loads((ws / "state.json").read_text(encoding="utf-8"))
        self.assertEqual(st["tcs"]["TC-A-01"]["usage"]["total_tokens"], 2040)
        self.assertEqual(len(st["tcs"]["TC-A-01"]["attempts_log"]), 2)

    def test_run_total_and_overhead(self):
        import time
        _, r = call("init", self.xlsx)
        ws = Path(r["workspace"])
        time.sleep(1.1)
        self.msg("pre", 100, 0, "opus")            # chuẩn bị -> overhead
        time.sleep(1.1)
        call("begin", ws, "TC-A-01")
        time.sleep(1.1)
        self.msg("a", 10, 0, "haiku")
        time.sleep(1.1)
        call("set", ws, "TC-A-01", "--status", "PASS")
        time.sleep(1.1)
        self.msg("gap", 7, 0, "opus")              # giữa TC -> overhead
        time.sleep(1.1)
        call("begin", ws, "TC-B-01")
        time.sleep(1.1)
        self.msg("b", 20, 0, "haiku")
        time.sleep(1.1)
        call("set", ws, "TC-B-01", "--status", "PASS")
        _, st = call("status", ws)
        u = st["usage"]
        self.assertEqual(u["run_total"]["total_tokens"], 1100 + 1010 + 1007 + 1020)
        self.assertEqual(u["tcs"]["total_tokens"], 1010 + 1020)
        self.assertEqual(u["overhead"]["total_tokens"], 1100 + 1007)
        self.assertEqual(u["run_total"]["by_model"]["opus"]["total_tokens"], 2107)
        _, rep = call("report", ws, self.xlsx)
        us = rep["usage"]
        self.assertEqual(us["run_total_tokens"], 4137)
        self.assertEqual(us["overhead_tokens"], 2107)
        self.assertEqual(us["by_type"]["cache_read_input_tokens"], 4000)
        self.assertEqual(us["by_type"]["input_tokens"], 137)
        self.assertIn("haiku", us["by_model"])


class TestNote(Base):
    def test_note_dedupe_filter_cap(self):
        _, r = call("init", self.xlsx)
        ws = Path(r["workspace"])
        _, r = call("note", ws, "NOTE: Mở Word: App launch name Word")
        self.assertEqual(len(r["added"]), 1)
        _, r = call("note", ws, "- mở word: app launch  name word")      # trùng (khác hoa thường/khoảng trắng)
        self.assertEqual((r["added"], r["skipped"][0]["reason"]), ([], "trùng"))
        _, r = call("note", ws, "STOP khi thấy terminal", "Subagent phải dừng", "Phím F12 mở Save As")
        self.assertEqual(len(r["added"]), 1)
        self.assertEqual(len(r["skipped"]), 2)
        text = (ws / "app_notes.md").read_text(encoding="utf-8")
        self.assertIn("F12", text)
        self.assertNotIn("terminal", text)
        for i in range(70):
            call("note", ws, f"Kinh nghiệm số {i}")
        lines = (ws / "app_notes.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), rtkit.NOTES_MAX_LINES)
        self.assertIn("Kinh nghiệm số 69", lines[-1])
        self.assertNotIn("Kinh nghiệm số 0", "\n".join(lines))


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
