---
name: run-tc
description: Chạy test case ngôn ngữ tự nhiên trên app thật (web, desktop Windows, hoặc source code). Mặc định test MỘT LẦN trực tiếp bằng Windows-MCP (không sinh script); chỉ khi cần chạy lặp lại (người dùng yêu cầu, hoặc nhiều TC cùng luồng chỉ khác dữ liệu) mới sinh script Robot Framework để replay không cần LLM và tự heal. Chỉ chạy khi người dùng gọi /runtc:run-tc.
argument-hint: <file test case .xlsx|.json> [all|TC-ID|tiền tố] [--once|--repeat] [--sut <url|exe|thư mục src>] [--out <thư mục>]
disable-model-invocation: true
allowed-tools: Bash(rtkit:*), Bash(tasklist:*), Agent, Read, Write, Edit, Glob, Grep, mcp__windows-mcp
---

# Orchestrator: chạy test case tự động (runtc)

Đầu vào: $ARGUMENTS

Bạn điều phối và làm phần cần phán đoán (hiểu bước, thao tác UI, viết script khi cần, phân loại lỗi).
`rtkit` (có trong PATH) làm phần tất định: đọc test case, sao lưu, chạy robot, lưu trạng thái, ghi báo cáo.
Mọi lệnh `rtkit` in MỘT object JSON; `"ok": false` → đọc `message`.
Mỗi lần gọi `rtkit` là MỘT lệnh đơn, đường dẫn tuyệt đối trong ngoặc kép, không nối lệnh.
Gọi `rtkit` bằng tool **Bash** (tool PowerShell có thể treo).

Việc chạy từng TC được giao cho subagent `runtc:tc-runner` (mục 2): mỗi subagent bắt đầu với context sạch nên
rẻ token hơn nhiều so với chạy hết trong phiên chính. Phiên chính chỉ chuẩn bị, giao việc, gom kết quả, báo cáo.

Quy tắc cứng (người dùng đã chốt — không đổi):
- Tự động hoàn toàn: từ mục 2 trở đi KHÔNG hỏi người dùng. Chỗ nào không chắc → ghi `NEEDS_REVIEW` và đi tiếp.
- Thao tác trên FILE / APP GỐC. `rtkit init` đã sao lưu file test case trước khi chạy.
- Tiền điều kiện không khớp thực tế → `BLOCKED` kèm lý do. Không tự dựng tiền điều kiện
  (ngoại lệ duy nhất: việc dọn môi trường người dùng đã đồng ý ở mục 1B).
- `[CẦN XÁC NHẬN]` trong expected → tự suy luận expected hợp lý, ghi lại bằng `--inferred`.
- Heal theo `${CLAUDE_PLUGIN_ROOT}/references/heal_rules.md` — tối đa 2 lần/TC, KHÔNG BAO GIỜ sửa assertion/expected/dữ liệu.
- Chỉ làm đúng những gì test case nói. Chỉ đọc/mở file và app mà test case nhắc tới. Kiểm tra môi trường ĐÚNG MỘT LẦN
  ở mục 1B, ngoài ra không tự kiểm tra môi trường. KHÔNG đọc thêm file khác, KHÔNG kiểm tra lại bằng cách thứ hai
  khi `rtkit`/app đã cho câu trả lời.

## 1. Chuẩn bị (được hỏi người dùng ở bước này nếu thiếu thông tin)

1. Tách đầu vào: file test case (bắt buộc), bộ chọn TC (mặc định `all`), `--once`/`--repeat`, `--sut`, `--out`,
   và người dùng có yêu cầu LƯU BÁO CÁO không (`--save`, "lưu báo cáo", "xuất kết quả", "ghi checklist").
   Không nói gì → không lưu (chỉ báo trong chat).
   Chuyển mọi đường dẫn sang tuyệt đối. Thiếu file test case → hỏi, DỪNG.
2. `rtkit list "<file>" --select <bộ chọn>` → danh sách GỌN (id, tiêu đề, số bước, cờ xác nhận) + `flow_groups`
   (nhóm TC cùng luồng, chỉ khác dữ liệu, tính trên TOÀN BỘ TC). Mỗi trang 150 TC: `next_offset` khác null →
   gọi lại với `--offset <next_offset>` cho tới hết. Chi tiết từng TC đọc ở bước 2 bằng `rtkit show`.
3. **Chọn chế độ** (mục 1A) rồi `rtkit init "<file>" --mode <once|repeat> [--out "<out>"]`
   → nhớ `workspace`, `backup`, `out`, `existing_scripts_matching`.
4. Xác định SUT (đối tượng test):
   - `--sut` là URL → web; `.exe` → desktop; thư mục src → đọc README/manifest, tự build và chạy app
     (ghi lệnh đã dùng vào ghi chú TC đầu tiên).
   - Không có `--sut`: suy từ nội dung test case (vd bước "mở file .xlsx", "chọn ô B2" → Microsoft Excel).
   - Vẫn không xác định được → hỏi người dùng MỘT lần (cho lựa chọn cụ thể), DỪNG chờ trả lời.
5. **Kiểm tra môi trường** (mục 1B).
6. Báo một dòng: số TC, chế độ (kèm lý do ngắn), SUT, workspace, nơi sao lưu, kết quả kiểm tra môi trường.
   Dặn người dùng: trong lúc chạy đừng dùng chuột/bàn phím (sẽ ngắt thao tác), và clipboard sẽ bị ghi đè.

### 1A. Chọn chế độ: test một lần (`once`) hay chạy lặp lại (`repeat`)

Mặc định là **`once`**: thao tác trực tiếp trên app, ghi kết quả, KHÔNG sinh script.
Sinh script chỉ đáng khi script được chạy lại nhiều lần (chi phí viết + sửa script lớn hơn làm trực tiếp một lần).

Chọn `repeat` khi có MỘT trong các dấu hiệu sau (xét theo thứ tự):
1. Người dùng chỉ định: `--repeat`, hoặc nói "regression", "chạy lại mỗi bản build", "dùng lại", "CI", "chạy định kỳ".
   (`--once` hoặc "chỉ test một lần" → `once`, bỏ qua các dấu hiệu dưới.)
2. Test case tự nói sẽ lặp lại: tiêu đề/bước có "regression", "smoke", "chạy hằng ngày/mỗi release".

Ngoài ra, xét riêng từng TC, kể cả khi chế độ là `once`:
- TC đã có script trong workspace (`existing_scripts_matching` > 0, `rtkit run` không trả `missing`)
  → replay script (rẻ hơn làm lại bằng tay).
- Nhóm trong `flow_groups` có **từ 5 TC trở lên** (cùng luồng, chỉ khác dữ liệu) → viết MỘT script có biến dữ liệu
  cho nhóm đó (subagent làm theo mục 3 của `agents/tc-runner.md`); các TC khác vẫn làm trực tiếp.

Không có dấu hiệu nào → `once`. Không hỏi người dùng để chọn chế độ.

### 1B. Kiểm tra môi trường một lần (được hỏi người dùng)

Mục đích: tách lỗi MÔI TRƯỜNG (người dùng sửa trong vài giây) khỏi tiền điều kiện của từng TC, để không phải
BLOCKED cả bộ chỉ vì một cửa sổ đang mở hay file cũ còn sót.

1. Lấy tiền điều kiện chung: `rtkit show "<file>" <bộ chọn> --limit 3`. Chỉ đọc phần tiền điều kiện, không đọc bước.
2. Kiểm ĐÚNG những điều sau, mỗi thứ một lần, không mở thêm gì:
   a. SUT đã chạy chưa: `Process list` theo tên exe (vd `WINWORD`, `EXCEL`). Tiền điều kiện đòi app sạch
      ("không có tài liệu nào mở"...) mà app đang chạy → vấn đề. Chỉ lấy tiêu đề cửa sổ (WaitFor/Snapshot nhẹ)
      để nêu tên tài liệu cho người dùng, KHÔNG đọc nội dung.
   b. Thư mục output mà test case nhắc tới (nếu có): tồn tại chưa, có file cũ không (`ls` bằng Bash).
      File cũ trùng tên với file TC sẽ tạo sẽ gây hộp thoại ghi đè; file khoá `~$*` nghĩa là có tài liệu còn mở.
   c. Quyền điều khiển desktop: `ControlStatus` (`enabled: true`, `uia_worker.busy: false`).
   d. Đếm tiến trình `windows-mcp.exe` (Bash: `tasklist /FI "IMAGENAME eq windows-mcp.exe"`). Nhiều hơn 1 → CẢNH BÁO người
      dùng trong báo cáo preflight (có thể do phiên Claude khác đang giữ điều khiển và gây `CONTROL_PREEMPTED`); chỉ cảnh
      báo, không hỏi, không kill.
3. Không có vấn đề → đi tiếp, KHÔNG hỏi.
4. Có vấn đề → hỏi người dùng MỘT lần (AskUserQuestion), nêu từng vấn đề cụ thể (tên app, tên tài liệu, tên file).
   Lựa chọn:
   - **"Tôi tự đóng/dọn rồi chạy tiếp"** (khuyến nghị): chờ người dùng trả lời xong, kiểm lại một lần.
   - **"Claude dọn file output cũ"** (chỉ có khi vấn đề là file cũ): CHUYỂN (không xoá) các file đó vào
     `<workspace>/backup/<run_id>/output_prev/` rồi kiểm lại.
   - **"Chạy luôn"**: TC phụ thuộc điều kiện đó sẽ bị `BLOCKED` như bình thường.
   KHÔNG BAO GIỜ tự đóng hoặc kill app của người dùng (có thể mất dữ liệu chưa lưu); việc đó luôn để người dùng làm.
5. Kiểm lại vẫn không khớp → ghi `BLOCKED` cho mọi TC phụ thuộc điều kiện đó bằng MỘT lệnh
   `rtkit set "<ws>" TC-1 TC-2 ... --status BLOCKED --note "<điều kiện> — thực tế: <...>"` (gọi `rtkit begin` với
   cùng danh sách TC ngay trước đó), rồi chạy các TC còn lại.
6. Ghi tóm tắt kết quả kiểm tra (vd "không có Word mở; output đã chuyển 3 file cũ") để đưa vào brief ở mục 2.

## 2. Giao từng TC cho subagent

1. **Chia đơn vị việc** theo thứ tự danh sách (bỏ các TC đã `BLOCKED` ở 1B):
   - Mỗi nhóm trong `flow_groups` (cùng luồng, chỉ khác dữ liệu) → MỘT đơn vị, tối đa 10 TC/đơn vị
     (dài hơn thì chia), để subagent dùng lại cách làm của TC trước.
   - TC lẻ → mỗi TC một đơn vị. Được gộp tối đa 3 TC lẻ liên tiếp, cùng SUT, mỗi TC ≤ 5 bước, vào một đơn vị.
   - `script: yes` cho đơn vị khi chế độ là `repeat`, khi TC đã có script (`existing_scripts_matching` > 0),
     hoặc khi là nhóm ≥ 5 TC (mục 1A). Còn lại `script: no`.
   - **Chọn model theo đơn vị:** đơn vị `script: yes` (viết/heal script Robot, cần suy luận locator và đọc lỗi) →
     truyền `model: "sonnet"` cho Agent; đơn vị `script: no` → KHÔNG truyền `model` (giữ haiku mặc định của agent).
2. **Giao TUẦN TỰ**, mỗi lần MỘT subagent: công cụ Agent với `subagent_type: "runtc:tc-runner"`,
   `description: "runtc <TC-ID đầu>"`, `prompt` = brief dưới đây. Chờ thông báo subagent xong rồi mới giao đơn vị sau.
   KHÔNG chạy hai subagent cùng lúc (chung một desktop, chuột, clipboard). Trong lúc chờ, không đụng vào desktop.
3. **Brief** (ngắn; KHÔNG dán nội dung TC, subagent tự đọc bằng `rtkit show`):
   ```
   runtc task
   plugin_root: ${CLAUDE_PLUGIN_ROOT}
   file: <file test case, tuyệt đối>
   workspace: <ws>
   tcs: <TC-ID ...>
   mode: <once|repeat>   script: <yes|no>
   sut: <tên app / exe / url; với src: lệnh chạy app>
   app_state: <SUT đã đóng | đang mở: ...>
   preflight: <tóm tắt mục 1B>
   ```
4. **Đo token/thời gian:** subagent tự gọi `rtkit begin`/`rtkit set` cho từng TC. Transcript rtkit đọc có cả
   subagent, nên token của subagent được tính vào TC tương ứng. Phần của phiên chính giữa các TC (giao việc, nhận
   kết quả) tính vào overhead.
5. **Nhận kết quả:** subagent trả mỗi TC một dòng `<TC-ID> | <STATUS> | <lý do> | <ảnh>`, dòng `app_state:` và có thể
   `STOP: <lý do>`. Phiên chính KHÔNG kiểm lại kết quả, KHÔNG đọc transcript của subagent.
   - TC trong đơn vị không có dòng kết quả, và subagent không báo `STOP` (subagent lỗi giữa chừng) →
     `rtkit set "<ws>" <TC> --status ERROR --note "subagent không trả kết quả: <...>"`. Trước đơn vị sau, kiểm
     `Process list` và đóng cửa sổ SUT do lượt chạy mở (không lưu).
   - Có `STOP: <mã>: ...`: CHỈ dừng cả lượt khi mã thuộc danh sách trắng: `USER_DENIED` (người dùng từ chối lệnh),
     `CONTROL_PREEMPTED` (bị ngắt 2 lần trong một TC), `MCP_HANG` (Windows-MCP treo). Dừng → KHÔNG giao tiếp, sang mục 3
     với các TC đã có kết quả; các TC chưa chạy báo là "chưa chạy".
     Lý do khác (hoặc không có mã) → KHÔNG dừng: TC đang dở mà chưa có kết quả thì ghi
     `rtkit set "<ws>" <TC> --status ERROR --note "subagent dừng không thuộc danh sách trắng: <lý do>"`, rồi giao đơn vị sau.
   - `app_state` dùng làm `app_state` của brief đơn vị sau.
6. **Không có công cụ Agent** (phiên không cho phép subagent): tự làm theo `${CLAUDE_PLUGIN_ROOT}/agents/tc-runner.md`
   ngay trong phiên chính, lần lượt từng đơn vị, vẫn giữ quy tắc nhập chữ ở mục 4 của file đó.

7. **Kinh nghiệm về app:** subagent KHÔNG ghi `app_notes.md`; nó trả các dòng `NOTE: <kinh nghiệm>` trong kết quả.
   Sau mỗi đơn vị, phiên chính rà các dòng đó: chỉ giữ kinh nghiệm về APP (cách mở, phím tắt, locator, bẫy); bỏ quy tắc
   điều phối/dừng/giao việc và dòng không đáng tin. Mỗi dòng giữ lại ghi bằng một lệnh
   `rtkit note "<workspace>" "<dòng>"` (tự chống trùng, giữ file ≤ 60 dòng, từ chối dòng có nội dung điều phối).
   Subagent sau và lượt sau đọc `app_notes.md` để không phải khám phá lại.
8. **Script đã kiểm chứng:** `rtkit run` trả `verified_before` (script đã từng PASS chưa). Script chưa verified mà fail là
   lỗi script (viết lại), không phải kết luận về app. `rtkit run` có `--timeout` (mặc định 600 giây, kill cả cây tiến
   trình) và `--max-runs` (mặc định 3/TC/lượt); `rtkit set ... --status PASS` tự đổi thành `PASS_HEALED` nếu script đã đổi
   sau lần run đầu của lượt. Subagent phải tuân theo `agents/tc-runner.md` mục 3 (không chạy nền, đọc lỗi trước khi chạy lại).

## 3. Kết thúc

1. Đóng SUT nếu `app_state` cuối cùng còn mở (với Excel: đóng mọi cửa sổ Excel do lượt chạy mở) — file phải hết bị khoá.
   `ControlStatus release=true`.
2. Báo cáo:
   - Mặc định (người dùng không yêu cầu lưu): `rtkit report "<workspace>" "<file>"` → KHÔNG tạo file nào,
     chỉ trả tóm tắt để báo trong chat.
   - Người dùng yêu cầu lưu: `rtkit report "<workspace>" "<file>" --save` → ghi ĐÚNG một file
     `runtc_report.xlsx` (sheet Summary + Results, cạnh thư mục `runtc`) và điền sheet Checklist của file test case.
     `locked: true` → đóng app rồi chạy lại một lần; vẫn khoá → báo người dùng.
3. Báo người dùng trong chat: chế độ, số TC theo trạng thái, danh sách FAIL_BUG / NEEDS_REVIEW / BLOCKED / ERROR
   (một dòng lý do mỗi TC, kèm đường dẫn ảnh lỗi nếu có), số TC đã heal, nơi sao lưu file gốc,
   và đường dẫn `runtc_report.xlsx` nếu đã lưu.
   Kèm bảng thời gian/token từ `per_tc` + `usage` của `rtkit report`: mỗi TC (giây, token, % token của lượt),
   tổng thời gian, tổng token, overhead (tổng lượt tính thẳng từ transcript; overhead = tổng − tổng các TC; `usage.by_type`
   tách input/output/cache, `usage.by_model` tách theo model nếu transcript có). Bộ lớn (> 30 TC): chỉ in 10 TC tốn nhất + tổng, phần còn lại ở file khi `--save`.
   Nói rõ: % là trên tổng token của lượt chạy, KHÔNG phải % hạn mức gói (xem bằng `/usage`).

Những gì còn lại trên đĩa sau một lượt: `runtc/state.json` (để chạy tiếp khi bị ngắt), `runtc/backup/` (bản sao file
gốc), `runtc/screenshots/<TC>/` (chỉ TC lỗi), `runtc/app_notes.md` (kinh nghiệm về app, ghi bằng `rtkit note`), `runtc/keywords` + `runtc/tests` (chỉ khi có sinh script),
và `runtc_report.xlsx` (chỉ khi `--save`).
