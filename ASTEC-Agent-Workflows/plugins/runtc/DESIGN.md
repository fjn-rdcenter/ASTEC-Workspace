# runtc — thiết kế (nguồn sự thật cho người code)

Plugin Claude Code chạy test case ngôn ngữ tự nhiên trên app thật (web / desktop Windows / source code),
lần đầu khám phá bằng Claude + Windows-MCP, các lần sau replay bằng Robot Framework không cần LLM,
gãy thì tự heal. **AI duy nhất là Claude Code** — không công cụ nào gọi LLM/API key riêng.

## Môi trường (đã cài, không cài thêm trong plugin)

- Venv Robot: `D:\Documents\Test\astec-robot\venv` (Python 3.12) — robotframework 7.5.1,
  robotframework-flaui 7.0.0, robotframework-browser 21.1.0, uv. Ghi đè bằng biến môi trường `RUNTC_VENV`.
- Helper `rtkit` cần thêm `openpyxl` trong venv đó (`pip install openpyxl`). Nếu venv chưa có openpyxl,
  `rtkit` báo lỗi JSON rõ ràng hướng dẫn cài.
- Windows-MCP đăng ký scope user (Claude dùng để khám phá / heal).
- Microsoft Excel: `C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE`.

## Lệnh người dùng

`/runtc:run-tc <file test case> [TC-ID | tiền tố nhóm | all] [--sut <url|exe|src dir>] [--out <dir>]`

## Quyết định của user (2026-12-14) — KHÔNG được đổi

1. MỘT lệnh duy nhất, heal tích hợp sẵn, tự động hoàn toàn, không dừng hỏi giữa chừng.
2. Fail → phân loại: UI drift (locator/wait) → tự sửa keyword, chạy lại, tối đa 2 lần/TC;
   app làm sai expected → BUG (không sửa); không chắc → CẦN REVIEW, chạy tiếp.
3. Heal chỉ được sửa locator và chờ; KHÔNG BAO GIỜ sửa expected, assertion, dữ liệu test.
4. `[CẦN XÁC NHẬN]` trong expected: Claude tự suy luận expected hợp lý, đánh dấu "tự suy luận" trong báo cáo.
5. Tiền điều kiện không khớp trạng thái thực tế → BLOCKED kèm lý do, bỏ qua TC (không tự dựng điều kiện).
6. Thao tác trên FILE GỐC (không dùng bản sao). Vì file có thể chưa nằm trong git: trước mỗi lần chạy
   sao lưu file gốc vào `<out>/backup/<YYYYmmdd-HHMMSS>/`.
7. Kết quả ghi CẢ HAI: (a) sheet `Checklist`, cột `Đạt (Y/N)` của file test case (nếu có sheet đó);
   (b) báo cáo riêng trong `<out>` (mặc định = thư mục chứa file test case, vd `tests/result`).
   Nếu test case/prompt chỉ định chỗ ghi khác thì theo chỉ định.
8. Ghi kết quả vào Excel SAU KHI chạy xong mọi TC và đóng Excel (tránh file lock / ghi đè lẫn nhau).
9. Đối tượng test (SUT) có thể là URL, .exe, hoặc source code (Claude tự build/chạy). Với
   `testcases-excel.xlsx` hiện tại, SUT = giao diện Microsoft Excel.

## Trạng thái kết quả

`PASS` | `PASS_HEALED` | `FAIL_BUG` | `NEEDS_REVIEW` | `BLOCKED` | `ERROR`
Checklist `Đạt (Y/N)`: PASS/PASS_HEALED → `Y`; FAIL_BUG → `N`; còn lại → `N/A` + ghi chú ngắn.

## Định dạng file test case (sheet `TestCases`, hàng 1 là header)

`TC ID | Requirement | Tiêu đề | Loại | Ưu tiên | Kỹ thuật | Phủ (BR/AC) | Tiền điều kiện | Dữ liệu test |
Các bước | Kết quả mong đợi | Nguồn | Trạng thái duyệt | Ghi chú QA lead`
- `Các bước`: nhiều dòng, mỗi dòng `N. <action> → <expected>` (phần `→ expected` có thể vắng).
- Sheet `Checklist`: `Module | Requirement | TC ID | Mục kiểm tra | Mong đợi | Đạt (Y/N)` (có thể rỗng).
Đọc theo TÊN cột, không theo vị trí. Cũng hỗ trợ `reviewed_bundle.json` (designs[].test_cases[] với
id/title/preconditions/test_data/steps[{action,expected}]/expected_result).

## Bố cục plugin

```
plugins/runtc/
├── .claude-plugin/plugin.json
├── DESIGN.md                 (file này)
├── README.md
├── bin/rtkit                 bash wrapper → python của RUNTC_VENV chạy scripts/rtkit.py
├── scripts/rtkit.py          CLI tất định (chỉ stdlib + openpyxl), mọi lệnh in JSON ra stdout
├── skills/run-tc/SKILL.md    orchestrator (Claude làm phần phán đoán)
├── references/heal_rules.md  quy tắc phân loại + heal
└── robot/
    ├── keywords/excel.resource      keyword FlaUI cho Excel (dùng chung)
    └── templates/                   mẫu test .robot
```

## Workspace mỗi project (do rtkit init tạo, trong <out>/runtc/)

```
<out>/runtc/
├── state.json            trạng thái từng TC (status, attempts, heals, notes, inferred_expected)
├── keywords/*.resource   keyword sinh ra theo app (copy robot/keywords/excel.resource khi init)
├── tests/<TC-ID>.robot   một file test / TC
├── results/<run-id>/     output.xml, log.html, report.html, screenshot
├── heal_log.jsonl        mỗi lần heal: tc, file, diff tóm tắt, lý do
└── backup/<timestamp>/   bản sao file gốc
```
Báo cáo: `<out>/runtc_report.md` + `<out>/runtc_report.json`.

## rtkit — hợp đồng CLI (mọi lệnh in đúng MỘT object JSON, có khoá "ok")

- `rtkit init <testcase_file> [--out DIR]` → tạo workspace, backup file gốc, trả `{ok, out, workspace, backup, tc_count}`.
- `rtkit list <testcase_file> [--select all|TC-ID|PREFIX]` → `{ok, tcs:[{id,title,preconditions,test_data,steps:[{n,action,expected}],expected_result,needs_confirmation:bool}]}`.
- `rtkit run <workspace> <TC-ID> [--sut ...]` → chạy `robot` cho tests/<TC-ID>.robot với outputdir results/<run-id>/<TC-ID>, trả `{ok, tc, passed:bool, exit_code, output_xml, log_html, failures:[{test, keyword, message}], screenshots:[...]}`. Không có file .robot → `{ok:true, missing:true}`.
- `rtkit set <workspace> <TC-ID> --status S [--note "..."] [--inferred "..."] [--heal "..."]` → cập nhật state.json (tăng attempts khi --heal).
- `rtkit report <workspace> <testcase_file>` → ghi runtc_report.md/json; điền Checklist `Đạt (Y/N)` vào file gốc
  (thêm dòng nếu TC chưa có trong Checklist; giữ nguyên định dạng/sheet khác). File bị khoá → `{ok:false, locked:true}`.
- `rtkit status <workspace>` → tóm tắt đếm theo trạng thái.

## Ghi chú thực thi

- Khám phá lần đầu đã thực hiện các bước trên app/file GỐC → kết quả khám phá chính là kết quả lượt đó;
  script mới được replay/xác minh ở lần chạy sau (không replay ngay, vì sẽ thao tác lần 2 lên file gốc).
- Phần kiểm tra tiền điều kiện trong mỗi `.robot` gắn tag `precondition`; fail ở đó = BLOCKED, không heal.
- `rtkit run` luôn truyền `--variable TESTCASE_FILE:<file test case gốc>` (và `SUT:<--sut>` nếu có).
