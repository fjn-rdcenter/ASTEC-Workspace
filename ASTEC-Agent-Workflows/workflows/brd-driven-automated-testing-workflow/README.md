# BRD-driven automated testing workflow

Workflow này đang chuyển sang kiến trúc 1 orchestrator + nhiều subagent, đóng gói thành plugin `testgen`.

| Thư mục | Nội dung |
|---|---|
| [legacy/](legacy/) | Pipeline Python cũ (do code điều phối), đã đóng băng. Dùng làm baseline. Xem [legacy/README.md](legacy/README.md) |
| `agentic/` | (đang xây) Bộ công cụ tất định `tgkit` cho plugin `testgen` |

Kế hoạch chuyển đổi: [docs/plans/testgen-agentic-plan.md](../../docs/plans/testgen-agentic-plan.md)
