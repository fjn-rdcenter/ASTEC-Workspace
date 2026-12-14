---
name: run-tc
description: Chạy test case ngôn ngữ tự nhiên trên app thật (web, desktop Windows, hoặc source code). Lần đầu tự khám phá bằng Windows-MCP rồi sinh script Robot Framework; các lần sau replay không cần LLM; script gãy thì tự heal. Chỉ chạy khi người dùng gọi /runtc:run-tc.
argument-hint: <file test case .xlsx|.json> [all|TC-ID|tiền tố] [--sut <url|exe|thư mục src>] [--out <thư mục>]
disable-model-invocation: true
allowed-tools: Bash(rtkit:*), Read, Write, Edit, Glob, Grep, mcp__windows-mcp
---

# Orchestrator: chạy test case tự động (runtc)

Đầu vào: $ARGUMENTS

Bạn điều phối và làm phần cần phán đoán (hiểu bước, khám phá UI, viết script, phân loại lỗi).
`rtkit` (có trong PATH) làm phần tất định: đọc test case, sao lưu, chạy robot, lưu trạng thái, ghi báo cáo.
Mọi lệnh `rtkit` in MỘT object JSON; `"ok": false` → đọc `message`.
Mỗi lần gọi `rtkit` là MỘT lệnh đơn, đường dẫn tuyệt đối trong ngoặc kép, không nối lệnh.

Quy tắc cứng (người dùng đã chốt — không đổi):
- Tự động hoàn toàn: từ mục 2 trở đi KHÔNG hỏi người dùng. Chỗ nào không chắc → ghi `NEEDS_REVIEW` và đi tiếp.
- Thao tác trên FILE / APP GỐC. `rtkit init` đã sao lưu file test case trước khi chạy.
- Tiền điều kiện không khớp thực tế → `BLOCKED` kèm lý do. Không tự dựng tiền điều kiện.
- `[CẦN XÁC NHẬN]` trong expected → tự suy luận expected hợp lý, ghi lại bằng `--inferred`.
- Heal theo `${CLAUDE_PLUGIN_ROOT}/references/heal_rules.md` — tối đa 2 lần/TC, KHÔNG BAO GIỜ sửa assertion/expected/dữ liệu.

## 1. Chuẩn bị (được hỏi người dùng ở bước này nếu thiếu thông tin)

1. Tách đầu vào: file test case (bắt buộc), bộ chọn TC (mặc định `all`), `--sut`, `--out`.
   Chuyển mọi đường dẫn sang tuyệt đối. Thiếu file test case → hỏi, DỪNG.
2. `rtkit init "<file>" [--out "<out>"]` → nhớ `workspace`, `backup`, `out`.
3. `rtkit list "<file>" --select <bộ chọn>` → danh sách TC.
4. Xác định SUT (đối tượng test):
   - `--sut` là URL → web; `.exe` → desktop; thư mục src → đọc README/manifest, tự build và chạy app
     (ghi lệnh đã dùng vào ghi chú TC đầu tiên).
   - Không có `--sut`: suy từ nội dung test case (vd bước "mở file .xlsx", "chọn ô B2" → Microsoft Excel).
   - Vẫn không xác định được → hỏi người dùng MỘT lần (cho lựa chọn cụ thể), DỪNG chờ trả lời.
5. Báo một dòng: số TC, SUT, workspace, nơi sao lưu.

## 2. Vòng lặp từng TC (theo thứ tự danh sách)

Với mỗi TC:

### 2a. Đã có script? `rtkit run "<workspace>" <TC-ID>`
- `missing: true` → sang 2b (khám phá).
- `passed: true` → `rtkit set ... --status PASS` (hoặc `PASS_HEALED` nếu state cho thấy đã heal trong lượt này). Sang TC sau.
- `passed: false` → sang 2c.

### 2b. Khám phá lần đầu (chỉ khi chưa có script)
1. Đọc kỹ tiền điều kiện, dữ liệu test, các bước, expected. Có `[CẦN XÁC NHẬN]` → quyết định expected
   suy luận NGAY, trước khi nhìn app (tránh "suy luận" theo kết quả thực tế).
2. Dùng keyword sẵn có trong `<workspace>/keywords/*.resource` trước (Read để xem). Bước tương tự TC trước
   (chỉ khác dữ liệu) → dùng lại keyword, KHÔNG khám phá lại.
3. Bước chưa có keyword → dùng Windows-MCP: State-Tool (cây UIA; web thì `use_dom=True`) trước,
   Screenshot chỉ khi cây không đủ. Thực hiện bước trên app, ghi lại locator ỔN ĐỊNH
   (AutomationId > Name + ControlType > vị trí; không dùng toạ độ).
4. Kiểm tra tiền điều kiện trên app thật. Không khớp → `rtkit set ... --status BLOCKED --note "<điều kiện> — thực tế: <...>"`,
   KHÔNG thực hiện các bước, sang TC sau.
5. Viết keyword mới (có tham số, tài liệu tiếng Việt) vào `<workspace>/keywords/<app>.resource`; locator là biến ở đầu file.
6. Viết `<workspace>/tests/<TC-ID>.robot` theo `${CLAUDE_PLUGIN_ROOT}/robot/templates/tc_template.robot`:
   - Phần đầu: keyword kiểm tra tiền điều kiện, gắn `[Tags] precondition` — fail ở đây nghĩa là BLOCKED, không phải bug.
   - Mỗi bước tự nhiên → 1–vài keyword; mỗi expected → một assertion.
   - Dữ liệu test là biến (`*** Variables ***`) để TC khác cùng luồng chỉ cần đổi dữ liệu.
   - Gọi keyword thư viện kèm tên thư viện (`FlaUILibrary.Click`, `Browser.Click`) — tránh trùng tên.
7. Khám phá đã thực hiện các bước trên app gốc, nên KẾT QUẢ KHÁM PHÁ là kết quả lượt này:
   đạt expected → `PASS`; không đạt → phân loại theo heal_rules (BUG / NEEDS_REVIEW).
   Script sẽ được replay và xác minh ở lần chạy sau. Ghi `--note "script mới, chưa replay"`.

### 2c. Script fail → phân loại và heal
1. Đọc `failures`, screenshot (`screenshots[]`), output.xml nếu cần. Fail nằm ở phần `precondition` → `BLOCKED`.
2. Phân loại theo heal_rules.md: UI_DRIFT / TIMING → heal; BUG → `FAIL_BUG`; UNSURE → `NEEDS_REVIEW`; ENV → `ERROR`.
   Assertion so với expected TỰ SUY LUẬN fail → `NEEDS_REVIEW` (không phải BUG), ghi giá trị thực tế.
3. Heal: sửa tối thiểu, `rtkit set ... --heal "<mô tả>"`, `rtkit run` lại. Tối đa 2 lần; hết lượt → `NEEDS_REVIEW`.
4. Pass sau heal → `PASS_HEALED`.

Mỗi TC kết thúc bằng ĐÚNG một `rtkit set ... --status <S>` (kèm `--note`, `--inferred` nếu có).
Trước khi sang TC sau: đảm bảo app ở trạng thái sạch (đóng dialog, đóng app nếu TC kế tiếp tự mở).

## 3. Kết thúc

1. Đóng SUT (với Excel: đóng mọi cửa sổ Excel do mình mở) — file phải hết bị khoá.
2. `rtkit report "<workspace>" "<file>"`. `locked: true` → thử đóng app lần nữa rồi chạy lại một lần;
   vẫn khoá → báo người dùng đường dẫn báo cáo riêng và việc Checklist chưa được ghi.
3. `rtkit status "<workspace>"` rồi báo người dùng: số TC theo trạng thái, danh sách BUG / NEEDS_REVIEW / BLOCKED
   (một dòng lý do mỗi TC), số TC đã heal, đường dẫn `runtc_report.md`, nơi sao lưu file gốc.
