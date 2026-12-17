# ASTEC-Workspace

Không gian làm việc chung để dùng các **agent workflow** của ASTEC trong Claude Code. Mở Claude Code từ thư mục này
là dùng được mọi workflow, và các workflow đọc được context chung của ASTEC.

| Thư mục / file | Nội dung |
|---|---|
| [ASTEC-Agent-Workflows/](ASTEC-Agent-Workflows/README.md) | Các workflow: mỗi workflow là một plugin Claude Code (skill orchestrator, subagent, hook) cùng phần code tất định đi kèm |
| [ASTEC-Context/](ASTEC-Context/README.md) | Kiến thức nghiệp vụ và kỹ thuật mà workflow dùng làm context |
| `.claude/settings.json` | Cấu hình Claude Code chung cho cả nhóm: khai báo marketplace nội bộ `astec`, bật plugin, cấp quyền cho lệnh của workflow |

## Workflow

Mỗi workflow được đóng gói thành một **plugin** trong marketplace nội bộ `astec`
(`ASTEC-Agent-Workflows/.claude-plugin/marketplace.json`). Lệnh của plugin có tiền tố tên plugin, ví dụ
`/testgen:brd-test-design`.

| Plugin | Việc | Gọi bằng | Hướng dẫn |
|---|---|---|---|
| `testgen` | Sinh test case có truy vết từ BRD/spec, dừng ở cổng duyệt để QA duyệt trên Excel | `/testgen:brd-test-design <spec...\|project.yaml>` | [docs/guides/testgen.md](ASTEC-Agent-Workflows/docs/guides/testgen.md) |
| `runtc` | Chạy test case ngôn ngữ tự nhiên trên app thật (desktop Windows, web), ghi kết quả từng TC | `/runtc:run-tc <file test case> [all\|TC-ID]` | [docs/guides/runtc.md](ASTEC-Agent-Workflows/docs/guides/runtc.md) |

Nguyên tắc chung của các workflow:
- Dùng chung cho mọi project. Phần đặc thù của project nằm ở Project Context hoặc adapter, không viết cứng vào workflow.
- Expected result lấy từ tài liệu đã xác nhận (BRD, spec, business rules), không lấy từ hành vi hiện tại của source code.

## Context

`ASTEC-Context` có hai lớp:
- **Shared Context** (`shared/`): đúng cho mọi project của ASTEC: tổng quan, domain nghiệp vụ, kiến trúc hệ thống,
  thuật ngữ, tiêu chuẩn chung, hướng dẫn làm việc với khách hàng.
- **Project Context** (`projects/<project>/`): riêng từng subteam hoặc project (`autofocus`, `tl3-tl4`, `ai`).

Workflow tự đọc context cần thiết. Ví dụ `testgen` đưa `shared/common-standards.md` và `shared/glossary.md`
vào context cho subagent; context riêng của project được khai báo trong `project.yaml` (`context_files`).
Cách đóng góp context: xem [ASTEC-Context/README.md](ASTEC-Context/README.md).

## Bắt đầu

1. `git pull`.
2. Cài phần code của workflow cần dùng (một lần), xem hướng dẫn của từng workflow. Với `testgen`: mục 1 của
   [docs/guides/testgen.md](ASTEC-Agent-Workflows/docs/guides/testgen.md). Với `runtc`: chạy `setup.ps1` một lần, xem
   [docs/guides/runtc.md](ASTEC-Agent-Workflows/docs/guides/runtc.md).
3. Mở Claude Code tại thư mục này: `claude`.
   - Chấp nhận **trust** thư mục. Chỉ khi đã trust, quyền trong `.claude/settings.json` mới có hiệu lực.
   - Chấp nhận cài marketplace `astec` và các plugin khi được hỏi.

Lưu ý: trên Windows, Claude Code lưu trust theo đường dẫn có phân biệt hoa thường. VS Code và terminal có thể
cần trust riêng (`d:/ASTEC-Workspace` và `D:/ASTEC-Workspace`). `tgkit doctor` báo trường hợp này.

## Bật / tắt plugin

Plugin bật cho cả nhóm qua `enabledPlugins` trong `.claude/settings.json`. Mỗi người có thể bật/tắt riêng cho mình
mà không ảnh hưởng người khác.

| Muốn | Cách |
|---|---|
| Xem plugin đã cài và trạng thái | `claude plugin list`, hoặc lệnh `/plugin` trong Claude Code |
| Tắt **chỉ cho mình**, trong workspace này | `claude plugin disable testgen@astec --scope local` |
| Bật lại cho mình | `claude plugin enable testgen@astec --scope local` |
| Tắt / bật **cho cả nhóm** | `claude plugin disable testgen@astec --scope project` (hoặc `enable`), rồi commit `.claude/settings.json` |
| Cài khi chưa có | `claude plugin install testgen@astec --scope project` |

- `--scope local` ghi vào `.claude/settings.local.json`: file cá nhân, **không commit**. Giá trị ở đây ghi đè `.claude/settings.json`.
- `--scope project` ghi vào `.claude/settings.json`, file dùng chung của cả nhóm. Chỉ đổi khi cả nhóm cần.
- Thay đổi có hiệu lực từ phiên Claude Code tiếp theo. Nếu đang mở phiên, thoát ra rồi mở lại.
- Tắt plugin thì mất lệnh `/testgen:...`, các subagent `testgen:*` và hook của plugin. Thư mục run và kết quả đã sinh vẫn còn.

## Thêm workflow mới

1. Tạo plugin trong `ASTEC-Agent-Workflows/plugins/<tên>/`, theo cấu trúc của `plugins/testgen/`
   (`.claude-plugin/plugin.json`, `skills/`, `agents/`, `hooks/`).
2. Thêm plugin vào `ASTEC-Agent-Workflows/.claude-plugin/marketplace.json`.
3. Thêm `"<tên>@astec": true` vào `enabledPlugins` trong `.claude/settings.json`, cùng các quyền mà workflow cần.
4. Viết hướng dẫn trong `ASTEC-Agent-Workflows/docs/guides/` và thêm một dòng vào bảng Workflow ở trên.
