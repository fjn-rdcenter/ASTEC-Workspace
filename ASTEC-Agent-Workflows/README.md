# ASTEC-Agent-Workflows

Quản lý **Claude Code Skills**, **Subagents**, **Agent Teams** và **Workflows** cho ASTEC.

Workflow được thiết kế theo hướng dùng chung cho ASTEC. Các đặc thù về build, test framework, hardware hoặc môi trường thực thi không viết cứng vào workflow mà được xử lý qua hai lớp:

- **Project Context** (`../ASTEC-Context/projects/<project>/`): thông tin nghiệp vụ và kỹ thuật riêng của project.
- **Project-specific Adapters** (`adapters/<project>/`): phần tích hợp với môi trường cụ thể của project.

## Cấu trúc

| Thư mục / file | Nội dung |
|---|---|
| `CLAUDE.md` | Điểm vào của workflow và hướng dẫn cho Claude |
| `.claude/skills/` | Skill dùng chung không thuộc workflow nào (hiện trống). Skill của một workflow đặt trong plugin của workflow đó: `plugins/<workflow>/skills/` |
| `.claude/agents/` | Định nghĩa Subagents |
| `.claude/rules/` | Quy tắc dùng chung cho MỌI workflow (Claude Code tự nạp vào mọi phiên, nên chỉ đặt quy tắc thật sự chung) |
| `.claude/settings.json` | Cấu hình Claude Code cho dự án |
| `.claude-plugin/marketplace.json` | Marketplace nội bộ `astec`: danh sách plugin, mỗi plugin là một workflow |
| `plugins/<workflow>/` | Plugin của workflow: skill orchestrator, subagent, hook, tài liệu tham chiếu. Hiện có `testgen/` (quy tắc thiết kế test ở `plugins/testgen/references/`) và `runtc/` (skill `run-tc`, subagent `tc-runner`, keyword Robot, lệnh `rtkit` trong `bin/`) |
| `workflows/` | Định nghĩa workflow và hướng dẫn Agent Teams. Hiện có `brd-driven-automated-testing-workflow/` |
| `scripts/` | Script đồng bộ context, kiểm tra và thực thi |
| `adapters/` | Adapter riêng cho từng project: `autofocus/`, `tl3-tl4/`, `ai/` |
| `templates/` | Template dùng chung: review, test case (`testcases/`) và báo cáo |
| `evaluation/` | Benchmark và đánh giá workflow (`samples/`, `golden/`) |
| `docs/` | Hướng dẫn sử dụng (`guides/`) và kế hoạch (`plans/`) |

## Nguyên tắc

- **Skill, Subagent và Workflow dùng chung:** không tạo bản riêng cho từng project. Thêm logic đặc thù vào Project Context hoặc Adapter.
- **Không hard-code môi trường:** build command, test framework, hardware và đường dẫn môi trường khai báo trong Adapter hoặc config, không nằm trong code workflow.
- **Expected result lấy từ tài liệu đã xác nhận:** BRD, Specification và Business Rules, không lấy từ hành vi hiện tại của source code.

## Bắt đầu

Mở Claude Code từ `ASTEC-Workspace/` (trust thư mục, chấp nhận cài plugin khi được hỏi). File `ASTEC-Workspace/.claude/settings.json` khai báo marketplace `astec` và bật các plugin.

| Workflow | Gọi bằng | Hướng dẫn |
|---|---|---|
| BRD-driven test design (Phase 1) | `/testgen:brd-test-design <spec...\|project.yaml>` | [docs/guides/testgen.md](docs/guides/testgen.md) |
| Chạy test case trên app thật | `/runtc:run-tc <file test case> [TC-ID\|all]` | [docs/guides/runtc.md](docs/guides/runtc.md), chi tiết kỹ thuật ở [plugins/runtc/README.md](plugins/runtc/README.md) |

Xem `workflows/<ten-workflow>/README.md` cho từng workflow cụ thể, `docs/` cho hướng dẫn và kế hoạch.

## runtc — chạy test case trên app thật

Plugin `runtc` đọc file test case viết bằng ngôn ngữ tự nhiên (`.xlsx` có sheet `TestCases`, hoặc `reviewed_bundle.json` của testgen) rồi để Claude Code tự thao tác trên app thật (desktop Windows hoặc web) và ghi kết quả từng TC: `PASS`, `PASS_HEALED`, `FAIL_BUG`, `BLOCKED`, `NEEDS_REVIEW`. Claude Code là AI duy nhất trong plugin. Windows-MCP dùng để khám phá app, Robot Framework dùng để chạy lại.

### Cài đặt

Cần Windows 10/11 và Claude Code. Chạy một lệnh trong PowerShell từ thư mục `ASTEC-Workspace/`, không cần quyền admin:

```powershell
powershell -ExecutionPolicy Bypass -File ASTEC-Agent-Workflows\plugins\runtc\setup.ps1          # chỉ app desktop Windows
powershell -ExecutionPolicy Bypass -File ASTEC-Agent-Workflows\plugins\runtc\setup.ps1 -Web     # desktop + web (thêm khoảng 1 GB)
```

Script [`setup.ps1`](plugins/runtc/setup.ps1) cài [uv](https://docs.astral.sh/uv/) (uv tự lo Python), tạo venv `%USERPROFILE%\runtc-venv` có robotframework, robotframework-flaui và openpyxl, rồi đặt biến `RUNTC_VENV` và đăng ký Windows-MCP. Plugin `runtc@astec` được bật cho cả nhóm qua `.claude/settings.json`, nên script không cài riêng. Với `-Web`, script cài thêm Node.js, robotframework-browser và trình duyệt Playwright. Chạy lại script không sao, phần nào đã có thì giữ nguyên. Cài xong, mở lại Claude Code.

### Dùng

```
/runtc:run-tc <file test case> [all|TC-ID|tiền tố] [--sut <url|exe|thư mục src>] [--out <thư mục>] [--save]

/runtc:run-tc D:/du-an/testcases.xlsx TC-LOGIN-01
/runtc:run-tc D:/du-an/testcases.xlsx all --save          # lưu runtc_report.xlsx
```

- Mặc định chạy thẳng (`--once`), không sinh script. Thêm `--repeat` để sinh script Robot, các lần sau chạy lại không tốn token.
- Trước khi chạy, đóng app cần test và dọn file output cũ. Không dùng chuột hay bàn phím trong lúc Claude điều khiển desktop.
- Kết quả và backup nằm trong `<out>/runtc/`. Thư mục này đã có trong `.gitignore`, không commit.
- Quy tắc heal, trạng thái và lệnh `rtkit`: xem [plugins/runtc/README.md](plugins/runtc/README.md).
