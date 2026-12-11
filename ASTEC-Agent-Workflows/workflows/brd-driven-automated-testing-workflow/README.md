# BRD-driven automated testing workflow

Phase 1 (sinh test case có truy vết từ BRD/spec, dừng ở cổng duyệt QA) chạy bằng plugin `testgen`:
1 orchestrator + nhiều subagent, phần tất định do `tgkit` làm.

- Cách dùng (dev, QA): [docs/guides/testgen.md](../../docs/guides/testgen.md)
- Plugin: [plugins/testgen/](../../plugins/testgen/README.md)

| Thư mục | Nội dung |
|---|---|
| [agentic/](agentic/README.md) | `tgkit`: trạng thái run, input pack, kiểm output subagent, coverage, Excel, cổng duyệt, eval |
| [legacy/](legacy/README.md) | Pipeline Python cũ (do code điều phối), đã đóng băng. Dùng làm baseline so sánh |

Kế hoạch chuyển đổi và kết quả từng giai đoạn: [docs/plans/testgen-agentic-plan.md](../../docs/plans/testgen-agentic-plan.md)
