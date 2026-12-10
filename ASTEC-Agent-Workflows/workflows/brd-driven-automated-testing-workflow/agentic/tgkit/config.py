from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

# Đường dẫn tương đối tính từ thư mục chứa config.yaml (không phụ thuộc thư mục chạy lệnh)
PATH_FIELDS = ("agents_dir", "rules_file", "shared_dir", "testcases_dir", "schemas_dir")
DEFAULT_CONFIG = Path(__file__).resolve().parent.parent / "config.yaml"


@dataclass
class Config:
    output_language: str = "vi"
    max_parallel: int = 4
    max_review_rounds: int = 2
    max_task_failures: int = 3
    agents_dir: Path = Path("../../../plugins/testgen/agents")
    rules_file: Path = Path("../../../plugins/testgen/references/test_design_rules.md")
    shared_dir: Path = Path("../../../../ASTEC-Context/shared")
    testcases_dir: Path = Path("../../../templates/testcases")
    schemas_dir: Path = Path("schemas")

    @classmethod
    def load(cls, path: str | Path | None = None) -> "Config":
        path = Path(path or DEFAULT_CONFIG).resolve()
        data = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.exists() else {}
        cfg = cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
        for name in PATH_FIELDS:
            p = Path(getattr(cfg, name))
            setattr(cfg, name, p if p.is_absolute() else (path.parent / p).resolve())
        return cfg

    def agent_file(self, agent: str) -> Path:
        return self.agents_dir / f"{agent}.md"

    def example_files(self) -> list[Path]:
        if not self.testcases_dir.exists():
            return []
        return sorted(p for p in self.testcases_dir.iterdir() if p.suffix in {".json", ".md"})
