# Plugin `testgen`

Workflow BRD-driven test design (Phase 1) theo kiến trúc 1 orchestrator + nhiều subagent.
Hướng dẫn sử dụng: [docs/guides/testgen.md](../../docs/guides/testgen.md). Kế hoạch: [docs/plans/testgen-agentic-plan.md](../../docs/plans/testgen-agentic-plan.md).

**Trạng thái:** chạy được Phase 1 cho một spec hoặc một project nhiều spec, dừng ở cổng duyệt với phiếu duyệt `testcases.xlsx`; QA duyệt qua `tgkit import` / `tgkit approve` (orchestrator chạy giúp khi được yêu cầu). Có eval so với legacy hoặc golden set (`/testgen:eval`, `tgkit compare`).

Yêu cầu: `python` trong PATH (hook), `tgkit` đã cài trong `ASTEC-Agent-Workflows/.venv`, workspace đã được trust để quy tắc `Bash(tgkit:*)` trong `ASTEC-Workspace/.claude/settings.json` có hiệu lực. Kiểm bằng `tgkit doctor`.

| Thành phần | Gọi bằng | File |
|---|---|---|
| Orchestrator | `/testgen:brd-test-design` (chỉ người dùng gọi) | `skills/brd-test-design/SKILL.md` |
| Eval (dev) | `/testgen:eval <run> --reference <run legacy \| golden.json>` (chỉ người dùng gọi) | `skills/eval/SKILL.md` |
| Subagent | `testgen:requirement-analyst`, `testgen:test-designer`, `testgen:test-reviewer`, `testgen:coverage-analyst`, `testgen:spec-consolidator`, `testgen:eval-judge` (chỉ dùng cho eval) | `agents/*.md` |
| Hook | tự động: giới hạn đọc/ghi của subagent theo task, tự `tgkit accept` khi subagent kết thúc | `hooks/hooks.json`, `hooks/guard.py` |
| Lệnh `tgkit` | trong PATH khi plugin bật | `bin/tgkit` (gọi venv dùng chung) |
| Quy tắc thiết kế test | subagent tự đọc | `references/test_design_rules.md` |

Quy ước bảo trì:

- `effort:` trong frontmatter của agent theo `legacy/config.yaml` (analyst, reviewer, coverage, consolidator, judge: high; designer: medium).
- Hook đặt trong `hooks/hooks.json`, KHÔNG đặt trong frontmatter của agent (bị bỏ qua với agent của plugin).
  Hook phải bỏ qua mọi `agent_type` không bắt đầu bằng `testgen:`.
- Sửa file trong plugin có hiệu lực ngay (marketplace dạng thư mục). Tăng `version` trong
  `.claude-plugin/plugin.json` khi phát hành thay đổi đáng kể.
- Code tất định (`tgkit`) nằm ở `workflows/brd-driven-automated-testing-workflow/agentic/`, không nằm trong plugin.
