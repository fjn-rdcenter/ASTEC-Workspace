from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import datetime
from pathlib import Path

from .config import Config


def main(argv: list[str] | None = None) -> int:
    # Console Windows mặc định cp1252: đặt UTF-8 trước khi in bất cứ thứ gì (kể cả --help, log)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="testgen", description="Phase 1: thiết kế test case từ spec, có duyệt")
    ap.add_argument("--config", default="config.yaml")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="Chạy Phase 1 cho một bộ tài liệu spec")
    r.add_argument("specs", nargs="+", type=Path, help="File spec (.md/.txt/.docx/.pdf/ảnh)")
    r.add_argument("--out", type=Path, help="Thư mục run (mặc định runs/<thời gian>); dùng lại để chạy tiếp")
    r.add_argument("--spec-id", default="", help="Mã spec gắn vào ID (vd LOGIN -> REQ-LOGIN-AUTH-001)")

    p = sub.add_parser("project", help="Chạy Phase 1 cho nhiều spec song song theo project.yaml, rồi gộp")
    p.add_argument("project_file", type=Path)
    p.add_argument("--out", type=Path, help="Thư mục run của project (mặc định runs/<tên project>)")

    e = sub.add_parser("export", help="Xuất lại Excel/checklist (điền sẵn kết quả duyệt nếu đã import)")
    e.add_argument("run_dir", type=Path)

    i = sub.add_parser("import", help="Đọc kết quả duyệt từ Excel vào review.json")
    i.add_argument("run_dir", type=Path)
    i.add_argument("--xlsx", type=Path, help="File Excel đã duyệt (mặc định <run_dir>/testcases.xlsx)")

    a = sub.add_parser("approve", help="Kiểm tra điều kiện duyệt và sinh Approved Test Specification")
    a.add_argument("run_dir", type=Path)
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--by", help="Tên người duyệt")
    g.add_argument("--check", action="store_true", help="Chỉ kiểm tra điều kiện, không tạo file")

    v = sub.add_parser("eval", help="Chạy trên bộ dữ liệu vàng và chấm điểm")
    v.add_argument("--golden", type=Path, help="Thư mục bộ dữ liệu vàng (mặc định: golden_dir trong config)")
    v.add_argument("--runs", type=Path, default=Path("runs"))

    t = sub.add_parser("preview", help="Xem spec sau khi gắn ID đoạn (không gọi API)")
    t.add_argument("specs", nargs="+", type=Path)
    t.add_argument("--spec-id", default="")

    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")
    cfg = Config.load(args.config)

    if args.cmd == "run":
        from . import pipeline
        out = args.out or Path("runs") / datetime.now().strftime("%Y%m%d-%H%M%S")
        pipeline.run(args.specs, out, cfg, spec_id=args.spec_id)
    elif args.cmd == "project":
        from .project import Project, run_project
        out = args.out or Path("runs") / Project.load(args.project_file).name
        run_project(args.project_file, out, cfg)
    elif args.cmd == "export":
        from . import pipeline
        pipeline.export(args.run_dir)
    elif args.cmd == "import":
        from .review import ReviewImportError, import_review
        try:
            summary = import_review(args.run_dir, args.xlsx)
        except ReviewImportError as err:
            print(err, file=sys.stderr)
            return 1
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    elif args.cmd == "approve":
        from . import review
        if args.check:
            gate = review.check_gate(args.run_dir)
            path = None
        else:
            gate, path = review.approve(args.run_dir, args.by)
        if gate.blockers:
            print("CHƯA ĐẠT điều kiện duyệt:")
            for b in gate.blockers:
                print(f"  - {b}")
            return 1
        print("Đạt điều kiện duyệt." + (f" Đã tạo {path}" if path else ""))
    elif args.cmd == "eval":
        from .evaluate import evaluate
        print(json.dumps(evaluate(args.golden or cfg.golden_dir, args.runs, cfg), ensure_ascii=False, indent=2))
    elif args.cmd == "preview":
        from .preprocess import load_spec
        spec = load_spec(args.specs, id_prefix=args.spec_id)
        print(spec.text)
        print(f"\n--- {len(spec.paragraph_ids)} đoạn, {len(spec.images)} ảnh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
