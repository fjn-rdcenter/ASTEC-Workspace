"""Orchestrator đa spec (không gọi API)."""
from __future__ import annotations

import json

import pytest
from openpyxl import load_workbook

from testgen import review
from testgen.project import Project, run_project
from testgen.schemas import GapKind


def _project(tmp_path, specs: dict[str, str], extra: str = "") -> object:
    lines = ["name: demo", "spec_concurrency: 2", extra, "specs:"]
    for sid, text in specs.items():
        (tmp_path / f"{sid.lower()}.md").write_text(text, encoding="utf-8")
        lines += [f"  - id: {sid}", f"    files: [{sid.lower()}.md]"]
    p = tmp_path / "project.yaml"
    p.write_text("\n".join(lines), encoding="utf-8")
    return p


def test_project_runs_specs_in_parallel_and_consolidates(tmp_path, fake_llm, cfg):
    (tmp_path / "ctx.md").write_text("Hệ thống đặt lịch khám", encoding="utf-8")
    p = _project(tmp_path, {"LOGIN": "# 1 Đăng nhập\n\nAdmin xóa lịch.",
                            "BOOKING": "# 1 Đặt lịch\n\nAdmin CẤM XÓA lịch."},
                 extra="context_files: [ctx.md]")
    out = tmp_path / "out"
    bundle = run_project(p, out, cfg)

    ids = [r.id for r in bundle.analysis.requirements]
    assert ids == ["REQ-LOGIN-AUTH-001", "REQ-BOOKING-AUTH-001"]          # ID có mã spec, không trùng
    assert len({tc.id for tc in bundle.all_test_cases()}) == 10
    assert bundle.analysis.requirements[0].related_req_ids == ["REQ-BOOKING-AUTH-001"]  # liên kết chéo
    kinds = {g.kind for g in bundle.coverage.gaps}
    assert {GapKind.cross_spec_flow, GapKind.role_conflict, GapKind.missing_scenario} <= kinds
    assert len({g.id for g in bundle.coverage.gaps}) == len(bundle.coverage.gaps)
    assert [a for a, _ in fake_llm.calls].count("consolidator") == 1
    assert (out / "specs" / "LOGIN" / "bundle.json").exists() and (out / "testcases.xlsx").exists()
    assert load_workbook(out / "testcases.xlsx")["Requirements"]["B1"].value == "Spec"
    assert json.loads((out / "manifest.json").read_text(encoding="utf-8"))["status"] == "done"

    # Context dự án được đưa vào system prompt của các agent
    from testgen.llm import build_shared_system
    from dataclasses import replace
    assert "Hệ thống đặt lịch khám" in build_shared_system(replace(cfg, project_context=Project.load(p).context_text()))

    # Chạy lại: không gọi LLM nào
    fake_llm.calls.clear()
    run_project(p, out, cfg)
    assert fake_llm.calls == []


def test_failed_spec_does_not_stop_others_and_blocks_approval(tmp_path, fake_llm, cfg):
    p = _project(tmp_path, {"LOGIN": "# 1 A\n\nĐoạn", "BAD": "# 1 B\n\nFAIL_ME", "BOOKING": "# 1 C\n\nĐoạn"})
    out = tmp_path / "out"
    bundle = run_project(p, out, cfg)
    assert {s.spec_id: s.status for s in bundle.specs} == {"LOGIN": "done", "BOOKING": "done", "BAD": "failed"}
    assert json.loads((out / "manifest.json").read_text(encoding="utf-8"))["status"] == "partial"
    review.import_review(out)
    assert any("Spec BAD" in b for b in review.check_gate(out).blockers)


def test_project_file_validation(tmp_path):
    p = tmp_path / "project.yaml"
    p.write_text("specs:\n  - id: login\n    files: [nope.md]\n  - id: B2\n    files: [nope.md]\n"
                 "    depends_on: [X]\n", encoding="utf-8")
    with pytest.raises(ValueError) as e:
        Project.load(p)
    msg = str(e.value)
    assert "'login' không hợp lệ" in msg and "không thấy file" in msg and "depends_on X" in msg
