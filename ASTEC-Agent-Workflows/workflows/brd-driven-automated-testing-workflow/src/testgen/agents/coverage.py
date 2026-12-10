"""Coverage Agent: đối chiếu requirement coverage và tìm scenario còn thiếu trong MỘT spec.

Chia việc với code:
  - Code (checks.compute_coverage) tính phần đếm được: BR/AC chưa có case phủ, đoạn spec không
    requirement nào trích dẫn. Phần này tính lại được lúc duyệt.
  - LLM (agent này) chỉ tìm phần cần phán đoán: luồng nghiệp vụ đầu-cuối ghép nhiều requirement,
    tổ hợp điều kiện, chuyển trạng thái, các "kiểm tra thường bị quên" trong test_design_rules.

Context: system (chung + spec, đã cache) + INSTRUCTIONS + payload gồm requirement, danh sách test
case dạng rút gọn và các gap code đã tìm. Chạy một lần sau vòng Designer ⇄ Reviewer.
"""
from __future__ import annotations

import json

from ..llm import LLM
from ..schemas import AnalysisResult, CoverageGap, CoverageResult, DesignResult, GapKind

INSTRUCTIONS = """\
<task agent="coverage">
Bạn là QA lead kiểm tra độ phủ của bộ test case ĐÃ qua rà soát, trước khi trình duyệt.
Bạn nhận toàn bộ requirement của spec, danh sách test case (rút gọn) và các gap đã được code tìm ra.

Tìm các SCENARIO CÒN THIẾU mà một QA lead giàu kinh nghiệm sẽ yêu cầu bổ sung:
- Luồng nghiệp vụ đầu-cuối đi qua nhiều requirement (vd đặt lịch -> xác nhận -> hủy) chưa có case nào đi trọn.
- Tổ hợp điều kiện (bảng quyết định) hoặc chuyển trạng thái hợp lệ/không hợp lệ chưa được kiểm.
- Tương tác giữa các requirement (giới hạn của requirement này ảnh hưởng requirement kia).
- Các mục trong "Kiểm tra thường bị quên" của test_design_rules áp dụng được cho spec nhưng chưa có case.

Quy tắc:
- Chỉ nêu scenario có căn cứ trong spec (source_refs). Không nêu lại gap trong <code_gaps>.
- Không nêu scenario đã có case kiểm (đọc kỹ danh sách test case trước khi kết luận).
- kind luôn là "missing_scenario". severity=major nếu bỏ sót có thể lọt lỗi nghiệp vụ quan trọng; còn lại minor.
- suggestion mô tả test case cụ thể nên thêm (điều kiện, dữ liệu, kết quả mong đợi theo spec).
- Để id là chuỗi rỗng. Không có gì thiếu thì trả gaps rỗng.
</task>"""


def _payload(analysis: AnalysisResult, designs: list[DesignResult], code_gaps: list[CoverageGap]) -> str:
    tcs = [
        {"id": tc.id, "req_ids": tc.req_ids, "type": tc.type.value, "title": tc.title,
         "covers": tc.covers, "expected_result": tc.expected_result}
        for d in designs for tc in d.test_cases
    ]
    data = {
        "requirements": [r.model_dump(mode="json") for r in analysis.requirements],
        "role_matrix": [rp.model_dump(mode="json") for rp in analysis.role_matrix],
        "test_cases": tcs,
    }
    gaps = [{"kind": g.kind.value, "req_ids": g.req_ids, "detail": g.detail} for g in code_gaps]
    return (
        "<input>\n" + json.dumps(data, ensure_ascii=False, indent=1) + "\n</input>\n\n"
        "<code_gaps>\n" + json.dumps(gaps, ensure_ascii=False, indent=1) + "\n</code_gaps>"
    )


def find_gaps(
    llm: LLM,
    analysis: AnalysisResult,
    designs: list[DesignResult],
    code_gaps: list[CoverageGap],
    spec_id: str = "",
) -> list[CoverageGap]:
    res = llm.call(
        agent="coverage",
        task_instructions=INSTRUCTIONS,
        payload=_payload(analysis, designs, code_gaps),
        output_model=CoverageResult,
        tag="coverage",
    )
    known = {r.id for r in analysis.requirements}
    p = f"{spec_id}-" if spec_id else ""
    for i, g in enumerate(res.gaps, 1):
        g.id = f"GAP-{p}S{i:03d}"
        g.kind = GapKind.missing_scenario
        g.req_ids = [x for x in g.req_ids if x in known]
    return res.gaps
