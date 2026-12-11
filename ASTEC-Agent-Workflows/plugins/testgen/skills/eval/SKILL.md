---
name: eval
description: Eval của workflow testgen. Chấm độ phủ chéo giữa một run và bộ tham chiếu (run legacy hoặc golden set) bằng subagent testgen:eval-judge, kèm so sánh chỉ số tất định. Chỉ chạy khi người dùng gọi /testgen:eval.
argument-hint: <thư mục run> --reference <thư mục run tham chiếu | approved_testcases.json> [--out <thư mục eval>]
disable-model-invocation: true
allowed-tools: Bash(tgkit:*), Agent
---

# Orchestrator: eval testgen

Đầu vào: $ARGUMENTS

Bạn chỉ **điều phối**. `tgkit` chia việc, kiểm output của judge và tính mọi tỉ lệ; subagent `testgen:eval-judge`
chỉ phán đoán "cùng ý hay không". Bạn không tự chấm.

## 1. Chuẩn bị

- Tách đầu vào: thư mục run được chấm, `--reference`, `--out`. Thiếu run hoặc `--reference`: hỏi người dùng, DỪNG.
- Chuyển mọi đường dẫn thành đường dẫn TUYỆT ĐỐI (dựa trên `pwd`).
- Không có `--out`: dùng `<thư mục cha của run>/eval-<tên run>-vs-<tên tham chiếu, bỏ đuôi>`.
  Thư mục eval phải nằm trong thư mục project và KHÔNG nằm trong run được chấm.
- Chạy `tgkit eval "<run>" --reference "<tham chiếu>" --out "<eval>"`. Lỗi: báo `message`, DỪNG.
  Từ đây dùng `run_dir` mà lệnh trả về (thư mục eval).

## 2. Vòng lặp (tối đa 30 lượt)

Mỗi lần gọi `tgkit` là MỘT lệnh đơn, đường dẫn tuyệt đối trong dấu ngoặc kép: không gán biến, không `cd`,
không nối lệnh.

1. `tgkit next "<run_dir>"`:
   - `dispatch`: báo một dòng tiến độ (`progress`), rồi gọi subagent cho MỌI task trong `tasks`, tất cả trong
     CÙNG MỘT phản hồi: Agent với `subagent_type` = `agent`, `description` = `label`, `prompt` = NGUYÊN VĂN `prompt`.
     Chờ mọi subagent xong (hook tự kiểm output), rồi quay lại bước 1.
   - `done`: sang mục 3.
   - `error`: báo `message`, DỪNG.

## 3. Kết quả

- Báo `summary` thành bảng: mỗi chiều (`recall`: case của tham chiếu được run phủ; `reverse`: case của run có
  trong tham chiếu) theo spec và tổng.
- Đường dẫn `report_md` (báo cáo đầy đủ: danh sách case bị sót kèm lý do, bảng chỉ số tất định).
- DỪNG. Không tự kết luận ngoài số liệu trong `summary`.

## Cấm

- Đọc, viết, sửa file trong thư mục eval hay run được chấm. Chỉ đọc JSON mà `tgkit` in ra.
- Tự chấm, sửa `prompt` của task, hay gọi subagent không có trong `tasks`.
