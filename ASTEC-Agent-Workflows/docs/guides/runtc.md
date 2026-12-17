# Hướng dẫn: chạy test case trên app thật bằng plugin `runtc`

Plugin `runtc` đọc file test case viết bằng ngôn ngữ tự nhiên, rồi để Claude Code tự thao tác trên app thật
(desktop Windows, hoặc web) và ghi kết quả từng TC. Chi tiết kỹ thuật, quy tắc heal và hợp đồng lệnh `rtkit`:
[plugins/runtc/README.md](../../plugins/runtc/README.md) và [plugins/runtc/DESIGN.md](../../plugins/runtc/DESIGN.md).

## 1. Cài đặt lần đầu

Cần: Windows 10/11, Claude Code đã đăng nhập. Không cần quyền admin.

1. Lấy code mới nhất trong `ASTEC-Workspace/` (`git pull`).
2. Chạy một lệnh trong PowerShell, từ thư mục `ASTEC-Workspace/`:
   ```powershell
   powershell -ExecutionPolicy Bypass -File ASTEC-Agent-Workflows\plugins\runtc\setup.ps1          # chỉ app desktop Windows
   powershell -ExecutionPolicy Bypass -File ASTEC-Agent-Workflows\plugins\runtc\setup.ps1 -Web     # desktop + web (thêm khoảng 1 GB)
   ```
   Script cài [uv](https://docs.astral.sh/uv/) (uv tự lo Python), tạo venv `%USERPROFILE%\runtc-venv` có
   robotframework, robotframework-flaui và openpyxl, đặt biến `RUNTC_VENV`, và đăng ký Windows-MCP (để Claude
   nhìn và điều khiển desktop). Plugin `runtc@astec` được bật cho cả nhóm qua `.claude/settings.json`, script
   không cài riêng. Chạy lại script không sao, phần nào đã có thì giữ nguyên.
3. Mở lại Claude Code tại `ASTEC-Workspace/`. Khi được hỏi, chấp nhận **trust** thư mục và cài marketplace `astec`.

## 2. Dùng

```
/runtc:run-tc <file test case> [all|TC-ID|tiền tố] [--sut <url|exe|thư mục src>] [--out <thư mục>] [--once|--repeat] [--save]

/runtc:run-tc D:/du-an/testcases.xlsx TC-LOGIN-01
/runtc:run-tc D:/du-an/testcases.xlsx TC-LOGIN                 # mọi TC có tiền tố TC-LOGIN
claude -p "/runtc:run-tc D:/du-an/testcases.xlsx all --save"    # không cần mở giao diện, lưu báo cáo
```

- Đầu vào: `.xlsx` có sheet `TestCases` (đọc theo tên cột), hoặc `reviewed_bundle.json` của testgen.
- Mặc định chạy một lần (`--once`): Claude thao tác trực tiếp, không sinh script.
- `--repeat`: lần đầu sinh script Robot; các lần sau chạy lại bằng `rtkit`, không tốn token.
- Trước khi chạy: đóng app cần test và dọn file output cũ. Trong lúc chạy không dùng chuột hay bàn phím,
  vì sẽ làm ngắt thao tác. Clipboard cũng bị ghi đè.

## 3. Kết quả

Các trạng thái: `PASS`, `PASS_HEALED`, `FAIL_BUG`, `BLOCKED`, `NEEDS_REVIEW`, `ERROR`.

- Mặc định kết quả chỉ hiện trong chat, không tạo file.
- Thêm `--save` (hoặc nói "lưu báo cáo") để ghi `<out>/runtc_report.xlsx`, và điền cột `Đạt (Y/N)` ở sheet
  `Checklist` của file test case: `Y` (PASS, PASS_HEALED), `N` (FAIL_BUG), `N/A` (còn lại).
- Kết quả và backup nằm trong `<out>/runtc/`, thư mục này đã nằm trong `.gitignore`, không commit.
  `<out>` mặc định là thư mục chứa file test case.
- File test case gốc được sao lưu vào `<out>/runtc/backup/` trước mỗi lần chạy. Nếu lần chạy sau báo `BLOCKED`
  vì lần trước đã đổi dữ liệu, khôi phục từ backup rồi chạy lại.

## 4. Xử lý sự cố

| Triệu chứng | Cách xử lý |
|---|---|
| `/runtc:...` không có | Plugin chưa được bật: mở lại Claude Code tại `ASTEC-Workspace/`, chấp nhận cài marketplace `astec` khi được hỏi |
| Lệnh `rtkit` không tìm thấy | Plugin chưa đúng, hoặc phiên mở trước khi cài: thoát Claude Code, mở lại |
| Thiếu `RUNTC_VENV` hoặc robot | Chạy lại `setup.ps1`, rồi mở lại Claude Code |
| Windows-MCP không điều khiển được desktop | Chạy lại `setup.ps1` (đăng ký lại Windows-MCP), kiểm tra `claude mcp list` |
| TC báo `BLOCKED` về môi trường | Đóng app đang mở hoặc dọn file output cũ, rồi chạy lại |
| App không lộ cây UI (app tự vẽ, Citrix, một số Delphi/Java) | Giới hạn của plugin hiện tại, xem mục Giới hạn trong [plugins/runtc/README.md](../../plugins/runtc/README.md) |
