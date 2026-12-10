"""Agent 1: Phân tích yêu cầu -> AnalysisResult.

Context: system (chung + spec, đã cache) + hướng dẫn bên dưới. Không có đầu vào nào khác.
"""
from __future__ import annotations

from ..llm import LLM
from ..schemas import AnalysisResult

INSTRUCTIONS = """\
<task agent="analyzer">
Nhiệm vụ: trích xuất TOÀN BỘ requirement có thể kiểm thử từ spec ở trên.

Cách làm:
1. Đi lần lượt từng mục của spec, kể cả bảng, ghi chú, wireframe. Không bỏ qua mục nào.
2. Mỗi requirement là một hành vi/ràng buộc kiểm được độc lập. Tách các câu "và/hoặc" ghép nhiều
   hành vi thành nhiều requirement. Gộp các câu lặp lại cùng một ý.
3. Phân loại:
   - functional: hệ thống phải làm gì (chức năng, luồng nghiệp vụ, validate dữ liệu, thông báo).
   - non_functional: hiệu năng, bảo mật, khả dụng, tương thích, khả năng truy cập...
   - constraint: ràng buộc kỹ thuật/pháp lý/dữ liệu áp lên giải pháp.
4. business_rules phải ghi rõ con số, định dạng, giới hạn đúng như spec (để Agent sau sinh case biên).
   Mỗi phần tử của business_rules và acceptance_criteria là MỘT quy tắc/điều kiện kiểm được riêng
   (test case sẽ khai báo phủ từng mục). Để trường id là chuỗi rỗng; hệ thống tự đánh số.
5. source_refs: mọi ID đoạn [§...] đã dùng làm căn cứ. Không có căn cứ trong spec thì không tạo requirement.
6. Chỗ spec mơ hồ, mâu thuẫn hoặc thiếu (vd không nói thông báo lỗi, không nói giới hạn độ dài):
   ghi vào ambiguities của requirement và tạo một open_question. KHÔNG tự đoán giá trị.
7. role_matrix: liệt kê mọi vai trò được nhắc tới và hành động được phép/bị cấm theo spec.
8. ID: REQ-<MODULE>-<NNN>, đánh số liên tục trong từng module, bắt đầu 001.
</task>"""


def run(llm: LLM, spec_id: str = "") -> AnalysisResult:
    result = llm.call(
        agent="analyzer",
        task_instructions=INSTRUCTIONS,
        payload="Hãy thực hiện nhiệm vụ trên cho toàn bộ spec.",
        output_model=AnalysisResult,
        tag="full-spec",
    )
    return normalize(result, spec_id)


def normalize(a: AnalysisResult, spec_id: str = "") -> AnalysisResult:
    """Ràng buộc ID bằng code, không giao cho LLM:
    - Khi chạy project: thêm mã spec vào ID để không trùng giữa các spec
      (REQ-AUTH-001 -> REQ-LOGIN-AUTH-001, Q-001 -> Q-LOGIN-001), cập nhật mọi chỗ tham chiếu.
    - Đánh ID cho quy tắc nghiệp vụ và tiêu chí chấp nhận: BR-<phần sau REQ->-<n>, AC-<...>-<n>.
    """
    ren: dict[str, str] = {}
    qren: dict[str, str] = {}
    if spec_id:
        for r in a.requirements:
            tail = r.id.removeprefix("REQ-")
            if not tail.startswith(f"{spec_id}-"):
                ren[r.id] = f"REQ-{spec_id}-{tail}"
        for q in a.open_questions:
            tail = q.id.removeprefix("Q-")
            if not tail.startswith(f"{spec_id}-"):
                qren[q.id] = f"Q-{spec_id}-{tail}"
    for r in a.requirements:
        r.id = ren.get(r.id, r.id)
        r.related_req_ids = [ren.get(x, x) for x in r.related_req_ids]
        tail = r.id.removeprefix("REQ-")
        for i, c in enumerate(r.business_rules, 1):
            c.id = f"BR-{tail}-{i}"
        for i, c in enumerate(r.acceptance_criteria, 1):
            c.id = f"AC-{tail}-{i}"
    for q in a.open_questions:
        q.id = qren.get(q.id, q.id)
        q.impacted_req_ids = [ren.get(x, x) for x in q.impacted_req_ids]
    return a
