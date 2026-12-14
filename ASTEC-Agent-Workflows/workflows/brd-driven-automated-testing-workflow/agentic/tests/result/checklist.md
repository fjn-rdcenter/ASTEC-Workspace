# Checklist kiểm thử

## REQ-LOGIN-001 — Hai vai trò Admin và Staff với phạm vi quyền khác nhau
- [ ] **TC-LOGIN-001-01** [happy] Admin khóa thành công một tài khoản Staff đang hoạt động
- [ ] **TC-LOGIN-001-02** [happy] Admin mở khóa thành công một tài khoản Staff đang bị khóa
- [ ] **TC-LOGIN-001-03** [happy] Tài khoản Staff đăng nhập và được chuyển tới Dashboard dành cho Staff
- [ ] **TC-LOGIN-001-04** [authorization] Staff được phép xem báo cáo
- [ ] **TC-LOGIN-001-05** [authorization] Admin được phép truy cập trang quản lý tài khoản
- [ ] **TC-LOGIN-001-06** [authorization] Staff bị chặn khi truy cập trực tiếp URL trang quản lý tài khoản
- [ ] **TC-LOGIN-001-07** [negative] Staff gửi yêu cầu khóa tài khoản khác bị từ chối, trạng thái tài khoản không đổi
- [ ] **TC-LOGIN-001-08** [exception] Mất kết nối khi Admin đang khóa tài khoản Staff
- [ ] **TC-LOGIN-001-09** [exception] Hai Admin cùng khóa một tài khoản Staff đồng thời

## REQ-LOGIN-002 — Người dùng nhập email và mật khẩu để đăng nhập
- [ ] **TC-LOGIN-002-01** [happy] Màn hình đăng nhập hiển thị ô nhập email và ô nhập mật khẩu
- [ ] **TC-LOGIN-002-02** [happy] Tài khoản Admin đăng nhập bằng email và mật khẩu hợp lệ được chuyển tới Dashboard Admin
- [ ] **TC-LOGIN-002-03** [negative] Đăng nhập bị chặn khi email để trống
- [ ] **TC-LOGIN-002-04** [negative] Email chỉ chứa khoảng trắng: cần xác nhận có được coi là để trống hay không
- [ ] **TC-LOGIN-002-05** [negative] Đăng nhập bị chặn khi email sai định dạng
- [ ] **TC-LOGIN-002-06** [negative] Mật khẩu để trống khi đăng nhập: cần xác nhận hành vi
- [ ] **TC-LOGIN-002-07** [authorization] Tài khoản Staff đăng nhập bằng email và mật khẩu hợp lệ được chuyển tới Dashboard Staff
- [ ] **TC-LOGIN-002-08** [authorization] Admin được phép truy cập trang quản lý tài khoản sau khi đăng nhập
- [ ] **TC-LOGIN-002-09** [authorization] Staff bị chặn khi truy cập trực tiếp trang quản lý tài khoản
- [ ] **TC-LOGIN-002-10** [authorization] Staff được phép xem báo cáo sau khi đăng nhập
- [ ] **TC-LOGIN-002-11** [exception] Mất kết nối khi nhấn đăng nhập: cần xác nhận hành vi hệ thống
- [ ] **TC-LOGIN-002-12** [exception] Nhấn đăng nhập nhiều lần liên tiếp: cần xác nhận hành vi
- [ ] **TC-LOGIN-002-13** [negative] Đăng nhập bị chặn khi email đúng định dạng nhưng chưa có tài khoản
- [ ] **TC-LOGIN-002-14** [negative] Đăng nhập bị chặn khi mật khẩu không khớp với tài khoản đã tồn tại

## REQ-LOGIN-003 — Email bắt buộc khi đăng nhập
- [ ] **TC-LOGIN-003-01** [happy] Đăng nhập thành công khi email được nhập đầy đủ và hợp lệ
- [ ] **TC-LOGIN-003-02** [negative] Không hoàn tất đăng nhập khi email để trống
- [ ] **TC-LOGIN-003-03** [negative] Chuỗi chỉ có khoảng trắng trong trường email
- [ ] **TC-LOGIN-003-04** [authorization] Vai trò Admin không đăng nhập được khi email để trống
- [ ] **TC-LOGIN-003-05** [authorization] Vai trò Staff không đăng nhập được khi email để trống
- [ ] **TC-LOGIN-003-06** [exception] Yêu cầu đăng nhập gửi trực tiếp qua API không có trường email bị từ chối
- [ ] **TC-LOGIN-003-07** [exception] Nhấn gửi nhiều lần khi email để trống không tạo đăng nhập

## REQ-LOGIN-004 — Email phải đúng định dạng email
- [ ] **TC-LOGIN-004-01** [happy] Đăng nhập thành công với email đúng định dạng và mật khẩu hợp lệ (Admin)
- [ ] **TC-LOGIN-004-02** [negative] Không đăng nhập được khi email thiếu ký tự @
- [ ] **TC-LOGIN-004-03** [negative] Không đăng nhập được khi email thiếu phần tên trước ký tự @
- [ ] **TC-LOGIN-004-04** [negative] Không đăng nhập được khi email chứa khoảng trắng ở giữa
- [ ] **TC-LOGIN-004-05** [negative] Không đăng nhập được khi email chỉ gồm khoảng trắng
- [ ] **TC-LOGIN-004-06** [negative] Email có ký tự tiếng Việt có dấu ở phần trước @
- [ ] **TC-LOGIN-004-07** [authorization] Vai trò Staff đăng nhập thành công với email đúng định dạng
- [ ] **TC-LOGIN-004-08** [authorization] Vai trò Staff bị chặn đăng nhập khi email thiếu ký tự @
- [ ] **TC-LOGIN-004-09** [exception] Bấm Đăng nhập hai lần liên tiếp khi email sai định dạng không tạo đăng nhập
- [ ] **TC-LOGIN-004-10** [exception] Sửa email sai thành đúng định dạng trong cùng phiên thì đăng nhập được

## REQ-LOGIN-005 — Mật khẩu dài từ 8 đến 32 ký tự
- [ ] **TC-LOGIN-005-01** [happy] Đăng nhập thành công với mật khẩu 15 ký tự đạt quy tắc độ dài, chữ hoa và chữ số
- [ ] **TC-LOGIN-005-02** [boundary] Mật khẩu 7 ký tự (min-1) bị từ chối khi đăng nhập
- [ ] **TC-LOGIN-005-03** [boundary] Mật khẩu 8 ký tự (min) được xem là đạt quy tắc độ dài
- [ ] **TC-LOGIN-005-04** [boundary] Mật khẩu 9 ký tự (min+1) được xem là đạt quy tắc độ dài
- [ ] **TC-LOGIN-005-05** [boundary] Mật khẩu 31 ký tự (max-1) được xem là đạt quy tắc độ dài
- [ ] **TC-LOGIN-005-06** [boundary] Mật khẩu 32 ký tự (max) được xem là đạt quy tắc độ dài
- [ ] **TC-LOGIN-005-07** [boundary] Mật khẩu 33 ký tự (max+1) bị từ chối khi đăng nhập
- [ ] **TC-LOGIN-005-08** [negative] Mật khẩu chứa khoảng trắng: cách tính độ dài với ký tự trắng
- [ ] **TC-LOGIN-005-09** [negative] Mật khẩu có ký tự tiếng Việt có dấu: cách đếm độ dài
- [ ] **TC-LOGIN-005-10** [exception] Gửi yêu cầu đăng nhập với mật khẩu 33 ký tự trực tiếp qua API bị server từ chối
- [ ] **TC-LOGIN-005-11** [exception] Nhập sai mật khẩu không đạt quy tắc độ dài 5 lần liên tiếp: có tính vào số lần khóa tài khoản hay không
- [ ] **TC-LOGIN-005-12** [authorization] Admin đăng nhập bằng mật khẩu hợp lệ và truy cập được trang quản lý tài khoản
- [ ] **TC-LOGIN-005-13** [authorization] Staff đăng nhập bằng mật khẩu hợp lệ và xem được báo cáo
- [ ] **TC-LOGIN-005-14** [authorization] Staff bị chặn khi truy cập trang quản lý tài khoản sau khi đăng nhập

## REQ-LOGIN-006 — Mật khẩu có ít nhất một chữ hoa
- [ ] **TC-LOGIN-006-01** [happy] Mật khẩu có một chữ hoa và đủ chữ số được chấp nhận theo quy tắc chữ hoa
- [ ] **TC-LOGIN-006-02** [boundary] Mật khẩu không có chữ hoa nào (0 chữ hoa, dưới ngưỡng tối thiểu 1) bị từ chối
- [ ] **TC-LOGIN-006-03** [boundary] Mật khẩu có đúng 1 chữ hoa ở cuối chuỗi (ngưỡng tối thiểu 1) được chấp nhận
- [ ] **TC-LOGIN-006-04** [negative] Mật khẩu chỉ có chữ hoa có dấu tiếng Việt (ngoài A-Z) được xử lý theo quy tắc chữ hoa
- [ ] **TC-LOGIN-006-05** [exception] Gửi lặp lại mật khẩu không có chữ hoa (double-click) cho cùng kết quả từ chối
- [ ] **TC-LOGIN-006-06** [exception] Lần nhập mật khẩu không đạt quy tắc chữ hoa có được tính vào số lần nhập sai hay không

## REQ-LOGIN-007 — Mật khẩu có ít nhất một chữ số
- [ ] **TC-LOGIN-007-01** [happy] Đăng nhập với mật khẩu có nhiều chữ số và đúng quy tắc được hệ thống chấp nhận
- [ ] **TC-LOGIN-007-02** [boundary] Mật khẩu 8 ký tự không có chữ số nào bị từ chối (giá trị biên min-1 số chữ số)
- [ ] **TC-LOGIN-007-03** [boundary] Mật khẩu 8 ký tự có đúng một chữ số được chấp nhận (giá trị biên min)
- [ ] **TC-LOGIN-007-04** [negative] Chữ số chỉ có trong ô email không thỏa quy tắc chữ số của mật khẩu
- [ ] **TC-LOGIN-007-05** [negative] Ký tự số ngoài bộ chữ số ASCII trong mật khẩu được xử lý theo quyết định còn mở
- [ ] **TC-LOGIN-007-06** [authorization] Admin đăng nhập với mật khẩu có chữ số hợp lệ được chấp nhận
- [ ] **TC-LOGIN-007-07** [authorization] Staff đăng nhập với mật khẩu có chữ số hợp lệ được chấp nhận
- [ ] **TC-LOGIN-007-08** [authorization] Staff bị chặn khi truy cập trực tiếp trang quản lý tài khoản để đặt mật khẩu
- [ ] **TC-LOGIN-007-09** [exception] Nhập 5 lần liên tiếp mật khẩu không có chữ số có được tính vào số lần sai để khóa tài khoản hay không
- [ ] **TC-LOGIN-007-10** [exception] Mất kết nối khi gửi mật khẩu có chữ số hợp lệ không làm hệ thống chuyển tới Dashboard

## REQ-LOGIN-008 — Nhập sai mật khẩu 5 lần liên tiếp thì tài khoản bị khóa
- [ ] **TC-LOGIN-008-01** [happy] Sai mật khẩu 1 lần rồi nhập đúng thì đăng nhập thành công, tài khoản không bị khóa
- [ ] **TC-LOGIN-008-02** [boundary] Nhập sai mật khẩu 4 lần liên tiếp (dưới ngưỡng 5) thì tài khoản chưa bị khóa
- [ ] **TC-LOGIN-008-03** [boundary] Nhập sai mật khẩu đúng 5 lần liên tiếp thì tài khoản bị khóa
- [ ] **TC-LOGIN-008-04** [negative] Sai 3 lần, đăng nhập đúng 1 lần rồi sai tiếp 2 lần: số đếm có được đặt lại không
- [ ] **TC-LOGIN-008-05** [negative] Lần nhập sai với email không đúng định dạng có được tính vào số lần sai không
- [ ] **TC-LOGIN-008-06** [authorization] Staff đăng nhập hợp lệ không được truy cập trang quản lý tài khoản để tự mở khóa
- [ ] **TC-LOGIN-008-07** [authorization] Tài khoản Admin nhập sai mật khẩu 5 lần liên tiếp thì bị khóa
- [ ] **TC-LOGIN-008-08** [authorization] Tài khoản Staff nhập sai mật khẩu 5 lần liên tiếp thì bị khóa
- [ ] **TC-LOGIN-008-09** [exception] Tài khoản đã bị khóa, nhập đúng mật khẩu vẫn không đăng nhập được
- [ ] **TC-LOGIN-008-10** [exception] Hai phiên đăng nhập cùng lúc nhập sai ở lần thứ 5 thì số đếm được ghi nhận thế nào
- [ ] **TC-LOGIN-008-11** [exception] Sai 5 lần trên tài khoản A không ảnh hưởng đến tài khoản B

## REQ-LOGIN-009 — Tài khoản bị khóa trong 15 phút
- [ ] **TC-LOGIN-009-01** [happy] Tài khoản đang bị khóa: nhập đúng mật khẩu trong thời gian khóa thì không đăng nhập được
- [ ] **TC-LOGIN-009-02** [boundary] Biên thời gian khóa: thử đăng nhập lúc 14 phút 59 giây sau khi khóa vẫn bị chặn
- [ ] **TC-LOGIN-009-03** [boundary] Biên thời gian khóa: thử đăng nhập đúng 15 phút sau khi khóa
- [ ] **TC-LOGIN-009-04** [boundary] Biên thời gian khóa: thử đăng nhập lúc 15 phút 01 giây sau khi khóa
- [ ] **TC-LOGIN-009-05** [negative] Tài khoản đang bị khóa: nhập sai mật khẩu trong thời gian khóa vẫn bị từ chối
- [ ] **TC-LOGIN-009-06** [authorization] Admin mở khóa tài khoản Staff đang bị khóa thì thao tác được thực hiện
- [ ] **TC-LOGIN-009-07** [authorization] Staff không được truy cập trang quản lý tài khoản khi truy cập trực tiếp qua URL
- [ ] **TC-LOGIN-009-08** [authorization] Staff không thể mở khóa tài khoản đang bị khóa qua lời gọi trực tiếp (URL/API)
- [ ] **TC-LOGIN-009-09** [authorization] Staff được phép xem báo cáo sau khi đăng nhập
- [ ] **TC-LOGIN-009-10** [exception] Mất kết nối khi gửi đăng nhập trong thời gian khóa, kết nối lại vẫn bị chặn
- [ ] **TC-LOGIN-009-11** [exception] Nhấn Đăng nhập liên tiếp (double-click) khi tài khoản đang bị khóa
- [ ] **TC-LOGIN-009-12** [exception] Hệ thống khởi động lại trong thời gian khóa: trạng thái khóa còn hiệu lực

## REQ-LOGIN-010 — Đăng nhập thành công chuyển tới Dashboard tương ứng vai trò
- [ ] **TC-LOGIN-010-01** [happy] Admin đăng nhập thành công được chuyển tới Dashboard dành cho Admin
- [ ] **TC-LOGIN-010-02** [happy] Staff đăng nhập thành công được chuyển tới Dashboard dành cho Staff
- [ ] **TC-LOGIN-010-03** [negative] Đăng nhập sai mật khẩu không chuyển tới bất kỳ Dashboard nào
- [ ] **TC-LOGIN-010-04** [authorization] Admin sau khi vào Dashboard truy cập được trang quản lý tài khoản người dùng
- [ ] **TC-LOGIN-010-05** [authorization] Staff bị chặn khi truy cập trực tiếp trang quản lý tài khoản sau khi đăng nhập
- [ ] **TC-LOGIN-010-06** [exception] Đăng nhập thành công nhưng Dashboard không tải được do dịch vụ không phản hồi
- [ ] **TC-LOGIN-010-07** [exception] Tài khoản đúng mật khẩu nhưng chưa có vai trò Admin hoặc Staff không được chuyển tới Dashboard

## REQ-LOGIN-011 — Admin khóa tài khoản Staff
- [ ] **TC-LOGIN-011-01** [happy] Admin khóa thành công một tài khoản Staff đang hoạt động
- [ ] **TC-LOGIN-011-02** [happy] Staff bị khóa không đăng nhập được bằng đúng email và mật khẩu
- [ ] **TC-LOGIN-011-03** [negative] Admin khóa lại tài khoản Staff đã ở trạng thái bị khóa
- [ ] **TC-LOGIN-011-04** [negative] Admin gửi thao tác khóa cho tài khoản không tồn tại
- [ ] **TC-LOGIN-011-05** [negative] Admin thực hiện khóa đối với tài khoản Admin khác
- [ ] **TC-LOGIN-011-06** [authorization] Staff bị chặn truy cập trang quản lý tài khoản
- [ ] **TC-LOGIN-011-07** [authorization] Staff gọi trực tiếp thao tác khóa tài khoản Staff khác bị chặn
- [ ] **TC-LOGIN-011-08** [exception] Mất kết nối khi Admin đang gửi thao tác khóa
- [ ] **TC-LOGIN-011-09** [exception] Hai Admin cùng khóa một tài khoản Staff đồng thời
- [ ] **TC-LOGIN-011-10** [exception] Staff đang đăng nhập bị Admin khóa, thao tác tiếp trong phiên cũ

## REQ-LOGIN-012 — Admin mở khóa tài khoản Staff
- [ ] **TC-LOGIN-012-01** [happy] Admin mở khóa thành công tài khoản Staff đang bị khóa
- [ ] **TC-LOGIN-012-02** [happy] Staff đăng nhập lại được sau khi Admin mở khóa tài khoản
- [ ] **TC-LOGIN-012-03** [negative] Admin mở khóa tài khoản Staff đang không bị khóa
- [ ] **TC-LOGIN-012-04** [exception] Admin mở khóa tài khoản Staff đang bị khóa 15 phút do nhập sai mật khẩu
- [ ] **TC-LOGIN-012-05** [negative] Admin mở khóa tài khoản Admin khác
- [ ] **TC-LOGIN-012-06** [authorization] Admin có quyền mở khóa tài khoản Staff trên trang quản lý tài khoản
- [ ] **TC-LOGIN-012-07** [authorization] Staff không thể mở khóa tài khoản và bị chặn khi truy cập trang quản lý tài khoản
- [ ] **TC-LOGIN-012-08** [exception] Admin bấm mở khóa liên tiếp hai lần cho cùng một tài khoản Staff
- [ ] **TC-LOGIN-012-09** [exception] Mất kết nối khi Admin đang gửi yêu cầu mở khóa tài khoản Staff
- [ ] **TC-LOGIN-012-10** [exception] Phiên Admin hết hạn trước khi xác nhận mở khóa tài khoản Staff

## REQ-LOGIN-013 — Staff không truy cập được trang quản lý tài khoản
- [ ] **TC-LOGIN-013-01** [authorization] Staff truy cập trang quản lý tài khoản qua giao diện bị chặn
- [ ] **TC-LOGIN-013-02** [authorization] Staff gõ trực tiếp đường dẫn trang quản lý tài khoản bị chặn
- [ ] **TC-LOGIN-013-03** [authorization] Staff xem được báo cáo (thao tác được phép duy nhất)
- [ ] **TC-LOGIN-013-04** [authorization] Staff không thực hiện được thao tác khóa tài khoản Staff khác
- [ ] **TC-LOGIN-013-05** [happy] Admin truy cập trang quản lý tài khoản thành công
- [ ] **TC-LOGIN-013-06** [exception] Staff truy cập trực tiếp trang quản lý tài khoản sau khi phiên đăng nhập kết thúc

## REQ-LOGIN-014 — Thời gian phản hồi đăng nhập dưới 2 giây với 200 người dùng đồng thời
- [ ] **TC-LOGIN-014-01** [happy] Đăng nhập hợp lệ khi có 200 người dùng đồng thời: thời gian phản hồi dưới 2 giây
- [ ] **TC-LOGIN-014-02** [boundary] Thời gian phản hồi 1,999 giây (ngay dưới ngưỡng 2 giây) được đánh giá ĐẠT
- [ ] **TC-LOGIN-014-03** [boundary] Thời gian phản hồi đúng 2,000 giây (tại ngưỡng) không được đánh giá ĐẠT
- [ ] **TC-LOGIN-014-06** [negative] Đăng nhập sai mật khẩu khi 200 người dùng đồng thời: phạm vi áp dụng ngưỡng 2 giây
- [ ] **TC-LOGIN-014-07** [exception] Một số yêu cầu đăng nhập vượt quá 2 giây trong lúc tải 200 người dùng đồng thời
- [ ] **TC-LOGIN-014-08** [exception] 200 phiên đăng nhập đồng thời cùng một tài khoản
- [ ] **TC-LOGIN-014-09** [authorization] Tài khoản Admin đăng nhập trong lúc tải 200 người dùng: đạt ngưỡng và chuyển tới Dashboard Admin
- [ ] **TC-LOGIN-014-10** [authorization] Tài khoản Staff đăng nhập trong lúc tải 200 người dùng: đạt ngưỡng và chuyển tới Dashboard Staff
- [ ] **TC-LOGIN-014-11** [authorization] Staff đăng nhập trong lúc tải 200 người dùng không truy cập được trang quản lý tài khoản

## REQ-BOOKING-001 — Đặt lịch hẹn khám qua trang web
- [ ] **TC-BOOKING-001-01** [happy] Đặt lịch hẹn với đầy đủ thông tin hợp lệ (luồng chính)
- [ ] **TC-BOOKING-001-02** [negative] Đặt lịch khi Họ tên để trống (thiếu trường bắt buộc)
- [ ] **TC-BOOKING-001-03** [negative] Đặt lịch khi Họ tên chỉ gồm khoảng trắng
- [ ] **TC-BOOKING-001-04** [negative] Đặt lịch khi Số điện thoại để trống (thiếu trường bắt buộc)
- [ ] **TC-BOOKING-001-05** [negative] Đặt lịch khi Số điện thoại chứa chữ cái
- [ ] **TC-BOOKING-001-06** [negative] Đặt lịch khi Số điện thoại có 10 chữ số nhưng không bắt đầu bằng số 0
- [ ] **TC-BOOKING-001-07** [negative] Đặt lịch khi Ngày hẹn để trống
- [ ] **TC-BOOKING-001-08** [boundary] Họ tên 1 ký tự (dưới giới hạn tối thiểu 2 ký tự)
- [ ] **TC-BOOKING-001-09** [boundary] Họ tên đúng 2 ký tự có dấu tiếng Việt (giới hạn tối thiểu)
- [ ] **TC-BOOKING-001-10** [boundary] Họ tên đúng 50 ký tự có dấu tiếng Việt (giới hạn tối đa)
- [ ] **TC-BOOKING-001-11** [boundary] Họ tên 51 ký tự (vượt giới hạn tối đa 50 ký tự)
- [ ] **TC-BOOKING-001-12** [boundary] Số điện thoại 9 chữ số (dưới đúng 10 chữ số)
- [ ] **TC-BOOKING-001-13** [boundary] Số điện thoại đúng 10 chữ số, bắt đầu bằng số 0 (giới hạn)
- [ ] **TC-BOOKING-001-14** [boundary] Số điện thoại 11 chữ số (vượt đúng 10 chữ số)
- [ ] **TC-BOOKING-001-15** [boundary] Ngày hẹn là ngày hôm nay (giới hạn sớm nhất được chọn)
- [ ] **TC-BOOKING-001-16** [boundary] Ngày hẹn là ngày hôm qua (dưới giới hạn sớm nhất là hôm nay)
- [ ] **TC-BOOKING-001-17** [authorization] Khách hàng (vai trò được phép) đặt lịch hẹn qua trang web
- [ ] **TC-BOOKING-001-18** [exception] Mất kết nối mạng khi đang gửi yêu cầu đặt lịch
- [ ] **TC-BOOKING-001-19** [exception] Nhấn nút đặt lịch liên tiếp hai lần (double-click)
- [ ] **TC-BOOKING-001-20** [exception] Hệ thống lỗi khi lưu lịch hẹn sau khi khách nhấn đặt lịch

## REQ-BOOKING-002 — Form đặt lịch gồm họ tên, số điện thoại và ngày hẹn
- [ ] **TC-BOOKING-002-01** [happy] Đặt lịch thành công khi nhập đủ ba thông tin hợp lệ
- [ ] **TC-BOOKING-002-02** [negative] Không đặt được lịch khi bỏ trống họ tên
- [ ] **TC-BOOKING-002-03** [negative] Không đặt được lịch khi bỏ trống số điện thoại
- [ ] **TC-BOOKING-002-04** [negative] Chưa rõ hành vi khi bỏ trống ngày hẹn
- [ ] **TC-BOOKING-002-05** [negative] Họ tên chỉ gồm khoảng trắng
- [ ] **TC-BOOKING-002-06** [negative] Số điện thoại chứa ký tự chữ cái bị từ chối
- [ ] **TC-BOOKING-002-07** [negative] Số điện thoại 10 chữ số nhưng không bắt đầu bằng 0 bị từ chối
- [ ] **TC-BOOKING-002-08** [negative] Không đặt được lịch khi cả ba trường đều để trống
- [ ] **TC-BOOKING-002-09** [boundary] Ngày hẹn là hôm qua (ngoài miền hợp lệ, min-1) bị từ chối
- [ ] **TC-BOOKING-002-10** [boundary] Ngày hẹn là hôm nay (biên dưới hợp lệ) được chấp nhận
- [ ] **TC-BOOKING-002-11** [boundary] Họ tên 1 ký tự (min-1) bị từ chối
- [ ] **TC-BOOKING-002-12** [boundary] Họ tên 2 ký tự (biên dưới hợp lệ) được chấp nhận
- [ ] **TC-BOOKING-002-13** [boundary] Họ tên 50 ký tự (biên trên hợp lệ) được chấp nhận
- [ ] **TC-BOOKING-002-14** [boundary] Họ tên 51 ký tự (max+1) bị từ chối
- [ ] **TC-BOOKING-002-15** [boundary] Số điện thoại 9 chữ số (min-1) bị từ chối
- [ ] **TC-BOOKING-002-16** [boundary] Số điện thoại đúng 10 chữ số (biên hợp lệ) được chấp nhận
- [ ] **TC-BOOKING-002-17** [boundary] Số điện thoại 11 chữ số (max+1) bị từ chối
- [ ] **TC-BOOKING-002-18** [authorization] Khách hàng được phép đặt lịch qua form
- [ ] **TC-BOOKING-002-19** [exception] Mất kết nối khi đang bấm đặt lịch
- [ ] **TC-BOOKING-002-20** [exception] Bấm đặt lịch nhiều lần liên tiếp không tạo trùng lịch
- [ ] **TC-BOOKING-002-21** [exception] Phiên hết hạn khi đang nhập form đặt lịch
- [ ] **TC-BOOKING-002-22** [exception] Hệ thống từ chối ngày hẹn trong quá khứ gửi trực tiếp, bỏ qua giao diện

## REQ-BOOKING-003 — Họ tên bắt buộc, từ 2 đến 50 ký tự
- [ ] **TC-BOOKING-003-01** [happy] Đặt lịch với họ tên hợp lệ (2 ký tự trở lên, trong giới hạn 50) được chấp nhận
- [ ] **TC-BOOKING-003-02** [negative] Để trống họ tên thì không hợp lệ
- [ ] **TC-BOOKING-003-03** [negative] Họ tên chỉ gồm khoảng trắng được xử lý như trường trống
- [ ] **TC-BOOKING-003-04** [boundary] Họ tên 1 ký tự (dưới min 2) không hợp lệ
- [ ] **TC-BOOKING-003-05** [boundary] Họ tên đúng 2 ký tự (min) được chấp nhận
- [ ] **TC-BOOKING-003-06** [boundary] Họ tên đúng 50 ký tự (max) được chấp nhận
- [ ] **TC-BOOKING-003-07** [boundary] Họ tên 51 ký tự (vượt max 50) không hợp lệ
- [ ] **TC-BOOKING-003-08** [boundary] Cách đếm ký tự khi họ tên có khoảng trắng đầu/cuối
- [ ] **TC-BOOKING-003-09** [negative] Gửi yêu cầu đặt lịch trực tiếp qua API với họ tên 1 ký tự bị từ chối
- [ ] **TC-BOOKING-003-10** [authorization] Khách hàng được phép nhập họ tên và đặt lịch hẹn qua trang web
- [ ] **TC-BOOKING-003-11** [exception] Mất kết nối khi gửi form có họ tên hợp lệ

## REQ-BOOKING-004 — Số điện thoại bắt buộc, gồm 10 chữ số và bắt đầu bằng 0
- [ ] **TC-BOOKING-004-01** [happy] Chấp nhận số điện thoại gồm 10 chữ số, bắt đầu bằng 0
- [ ] **TC-BOOKING-004-02** [negative] Từ chối khi để trống số điện thoại
- [ ] **TC-BOOKING-004-03** [negative] Từ chối khi số điện thoại chỉ có khoảng trắng
- [ ] **TC-BOOKING-004-04** [negative] Từ chối số điện thoại 10 chữ số nhưng không bắt đầu bằng 0
- [ ] **TC-BOOKING-004-05** [boundary] Từ chối số điện thoại thiếu 1 chữ số (9 chữ số, min-1)
- [ ] **TC-BOOKING-004-06** [boundary] Chấp nhận số điện thoại đúng 10 chữ số (min/max)
- [ ] **TC-BOOKING-004-07** [boundary] Từ chối số điện thoại vượt quá 10 chữ số (11 chữ số, max+1)
- [ ] **TC-BOOKING-004-08** [negative] Từ chối số điện thoại có chứa chữ cái
- [ ] **TC-BOOKING-004-09** [negative] Số điện thoại có đầu số quốc gia +84 (định dạng chưa được xác nhận)
- [ ] **TC-BOOKING-004-10** [authorization] Khách hàng đặt lịch thành công với số điện thoại hợp lệ
- [ ] **TC-BOOKING-004-11** [exception] Mất kết nối khi đang lưu lịch hẹn với số điện thoại hợp lệ
- [ ] **TC-BOOKING-004-12** [exception] Nhấn đặt lịch nhiều lần liên tiếp với số điện thoại hợp lệ
- [ ] **TC-BOOKING-004-13** [boundary] Lịch hẹn thứ 4 cùng ngày bị từ chối khi số điện thoại đúng định dạng

## REQ-BOOKING-005 — Ngày hẹn từ hôm nay trở đi
- [ ] **TC-BOOKING-005-01** [happy] Khách hàng đặt lịch thành công với ngày hẹn trong tương lai
- [ ] **TC-BOOKING-005-02** [boundary] Chọn ngày hẹn là hôm qua (ngày liền trước hôm nay) bị từ chối
- [ ] **TC-BOOKING-005-03** [boundary] Chọn ngày hẹn là hôm nay được chấp nhận
- [ ] **TC-BOOKING-005-04** [boundary] Chọn ngày hẹn là ngày mai (ngày liền sau hôm nay) được chấp nhận
- [ ] **TC-BOOKING-005-05** [negative] Gửi yêu cầu đặt lịch với ngày hẹn quá khứ trực tiếp qua API bị từ chối
- [ ] **TC-BOOKING-005-06** [authorization] Khách hàng được phép đặt lịch với ngày hẹn hợp lệ
- [ ] **TC-BOOKING-005-07** [exception] Xác định hôm nay theo múi giờ khác nhau giữa trình duyệt và máy chủ
- [ ] **TC-BOOKING-005-08** [exception] Form mở khi còn là hôm nay nhưng gửi sau khi sang ngày mới

## REQ-BOOKING-006 — Tối đa 3 lịch hẹn mỗi số điện thoại trong một ngày
- [ ] **TC-BOOKING-006-01** [happy] Đặt lịch hẹn đầu tiên trong ngày cho số điện thoại chưa có lịch nào được chấp nhận
- [ ] **TC-BOOKING-006-02** [boundary] Lịch hẹn thứ 2 cùng số điện thoại trong ngày (max-1) được chấp nhận
- [ ] **TC-BOOKING-006-03** [boundary] Lịch hẹn thứ 3 (đúng giới hạn tối đa) cùng số điện thoại trong ngày được chấp nhận
- [ ] **TC-BOOKING-006-04** [boundary] Lịch hẹn thứ 4 cùng số điện thoại trong cùng ngày bị từ chối
- [ ] **TC-BOOKING-006-05** [negative] Lịch hẹn thứ 3 được chấp nhận không hiển thị thông báo giới hạn lịch hẹn trong ngày
- [ ] **TC-BOOKING-006-06** [happy] Giới hạn 3 lịch áp dụng riêng cho từng số điện thoại trong cùng ngày
- [ ] **TC-BOOKING-006-07** [boundary] Lịch hẹn cho ngày hẹn khác của cùng số điện thoại (phạm vi "cùng một ngày")
- [ ] **TC-BOOKING-006-08** [boundary] Lịch đã hủy có được tính vào giới hạn 3 lịch trong ngày hay không
- [ ] **TC-BOOKING-006-09** [negative] Khi lịch thứ 4 bị từ chối, hệ thống hiển thị thông báo "Bạn đã đạt giới hạn lịch hẹn trong ngày"
- [ ] **TC-BOOKING-006-10** [exception] Thao tác nhấn xác nhận lặp (double-click) khi đặt lịch thứ 4 không tạo thêm lịch
- [ ] **TC-BOOKING-006-11** [exception] Hai yêu cầu đặt lịch đồng thời cho cùng số điện thoại không làm vượt giới hạn 3 lịch
- [ ] **TC-BOOKING-006-12** [exception] Mất kết nối hoặc timeout khi hệ thống kiểm tra số lịch trong ngày
- [ ] **TC-BOOKING-006-13** [authorization] Khách hàng gửi yêu cầu đặt lịch thứ 4 trực tiếp qua API (bỏ qua giao diện) bị từ chối

## REQ-BOOKING-007 — Gửi tin nhắn xác nhận sau khi đặt lịch thành công
- [ ] **TC-BOOKING-007-01** [happy] Đặt lịch thành công thì hệ thống gửi đúng một tin nhắn xác nhận
- [ ] **TC-BOOKING-007-02** [negative] Lịch hẹn thứ 4 trong ngày bị từ chối thì không gửi tin nhắn xác nhận
- [ ] **TC-BOOKING-007-03** [negative] Đặt lịch không hợp lệ do số điện thoại thiếu chữ số thì không gửi tin nhắn xác nhận
- [ ] **TC-BOOKING-007-04** [exception] Dịch vụ gửi tin nhắn trả lỗi khi gửi xác nhận sau khi đặt lịch thành công
- [ ] **TC-BOOKING-007-05** [exception] Dịch vụ gửi tin nhắn không phản hồi (timeout) khi gửi xác nhận
- [ ] **TC-BOOKING-007-06** [exception] Hai lịch hẹn thành công đặt gần như đồng thời thì mỗi lịch nhận đúng một tin nhắn xác nhận

## REQ-BOOKING-008 — Khách hàng xem lịch hẹn của chính mình
- [ ] **TC-BOOKING-008-01** [happy] Khách hàng xem được danh sách lịch hẹn của chính mình
- [ ] **TC-BOOKING-008-02** [authorization] Khách hàng bị chặn khi mở lịch hẹn của người khác qua giao diện
- [ ] **TC-BOOKING-008-03** [authorization] Khách hàng bị chặn khi gọi trực tiếp API lấy lịch hẹn của người khác
- [ ] **TC-BOOKING-008-04** [authorization] Khách hàng không có lịch hẹn không thấy lịch hẹn của khách khác
- [ ] **TC-BOOKING-008-05** [negative] Truy cập xem lịch hẹn khi chưa đăng nhập bị từ chối
- [ ] **TC-BOOKING-008-06** [negative] Nhập mã lịch hẹn không tồn tại không hiển thị dữ liệu
- [ ] **TC-BOOKING-008-07** [exception] Mất kết nối khi đang tải danh sách lịch hẹn hiển thị thông báo lỗi
- [ ] **TC-BOOKING-008-08** [exception] Phiên đăng nhập hết hạn khi đang xem lịch hẹn không tiếp tục hiển thị dữ liệu

## REQ-BOOKING-009 — Khách hàng hủy lịch hẹn của chính mình
- [ ] **TC-BOOKING-009-01** [happy] Khách hàng hủy thành công lịch hẹn của chính mình
- [ ] **TC-BOOKING-009-02** [negative] Khách hàng nhập mã lịch hẹn không tồn tại khi hủy
- [ ] **TC-BOOKING-009-03** [negative] Khách hàng chưa đăng nhập không hủy được lịch hẹn
- [ ] **TC-BOOKING-009-04** [authorization] Khách hàng không hủy được lịch hẹn của người khác qua giao diện
- [ ] **TC-BOOKING-009-05** [authorization] Khách hàng gọi trực tiếp URL/API để hủy lịch hẹn của người khác
- [ ] **TC-BOOKING-009-06** [exception] Mất kết nối khi đang gửi yêu cầu hủy lịch hẹn
- [ ] **TC-BOOKING-009-07** [exception] Khách hàng nhấn hủy liên tiếp hai lần cho cùng một lịch hẹn
- [ ] **TC-BOOKING-009-08** [exception] Phiên đăng nhập hết hạn giữa chừng khi hủy lịch hẹn

## REQ-BOOKING-010 — Nhân viên lễ tân xem mọi lịch hẹn
- [ ] **TC-BOOKING-010-01** [happy] Nhân viên lễ tân xem được lịch hẹn của nhiều khách hàng khác nhau trong danh sách
- [ ] **TC-BOOKING-010-02** [authorization] Nhân viên lễ tân truy cập trực tiếp URL danh sách lịch hẹn và xem được mọi lịch hẹn
- [ ] **TC-BOOKING-010-03** [authorization] Nhân viên lễ tân không hủy được lịch hẹn đã xác nhận qua giao diện
- [ ] **TC-BOOKING-010-04** [authorization] Nhân viên lễ tân gọi trực tiếp API hủy lịch hẹn đã xác nhận bị chặn
- [ ] **TC-BOOKING-010-05** [exception] Khi mất kết nối hoặc timeout lúc tải danh sách lịch hẹn, hệ thống báo lỗi
- [ ] **TC-BOOKING-010-06** [exception] Phiên đăng nhập của lễ tân hết hạn khi đang xem danh sách lịch hẹn
- [ ] **TC-BOOKING-010-07** [exception] Lịch hẹn vừa được đặt khi lễ tân đang xem danh sách xuất hiện sau khi tải lại
- [ ] **TC-BOOKING-010-08** [boundary] Danh sách lịch hẹn khi chưa có lịch hẹn nào (0 bản ghi)
- [ ] **TC-BOOKING-010-09** [boundary] Danh sách lịch hẹn khi chỉ có 1 lịch hẹn (1 bản ghi)

## REQ-BOOKING-011 — Nhân viên lễ tân không hủy lịch đã xác nhận
- [ ] **TC-BOOKING-011-01** [happy] Nhân viên lễ tân xem lịch hẹn đã xác nhận trong danh sách lịch hẹn (luồng chính)
- [ ] **TC-BOOKING-011-02** [negative] Nhân viên lễ tân thao tác hủy lịch hẹn chưa xác nhận (ngoài phạm vi quy tắc đã nêu)
- [ ] **TC-BOOKING-011-03** [authorization] Nhân viên lễ tân bị chặn khi hủy lịch hẹn đã xác nhận qua giao diện
- [ ] **TC-BOOKING-011-04** [authorization] Nhân viên lễ tân bị chặn khi gọi trực tiếp API hủy lịch hẹn đã xác nhận
- [ ] **TC-BOOKING-011-05** [authorization] Nhân viên lễ tân xem được lịch hẹn đã xác nhận của khách hàng khác (phạm vi 'mọi lịch hẹn')
- [ ] **TC-BOOKING-011-06** [exception] Mất kết nối khi nhân viên lễ tân gửi yêu cầu hủy lịch hẹn đã xác nhận
