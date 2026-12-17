# runtc — thiết kế (nguồn sự thật cho người code)

Plugin Claude Code chạy test case ngôn ngữ tự nhiên trên app thật (web / desktop Windows / source code),
lần đầu khám phá bằng Claude + Windows-MCP, các lần sau replay bằng Robot Framework không cần LLM,
gãy thì tự heal. **AI duy nhất là Claude Code** — không công cụ nào gọi LLM/API key riêng.

## Môi trường (đã cài, không cài thêm trong plugin)

- Venv Robot (Python 3.12, cách cài: README của repo, mục runtc) — đã thử với robotframework 7.5.1,
  robotframework-flaui 7.0.0, robotframework-browser 21.1.0. Chỉ định bằng biến môi trường `RUNTC_VENV`.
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
   (b) báo cáo riêng trong `<out>` (mặc định = thư mục chứa file test case).
   Nếu test case/prompt chỉ định chỗ ghi khác thì theo chỉ định.
8. Ghi kết quả vào Excel SAU KHI chạy xong mọi TC và đóng Excel (tránh file lock / ghi đè lẫn nhau).
9. Đối tượng test (SUT) có thể là URL, .exe, hoặc source code (Claude tự build/chạy).
   Ví dụ trong `robot/examples/`: SUT = giao diện Microsoft Excel.

## Bổ sung sau lượt chạy Word 2026-12-15

- Kiểm tra môi trường MỘT lần ở bước chuẩn bị (SUT đang chạy, file output cũ, quyền điều khiển desktop); có vấn đề
  thì hỏi người dùng dọn. Không tự đóng/kill app của người dùng. Lý do: lượt 1 bị BLOCKED cả 15 TC vì một tài liệu đang mở.
- Nhập chữ vào vùng soạn thảo bằng clipboard + Ctrl+V và đọc lại; `Type` của Windows-MCP chỉ cho ô một dòng.
  Lý do: `Type` vào thân tài liệu Word có lúc báo đã gõ mà chữ không vào, và làm caret nhảy chỗ.
- Mỗi TC / nhóm cùng luồng chạy trong subagent `runtc:tc-runner`, tuần tự (chung một desktop). Lý do: token mỗi
  lượt gọi tỷ lệ với độ dài context; chạy hết trong phiên chính tốn 0,5–4 triệu token/TC và tăng dần về cuối.
  Kinh nghiệm về app truyền giữa các subagent qua `<workspace>/app_notes.md`.

## Bổ sung sau lượt chạy Word 2026-12-15 (lần 2, sửa plugin)

- **Chống treo/lặp:** `rtkit run --timeout` (mặc định 600 giây, kill cả cây tiến trình) và `--max-runs` (mặc định 3 lần/TC/lượt).
  Lý do: một script hỏng chạy nền không giới hạn, lặp ~18 phút, ~8,5 triệu token.
- **Script đã kiểm chứng:** `scripts[TC] = {verified, hash}` trong state. `verified` = đã có một lần `run` PASS. Script chưa
  verified mà fail = lỗi script (viết lại), không phải kết luận về app. Quy tắc này thay cho "script mới chưa replay".
- **PASS đáng tin:** `rtkit set --status PASS` cho TC có script mà hash khác hash ở lần `run` đầu của lượt → tự đổi `PASS_HEALED`.
- **Keyword chung** `robot/keywords/desktop.resource` (+ `desktop_foreground.ps1`): đưa app lên trước kèm kiểm foreground,
  ghi ô một dòng bằng UIA rồi đọc lại, đọc clipboard bằng sentinel "-", đặt clipboard kiểm mã trả về.
- **Tiền điều kiện** kiểm trong `[Setup]` của test; `rtkit run` trả `failures[].phase` (setup|body|teardown); fail ở setup → BLOCKED.
- **Số liệu:** mỗi `rtkit set` là một lần thử (`attempts_log`), usage/seconds của TC = tổng các lần (trước đây bị ghi đè, mất
  token của vòng lặp). Tổng lượt tính thẳng từ transcript; overhead = tổng − tổng các TC; tách theo loại token và theo model.
- **Không dừng nhầm:** chỉ dừng cả lượt với mã STOP trong danh sách trắng (`USER_DENIED`, `CONTROL_PREEMPTED` 2 lần/TC, `MCP_HANG`).
- **`app_notes.md`:** subagent không ghi; trả dòng `NOTE:`; phiên chính ghi bằng `rtkit note` (chống trùng, ≤ 60 dòng, bỏ quy tắc điều phối).
- **Model theo đơn vị:** đơn vị `script: yes` (viết/heal script, suy luận locator, đọc lỗi Robot) chạy `sonnet`; đơn vị
  `script: no` giữ `haiku` (mặc định của agent) vì chỉ thao tác theo từng bước. Lý do: haiku viết script hỏng ở lượt Word.
- `CONTROL_PREEMPTED`: chưa rõ nguyên nhân; preflight đếm `windows-mcp.exe` (>1 → cảnh báo) và subagent ghi `ControlStatus` vào `--note`.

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
├── skills/run-tc/SKILL.md    orchestrator: chuẩn bị, kiểm tra môi trường, giao việc, báo cáo
├── agents/tc-runner.md       subagent chạy 1 TC / vài TC lẻ / 1 nhóm cùng luồng (context riêng, tiết kiệm token)
├── references/heal_rules.md  quy tắc phân loại + heal
└── robot/
    ├── keywords/desktop.resource    keyword chung mọi app (foreground, clipboard, ô một dòng, chụp ảnh lỗi)
    ├── keywords/desktop_foreground.ps1   script đưa process lên foreground + kiểm (do desktop.resource gọi)
    ├── keywords/excel.resource      keyword FlaUI cho Excel (import desktop.resource)
    └── templates/                   mẫu test .robot
```

## Workspace mỗi project (do rtkit init tạo, trong <out>/runtc/)

```
<out>/runtc/
├── state.json            trạng thái từng TC (status, attempts, heals, notes, inferred_expected)
├── keywords/             *.resource + *.ps1/*.py phụ trợ (init chép từ robot/keywords/, không đè file đã có)
├── app_notes.md          kinh nghiệm về app (chỉ `rtkit note` ghi)
├── tests/<TC-ID>.robot   một file test / TC
├── screenshots/<TC-ID>/  ảnh bằng chứng, CHỈ cho TC FAIL_BUG / NEEDS_REVIEW / ERROR
└── backup/<timestamp>/   bản sao file gốc
```
Log Robot (output.xml/log.html/report.html) chỉ ghi vào thư mục tạm, đọc lỗi xong là xoá.
Báo cáo: mặc định chỉ trong chat; `rtkit report --save` → MỘT file `<out>/runtc_report.xlsx` + Checklist.

## rtkit — hợp đồng CLI (mọi lệnh in đúng MỘT object JSON, có khoá "ok")

- `rtkit init <testcase_file> [--out DIR] [--mode once|repeat]` → tạo workspace, backup file gốc, trả
  `{ok, out, workspace, backup, tc_count, mode, existing_scripts, existing_scripts_matching}`.
- `rtkit list <testcase_file> [--select ...] [--offset N --limit 150] [--full]` → bản GỌN theo trang:
  `{ok, count, offset, next_offset, tcs:[{id,title,steps,needs_confirmation}], flow_groups:[[TC-ID...]], tcs_in_shared_flows}`.
  `flow_groups` = nhóm TC cùng luồng (bỏ dữ liệu trong ngoặc kép, địa chỉ ô, số), tính trên toàn bộ bộ chọn.
- `rtkit show <testcase_file> <bộ chọn> [--offset N --limit 10]` → chi tiết đầy đủ theo trang:
  `{ok, count, offset, next_offset, tcs:[{id,title,preconditions,test_data,steps:[{n,action,expected}],expected_result,needs_confirmation}]}`.
- `rtkit run <workspace> <TC-ID> [--sut ...] [--timeout 600] [--max-runs 3]` → chạy `robot` cho tests/<TC-ID>.robot, log vào
  thư mục tạm rồi xoá; trả `{ok, tc, passed, timed_out, exit_code, failures:[{test, keyword, phase, message}],
  screenshots:[...], console_tail?, runs, max_runs, verified_before, script_changed_since_last_run, hint?}`
  (ảnh chỉ giữ khi fail, ở screenshots/<TC-ID>/). Không có file .robot → `{ok:true, missing:true}`.
  Quá `--timeout` giây → kill cả cây tiến trình (Windows `taskkill /T /F`), `{ok:true, passed:false, timed_out:true}`.
  Đã đủ `--max-runs` lần cho TC trong lượt → `{ok:false}` bảo ghi `NEEDS_REVIEW`. State: `tcs[TC].runs`, `tcs[TC].first_run_hash`,
  `scripts[TC] = {verified, hash}` (hash = sha256 của tests/<TC>.robot + keywords/*; verified = đã có lần run PASS).
- `rtkit begin <workspace> <TC-ID> [<TC-ID>...]` → đánh dấu bắt đầu TC; token/thời gian từ mốc trước tới đây cộng vào overhead.
  Token đọc từ transcript phiên Claude Code (`CLAUDE_CODE_SESSION_ID`, gồm subagent; `RUNTC_TRANSCRIPT` ghi đè).
- `rtkit set <workspace> <TC-ID> [<TC-ID>...] --status S [--note "..."] [--inferred "..."] [--heal "..."]` → cập nhật
  state.json cho một hoặc nhiều TC. PASS / PASS_HEALED / BLOCKED → xoá ảnh của TC đó.
  Mỗi lệnh `set` thêm một mục vào `tcs[TC].attempts_log[]` (status, started, ended, seconds, usage); `attempts` = số lần,
  `seconds`/`usage` {input, output, cache_read, cache_creation, total_tokens, by_model?} của TC = TỔNG các lần thử.
  Mỗi lần thử tính từ `begin` (hoặc lúc lần thử trước kết thúc) tới lúc set; nhiều TC trong một lệnh → chia đều.
  `--status PASS` cho TC có script mà hash hiện tại ≠ `first_run_hash` → tự đổi `PASS_HEALED`, ghi `heals`
  "script đổi sau lần chạy đầu" và trả `auto_healed:[...]`.
- `rtkit note <workspace> "<dòng>" [...]` → thêm dòng kinh nghiệm về APP vào `app_notes.md`: bỏ tiền tố `NOTE:`, chống trùng,
  từ chối dòng có nội dung điều phối (STOP, subagent, rtkit...), giữ ≤ 60 dòng (bỏ dòng cũ nhất). Trả `{ok, added, skipped, dropped_old, lines}`.
- `rtkit report <workspace> <testcase_file> [--save]` → mặc định KHÔNG ghi file, trả `{ok, mode, total, counts, healed,
  issues:[{id,status,note,screenshots}], saved:false}`. `--save` → ghi `runtc_report.xlsx` và điền Checklist `Đạt (Y/N)`
  vào file gốc (thêm dòng nếu TC chưa có; giữ nguyên định dạng/sheet khác). File bị khoá → `{ok:false, locked:true}`.
- `rtkit status <workspace>` → `{ok, total, counts, run_id, usage:{run_total, tcs, overhead}}`. `run_total` = token trong
  [run_started, last_mark] đọc thẳng từ transcript (kèm `by_model` nếu có); `overhead` = run_total − tổng các TC.
  `report` dùng cùng cách tính (`usage.by_type`, `usage.by_model`).

## Ghi chú thực thi

- Khám phá lần đầu đã thực hiện các bước trên app/file GỐC → kết quả khám phá chính là kết quả lượt đó;
  script mới được replay/xác minh ở lần chạy sau (không replay ngay, vì sẽ thao tác lần 2 lên file gốc). Script chưa có lần
  PASS nào (`verified_before: false`) mà fail = lỗi script, viết lại; chỉ script đã verified mới phân loại UI_DRIFT/BUG.
- Tiền điều kiện kiểm trong `[Setup]` của test (không dùng tag); `parse_output_xml` trả `phase` cho từng failure,
  fail ở `setup` = BLOCKED, không heal.
- `rtkit run` luôn truyền `--variable TESTCASE_FILE:<file test case gốc>` (và `SUT:<--sut>` nếu có).
