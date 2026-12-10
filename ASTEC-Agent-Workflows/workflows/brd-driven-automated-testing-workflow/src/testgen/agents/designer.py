"""Agent 2: Thiết kế test, mỗi lần gọi xử lý MỘT requirement.

Context mỗi lần gọi:
  - system (chung + spec)                       -> cache, dùng chung mọi agent
  - INSTRUCTIONS + ví dụ mẫu đã duyệt           -> cache, dùng chung mọi lần gọi Agent 2
  - payload: requirement đang xử lý, requirement liên quan, ma trận vai trò, câu hỏi mở liên quan,
             (khi làm lại) test case hiện tại + findings của Reviewer
KHÔNG đưa test case của requirement khác vào: gây trùng lặp và tốn token.
"""
from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ..llm import LLM
from ..schemas import AnalysisResult, DesignResult, Finding, Requirement

INSTRUCTIONS = """\
<task agent="designer">
Nhiệm vụ: thiết kế test case cho MỘT requirement được đưa ở cuối tin nhắn.

Bắt buộc xét đủ 5 loại, mỗi loại hoặc có ít nhất 1 test case, hoặc nằm trong not_applicable kèm lý do:
- happy: luồng chính thành công.
- negative: đầu vào/thao tác không hợp lệ, thiếu dữ liệu bắt buộc, sai định dạng.
- boundary: áp dụng phân tích giá trị biên cho MỌI giới hạn số/độ dài/thời gian trong business_rules
  (min-1, min, min+1, max-1, max, max+1 khi có nghĩa).
- authorization: mỗi vai trò trong ma trận vai trò có liên quan: vai trò được phép làm được, vai trò bị cấm bị chặn.
- exception: lỗi hệ thống/tích hợp, mất kết nối, timeout, dữ liệu đồng thời, trạng thái không hợp lệ.

Quy tắc:
- Mỗi test case kiểm MỘT ý; expected_result phải quan sát/đo được (thông điệp, trạng thái, dữ liệu).
- Nếu spec không nêu cụ thể kết quả (vd nội dung thông báo lỗi), ghi "[CẦN XÁC NHẬN] ..." trong expected,
  không bịa nội dung.
- test_data cụ thể (giá trị thật), không ghi chung chung "dữ liệu hợp lệ".
- req_ids luôn chứa ID requirement đang xử lý (có thể thêm requirement liên quan nếu case phủ cả hai).
- covers: ID các quy tắc (BR-...) và tiêu chí chấp nhận (AC-...) mà case thực sự kiểm. MỖI BR và AC
  của requirement đang xử lý phải được ít nhất một case phủ. Không khai báo phủ cho mục case không kiểm.
- ID: TC-<phần sau "REQ-" của requirement>-<NN>, đánh số từ 01. Khi làm lại, GIỮ ID của case không đổi.
- Không sinh case trùng ý nhau chỉ khác dữ liệu nếu không thuộc lớp tương đương khác.
</task>"""


def _load_examples(ex_dir: Path) -> str:
    if not ex_dir.exists():
        return ""
    parts = [
        f"<example file=\"{p.name}\">\n{p.read_text(encoding='utf-8').strip()}\n</example>"
        for p in sorted(ex_dir.glob("*")) if p.suffix in {".json", ".md"}
    ]
    if not parts:
        return ""
    return "\n\n<approved_examples>\nCác ví dụ đã được QA lead duyệt; học văn phong và độ chi tiết, không sao chép nội dung.\n" + "\n\n".join(parts) + "\n</approved_examples>"


def _payload(
    req: Requirement,
    analysis: AnalysisResult,
    previous: DesignResult | None,
    findings: list[Finding],
) -> str:
    by_id = {r.id: r for r in analysis.requirements}
    related = [by_id[r].model_dump(mode="json") for r in req.related_req_ids if r in by_id]
    relevant_roles = [
        rp.model_dump(mode="json") for rp in analysis.role_matrix
        if not req.actors or rp.role in req.actors
    ] or [rp.model_dump(mode="json") for rp in analysis.role_matrix]
    questions = [
        q.model_dump(mode="json") for q in analysis.open_questions if req.id in q.impacted_req_ids
    ]
    data: dict = {
        "requirement": req.model_dump(mode="json"),
        "related_requirements": related,
        "role_matrix": relevant_roles,
        "open_questions": questions,
    }
    text = "<input>\n" + json.dumps(data, ensure_ascii=False, indent=1) + "\n</input>"
    if previous is not None:
        text += (
            "\n\n<rework>\nĐây là lần làm lại. Sửa bộ test case hiện tại theo các finding của Reviewer; "
            "giữ nguyên case không bị nêu, giữ ID cũ, thêm case mới với số tiếp theo.\n"
            "<current_design>\n" + previous.model_dump_json(indent=1) + "\n</current_design>\n"
            "<findings>\n" + json.dumps([f.model_dump(mode="json") for f in findings], ensure_ascii=False, indent=1)
            + "\n</findings>\n</rework>"
        )
    return text


def design_one(
    llm: LLM,
    req: Requirement,
    analysis: AnalysisResult,
    previous: DesignResult | None = None,
    findings: list[Finding] | None = None,
) -> DesignResult:
    result = llm.call(
        agent="designer",
        task_instructions=INSTRUCTIONS + _load_examples(llm.cfg.testcases_dir),
        payload=_payload(req, analysis, previous, findings or []),
        output_model=DesignResult,
        tag=req.id,
    )
    # Ràng buộc cứng bằng code, không tin hoàn toàn vào LLM
    result.req_id = req.id
    for tc in result.test_cases:
        if req.id in tc.req_ids:
            tc.req_ids.remove(req.id)
        tc.req_ids.insert(0, req.id)
    _fix_tc_ids(req.id, result)
    return result


def _fix_tc_ids(req_id: str, result: DesignResult) -> None:
    """Đảm bảo ID dạng TC-<phần sau REQ->-<NN> và không trùng trong cùng requirement.
    Case đúng dạng giữ nguyên ID (quan trọng khi làm lại); case sai dạng hoặc trùng được cấp số tiếp theo."""
    prefix = "TC-" + req_id.removeprefix("REQ-") + "-"

    def num(tid: str) -> int | None:
        tail = tid[len(prefix):]
        return int(tail) if tid.startswith(prefix) and tail.isdigit() else None

    seen: set[str] = set()
    next_n = max((n for tc in result.test_cases if (n := num(tc.id)) is not None), default=0) + 1
    for tc in result.test_cases:
        if num(tc.id) is None or tc.id in seen:
            tc.id = f"{prefix}{next_n:02d}"
            next_n += 1
        seen.add(tc.id)


def design_many(
    llm: LLM,
    reqs: list[Requirement],
    analysis: AnalysisResult,
    previous: dict[str, DesignResult] | None = None,
    findings_by_req: dict[str, list[Finding]] | None = None,
) -> list[DesignResult]:
    """Chạy song song. Gọi 1 request trước để ghi cache, rồi mới bắn các request còn lại,
    vì cache chỉ đọc được sau khi request đầu tiên bắt đầu trả kết quả."""
    if not reqs:
        return []
    previous = previous or {}
    findings_by_req = findings_by_req or {}

    def work(r: Requirement) -> DesignResult:
        return design_one(llm, r, analysis, previous.get(r.id), findings_by_req.get(r.id))

    first = work(reqs[0])
    with ThreadPoolExecutor(max_workers=llm.cfg.designer_concurrency) as pool:
        rest = list(pool.map(work, reqs[1:]))
    return [first, *rest]
