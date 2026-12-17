# Quy tắc phân loại lỗi và heal (runtc)

Đọc khi `rtkit run` trả `passed: false`. Mục tiêu: sửa script khi UI đổi, KHÔNG BAO GIỜ che bug thật.

## 1. Thu thập bằng chứng (trước khi kết luận)

1. `failures[]` từ `rtkit run`: keyword nào fail, message gì, `phase` (setup|body|teardown).
   `phase: setup` = tiền điều kiện (kiểm trong `[Setup]` của test) không khớp → `BLOCKED`, không heal.
   `verified_before: false` = script chưa từng PASS → lỗi script, viết lại; chưa phải kết luận về app (mục 2 chỉ áp dụng
   cho script đã verified).
2. Screenshot trong `screenshots[]` (Read file ảnh) — trạng thái lúc fail, không phải màn hình hiện tại.
3. Màn hình hiện tại qua Windows-MCP (State-Tool; `use_dom=True` nếu là web) — chỉ khi 1–2 chưa đủ.

## 2. Phân loại

| Dấu hiệu | Loại | Hành động |
|---|---|---|
| Không tìm thấy phần tử / timeout chờ phần tử, nhưng trên màn hình phần tử tương đương VẪN có (đổi tên, đổi AutomationId, đổi vị trí, đổi nhãn) | **UI_DRIFT** | Heal |
| Thao tác chạy quá nhanh: phần tử xuất hiện muộn, dialog bật lên chậm, lần chạy lại pass | **TIMING** | Heal (thêm/tăng wait có điều kiện) |
| Dialog / popup bất ngờ chặn luồng mà KHÔNG liên quan nghiệp vụ (Protected View, gợi ý, cập nhật) | **UI_DRIFT** | Heal (thêm keyword đóng dialog nếu có) |
| Thao tác thành công, nhưng giá trị / trạng thái / thông báo KHÁC expected | **BUG** | Không heal → `FAIL_BUG` |
| App crash, báo lỗi nghiệp vụ, chức năng không tồn tại | **BUG** | Không heal → `FAIL_BUG` |
| Expected mơ hồ, nhiều cách hiểu, hoặc không chắc là drift hay bug | **UNSURE** | Không heal → `NEEDS_REVIEW` |
| Fail ở `[Setup]` của test (`phase: setup`): tiền điều kiện không khớp | **PRECONDITION** | Không heal → `BLOCKED` |
| Môi trường: không mở được app, file bị khoá bởi tiến trình khác, thiếu thư viện | **ENV** | `ERROR` kèm lý do |

Nghi ngờ giữa UI_DRIFT và BUG → chọn **UNSURE**. Một PASS giả còn tệ hơn một NEEDS_REVIEW.

## 3. Heal được phép sửa gì

ĐƯỢC: locator (biến locator ở đầu file `.resource`/`.robot`), điều kiện chờ và timeout, thêm bước đóng dialog
không liên quan nghiệp vụ, thứ tự thao tác UI thuần (vd phải bấm tab trước khi thấy ô).

CẤM (vi phạm = hỏng cả kết quả):
- Sửa / xoá / nới lỏng assertion (`Should Be Equal`, `Should Contain`, so sánh giá trị...).
- Sửa expected, dữ liệu test, giá trị nhập.
- Bỏ bước của test case, đánh dấu bước là optional, bọc bằng `Run Keyword And Ignore Error`.
- Thêm `Sleep` cố định > 0.5s (dùng wait có điều kiện).

## 4. Quy trình heal

1. Sửa tối thiểu, ưu tiên sửa keyword dùng chung trong `keywords/` (một chỗ, nhiều TC hưởng lợi).
2. `rtkit set <ws> <TC> --heal "<file>: <cũ> → <mới>; lý do: ..."` (rtkit tăng attempts).
3. `rtkit run` lại (tối đa 3 lần run/TC/lượt theo `--max-runs`; quá thì rtkit từ chối → `NEEDS_REVIEW`).
   Tối đa **2 lần heal / TC**. Hết lượt vẫn fail → `NEEDS_REVIEW` kèm tóm tắt.
4. Pass sau heal → `PASS_HEALED` (không bao giờ là `PASS`; `rtkit set --status PASS` tự đổi thành `PASS_HEALED` nếu
   script đổi sau lần run đầu của lượt).
5. Keyword dùng chung đã sửa → các TC khác dùng keyword đó vẫn chạy bình thường ở lượt của chúng.
