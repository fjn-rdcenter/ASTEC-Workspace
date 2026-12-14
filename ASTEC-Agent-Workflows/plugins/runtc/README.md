# runtc — chạy test case tự động trên app thật

Đưa vào file test case (ngôn ngữ tự nhiên), Claude Code tự chạy trên app thật (web, desktop Windows,
hoặc source code tự build), ghi kết quả. **AI duy nhất là Claude Code**; Robot Framework, FlaUI, Playwright,
Windows-MCP chỉ là công cụ thao tác, không có AI riêng.

```
Lần đầu:   Claude đọc TC → thao tác app qua Windows-MCP → sinh keyword + test Robot
Lần sau:   rtkit chạy robot (không tốn token)
Gãy:       Claude phân loại → UI đổi thì tự sửa locator (≤2 lần) · app sai thì BUG · không chắc thì CẦN REVIEW
```

## Cài đặt

1. Môi trường Robot + Windows-MCP: xem `D:\Documents\Test\astec-robot\INSTALL_NOTES.md`.
2. Thêm `openpyxl` vào venv Robot (rtkit dùng để đọc/ghi Excel):
   `D:\Documents\Test\astec-robot\venv\Scripts\python.exe -m pip install openpyxl`
3. Venv đặt chỗ khác → đặt biến môi trường `RUNTC_VENV=<thư mục venv>`.
4. Cài plugin: `claude plugin install runtc@astec --scope project` (hoặc `/plugin` trong Claude Code).

## Dùng

```
/runtc:run-tc <file test case> [all|TC-ID|tiền tố] [--sut <url|exe|thư mục src>] [--out <thư mục>]

/runtc:run-tc tests/result/testcases-excel.xlsx TC-EXCELEDIT-01
/runtc:run-tc tests/result/testcases-excel.xlsx TC-REVIEWFLOW
claude -p "/runtc:run-tc tests/result/testcases-excel.xlsx all"     # không cần mở giao diện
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

Chạy trên **file/app gốc**. Trước mỗi lần chạy, file test case được sao lưu vào `<out>/runtc/backup/<thời điểm>/`.
Lần chạy sau có thể ra `BLOCKED` vì lần trước đã đổi dữ liệu (vd ô B2 không còn trống) — khôi phục từ backup để chạy lại sạch.

## Kết quả

- Sheet `Checklist`, cột `Đạt (Y/N)` của file test case: `Y` (PASS, PASS_HEALED) · `N` (FAIL_BUG) · `N/A` (còn lại).
- `<out>/runtc_report.md` và `.json`: trạng thái, số lần heal, ghi chú, expected tự suy luận từng TC.
- `<out>/runtc/`: `keywords/`, `tests/<TC-ID>.robot`, `results/` (log.html, screenshot), `heal_log.jsonl`, `state.json`.

`<out>` mặc định là thư mục chứa file test case.

## Cấu trúc plugin

Xem `DESIGN.md` (thiết kế và hợp đồng CLI của `rtkit`), `references/heal_rules.md` (phân loại lỗi, heal),
`robot/keywords/excel.resource` (keyword FlaUI cho Excel), `robot/templates/tc_template.robot`.

## Giới hạn

- App không lộ cây UI Automation (tự vẽ, một số app Delphi/Java, Citrix) → FlaUI và Windows-MCP đều khó dùng;
  cần bổ sung thư viện nhận diện bằng ảnh (chưa có trong plugin).
- Khám phá lần đầu đã thao tác trên app gốc nên kết quả lần đầu đến từ khám phá; script mới được xác minh ở lần chạy sau.
