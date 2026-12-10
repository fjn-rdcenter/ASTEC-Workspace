"""Test nhánh backend claude_cli bằng cách giả lập subprocess (không gọi Claude thật)."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from testgen import llm as llm_mod
from testgen.config import Config
from testgen.llm import LLM, LLMError, UsageLog, strict_schema
from testgen.preprocess import Spec
from testgen.schemas import AnalysisResult

ROOT = Path(__file__).resolve().parents[1]


def _cfg(tmp_path: Path) -> Config:
    cfg = Config.load(ROOT / "config.yaml")
    cfg.backend = "claude_cli"
    return cfg


def _spec() -> Spec:
    return Spec(text="[§1-p1] Đoạn spec", paragraph_ids=["§1-p1"])


def _envelope(structured=None, result="", **extra) -> str:
    base = {
        "type": "result", "subtype": "success", "is_error": False, "result": result,
        "structured_output": structured, "stop_reason": "end_turn", "session_id": "s1",
        "total_cost_usd": 0.001, "usage": {"input_tokens": 10, "output_tokens": 5,
                                           "cache_creation_input_tokens": 0,
                                           "cache_read_input_tokens": 0},
    }
    base.update(extra)
    return json.dumps(base)


@pytest.fixture
def fake_run(monkeypatch):
    calls = {}
    monkeypatch.setattr(llm_mod.shutil, "which", lambda name: "C:/bin/claude.exe")

    def install(stdout: str, returncode: int = 0):
        def run(cmd, **kw):
            calls["cmd"] = cmd
            calls["input"] = kw.get("input")
            calls["cwd"] = kw.get("cwd")
            return SimpleNamespace(stdout=stdout, stderr="", returncode=returncode)
        monkeypatch.setattr(llm_mod.subprocess, "run", run)
        return calls
    return install


def _llm(tmp_path: Path) -> LLM:
    return LLM(cfg=_cfg(tmp_path), spec=_spec(), usage_log=UsageLog(tmp_path / "u.jsonl"))


def test_cli_uses_structured_output_and_sends_spec_via_stdin(tmp_path, fake_run):
    calls = fake_run(_envelope(structured={"requirements": [], "role_matrix": [], "open_questions": []}))
    out = _llm(tmp_path).call(agent="analyzer", task_instructions="TASK", payload="PAYLOAD",
                              output_model=AnalysisResult, tag="t")
    assert out.requirements == []
    cmd = calls["cmd"]
    assert "--tools" in cmd and cmd[cmd.index("--tools") + 1] == ""
    assert cmd[cmd.index("--model") + 1] == _cfg(tmp_path).model
    assert cmd[cmd.index("--effort") + 1] == "high"
    assert "--no-session-persistence" in cmd
    assert "[§1-p1] Đoạn spec" in calls["input"] and "TASK" in calls["input"] and "PAYLOAD" in calls["input"]
    assert "[§1-p1]" not in cmd[cmd.index("--system-prompt") + 1]  # spec không nằm trên dòng lệnh
    assert json.loads(cmd[cmd.index("--json-schema") + 1]) == strict_schema(AnalysisResult)
    assert calls["cwd"] != str(ROOT)  # không nạp CLAUDE.md của dự án


def test_cli_falls_back_to_result_text_when_no_structured_output(tmp_path, fake_run):
    fake_run(_envelope(structured=None, result='{"requirements": [], "role_matrix": [], "open_questions": []}'))
    out = _llm(tmp_path).call(agent="analyzer", task_instructions="T", payload="P",
                              output_model=AnalysisResult)
    assert out.open_questions == []


def test_cli_error_envelope_raises(tmp_path, fake_run):
    fake_run(_envelope(is_error=True, subtype="error_max_turns", result="hết lượt"))
    with pytest.raises(LLMError, match="hết lượt"):
        _llm(tmp_path).call(agent="analyzer", task_instructions="T", payload="P",
                            output_model=AnalysisResult)


def test_cli_non_json_output_raises_after_retries(tmp_path, fake_run, monkeypatch):
    monkeypatch.setattr(llm_mod.time, "sleep", lambda s: None)
    fake_run("không phải json", returncode=143)
    cfg = _cfg(tmp_path)
    cfg.cli_retries = 1
    llm = LLM(cfg=cfg, spec=_spec(), usage_log=UsageLog(None))
    with pytest.raises(LLMError, match="exit 143"):
        llm.call(agent="analyzer", task_instructions="T", payload="P", output_model=AnalysisResult)


def test_cli_retry_then_success(tmp_path, monkeypatch):
    monkeypatch.setattr(llm_mod.time, "sleep", lambda s: None)
    monkeypatch.setattr(llm_mod.shutil, "which", lambda name: "C:/bin/claude.exe")
    outputs = iter([
        SimpleNamespace(stdout="", stderr="killed", returncode=143),
        SimpleNamespace(stdout=_envelope(structured={"requirements": [], "role_matrix": [], "open_questions": []}),
                        stderr="", returncode=0),
    ])
    monkeypatch.setattr(llm_mod.subprocess, "run", lambda cmd, **kw: next(outputs))
    out = _llm(tmp_path).call(agent="analyzer", task_instructions="T", payload="P", output_model=AnalysisResult)
    assert out.requirements == []


def test_cli_usage_is_logged(tmp_path, fake_run):
    fake_run(_envelope(structured={"requirements": [], "role_matrix": [], "open_questions": []}))
    _llm(tmp_path).call(agent="analyzer", task_instructions="T", payload="P",
                        output_model=AnalysisResult, tag="x")
    rec = json.loads((tmp_path / "u.jsonl").read_text(encoding="utf-8").splitlines()[0])
    assert rec["backend"] == "claude_cli" and rec["input"] == 10 and rec["cost_usd"] == 0.001


def test_cli_rejects_images(tmp_path, fake_run):
    from testgen.preprocess import SpecImage
    spec = Spec(text="x", paragraph_ids=[], images=[SpecImage("w.png", "image/png", "AAAA")])
    llm = LLM(cfg=_cfg(tmp_path), spec=spec, usage_log=UsageLog(None))
    with pytest.raises(LLMError, match="ảnh"):
        llm.call(agent="analyzer", task_instructions="T", payload="P", output_model=AnalysisResult)


def test_cli_schema_fits_windows_command_line(tmp_path):
    """Lệnh Windows giới hạn ~32K ký tự; schema lớn nhất không được vượt xa mức này."""
    from testgen.schemas import ConsolidationResult, CoverageResult, DesignResult, ReviewResult
    for model in (AnalysisResult, DesignResult, ReviewResult, CoverageResult, ConsolidationResult):
        assert len(json.dumps(strict_schema(model), ensure_ascii=False)) < 15000, model.__name__


def test_cli_without_spec_omits_spec_block(tmp_path, fake_run):
    calls = fake_run(_envelope(structured={"requirements": [], "role_matrix": [], "open_questions": []}))
    LLM(cfg=_cfg(tmp_path), spec=None, usage_log=UsageLog(None)).call(
        agent="consolidator", task_instructions="TASK", payload="P", output_model=AnalysisResult)
    assert "<spec>" not in calls["input"] and calls["input"].startswith("TASK")


def test_invalid_backend_rejected(tmp_path):
    cfg = _cfg(tmp_path)
    cfg.backend = "foo"
    with pytest.raises(LLMError):
        LLM(cfg=cfg, spec=_spec(), usage_log=UsageLog(None))
