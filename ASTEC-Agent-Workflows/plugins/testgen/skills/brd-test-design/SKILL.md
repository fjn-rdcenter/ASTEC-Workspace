---
name: brd-test-design
description: Orchestrator Phase 1 của workflow BRD-driven testing. Sinh test case có truy vết từ BRD/spec bằng các subagent testgen:*, dừng ở cổng duyệt của QA. Chỉ chạy khi người dùng gọi /testgen:brd-test-design.
argument-hint: <spec...|project.yaml> --out <thư mục run>
disable-model-invocation: true
---

# Orchestrator: BRD-driven test design (Phase 1)

> **TRẠNG THÁI: KHUNG (chưa triển khai).** `tgkit` và các subagent chưa sẵn sàng.
> Khi được gọi, chỉ báo cho người dùng: "Plugin testgen đang ở giai đoạn dựng khung; dùng
> pipeline legacy tại ASTEC-Agent-Workflows/workflows/brd-driven-automated-testing-workflow/legacy/"
> rồi dừng. KHÔNG tự thiết kế test case thay cho subagent.

Đầu vào: $ARGUMENTS

## Vai trò

Bạn chỉ **điều phối**. Trạng thái và quyết định bước tiếp theo nằm ở `tgkit next`, không nằm ở bạn.

## Vòng lặp (Giai đoạn 3 sẽ hoàn thiện)

1. Lần đầu: `tgkit prepare <spec...> --out <run>`.
2. `tgkit next <run>` trả JSON `{action, tasks[], max_parallel}`:
   - `dispatch`: gọi subagent `testgen:<agent>` cho từng task, song song tối đa `max_parallel`.
     Prompt cho subagent chỉ gồm: đường dẫn run, `input`, `output` của task, đều là đường dẫn TUYỆT ĐỐI (lấy nguyên văn từ `tgkit next`). Không thêm nhận xét riêng.
     Gọi mọi task của một lượt trong CÙNG một phản hồi để chúng chạy song song, rồi chờ tất cả xong.
   - `run`: chạy đúng lệnh `tgkit` được trả về.
   - `await_approval`: báo người dùng mở `<run>/testcases.xlsx` để duyệt, hướng dẫn `tgkit import/approve`, rồi DỪNG.
   - `error`: báo lỗi cho người dùng, DỪNG.
3. Sau mỗi subagent: `tgkit accept <run> <task>`. Lỗi: giao lại cho chính subagent đó kèm thông báo lỗi,
   tối đa 2 lần. Vẫn lỗi: báo người dùng, DỪNG spec đó.
4. Quay lại bước 2.

## Cấm

- Tự viết, sửa, xóa test case hay bất kỳ file JSON nào trong thư mục run.
- Tự quyết bước tiếp theo, tự đếm vòng rà soát, bỏ qua `tgkit accept`.
- Chạy `tgkit approve` hay ghi vào `approved/`.
- Sửa expected result theo hành vi source code. Expected result chỉ lấy từ BRD/spec/business rules đã xác nhận.

## Subagent

| Subagent | Việc |
|---|---|
| `testgen:requirement-analyst` | Trích requirement, BR/AC, ma trận vai trò, câu hỏi mở từ 1 spec |
| `testgen:test-designer` | Thiết kế test case cho 1 requirement (và làm lại theo finding) |
| `testgen:test-reviewer` | Rà soát độc lập test case của 1 module |
| `testgen:coverage-analyst` | Tìm scenario còn thiếu của 1 spec |
| `testgen:spec-consolidator` | Đối chiếu giữa các spec trong 1 project |
