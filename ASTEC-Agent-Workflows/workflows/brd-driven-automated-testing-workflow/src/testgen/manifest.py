"""Trạng thái của một thư mục run (manifest.json).

Mỗi bước ghi lại hash của đầu vào (spec, context dùng chung, hướng dẫn agent, model, kết quả bước
trước...). Khi chạy lại cùng thư mục, bước được bỏ qua chỉ khi đã xong, file đầu ra còn và hash
đầu vào không đổi. Sửa spec, rules hay prompt thì bước đó và các bước sau tự chạy lại.
"""
from __future__ import annotations

import hashlib
import json
import threading
from datetime import datetime
from pathlib import Path
from typing import Any


def now() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def fingerprint(*parts: Any) -> str:
    h = hashlib.sha256()
    for p in parts:
        if isinstance(p, Path):
            p = p.read_bytes() if p.exists() else b"<missing>"
        if not isinstance(p, bytes):
            p = str(p).encode("utf-8")
        h.update(len(p).to_bytes(8, "big"))
        h.update(p)
    return h.hexdigest()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Manifest:
    def __init__(self, run_dir: Path):
        self.path = run_dir / "manifest.json"
        self._lock = threading.Lock()
        self.data: dict[str, Any] = {"status": "new", "steps": {}}
        if self.path.exists():
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
            self.data.setdefault("steps", {})

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.path)

    def skip_reason(self, step: str, input_hash: str, *outputs: Path) -> str | None:
        """None nếu bỏ qua được bước này; ngược lại trả lý do phải chạy."""
        s = self.data["steps"].get(step)
        if not s or s.get("status") != "done":
            return "chưa chạy"
        if s.get("input_hash") != input_hash:
            return "đầu vào đã thay đổi"
        missing = [p.name for p in outputs if not p.exists()]
        if missing:
            return f"thiếu file {', '.join(missing)}"
        return None

    def step_done(self, step: str, input_hash: str, *outputs: Path) -> None:
        with self._lock:
            self.data["steps"][step] = {
                "status": "done", "input_hash": input_hash,
                "outputs": [p.name for p in outputs], "finished_at": now(),
            }
            self._save()

    def set(self, **fields: Any) -> None:
        with self._lock:
            self.data.update(fields)
            self.data["updated_at"] = now()
            self._save()
