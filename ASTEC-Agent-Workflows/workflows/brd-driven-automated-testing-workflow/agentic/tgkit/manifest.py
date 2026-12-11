"""Trạng thái một thư mục run (manifest.json).

- steps: bước đã hoàn tất cùng hash đầu vào. Bước chỉ được coi là xong khi hash khớp và file
  đầu ra còn; sửa spec, context, chỉ dẫn agent hay kết quả bước trước thì bước đó chạy lại.
- tasks: task giao cho subagent: hash của input pack + chỉ dẫn agent lúc được chấp nhận,
  số lần `accept` bị từ chối.
"""
from __future__ import annotations

import hashlib
import json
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
        self.run_dir = run_dir
        self.path = run_dir / "manifest.json"
        self.data: dict[str, Any] = {"status": "new", "steps": {}, "tasks": {}}
        if self.path.exists():
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
            self.data.setdefault("steps", {})
            self.data.setdefault("tasks", {})

    def save(self) -> None:
        self.data["updated_at"] = now()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.path)

    # ---- bước ----
    def step_ok(self, step: str, input_hash: str, *outputs: Path) -> bool:
        s = self.data["steps"].get(step)
        return bool(s) and s.get("input_hash") == input_hash and all(p.exists() for p in outputs)

    def step_done(self, step: str, input_hash: str, *outputs: Path) -> None:
        self.data["steps"][step] = {"input_hash": input_hash, "outputs": [p.name for p in outputs],
                                    "finished_at": now()}
        self.save()

    # ---- task ----
    def task(self, task_id: str) -> dict[str, Any]:
        return self.data["tasks"].setdefault(task_id, {"failures": 0})

    def task_accepted(self, task_id: str, input_hash: str) -> bool:
        t = self.data["tasks"].get(task_id) or {}
        return t.get("accepted_hash") == input_hash

    def set(self, **fields: Any) -> None:
        self.data.update(fields)
        self.save()
