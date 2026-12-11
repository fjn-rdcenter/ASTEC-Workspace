"""CLI của tgkit. Mọi lệnh in một object JSON ra stdout để orchestrator đọc.

    tgkit doctor                                   kiểm môi trường (venv, thư viện, plugin, settings, trust)
    tgkit schemas                                  sinh schemas/*.json
    tgkit prepare <spec...> --out <run> [--spec-id X] [--context-file f ...]
    tgkit prepare <project.yaml> --out <run>       chế độ nhiều spec
    tgkit next <run>                               việc tiếp theo: dispatch | await_approval | approved | error
    tgkit accept <run> <task_id>                   kiểm output của subagent
    tgkit reset <run>                              xóa bộ đếm lần bị từ chối để thử lại task lỗi

Human Approval (sau khi `next` trả await_approval; Excel được xuất tự động):
    tgkit export <run>                             xuất lại testcases.xlsx + checklist.md
    tgkit import <run> [--xlsx f]                  đọc kết quả duyệt từ Excel
    tgkit approve <run> --check                    liệt kê điều kiện duyệt chưa đạt
    tgkit approve <run> --by <tên>                 sinh approved/approved_spec_v<n>.json (+ .xlsx)

So sánh và eval (Giai đoạn 6):
    tgkit compare <run> --baseline <run> [--md f]  chỉ số tất định của hai run
    tgkit eval <run> --reference <run|golden.json> --out <eval>
                                                   chuẩn bị chấm độ phủ chéo; rồi `tgkit next <eval>`
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import compare as cmp, jsonschema, review
from .evaluate import prepare_eval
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

    sub.add_parser("doctor", help="Kiểm môi trường chạy plugin testgen")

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

    e = sub.add_parser("export", help="Xuất lại Excel/checklist (điền sẵn kết quả duyệt nếu đã import)")
    e.add_argument("run", type=Path)

    i = sub.add_parser("import", help="Đọc kết quả duyệt từ Excel vào review.json")
    i.add_argument("run", type=Path)
    i.add_argument("--xlsx", type=Path, help="mặc định: <run>/testcases.xlsx")

    ap_ = sub.add_parser("approve", help="Kiểm điều kiện duyệt và sinh Approved Test Specification")
    ap_.add_argument("run", type=Path)
    g = ap_.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true", help="chỉ kiểm điều kiện, không tạo file")
    g.add_argument("--by", help="tên người duyệt")

    c = sub.add_parser("compare", help="So sánh chỉ số tất định của run với baseline")
    c.add_argument("run", type=Path)
    c.add_argument("--baseline", required=True, type=Path)
    c.add_argument("--md", type=Path, help="ghi thêm bảng markdown ra file này")

    ev = sub.add_parser("eval", help="Chuẩn bị chấm độ phủ chéo (subagent testgen:eval-judge)")
    ev.add_argument("run", type=Path)
    ev.add_argument("--reference", required=True, type=Path, help="thư mục run tham chiếu hoặc golden .json")
    ev.add_argument("--out", required=True, type=Path)

    args = ap.parse_args(argv)
    cfg = Config.load(args.config)
    try:
        if args.cmd == "doctor":
            from .doctor import doctor
            res = doctor(cfg)
            _print(res)
            return 0 if res["ok"] else 1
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
        if args.cmd == "compare":
            rep = cmp.compare(Path(args.run).resolve(), Path(args.baseline).resolve())
            md = cmp.to_markdown(rep)
            if args.md:
                args.md.write_text(md, encoding="utf-8")
            _print({"ok": True, **rep, "markdown": md})
            return 0
        if args.cmd == "eval":
            _print({"ok": True, **prepare_eval(args.run, args.reference, args.out)})
            return 0
        if args.cmd == "reset":
            _print({"ok": True, "reset": reset(Path(args.run))})
            return 0
        if args.cmd == "next":
            res = next_action(Run(args.run), cfg)
            if res["action"] == "await_approval":
                res = review.on_await_approval(Path(res["run_dir"]), res)
            _print(res)
            return 1 if res["action"] == "error" else 0
        if args.cmd == "accept":
            res = accept(Run(args.run), cfg, args.task_id)
            _print(res)
            return 0 if res["ok"] else 1
        rd = Path(args.run).resolve()   # export / import / approve
        if args.cmd == "export":
            _print({"ok": True, **review.export(rd)})
            return 0
        if args.cmd == "import":
            summary = review.import_review(rd, args.xlsx)
            _print({"ok": True, **summary, "blockers": review.check_gate(rd).blockers})
            return 0
        if args.cmd == "approve":
            if args.check:
                blockers = review.check_gate(rd).blockers
                _print({"ok": not blockers, "blockers": blockers})
                return 0 if not blockers else 1
            if not args.by.strip():
                raise ValueError("--by: cần tên người duyệt")
            gate, path = review.approve(rd, args.by.strip())
            if gate.blockers:
                _print({"ok": False, "blockers": gate.blockers})
                return 1
            if path is None:
                last = review.latest_approved(rd)
                _print({"ok": True, "created": False, "version": last[0], "file": str(last[1]),
                        "message": "Nội dung không đổi so với bản đã duyệt gần nhất; không tạo version mới"})
            else:
                n, _, spec = review.latest_approved(rd)
                _print({"ok": True, "created": True, "version": n, "file": str(path),
                        "test_cases": len(spec.test_cases)})
            return 0
    except review.ReviewImportError as e:
        _print({"ok": False, "action": "error", "message": "File duyệt có lỗi, chưa import gì", "errors": e.errors})
        return 1
    except (FileNotFoundError, ValueError, RuntimeError) as e:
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
