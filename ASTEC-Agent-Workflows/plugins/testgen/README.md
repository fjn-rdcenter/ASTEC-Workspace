# Plugin `testgen`

Workflow BRD-driven test design (Phase 1) theo kiến trúc 1 orchestrator + nhiều subagent.
Kế hoạch: [docs/plans/testgen-agentic-plan.md](../../docs/plans/testgen-agentic-plan.md).

**Trạng thái:** 5 subagent có chỉ dẫn đầy đủ (Giai đoạn 2); `tgkit` đã có cho luồng một spec. Orchestrator còn là khung (Giai đoạn 3).

| Thành phần | Gọi bằng | File |
|---|---|---|
| Orchestrator | `/testgen:brd-test-design` (chỉ người dùng gọi) | `skills/brd-test-design/SKILL.md` |
| Subagent | `testgen:requirement-analyst`, `testgen:test-designer`, `testgen:test-reviewer`, `testgen:coverage-analyst`, `testgen:spec-consolidator` | `agents/*.md` |
| Hook | tự động (Giai đoạn 3: `guard.py`, `tgkit accept`) | `hooks/hooks.json` |
| Quy tắc thiết kế test | subagent tự đọc | `references/test_design_rules.md` |

Quy ước bảo trì:

- Hook đặt trong `hooks/hooks.json`, KHÔNG đặt trong frontmatter của agent (bị bỏ qua với agent của plugin).
  Hook phải bỏ qua mọi `agent_type` không bắt đầu bằng `testgen:`.
- Sửa file trong plugin có hiệu lực ngay (marketplace dạng thư mục). Tăng `version` trong
  `.claude-plugin/plugin.json` khi phát hành thay đổi đáng kể.
- Code tất định (`tgkit`) nằm ở `workflows/brd-driven-automated-testing-workflow/agentic/`, không nằm trong plugin.
