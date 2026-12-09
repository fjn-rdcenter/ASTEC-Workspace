from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import datetime
from pathlib import Path

from .config import Config


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="testgen", description="Sinh test case & checklist từ spec")
    ap.add_argument("--config", default="config.yaml")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="Chạy cả pipeline cho một bộ tài liệu spec")
    r.add_argument("specs", nargs="+", type=Path, help="File spec (.md/.txt/.docx/.pdf/ảnh)")
    r.add_argument("--out", type=Path, help="Thư mục run (mặc định runs/<thời gian>); dùng lại để chạy tiếp")

    e = sub.add_parser("export", help="Xuất lại Excel/checklist từ bundle.json (không gọi API)")
    e.add_argument("run_dir", type=Path)

    v = sub.add_parser("eval", help="Chạy trên bộ dữ liệu vàng và chấm điểm")
    v.add_argument("--golden", type=Path, help="Thư mục bộ dữ liệu vàng (mặc định: golden_dir trong config)")
    v.add_argument("--runs", type=Path, default=Path("runs"))

    t = sub.add_parser("preview", help="Xem spec sau khi gắn ID đoạn (không gọi API)")
    t.add_argument("specs", nargs="+", type=Path)

    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    cfg = Config.load(args.config)

    if args.cmd == "run":
        from . import pipeline
        out = args.out or Path("runs") / datetime.now().strftime("%Y%m%d-%H%M%S")
        pipeline.run(args.specs, out, cfg)
    elif args.cmd == "export":
        from . import pipeline
        pipeline.export(args.run_dir)
    elif args.cmd == "eval":
        from .evaluate import evaluate
        print(json.dumps(evaluate(args.golden or cfg.golden_dir, args.runs, cfg), ensure_ascii=False, indent=2))
    elif args.cmd == "preview":
        from .preprocess import load_spec
        spec = load_spec(args.specs)
        print(spec.text)
        print(f"\n--- {len(spec.paragraph_ids)} đoạn, {len(spec.images)} ảnh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
