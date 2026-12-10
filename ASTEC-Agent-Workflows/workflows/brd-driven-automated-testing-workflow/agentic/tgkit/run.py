"""Thư mục run và bước chuẩn bị (`tgkit prepare`).

<run>/
  manifest.json            trạng thái, task đã chấp nhận, số lần bị từ chối
  spec_tagged.md           spec đã gắn ID đoạn
  paragraph_ids.json
  context/shared.md        context dùng chung cho mọi subagent
  inputs/                  ảnh wireframe (requirement-analyst đọc bằng Read)
  work/in/<task>.json      input pack do tgkit ghi
  work/out/<task>.json     output do subagent ghi (chỉ file này)
  work/accepted/<task>.json  output đã qua `tgkit accept` (đã kiểm schema, đã đánh ID)
  analysis.json, designs_round<N>.json, review_round<N>.json, designs_final.json,
  findings.json, coverage.json, bundle.json   kết quả do code gộp
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from .config import Config
from .manifest import Manifest, fingerprint, now
from .spec import load_spec

CONTEXT_HEADER = """\
Bạn là thành viên của một nhóm QA, làm việc trên tài liệu đặc tả (spec) trong file spec_tagged.md
của thư mục run. Mỗi đoạn spec có ID dạng [§<mục>-p<n>]; mọi thông tin bạn đưa ra phải truy được về
các ID này qua trường source_refs.

Nguyên tắc chung:
- Chỉ dựa vào spec. Không tự bịa quy tắc nghiệp vụ, giới hạn số hay thông báo lỗi; nếu spec không
  nói, ghi nhận đó là điểm mơ hồ thay vì đoán.
- Expected result lấy từ BRD/spec/business rules đã xác nhận, không lấy từ hành vi của source code.
- Giữ nguyên ID đã có ở bước trước; không đổi tên, không đánh lại số.
- Viết mọi trường văn bản cho người đọc bằng ngôn ngữ: {lang}. ID và giá trị enum giữ nguyên tiếng Anh.
"""


class Run:
    def __init__(self, run_dir: str | Path):
        self.dir = Path(run_dir).resolve()
        self.spec = self.dir / "spec_tagged.md"
        self.paragraphs = self.dir / "paragraph_ids.json"
        self.shared = self.dir / "context" / "shared.md"
        self.inputs = self.dir / "inputs"

    def manifest(self) -> Manifest:
        return Manifest(self.dir)

    def is_prepared(self) -> bool:
        return self.spec.exists() and self.shared.exists() and (self.dir / "manifest.json").exists()

    def pack(self, task_id: str) -> Path:
        return self.dir / "work" / "in" / f"{task_id}.json"

    def out(self, task_id: str) -> Path:
        return self.dir / "work" / "out" / f"{task_id}.json"

    def accepted(self, task_id: str) -> Path:
        return self.dir / "work" / "accepted" / f"{task_id}.json"

    def paragraph_ids(self) -> list[str]:
        return json.loads(self.paragraphs.read_text(encoding="utf-8"))

    def images(self) -> list[Path]:
        return sorted(p for p in self.inputs.iterdir() if p.is_file()) if self.inputs.exists() else []

    def context_hash(self) -> str:
        """Mọi thứ subagent đọc từ file chung (không nằm trong input pack)."""
        return fingerprint(self.shared, self.spec, *self.images())


def build_shared_context(cfg: Config, context_files: list[Path] = ()) -> str:
    parts = [CONTEXT_HEADER.format(lang=cfg.output_language)]
    sources = (
        ("conventions", cfg.shared_dir / "common-standards.md"),
        ("test_design_rules", cfg.rules_file),
        ("glossary", cfg.shared_dir / "glossary.md"),
    )
    for tag, p in sources:
        if p.exists():
            parts.append(f"<{tag}>\n{p.read_text(encoding='utf-8').strip()}\n</{tag}>")
    project = [f"<file name=\"{p.name}\">\n{p.read_text(encoding='utf-8').strip()}\n</file>" for p in context_files]
    if project:
        parts.append("<project_context>\n" + "\n\n".join(project) + "\n</project_context>")
    return "\n\n".join(parts) + "\n"


def prepare(spec_paths: list[Path], run_dir: Path, cfg: Config, spec_id: str = "",
            context_files: list[Path] = ()) -> dict:
    missing = [str(p) for p in [*spec_paths, *context_files] if not Path(p).exists()]
    if missing:
        raise FileNotFoundError(f"Không tìm thấy: {', '.join(missing)}")
    run = Run(run_dir)
    spec = load_spec([Path(p).resolve() for p in spec_paths], id_prefix=spec_id)
    if not spec.paragraph_ids:
        raise ValueError("Spec không có đoạn văn nào (chỉ có ảnh hoặc tiêu đề)")
    run.dir.mkdir(parents=True, exist_ok=True)
    _write_if_changed(run.spec, spec.text + "\n")
    _write_if_changed(run.paragraphs, json.dumps(spec.paragraph_ids, ensure_ascii=False, indent=1))
    _write_if_changed(run.shared, build_shared_context(cfg, [Path(p) for p in context_files]))
    if run.inputs.exists():
        shutil.rmtree(run.inputs)
    for img in spec.images:
        run.inputs.mkdir(parents=True, exist_ok=True)
        shutil.copy2(img, run.inputs / img.name)
    m = run.manifest()
    m.set(spec_id=spec_id, sources=spec.sources, prepared_at=now(),
          status="prepared" if m.data.get("status") in ("new", None) else m.data["status"])
    return {"run_dir": str(run.dir), "paragraphs": len(spec.paragraph_ids), "images": [str(p) for p in run.images()],
            "spec_id": spec_id}


def _write_if_changed(path: Path, text: str) -> None:
    """Giữ nguyên file (và mtime) khi nội dung không đổi."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
