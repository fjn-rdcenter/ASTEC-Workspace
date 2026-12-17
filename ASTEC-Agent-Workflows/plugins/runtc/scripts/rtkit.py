#!/usr/bin/env python3
"""rtkit - helper CLI tất định cho plugin runtc (stdlib + openpyxl).

Mọi lệnh in đúng MỘT object JSON ra stdout, có khoá "ok". Lỗi -> {"ok":false,"message":...}, exit 1.

Biến môi trường:
  RUNTC_ROBOT_PYTHON  interpreter dùng cho `python -m robot` (mặc định: sys.executable)
"""
import argparse
import datetime as dt
import hashlib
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
KEYWORD_SUFFIXES = (".resource", ".ps1", ".py")
DEFAULT_TIMEOUT = 600
DEFAULT_MAX_RUNS = 3
NOTES_MAX_LINES = 60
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


# ---------------------------------------------------------------- token/thời gian

USAGE_KEYS = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def utcnow():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.isoformat(timespec="seconds")


def parse_ts(x):
    return dt.datetime.fromisoformat(str(x).replace("Z", "+00:00"))


def transcript_files():
    """Transcript của phiên Claude Code đang chạy (kể cả subagent). RUNTC_TRANSCRIPT ghi đè (dùng khi test)."""
    if os.environ.get("RUNTC_TRANSCRIPT"):
        return [Path(f) for f in os.environ["RUNTC_TRANSCRIPT"].split(os.pathsep) if f]
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
    if not sid:
        return []
    bases = [os.environ.get("CLAUDE_CONFIG_DIR"), str(Path.home() / ".claude"), str(Path.home() / ".claude-api")]
    files = []
    for b in dict.fromkeys(x for x in bases if x):
        proj = Path(b) / "projects"
        if proj.is_dir():
            files += list(proj.glob(f"*/{sid}.jsonl")) + list(proj.glob(f"*/{sid}/subagents/**/*.jsonl"))
    return files


def usage_between(start, end):
    """Cộng usage các message assistant có timestamp trong [start, end). None nếu không có transcript.
    Kết quả: các khoá USAGE_KEYS + total_tokens + messages, và by_model {model: {...}} nếu transcript có trường model."""
    files = transcript_files()
    if not files:
        return None
    per_msg = {}
    for f in files:
        try:
            lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for line in lines:
            if '"usage"' not in line:
                continue
            try:
                d = json.loads(line)
                ts = parse_ts(d["timestamp"])
            except (ValueError, KeyError, TypeError):
                continue
            if not (start <= ts < end):
                continue
            m = d.get("message") or {}
            u = m.get("usage")
            if not isinstance(u, dict):
                continue
            key = m.get("id") or d.get("requestId") or d.get("uuid")
            cur = {k: int(u.get(k) or 0) for k in USAGE_KEYS}
            model = m.get("model") or d.get("model") or None
            old = per_msg.get(key)  # một message ghi nhiều dòng cùng usage -> lấy một lần (lớn nhất)
            if old is None or sum(cur.values()) > sum(old[0].values()):
                per_msg[key] = (cur, model)
    tot = {k: sum(v[0][k] for v in per_msg.values()) for k in USAGE_KEYS}
    tot["total_tokens"] = sum(tot[k] for k in USAGE_KEYS)
    tot["messages"] = len(per_msg)
    by_model = {}
    for cur, model in per_msg.values():
        if not model:
            continue
        b = by_model.setdefault(model, {**{k: 0 for k in USAGE_KEYS}, "total_tokens": 0, "messages": 0})
        for k in USAGE_KEYS:
            b[k] += cur[k]
        b["total_tokens"] += sum(cur.values())
        b["messages"] += 1
    if by_model:
        tot["by_model"] = by_model
    return tot


def _split(u, n):
    if u is None or n <= 1:
        return u
    out = {}
    for k, v in u.items():
        out[k] = {m: _split(x, n) for m, x in v.items()} if k == "by_model" else round(v / n)
    return out


def add_usage(a, b):
    """Cộng hai dict usage (kể cả by_model). None coi như 0."""
    if a is None:
        return json.loads(json.dumps(b)) if b is not None else None
    if b is None:
        return a
    out = {k: a.get(k, 0) + b.get(k, 0) for k in list(USAGE_KEYS) + ["total_tokens", "messages"]}
    models = {}
    for src in (a.get("by_model") or {}, b.get("by_model") or {}):
        for m, u in src.items():
            models[m] = add_usage(models.get(m), {k: v for k, v in u.items() if k != "by_model"})
    if models:
        out["by_model"] = models
    return out


def sum_usage(items):
    tot = None
    for u in items:
        tot = add_usage(tot, u)
    return tot


def sub_usage(a, b):
    """a - b trên các khoá số (không âm). Không có by_model."""
    if a is None:
        return None
    b = b or {}
    return {k: max(0, a.get(k, 0) - b.get(k, 0)) for k in list(USAGE_KEYS) + ["total_tokens", "messages"]}


# ---------------------------------------------------------------- commands

def cmd_init(a):
    src = Path(a.testcase_file)
    tcs = load_tcs(src)
    out = Path(a.out) if a.out else src.resolve().parent
    out = out.resolve()
    ws = out / "runtc"
    for sub in ("keywords", "tests"):
        (ws / sub).mkdir(parents=True, exist_ok=True)
    backup = ws / "backup" / now()
    backup.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, backup / src.name)
    kw_src = PLUGIN_ROOT / "robot" / "keywords"
    copied = []
    if kw_src.is_dir():
        for r in sorted(kw_src.iterdir()):
            if not r.is_file() or r.suffix.lower() not in KEYWORD_SUFFIXES:  # .resource + file phụ trợ (.ps1/.py)
                continue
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
    state["mode"] = a.mode
    state["run_started"] = state["last_mark"] = iso(utcnow())
    state["overhead"] = None
    save_state(ws, state)
    scripts = sorted(f.stem for f in (ws / "tests").glob("*.robot"))
    return emit({"ok": True, "out": str(out), "workspace": str(ws), "backup": str(backup),
                 "tc_count": len(tcs), "run_id": state["run_id"], "mode": a.mode, "keywords": copied,
                 "existing_scripts": len(scripts),
                 "existing_scripts_matching": len(set(scripts) & {t["id"] for t in tcs})})


_FLOW_SUBS = [
    (re.compile(r'"[^"]*"|“[^”]*”|\'[^\']*\''), "Q"),          # dữ liệu trong ngoặc kép
    (re.compile(r"\b[A-Z]{1,3}[0-9]+(:[A-Z]{1,3}[0-9]+)?\b"), "C"),  # địa chỉ ô / vùng
    (re.compile(r"[0-9]+([.,][0-9]+)*"), "N"),                    # số
    (re.compile(r"\s+"), " "),
]


def flow_key(tc):
    """Khung luồng của TC: các hành động đã bỏ dữ liệu cụ thể. TC cùng khung = chỉ khác dữ liệu."""
    parts = []
    for st in tc["steps"]:
        x = st["action"]
        for rx, rep_ in _FLOW_SUBS:
            x = rx.sub(rep_, x)
        parts.append(x.strip().lower())
    return " | ".join(parts)


def cmd_list(a):
    """Mặc định trả danh sách GỌN (id, tiêu đề, số bước, cờ xác nhận) để đọc được cả nghìn TC.
    Chi tiết từng TC: `rtkit show`. --full giữ kiểu cũ (toàn bộ nội dung)."""
    tcs = select_tcs(load_tcs(a.testcase_file), a.select)
    if a.full:
        return emit({"ok": True, "count": len(tcs), "tcs": tcs})
    groups = {}
    for t in tcs:
        groups.setdefault(flow_key(t), []).append(t["id"])
    flow_groups = [ids for ids in groups.values() if len(ids) > 1]
    page = tcs[a.offset:a.offset + a.limit]
    nxt = a.offset + a.limit if a.offset + a.limit < len(tcs) else None
    return emit({"ok": True, "count": len(tcs), "offset": a.offset, "next_offset": nxt,
                 "tcs": [{"id": t["id"], "title": t["title"][:80], "steps": len(t["steps"]),
                          "needs_confirmation": t["needs_confirmation"]} for t in page],
                 "flow_groups": flow_groups,
                 "tcs_in_shared_flows": sum(len(g) for g in flow_groups)})


def cmd_show(a):
    """Chi tiết đầy đủ của TC theo bộ chọn, theo trang (--offset/--limit) để không vượt giới hạn output."""
    tcs = select_tcs(load_tcs(a.testcase_file), a.select)
    page = tcs[a.offset:a.offset + a.limit]
    nxt = a.offset + a.limit if a.offset + a.limit < len(tcs) else None
    return emit({"ok": True, "count": len(tcs), "offset": a.offset, "next_offset": nxt, "tcs": page})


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


def _phase_of(test, st):
    """Giai đoạn của lỗi: setup | body | teardown. Dựa vào kw con trực tiếp đầu tiên bị FAIL (type SETUP/TEARDOWN),
    không có thì suy từ tiền tố thông báo của Robot (kể cả lỗi Suite Setup)."""
    for child in test:
        if child.tag in ("kw", "if", "for", "try", "while", "group", "return", "variable"):
            cst = child.find("status")
            if cst is not None and cst.get("status") == "FAIL":
                t = (child.get("type") or "").upper()
                if t == "SETUP":
                    return "setup"
                if t == "TEARDOWN":
                    return "teardown"
                return "body"
    msg = (st.text or "").lower()
    if "setup failed" in msg:
        return "setup"
    if "teardown failed" in msg:
        return "teardown"
    return "body"


def parse_output_xml(path):
    failures = []
    root = ET.parse(path).getroot()
    for test in root.iter("test"):
        st = test.find("status")
        if st is None or st.get("status") != "FAIL":
            continue
        found = _kw_failure(test)
        failures.append({"test": test.get("name", ""), "keyword": found[0] if found else "",
                         "phase": _phase_of(test, st),
                         "message": (st.text or "").strip() or (found[1].strip() if found else "")})
    return failures


def script_hash(ws, tc):
    """sha256 của tests/<TC>.robot + mọi file trong keywords/ (theo tên, đã sắp xếp)."""
    h = hashlib.sha256()
    files = [ws / "tests" / (tc + ".robot")]
    kd = ws / "keywords"
    if kd.is_dir():
        files += sorted(f for f in kd.rglob("*") if f.is_file())
    for f in files:
        try:
            data = f.read_bytes()
        except OSError:
            continue
        h.update(f.name.encode("utf-8") + b"\0" + data + b"\0")
    return h.hexdigest()


def kill_tree(proc):
    """Kill cả cây tiến trình con (robot sinh powershell/Word/...)."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)
        else:
            import signal
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    except Exception:  # noqa: BLE001
        pass
    try:
        proc.kill()
    except Exception:  # noqa: BLE001
        pass


def run_with_timeout(cmd, cwd, env, timeout):
    """Chạy lệnh, quá `timeout` giây thì kill cả cây. Trả (returncode|None, stdout, stderr, timed_out)."""
    kw = {}
    if os.name != "nt":
        kw["start_new_session"] = True
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            encoding="utf-8", errors="replace", env=env, **kw)
    try:
        out, err = proc.communicate(timeout=timeout)
        return proc.returncode, out, err, False
    except subprocess.TimeoutExpired:
        kill_tree(proc)
        try:
            out, err = proc.communicate(timeout=10)
        except Exception:  # noqa: BLE001  (con cháu còn giữ pipe)
            out, err = "", ""
        return None, out or "", err or "", True


def cmd_run(a):
    ws = ws_path(a.workspace)
    test_file = ws / "tests" / (a.tc + ".robot")
    if not test_file.is_file():
        return emit({"ok": True, "missing": True, "tc": a.tc, "test_file": str(test_file)})
    state = load_state(ws)
    e = state.setdefault("tcs", {}).setdefault(a.tc, _new_entry())
    runs = e.get("runs", 0)
    if runs >= a.max_runs:
        raise RtkitError(f"{a.tc} đã chạy {runs} lần trong lượt này (giới hạn --max-runs {a.max_runs}). "
                         f"KHÔNG chạy thêm: ghi `rtkit set ... --status NEEDS_REVIEW` kèm tóm tắt lỗi cuối.",
                         tc=a.tc, runs=runs, max_runs=a.max_runs)
    cur_hash = script_hash(ws, a.tc)
    sc = state.setdefault("scripts", {}).setdefault(a.tc, {"verified": False, "hash": None})
    verified_before = bool(sc.get("verified"))
    changed = bool(sc.get("hash")) and sc["hash"] != cur_hash
    e["runs"] = runs + 1
    e.setdefault("first_run_hash", cur_hash)  # B1: hash ở lần run đầu tiên của lượt
    save_state(ws, state)  # ghi trước khi chạy: bị kill giữa chừng vẫn đếm lần chạy
    # Log Robot (output.xml/log.html/report.html) chỉ ghi vào thư mục tạm: đọc lỗi xong là xoá.
    outdir = Path(tempfile.mkdtemp(prefix="rtkit-" + a.tc + "-"))
    try:
        res = _run_robot(ws, state, a, test_file, outdir)
    finally:
        shutil.rmtree(outdir, ignore_errors=True)
    state = load_state(ws)
    sc = state.setdefault("scripts", {}).setdefault(a.tc, {"verified": False, "hash": None})
    if res["passed"]:
        sc["verified"] = True
    sc["hash"] = script_hash(ws, a.tc)
    save_state(ws, state)
    res["runs"] = runs + 1
    res["max_runs"] = a.max_runs
    res["verified_before"] = verified_before
    res["script_changed_since_last_run"] = changed
    if not res["passed"] and not verified_before:
        res["hint"] = ("Script chưa từng PASS: lỗi này là lỗi SCRIPT (viết lại theo failures/console_tail/ảnh), "
                       "chưa phải kết luận về app.")
    return emit(res)


def shots_dir(ws, tc):
    return ws / "screenshots" / tc


def _run_robot(ws, state, a, test_file, outdir):
    py = os.environ.get("RUNTC_ROBOT_PYTHON") or sys.executable
    cmd = [py, "-m", "robot", "--outputdir", str(outdir)]
    if state.get("source"):  # file test case gốc (vd file Excel là đối tượng test)
        cmd += ["--variable", "TESTCASE_FILE:" + state["source"]]
    if a.sut:
        cmd += ["--variable", "SUT:" + a.sut]
    cmd.append(str(test_file))
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    rc, out, err, timed_out = run_with_timeout(cmd, str(ws), env, a.timeout)
    xml = outdir / "output.xml"
    failures = []
    if timed_out:
        failures = [{"test": a.tc, "keyword": "", "phase": "body",
                     "message": f"Quá thời gian {a.timeout}s: rtkit đã kill cả cây tiến trình robot. "
                                f"Script treo hoặc lặp: đọc console_tail/ảnh rồi sửa, KHÔNG chạy lại y nguyên."}]
    elif xml.is_file():
        try:
            failures = parse_output_xml(xml)
        except ET.ParseError as e:
            failures = [{"test": a.tc, "keyword": "", "phase": "body", "message": "output.xml hỏng: " + str(e)}]
    elif rc != 0:
        failures = [{"test": a.tc, "keyword": "", "phase": "body",
                     "message": ((err or "") + (out or "")).strip()[-800:]}]
    passed = (rc == 0) and not timed_out
    keep = shots_dir(ws, a.tc)
    shutil.rmtree(keep, ignore_errors=True)  # chỉ giữ ảnh của lần chạy gần nhất
    shots = []
    if not passed:  # ảnh chỉ có giá trị làm bằng chứng lỗi
        for i, png in enumerate(sorted(outdir.rglob("*.png")), 1):
            keep.mkdir(parents=True, exist_ok=True)
            dst = keep / f"{a.tc}-{i}.png"
            shutil.move(str(png), dst)
            shots.append(str(dst))
    res = {"ok": True, "tc": a.tc, "passed": passed, "timed_out": timed_out, "exit_code": rc,
           "failures": failures, "screenshots": shots}
    if timed_out:
        res["timeout"] = a.timeout
    if not passed:
        res["console_tail"] = (out or "")[-1500:]
    return res


KEEP_SHOT_STATUSES = ("FAIL_BUG", "NEEDS_REVIEW", "ERROR")


def _new_entry():
    return {"status": None, "attempts": 0, "heals": [], "notes": "", "inferred_expected": "", "attempts_log": []}


def cmd_begin(a):
    """Đánh dấu bắt đầu TC (một hoặc nhiều TC xử lý chung). Token/thời gian trước mốc này mà chưa thuộc TC nào
    được cộng vào overhead (chuẩn bị, đọc danh sách, chuyển TC). Không làm mất số liệu các lần thử trước."""
    ws = ws_path(a.workspace)
    state = load_state(ws)
    t = utcnow()
    last = parse_ts(state.get("last_mark") or iso(t))
    gap = usage_between(last, t)
    if gap is not None:
        state["overhead"] = add_usage(state.get("overhead"), gap)
        state["overhead_seconds"] = state.get("overhead_seconds", 0) + int((t - last).total_seconds())
    for tc in a.tc:
        e = state.setdefault("tcs", {}).setdefault(tc, _new_entry())
        e.setdefault("attempts_log", [])
        e["started"] = iso(t)
    state["last_mark"] = iso(t)
    save_state(ws, state)
    return emit({"ok": True, "tcs": a.tc, "started": iso(t)})


def _attempt_start(e, state, t_end):
    """Mốc bắt đầu của lần thử này: begin của TC, nhưng không sớm hơn lúc lần thử trước kết thúc
    (tránh tính trùng khi set nhiều lần sau một begin)."""
    cands = []
    if e.get("started"):
        cands.append(parse_ts(e["started"]))
    log = e.get("attempts_log") or []
    if log and log[-1].get("ended"):
        cands.append(parse_ts(log[-1]["ended"]))
    if cands:
        return max(cands)
    return parse_ts(state.get("last_mark") or iso(t_end))


def cmd_set(a):
    """Ghi trạng thái cho MỘT hoặc NHIỀU TC (cùng trạng thái/ghi chú) trong một lệnh.
    Mỗi lần set = một lần thử (attempts_log); usage/seconds của TC = tổng các lần thử."""
    ws = ws_path(a.workspace)
    state = load_state(ws)
    entries = {}
    auto_healed = []
    t_end = utcnow()
    n = len(a.tc)
    for tc in a.tc:
        e = state.setdefault("tcs", {}).setdefault(tc, _new_entry())
        e.setdefault("attempts_log", [])
        t_start = _attempt_start(e, state, t_end)
        usage = _split(usage_between(t_start, t_end), n)
        secs = round((t_end - t_start).total_seconds() / n, 1)
        status = a.status
        heal = a.heal
        # B1: PASS nhưng script đã đổi sau lần run đầu tiên của lượt -> PASS_HEALED
        first = e.get("first_run_hash")
        if status == "PASS" and first and (ws / "tests" / (tc + ".robot")).is_file() \
                and script_hash(ws, tc) != first:
            status = "PASS_HEALED"
            auto = "script đổi sau lần chạy đầu"
            e.setdefault("heals", []).append(auto if heal is None else heal + " | " + auto)
            heal = None
            auto_healed.append(tc)
        e["status"] = status
        e["ended"] = iso(t_end)
        log = {"status": status, "started": iso(t_start), "ended": iso(t_end), "seconds": secs}
        if usage is not None:
            log["usage"] = usage
        e["attempts_log"].append(log)
        e["attempts"] = len(e["attempts_log"])
        e["seconds"] = round(sum(x.get("seconds", 0) for x in e["attempts_log"]), 1)
        us = [x["usage"] for x in e["attempts_log"] if x.get("usage")]
        if us:
            e["usage"] = sum_usage(us)
        if n > 1:
            e["shared_with"] = n
        if a.note is not None:
            e["notes"] = a.note
        if a.inferred is not None:
            e["inferred_expected"] = a.inferred
        if heal is not None:
            e["heals"].append(heal)
        e["updated"] = dt.datetime.now().isoformat(timespec="seconds")
        if status in KEEP_SHOT_STATUSES:
            e["screenshots"] = sorted(str(f) for f in shots_dir(ws, tc).glob("*.png"))
        else:  # PASS / PASS_HEALED / BLOCKED: không phải lỗi -> không giữ ảnh
            shutil.rmtree(shots_dir(ws, tc), ignore_errors=True)
            e.pop("screenshots", None)
        entries[tc] = e
    state["last_mark"] = iso(t_end)
    save_state(ws, state)
    extra = {"auto_healed": auto_healed,
             "message": "Script đổi sau lần chạy đầu của lượt -> PASS tự đổi thành PASS_HEALED."} if auto_healed else {}
    if n == 1:
        return emit({"ok": True, "tc": a.tc[0], "entry": entries[a.tc[0]], **extra})
    return emit({"ok": True, "tcs": list(entries), "status": a.status, **extra})


def run_usage(state, rows_usage=None):
    """Token cả lượt = usage_between(run_started, last_mark) (không phụ thuộc cách chia từng TC).
    Overhead = tổng - tổng các TC. Trả (total_or_None, tc_sum_or_None, overhead_or_None)."""
    tc_sum = sum_usage(rows_usage if rows_usage is not None
                       else [e.get("usage") for e in state.get("tcs", {}).values() if e.get("usage")])
    total = None
    if state.get("run_started") and state.get("last_mark"):
        total = usage_between(parse_ts(state["run_started"]), parse_ts(state["last_mark"]))
    if total is None:
        total = add_usage(tc_sum, state.get("overhead"))  # không có transcript: dùng số đã lưu (nếu có)
    overhead = sub_usage(total, tc_sum) if total is not None else None
    return total, tc_sum, overhead


def cmd_status(a):
    ws = ws_path(a.workspace)
    state = load_state(ws)
    counts = {s: 0 for s in STATUSES}
    for e in state.get("tcs", {}).values():
        if e.get("status") is None:
            continue
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    total, tc_sum, overhead = run_usage(state)
    return emit({"ok": True, "total": sum(1 for e in state.get("tcs", {}).values() if e.get("status")),
                 "counts": counts, "run_id": state.get("run_id"),
                 "usage": {"run_total": total, "tcs": tc_sum, "overhead": overhead}})


NOTE_REJECT = re.compile(r"\b(stop|subagent|orchestrator|rtkit|tc-runner|runtc|điều phối|phiên chính|dừng cả|"
                         r"dừng task|giao việc|brief)\b", re.IGNORECASE)


def _norm_note(x):
    return re.sub(r"\s+", " ", x.strip().lstrip("-*• ").strip()).lower()


def cmd_note(a):
    """Phiên chính ghi kinh nghiệm về APP vào app_notes.md: chống trùng, bỏ quy tắc điều phối, giữ <= 60 dòng."""
    ws = ws_path(a.workspace)
    f = ws / "app_notes.md"
    lines = f.read_text(encoding="utf-8").splitlines() if f.is_file() else []
    seen = {_norm_note(x) for x in lines}
    added, skipped = [], []
    for raw in a.line:
        for part in str(raw).splitlines():
            t = re.sub(r"^\s*NOTE:\s*", "", part.strip(), flags=re.IGNORECASE).strip()
            if not t:
                continue
            if NOTE_REJECT.search(t):
                skipped.append({"line": t, "reason": "quy tắc điều phối, không phải kinh nghiệm về app"})
                continue
            if _norm_note(t) in seen:
                skipped.append({"line": t, "reason": "trùng"})
                continue
            row = t if t.startswith("- ") else "- " + t
            lines.append(row)
            seen.add(_norm_note(t))
            added.append(row)
    dropped = 0
    if len(lines) > NOTES_MAX_LINES:
        head = lines[:1] if lines and lines[0].startswith("#") else []
        body = lines[len(head):]
        dropped = len(lines) - NOTES_MAX_LINES
        lines = head + body[dropped:]  # bỏ các dòng cũ nhất
    if added or dropped:
        atomic_write_text(f, "\n".join(lines) + "\n")
    return emit({"ok": True, "added": added, "skipped": skipped, "dropped_old": dropped, "lines": len(lines)})


def checklist_value(status):
    if status in ("PASS", "PASS_HEALED"):
        return "Y"
    if status == "FAIL_BUG":
        return "N"
    return "N/A"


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
            "screenshots": e.get("screenshots", []),
            "seconds": e.get("seconds"), "usage": e.get("usage"), "shared_with": e.get("shared_with", 1),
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


REPORT_COLS = ["TC ID", "Tiêu đề", "Trạng thái", "Thời gian (giây)", "Tổng token", "% token của lượt",
               "Token vào", "Token ra", "Cache đọc", "Cache ghi", "Số lần thử", "Số lần heal", "Ghi chú",
               "Expected tự suy luận", "Ghi chú heal", "Ảnh lỗi"]


def usage_summary(rows, state):
    """Tổng token/thời gian của lượt và % của từng TC (trên tổng token của lượt, gồm cả overhead).
    Tổng lượt tính thẳng từ transcript trong [run_started, last_mark]; overhead = tổng - tổng các TC."""
    total, tc_sum, overhead = run_usage(state, [r["usage"] for r in rows if r["usage"]])
    have = total is not None
    run_total = (total or {}).get("total_tokens", 0)
    for r in rows:
        u = r["usage"] or {}
        r["total_tokens"] = u.get("total_tokens") if r["usage"] else None
        r["pct"] = round(100 * u.get("total_tokens", 0) / run_total, 1) if run_total and r["usage"] else None
    tc_secs = sum(r["seconds"] or 0 for r in rows)
    if state.get("run_started") and state.get("last_mark"):
        run_secs = (parse_ts(state["last_mark"]) - parse_ts(state["run_started"])).total_seconds()
    else:
        run_secs = tc_secs + state.get("overhead_seconds", 0)
    ov_secs = max(0, run_secs - tc_secs)
    by_type = {k: (total or {}).get(k, 0) for k in USAGE_KEYS}
    return {"measured": have, "run_total_tokens": run_total, "run_seconds": round(run_secs, 1),
            "overhead_tokens": (overhead or {}).get("total_tokens", 0), "overhead_seconds": round(ov_secs, 1),
            "by_type": by_type, "by_model": (total or {}).get("by_model", {}),
            "note": None if have else "Không đọc được transcript (thiếu CLAUDE_CODE_SESSION_ID) nên không đo token."}


def write_report_xlsx(path, rows, counts, state, src):
    """MỘT file kết quả riêng (không đụng file test case): sheet Summary + sheet Results."""
    import openpyxl
    from openpyxl.styles import Font

    wb = openpyxl.Workbook()
    sm = wb.active
    sm.title = "Summary"
    us = usage_summary(rows, state)
    for k, v in [("File test case", str(src)), ("Thời điểm", dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
                 ("Chế độ", state.get("mode", "once")), ("Tổng TC", len(rows))] + list(counts.items()) + [
                 ("Tổng thời gian (giây)", us["run_seconds"]), ("Tổng token của lượt", us["run_total_tokens"]),
                 ("Token chuẩn bị (overhead)", us["overhead_tokens"])] + [
                 ("Token " + k, v) for k, v in us["by_type"].items()] + [
                 ("Token theo model: " + m, u["total_tokens"]) for m, u in us["by_model"].items()] + [
                 ("Ghi chú token", "% là trên tổng token của lượt chạy, không phải % hạn mức gói tài khoản")]:
        sm.append([k, v])
    rs = wb.create_sheet("Results")
    rs.append(REPORT_COLS)
    for c in rs[1]:
        c.font = Font(bold=True)
    for r in rows:
        u = r["usage"] or {}
        rs.append([r["id"], r["title"], r["status"], r["seconds"], r["total_tokens"], r["pct"],
                   u.get("input_tokens"), u.get("output_tokens"), u.get("cache_read_input_tokens"),
                   u.get("cache_creation_input_tokens"), r["attempts"], len(r["heals"]), r["notes"],
                   r["inferred_expected"],
                   "\n".join(r["heals"]), "\n".join(r["screenshots"])])
    rs.auto_filter.ref = rs.dimensions
    rs.freeze_panes = "A2"
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".rtkit-", suffix=".xlsx")
    os.close(fd)
    try:
        wb.save(tmp)
        os.replace(tmp, path)
    except PermissionError:
        os.unlink(tmp)
        raise


def cmd_report(a):
    """Mặc định KHÔNG ghi file: trả tóm tắt để báo trong chat.
    --save: ghi MỘT file runtc_report.xlsx (cạnh workspace) + điền sheet Checklist của file test case."""
    ws = ws_path(a.workspace)
    state = load_state(ws)
    tcs = load_tcs(a.testcase_file)
    rows, counts = build_report(tcs, state, a.testcase_file)
    issues = [{"id": r["id"], "status": r["status"], "note": r["notes"], "screenshots": r["screenshots"]}
              for r in rows if r["status"] not in ("PASS", "PASS_HEALED")]
    us = usage_summary(rows, state)
    res = {"ok": True, "mode": state.get("mode", "once"), "total": len(rows), "counts": counts,
           "healed": sum(1 for r in rows if r["status"] == "PASS_HEALED"),
           "usage": us,
           "per_tc": [{"id": r["id"], "status": r["status"], "seconds": r["seconds"],
                       "tokens": r["total_tokens"], "pct": r["pct"]} for r in rows],
           "issues": issues, "saved": False}
    if not a.save:
        return emit(res)
    out = ws.parent / "runtc_report.xlsx"
    try:
        write_report_xlsx(out, rows, counts, state, a.testcase_file)
    except PermissionError:
        return emit({"ok": False, "locked": True, "message": f"{out.name} đang mở. Đóng file rồi chạy lại."}, 1)
    res.update({"saved": True, "report_xlsx": str(out), "checklist": False})
    if Path(a.testcase_file).suffix.lower() in (".xlsx", ".xlsm"):
        try:
            cl = write_checklist(a.testcase_file, rows)
        except PermissionError:
            cl = {"ok": False, "locked": True, "message": "File bị khoá. Đóng Excel rồi chạy lại report."}
        if not cl.get("ok"):
            cl["report_xlsx"] = str(out)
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
    s = sub.add_parser("init"); s.add_argument("testcase_file"); s.add_argument("--out")
    s.add_argument("--mode", choices=("once", "repeat"), default="once"); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("list"); s.add_argument("testcase_file"); s.add_argument("--select", default="all")
    s.add_argument("--full", action="store_true")
    s.add_argument("--offset", type=int, default=0); s.add_argument("--limit", type=int, default=150)
    s.set_defaults(fn=cmd_list)
    s = sub.add_parser("show"); s.add_argument("testcase_file"); s.add_argument("select")
    s.add_argument("--offset", type=int, default=0); s.add_argument("--limit", type=int, default=10)
    s.set_defaults(fn=cmd_show)
    s = sub.add_parser("run"); s.add_argument("workspace"); s.add_argument("tc"); s.add_argument("--sut")
    s.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT, help="giây; quá giờ -> kill cả cây tiến trình")
    s.add_argument("--max-runs", type=int, default=DEFAULT_MAX_RUNS, help="số lần run tối đa cho mỗi TC trong lượt")
    s.set_defaults(fn=cmd_run)
    s = sub.add_parser("begin"); s.add_argument("workspace"); s.add_argument("tc", nargs="+"); s.set_defaults(fn=cmd_begin)
    s = sub.add_parser("set"); s.add_argument("workspace"); s.add_argument("tc", nargs="+")
    s.add_argument("--status", required=True, choices=STATUSES)
    s.add_argument("--note"); s.add_argument("--inferred"); s.add_argument("--heal"); s.set_defaults(fn=cmd_set)
    s = sub.add_parser("report"); s.add_argument("workspace"); s.add_argument("testcase_file")
    s.add_argument("--save", action="store_true"); s.set_defaults(fn=cmd_report)
    s = sub.add_parser("status"); s.add_argument("workspace"); s.set_defaults(fn=cmd_status)
    s = sub.add_parser("note"); s.add_argument("workspace"); s.add_argument("line", nargs="+"); s.set_defaults(fn=cmd_note)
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
