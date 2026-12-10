"""Human Approval: đọc kết quả duyệt từ Excel, kiểm tra điều kiện duyệt, sinh Approved Test Specification.

Vòng duyệt:
    testgen run/project  -> testcases.xlsx
    QA sửa Excel         -> testgen import <dir>   -> review.json + reviewed_bundle.json
    testgen approve <dir> --check                  -> liệt kê điều kiện chưa đạt
    (chưa đạt: testgen export <dir> để xuất lại Excel đã điền sẵn, QA sửa tiếp, import lại)
    testgen approve <dir> --by <tên>               -> approved/approved_spec_v<n>.json (+ .xlsx)

Không sửa bundle.json (kết quả gốc của AI). Phần QA sửa nằm ở reviewed_bundle.json, kèm hash của
bundle.json lúc import: nếu pipeline chạy lại làm bundle.json đổi, kết quả duyệt cũ bị coi là đã cũ.
"""
from __future__ import annotations

import json
import logging
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from openpyxl import load_workbook
from pydantic import ValidationError

from . import checks
from .agents import exporter
from .agents.exporter import (
    COL_ANSWER, COL_COMMENT, COL_COVERS, COL_DATA, COL_DECISION, COL_EXPECTED, COL_GAP_ID, COL_GAP_NOTE,
    COL_PRE, COL_PRIORITY, COL_Q_ID, COL_REFS, COL_REQ, COL_STATUS, COL_STEPS, COL_TC_ID, COL_TECH,
    COL_TITLE, COL_TYPE, GAP_SHEET, Q_SHEET, TC_SHEET,
)
from .manifest import fingerprint, now, sha256_file
from .schemas import (
    RECOMPUTED_GAP_KINDS, ApprovedSpec, CoverageReport, DesignResult, GapDecision, GapReview,
    ReviewState, ReviewStatus, RunBundle, Severity, TCReview, TestCase, TestStep,
)

log = logging.getLogger("testgen")

NEEDS_CONFIRM = "[CẦN XÁC NHẬN]"

_STATUS_ALIASES = {
    "": ReviewStatus.pending, "chưa duyệt": ReviewStatus.pending, "pending": ReviewStatus.pending,
    "đã duyệt": ReviewStatus.approved, "duyệt": ReviewStatus.approved, "approved": ReviewStatus.approved,
    "ok": ReviewStatus.approved,
    "loại bỏ": ReviewStatus.rejected, "loại": ReviewStatus.rejected, "từ chối": ReviewStatus.rejected,
    "rejected": ReviewStatus.rejected,
    "cần sửa": ReviewStatus.needs_change, "needs change": ReviewStatus.needs_change,
    "needs_change": ReviewStatus.needs_change,
}
_GAP_ALIASES = {
    "": GapDecision.none,
    "chấp nhận bỏ qua": GapDecision.waived, "bỏ qua": GapDecision.waived, "waived": GapDecision.waived,
    "đã bổ sung tc": GapDecision.resolved, "đã bổ sung": GapDecision.resolved, "resolved": GapDecision.resolved,
}


class ReviewImportError(RuntimeError):
    def __init__(self, errors: list[str]):
        super().__init__("File duyệt có lỗi, chưa import gì:\n" + "\n".join(f"  - {e}" for e in errors))
        self.errors = errors


# ---------- Trạng thái làm việc ----------

def _paths(run_dir: Path) -> dict[str, Path]:
    return {
        "bundle": run_dir / "bundle.json",
        "reviewed": run_dir / "reviewed_bundle.json",
        "state": run_dir / "review.json",
        "log": run_dir / "review_log.jsonl",
        "approved": run_dir / "approved",
    }


def _load_bundle(path: Path) -> RunBundle:
    if not path.exists():
        raise FileNotFoundError(f"Không thấy {path}; hãy chạy pipeline trước")
    return RunBundle.model_validate_json(path.read_text(encoding="utf-8"))


def load_state(run_dir: Path) -> tuple[RunBundle, ReviewState | None, RunBundle | None, bool]:
    """(bundle gốc, review state, reviewed bundle, stale). stale = bundle.json đổi sau lần import."""
    p = _paths(run_dir)
    bundle = _load_bundle(p["bundle"])
    if not (p["state"].exists() and p["reviewed"].exists()):
        return bundle, None, None, False
    state = ReviewState.model_validate_json(p["state"].read_text(encoding="utf-8"))
    reviewed = RunBundle.model_validate_json(p["reviewed"].read_text(encoding="utf-8"))
    return bundle, state, reviewed, state.base_bundle_sha256 != sha256_file(p["bundle"])


def working_for_export(run_dir: Path) -> tuple[RunBundle, ReviewState | None]:
    """Bundle + trạng thái duyệt dùng để xuất Excel.

    Nếu kết quả duyệt đã cũ (pipeline chạy lại), xuất bundle mới và chỉ giữ trạng thái duyệt của
    test case/câu hỏi/gap có nội dung KHÔNG đổi, để QA không vô tình duyệt nội dung đã thay đổi."""
    bundle, state, reviewed, stale = load_state(run_dir)
    if state is None:
        return bundle, None
    if not stale:
        return reviewed, state
    log.warning("bundle.json đã thay đổi sau lần import gần nhất: chỉ giữ trạng thái duyệt của phần không đổi")
    old_tc = {tc.id: tc for tc in reviewed.all_test_cases()}
    old_q = {q.id: q.question for q in reviewed.analysis.open_questions}
    old_g = {g.id: g.detail for g in reviewed.coverage.gaps}
    carried = ReviewState(
        base_bundle_sha256=state.base_bundle_sha256,
        test_cases={tc.id: state.test_cases[tc.id] for tc in bundle.all_test_cases()
                    if tc.id in state.test_cases and old_tc.get(tc.id) == tc},
        answers={q.id: state.answers[q.id] for q in bundle.analysis.open_questions
                 if q.id in state.answers and old_q.get(q.id) == q.question},
        gaps={g.id: state.gaps[g.id] for g in bundle.coverage.gaps
              if g.id in state.gaps and old_g.get(g.id) == g.detail},
    )
    return bundle, carried


# ---------- Đọc Excel ----------

def _text(v) -> str:
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def parse_list(text: str) -> list[str]:
    out = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith(("- ", "• ", "* ")):
            line = line[2:].strip()
        elif line in {"-", "•", "*"}:
            line = ""
        if line:
            out.append(line)
    return out


def parse_ids(text: str) -> list[str]:
    return [x.strip() for x in re.split(r"[,;\n]", text) if x.strip()]


_STEP = re.compile(r"^\s*(\d+)\s*[.)]\s*(.*)$")


def parse_steps(text: str) -> list[TestStep]:
    """Đọc "<n>. hành động  → mong đợi"; dòng không đánh số được nối vào bước trước."""
    steps: list[list[str]] = []
    for line in text.splitlines():
        if not line.strip():
            continue
        m = _STEP.match(line)
        body = m.group(2) if m else line.strip()
        if m or not steps:
            steps.append([body])
        else:
            steps[-1].append(body)
    out = []
    for parts in steps:
        body = " ".join(p.strip() for p in parts)
        action, _, expected = body.partition("→")
        out.append(TestStep(action=action.strip(), expected=expected.strip()))
    return [s for s in out if s.action]


def _rows(wb, sheet: str, required: list[str], errors: list[str]):
    if sheet not in wb.sheetnames:
        errors.append(f"Thiếu sheet {sheet}")
        return
    ws = wb[sheet]
    header = {_text(c.value): i for i, c in enumerate(ws[1])}
    missing = [h for h in required if h not in header]
    if missing:
        errors.append(f"Sheet {sheet} thiếu cột: {', '.join(missing)}")
        return
    for n, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        values = {h: _text(row[i]) if i < len(row) else "" for h, i in header.items()}
        if any(values.values()):
            yield n, values


def import_review(run_dir: Path, xlsx: Path | None = None) -> dict:
    p = _paths(run_dir)
    xlsx = xlsx or run_dir / "testcases.xlsx"
    bundle, _state, reviewed, stale = load_state(run_dir)
    working = reviewed if (reviewed is not None and not stale) else bundle
    a = bundle.analysis
    req_ids = {r.id for r in a.requirements}
    criteria = {c.id for r in a.requirements for c in [*r.business_rules, *r.acceptance_criteria]}
    old = {tc.id: tc for tc in working.all_test_cases()}

    wb = load_workbook(xlsx, data_only=True)
    errors: list[str] = []
    tcs: list[TestCase] = []
    reviews: dict[str, TCReview] = {}
    tc_cols = [COL_TC_ID, COL_REQ, COL_TITLE, COL_TYPE, COL_PRIORITY, COL_TECH, COL_COVERS, COL_PRE, COL_DATA,
               COL_STEPS, COL_EXPECTED, COL_REFS, COL_STATUS, COL_COMMENT]
    for n, v in _rows(wb, TC_SHEET, tc_cols, errors):
        where = f"{TC_SHEET} dòng {n}"
        tid = v[COL_TC_ID]
        if not tid:
            errors.append(f"{where}: thiếu TC ID")
            continue
        if tid in reviews:
            errors.append(f"{where}: TC ID {tid} bị trùng")
            continue
        status = _STATUS_ALIASES.get(v[COL_STATUS].lower())
        if status is None:
            errors.append(f"{where}: trạng thái duyệt không hợp lệ: {v[COL_STATUS]!r}")
            continue
        row_err: list[str] = []
        rids = parse_ids(v[COL_REQ])
        if not rids or any(r not in req_ids for r in rids):
            row_err.append(f"Requirement không hợp lệ: {v[COL_REQ]!r}")
        covers = parse_ids(v[COL_COVERS])
        bad = [c for c in covers if c not in criteria]
        if bad:
            row_err.append(f"Phủ (BR/AC) không tồn tại: {bad}")
        steps = parse_steps(v[COL_STEPS])
        if not steps:
            row_err.append("thiếu các bước")
        if not v[COL_EXPECTED]:
            row_err.append("thiếu kết quả mong đợi")
        tc = None
        if not row_err:
            try:
                tc = TestCase(
                    id=tid, title=v[COL_TITLE], req_ids=rids, covers=covers, type=v[COL_TYPE].lower(),
                    priority=v[COL_PRIORITY].lower() or "medium", technique=v[COL_TECH],
                    preconditions=parse_list(v[COL_PRE]), test_data=parse_list(v[COL_DATA]), steps=steps,
                    expected_result=v[COL_EXPECTED], source_refs=parse_ids(v[COL_REFS]),
                )
            except ValidationError as e:
                row_err.append("; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors()))
        if row_err:
            # Case bị loại thì không bắt sửa cho hợp lệ: giữ nội dung cũ
            if status == ReviewStatus.rejected and tid in old:
                tc = old[tid]
            else:
                errors += [f"{where} ({tid}): {e}" for e in row_err]
                continue
        tcs.append(tc)
        reviews[tid] = TCReview(status=status, comment=v[COL_COMMENT])

    removed = [tid for tid in old if tid not in reviews]
    for tid in removed:  # xóa dòng khỏi Excel = loại bỏ, vẫn giữ lại để truy vết
        tcs.append(old[tid])
        reviews[tid] = TCReview(status=ReviewStatus.rejected, comment="Đã xóa khỏi file Excel")

    q_ids = {q.id for q in a.open_questions}
    answers = {}
    for n, v in _rows(wb, Q_SHEET, [COL_Q_ID, COL_ANSWER], errors):
        if v[COL_Q_ID] in q_ids and v[COL_ANSWER]:
            answers[v[COL_Q_ID]] = v[COL_ANSWER]

    gap_ids = {g.id for g in bundle.coverage.gaps}
    gaps: dict[str, GapReview] = {}
    for n, v in _rows(wb, GAP_SHEET, [COL_GAP_ID, COL_DECISION, COL_GAP_NOTE], errors):
        d = _GAP_ALIASES.get(v[COL_DECISION].lower())
        if d is None:
            errors.append(f"{GAP_SHEET} dòng {n}: quyết định không hợp lệ: {v[COL_DECISION]!r}")
        elif v[COL_GAP_ID] in gap_ids and (d != GapDecision.none or v[COL_GAP_NOTE]):
            gaps[v[COL_GAP_ID]] = GapReview(decision=d, note=v[COL_GAP_NOTE])

    if errors:
        raise ReviewImportError(errors)

    # Gom lại theo requirement chính, giữ not_applicable của bản thiết kế
    by_req: dict[str, list[TestCase]] = {}
    for tc in tcs:
        by_req.setdefault(tc.req_ids[0], []).append(tc)
    na = {d.req_id: d.not_applicable for d in working.designs}
    designs = [DesignResult(req_id=r.id, test_cases=by_req.get(r.id, []), not_applicable=na.get(r.id, []))
               for r in a.requirements if r.id in by_req or r.id in na]
    new_reviewed = bundle.model_copy(update={"designs": designs})

    state = ReviewState(
        base_bundle_sha256=sha256_file(p["bundle"]), source_file=str(xlsx), imported_at=now(),
        test_cases=reviews, answers=answers, gaps=gaps,
    )
    p["reviewed"].write_text(new_reviewed.model_dump_json(indent=2), encoding="utf-8")
    p["state"].write_text(state.model_dump_json(indent=2), encoding="utf-8")

    summary = {
        "imported_at": state.imported_at,
        "file": str(xlsx),
        "added": [t.id for t in tcs if t.id not in old],
        "changed": [t.id for t in tcs if t.id in old and old[t.id] != t],
        "removed_from_excel": removed,
        "status": dict(Counter(r.status.value for r in reviews.values())),
        "answers": len(answers),
        "gap_decisions": len(gaps),
    }
    with p["log"].open("a", encoding="utf-8") as f:
        f.write(json.dumps(summary, ensure_ascii=False) + "\n")
    return summary


