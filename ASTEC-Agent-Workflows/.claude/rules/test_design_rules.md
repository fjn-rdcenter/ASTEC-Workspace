# Bộ quy tắc thiết kế test

> File này là "bộ nhớ" của nhóm QA. Mỗi khi QA lead sửa cùng một kiểu lỗi nhiều lần, hãy thêm một quy tắc vào đây.

## Kỹ thuật
- **Phân vùng tương đương (EP):** mỗi lớp hợp lệ và mỗi lớp không hợp lệ ít nhất 1 case.
- **Giá trị biên (BVA):** với mọi giới hạn số/độ dài/ngày giờ: min-1, min, max, max+1 (thêm min+1, max-1 khi rủi ro cao).
- **Bảng quyết định:** khi có ≥ 2 điều kiện kết hợp ảnh hưởng kết quả.
- **Chuyển trạng thái:** khi đối tượng có vòng đời (đơn hàng, phê duyệt...): mọi chuyển hợp lệ + ít nhất 1 chuyển không hợp lệ.
- **Phân quyền:** mỗi chức năng × mỗi vai trò liên quan: được phép / bị chặn; kiểm cả truy cập trực tiếp qua URL/API.

## Kiểm tra thường bị quên
- Trường bắt buộc để trống, chỉ có khoảng trắng.
- Ký tự đặc biệt, Unicode tiếng Việt có dấu, emoji, chuỗi rất dài.
- Thao tác lặp (double-click submit), hai người sửa cùng lúc.
- Phiên hết hạn giữa chừng; mất mạng khi đang lưu.
- Phân trang/sắp xếp/lọc với 0, 1, nhiều bản ghi.
