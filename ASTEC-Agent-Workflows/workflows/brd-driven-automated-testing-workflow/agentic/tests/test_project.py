"""Test offline chế độ project (nhiều spec) của tgkit."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from test_tgkit import SPEC, cfg, drive, fake_agent  # noqa: F401  (fixture cfg)
from tgkit.accept import accept
from tgkit.cli import main as cli_main, reset
from tgkit.project import Project, prepare_project
from tgkit.run import Run
from tgkit.state import next_action

BOOKING = """\
# 1 Đặt lịch

Người dùng đã đăng nhập được đặt lịch hẹn trong 30 ngày tới.

Mỗi người tối đa 3 lịch hẹn đang mở.

# 2 Hủy lịch

Được hủy lịch trước giờ hẹn ít nhất 24 giờ.
"""


@pytest.fixture
def project_file(tmp_path) -> Path:
    (tmp_path / "login.md").write_text(SPEC, encoding="utf-8")
    (tmp_path / "booking.md").write_text(BOOKING, encoding="utf-8")
    (tmp_path / "overview.md").write_text("Hệ thống đặt lịch nội bộ.", encoding="utf-8")
    p = tmp_path / "project.yaml"
    p.write_text("name: demo\ncontext_files: [overview.md]\nspecs:\n"
                 "  - id: LOGIN\n    files: [login.md]\n"
                 "  - id: BOOKING\n    files: [booking.md]\n    depends_on: [LOGIN]\n", encoding="utf-8")
    return p


@pytest.fixture
def prun(tmp_path, project_file, cfg) -> Path:  # noqa: F811
    out = tmp_path / "prun"
    prepare_project(project_file, out, cfg)
    return out


def test_project_load_validation(tmp_path):
    p = tmp_path / "bad.yaml"
    p.write_text("specs:\n  - id: login\n    files: [nope.md]\n  - id: B2\n    files: []\n    depends_on: [X]\n",
                 encoding="utf-8")
    with pytest.raises(ValueError) as e:
        Project.load(p)
    msg = str(e.value)
    assert "login" in msg and "nope.md" in msg and "thiếu files" in msg and "depends_on X" in msg


def test_prepare_project_creates_spec_runs(prun):
    assert (prun / "specs" / "LOGIN" / "spec_tagged.md").exists()
    shared = (prun / "specs" / "BOOKING" / "context" / "shared.md").read_text(encoding="utf-8")
    assert "Hệ thống đặt lịch nội bộ." in shared                 # context dự án vào mọi spec
    pids = json.loads((prun / "specs" / "LOGIN" / "paragraph_ids.json").read_text(encoding="utf-8"))
    assert pids[0].startswith("§LOGIN.")


def test_project_full_run(prun, cfg):  # noqa: F811
    batches: list[set[str]] = []

    def agent(pack):
        return fake_agent(pack)

    # tự lái để ghi lại spec trong từng lượt
    for _ in range(60):
        res = next_action(Run(prun), cfg)
        if res["action"] != "dispatch":
            break
        assert len(res["tasks"]) <= cfg.max_parallel
        batches.append({Path(t["input"]).parents[2].name for t in res["tasks"]})
        for t in res["tasks"]:
            pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
            Path(t["output"]).write_text(json.dumps(agent(pack), ensure_ascii=False), encoding="utf-8")
            run_dir = Path(t["input"]).parents[2]
            assert accept(Run(run_dir), cfg, t["task_id"])["ok"]
    assert res["action"] == "await_approval", res
    assert {"LOGIN", "BOOKING"} in batches                          # hai spec chạy song song trong một lượt
    assert any(b == {"prun"} for b in batches)                     # lượt consolidation ở cấp project

    pack = json.loads((prun / "work" / "in" / "consolidation.json").read_text(encoding="utf-8"))
    assert not any(p.endswith("spec_tagged.md") for p in pack["read"])
    assert pack["data"]["depends_on"] == {"BOOKING": ["LOGIN"]}

    b = json.loads((prun / "bundle.json").read_text(encoding="utf-8"))
    ids = [r["id"] for r in b["analysis"]["requirements"]]
    assert ids == ["REQ-LOGIN-AUTH-001", "REQ-LOGIN-PROFILE-001", "REQ-BOOKING-AUTH-001", "REQ-BOOKING-PROFILE-001"]
    tcs = [t["id"] for d in b["designs"] for t in d["test_cases"]]
    assert len(tcs) == len(set(tcs))
    login = b["analysis"]["requirements"][0]
    assert login["related_req_ids"] == ["REQ-BOOKING-AUTH-001"]    # cross link áp vào requirement
    kinds = {g["kind"] for g in b["coverage"]["gaps"]}
    assert "role_conflict" in kinds
    x = [g for g in b["coverage"]["gaps"] if g["id"].startswith("GAP-X")]
    assert len(x) == 1 and x[0]["kind"] == "cross_spec_flow" and "REQ-NOPE" not in x[0]["req_ids"]
    cons = json.loads((prun / "consolidation.json").read_text(encoding="utf-8"))
    assert len(cons["cross_links"]) == 1                            # bỏ link cùng spec và link trùng
    assert set(res["specs"]) == {"LOGIN", "BOOKING"} and res["summary"]["cross_links"] == 1

    again = next_action(Run(prun), cfg)
    assert again["action"] == "await_approval"

    # Cổng duyệt cấp project: Excel gộp mọi spec, chỉ xuất ở thư mục project
    from openpyxl import load_workbook
    from tgkit import review
    res = review.on_await_approval(prun, again)
    assert "exported" in res and not (prun / "specs" / "LOGIN" / "testcases.xlsx").exists()
    wb = load_workbook(prun / "testcases.xlsx")
    req_rows = list(wb["Requirements"].iter_rows(values_only=True))
    assert req_rows[0][1] == "Spec" and {r[1] for r in req_rows[1:]} == {"LOGIN", "BOOKING"}
    gap_ids = {r[0] for r in wb["Coverage"].iter_rows(min_row=2, values_only=True)}
    assert any(g.startswith("GAP-X") for g in gap_ids) and any(g.startswith("GAP-ROLE") for g in gap_ids)
    assert res["review"]["blockers"][0].startswith("Chưa import")


def test_failed_spec_does_not_block_others_and_reset(prun, cfg):  # noqa: F811
    def agent(pack):
        if pack["spec_id"] == "BOOKING" and pack["task_id"] == "analysis":
            return {"oops": True}
        return fake_agent(pack)

    for _ in range(60):
        res = next_action(Run(prun), cfg)
        if res["action"] != "dispatch":
            break
        for t in res["tasks"]:
            pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
            Path(t["output"]).write_text(json.dumps(agent(pack)), encoding="utf-8")
            accept(Run(Path(t["input"]).parents[2]), cfg, t["task_id"])
    assert res["action"] == "error" and "BOOKING" in res["message"] and "reset" in res["message"]
    assert res["progress"]["LOGIN"] == "await_approval"
    assert json.loads((prun / "manifest.json").read_text(encoding="utf-8"))["status"] == "partial"

    assert reset(prun) == ["BOOKING/analysis"]
    res = next_action(Run(prun), cfg)
    assert res["action"] == "dispatch" and res["tasks"][0]["task_id"] == "analysis"
    res, _ = drive(prun, cfg)
    assert res["action"] == "await_approval"


def test_cli_prepare_project_rejects_mixed_inputs(tmp_path, project_file, capsys):
    rc = cli_main(["prepare", str(project_file), str(tmp_path / "x.md"), "--out", str(tmp_path / "o")])
    assert rc == 1 and "project.yaml" in capsys.readouterr().out


def test_dispatch_labels_include_spec_id(prun, cfg):  # noqa: F811
    res = next_action(Run(prun), cfg)
    assert sorted(t["label"] for t in res["tasks"]) == ["BOOKING/analysis", "LOGIN/analysis"]
