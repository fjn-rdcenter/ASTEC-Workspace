# runtc — chạy test case tự động trên app thật

Đưa vào file test case (ngôn ngữ tự nhiên), Claude Code tự chạy trên app thật (web, desktop Windows,
hoặc source code tự build), ghi kết quả. **AI duy nhất là Claude Code**; Robot Framework, FlaUI, Playwright,
Windows-MCP chỉ là công cụ thao tác, không có AI riêng.

```
Mặc định (--once): Claude đọc TC → thao tác app qua Windows-MCP → ghi kết quả (không sinh script)
--repeat lần đầu:  như trên + sinh keyword và test Robot
--repeat lần sau:  rtkit chạy robot (không tốn token)
Gãy:               Claude phân loại → UI đổi thì tự sửa locator (≤2 lần) · app sai thì BUG · không chắc thì CẦN REVIEW
```

## Cài đặt

Một lệnh, chạy trong PowerShell từ thư mục `ASTEC-Workspace/` (thêm `-Web` nếu test web):

```powershell
powershell -ExecutionPolicy Bypass -File ASTEC-Agent-Workflows\plugins\runtc\setup.ps1
```

Script làm gì: xem mục **runtc** trong [README của repo](../../README.md#runtc--chạy-test-case-trên-app-thật).

## Dùng

```
/runtc:run-tc <file test case> [all|TC-ID|tiền tố] [--sut <url|exe|thư mục src>] [--out <thư mục>] [--once|--repeat] [--save]

/runtc:run-tc D:/du-an/testcases.xlsx TC-LOGIN-01
/runtc:run-tc D:/du-an/testcases.xlsx TC-LOGIN               # mọi TC có tiền tố TC-LOGIN
claude -p "/runtc:run-tc D:/du-an/testcases.xlsx all --save"  # không cần mở giao diện, lưu báo cáo
```

Đầu vào: `.xlsx` có sheet `TestCases` (đọc theo tên cột) hoặc `reviewed_bundle.json` của testgen.

## Quy tắc (đã chốt với người dùng)

| Tình huống | Xử lý |
|---|---|
| Tiền điều kiện không khớp thực tế | `BLOCKED` + lý do, không tự dựng điều kiện |
| Expected có `[CẦN XÁC NHẬN]` | Claude tự suy luận, ghi rõ "tự suy luận" trong báo cáo |
| Script gãy do UI đổi / chờ chưa đủ | Tự sửa locator/wait, tối đa 2 lần → `PASS_HEALED` |
| App làm sai expected | `FAIL_BUG`, không sửa script |
| Không chắc | `NEEDS_REVIEW`, chạy tiếp, không dừng hỏi |
| Heal | KHÔNG BAO GIỜ sửa assertion, expected, dữ liệu test |
| Môi trường chưa sạch (app đang mở, file output cũ) | Kiểm MỘT lần trước khi chạy, hỏi người dùng dọn; không tự đóng app của người dùng |
| Nhập chữ vào tài liệu/ô soạn thảo | Dán từ clipboard rồi đọc lại; `Type` chỉ dùng cho ô một dòng trong dialog |
| Script treo / lặp | `rtkit run` có `--timeout` (600 giây, kill cả cây tiến trình) và `--max-runs` (3 lần/TC/lượt); không chạy nền |
| Script chưa từng PASS mà fail | Lỗi script (viết lại), không kết luận về app; `rtkit run` trả `verified_before` |
| PASS nhưng script đổi sau lần chạy đầu | `rtkit set` tự đổi thành `PASS_HEALED` |
| Subagent muốn dừng cả lượt | Chỉ khi mã STOP thuộc `USER_DENIED` / `CONTROL_PREEMPTED` (2 lần/TC) / `MCP_HANG`; lý do khác → `ERROR` cho TC đó, chạy tiếp |
| Chạy từng TC | Mỗi TC (hoặc nhóm cùng luồng) chạy trong một subagent `runtc:tc-runner` riêng để tiết kiệm token |

Chạy trên **file/app gốc**. Trước mỗi lần chạy, file test case được sao lưu vào `<out>/runtc/backup/<thời điểm>/`.
Lần chạy sau có thể ra `BLOCKED` vì lần trước đã đổi dữ liệu (vd ô B2 không còn trống) — khôi phục từ backup để chạy lại sạch.

## Kết quả

Mặc định kết quả chỉ báo trong chat, không tạo file báo cáo. Muốn lưu: thêm `--save` (hoặc nói "lưu báo cáo"):
- `<out>/runtc_report.xlsx`: MỘT file cho cả lượt (sheet Summary + Results: trạng thái, số lần heal, ghi chú,
  expected tự suy luận, ảnh lỗi từng TC).
- Sheet `Checklist`, cột `Đạt (Y/N)` của file test case: `Y` (PASS, PASS_HEALED) · `N` (FAIL_BUG) · `N/A` (còn lại).

Luôn có trong `<out>/runtc/`: `state.json`, `backup/`, `app_notes.md` (kinh nghiệm về app cho lượt sau), `screenshots/<TC-ID>/` (chỉ TC FAIL_BUG / NEEDS_REVIEW / ERROR).
Chỉ khi sinh script (chế độ repeat): `keywords/`, `tests/<TC-ID>.robot`. Log Robot không được giữ lại.

Lệnh `rtkit` (xem `DESIGN.md`): `init`, `list`, `show`, `run [--timeout N] [--max-runs N]`, `begin`, `set`, `note`, `report [--save]`, `status`.
- `rtkit note "<workspace>" "<dòng>"`: phiên chính ghi kinh nghiệm về app vào `app_notes.md` (subagent chỉ trả dòng `NOTE:`).
- `rtkit set` mỗi lần thêm một lần thử vào `attempts_log`; token/thời gian của TC là tổng các lần thử; tổng lượt tính thẳng
  từ transcript, tách theo loại token và theo model.

`<out>` mặc định là thư mục chứa file test case.

## Cấu trúc plugin

Xem `DESIGN.md` (thiết kế và hợp đồng CLI của `rtkit`), `references/heal_rules.md` (phân loại lỗi, heal),
`robot/keywords/desktop.resource` (keyword chung mọi app: foreground có kiểm, clipboard, ô một dòng; kèm `desktop_foreground.ps1`),
`robot/keywords/excel.resource` (keyword FlaUI cho Excel), `robot/templates/tc_template.robot` (tiền điều kiện trong `[Setup]`).

## Chạy test của plugin

```
"<python của venv Robot>" -I -m unittest discover -s tests     # RUNTC_ROBOT_PYTHON = python có robot (mặc định python đang chạy test)
"<python của venv Robot>" -m robot --dryrun --outputdir <thư mục tạm> robot/examples/TC-EXCELEDIT-01.robot
```

## Giới hạn

- App không lộ cây UI Automation (tự vẽ, một số app Delphi/Java, Citrix) → FlaUI và Windows-MCP đều khó dùng;
  cần bổ sung thư viện nhận diện bằng ảnh (chưa có trong plugin).
- Khám phá lần đầu đã thao tác trên app gốc nên kết quả lần đầu đến từ khám phá; script mới được xác minh ở lần chạy sau.
