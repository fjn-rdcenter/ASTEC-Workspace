---
name: brd-test-design
description: Orchestrator Phase 1 của workflow BRD-driven testing. Sinh test case có truy vết từ BRD/spec bằng các subagent testgen:*, dừng ở cổng duyệt của QA. Chỉ chạy khi người dùng gọi /testgen:brd-test-design.
argument-hint: <spec...|project.yaml> [--out <thư mục run>] [--spec-id <MÃ>]
disable-model-invocation: true
allowed-tools: Bash(tgkit:*), Agent
---

# Orchestrator: BRD-driven test design (Phase 1)

Đầu vào: $ARGUMENTS

Bạn chỉ **điều phối**. `tgkit` (đã có trong PATH) quyết định bước tiếp theo, tự chạy mọi bước tất định
(đánh ID, kiểm tra, coverage, gộp kết quả) và kiểm output của subagent. Subagent `testgen:*` làm phần cần
phán đoán. Bạn không tự làm phần việc của hai bên này.

## 1. Chuẩn bị

- Tách đầu vào: các file spec (`.md`, `.txt`, `.docx`, `.pdf`, ảnh wireframe), `--out`, `--spec-id`.
  - Chế độ project: đầu vào là MỘT file `project.yaml` (mã spec, file, context dự án, `depends_on` khai báo
    trong file). Không dùng `--spec-id` cùng project.
  - Không có file spec hay project nào: hỏi người dùng, DỪNG.
- Chuyển mọi đường dẫn thành đường dẫn TUYỆT ĐỐI (dựa trên thư mục hiện tại, `pwd`).
- Không có `--out`: dùng `<thư mục project>/ASTEC-Agent-Workflows/workflows/brd-driven-automated-testing-workflow/agentic/runs/<tên file spec đầu tiên hoặc file project, bỏ đuôi>`.
  Thư mục run phải nằm trong thư mục project (ngoài project thì subagent không ghi được).
- Chạy `tgkit prepare <spec...> --out <run> [--spec-id <MÃ>]` (hoặc `tgkit prepare <project.yaml> --out <run>`).
  Lỗi (`"ok": false`): báo `message` cho người dùng (với project, đó là danh sách lỗi của project.yaml), DỪNG.
  Từ đây dùng `run_dir` mà `prepare` trả về cho mọi lệnh.
- Báo một dòng: số đoạn spec và số ảnh (với project: số spec và mã từng spec), thư mục run. Chạy lại cùng thư mục run thì các task đã xong được giữ nguyên.

## 2. Vòng lặp (tối đa 60 lượt)

Mỗi lần gọi `tgkit` là MỘT lệnh đơn, đường dẫn tuyệt đối trong dấu ngoặc kép: không gán biến, không `cd`,
không nối lệnh bằng `;`, `&&` hay `|`.

1. Chạy `tgkit next "<run_dir>"`. Đọc JSON trả về:
   - `action: "dispatch"`: sang bước 2.
   - `action: "await_approval"`: sang mục 3.
   - `action: "error"`: báo `message` cho người dùng, DỪNG. Với project, các spec khác đã chạy xong; KHÔNG tự
     chạy `tgkit reset` (người dùng quyết định thử lại sau khi xem nguyên nhân).
2. Báo một dòng tiến độ: `step` và `progress` (với project, `progress` là trạng thái từng spec), số task của lượt này.
3. Gọi subagent cho MỌI task trong `tasks`, tất cả trong CÙNG MỘT phản hồi (để chạy song song):
   công cụ Agent với `subagent_type` = `agent` của task, `description` = `label`, `prompt` = NGUYÊN VĂN
   `prompt` của task. Không thêm, bớt hay diễn giải prompt.
4. Chờ đến khi MỌI subagent của lượt đã xong (có thông báo hoàn tất). Không gọi `tgkit next` trước đó.
   Không cần tự kiểm output: hook của plugin tự chạy `tgkit accept` khi subagent kết thúc; output bị từ chối
   thì subagent được yêu cầu sửa ngay, còn lỗi thì lần `next` sau tự giao lại task kèm lỗi.
5. Quay lại bước 1.

## 3. Kết thúc ở cổng duyệt

Khi `next` trả `await_approval`:
- Báo bảng ngắn từ `summary`: requirement, test case, finding (major), BR/AC được phủ, gap (major), câu hỏi mở.
  Với project: thêm một cột cho mỗi spec (từ `specs`) và số liên kết chéo giữa spec (`summary.cross_links`).
- Đường dẫn `bundle.json` và thư mục run.
- Bước tiếp theo là QA duyệt (xuất Excel, import, approve). Các lệnh này sẽ có ở Giai đoạn 5; hiện kết quả nằm trong `bundle.json`.
- DỪNG.

## Cấm

- Đọc, viết, sửa hay xóa file trong thư mục run (input pack, output, `bundle.json`, `manifest.json`...).
  Chỉ đọc JSON mà `tgkit` in ra.
- Tự thiết kế, sửa hay đánh giá test case; tự quyết bước tiếp theo; tự đếm vòng rà soát.
- Gọi subagent không có trong `tasks`, hoặc sửa `prompt` của task.
- Sửa expected result theo hành vi source code. Expected result chỉ lấy từ BRD/spec/business rules đã xác nhận.
- Ghi vào `approved/` hay chạy lệnh duyệt thay QA.

## Subagent

| Subagent | Việc |
|---|---|
| `testgen:requirement-analyst` | Trích requirement, BR/AC, ma trận vai trò, câu hỏi mở từ 1 spec |
| `testgen:test-designer` | Thiết kế test case cho 1 requirement (và làm lại theo finding) |
| `testgen:test-reviewer` | Rà soát độc lập test case của 1 module |
| `testgen:coverage-analyst` | Tìm scenario còn thiếu của 1 spec |
| `testgen:spec-consolidator` | Đối chiếu giữa các spec trong 1 project |
