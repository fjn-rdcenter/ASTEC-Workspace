#!/usr/bin/env python3
"""Hook của plugin testgen (chỉ dùng thư viện chuẩn).

PreToolUse
  - Subagent `testgen:*`: lần đầu đọc một input pack (<run>/work/in/<task>.json) thì bị gắn với task đó.
    Sau đó chỉ được đọc: input pack của mình, các file trong `read`, file `schema`, output của mình;
    chỉ được ghi: output của mình. Mọi công cụ khác bị chặn.
  - Agent khác / phiên chính: không được Write/Edit file trong một thư mục run của testgen
    (các file đó chỉ tgkit ghi). Mọi thứ khác không bị ảnh hưởng.
SubagentStop
  - Subagent `testgen:*`: chạy `tgkit accept <run> <task>`. Bị từ chối và còn lượt thì chặn kết thúc,
    gửi lỗi để subagent sửa output ngay.

Chặn bằng exit code 2 + thông báo ở stderr (thông báo được gửi lại cho agent).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PREFIX = "testgen:"
PLUGIN_ROOT = Path(__file__).resolve().parent.parent
TOOLS_ROOT = PLUGIN_ROOT.parent.parent                    # ASTEC-Agent-Workflows
BIND_DIR = Path(os.environ.get("TESTGEN_GUARD_DIR") or Path(tempfile.gettempdir()) / "testgen-guard")
WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def norm(p: str | Path) -> str:
    return os.path.normcase(os.path.abspath(str(p)))


def find_run(path: str | Path) -> Path | None:
    """Thư mục run chứa path (có manifest.json và context/shared.md), nếu có."""
    p = Path(os.path.abspath(str(path)))
    for d in [p, *p.parents]:
        if (d / "manifest.json").is_file() and (d / "context" / "shared.md").is_file():
            return d
    return None


def pack_task(path: str | Path) -> tuple[Path, str] | None:
    """(run, task_id) nếu path là một input pack <run>/work/in/<task>.json."""
    p = Path(os.path.abspath(str(path)))
    if p.suffix == ".json" and p.parent.name == "in" and p.parent.parent.name == "work":
        run = p.parent.parent.parent
        if find_run(run) == run:
            return run, p.stem
    return None


def load_binding(agent_id: str) -> dict | None:
    f = BIND_DIR / f"{agent_id}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def save_binding(agent_id: str, run: Path, task: str) -> None:
    BIND_DIR.mkdir(parents=True, exist_ok=True)
    (BIND_DIR / f"{agent_id}.json").write_text(json.dumps({"run": str(run), "task": task}), encoding="utf-8")


def read_pack(b: dict) -> dict:
    return json.loads((Path(b["run"]) / "work" / "in" / f"{b['task']}.json").read_text(encoding="utf-8"))


def deny(msg: str) -> None:
    print(f"[testgen guard] {msg}", file=sys.stderr)
    sys.exit(2)


def pre_tool_use(d: dict) -> None:
    agent = d.get("agent_type") or ""
    tool = d.get("tool_name") or ""
    path = (d.get("tool_input") or {}).get("file_path") or (d.get("tool_input") or {}).get("notebook_path") or ""

    if not agent.startswith(PREFIX):
        if tool in WRITE_TOOLS and path and find_run(path):
            deny(f"{path} nằm trong thư mục run của testgen: chỉ tgkit (hoặc subagent được giao task) được ghi.")
        return

    if tool not in ("Read", "Write"):
        deny(f"Subagent testgen chỉ được dùng Read và Write (vừa gọi {tool}).")
    if not path:
        deny("Thiếu file_path.")
    agent_id = d.get("agent_id") or ""
    b = load_binding(agent_id) if agent_id else None
    pt = pack_task(path)

    if tool == "Read" and pt:
        run, task = pt
        if b is None:
            pack = json.loads(Path(path).read_text(encoding="utf-8"))
            if pack.get("agent") != agent:
                deny(f"Task {task} dành cho {pack.get('agent')}, không phải {agent}.")
            save_binding(agent_id, run, task)
            return
        if norm(Path(b["run"])) == norm(run) and b["task"] == task:
            return
        deny(f"Bạn đang làm task {b['task']}: không được đọc input pack của task khác ({task}).")

    if b is None:
        deny("Đọc input pack của task được giao (đường dẫn trong prompt) trước khi làm việc khác.")
    pack = read_pack(b)
    own = norm(Path(b["run"]) / "work" / "in" / f"{b['task']}.json")
    out = norm(pack["output"])
    if tool == "Write":
        if norm(path) != out:
            deny(f"Chỉ được ghi output của task mình: {pack['output']}")
        return
    allowed = {own, out, norm(pack["schema"]), *(norm(x) for x in pack.get("read", []))}
    if norm(path) not in allowed:
        deny(f"Task {b['task']} chỉ được đọc: input pack, các file trong `read`, `schema`, output của mình.")


def find_tgkit() -> Path | None:
    for c in (TOOLS_ROOT / ".venv" / "Scripts" / "tgkit.exe", TOOLS_ROOT / ".venv" / "bin" / "tgkit"):
        if c.is_file():
            return c
    return None


def subagent_stop(d: dict) -> None:
    agent = d.get("agent_type") or ""
    agent_id = d.get("agent_id") or ""
    if not agent.startswith(PREFIX) or not agent_id:
        return
    b = load_binding(agent_id)
    if b is None:
        return  # subagent chưa đọc input pack nào: tgkit next sẽ giao lại task
    exe = find_tgkit()
    if exe is None:
        return
    res = subprocess.run([str(exe), "accept", b["run"], b["task"]], capture_output=True)
    try:
        r = json.loads(res.stdout.decode("utf-8"))
    except ValueError:
        return
    if r.get("ok"):
        (BIND_DIR / f"{agent_id}.json").unlink(missing_ok=True)
        return
    if r.get("failures", 0) < r.get("max_failures", 3):
        errors = "\n".join(f"- {e}" for e in r.get("errors", [])[:20])
        print(json.dumps({"decision": "block", "reason":
                          f"tgkit accept từ chối output của task {b['task']}:\n{errors}\n"
                          "Sửa output theo lỗi trên (ghi lại đúng file output của task), rồi kết thúc."},
                         ensure_ascii=False))


def main() -> None:
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    d = json.loads(raw or "{}")
    ev = d.get("hook_event_name")
    if ev == "PreToolUse":
        pre_tool_use(d)
    elif ev == "SubagentStop":
        subagent_stop(d)


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    main()
