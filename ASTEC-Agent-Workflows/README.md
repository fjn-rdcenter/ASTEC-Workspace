# ASTEC-Agent-Workflows

Quản lý **Claude Code Skills**, **Subagents**, **Agent Teams** và **Workflows** cho ASTEC.

Workflow được thiết kế theo hướng dùng chung cho ASTEC. Các đặc thù về build, test framework, hardware hoặc môi trường thực thi không viết cứng vào workflow mà được xử lý qua hai lớp:

- **Project Context** (`../ASTEC-Context/projects/<project>/`): thông tin nghiệp vụ và kỹ thuật riêng của project.
- **Project-specific Adapters** (`adapters/<project>/`): phần tích hợp với môi trường cụ thể của project.

## Cấu trúc

| Thư mục / file | Nội dung |
|---|---|
| `CLAUDE.md` | Điểm vào của workflow và hướng dẫn cho Claude |
| `.claude/skills/` | Claude Code Skills: `context-loader`, `context-extraction`, `context-contribution`, `context-conflict-check`, `requirement-analysis`, `brd-code-review`, `brd-test-design`, `test-automation` |
| `.claude/agents/` | Định nghĩa Subagents |
| `.claude/rules/` | Quy tắc dùng chung cho agent (ví dụ `test_design_rules.md`) |
| `.claude/settings.json` | Cấu hình Claude Code cho dự án |
| `workflows/` | Định nghĩa workflow và hướng dẫn Agent Teams. Hiện có `brd-driven-automated-testing-workflow/` |
| `scripts/` | Script đồng bộ context, kiểm tra và thực thi |
| `adapters/` | Adapter riêng cho từng project: `autofocus/`, `tl3-tl4/`, `ai/` |
| `templates/` | Template dùng chung: review, test case (`testcases/`) và báo cáo |
| `evaluation/` | Benchmark và đánh giá workflow (`samples/`, `golden/`) |
| `docs/` | Hướng dẫn sử dụng và best practices |

## Nguyên tắc

- **Skill, Subagent và Workflow dùng chung:** không tạo bản riêng cho từng project. Thêm logic đặc thù vào Project Context hoặc Adapter.
- **Không hard-code môi trường:** build command, test framework, hardware và đường dẫn môi trường khai báo trong Adapter hoặc config, không nằm trong code workflow.
- **Expected result lấy từ tài liệu đã xác nhận:** BRD, Specification và Business Rules, không lấy từ hành vi hiện tại của source code.

## Bắt đầu

Xem `CLAUDE.md` để biết điểm vào, `docs/` để biết cách sử dụng, và `workflows/<ten-workflow>/README.md` cho từng workflow cụ thể.
