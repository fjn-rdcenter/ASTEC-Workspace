"""`tgkit doctor`: kiểm môi trường chạy plugin testgen, mỗi mục chưa đạt kèm cách sửa.

Chỉ đọc, không sửa gì (trừ khi thiếu schemas: in cách sinh lại).
"""
from __future__ import annotations

import importlib
import json
import shutil
import sys
from pathlib import Path
from typing import Any

from .config import Config
from .schemas import AGENT_OUTPUT

AGENTIC = Path(__file__).resolve().parent.parent           # .../workflows/brd-.../agentic
REPO = AGENTIC.parents[2]                                  # ASTEC-Agent-Workflows
WORKSPACE = REPO.parent                                    # ASTEC-Workspace
PLUGIN = REPO / "plugins" / "testgen"


def _check(name: str, ok: bool, detail: str = "", fix: str = "", required: bool = True) -> dict[str, Any]:
    out = {"name": name, "ok": ok, "required": required, "detail": detail}
    if not ok and fix:
        out["fix"] = fix
    return out


def _workspace_settings() -> dict[str, Any]:
    p = WORKSPACE / ".claude" / "settings.json"
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _trusted(home: Path | None = None) -> tuple[bool | None, str]:
    """Workspace đã được trust trong ~/.claude.json chưa. Key so khớp CHÍNH XÁC (phân biệt hoa thường):
    VS Code ghi `d:/...`, còn `claude` chạy từ terminal tra `D:/...`; trust một dạng không có hiệu lực cho dạng kia."""
    p = (home or Path.home()) / ".claude.json"
    try:
        projects = json.loads(p.read_text(encoding="utf-8")).get("projects", {})
    except (OSError, ValueError):
        return None, "không đọc được ~/.claude.json"
    want = str(WORKSPACE).replace("\\", "/")
    if projects.get(want, {}).get("hasTrustDialogAccepted"):
        return True, want
    variants = [k for k, v in projects.items()
                if k.replace("\\", "/").lower().rstrip("/") == want.lower() and v.get("hasTrustDialogAccepted")]
    if variants:
        return False, f"chỉ trust dạng {variants} (vd do VS Code ghi); `claude` từ terminal tra '{want}'"
    return False, "chưa trust"


def doctor(cfg: Config, home: Path | None = None) -> dict[str, Any]:
    pip = f'"{REPO / ".venv" / "Scripts" / "python"}" -m pip install -e "{AGENTIC}[docs,dev]"'
    checks: list[dict[str, Any]] = []
    v = sys.version_info
    checks.append(_check("python >= 3.10 (venv của tgkit)", v >= (3, 10), f"{v.major}.{v.minor}.{v.micro}: {sys.executable}",
                         "Tạo lại venv bằng Python 3.10+"))
    for mod, required in [("pydantic", True), ("yaml", True), ("openpyxl", True), ("docx", False), ("pypdf", False)]:
        try:
            importlib.import_module(mod)
            checks.append(_check(f"thư viện {mod}", True, required=required))
        except ImportError:
            checks.append(_check(f"thư viện {mod}", False, "đọc spec .docx/.pdf" if not required else "",
                                 pip, required=required))
    checks.append(_check("`python` trong PATH (hook guard.py của plugin)", shutil.which("python") is not None,
                         shutil.which("python") or "", "Cài Python và thêm vào PATH (hook gọi lệnh `python`)"))
    missing = [a for a in AGENT_OUTPUT if not cfg.agent_file(a).exists()]
    checks.append(_check("file chỉ dẫn subagent", not missing, str(cfg.agents_dir) if not missing else f"thiếu {missing}",
                         "git pull để lấy đủ plugins/testgen/agents/"))
    for name, p in [("quy tắc thiết kế test", cfg.rules_file), ("context dùng chung (ASTEC-Context/shared)", cfg.shared_dir)]:
        checks.append(_check(name, p.exists(), str(p), f"Thiếu {p}: git pull hoặc clone ASTEC-Context cạnh ASTEC-Agent-Workflows"))
    schemas_missing = [f for f, _ in AGENT_OUTPUT.values() if not (cfg.schemas_dir / f).exists()]
    checks.append(_check("JSON Schema output", not schemas_missing,
                         str(cfg.schemas_dir) if not schemas_missing else f"thiếu {schemas_missing}",
                         "Chạy `tgkit schemas` (hoặc để `tgkit next` tự sinh)", required=False))
    checks.append(_check("plugin testgen", (PLUGIN / ".claude-plugin" / "plugin.json").exists() and
                         (PLUGIN / "hooks" / "hooks.json").exists(), str(PLUGIN), "git pull"))

    s = _workspace_settings()
    market = s.get("extraKnownMarketplaces", {}).get("astec")
    checks.append(_check("marketplace `astec` khai báo trong ASTEC-Workspace/.claude/settings.json", bool(market),
                         json.dumps(market, ensure_ascii=False) if market else "",
                         'Thêm "extraKnownMarketplaces": {"astec": {"source": {"source": "directory", "path": "./ASTEC-Agent-Workflows"}}}'))
    checks.append(_check("plugin testgen@astec được bật", bool(s.get("enabledPlugins", {}).get("testgen@astec")), "",
                         "Trong ASTEC-Workspace chạy: claude plugin install testgen@astec --scope project"))
    allow = s.get("permissions", {}).get("allow", [])
    checks.append(_check("quyền Bash(tgkit:*) trong settings", "Bash(tgkit:*)" in allow, "",
                         'Thêm "permissions": {"allow": ["Bash(tgkit:*)"]} (không có thì mỗi lệnh tgkit sau lượt đầu đều hỏi duyệt)',
                         required=False))
    t, detail = _trusted(home)
    checks.append(_check("workspace đã được trust", t is True, detail,
                         "Mở `claude` tương tác trong ASTEC-Workspace một lần và chấp nhận trust (cần để quyền trong "
                         "settings có hiệu lực; với `claude -p` thêm --allowedTools \"Bash(tgkit:*)\")", required=False))
    ok = all(c["ok"] for c in checks if c["required"])
    return {"ok": ok, "workspace": str(WORKSPACE), "checks": checks,
            "message": "Sẵn sàng." if ok else "Còn mục bắt buộc chưa đạt: xem `fix` của từng mục."}
