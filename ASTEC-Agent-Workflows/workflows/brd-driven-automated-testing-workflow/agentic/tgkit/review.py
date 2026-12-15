"""Human Approval (chép từ legacy review.py): xuất Excel, đọc kết quả duyệt, kiểm điều kiện duyệt,
sinh Approved Test Specification.

Vòng duyệt:
    tgkit next <dir>      -> await_approval, tự xuất testcases.xlsx + checklist.md
    QA sửa Excel          -> tgkit import <dir>   -> review.json + reviewed_bundle.json
    tgkit approve <dir> --check                   -> liệt kê điều kiện chưa đạt
    (chưa đạt: tgkit export <dir> để xuất lại Excel đã điền sẵn, QA sửa tiếp, import lại)
    tgkit approve <dir> --by <tên>                -> approved/approved_spec_v<n>.json (+ .xlsx)

Không sửa bundle.json (kết quả gốc của AI). Phần QA sửa nằm ở reviewed_bundle.json, kèm hash của
bundle.json lúc import: nếu run chạy lại làm bundle.json đổi, kết quả duyệt cũ bị coi là đã cũ.

Điều kiện duyệt (check_gate): đã import và còn mới; mọi spec xong; không còn case chưa duyệt hay
'Cần sửa'; case đã duyệt không còn [CẦN XÁC NHẬN]; mọi câu hỏi mở có trả lời; gap major được xử lý.
"""
from __future__ import annotations

import json
import logging
import re
import shutil
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from openpyxl import load_workbook
from pydantic import ValidationError

from . import checks
from . import exporter
from .exporter import (
    COL_ANSWER, COL_COMMENT, COL_COVERS, COL_DATA, COL_DECISION, COL_EXPECTED, COL_GAP_ID, COL_GAP_NOTE,
    COL_PRE, COL_PRIORITY, COL_Q_ID, COL_REFS, COL_REQ, COL_STATUS, COL_STEPS, COL_TC_ID, COL_TECH,
    COL_TITLE, COL_TYPE, GAP_SHEET, Q_SHEET, TC_SHEET,
)
from .manifest import Manifest, fingerprint, now, sha256_file
from .schemas import (
    RECOMPUTED_GAP_KINDS, ApprovedSpec, CoverageReport, DesignResult, GapDecision, GapReview,
    ReviewState, ReviewStatus, RunBundle, Severity, TCReview, TestCase, TestStep,
)

log = logging.getLogger("tgkit")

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
        raise FileNotFoundError(f"Không thấy {path}; hãy chạy `tgkit next` tới bước await_approval trước")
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


def build_coverage(bundle: RunBundle, approved_tcs: list[TestCase]) -> CoverageReport:
    """Coverage trên tập case ĐÃ DUYỆT: gap tính lại bằng code + gap LLM/consolidation giữ nguyên từ lúc chạy."""
    cov = checks.compute_coverage(bundle.analysis, approved_tcs, bundle.paragraph_ids)
    cov.gaps += [x for x in bundle.coverage.gaps if x.kind not in RECOMPUTED_GAP_KINDS]
    return cov


def working_for_export(run_dir: Path) -> tuple[RunBundle, ReviewState | None]:
    """Bundle + trạng thái duyệt dùng để xuất Excel.

    Nếu kết quả duyệt đã cũ (run chạy lại), xuất bundle mới và chỉ giữ trạng thái duyệt của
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
    bundle, prev_state, reviewed, stale = load_state(run_dir)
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

    # Gap hợp lệ = gap tính trên case ĐÃ DUYỆT sau lần import này (giống cổng duyệt)
    approved_now = [tc for tc in tcs if reviews[tc.id].status == ReviewStatus.approved]
    gap_ids = {g.id for g in build_coverage(bundle, approved_now).gaps}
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

    # Chuyển trạng thái duyệt so với lần import trước (case mới coi như xuất phát từ "chưa duyệt")
    prev_status = prev_state.test_cases if prev_state else {}
    transitions: dict[str, list[str]] = {}
    for tid, r in reviews.items():
        before = prev_status.get(tid, TCReview()).status
        if before != r.status:
            transitions.setdefault(f"{before.value} -> {r.status.value}", []).append(tid)
    summary = {
        "imported_at": state.imported_at,
        "file": str(xlsx),
        "added": [t.id for t in tcs if t.id not in old],
        "changed": [t.id for t in tcs if t.id in old and old[t.id] != t],
        "removed_from_excel": removed,
        "status": dict(Counter(r.status.value for r in reviews.values())),
        "status_transitions": {k: {"count": len(v), "ids": v} for k, v in transitions.items()},
        "answers": len(answers),
        "gap_decisions": len(gaps),
    }
    with p["log"].open("a", encoding="utf-8") as f:
        f.write(json.dumps(summary, ensure_ascii=False) + "\n")
    return summary


# ---------- Cổng duyệt ----------

@dataclass
class Gate:
    blockers: list[str] = field(default_factory=list)
    bundle: RunBundle | None = None
    state: ReviewState | None = None
    approved_tcs: list[TestCase] = field(default_factory=list)
    coverage: CoverageReport | None = None


def check_gate(run_dir: Path) -> Gate:
    bundle, state, reviewed, stale = load_state(run_dir)
    g = Gate(bundle=reviewed or bundle, state=state)
    if state is None:
        g.blockers.append("Chưa import kết quả duyệt: chạy `tgkit import <thư mục run>`")
        return g
    if stale:
        g.blockers.append("bundle.json đã thay đổi sau lần import (run chạy lại): "
                          "`tgkit export` để xuất Excel mới, duyệt lại rồi `tgkit import`")
    b = g.bundle
    for s in b.specs:
        if s.status != "done":
            g.blockers.append(f"Spec {s.spec_id or '-'} chưa chạy xong ({s.status}): {s.error}")

    pending, change, unconfirmed = [], [], []
    for tc in b.all_test_cases():
        st = state.test_cases.get(tc.id, TCReview()).status
        if st == ReviewStatus.pending:
            pending.append(tc.id)
        elif st == ReviewStatus.needs_change:
            change.append(tc.id)
        elif st == ReviewStatus.approved:
            g.approved_tcs.append(tc)
            texts = [tc.expected_result, *(s.expected for s in tc.steps)]
            if any(NEEDS_CONFIRM in t for t in texts):
                unconfirmed.append(tc.id)

    def block(msg: str, ids: list[str]) -> None:
        if ids:
            g.blockers.append(f"{msg} ({len(ids)}): {', '.join(ids[:15])}{' ...' if len(ids) > 15 else ''}")

    block("Test case chưa duyệt", pending)
    block("Test case đang 'Cần sửa'", change)
    block(f"Test case đã duyệt nhưng còn {NEEDS_CONFIRM} trong kết quả mong đợi", unconfirmed)
    block("Câu hỏi mở chưa có trả lời", [q.id for q in b.analysis.open_questions
                                          if not state.answers.get(q.id, "").strip()])
    if not g.approved_tcs:
        g.blockers.append("Không có test case nào được duyệt")

    cov = build_coverage(b, g.approved_tcs)
    g.coverage = cov
    open_gaps = []
    for x in cov.gaps:
        if x.severity != Severity.major:
            continue
        d = state.gaps.get(x.id, GapReview()).decision
        # Gap tính bằng code chỉ hết khi thực sự có case phủ, hoặc QA chấp nhận bỏ qua
        ok = d == GapDecision.waived if x.kind in RECOMPUTED_GAP_KINDS else d != GapDecision.none
        if not ok:
            open_gaps.append(x.id)
    block("Gap coverage major chưa xử lý (bổ sung case, hoặc 'Quyết định QA' trong sheet Coverage)", open_gaps)
    return g


def _versions(approved_dir: Path) -> list[tuple[int, Path]]:
    out = []
    for f in approved_dir.glob("approved_spec_v*.json"):
        m = re.fullmatch(r"approved_spec_v(\d+)\.json", f.name)
        if m:
            out.append((int(m.group(1)), f))
    return sorted(out)


def approve(run_dir: Path, approved_by: str) -> tuple[Gate, Path | None]:
    """Trả (gate, file đã tạo). File None khi chưa đạt điều kiện hoặc nội dung không đổi so với bản trước."""
    g = check_gate(run_dir)
    if g.blockers:
        return g, None
    b, state, cov = g.bundle, g.state, g.coverage
    gap_ids = {x.id for x in cov.gaps}
    decisions = {k: v for k, v in state.gaps.items() if k in gap_ids}
    answers = {q.id: state.answers[q.id] for q in b.analysis.open_questions if q.id in state.answers}
    content = fingerprint(
        json.dumps([s.model_dump(mode="json") for s in b.specs], ensure_ascii=False),
        b.analysis.model_dump_json(), json.dumps(answers, ensure_ascii=False, sort_keys=True),
        json.dumps([tc.model_dump(mode="json") for tc in g.approved_tcs], ensure_ascii=False),
        cov.model_dump_json(),
        json.dumps({k: v.model_dump(mode="json") for k, v in sorted(decisions.items())}, ensure_ascii=False),
    )
    out_dir = _paths(run_dir)["approved"]
    out_dir.mkdir(exist_ok=True)
    versions = _versions(out_dir)
    if versions:
        last_n, last_p = versions[-1]
        last = ApprovedSpec.model_validate_json(last_p.read_text(encoding="utf-8"))
        if last.content_sha256 == content:
            log.info("Nội dung không đổi so với v%d (%s); không tạo version mới", last_n, last_p.name)
            return g, None
    n = (versions[-1][0] + 1) if versions else 1
    spec = ApprovedSpec(
        version=n, approved_by=approved_by, approved_at=now(),
        base_bundle_sha256=state.base_bundle_sha256, content_sha256=content,
        specs=b.specs, analysis=b.analysis, answers=answers, test_cases=g.approved_tcs,
        coverage=cov, gap_decisions=decisions,
    )
    path = out_dir / f"approved_spec_v{n}.json"
    with path.open("x", encoding="utf-8") as f:   # không bao giờ ghi đè bản đã duyệt
        f.write(spec.model_dump_json(indent=2))

    # Bản Excel/checklist của bản đã duyệt, chỉ gồm case đã duyệt
    by_req: dict[str, list[TestCase]] = {}
    for tc in g.approved_tcs:
        by_req.setdefault(tc.req_ids[0], []).append(tc)
    approved_bundle = RunBundle(
        analysis=b.analysis, findings=[], coverage=cov, paragraph_ids=b.paragraph_ids, specs=b.specs,
        designs=[DesignResult(req_id=r.id, test_cases=by_req[r.id], not_applicable=[])
                 for r in b.analysis.requirements if r.id in by_req],
    )
    view = ReviewState(base_bundle_sha256=state.base_bundle_sha256, answers=answers, gaps=decisions,
                       test_cases={tc.id: TCReview(status=ReviewStatus.approved,
                                                   comment=state.test_cases[tc.id].comment)
                                   for tc in g.approved_tcs})
    exporter.export_excel(approved_bundle, out_dir / f"approved_spec_v{n}.xlsx", view)
    exporter.export_markdown_checklist(approved_bundle, out_dir / f"approved_spec_v{n}_checklist.md")
    return g, path


# ---------- Xuất Excel và trạng thái cho `tgkit next` ----------

def export(run_dir: Path) -> dict:
    """Xuất testcases.xlsx + checklist.md. Nếu đã import kết quả duyệt, Excel được điền sẵn
    trạng thái duyệt/câu trả lời/quyết định gap để QA làm tiếp vòng sau."""
    bundle, state = working_for_export(run_dir)
    if state is not None:
        # Sheet Coverage phải liệt kê đúng các gap tính trên case đã duyệt (kể cả gap tính lại bằng code)
        approved = [tc for tc in bundle.all_test_cases()
                    if state.test_cases.get(tc.id, TCReview()).status == ReviewStatus.approved]
        bundle = bundle.model_copy(update={"coverage": build_coverage(bundle, approved)})
    xlsx = run_dir / "testcases.xlsx"
    m = Manifest(run_dir)
    out: dict = {}
    # QA có thể đang sửa file Excel trong thư mục run: không ghi đè mất phần đã sửa chưa import
    last = m.data.get("exported_mtime")
    if xlsx.exists() and (last is None or xlsx.stat().st_mtime > last + 1):
        backup = xlsx.with_name(f"testcases.{datetime.now():%Y%m%d-%H%M%S}.bak.xlsx")
        shutil.copy2(xlsx, backup)
        out["backup"] = str(backup)
        out["warning"] = f"testcases.xlsx đã bị sửa sau lần xuất trước; đã sao lưu sang {backup.name}"
    try:
        exporter.export_excel(bundle, xlsx, state)
    except PermissionError as e:
        raise RuntimeError(f"Không ghi được {xlsx}: hãy đóng file trong Excel rồi chạy lại") from e
    md = exporter.export_markdown_checklist(bundle, run_dir / "checklist.md")
    m.set(exported_mtime=xlsx.stat().st_mtime, exported_bundle_sha256=sha256_file(_paths(run_dir)["bundle"]))
    return {"excel": str(xlsx), "checklist": str(md), **out}


def latest_approved(run_dir: Path) -> tuple[int, Path, ApprovedSpec] | None:
    versions = _versions(_paths(run_dir)["approved"])
    if not versions:
        return None
    n, path = versions[-1]
    return n, path, ApprovedSpec.model_validate_json(path.read_text(encoding="utf-8"))


def review_status(run_dir: Path) -> dict:
    """Tình trạng duyệt của run, dùng cho kết quả `tgkit next`."""
    p = _paths(run_dir)
    g = check_gate(run_dir)
    out: dict = {
        "excel": str(run_dir / "testcases.xlsx"),
        "imported_at": g.state.imported_at if g.state else "",
        "blockers": g.blockers,
    }
    last = latest_approved(run_dir)
    if last:
        n, path, spec = last
        out["approved"] = {"version": n, "file": str(path), "approved_by": spec.approved_by,
                           "approved_at": spec.approved_at,
                           "current": spec.base_bundle_sha256 == sha256_file(p["bundle"])}
    return out


def on_await_approval(run_dir: Path, res: dict) -> dict:
    """Bổ sung kết quả `next` khi run dừng ở cổng duyệt: tự xuất Excel nếu chưa có hoặc bundle.json
    đã đổi, kèm tình trạng duyệt. Bản duyệt mới nhất còn khớp bundle.json thì action = approved."""
    m = Manifest(run_dir)
    bundle_sha = sha256_file(_paths(run_dir)["bundle"])
    if not (run_dir / "testcases.xlsx").exists() or m.data.get("exported_bundle_sha256") != bundle_sha:
        res["exported"] = export(run_dir)
    st = review_status(run_dir)
    res["review"] = st
    if st.get("approved", {}).get("current"):
        res["action"] = "approved"
        res["message"] = (f"Đã duyệt: version {st['approved']['version']} ({st['approved']['file']}). "
                          "Muốn sửa tiếp: QA sửa Excel, `tgkit import`, rồi `tgkit approve --by <tên>` để tạo version mới.")
    elif st["blockers"]:
        res["message"] = ("Phase 1 (AI) xong; chờ QA duyệt file Excel (điền các cột màu vàng), "
                          "rồi `tgkit import` và `tgkit approve --by <tên>`. Điều kiện chưa đạt: xem review.blockers.")
    else:
        res["message"] = "Đã đạt mọi điều kiện duyệt; chờ người duyệt chạy `tgkit approve --by <tên>`."
    return res
