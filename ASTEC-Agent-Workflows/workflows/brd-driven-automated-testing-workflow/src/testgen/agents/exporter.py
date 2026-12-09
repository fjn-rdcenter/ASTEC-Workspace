"""Agent 4: Xuất kết quả, làm hoàn toàn bằng code, không gọi LLM.

Ma trận truy vết và checklist được tính từ JSON nên không có chuyện LLM "bịa" liên kết.
Muốn theo mẫu công ty: sửa COLUMNS / tên sheet bên dưới hoặc nạp file template.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from ..schemas import RunBundle, TCType

HEADER_FILL = PatternFill("solid", fgColor="DDEBF7")
WRAP = Alignment(wrap_text=True, vertical="top")


def _sheet(wb: Workbook, title: str, headers: list[str], rows: list[list], widths: list[int]):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = HEADER_FILL
    for row in rows:
        ws.append(row)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    ws.freeze_panes = "A2"
    return ws


def _lines(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items)


def export_excel(bundle: RunBundle, path: Path) -> Path:
    wb = Workbook()
    wb.remove(wb.active)
    a = bundle.analysis
    tcs = bundle.all_test_cases()

    _sheet(wb, "Requirements",
           ["ID", "Module", "Loại", "Tiêu đề", "Mô tả", "Quy tắc nghiệp vụ", "Tiêu chí chấp nhận",
            "Vai trò", "Nguồn", "Điểm mơ hồ"],
           [[r.id, r.module, r.type.value, r.title, r.description, _lines(r.business_rules),
             _lines(r.acceptance_criteria), ", ".join(r.actors), ", ".join(r.source_refs),
             _lines(r.ambiguities)] for r in a.requirements],
           [16, 10, 14, 30, 45, 45, 45, 16, 16, 40])

    _sheet(wb, "TestCases",
           ["TC ID", "Requirement", "Tiêu đề", "Loại", "Ưu tiên", "Kỹ thuật", "Tiền điều kiện",
            "Dữ liệu test", "Các bước", "Kết quả mong đợi", "Nguồn", "Trạng thái duyệt", "Ghi chú QA lead"],
           [[tc.id, ", ".join(tc.req_ids), tc.title, tc.type.value, tc.priority.value, tc.technique,
             _lines(tc.preconditions), _lines(tc.test_data),
             "\n".join(f"{i}. {s.action}" + (f"  → {s.expected}" if s.expected else "")
                       for i, s in enumerate(tc.steps, 1)),
             tc.expected_result, ", ".join(tc.source_refs), "", ""] for tc in tcs],
           [18, 18, 35, 13, 9, 14, 30, 30, 55, 40, 14, 14, 30])

    # Checklist: mỗi test case một dòng kiểm, nhóm theo requirement
    checklist_rows = []
    by_req = defaultdict(list)
    for tc in tcs:
        by_req[tc.req_ids[0]].append(tc)
    for r in a.requirements:
        for tc in by_req.get(r.id, []):
            checklist_rows.append([r.module, r.id, tc.id, f"[{tc.type.value}] {tc.title}", tc.expected_result, ""])
    _sheet(wb, "Checklist", ["Module", "Requirement", "TC ID", "Mục kiểm tra", "Mong đợi", "Đạt (Y/N)"],
           checklist_rows, [10, 18, 18, 60, 50, 10])

    # Ma trận truy vết: requirement ↔ test case, số case theo từng loại
    types = list(TCType)
    trace_rows = []
    for r in a.requirements:
        linked = [tc for tc in tcs if r.id in tc.req_ids]
        counts = [sum(1 for tc in linked if tc.type == t) for t in types]
        na = next((d.not_applicable for d in bundle.designs if d.req_id == r.id), [])
        trace_rows.append([r.id, r.title, len(linked), *counts,
                           ", ".join(tc.id for tc in linked),
                           _lines([f"{n.type.value}: {n.reason}" for n in na])])
    _sheet(wb, "Traceability",
           ["Requirement", "Tiêu đề", "Tổng TC", *[t.value for t in types], "Danh sách TC", "Không áp dụng"],
           trace_rows, [18, 35, 9, *[12] * len(types), 50, 45])

    _sheet(wb, "OpenQuestions", ["ID", "Câu hỏi", "Requirement bị ảnh hưởng", "Nguồn", "Trả lời (BA)"],
           [[q.id, q.question, ", ".join(q.impacted_req_ids), ", ".join(q.source_refs), ""]
            for q in a.open_questions],
           [8, 70, 30, 20, 40])

    _sheet(wb, "ReviewFindings",
           ["ID", "Loại", "Mức độ", "Requirement", "Test case", "Chi tiết", "Đề xuất"],
           [[f.id, f.kind.value, f.severity.value, f.req_id, ", ".join(f.tc_ids), f.detail, f.suggestion]
            for f in bundle.findings],
           [8, 18, 9, 18, 25, 60, 50])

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
