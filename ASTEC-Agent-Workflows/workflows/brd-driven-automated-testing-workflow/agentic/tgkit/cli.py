"""CLI của tgkit. Mọi lệnh in một object JSON ra stdout để orchestrator đọc.

    tgkit schemas                                  sinh schemas/*.json
    tgkit prepare <spec...> --out <run> [--spec-id X] [--context-file f ...]
    tgkit prepare <project.yaml> --out <run>       chế độ nhiều spec
    tgkit next <run>                               việc tiếp theo: dispatch | await_approval | error
    tgkit accept <run> <task_id>                   kiểm output của subagent
    tgkit reset <run>                              xóa bộ đếm lần bị từ chối để thử lại task lỗi
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import jsonschema
from .accept import accept
from .config import Config
from .project import is_project_file, prepare_project
from .run import Run, prepare
from .state import next_action


def _print(obj: dict) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=1))


def main(argv: list[str] | None = None) -> int:
    # Console Windows mặc định cp1252: không in được tiếng Việt
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="tgkit", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", help="đường dẫn config.yaml (mặc định: config.yaml cạnh gói tgkit)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("schemas", help="Sinh JSON Schema cho output của subagent")
    s.add_argument("--out", help="thư mục đích (mặc định: schemas_dir trong config)")

    p = sub.add_parser("prepare", help="Chuẩn bị thư mục run: gắn ID đoạn spec, context dùng chung, ảnh")
    p.add_argument("files", nargs="+", type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--spec-id", default="", help="mã spec (chữ HOA/số), thêm vào mọi ID")
    p.add_argument("--context-file", action="append", default=[], type=Path,
                   help="context dự án (tổng quan, vai trò...), lặp lại được")

    n = sub.add_parser("next", help="Việc tiếp theo của run")
    n.add_argument("run", type=Path)

    a = sub.add_parser("accept", help="Kiểm và chấp nhận output của một task")
    a.add_argument("run", type=Path)
    a.add_argument("task_id")

    r = sub.add_parser("reset", help="Xóa bộ đếm lần bị từ chối của mọi task (cả các spec con)")
    r.add_argument("run", type=Path)

    args = ap.parse_args(argv)
    cfg = Config.load(args.config)
    try:
        if args.cmd == "schemas":
            out = Path(args.out).resolve() if args.out else cfg.schemas_dir
            _print({"written": [str(x) for x in jsonschema.write_all(out)]})
            return 0
        if args.cmd == "prepare":
            if any(is_project_file(f) for f in args.files):
                if len(args.files) != 1 or args.spec_id or args.context_file:
                    raise ValueError("Chế độ project: chỉ truyền một file project.yaml (mã spec và context khai báo trong file)")
                _print({"ok": True, **prepare_project(args.files[0], args.out, cfg)})
            else:
                _print({"ok": True, **prepare(args.files, args.out, cfg, args.spec_id, args.context_file)})
            return 0
        if args.cmd == "reset":
            _print({"ok": True, "reset": reset(Path(args.run))})
            return 0
        if args.cmd == "next":
            res = next_action(Run(args.run), cfg)
            _print(res)
            return 1 if res["action"] == "error" else 0
        if args.cmd == "accept":
            res = accept(Run(args.run), cfg, args.task_id)
            _print(res)
            return 0 if res["ok"] else 1
    except (FileNotFoundError, ValueError) as e:
        _print({"ok": False, "action": "error", "message": f"{type(e).__name__}: {e}"})
        return 1
    return 2


def reset(run_dir: Path) -> list[str]:
    done = []
    for mf in [run_dir / "manifest.json", *sorted((run_dir / "specs").glob("*/manifest.json"))]:
        if not mf.exists():
            continue
        m = Run(mf.parent).manifest()
        for tid, t in m.data["tasks"].items():
            if t.get("failures"):
                t.update(failures=0, last_errors=[])
                t.pop("failed_hash", None)
                done.append(f"{mf.parent.name}/{tid}")
        m.save()
    return done


if __name__ == "__main__":
    raise SystemExit(main())
