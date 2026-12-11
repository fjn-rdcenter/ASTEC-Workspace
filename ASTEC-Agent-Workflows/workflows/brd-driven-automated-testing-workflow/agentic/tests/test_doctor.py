"""`tgkit doctor`: kiểm môi trường (không sửa gì)."""
from __future__ import annotations

import json

from test_tgkit import cfg  # noqa: F401  (fixture)
from tgkit.doctor import WORKSPACE, _trusted, doctor


def _home(tmp_path, projects):
    (tmp_path / ".claude.json").write_text(json.dumps({"projects": projects}), encoding="utf-8")
    return tmp_path


def test_trust_key_is_case_exact(tmp_path):
    want = str(WORKSPACE).replace("\\", "/")
    other = want[0].swapcase() + want[1:]
    assert _trusted(_home(tmp_path, {want: {"hasTrustDialogAccepted": True}}))[0] is True
    ok, detail = _trusted(_home(tmp_path, {other: {"hasTrustDialogAccepted": True}}))
    assert ok is False and "chỉ trust dạng" in detail
    assert _trusted(_home(tmp_path, {}))[0] is False
    assert _trusted(tmp_path / "khong-co")[0] is None


def test_doctor_reports_missing_agents_with_fix(tmp_path, cfg):  # noqa: F811
    (cfg.agents_dir / "test-designer.md").unlink()
    res = doctor(cfg, home=_home(tmp_path, {}))
    agents = next(c for c in res["checks"] if c["name"] == "file chỉ dẫn subagent")
    assert res["ok"] is False and not agents["ok"] and "fix" in agents
    trust = next(c for c in res["checks"] if c["name"] == "workspace đã được trust")
    assert trust["required"] is False                      # chỉ cảnh báo, không chặn
