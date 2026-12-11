"""Test offline của tgkit (không gọi LLM): subagent được thay bằng hàm giả `fake_agent`."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from tgkit.accept import accept
from tgkit.config import Config
from tgkit.ids import normalize_analysis, normalize_design
from tgkit.jsonschema import strict_schema
from tgkit.run import Run, prepare
from tgkit.schemas import AnalysisResult, DesignResult, TCType
from tgkit.spec import load_spec, tag_paragraphs
from tgkit.state import next_action

SPEC = """\
# 1 Đăng nhập

Người dùng đăng nhập bằng email và mật khẩu.

Mật khẩu dài 8–64 ký tự. Sai 5 lần thì khóa tài khoản 15 phút.

# 2 Hồ sơ

Người dùng đã đăng nhập được sửa tên hiển thị (1–50 ký tự).
"""


# ---------------- fixture ----------------

@pytest.fixture
def cfg(tmp_path) -> Config:
    base = Config.load()
    agents = tmp_path / "agents"
    shutil.copytree(base.agents_dir, agents)
    return Config(output_language="vi", max_parallel=4, max_review_rounds=2, max_task_failures=3,
                  agents_dir=agents, rules_file=base.rules_file, shared_dir=base.shared_dir,
                  testcases_dir=tmp_path / "no-examples", schemas_dir=tmp_path / "schemas")


@pytest.fixture
def run_dir(tmp_path, cfg) -> Path:
    spec = tmp_path / "login.md"
    spec.write_text(SPEC, encoding="utf-8")
    out = tmp_path / "run"
    prepare([spec], out, cfg)
    return out


# ---------------- subagent giả ----------------

def _crit(texts):
    return [{"id": "", "text": t} for t in texts]


def fake_agent(pack: dict, review_major_rounds=("r0",)) -> dict:
    agent, data = pack["agent"], pack["data"]
    pf = Path(pack["run_dir"]) / "paragraph_ids.json"
    pids = json.loads(pf.read_text(encoding="utf-8")) if pf.exists() else []   # run cấp project không có
    if agent == "testgen:requirement-analyst":
        def req(rid, module, refs):
            return {"id": rid, "title": rid, "type": "functional", "module": module, "description": "d",
                    "source_refs": refs, "actors": ["User"], "preconditions": [],
                    "business_rules": _crit(["quy tắc"]), "acceptance_criteria": _crit(["tiêu chí"]),
                    "related_req_ids": [], "ambiguities": []}
        denied_login = pack.get("spec_id") == "BOOKING"     # tạo xung đột vai trò giữa hai spec
        return {"requirements": [req("REQ-AUTH-001", "AUTH", pids[:2]), req("REQ-PROFILE-001", "PROFILE", pids[2:])],
                "role_matrix": [{"role": "User", "allowed_actions": [] if denied_login else ["login"],
                                 "denied_actions": ["login"] if denied_login else []}],
                "open_questions": [{"id": "Q-001", "question": "Thông báo lỗi?", "source_refs": pids[:1],
                                    "impacted_req_ids": ["REQ-AUTH-001"]}]}
    if agent == "testgen:test-designer":
        r = data["requirement"]
        covers = [c["id"] for c in r["business_rules"] + r["acceptance_criteria"]]
        if "rework" in data:
            tcs = data["rework"]["current_design"]["test_cases"]
            extra = dict(tcs[0], id="", title="case bổ sung theo finding")
            return {"req_id": r["id"], "test_cases": tcs + [extra], "not_applicable": []}
        tcs = [{"id": "", "title": f"{t.value} case", "req_ids": [r["id"]], "covers": covers, "type": t.value,
                "priority": "high", "technique": "EP", "preconditions": [], "test_data": ["a@b.c"],
                "steps": [{"action": "làm", "expected": ""}], "expected_result": "[CẦN XÁC NHẬN] thông báo",
                "source_refs": r["source_refs"]} for t in TCType]
        return {"req_id": r["id"], "test_cases": tcs, "not_applicable": []}
    if agent == "testgen:test-reviewer":
        rnd = pack["task_id"].split("-")[1]
        if rnd in review_major_rounds and data["module"] == "AUTH":
            return {"findings": [{"id": "", "kind": "missing_coverage", "severity": "major",
                                  "req_id": data["requirements"][0]["id"],
                                  "tc_ids": [], "detail": "thiếu case khóa tài khoản", "suggestion": "thêm case",
                                  "source_refs": pids[1:2]}]}
        return {"findings": []}
    if agent == "testgen:coverage-analyst":
        return {"gaps": [{"id": "", "kind": "cross_spec_flow", "severity": "minor", "req_ids": ["REQ-AUTH-001", "REQ-X"],
                          "detail": "luồng đăng nhập -> sửa hồ sơ", "suggestion": "thêm E2E", "source_refs": pids[:1]}]}
    if agent == "testgen:spec-consolidator":
        a, b = data["specs"][0], data["specs"][1]
        ra, rb = a["requirements"][0]["id"], b["requirements"][0]["id"]
        return {"cross_links": [{"req_id": ra, "related_req_id": rb, "reason": "đăng nhập trước khi đặt lịch"},
                                {"req_id": ra, "related_req_id": a["requirements"][1]["id"], "reason": "cùng spec"},
                                {"req_id": ra, "related_req_id": rb, "reason": "trùng"}],
                "gaps": [{"id": "x", "kind": "missing_scenario", "severity": "major", "req_ids": [ra, rb, "REQ-NOPE"],
                          "detail": "luồng E2E", "suggestion": "đăng nhập rồi đặt lịch", "source_refs": []}]}
    raise AssertionError(agent)


def drive(run_dir: Path, cfg: Config, agent=fake_agent, max_iter=50):
    """Đóng vai orchestrator: next -> subagent giả ghi output -> accept, cho đến khi hết dispatch."""
    dispatched: list[str] = []
    for _ in range(max_iter):
        res = next_action(Run(run_dir), cfg)
        if res["action"] != "dispatch":
            return res, dispatched
        assert len(res["tasks"]) <= cfg.max_parallel
        for t in res["tasks"]:
            assert Path(t["input"]).is_absolute() and Path(t["output"]).is_absolute()
            pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
            Path(t["output"]).write_text(json.dumps(agent(pack), ensure_ascii=False), encoding="utf-8")
            r = accept(Run(Path(t["input"]).parents[2]), cfg, t["task_id"])   # run của task (spec con khi là project)
            assert r["ok"], r
            dispatched.append(t["task_id"])
    raise AssertionError("không kết thúc")


# ---------------- tiền xử lý, schema, ID ----------------

def test_tag_paragraphs_uses_section_numbers():
    text, ids = tag_paragraphs("# 3.1 Đăng nhập\n\nĐoạn A\n\nĐoạn B\n\n## Khác\n\nĐoạn C")
    assert ids == ["§3.1-p1", "§3.1-p2", "§H2-p1"]
    assert "[§3.1-p2] Đoạn B" in text


def test_spec_prefix_and_images(tmp_path):
    f, img = tmp_path / "a.md", tmp_path / "w.png"
    f.write_text("# 3.1 X\n\nĐoạn A", encoding="utf-8")
    img.write_bytes(b"\x89PNG")
    s = load_spec([f, img], id_prefix="LOGIN")
    assert s.paragraph_ids == ["§LOGIN.3.1-p1"] and s.images == [img]


def test_strict_schema_is_closed():
    def walk(n):
        if isinstance(n, dict):
            if n.get("type") == "object":
                assert n["additionalProperties"] is False and set(n["required"]) == set(n["properties"])
            for v in n.values():
                walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)
    s = strict_schema(AnalysisResult)
    assert "$ref" not in json.dumps(s)
    walk(s)


def test_normalize_analysis_ids_and_prefix():
    a = AnalysisResult.model_validate({
        "requirements": [{"id": "REQ-AUTH-001", "title": "t", "type": "functional", "module": "AUTH",
                          "description": "d", "source_refs": [], "actors": [], "preconditions": [],
                          "business_rules": _crit(["a", "b"]), "acceptance_criteria": _crit(["c"]),
                          "related_req_ids": [], "ambiguities": []}],
        "role_matrix": [], "open_questions": [{"id": "Q-001", "question": "?", "source_refs": [],
                                               "impacted_req_ids": ["REQ-AUTH-001"]}]})
    normalize_analysis(a, "LOGIN")
    r = a.requirements[0]
    assert r.id == "REQ-LOGIN-AUTH-001"
    assert [c.id for c in r.business_rules] == ["BR-LOGIN-AUTH-001-1", "BR-LOGIN-AUTH-001-2"]
    assert r.acceptance_criteria[0].id == "AC-LOGIN-AUTH-001-1"
    assert a.open_questions[0].id == "Q-LOGIN-001" and a.open_questions[0].impacted_req_ids == ["REQ-LOGIN-AUTH-001"]


def test_normalize_design_keeps_valid_ids_and_renumbers_bad():
    tc = {"title": "t", "req_ids": ["REQ-X"], "covers": [], "type": "happy", "priority": "low", "technique": "EP",
          "preconditions": [], "test_data": [], "steps": [], "expected_result": "e", "source_refs": []}
    d = DesignResult.model_validate({"req_id": "WRONG", "not_applicable": [], "test_cases": [
        dict(tc, id="TC-AUTH-001-03"), dict(tc, id="bad"), dict(tc, id="TC-AUTH-001-03")]})
    normalize_design("REQ-AUTH-001", d)
    assert d.req_id == "REQ-AUTH-001"
    assert [t.id for t in d.test_cases] == ["TC-AUTH-001-03", "TC-AUTH-001-04", "TC-AUTH-001-05"]
    assert all(t.req_ids[0] == "REQ-AUTH-001" for t in d.test_cases)


# ---------------- máy trạng thái ----------------

def test_full_run_with_review_loop(run_dir, cfg):
    res, dispatched = drive(run_dir, cfg)
    assert res["action"] == "await_approval"
    # analysis, design r0 x2, review r0 x2 module, redesign r1 chỉ REQ-AUTH-001, review r1 chỉ AUTH, coverage
    assert dispatched == ["analysis", "design-r0-REQ-AUTH-001", "design-r0-REQ-PROFILE-001",
                          "review-r0-AUTH", "review-r0-PROFILE", "design-r1-REQ-AUTH-001", "review-r1-AUTH",
                          "coverage"]
    bundle = json.loads((run_dir / "bundle.json").read_text(encoding="utf-8"))
    auth = next(d for d in bundle["designs"] if d["req_id"] == "REQ-AUTH-001")
    assert len(auth["test_cases"]) == 6 and auth["test_cases"][-1]["id"] == "TC-AUTH-001-06"
    assert bundle["findings"] == []                      # vòng r1 không còn finding
    gaps = bundle["coverage"]["gaps"]
    scen = [g for g in gaps if g["kind"] == "missing_scenario"]
    assert scen and scen[0]["id"] == "GAP-S001" and scen[0]["req_ids"] == ["REQ-AUTH-001"]
    assert res["summary"]["criteria_covered"] == "4/4"
    for f in ["analysis.json", "designs_round0.json", "designs_round1.json", "review_round0.json",
              "review_round1.json", "designs_final.json", "findings.json", "coverage.json"]:
        assert (run_dir / f).exists(), f
    # chạy lại: không giao task nào nữa
    res2, again = drive(run_dir, cfg)
    assert res2["action"] == "await_approval" and again == []


def test_review_stops_at_max_rounds(run_dir, cfg):
    cfg.max_review_rounds = 1
    res, dispatched = drive(run_dir, cfg, agent=lambda p: fake_agent(p, review_major_rounds=("r0", "r1")))
    assert res["action"] == "await_approval"
    assert "design-r2-REQ-AUTH-001" not in dispatched
    findings = json.loads((run_dir / "findings.json").read_text(encoding="utf-8"))
    assert [f["id"] for f in findings] == ["F-001"] and findings[0]["severity"] == "major"


def test_max_parallel_limits_batch(run_dir, cfg):
    cfg.max_parallel = 1
    res, dispatched = drive(run_dir, cfg)
    assert res["action"] == "await_approval" and len(dispatched) == 8


def test_editing_agent_instructions_reruns_only_affected_tasks(run_dir, cfg):
    drive(run_dir, cfg)
    f = cfg.agent_file("coverage-analyst")
    f.write_text(f.read_text(encoding="utf-8") + "\n- quy tắc mới\n", encoding="utf-8")
    res, dispatched = drive(run_dir, cfg)
    assert res["action"] == "await_approval" and dispatched == ["coverage"]


def test_changing_spec_reruns_everything(tmp_path, run_dir, cfg):
    drive(run_dir, cfg)
    spec = tmp_path / "login.md"
    spec.write_text(SPEC + "\nThêm một đoạn mới.\n", encoding="utf-8")
    prepare([spec], run_dir, cfg)
    res, dispatched = drive(run_dir, cfg)
    assert dispatched[0] == "analysis" and "coverage" in dispatched


# ---------------- accept ----------------

def _first_task(run_dir, cfg):
    res = next_action(Run(run_dir), cfg)
    assert res["action"] == "dispatch"
    return res["tasks"][0]


def test_accept_rejects_missing_output(run_dir, cfg):
    t = _first_task(run_dir, cfg)
    r = accept(Run(run_dir), cfg, t["task_id"])
    assert not r["ok"] and "Không có output" in r["errors"][0]


def test_accept_rejects_extra_fields_and_bad_enum(run_dir, cfg):
    t = _first_task(run_dir, cfg)
    pack = json.loads(Path(t["input"]).read_text(encoding="utf-8"))
    out = fake_agent(pack)
    out["requirements"][0]["type"] = "feature"
    out["note"] = "trường thừa"
    Path(t["output"]).write_text(json.dumps(out), encoding="utf-8")
    r = accept(Run(run_dir), cfg, t["task_id"])
    assert not r["ok"]
    joined = " ".join(r["errors"])
    assert "requirements.0.type" in joined and "note" in joined


def test_accept_rejects_duplicate_requirement_ids(run_dir, cfg):
    t = _first_task(run_dir, cfg)
    out = fake_agent(json.loads(Path(t["input"]).read_text(encoding="utf-8")))
    out["requirements"][1]["id"] = out["requirements"][0]["id"]
    Path(t["output"]).write_text(json.dumps(out), encoding="utf-8")
    assert "bị trùng" in " ".join(accept(Run(run_dir), cfg, t["task_id"])["errors"])


def test_failures_are_reported_back_then_stop(run_dir, cfg):
    t = _first_task(run_dir, cfg)
    for i in range(cfg.max_task_failures):
        Path(t["output"]).write_text("{not json", encoding="utf-8")
        r = accept(Run(run_dir), cfg, t["task_id"])
        assert r["failures"] == i + 1
        if i + 1 < cfg.max_task_failures:
            nxt = next_action(Run(run_dir), cfg)
            assert nxt["action"] == "dispatch"
            assert nxt["tasks"][0]["previous_failures"] == i + 1
            assert "bị từ chối" in nxt["tasks"][0]["prompt"]
    res = next_action(Run(run_dir), cfg)
    assert res["action"] == "error" and t["task_id"] in res["message"]


def test_stale_output_is_removed_when_pack_changes(tmp_path, run_dir, cfg):
    t = _first_task(run_dir, cfg)
    Path(t["output"]).write_text("{}", encoding="utf-8")
    spec = tmp_path / "login.md"
    spec.write_text(SPEC + "\nĐoạn khác.\n", encoding="utf-8")
    prepare([spec], run_dir, cfg)
    next_action(Run(run_dir), cfg)                      # pack đổi theo context_hash
    assert not Path(t["output"]).exists()


def test_next_requires_prepare(tmp_path, cfg):
    res = next_action(Run(tmp_path / "empty"), cfg)
    assert res["action"] == "error" and "prepare" in res["message"]
