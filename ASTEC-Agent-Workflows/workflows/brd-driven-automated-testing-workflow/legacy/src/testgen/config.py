from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

# Các đường dẫn tương đối được tính từ thư mục chứa config.yaml (không phụ thuộc thư mục chạy lệnh).
PATH_FIELDS = ("rules_dir", "shared_dir", "testcases_dir", "golden_dir", "samples_dir")


@dataclass
class Config:
    backend: str = "api"             # "api": Anthropic API (cần API key) | "claude_cli": claude -p (đăng nhập Claude Code)
    cli_timeout_s: int = 900         # chỉ dùng với backend claude_cli
    cli_retries: int = 2             # số lần thử lại khi tiến trình claude bị dừng giữa chừng
    model: str = "claude-haiku-5-5"
    output_language: str = "vi"
    effort: dict[str, str] = field(
        default_factory=lambda: {"analyzer": "high", "designer": "medium", "reviewer": "high",
                                 "coverage": "high", "consolidator": "high"}
    )
    max_tokens: int = 64000
    designer_concurrency: int = 4    # số lời gọi song song trong một spec (Designer, Reviewer)
    max_parallel_calls: int = 4      # trần số lời gọi LLM đồng thời của cả tiến trình (mọi spec cộng lại)
    spec_concurrency: int = 2        # số spec chạy song song khi chạy project (project.yaml có thể ghi đè)
    max_review_rounds: int = 2
    server_side_fallback: bool = True
    # Context và dữ liệu nằm ngoài thư mục workflow này
    rules_dir: Path = Path("../../../plugins/testgen/references")                 # quy tắc thiết kế test (test_design_rules.md)
    shared_dir: Path = Path("../../../../ASTEC-Context/shared")      # conventions, glossary dùng chung
    testcases_dir: Path = Path("../../../templates/testcases")       # test case mẫu đã duyệt cho Designer
    golden_dir: Path = Path("../../../evaluation/golden")            # bộ dữ liệu vàng cho `testgen eval`
    samples_dir: Path = Path("../../../evaluation/samples")          # spec mẫu
    # Do orchestrator gán lúc chạy project (nội dung context_files trong project.yaml), không đặt trong config.yaml
    project_context: str = ""

    @classmethod
    def load(cls, path: str | Path = "config.yaml") -> "Config":
        path = Path(path).resolve()
        data = yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else {}
        cfg = cls(**{k: v for k, v in (data or {}).items()
                     if k in cls.__dataclass_fields__ and k != "project_context"})
        if "effort" in (data or {}):
            cfg.effort = {**cls().effort, **data["effort"]}
        base = path.parent
        for name in PATH_FIELDS:
            p = Path(getattr(cfg, name))
            setattr(cfg, name, p if p.is_absolute() else (base / p).resolve())
        return cfg
