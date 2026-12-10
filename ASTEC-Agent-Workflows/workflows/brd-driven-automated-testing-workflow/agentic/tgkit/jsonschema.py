"""Sinh JSON Schema dạng strict từ model pydantic (chép từ legacy llm.strict_schema).

Inline $ref, bỏ title/default, additionalProperties=false, required = mọi trường.
Subagent đọc file schema này để biết đúng định dạng output.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from .schemas import AGENT_OUTPUT


def strict_schema(model: type[BaseModel]) -> dict[str, Any]:
    raw = model.model_json_schema()
    defs = raw.pop("$defs", {})

    def resolve(node: Any) -> Any:
        if isinstance(node, dict):
            if "$ref" in node:
                merged = copy.deepcopy(defs[node["$ref"].split("/")[-1]])
                merged.update({k: v for k, v in node.items() if k != "$ref"})
                return resolve(merged)
            out: dict[str, Any] = {}
            for k, v in node.items():
                if k == "properties":
                    out[k] = {pk: resolve(pv) for pk, pv in v.items()}
                elif k in ("title", "default"):
                    continue
                else:
                    out[k] = resolve(v)
            if out.get("type") == "object" and "properties" in out:
                out["additionalProperties"] = False
                out["required"] = list(out["properties"].keys())
            return out
        if isinstance(node, list):
            return [resolve(x) for x in node]
        return node

    return resolve(raw)


def write_all(out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for name, model in AGENT_OUTPUT.values():
        p = out_dir / name
        p.write_text(json.dumps(strict_schema(model), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        written.append(p)
    return written
