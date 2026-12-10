"""Agent 3: Rà soát. Context MỚI, không thấy lập luận của Agent 2.

Mỗi lần gọi rà soát một module (nhóm requirement), để phát hiện trùng lặp giữa các
requirement trong cùng tính năng mà vẫn giữ context gọn.

Context: system (chung + spec) + INSTRUCTIONS + payload gồm requirement của module,
test case của module, not_applicable và kết quả kiểm tra tất định.
"""
from __future__ import annotations

import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from ..llm import LLM
from ..schemas import AnalysisResult, DesignResult, Finding, ReviewResult

INSTRUCTIONS = """\
<task agent="reviewer">
Bạn là QA reviewer độc lập. Bạn nhận requirement và test case của MỘT module, do người khác viết.
Hãy đối chiếu NGƯỢC từng test case với spec qua source_refs và tìm lỗi:

- missing_coverage: hành vi/quy tắc/giới hạn trong spec hoặc requirement chưa có case nào kiểm;
  lý do not_applicable không thuyết phục.
- duplicate: hai case kiểm cùng một ý (cùng lớp tương đương), kể cả khác requirement.
- ambiguous: bước hoặc expected không đo được, dữ liệu chung chung, phụ thuộc ngầm.
- contradicts_spec: case mâu thuẫn với spec.
- wrong_expected: kết quả mong đợi sai hoặc tự bịa so với spec (case có ghi "[CẦN XÁC NHẬN]" là hợp lệ).
- not_traceable: case không có căn cứ trong spec, hoặc covers khai báo BR/AC mà case không thực sự kiểm.

Quy tắc:
- Mỗi finding phải cụ thể: chỉ ra tc_ids, trích source_refs, đưa suggestion làm được ngay.
- severity=major nếu bỏ qua sẽ để lọt lỗi hoặc gây hiểu sai; còn lại minor.
- Các lỗi trong <automated_checks> đã được ghi nhận; KHÔNG lặp lại chúng.
- Không tìm thấy lỗi thì trả findings rỗng. Không nêu lời khen, không nêu góp ý văn phong vụn vặt.
- Để id là chuỗi rỗng; hệ thống sẽ tự đánh số.
</task>"""


def _payload(module: str, analysis: AnalysisResult, designs: list[DesignResult], auto: list[Finding]) -> str:
    req_ids = {r.id for r in analysis.requirements if r.module == module}
    data = {
        "module": module,
        "requirements": [r.model_dump(mode="json") for r in analysis.requirements if r.id in req_ids],
        "designs": [d.model_dump(mode="json") for d in designs if d.req_id in req_ids],
    }
    auto_mod = [f.model_dump(mode="json") for f in auto if f.req_id in req_ids]
    return (
        "<input>\n" + json.dumps(data, ensure_ascii=False, indent=1) + "\n</input>\n\n"
        "<automated_checks>\n" + json.dumps(auto_mod, ensure_ascii=False, indent=1) + "\n</automated_checks>"
    )


def review(
    llm: LLM,
    analysis: AnalysisResult,
    designs: list[DesignResult],
    auto_findings: list[Finding],
    only_req_ids: set[str] | None = None,
) -> list[Finding]:
    """Trả về finding do LLM phát hiện (chưa đánh số). only_req_ids: chỉ rà các module chứa chúng."""
    modules: dict[str, list[str]] = defaultdict(list)
    for r in analysis.requirements:
        if only_req_ids is None or r.id in only_req_ids:
            modules[r.module].append(r.id)
    if not modules:
        return []

    def work(module: str) -> list[Finding]:
        res = llm.call(
            agent="reviewer",
            task_instructions=INSTRUCTIONS,
            payload=_payload(module, analysis, designs, auto_findings),
            output_model=ReviewResult,
            tag=module,
        )
        return res.findings

    names = sorted(modules)
    first = work(names[0])  # ghi cache trước
    with ThreadPoolExecutor(max_workers=llm.cfg.designer_concurrency) as pool:
        rest = [f for chunk in pool.map(work, names[1:]) for f in chunk]
    return first + rest
