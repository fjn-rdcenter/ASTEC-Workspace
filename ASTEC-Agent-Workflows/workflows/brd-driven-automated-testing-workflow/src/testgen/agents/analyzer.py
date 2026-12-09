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
5. source_refs: mọi ID đoạn [§...] đã dùng làm căn cứ. Không có căn cứ trong spec thì không tạo requirement.
6. Chỗ spec mơ hồ, mâu thuẫn hoặc thiếu (vd không nói thông báo lỗi, không nói giới hạn độ dài):
   ghi vào ambiguities của requirement và tạo một open_question. KHÔNG tự đoán giá trị.
7. role_matrix: liệt kê mọi vai trò được nhắc tới và hành động được phép/bị cấm theo spec.
8. ID: REQ-<MODULE>-<NNN>, đánh số liên tục trong từng module, bắt đầu 001.
</task>"""


def run(llm: LLM) -> AnalysisResult:
    return llm.call(
        agent="analyzer",
        task_instructions=INSTRUCTIONS,
        payload="Hãy thực hiện nhiệm vụ trên cho toàn bộ spec.",
        output_model=AnalysisResult,
        tag="full-spec",
    )
