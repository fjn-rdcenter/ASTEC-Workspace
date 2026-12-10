"""Bước 1: chuẩn hóa tài liệu spec (không dùng LLM).

- Đọc .md/.txt (sẵn), .docx/.pdf (cần `pip install -e .[docs]`), ảnh wireframe (.png/.jpg).
- Gắn ID cho từng đoạn: `[§<mục>-p<n>]`, để mọi agent trích dẫn `source_refs` và
  Reviewer đối chiếu ngược được về spec.
"""
from __future__ import annotations

import base64
import re
from dataclasses import dataclass, field
from pathlib import Path

IMAGE_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
_NUMBERED = re.compile(r"^(\d+(?:\.\d+)*)[.)]?\s+\S")


@dataclass
class SpecImage:
    name: str
    media_type: str
    data_b64: str


@dataclass
class Spec:
    text: str                       # Markdown đã gắn ID đoạn
    paragraph_ids: list[str]
    images: list[SpecImage] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)


def _read_text_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt"}:
        return path.read_text(encoding="utf-8")
    if suffix == ".docx":
        import docx  # python-docx

        out = []
        for p in docx.Document(str(path)).paragraphs:
            style = (p.style.name or "").lower()
            if style.startswith("heading"):
                level = "".join(ch for ch in style if ch.isdigit()) or "1"
                out.append("#" * int(level) + " " + p.text)
            else:
                out.append(p.text)
        return "\n\n".join(out)
    if suffix == ".pdf":
        from pypdf import PdfReader

        pages = PdfReader(str(path)).pages
        return "\n\n".join(f"# Trang {i + 1}\n\n{pg.extract_text() or ''}" for i, pg in enumerate(pages))
    raise ValueError(f"Định dạng chưa hỗ trợ: {path.name}")


def tag_paragraphs(markdown: str, doc_prefix: str = "") -> tuple[str, list[str]]:
    """Gắn `[§<mục>-p<n>]` vào đầu mỗi đoạn không phải tiêu đề.

    Mục lấy từ số đầu tiêu đề (vd "3.2 Đăng nhập" -> 3.2); không có số thì đánh theo thứ tự tiêu đề.
    """
    section = "0"
    heading_counter = 0
    para_counter = 0
    ids: list[str] = []
    out: list[str] = []

    for block in re.split(r"\n\s*\n", markdown.strip()):
        block = block.strip()
        if not block:
            continue
        m = _HEADING.match(block.splitlines()[0])
        if m:
            title = m.group(2).strip()
            num = _NUMBERED.match(title)
            heading_counter += 1
            section = num.group(1) if num else f"H{heading_counter}"
            para_counter = 0
            out.append(block)
            continue
        para_counter += 1
        pid = f"§{doc_prefix}{section}-p{para_counter}"
        ids.append(pid)
        out.append(f"[{pid}] {block}")
    return "\n\n".join(out), ids


def load_spec(paths: list[Path], id_prefix: str = "") -> Spec:
    """id_prefix: mã spec khi chạy project (vd LOGIN -> [§LOGIN.3.1-p1]) để ID đoạn không trùng giữa các spec."""
    texts, all_ids, images, sources = [], [], [], []
    multi = sum(1 for p in paths if p.suffix.lower() not in IMAGE_TYPES) > 1
    doc_idx = 0
    for path in paths:
        sources.append(str(path))
        suffix = path.suffix.lower()
        if suffix in IMAGE_TYPES:
            images.append(SpecImage(
                name=path.name,
                media_type=IMAGE_TYPES[suffix],
                data_b64=base64.standard_b64encode(path.read_bytes()).decode("ascii"),
            ))
            continue
        doc_idx += 1
        prefix = (f"{id_prefix}." if id_prefix else "") + (f"D{doc_idx}." if multi else "")
        tagged, ids = tag_paragraphs(_read_text_file(path), prefix)
        texts.append(f"<document name=\"{path.name}\">\n{tagged}\n</document>")
        all_ids.extend(ids)
    return Spec(text="\n\n".join(texts), paragraph_ids=all_ids, images=images, sources=sources)
