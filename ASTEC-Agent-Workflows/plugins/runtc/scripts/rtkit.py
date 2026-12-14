#!/usr/bin/env python3
"""rtkit - helper CLI tất định cho plugin runtc (stdlib + openpyxl).

Mọi lệnh in đúng MỘT object JSON ra stdout, có khoá "ok". Lỗi -> {"ok":false,"message":...}, exit 1.

Biến môi trường:
  RUNTC_ROBOT_PYTHON  interpreter dùng cho `python -m robot` (mặc định: sys.executable)
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # pragma: no cover
    pass

STATUSES = ["PASS", "PASS_HEALED", "FAIL_BUG", "NEEDS_REVIEW", "BLOCKED", "ERROR"]
CONFIRM_MARK = "[CẦN XÁC NHẬN]"
PLUGIN_ROOT = Path(__file__).resolve().parent.parent


class RtkitError(Exception):
    def __init__(self, message, **extra):
        super().__init__(message)
        self.extra = extra


def emit(obj, code=0):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()
    return code


# ---------------------------------------------------------------- parsing TCs

STEP_RE = re.compile(r"^\s*(\d+)\s*[.)]\s*(.*)$")
ARROW_RE = re.compile(r"\s*(?:→|->|=>)\s*")


def parse_steps(text):
    """'1. action → expected' (mũi tên có thể vắng; bước có thể nhiều dòng)."""
    if not text:
        return []
    raw = []  # [n, text]
    for line in str(text).splitlines():
        if not line.strip():
            continue
        m = STEP_RE.match(line)
        if m:
            raw.append([int(m.group(1)), m.group(2).strip()])
        elif raw:
            raw[-1][1] += "\n" + line.strip()
        else:
            raw.append([1, line.strip()])
    steps = []
    for n, body in raw:
        parts = ARROW_RE.split(body, maxsplit=1)
        action = parts[0].strip()
        expected = parts[1].strip() if len(parts) > 1 else ""
        steps.append({"n": n, "action": action, "expected": expected})
    return steps


def _s(v):
    if v is None:
        return ""
    if isinstance(v, (list, tuple)):
        return "\n".join(_s(x) for x in v)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False)
    return str(v).strip()


def _finish_tc(tc, blob):
    tc["needs_confirmation"] = CONFIRM_MARK in blob
    return tc


def load_excel_tcs(path):
    import openpyxl

    wb = openpyxl.load_workbook(path, data_only=True, read_only=False)
    if "TestCases" not in wb.sheetnames:
        raise RtkitError("Không thấy sheet 'TestCases' trong " + str(path))
    ws = wb["TestCases"]
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return []
    header = {str(h).strip(): i for i, h in enumerate(rows[0]) if h is not None}
    if "TC ID" not in header:
        raise RtkitError("Sheet 'TestCases' thiếu cột 'TC ID'")

    def get(row, name):
        i = header.get(name)
        return _s(row[i]) if i is not None and i < len(row) else ""

    tcs = []
    for row in rows[1:]:
        tid = get(row, "TC ID")
        if not tid:
            continue
        blob = "\n".join(_s(c) for c in row)
        tc = {
            "id": tid,
            "title": get(row, "Tiêu đề"),
            "requirement": get(row, "Requirement"),
            "preconditions": get(row, "Tiền điều kiện"),
            "test_data": get(row, "Dữ liệu test"),
            "steps": parse_steps(get(row, "Các bước")),
            "expected_result": get(row, "Kết quả mong đợi"),
        }
        tcs.append(_finish_tc(tc, blob))
    wb.close()
    return tcs


def load_bundle_tcs(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    tcs = []
    for d in data.get("designs", []):
        for t in d.get("test_cases", []):
            steps = []
            for i, st in enumerate(t.get("steps") or [], 1):
                if isinstance(st, dict):
                    steps.append({"n": st.get("n", i), "action": _s(st.get("action")),
                                  "expected": _s(st.get("expected"))})
                else:
                    steps.append({"n": i, "action": _s(st), "expected": ""})
            tc = {
                "id": _s(t.get("id")),
                "title": _s(t.get("title")),
                "requirement": _s(t.get("requirement") or d.get("requirement") or d.get("requirement_id")),
                "preconditions": _s(t.get("preconditions")),
                "test_data": _s(t.get("test_data")),
                "steps": steps,
                "expected_result": _s(t.get("expected_result")),
            }
            tcs.append(_finish_tc(tc, json.dumps(t, ensure_ascii=False)))
    return tcs


def load_tcs(path):
    p = Path(path)
    if not p.is_file():
        raise RtkitError("Không thấy file test case: " + str(path))
    if p.suffix.lower() == ".json":
        return load_bundle_tcs(p)
    return load_excel_tcs(p)


def select_tcs(tcs, sel):
    if not sel or sel.lower() == "all":
        return tcs
    exact = [t for t in tcs if t["id"].lower() == sel.lower()]
    if exact:
        return exact
    return [t for t in tcs if t["id"].lower().startswith(sel.lower())]


# ---------------------------------------------------------------- workspace/state

def now():
    return dt.datetime.now().strftime("%Y%m%d-%H%M%S")


def atomic_write_text(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def ws_path(workspace):
    ws = Path(workspace)
    if not ws.is_dir():
        raise RtkitError("Workspace không tồn tại: " + str(workspace))
    return ws


def load_state(ws):
    f = ws / "state.json"
    if not f.is_file():
        return {"run_id": now(), "tcs": {}}
    return json.loads(f.read_text(encoding="utf-8"))


def save_state(ws, state):
    atomic_write_text(ws / "state.json", json.dumps(state, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------- commands

def cmd_init(a):
    src = Path(a.testcase_file)
    tcs = load_tcs(src)
    out = Path(a.out) if a.out else src.resolve().parent
    out = out.resolve()
    ws = out / "runtc"
    for sub in ("keywords", "tests", "results"):
        (ws / sub).mkdir(parents=True, exist_ok=True)
    backup = ws / "backup" / now()
    backup.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, backup / src.name)
    kw_src = PLUGIN_ROOT / "robot" / "keywords"
    copied = []
    if kw_src.is_dir():
        for r in kw_src.glob("*.resource"):
            dst = ws / "keywords" / r.name
            if dst.exists():  # giữ keyword đã sinh/heal trong workspace, không chép đè
                continue
            shutil.copy2(r, dst)
            copied.append(r.name)
    sf = ws / "state.json"
    if sf.is_file():
        state = load_state(ws)
        # Lượt chạy mới: cất trạng thái lượt trước vào history, báo cáo chỉ phản ánh lượt hiện tại
        if state.get("tcs"):
            state.setdefault("history", {})[state.get("run_id", "unknown")] = state["tcs"]
        state["tcs"] = {}
        state["run_id"] = now()
    else:
        state = {"run_id": now(), "tcs": {}}
    state["source"] = str(src.resolve())
    save_state(ws, state)
    return emit({"ok": True, "out": str(out), "workspace": str(ws), "backup": str(backup),
                 "tc_count": len(tcs), "run_id": state["run_id"], "keywords": copied})


def cmd_list(a):
    tcs = select_tcs(load_tcs(a.testcase_file), a.select)
    return emit({"ok": True, "tcs": tcs})


def _kw_failure(kw):
    """Keyword FAIL sâu nhất trong một phần tử test/kw."""
    for child in kw:
        if child.tag in ("kw", "if", "for", "try", "while", "branch", "iter", "group", "return", "variable"):
            st = child.find("status")
            if st is not None and st.get("status") == "FAIL":
                deeper = _kw_failure(child)
                if deeper:
                    return deeper
                name = child.get("name") or child.get("type") or child.tag
                lib = child.get("owner") or child.get("library")
                return (f"{lib}.{name}" if lib else name), (st.text or "")
            deeper = _kw_failure(child) if child.tag in ("if", "for", "try", "while", "branch", "iter", "group") else None
            if deeper:
                return deeper
    return None


def parse_output_xml(path):
    failures = []
    root = ET.parse(path).getroot()
    for test in root.iter("test"):
        st = test.find("status")
        if st is None or st.get("status") != "FAIL":
            continue
        found = _kw_failure(test)
        failures.append({"test": test.get("name", ""), "keyword": found[0] if found else "",
                         "message": (st.text or "").strip() or (found[1].strip() if found else "")})
    return failures


def cmd_run(a):
    ws = ws_path(a.workspace)
    test_file = ws / "tests" / (a.tc + ".robot")
    if not test_file.is_file():
        return emit({"ok": True, "missing": True, "tc": a.tc, "test_file": str(test_file)})
    state = load_state(ws)
    run_id = state.get("run_id") or now()
    outdir = ws / "results" / run_id / a.tc
    outdir.mkdir(parents=True, exist_ok=True)
    py = os.environ.get("RUNTC_ROBOT_PYTHON") or sys.executable
    cmd = [py, "-m", "robot", "--outputdir", str(outdir)]
    if state.get("source"):  # file test case gốc (vd file Excel là đối tượng test)
        cmd += ["--variable", "TESTCASE_FILE:" + state["source"]]
    if a.sut:
        cmd += ["--variable", "SUT:" + a.sut]
    cmd.append(str(test_file))
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    proc = subprocess.run(cmd, cwd=str(ws), capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=env)
    xml = outdir / "output.xml"
    failures = []
    if xml.is_file():
        try:
            failures = parse_output_xml(xml)
        except ET.ParseError as e:
            failures = [{"test": a.tc, "keyword": "", "message": "output.xml hỏng: " + str(e)}]
    elif proc.returncode != 0:
        failures = [{"test": a.tc, "keyword": "",
                     "message": ((proc.stderr or "") + (proc.stdout or "")).strip()[-800:]}]
    log = outdir / "log.html"
    shots = sorted(str(p) for p in outdir.rglob("*.png"))
    return emit({"ok": True, "tc": a.tc, "passed": proc.returncode == 0, "exit_code": proc.returncode,
                 "output_xml": str(xml) if xml.is_file() else None,
                 "log_html": str(log) if log.is_file() else None,
                 "failures": failures, "screenshots": shots})


def cmd_set(a):
    ws = ws_path(a.workspace)
    state = load_state(ws)
    e = state.setdefault("tcs", {}).setdefault(
        a.tc, {"status": None, "attempts": 0, "heals": [], "notes": "", "inferred_expected": ""})
    e["status"] = a.status
    if a.note is not None:
        e["notes"] = a.note
    if a.inferred is not None:
        e["inferred_expected"] = a.inferred
    if a.heal is not None:
        e["heals"].append(a.heal)
        e["attempts"] = e.get("attempts", 0) + 1
    e["updated"] = dt.datetime.now().isoformat(timespec="seconds")
    save_state(ws, state)
    return emit({"ok": True, "tc": a.tc, "entry": e})


def cmd_status(a):
    ws = ws_path(a.workspace)
    state = load_state(ws)
    counts = {s: 0 for s in STATUSES}
    for e in state.get("tcs", {}).values():
        counts[e.get("status")] = counts.get(e.get("status"), 0) + 1
    return emit({"ok": True, "total": len(state.get("tcs", {})), "counts": counts,
                 "run_id": state.get("run_id")})


def checklist_value(status):
    if status in ("PASS", "PASS_HEALED"):
        return "Y"
    if status == "FAIL_BUG":
        return "N"
    return "N/A"


def md_cell(s):
    return str(s or "").replace("|", "\\|").replace("\r", "").replace("\n", "<br>")


def build_report(tcs, state, src):
    rows = []
    for t in tcs:
        e = state.get("tcs", {}).get(t["id"])
        if e is None:
            continue
        rows.append({
            "id": t["id"], "title": t["title"], "status": e.get("status"),
            "attempts": e.get("attempts", 0), "notes": e.get("notes", ""),
            "inferred_expected": e.get("inferred_expected", ""), "heals": e.get("heals", []),
            "expected": t["expected_result"], "requirement": t["requirement"],
        })
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return rows, counts


def write_checklist(src, rows):
    import openpyxl

    src = Path(src)
    lock = src.parent / ("~$" + src.name)
    if lock.exists():
        return {"ok": False, "locked": True, "message": "File đang mở trong Excel (có file khoá " + lock.name + "). Đóng Excel rồi chạy lại report."}
    wb = openpyxl.load_workbook(src)
    if "Checklist" not in wb.sheetnames:
        return {"ok": True, "checklist": False}
    ws = wb["Checklist"]
    cols = ["Module", "Requirement", "TC ID", "Mục kiểm tra", "Mong đợi", "Đạt (Y/N)"]
    header = {}
    if ws.max_row >= 1:
        for c in ws[1]:
            if c.value is not None and str(c.value).strip():
                header[str(c.value).strip()] = c.column
    if "TC ID" not in header:  # sheet rỗng / không header -> tạo header
        for i, name in enumerate(cols, 1):
            ws.cell(row=1, column=i, value=name)
        header = {n: i for i, n in enumerate(cols, 1)}
    else:
        for n in cols:
            if n not in header:
                col = max(header.values()) + 1
                ws.cell(row=1, column=col, value=n)
                header[n] = col
    existing = {}
    for r in range(2, ws.max_row + 1):
        v = ws.cell(row=r, column=header["TC ID"]).value
        if v is not None and str(v).strip():
            existing[str(v).strip()] = r
    added = filled = 0
    for r in rows:
        row = existing.get(r["id"])
        if row is None:
            # dòng trống đầu tiên (sheet thường có sẵn nhiều dòng trống đã định dạng)
            row = next((i for i in range(2, ws.max_row + 1)
                        if all(ws.cell(row=i, column=c).value in (None, "") for c in header.values())),
                       max(ws.max_row + 1, 2))
            module = re.sub(r"-\d+$", "", r["id"])
            for name, val in (("Module", module), ("Requirement", r["requirement"]),
                              ("TC ID", r["id"]), ("Mục kiểm tra", r["title"]),
                              ("Mong đợi", r["expected"] or r["inferred_expected"])):
                ws.cell(row=row, column=header[name], value=val)
            existing[r["id"]] = row
            added += 1
        ws.cell(row=row, column=header["Đạt (Y/N)"], value=checklist_value(r["status"]))
        filled += 1
    fd, tmp = tempfile.mkstemp(dir=str(src.parent), prefix=".rtkit-", suffix=".xlsx")
    os.close(fd)
    try:
        wb.save(tmp)
        os.replace(tmp, src)
    except PermissionError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        return {"ok": False, "locked": True, "message": "Không ghi được file (bị khoá). Đóng Excel rồi chạy lại report."}
    return {"ok": True, "checklist": True, "filled": filled, "added": added}


def cmd_report(a):
    ws = ws_path(a.workspace)
    state = load_state(ws)
    tcs = load_tcs(a.testcase_file)
    rows, counts = build_report(tcs, state, a.testcase_file)
    out = ws.parent
    md = ["# Báo cáo chạy test case (runtc)", "",
          f"- File test case: `{a.testcase_file}`",
          f"- Thời điểm: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
          f"- Tổng: {len(rows)} TC — " + ", ".join(f"{k}: {v}" for k, v in counts.items()), "",
          "| ID | Tiêu đề | Trạng thái | Số lần thử | Ghi chú | Expected tự suy luận | Ghi chú heal |",
          "|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append("| " + " | ".join([
            md_cell(r["id"]), md_cell(r["title"]), md_cell(r["status"]), str(r["attempts"]),
            md_cell(r["notes"]), md_cell(r["inferred_expected"]),
            md_cell("\n".join(r["heals"]))]) + " |")
    atomic_write_text(out / "runtc_report.md", "\n".join(md) + "\n")
    atomic_write_text(out / "runtc_report.json", json.dumps(
        {"source": str(a.testcase_file), "generated": dt.datetime.now().isoformat(timespec="seconds"),
         "counts": counts, "tcs": rows}, ensure_ascii=False, indent=2))
    res = {"ok": True, "report_md": str(out / "runtc_report.md"),
           "report_json": str(out / "runtc_report.json"), "counts": counts, "checklist": False}
    if Path(a.testcase_file).suffix.lower() in (".xlsx", ".xlsm"):
        try:
            cl = write_checklist(a.testcase_file, rows)
        except PermissionError:
            cl = {"ok": False, "locked": True, "message": "File bị khoá. Đóng Excel rồi chạy lại report."}
        if not cl.get("ok"):
            cl["report_md"] = res["report_md"]
            cl["report_json"] = res["report_json"]
            return emit(cl, 1)
        res.update({k: v for k, v in cl.items() if k != "ok"})
    return emit(res)


# ---------------------------------------------------------------- main

class JsonParser(argparse.ArgumentParser):
    def error(self, message):
        raise RtkitError("Tham số không hợp lệ: " + message)


def build_parser():
    p = JsonParser(prog="rtkit", description="Helper tất định cho plugin runtc")
    sub = p.add_subparsers(dest="cmd", required=True, parser_class=JsonParser)
    s = sub.add_parser("init"); s.add_argument("testcase_file"); s.add_argument("--out"); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("list"); s.add_argument("testcase_file"); s.add_argument("--select", default="all"); s.set_defaults(fn=cmd_list)
    s = sub.add_parser("run"); s.add_argument("workspace"); s.add_argument("tc"); s.add_argument("--sut"); s.set_defaults(fn=cmd_run)
    s = sub.add_parser("set"); s.add_argument("workspace"); s.add_argument("tc")
    s.add_argument("--status", required=True, choices=STATUSES)
    s.add_argument("--note"); s.add_argument("--inferred"); s.add_argument("--heal"); s.set_defaults(fn=cmd_set)
    s = sub.add_parser("report"); s.add_argument("workspace"); s.add_argument("testcase_file"); s.set_defaults(fn=cmd_report)
    s = sub.add_parser("status"); s.add_argument("workspace"); s.set_defaults(fn=cmd_status)
    return p


def main(argv=None):
    try:
        args = build_parser().parse_args(argv)
        return args.fn(args)
    except RtkitError as e:
        return emit({"ok": False, "message": str(e), **e.extra}, 1)
    except PermissionError as e:
        return emit({"ok": False, "locked": True, "message": "Không truy cập được file (bị khoá?): " + str(e)}, 1)
    except Exception as e:  # noqa: BLE001
        return emit({"ok": False, "message": f"{type(e).__name__}: {e}"}, 1)


if __name__ == "__main__":
    sys.exit(main())
