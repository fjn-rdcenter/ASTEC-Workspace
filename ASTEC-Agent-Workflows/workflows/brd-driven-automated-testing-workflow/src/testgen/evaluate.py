"""Đo chất lượng trên bộ dữ liệu vàng (golden set).

Cấu trúc:  evaluation/golden/<tên-case>/  (golden_dir trong config.yaml)
              spec/                      tài liệu spec (md, docx, pdf, ảnh)
              approved_testcases.json    test case QA lead đã duyệt:
                                         [{"id": "...", "title": "...", "expected_result": "..."}]

Chỉ số chính: recall = tỉ lệ test case đã duyệt được bộ sinh ra phủ (LLM chấm),
cùng các số đếm tất định (số requirement, số TC, số finding major còn lại).
"""
from __future__ import annotations

import json
import logging
from pathlib import Path

from pydantic import BaseModel

from . import pipeline
from .config import Config
from .llm import LLM, UsageLog
from .preprocess import load_spec
from .schemas import RunBundle, Severity

log = logging.getLogger("testgen")

JUDGE_INSTRUCTIONS = """\
<task agent="judge">
Bạn chấm độ phủ. Với MỖI test case trong <golden> (do QA lead viết và duyệt), xác định các test case
trong <generated> kiểm CÙNG ý (cùng hành vi, cùng lớp dữ liệu/điều kiện, cùng kết quả mong đợi).
Khác câu chữ vẫn tính là phủ; chỉ giống tiêu đề mà khác điều kiện thì KHÔNG tính.
Trả về đủ mọi golden id; covered_by rỗng nếu không có case nào phủ.
</task>"""


class Match(BaseModel):
    golden_id: str
    covered_by: list[str]
    note: str


class JudgeResult(BaseModel):
    matches: list[Match]


def evaluate(golden_root: Path, runs_root: Path, cfg: Config) -> dict:
    report = {}
    for case in sorted(p for p in golden_root.iterdir() if p.is_dir()):
        spec_files = sorted(f for f in (case / "spec").iterdir() if f.is_file())
        golden = json.loads((case / "approved_testcases.json").read_text(encoding="utf-8"))
        run_dir = runs_root / f"eval-{case.name}"
        log.info("== Eval %s ==", case.name)
        bundle: RunBundle = pipeline.run(spec_files, run_dir, cfg)

        gen = [{"id": tc.id, "title": tc.title, "type": tc.type.value, "test_data": tc.test_data,
                "expected_result": tc.expected_result} for tc in bundle.all_test_cases()]
        llm = LLM(cfg=cfg, spec=load_spec(spec_files), usage_log=UsageLog(run_dir / "usage.jsonl"))
        judged = llm.call(
            agent="reviewer",  # dùng effort của reviewer
            task_instructions=JUDGE_INSTRUCTIONS,
            payload="<golden>\n" + json.dumps(golden, ensure_ascii=False, indent=1) + "\n</golden>\n\n"
                    "<generated>\n" + json.dumps(gen, ensure_ascii=False, indent=1) + "\n</generated>",
            output_model=JudgeResult,
            tag=f"judge-{case.name}",
        )
        covered = [m for m in judged.matches if m.covered_by]
        (run_dir / "judge.json").write_text(judged.model_dump_json(indent=2), encoding="utf-8")
        report[case.name] = {
            "golden_tc": len(golden),
            "recall": round(len(covered) / max(len(golden), 1), 3),
            "missed": [m.golden_id for m in judged.matches if not m.covered_by],
            "generated_tc": len(gen),
            "requirements": len(bundle.analysis.requirements),
            "open_questions": len(bundle.analysis.open_questions),
            "major_findings_left": sum(1 for f in bundle.findings if f.severity == Severity.major),
        }
    out = runs_root / "eval_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("Báo cáo eval: %s", out)
    return report
