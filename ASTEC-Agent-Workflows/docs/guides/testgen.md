# Hướng dẫn: sinh test case từ BRD/spec bằng plugin `testgen`

Plugin `testgen` đọc BRD/spec và sinh test case có truy vết (requirement, BR/AC, đoạn spec), rồi dừng ở cổng
duyệt để QA duyệt trên Excel. Bản QA đã duyệt (`approved_spec_v<n>.json`) là đầu vào của Phase 2.

Cách hoạt động, tóm tắt: một orchestrator (skill `/testgen:brd-test-design`) giao việc cho các subagent
(phân tích requirement, thiết kế, rà soát, tìm scenario thiếu, đối chiếu giữa các spec). Mọi bước tất định
(đánh ID, kiểm tra output, coverage, gộp kết quả, xuất Excel, cổng duyệt) do lệnh `tgkit` làm. Chi tiết kỹ thuật:
[agentic/README.md](../../workflows/brd-driven-automated-testing-workflow/agentic/README.md).

## 1. Cài đặt lần đầu

Cần: Git, Python 3.10+ (lệnh `python` có trong PATH), Claude Code đã đăng nhập.

Thư mục làm việc là repo `ASTEC-Workspace`, gồm `ASTEC-Agent-Workflows/`, `ASTEC-Context/` và `.claude/settings.json`
(khai báo marketplace nội bộ `astec`, bật plugin `testgen@astec`, cho phép lệnh `tgkit`).

1. Lấy code mới nhất:
   ```powershell
   cd <đường dẫn>\ASTEC-Workspace
   git pull
   ```
2. Tạo venv dùng chung và cài `tgkit` (một lần; làm lại khi `pyproject.toml` đổi dependency):
   ```powershell
   cd ASTEC-Agent-Workflows
   python -m venv .venv
   .venv\Scripts\python -m pip install -e "workflows\brd-driven-automated-testing-workflow\agentic[docs,dev]"
   cd ..
   ```
   macOS/Linux: thay `.venv\Scripts\python` bằng `.venv/bin/python`.
3. Mở Claude Code từ `ASTEC-Workspace`:
   ```powershell
   claude
   ```
   - Chấp nhận **trust** thư mục. Bắt buộc để quyền `Bash(tgkit:*)` trong settings có hiệu lực; không trust thì
     mỗi lệnh `tgkit` sau lượt đầu đều hỏi duyệt.
   - Chấp nhận cài marketplace `astec` và plugin `testgen` khi được hỏi. Nếu không được hỏi:
     `claude plugin install testgen@astec --scope project`.
4. Kiểm môi trường: trong Claude Code nhắn "chạy `tgkit doctor`", hoặc từ terminal:
   `ASTEC-Agent-Workflows\.venv\Scripts\tgkit doctor`. Mỗi mục chưa đạt có `fix` hướng dẫn cách sửa.

## 2. Sinh test case

Trong Claude Code mở từ `ASTEC-Workspace`:

```
/testgen:brd-test-design <file spec...> [--out <thư mục run>] [--spec-id <MÃ>]
/testgen:brd-test-design <project.yaml> [--out <thư mục run>]
```

- **Một spec:** truyền một hoặc nhiều file (`.md`, `.txt`, `.docx`, `.pdf`, ảnh wireframe) của CÙNG một spec.
  `--spec-id LOGIN` thêm mã spec vào mọi ID (`REQ-LOGIN-...`).
- **Nhiều spec (project):** một file `project.yaml`, ví dụ
  [evaluation/samples/project_sample.yaml](../../evaluation/samples/project_sample.yaml): mã spec, file của
  từng spec, `depends_on`, `context_files` (tổng quan hệ thống, vai trò chung). Các spec chạy song song, rồi
  được đối chiếu với nhau (liên kết chéo, luồng E2E, mâu thuẫn).
- **Thư mục run:** mặc định `ASTEC-Agent-Workflows/workflows/brd-driven-automated-testing-workflow/agentic/runs/<tên spec>`
  (không commit). Phải nằm trong `ASTEC-Workspace`.
- **Thời gian và chi phí tham khảo** (đo trên `evaluation/samples`): một spec khoảng 15–20 phút; project 2 spec
  khoảng 40 phút, khoảng 3,4 USD (orchestrator sonnet, subagent haiku).
- Trong lúc chạy, orchestrator báo tiến độ từng lượt. Không cần thao tác gì đến khi nó dừng ở cổng duyệt.

Kết thúc, orchestrator báo bảng tổng hợp (requirement, test case, finding, BR/AC được phủ, gap, câu hỏi mở),
đường dẫn `testcases.xlsx` và các điều kiện duyệt chưa đạt.

**Chạy lại** cùng `--out` (hoặc `/testgen:brd-test-design <thư mục run>`): việc đã xong được giữ nguyên. Sửa spec,
`plugins/testgen/references/test_design_rules.md`, `ASTEC-Context/shared/` hay chỉ dẫn subagent thì chỉ phần bị
ảnh hưởng chạy lại.

## 3. Duyệt (QA)

1. Mở `testcases.xlsx` trong thư mục run. Điền các **cột màu vàng**:
   | Sheet | Cột | Ghi chú |
   |---|---|---|
   | TestCases | Trạng thái duyệt (Đã duyệt / Cần sửa / Loại bỏ), Ghi chú QA lead | Được sửa nội dung case, thêm dòng case mới; xóa dòng = loại bỏ |
   | OpenQuestions | Trả lời (BA) | Mọi câu hỏi mở phải có trả lời |
   | Coverage | Quyết định QA (Chấp nhận bỏ qua / Đã bổ sung TC) | Cho mọi gap major |

   Các sheet khác (Summary, Requirements, Checklist, Traceability, ReviewFindings) để tham khảo.
2. Lưu file, rồi nhắn Claude "import kết quả duyệt" (hoặc `tgkit import <thư mục run>`). Lỗi trong file được liệt kê
   theo dòng; khi có lỗi thì không có gì được import.
3. Còn điều kiện chưa đạt: sửa tiếp trong Excel rồi import lại. Cần file Excel điền sẵn kết quả đã import:
   "xuất lại Excel" (`tgkit export`).
4. Đạt hết: nhắn rõ "duyệt, người duyệt: <tên>" (hoặc `tgkit approve <thư mục run> --by "<tên>"`). Claude không
   tự duyệt khi chưa có yêu cầu rõ ràng và tên người duyệt.

Điều kiện duyệt:
1. đã import, và kết quả AI (`bundle.json`) không đổi sau lần import;
2. mọi spec chạy xong;
3. không còn case chưa duyệt hoặc "Cần sửa", và có ít nhất một case được duyệt;
4. case đã duyệt không còn `[CẦN XÁC NHẬN]` trong kết quả mong đợi;
5. mọi câu hỏi mở có trả lời;
6. gap major được xử lý. BR/AC chưa phủ được tính lại trên các case ĐÃ DUYỆT: chỉ hết khi thật sự có case phủ,
   hoặc QA chọn "Chấp nhận bỏ qua". Khi chưa duyệt case nào, mọi BR/AC đều hiện là gap: chuyện bình thường.

Kết quả: `approved/approved_spec_v<n>.json` (+ `.xlsx`, `_checklist.md`). Không bao giờ bị ghi đè; duyệt lại sau
khi sửa tạo version mới, nội dung không đổi thì không tạo.

**Nguyên tắc:** kết quả mong đợi chỉ lấy từ BRD/spec/business rules đã xác nhận, không lấy theo hành vi hiện tại
của source code. Chỗ spec chưa rõ, AI ghi `[CẦN XÁC NHẬN]` và tạo câu hỏi mở: hỏi BA, đừng đoán.

## 4. Xử lý sự cố

| Hiện tượng | Cách xử lý |
|---|---|
| `tgkit` báo "Chưa cài tgkit trong .../.venv" | Làm bước 1.2 |
| Mỗi lệnh `tgkit` đều hỏi duyệt | Workspace chưa trust, hoặc thiếu `Bash(tgkit:*)` trong `.claude/settings.json`. Chạy `tgkit doctor` |
| `doctor`: "chỉ trust dạng ['d:/...']" | VS Code và terminal lưu trust theo hai key khác nhau (`d:/` và `D:/`). Mở `claude` từ terminal trong `ASTEC-Workspace` một lần và chấp nhận trust |
| `claude -p` (không tương tác) hỏi quyền | Thêm `--allowedTools "Bash(tgkit:*)"` |
| `/testgen:...` không có | Plugin chưa cài/bật: `claude plugin install testgen@astec --scope project`, rồi mở lại Claude Code |
| Orchestrator dừng với `error` "Task ... bị từ chối 3 lần" | Xem lỗi trong thông báo (thường do spec mơ hồ hoặc quá dài). Sửa nguyên nhân, nhắn "chạy `tgkit reset <thư mục run>`", rồi gọi lại `/testgen:brd-test-design <thư mục run>` |
| Project: một spec lỗi | Các spec khác vẫn chạy xong; project ở trạng thái `partial`. Xử lý như dòng trên |
| `import` / `export`: "Không ghi được ... hãy đóng file" | Đóng `testcases.xlsx` trong Excel rồi chạy lại |
| "bundle.json đã thay đổi sau lần import" | Run đã chạy lại, kết quả duyệt cũ không còn khớp. `tgkit export` (giữ trạng thái duyệt của các case không đổi), duyệt lại, import |
| Excel bị ghi đè khi chạy lại | Không mất: bản QA đang sửa được sao lưu `testcases.<thời điểm>.bak.xlsx` |
| Chép thư mục run sang máy/thư mục khác thì chạy lại từ đầu | Đúng thiết kế (input pack lưu đường dẫn tuyệt đối). `import`/`export`/`approve` vẫn dùng được |

## 5. Dành cho người bảo trì

- Chỗ để sửa:
  | Muốn đổi | Sửa |
  |---|---|
  | Cách phân tích/thiết kế/rà soát | `plugins/testgen/agents/<agent>.md` |
  | Quy tắc thiết kế test dùng chung | `plugins/testgen/references/test_design_rules.md` |
  | Luồng điều phối | `plugins/testgen/skills/brd-test-design/SKILL.md` |
  | Kiểm tra, ID, coverage, Excel, cổng duyệt | `workflows/brd-driven-automated-testing-workflow/agentic/tgkit/` |
  | Số task song song, số vòng rà soát | `agentic/config.yaml` |
- Sửa file trong plugin có hiệu lực từ phiên Claude Code tiếp theo; run cũ tự chạy lại phần bị ảnh hưởng.
- Test offline (không gọi LLM): `ASTEC-Agent-Workflows\.venv\Scripts\python -m pytest workflows\brd-driven-automated-testing-workflow\agentic`.
- Đo chất lượng sau khi sửa chỉ dẫn: `/testgen:eval <run> --reference <run tham chiếu | approved_testcases.json>`
  (chấm độ phủ chéo) và `tgkit compare <run> --baseline <run>`. Baseline legacy:
  `agentic/tests/baseline/project_sample`. Khi có bộ test case QA đã duyệt, thêm vào `evaluation/golden/` và chấm
  recall với nó.
- Kế hoạch và kết quả các giai đoạn: [docs/plans/testgen-agentic-plan.md](../plans/testgen-agentic-plan.md).
