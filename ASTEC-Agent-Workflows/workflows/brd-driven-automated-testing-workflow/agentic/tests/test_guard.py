"""Test offline cho hook plugins/testgen/hooks/guard.py: gửi input hook giả vào script."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from test_tgkit import SPEC, cfg, fake_agent  # noqa: F401  (fixture cfg)
from tgkit.run import Run, prepare
from tgkit.state import next_action

GUARD = Path(__file__).resolve().parents[4] / "plugins" / "testgen" / "hooks" / "guard.py"


@pytest.fixture
def env(tmp_path, cfg):  # noqa: F811
    spec = tmp_path / "login.md"
    spec.write_text(SPEC, encoding="utf-8")
    run = tmp_path / "run"
    prepare([spec], run, cfg)
    res = next_action(Run(run), cfg)
    assert res["action"] == "dispatch"
    return {"run": run, "task": res["tasks"][0], "bind": tmp_path / "bind", "outside": tmp_path / "x.txt"}


def hook(env, **d) -> subprocess.CompletedProcess:
    e = dict(os.environ, TESTGEN_GUARD_DIR=str(env["bind"]))
    return subprocess.run([sys.executable, str(GUARD)], input=json.dumps(d).encode("utf-8"),
                          capture_output=True, env=e)


def pre(env, tool, path, agent="testgen:requirement-analyst", agent_id="a1"):
    return hook(env, hook_event_name="PreToolUse", tool_name=tool, tool_input={"file_path": str(path)},
                agent_type=agent, agent_id=agent_id)


def test_guard_file_exists():
    assert GUARD.is_file()


def test_subagent_must_read_its_pack_first(env):
    r = pre(env, "Read", env["run"] / "spec_tagged.md")
    assert r.returncode == 2 and b"input pack" in r.stderr


def test_subagent_flow_allowed(env):
    t = env["task"]
    assert pre(env, "Read", t["input"]).returncode == 0
    for p in (env["run"] / "context" / "shared.md", env["run"] / "spec_tagged.md"):
        assert pre(env, "Read", p).returncode == 0, p
    pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
    assert pre(env, "Read", pack["schema"]).returncode == 0
    assert pre(env, "Write", t["output"]).returncode == 0
    assert pre(env, "Read", t["output"]).returncode == 0


def test_subagent_blocked_outside_contract(env):
    t = env["task"]
    pre(env, "Read", t["input"])
    assert pre(env, "Write", env["run"] / "bundle.json").returncode == 2
    assert pre(env, "Write", env["outside"]).returncode == 2
    assert pre(env, "Read", env["run"] / "manifest.json").returncode == 2
    assert pre(env, "Read", env["outside"]).returncode == 2
    assert pre(env, "Bash", "").returncode == 2


def test_pack_of_other_agent_type_is_denied(env):
    r = pre(env, "Read", env["task"]["input"], agent="testgen:test-designer", agent_id="a2")
    assert r.returncode == 2 and b"requirement-analyst" in r.stderr


def test_bound_agent_cannot_read_other_task_pack(env, tmp_path):
    t = env["task"]
    pre(env, "Read", t["input"])
    other = Path(t["input"]).with_name("design-r0-REQ-X-001.json")
    other.write_text(json.dumps({"agent": "testgen:requirement-analyst"}), encoding="utf-8")
    r = pre(env, "Read", other)
    assert r.returncode == 2 and "task khác" in r.stderr.decode("utf-8")


def test_main_thread_cannot_write_run_files_but_other_files_ok(env):
    assert pre(env, "Write", env["run"] / "bundle.json", agent="", agent_id="").returncode == 2
    assert pre(env, "Edit", env["run"] / "work" / "out" / "x.json", agent="", agent_id="").returncode == 2
    assert pre(env, "Write", env["outside"], agent="", agent_id="").returncode == 0
    assert pre(env, "Read", env["run"] / "bundle.json", agent="", agent_id="").returncode == 0
    # agent của workflow khác không bị ảnh hưởng ngoài thư mục run
    assert pre(env, "Bash", "", agent="other:agent", agent_id="z").returncode == 0


def test_subagent_stop_blocks_with_errors_then_accepts(env):
    t = env["task"]
    pre(env, "Read", t["input"])
    stop = dict(hook_event_name="SubagentStop", agent_type="testgen:requirement-analyst", agent_id="a1")
    Path(t["output"]).write_text("{}", encoding="utf-8")
    r = hook(env, **stop)
    out = json.loads(r.stdout.decode("utf-8"))
    assert out["decision"] == "block" and "requirements" in out["reason"]
    pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
    Path(t["output"]).write_text(json.dumps(fake_agent(pack)), encoding="utf-8")
    r = hook(env, **stop)
    assert r.returncode == 0 and r.stdout.strip() == b""
    assert not (env["bind"] / "a1.json").exists()
    assert Run(env["run"]).accepted(t["task_id"]).exists()
