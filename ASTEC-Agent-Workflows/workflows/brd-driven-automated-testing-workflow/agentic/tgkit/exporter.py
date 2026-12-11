"""Xuất Excel (phiếu duyệt) và checklist từ bundle.json, hoàn toàn bằng code (chép từ legacy exporter.py).

Ma trận truy vết, coverage và checklist được tính từ JSON nên không có chuyện LLM "bịa" liên kết.

File Excel cũng là phiếu duyệt: QA sửa trực tiếp sheet TestCases (nội dung, Trạng thái duyệt,
Ghi chú), OpenQuestions (Trả lời) và Coverage (Quyết định QA), rồi `tgkit import` đọc lại.
`review.py` đọc theo TÊN cột, nên đổi thứ tự cột không sao; đổi tên cột thì sửa cả hằng số dưới đây.
Giữ nguyên tên cột và sheet của legacy để file Excel hai bên dùng chung được.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from .schemas import (
    GapDecision, ReviewState, ReviewStatus, RunBundle, Severity, TCType, TestCase,
)

HEADER_FILL = PatternFill("solid", fgColor="DDEBF7")
REVIEW_FILL = PatternFill("solid", fgColor="FFF2CC")   # cột QA cần điền
WRAP = Alignment(wrap_text=True, vertical="top")

# Nhãn hiển thị trong Excel <-> giá trị lưu trong JSON
STATUS_LABELS = {
    ReviewStatus.approved: "Đã duyệt",
    ReviewStatus.rejected: "Loại bỏ",
    ReviewStatus.needs_change: "Cần sửa",
    ReviewStatus.pending: "",
}
GAP_LABELS = {
    GapDecision.waived: "Chấp nhận bỏ qua",
    GapDecision.resolved: "Đã bổ sung TC",
    GapDecision.none: "",
}

# Tên cột mà `testgen import` đọc lại
TC_SHEET, Q_SHEET, GAP_SHEET = "TestCases", "OpenQuestions", "Coverage"
COL_TC_ID, COL_REQ, COL_TITLE, COL_TYPE, COL_PRIORITY = "TC ID", "Requirement", "Tiêu đề", "Loại", "Ưu tiên"
COL_TECH, COL_COVERS, COL_PRE, COL_DATA = "Kỹ thuật", "Phủ (BR/AC)", "Tiền điều kiện", "Dữ liệu test"
COL_STEPS, COL_EXPECTED, COL_REFS = "Các bước", "Kết quả mong đợi", "Nguồn"
COL_STATUS, COL_COMMENT = "Trạng thái duyệt", "Ghi chú QA lead"
COL_Q_ID, COL_ANSWER = "ID", "Trả lời (BA)"
COL_GAP_ID, COL_DECISION, COL_GAP_NOTE = "ID", "Quyết định QA", "Ghi chú QA"


def _sheet(wb: Workbook, title: str, headers: list[str], rows: list[list], widths: list[int],
           review_cols: tuple[str, ...] = ()):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = REVIEW_FILL if c.value in review_cols else HEADER_FILL
    for row in rows:
        ws.append(row)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    ws.freeze_panes = "A2"
    return ws


def _dropdown(ws, header: str, values: list[str], n_rows: int) -> None:
    col = next(i for i, c in enumerate(ws[1], 1) if c.value == header)
    letter = get_column_letter(col)
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"{letter}2:{letter}{max(n_rows + 1, 2) + 200}")  # chừa dòng để QA thêm case mới


def _lines(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items)


def _one_line(text: str) -> str:
    # Chỉ nối các dòng; KHÔNG gộp khoảng trắng bên trong dòng vì dữ liệu test có thể cố ý chứa
    # nhiều dấu cách (ví dụ Họ tên = '   '). Legacy gộp cả hai, làm đổi dữ liệu khi import lại.
    return " ".join(line.strip() for line in text.splitlines() if line.strip())


def format_steps(tc: TestCase) -> str:
    """Định dạng mà review.parse_steps đọc lại được: "<n>. <hành động>  → <mong đợi>"."""
    out = []
    for i, s in enumerate(tc.steps, 1):
        action = _one_line(s.action)
        expected = _one_line(s.expected)
        out.append(f"{i}. {action}" + (f"  → {expected}" if expected else ""))
    return "\n".join(out)


def _pct(a: int, b: int) -> str:
    return f"{a}/{b} ({a / b:.0%})" if b else "0/0"


def export_excel(bundle: RunBundle, path: Path, state: ReviewState | None = None) -> Path:
    wb = Workbook()
    wb.remove(wb.active)
    a = bundle.analysis
    tcs = bundle.all_test_cases()
    cov = bundle.coverage
    tc_review = state.test_cases if state else {}
    answers = state.answers if state else {}
    gap_review = state.gaps if state else {}
    multi = len(bundle.specs) > 1
    spec_of = {rid: s.spec_id for s in bundle.specs for rid in s.req_ids}

    # ---- Summary ----
    st = cov.stats
    status_count = defaultdict(int)
    for tc in tcs:
        status_count[tc_review.get(tc.id).status if tc.id in tc_review else ReviewStatus.pending] += 1
    rows = [
        ["Spec", "\n".join(f"{s.spec_id or '-'}: {s.status}" + (f" ({s.error})" if s.error else "")
                           + f" — {', '.join(Path(x).name for x in s.sources)}" for s in bundle.specs)],
        ["Requirement", len(a.requirements)],
        ["Requirement có test case", _pct(st.requirements_with_tc, st.requirements)],
        ["BR/AC được phủ", _pct(st.criteria_covered, st.criteria)],
        ["Đoạn spec được trích dẫn", _pct(st.paragraphs_referenced, st.paragraphs)],
        ["Test case", len(tcs)],
        ["Gap coverage (major / minor)",
         f"{sum(1 for g in cov.gaps if g.severity == Severity.major)} / "
         f"{sum(1 for g in cov.gaps if g.severity == Severity.minor)}"],
        ["Câu hỏi mở đã trả lời", _pct(sum(1 for q in a.open_questions if answers.get(q.id, "").strip()),
                                       len(a.open_questions))],
        ["Trạng thái duyệt", ", ".join(f"{STATUS_LABELS[s] or 'Chưa duyệt'}: {n}" for s, n in status_count.items())],
        ["Hướng dẫn duyệt",
         "Điền các cột màu vàng: TestCases (Trạng thái duyệt, Ghi chú; được sửa nội dung, thêm dòng case mới), "
         "OpenQuestions (Trả lời), Coverage (Quyết định QA cho gap major). Sau đó chạy: tgkit import <thư mục run>, "
         "rồi tgkit approve <thư mục run> --by <tên> (trong Claude Code: nhờ Claude chạy hai lệnh này)."],
    ]
    _sheet(wb, "Summary", ["Mục", "Giá trị"], rows, [30, 100])

    # ---- Requirements ----
    _sheet(wb, "Requirements",
           ["ID", *(["Spec"] if multi else []), "Module", "Loại", "Tiêu đề", "Mô tả", "Quy tắc nghiệp vụ",
            "Tiêu chí chấp nhận", "Vai trò", "Requirement liên quan", "Nguồn", "Điểm mơ hồ"],
           [[r.id, *([spec_of.get(r.id, "")] if multi else []), r.module, r.type.value, r.title, r.description,
             _lines([f"{c.id}: {c.text}" for c in r.business_rules]),
             _lines([f"{c.id}: {c.text}" for c in r.acceptance_criteria]),
             ", ".join(r.actors), ", ".join(r.related_req_ids), ", ".join(r.source_refs),
             _lines(r.ambiguities)] for r in a.requirements],
           [18, *([10] if multi else []), 10, 14, 30, 45, 50, 50, 16, 20, 16, 40])

    # ---- TestCases (phiếu duyệt) ----
    tc_headers = [COL_TC_ID, COL_REQ, COL_TITLE, COL_TYPE, COL_PRIORITY, COL_TECH, COL_COVERS, COL_PRE,
                  COL_DATA, COL_STEPS, COL_EXPECTED, COL_REFS, COL_STATUS, COL_COMMENT]
    tc_rows = []
    for tc in tcs:
        rv = tc_review.get(tc.id)
        tc_rows.append([tc.id, ", ".join(tc.req_ids), tc.title, tc.type.value, tc.priority.value, tc.technique,
                        ", ".join(tc.covers), _lines(tc.preconditions), _lines(tc.test_data), format_steps(tc),
                        tc.expected_result, ", ".join(tc.source_refs),
                        STATUS_LABELS[rv.status] if rv else "", rv.comment if rv else ""])
    ws = _sheet(wb, TC_SHEET, tc_headers, tc_rows, [20, 20, 35, 13, 9, 14, 22, 30, 30, 55, 40, 14, 14, 30],
                review_cols=(COL_STATUS, COL_COMMENT))
    _dropdown(ws, COL_STATUS, [v for v in STATUS_LABELS.values() if v], len(tc_rows))
    _dropdown(ws, COL_TYPE, [t.value for t in TCType], len(tc_rows))
    _dropdown(ws, COL_PRIORITY, ["high", "medium", "low"], len(tc_rows))

    # ---- Checklist: mỗi test case một dòng kiểm, nhóm theo requirement ----
    checklist_rows = []
    by_req = defaultdict(list)
    for tc in tcs:
        by_req[tc.req_ids[0]].append(tc)
    for r in a.requirements:
        for tc in by_req.get(r.id, []):
            checklist_rows.append([r.module, r.id, tc.id, f"[{tc.type.value}] {tc.title}", tc.expected_result, ""])
    _sheet(wb, "Checklist", ["Module", "Requirement", "TC ID", "Mục kiểm tra", "Mong đợi", "Đạt (Y/N)"],
           checklist_rows, [10, 20, 20, 60, 50, 10])

    # ---- Traceability: requirement ↔ test case, số case theo loại, BR/AC chưa phủ ----
    types = list(TCType)
    covered = {c for tc in tcs for c in tc.covers}
    trace_rows = []
    for r in a.requirements:
        linked = [tc for tc in tcs if r.id in tc.req_ids]
        counts = [sum(1 for tc in linked if tc.type == t) for t in types]
        na = next((d.not_applicable for d in bundle.designs if d.req_id == r.id), [])
        crit = [*r.business_rules, *r.acceptance_criteria]
        trace_rows.append([r.id, r.title, len(linked), *counts,
                           _pct(sum(1 for c in crit if c.id in covered), len(crit)),
                           ", ".join(c.id for c in crit if c.id not in covered),
                           ", ".join(tc.id for tc in linked),
                           _lines([f"{n.type.value}: {n.reason}" for n in na])])
    _sheet(wb, "Traceability",
           ["Requirement", "Tiêu đề", "Tổng TC", *[t.value for t in types], "BR/AC đã phủ", "BR/AC chưa phủ",
            "Danh sách TC", "Không áp dụng"],
           trace_rows, [20, 35, 9, *[12] * len(types), 14, 25, 50, 45])

    # ---- Coverage: gap cần QA quyết định trước khi duyệt ----
    gap_rows = []
    for g in cov.gaps:
        gr = gap_review.get(g.id)
        gap_rows.append([g.id, g.kind.value, g.severity.value, ", ".join(g.req_ids), g.detail, g.suggestion,
                         ", ".join(g.source_refs), GAP_LABELS[gr.decision] if gr else "", gr.note if gr else ""])
    ws = _sheet(wb, GAP_SHEET,
                [COL_GAP_ID, "Loại", "Mức độ", "Requirement", "Chi tiết", "Đề xuất", "Nguồn",
                 COL_DECISION, COL_GAP_NOTE],
                gap_rows, [26, 20, 9, 22, 60, 50, 16, 18, 30], review_cols=(COL_DECISION, COL_GAP_NOTE))
    _dropdown(ws, COL_DECISION, [v for v in GAP_LABELS.values() if v], len(gap_rows))

    _sheet(wb, Q_SHEET, [COL_Q_ID, "Câu hỏi", "Requirement bị ảnh hưởng", "Nguồn", COL_ANSWER],
           [[q.id, q.question, ", ".join(q.impacted_req_ids), ", ".join(q.source_refs), answers.get(q.id, "")]
            for q in a.open_questions],
           [14, 70, 30, 20, 40], review_cols=(COL_ANSWER,))

    _sheet(wb, "ReviewFindings",
           ["ID", "Loại", "Mức độ", "Requirement", "Test case", "Chi tiết", "Đề xuất"],
           [[f.id, f.kind.value, f.severity.value, f.req_id, ", ".join(f.tc_ids), f.detail, f.suggestion]
            for f in bundle.findings],
           [12, 18, 9, 20, 25, 60, 50])

    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    return path


def export_markdown_checklist(bundle: RunBundle, path: Path) -> Path:
    tcs = bundle.all_test_cases()
    out = ["# Checklist kiểm thử", ""]
    for r in bundle.analysis.requirements:
        linked = [tc for tc in tcs if tc.req_ids[0] == r.id]
        if not linked:
            continue
        out.append(f"## {r.id} — {r.title}")
        out += [f"- [ ] **{tc.id}** [{tc.type.value}] {tc.title}" for tc in linked]
        out.append("")
    path.write_text("\n".join(out), encoding="utf-8")
    return path
