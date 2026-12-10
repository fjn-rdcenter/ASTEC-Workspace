"""Consolidation Agent: chạy MỘT lần sau khi mọi spec của project đã xong Phase 1.

Mỗi spec được thiết kế độc lập nên không ai nhìn thấy quan hệ GIỮA các spec. Agent này nhận bản
rút gọn requirement của mọi spec (không nhận toàn văn spec để giữ context gọn) và tìm:
  - cross_links: requirement của spec này ảnh hưởng requirement của spec kia;
  - gap: luồng E2E đi qua nhiều spec chưa được kiểm, mâu thuẫn và trùng lặp giữa các spec.

Phần làm được bằng code (gộp ma trận vai trò, phát hiện hành động vừa được phép vừa bị cấm)
nằm ở project.py.
"""
from __future__ import annotations

import json

from ..llm import LLM
from ..schemas import ConsolidationResult, CoverageGap, CrossLink, GapKind, RunBundle

INSTRUCTIONS = """\
<task agent="consolidator">
Bạn là QA lead của cả dự án. Các spec dưới đây được phân tích và thiết kế test ĐỘC LẬP với nhau.
Nhiệm vụ: tìm những gì chỉ thấy được khi đặt các spec cạnh nhau.

1. cross_links: cặp requirement thuộc HAI spec khác nhau có ảnh hưởng chéo (dữ liệu/trạng thái do spec
   này tạo ra được spec kia dùng, quyền ở spec này quyết định thao tác ở spec kia...). Ghi reason ngắn gọn.
2. gaps:
   - cross_spec_flow: luồng nghiệp vụ đầu-cuối đi qua nhiều spec cần test E2E (vd đăng nhập -> đặt lịch -> hủy).
     suggestion mô tả test case E2E cụ thể: các bước qua từng spec và kết quả mong đợi theo spec.
   - cross_spec_conflict: hai spec quy định khác nhau cho cùng một đối tượng/quy tắc/vai trò.
   - cross_spec_duplicate: hai requirement ở hai spec mô tả cùng một hành vi (test sẽ bị trùng).
   req_ids ghi đủ requirement liên quan ở các spec. severity=major nếu có thể lọt lỗi hoặc gây hiểu sai.

Quy tắc:
- Chỉ dùng ID có trong <specs>. Không nêu quan hệ giữa hai requirement trong CÙNG một spec.
- <depends_on> là quan hệ phụ thuộc do người khai báo; dùng làm gợi ý, không giới hạn phát hiện của bạn.
- Không bịa quy tắc nghiệp vụ. Để id của gap là chuỗi rỗng; source_refs dùng ID đoạn có trong requirement.
- Không có gì thì trả danh sách rỗng.
</task>"""

ALLOWED = {GapKind.cross_spec_flow, GapKind.cross_spec_conflict, GapKind.cross_spec_duplicate}


def _payload(bundles: dict[str, RunBundle], depends_on: dict[str, list[str]]) -> str:
    specs = []
    for sid, b in bundles.items():
        tc_count: dict[str, int] = {}
        for tc in b.all_test_cases():
            tc_count[tc.req_ids[0]] = tc_count.get(tc.req_ids[0], 0) + 1
        specs.append({
            "spec_id": sid,
            "role_matrix": [rp.model_dump(mode="json") for rp in b.analysis.role_matrix],
            "requirements": [
                {"id": r.id, "module": r.module, "type": r.type.value, "title": r.title,
                 "description": r.description, "actors": r.actors,
                 "business_rules": [c.text for c in r.business_rules],
                 "acceptance_criteria": [c.text for c in r.acceptance_criteria],
                 "source_refs": r.source_refs, "test_cases": tc_count.get(r.id, 0)}
                for r in b.analysis.requirements
            ],
        })
    return (
        "<specs>\n" + json.dumps(specs, ensure_ascii=False, indent=1) + "\n</specs>\n\n"
        "<depends_on>\n" + json.dumps(depends_on, ensure_ascii=False) + "\n</depends_on>"
    )


def consolidate(
    llm: LLM, bundles: dict[str, RunBundle], depends_on: dict[str, list[str]],
) -> tuple[list[CrossLink], list[CoverageGap]]:
    res = llm.call(
        agent="consolidator",
        task_instructions=INSTRUCTIONS,
        payload=_payload(bundles, depends_on),
        output_model=ConsolidationResult,
        tag="project",
    )
    owner = {r.id: sid for sid, b in bundles.items() for r in b.analysis.requirements}
    links, seen = [], set()
    for ln in res.cross_links:
        a, b = ln.req_id, ln.related_req_id
        if a in owner and b in owner and owner[a] != owner[b] and (a, b) not in seen:
            seen.add((a, b))
            links.append(ln)
    gaps = []
    for g in res.gaps:
        g.req_ids = [x for x in g.req_ids if x in owner]
        if g.kind not in ALLOWED:
            g.kind = GapKind.cross_spec_flow
        g.id = f"GAP-X{len(gaps) + 1:03d}"
        gaps.append(g)
    return links, gaps
