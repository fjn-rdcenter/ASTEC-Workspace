<document name="login_spec.md">
# 1 Giới thiệu

[§LOGIN.1-p1] Tài liệu mô tả chức năng đăng nhập của cổng quản trị nội bộ.

# 2 Vai trò

[§LOGIN.2-p1] Hệ thống có hai vai trò: Admin và Staff. Admin được quản lý tài khoản người dùng; Staff chỉ xem báo cáo.

# 3 Chức năng

## 3.1 Đăng nhập

[§LOGIN.3.1-p1] Người dùng nhập email và mật khẩu để đăng nhập. Email bắt buộc, đúng định dạng email.

[§LOGIN.3.1-p2] Mật khẩu dài từ 8 đến 32 ký tự, có ít nhất một chữ hoa và một chữ số.

[§LOGIN.3.1-p3] Nhập sai mật khẩu 5 lần liên tiếp thì tài khoản bị khóa 15 phút.

[§LOGIN.3.1-p4] Đăng nhập thành công chuyển tới trang Dashboard tương ứng vai trò.

## 3.2 Quản lý tài khoản

[§LOGIN.3.2-p1] Admin có thể khóa hoặc mở khóa tài khoản Staff. Staff không truy cập được trang quản lý tài khoản.

# 4 Phi chức năng

[§LOGIN.4-p1] Thời gian phản hồi đăng nhập dưới 2 giây với 200 người dùng đồng thời.
</document>
