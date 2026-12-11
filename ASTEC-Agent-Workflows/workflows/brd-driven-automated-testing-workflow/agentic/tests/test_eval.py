"""So sánh tất định và eval chấm độ phủ chéo (judge giả, không gọi LLM)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from test_tgkit import SPEC, cfg, drive, fake_agent  # noqa: F401  (fixture cfg)
from tgkit import cli
from tgkit.accept import accept
from tgkit.compare import compare, to_markdown
from tgkit.evaluate import BATCH, prepare_eval
from tgkit.run import Run, prepare
from tgkit.state import next_action


def judge(pack: dict) -> dict:
    """Judge giả: case tham chiếu loại 'happy' không được phủ, còn lại phủ bởi ứng viên đầu tiên."""
    if pack["agent"] != "testgen:eval-judge":
        return fake_agent(pack)
    cand = pack["data"]["candidates"]
    return {"matches": [{"ref_id": r["id"], "covered_by": [] if r.get("type") == "happy" else [cand[0]["id"]],
                         "note": "x"} for r in pack["data"]["reference"]]}


@pytest.fixture
def two_runs(tmp_path, cfg):  # noqa: F811
    spec = tmp_path / "login.md"
    spec.write_text(SPEC, encoding="utf-8")
    runs = []
    for name, agent in [("new", fake_agent), ("base", lambda p: fake_agent(p, review_major_rounds=()))]:
        out = tmp_path / name
        prepare([spec], out, cfg)
        drive(out, cfg, agent=agent)
        runs.append(out)
    return runs


def test_compare_metrics(two_runs):
    new, base = two_runs
    rep = compare(new, base)
    n, b = rep["total"]["new"], rep["total"]["baseline"]
    assert n["test_cases"] == 11 and b["test_cases"] == 10          # bản mới có 1 case bổ sung theo finding
    assert n["paragraphs_by_tc"] == 1.0 and n["criteria_covered"] == 1.0
    assert n["tc_needs_confirm"] == 11
    md = to_markdown(rep)
    assert "| Test case | 11 | 10 |" in md


def test_eval_two_directions(tmp_path, two_runs, cfg):  # noqa: F811
    new, base = two_runs
    ev = tmp_path / "eval"
    prepare_eval(new, base, ev)
    res, dispatched = drive(ev, cfg, agent=judge)
    assert res["action"] == "done", res
    assert sorted(dispatched) == ["recall---01", "reverse---01"]
    rep = json.loads(Path(res["report"]).read_text(encoding="utf-8"))
    rec = rep["directions"]["recall"]["_all"]
    assert rec["total"] == 10 and rec["covered"] == 8                # 2 case happy của tham chiếu bị "sót"
    assert rep["directions"]["reverse"]["_all"]["total"] == 11
    assert "compare" in rep and Path(res["report_md"]).exists()
    assert next_action(Run(ev), cfg)["action"] == "done"            # chạy lại: không giao lại task


def test_eval_batches_and_golden(tmp_path, two_runs, cfg):  # noqa: F811
    new, _ = two_runs
    gold = tmp_path / "approved_testcases.json"
    gold.write_text(json.dumps([{"id": f"G-{i:03d}", "title": f"g{i}", "expected_result": "ok"}
                                for i in range(BATCH + 5)]), encoding="utf-8")
    ev = tmp_path / "eval-gold"
    prepare_eval(new, gold, ev)
    res, dispatched = drive(ev, cfg, agent=judge)
    assert sorted(dispatched) == ["recall---01", "recall---02"]      # golden chỉ chấm recall, chia lô
    assert res["summary"]["recall"]["_all"] == f"{BATCH + 5}/{BATCH + 5} (100%)"


def test_judge_contract(tmp_path, two_runs, cfg):  # noqa: F811
    new, base = two_runs
    ev = tmp_path / "eval"
    prepare_eval(new, base, ev)
    t = next_action(Run(ev), cfg)["tasks"][0]
    pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
    out = judge(pack)
    out["matches"] = out["matches"][1:]                              # bỏ sót một case
    out["matches"][0]["covered_by"] = ["TC-KHONG-CO"]
    Path(t["output"]).write_text(json.dumps(out), encoding="utf-8")
    r = accept(Run(ev), cfg, t["task_id"])
    assert not r["ok"]
    text = "\n".join(r["errors"])
    assert "Thiếu kết quả" in text and "TC-KHONG-CO" in text


def test_eval_out_must_be_separate(two_runs):
    new, base = two_runs
    with pytest.raises(ValueError):
        prepare_eval(new, base, new / "eval")


def test_cli_compare_writes_markdown(two_runs, tmp_path, capsys):
    new, base = two_runs
    md = tmp_path / "cmp.md"
    assert cli.main(["compare", str(new), "--baseline", str(base), "--md", str(md)]) == 0
    assert json.loads(capsys.readouterr().out)["ok"] and "Test case" in md.read_text(encoding="utf-8")
