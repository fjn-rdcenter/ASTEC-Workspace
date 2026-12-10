"""Lớp gọi Claude dùng chung cho mọi agent + bố trí context để tận dụng prompt caching.

Thứ tự trong MỌI request (cache là khớp tiền tố, nên phần giống nhau phải đứng trước):

    system[0]: vai trò chung + quy ước + bộ quy tắc test + glossary   ┐ giống hệt nhau ở mọi agent
    system[1]: toàn văn spec đã gắn ID đoạn       ◄─ breakpoint 1     ┘ (không có khi spec=None,
                                                                         vd Consolidation Agent)
    user[0..]: ảnh wireframe (nếu có)
    user[k]  : nhiệm vụ của agent này (+ ví dụ mẫu)  ◄─ breakpoint 2 (dùng chung giữa các lần gọi
                                                        CÙNG agent, ví dụ hàng trăm lần gọi Agent 2)
    user[k+1]: đầu vào riêng của lần gọi (1 requirement, findings...)  ← thay đổi, không cache

Vì sao spec nằm trong system chứ không trong messages: mỗi agent dùng `effort` khác nhau,
mà đổi effort làm mất cache phần messages (cache phần system thì giữ). Ảnh không đặt được
trong system nên ảnh nằm ở messages.

KHÔNG đặt system prompt riêng cho từng agent, KHÔNG chèn timestamp/UUID vào phần trên:
mọi khác biệt về byte ở tiền tố đều làm mất cache của spec. Kiểm tra bằng cột cache_read
trong runs/<run>/usage.jsonl.
"""
from __future__ import annotations

import copy
import json
import logging
import shutil
import subprocess
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, TypeVar

import anthropic
from pydantic import BaseModel

from .config import Config
from .preprocess import Spec

T = TypeVar("T", bound=BaseModel)

FALLBACK_BETA = "server-side-fallback-2026-07-01"


# ---------- Chuyển Pydantic schema -> JSON schema dạng strict cho structured outputs ----------

def strict_schema(model: type[BaseModel]) -> dict[str, Any]:
    """Inline $ref, bỏ title/default, đặt additionalProperties=false và required = mọi trường."""
    raw = model.model_json_schema()
    defs = raw.pop("$defs", {})

    def resolve(node: Any) -> Any:
        if isinstance(node, dict):
            if "$ref" in node:
                name = node["$ref"].split("/")[-1]
                merged = copy.deepcopy(defs[name])
                merged.update({k: v for k, v in node.items() if k != "$ref"})
                return resolve(merged)
            out: dict[str, Any] = {}
            for k, v in node.items():
                if k == "properties":
                    # Tên trường có thể là "title" hay "default": giữ nguyên, chỉ bỏ metadata ở mức schema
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


# ---------- Context dùng chung ----------

def _read_knowledge(cfg: Config) -> str:
    sources = (
        ("conventions", cfg.shared_dir / "common-standards.md"),
        ("test_design_rules", cfg.rules_dir / "test_design_rules.md"),
        ("glossary", cfg.shared_dir / "glossary.md"),
    )
    parts = []
    for tag, p in sources:
        if not p.exists():
            logging.getLogger(__name__).warning("Thiếu file context: %s", p)
            continue
        parts.append(f"<{tag}>\n{p.read_text(encoding='utf-8').strip()}\n</{tag}>")
    if cfg.project_context.strip():
        parts.append(f"<project_context>\n{cfg.project_context.strip()}\n</project_context>")
    return "\n\n".join(parts)


def build_shared_system(cfg: Config) -> str:
    return (
        "Bạn là thành viên của một nhóm QA, làm việc trên tài liệu đặc tả (spec) phần mềm "
        "được cung cấp bên dưới. Mỗi đoạn spec có ID dạng [§<mục>-p<n>]; mọi thông tin bạn "
        "đưa ra phải truy được về các ID này qua trường source_refs.\n\n"
        "Nguyên tắc chung:\n"
        "- Chỉ dựa vào spec. Không tự bịa quy tắc nghiệp vụ, giới hạn số hay thông báo lỗi; "
        "nếu spec không nói, ghi nhận đó là điểm mơ hồ thay vì đoán.\n"
        "- Giữ nguyên ID đã có ở bước trước; không đổi tên, không đánh lại số.\n"
        f"- Viết mọi trường văn bản cho người đọc bằng ngôn ngữ: {cfg.output_language}. "
        "ID và giá trị enum giữ nguyên tiếng Anh.\n\n"
        f"{_read_knowledge(cfg)}"
    )


def system_blocks(cfg: Config, spec: Spec | None) -> list[dict[str, Any]]:
    """Phần system dùng chung: hướng dẫn chung + spec, breakpoint cache ở cuối spec."""
    if spec is None:
        return [{"type": "text", "text": build_shared_system(cfg), "cache_control": {"type": "ephemeral"}}]
    return [
        {"type": "text", "text": build_shared_system(cfg)},
        {
            "type": "text",
            "text": f"<spec>\n{spec.text}\n</spec>",
            "cache_control": {"type": "ephemeral"},
        },
    ]


def image_blocks(spec: Spec | None) -> list[dict[str, Any]]:
    blocks: list[dict[str, Any]] = []
    for img in (spec.images if spec else []):
        blocks.append({"type": "text", "text": f"Wireframe: {img.name}"})
        blocks.append({
            "type": "image",
            "source": {"type": "base64", "media_type": img.media_type, "data": img.data_b64},
        })
    return blocks


# ---------- Ghi log usage để theo dõi chi phí & cache hit ----------

class UsageLog:
    def __init__(self, path: Path | None):
        self.path = path
        self._lock = threading.Lock()

    def write(self, record: dict[str, Any]) -> None:
        if not self.path:
            return
        with self._lock, self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


class LLMError(RuntimeError):
    pass


# Trần số lời gọi đồng thời dùng chung cho mọi LLM trong tiến trình: khi chạy project, nhiều spec
# cùng chạy, mỗi spec lại có Designer song song; không có trần chung sẽ chạm rate limit.
_slots_lock = threading.Lock()
_slots: threading.BoundedSemaphore | None = None


def _call_slots(n: int) -> threading.BoundedSemaphore:
    global _slots
    with _slots_lock:
        if _slots is None:
            _slots = threading.BoundedSemaphore(max(1, n))
        return _slots


@dataclass
class LLM:
    cfg: Config
    spec: Spec | None          # None: lời gọi không cần spec (Consolidation Agent)
    usage_log: UsageLog
    client: anthropic.Anthropic | None = None

    def __post_init__(self) -> None:
        if self.cfg.backend == "api":
            # Credentials: biến môi trường ANTHROPIC_API_KEY hoặc `ant auth login`
            self.client = self.client or anthropic.Anthropic()
            self.system = system_blocks(self.cfg, self.spec)
            self._image_blocks = image_blocks(self.spec)
        elif self.cfg.backend == "claude_cli":
            # Thư mục trống: Claude Code không nạp CLAUDE.md hay cấu hình của dự án
            self._cli_cwd = Path(tempfile.mkdtemp(prefix="testgen-cli-"))
            self._cli_system = build_shared_system(self.cfg)
        else:
            raise LLMError(f"backend không hợp lệ: {self.cfg.backend!r} (dùng 'api' hoặc 'claude_cli')")

    def call(
        self,
        *,
        agent: str,
        task_instructions: str,
        payload: str,
        output_model: type[T],
        tag: str = "",
    ) -> T:
        with _call_slots(self.cfg.max_parallel_calls):
            return self._call(agent=agent, task_instructions=task_instructions,
                              payload=payload, output_model=output_model, tag=tag)

    def _call(self, *, agent: str, task_instructions: str, payload: str,
              output_model: type[T], tag: str) -> T:
        if self.cfg.backend == "claude_cli":
            return self._call_cli(agent=agent, task_instructions=task_instructions,
                                  payload=payload, output_model=output_model, tag=tag)
        content = [
            *self._image_blocks,
            # breakpoint 2: hướng dẫn của agent, giống nhau giữa các lần gọi cùng agent
            {"type": "text", "text": task_instructions, "cache_control": {"type": "ephemeral"}},
            {"type": "text", "text": payload},
        ]
        kwargs: dict[str, Any] = dict(
            model=self.cfg.model,
            max_tokens=self.cfg.max_tokens,
            system=self.system,
            messages=[{"role": "user", "content": content}],
            output_config={
                "effort": self.cfg.effort.get(agent, "high"),
                "format": {"type": "json_schema", "schema": strict_schema(output_model)},
            },
        )
        if self.cfg.server_side_fallback:
            kwargs.update(betas=[FALLBACK_BETA], fallbacks="default")

        started = time.time()
        # Luôn streaming: đầu ra lớn + max_tokens cao, tránh timeout HTTP
        with self.client.beta.messages.stream(**kwargs) as stream:
            msg = stream.get_final_message()

        u = msg.usage
        self.usage_log.write({
            "agent": agent, "tag": tag, "model": msg.model, "stop_reason": msg.stop_reason,
            "input": u.input_tokens, "output": u.output_tokens,
            "cache_write": u.cache_creation_input_tokens, "cache_read": u.cache_read_input_tokens,
            "seconds": round(time.time() - started, 1), "request_id": msg._request_id,
        })

        if msg.stop_reason == "refusal":
            detail = getattr(msg, "stop_details", None)
            raise LLMError(f"[{agent}:{tag}] Model từ chối: {detail}")
        if msg.stop_reason == "max_tokens":
            raise LLMError(f"[{agent}:{tag}] Đầu ra bị cắt do max_tokens; tăng max_tokens hoặc chia nhỏ đầu vào")

        text = "".join(b.text for b in msg.content if b.type == "text")
        return output_model.model_validate_json(text)

    # ---------- Backend: Claude Code ở chế độ không tương tác (claude -p) ----------
    #
    # Dùng phiên đăng nhập hiện có của Claude Code, không cần API key. Dành cho thử nghiệm.
    # Khác với backend api:
    #   - Không có prompt caching do code điều khiển (CLI tự xử lý, không đo được riêng).
    #   - Không có ảnh wireframe (chưa truyền được qua stdin).
    #   - Không có fallback phía server; refusal chỉ báo lỗi.
    #   - Đầu ra có structured_output nhờ --json-schema.

    def _call_cli(self, *, agent: str, task_instructions: str, payload: str,
                  output_model: type[T], tag: str) -> T:
        if self.spec is not None and self.spec.images:
            raise LLMError("Backend claude_cli chưa hỗ trợ ảnh wireframe. Bỏ ảnh hoặc chuyển backend 'api'.")
        binary = shutil.which("claude")
        if not binary:
            raise LLMError("Không tìm thấy lệnh `claude` trong PATH. Kiểm tra Claude Code đã cài đặt.")

        schema = json.dumps(strict_schema(output_model), ensure_ascii=False)
        cmd = [
            binary, "-p",
            "--output-format", "json",
            "--tools", "",                      # không cho phép dùng công cụ, chỉ trả lời
            "--no-session-persistence",
            "--model", self.cfg.model,
            "--effort", self.cfg.effort.get(agent, "high"),
            "--system-prompt", self._cli_system,
            "--json-schema", schema,
        ]
        # Spec đi qua stdin vì system prompt đặt trên dòng lệnh có giới hạn độ dài (Windows ~32K ký tự)
        spec_part = f"<spec>\n{self.spec.text}\n</spec>\n\n" if self.spec is not None else ""
        stdin_text = f"{spec_part}{task_instructions}\n\n{payload}"

        started = time.time()
        res = None
        for attempt in range(1 + self.cfg.cli_retries):
            try:
                proc = subprocess.run(
                    cmd, input=stdin_text, capture_output=True, text=True, encoding="utf-8",
                    cwd=self._cli_cwd, timeout=self.cfg.cli_timeout_s,
                )
            except subprocess.TimeoutExpired as e:
                raise LLMError(f"[{agent}:{tag}] claude quá {self.cfg.cli_timeout_s}s") from e
            try:
                res = json.loads(proc.stdout)
                break
            except json.JSONDecodeError:
                # Tiến trình bị dừng giữa chừng (exit khác 0, không có JSON): thử lại
                err = (proc.stderr or proc.stdout or "").strip()[-800:]
                log_msg = f"[{agent}:{tag}] claude lỗi, exit {proc.returncode}, thử lại {attempt + 1}: {err}"
                logging.getLogger("testgen").warning(log_msg)
                if attempt == self.cfg.cli_retries:
                    raise LLMError(log_msg)
                time.sleep(5 * (attempt + 1))

        u = res.get("usage") or {}
        self.usage_log.write({
            "agent": agent, "tag": tag, "backend": "claude_cli", "model": self.cfg.model,
            "stop_reason": res.get("stop_reason"),
            "input": u.get("input_tokens"), "output": u.get("output_tokens"),
            "cache_write": u.get("cache_creation_input_tokens"),
            "cache_read": u.get("cache_read_input_tokens"),
            "cost_usd": res.get("total_cost_usd"),
            "seconds": round(time.time() - started, 1), "session_id": res.get("session_id"),
        })

        if res.get("is_error") or proc.returncode != 0:
            raise LLMError(f"[{agent}:{tag}] claude lỗi ({res.get('subtype')}): {res.get('result')}")
        if res.get("stop_reason") == "refusal":
            raise LLMError(f"[{agent}:{tag}] Model từ chối: {res.get('stop_details')}")
        if res.get("stop_reason") == "max_tokens":
            raise LLMError(f"[{agent}:{tag}] Đầu ra bị cắt; chia nhỏ đầu vào")

        data = res.get("structured_output")
        if data is not None:
            return output_model.model_validate(data)
        return output_model.model_validate_json(res.get("result") or "")
