# Checklist kiểm thử

## REQ-AI01VE-AI01-001 — Màu nhãn PN của AI-01 và bảng màu dùng chung
- [ ] **TC-AI01VE-AI01-001-01** [happy] Region PN vẽ xong có viền/tô màu nền #E53935
- [ ] **TC-AI01VE-AI01-001-02** [happy] Chữ nhãn PN trong bảng Feedback dùng màu chữ #B71C1C
- [ ] **TC-AI01VE-AI01-001-03** [happy] Badge số của region PN có chữ màu #B71C1C
- [ ] **TC-AI01VE-AI01-001-04** [happy] Chấm timeline của frame có region PN dùng màu #E53935
- [ ] **TC-AI01VE-AI01-001-05** [happy] Chip PN chưa nhấn có màu nền #E53935, không dùng màu chữ
- [ ] **TC-AI01VE-AI01-001-06** [happy] Chip PN khi đang nhấn (pressed): màu cần xác nhận
- [ ] **TC-AI01VE-AI01-001-07** [happy] Mọi nơi cùng lấy màu từ một bảng màu trung tâm, không lệch
- [ ] **TC-AI01VE-AI01-001-08** [negative] Region của nhãn khác AI-01 (AI-02 microPN) không dùng màu PN #E53935
- [ ] **TC-AI01VE-AI01-001-09** [authorization] Người dùng vẽ region PN bằng Key Point: màu viền #E53935 và badge #B71C1C sau khi hình được kết thúc
- [ ] **TC-AI01VE-AI01-001-10** [happy] Region PN được copy rồi dán (Ctrl+V) giữ màu #E53935
- [ ] **TC-AI01VE-AI01-001-11** [authorization] AI (nguồn Auto) sinh region PN: màu #E53935 và badge #B71C1C
- [ ] **TC-AI01VE-AI01-001-12** [exception] Chuyển tab Image và đổi well rồi quay lại: màu PN không lệch
- [ ] **TC-AI01VE-AI01-001-13** [exception] Region PN Auto đã sửa thành Manual vẫn giữ màu #E53935

## REQ-AI01VE-AI01-002 — Công cụ (component) và nhãn (annotation item) của AI-01: nhóm nút toggle loại trừ
- [ ] **TC-AI01VE-AI01-002-01** [happy] Hiển thị đúng 2 component và 1 annotation item của AI-01 PN
- [ ] **TC-AI01VE-AI01-002-02** [happy] Khi mở module chưa có component và nhãn nào được chọn
- [ ] **TC-AI01VE-AI01-002-03** [happy] Chọn Key Point khi đang chọn Polygon thì Polygon tự bỏ chọn
- [ ] **TC-AI01VE-AI01-002-04** [happy] Bấm lại component đang chọn thì bỏ chọn, không component nào được chọn
- [ ] **TC-AI01VE-AI01-002-05** [happy] Chip PN bật ở lần bấm thứ nhất và tắt ở lần bấm thứ hai
- [ ] **TC-AI01VE-AI01-002-06** [happy] Chọn component và chip PN cùng lúc, nhóm component không kéo theo chip PN
- [ ] **TC-AI01VE-AI01-002-07** [happy] Khối Annotate đúng tiêu đề, bố cục và không có biểu tượng Copy / Download
- [ ] **TC-AI01VE-AI01-002-08** [negative] Bật chip PN khi chưa chọn component thì component không bị ảnh hưởng
- [ ] **TC-AI01VE-AI01-002-09** [boundary] Số component đang chọn không bao giờ vượt quá 1 (BVA: 0, 1, không đạt 2)
- [ ] **TC-AI01VE-AI01-002-10** [authorization] Người dùng (annotator) được chọn component và nhãn PN
- [ ] **TC-AI01VE-AI01-002-12** [exception] Mở lại module AI-01 PN thì không có component và nhãn nào được chọn

## REQ-AI01VE-AI01-003 — Điều kiện bắt đầu vẽ: phải chọn cả component và nhãn
- [ ] **TC-AI01VE-AI01-003-01** [happy] Chọn đủ component Polygon và nhãn PN, click lên ảnh thì bắt đầu vẽ
- [ ] **TC-AI01VE-AI01-003-02** [happy] Chọn đủ component Key Point và nhãn PN, click lên ảnh thì bắt đầu vẽ
- [ ] **TC-AI01VE-AI01-003-03** [happy] Chọn đủ component và nhãn, giữ Space và kéo thì ảnh được pan, không tạo hình
- [ ] **TC-AI01VE-AI01-003-09** [authorization] Người dùng (annotator) chọn đủ component và nhãn PN, click lên ảnh thì được bắt đầu vẽ

## REQ-AI01VE-AI01-004 — Công cụ Polygon: click đỉnh và cách kết thúc hình
- [ ] **TC-AI01VE-AI01-004-01** [happy] Double-click đóng hình Polygon với 4 đỉnh tạo region PN
- [ ] **TC-AI01VE-AI01-004-02** [happy] Phím Enter đóng hình Polygon với 4 đỉnh tạo region
- [ ] **TC-AI01VE-AI01-004-04** [happy] Mỗi click thêm đỉnh theo đúng thứ tự, chưa đóng thì chưa có region
- [ ] **TC-AI01VE-AI01-004-05** [happy] Region lưu kết quả là Polygon, không hiển thị tên công cụ
- [ ] **TC-AI01VE-AI01-004-06** [boundary] Ranh giới đúng 3 đỉnh rồi double-click: hình đóng tạo region
- [ ] **TC-AI01VE-AI01-004-08** [boundary] Vùng nhận click đỉnh đầu tiên: tại đúng đỉnh đóng hình, cách xa không xác định
- [ ] **TC-AI01VE-AI01-004-09** [negative] Chưa chọn nhãn PN thì click lên ảnh không thêm đỉnh
- [ ] **TC-AI01VE-AI01-004-12** [authorization] Vai trò Người dùng vẽ và đóng hình Polygon được phép
- [ ] **TC-AI01VE-AI01-004-13** [authorization] Vai trò AI (nguồn Auto) với công cụ Polygon: quyền chưa được spec
- [ ] **TC-AI01VE-AI01-004-14** [exception] Double-click ở vị trí không có đỉnh khi đóng hình
- [ ] **TC-AI01VE-AI01-004-15** [exception] Đổi frame khi đang vẽ Polygon dở: đỉnh tạm được giữ hay mất

## REQ-AI01VE-AI01-005 — Công cụ Key Point: chỉ là phương pháp vẽ, dữ liệu luôn là polygon
- [ ] **TC-AI01VE-AI01-005-01** [happy] Key Point: đặt nhiều key point, ứng dụng dựng đường bao tạo region
- [ ] **TC-AI01VE-AI01-005-02** [happy] Region vẽ bằng Key Point lưu là polygon outer, inner = null
- [ ] **TC-AI01VE-AI01-005-03** [happy] Region Key Point không có dấu vết công cụ trong dữ liệu lưu, bảng và ảnh
- [ ] **TC-AI01VE-AI01-005-05** [happy] Backspace khi đang vẽ Key Point xóa đỉnh cuối cùng (4 đỉnh còn 3)
- [ ] **TC-AI01VE-AI01-005-06** [boundary] Backspace khi còn 2 đỉnh xóa đỉnh cuối, còn lại 1 đỉnh
- [ ] **TC-AI01VE-AI01-005-07** [boundary] Backspace khi chỉ còn 1 đỉnh (biên dưới)
- [ ] **TC-AI01VE-AI01-005-08** [negative] Backspace khi chưa đặt đỉnh nào trong hình Key Point
- [ ] **TC-AI01VE-AI01-005-11** [authorization] Region do AI sinh (Auto) có dữ liệu polygon, không có trường công cụ
- [ ] **TC-AI01VE-AI01-005-13** [exception] Đổi công cụ sang Polygon khi đang vẽ Key Point dở thì hình dở bị hủy

## REQ-AI01VE-AI01-006 — Ràng buộc A-1 và A-2: số nhãn/frame/slice của region và số region mỗi frame+slice
- [ ] **TC-AI01VE-AI01-006-01** [happy] Vẽ 1 region PN: region có đúng 1 nhãn, 1 frame, 1 slice
- [ ] **TC-AI01VE-AI01-006-02** [happy] Vẽ 3 region PN liên tiếp trên cùng frame + slice: cả 3 đều được tạo và lưu
- [ ] **TC-AI01VE-AI01-006-03** [happy] Polygon và Key Point cùng nhãn PN trên cùng frame + slice đều được tạo
- [ ] **TC-AI01VE-AI01-006-04** [happy] Region chỉ gắn với 1 slice: sang slice khác thì region không hiển thị
- [ ] **TC-AI01VE-AI01-006-05** [negative] Click đỉnh khi chưa chọn nhãn (0 nhãn): không tạo region
- [ ] **TC-AI01VE-AI01-006-06** [boundary] Số nhãn tối đa của region là 1: AI-01 chỉ có một chip nhãn PN
- [ ] **TC-AI01VE-AI01-006-08** [authorization] Người dùng (annotator) vẽ region Manual PN: region có đúng 1 nhãn, 1 frame, 1 slice
- [ ] **TC-AI01VE-AI01-006-09** [authorization] AI (nguồn Auto) sinh region PN: mỗi region có đúng 1 nhãn, 1 frame, 1 slice
- [ ] **TC-AI01VE-AI01-006-10** [exception] Mất kết nối khi đang vẽ region PN thứ 2: hành vi lưu region chưa được spec quy định
- [ ] **TC-AI01VE-AI01-006-11** [exception] Double-click kết thúc polygon: chỉ tạo 1 region, không tạo region trùng

## REQ-AI01VE-AI01-007 — Ràng buộc A-3: polygon tối thiểu 3 đỉnh và không tự cắt
- [ ] **TC-AI01VE-AI01-007-01** [happy] Đóng hình Polygon với đúng 3 đỉnh không tự cắt tạo region
- [ ] **TC-AI01VE-AI01-007-02** [negative] Cố đóng hình khi chỉ có 2 đỉnh bị từ chối, không tạo region
- [ ] **TC-AI01VE-AI01-007-04** [negative] Đóng hình tự cắt (hình nơ) bị từ chối, không tạo region
- [ ] **TC-AI01VE-AI01-007-05** [boundary] Polygon 4 đỉnh không tự cắt (min+1) đóng được và tạo region
- [ ] **TC-AI01VE-AI01-007-07** [exception] Thao tác lặp double-click khi hình tự cắt không tạo region trùng

## REQ-AI01VE-AI01-008 — Ràng buộc A-5: region phải nằm trong vùng ảnh
- [ ] **TC-AI01VE-AI01-008-01** [happy] Vẽ polygon có mọi đỉnh trong ảnh: region được tạo
- [ ] **TC-AI01VE-AI01-008-02** [negative] Đóng hình có một đỉnh ngoài ảnh: bị báo lỗi, không tạo region
- [ ] **TC-AI01VE-AI01-008-03** [boundary] Đỉnh đúng trên mép ảnh (x = 0): kết quả theo quy tắc chưa xác nhận
- [ ] **TC-AI01VE-AI01-008-04** [boundary] Đỉnh cách mép trái 1 px (x = 1, trong ảnh): region được tạo
- [ ] **TC-AI01VE-AI01-008-05** [boundary] Đỉnh cách mép trái 1 px ra ngoài (x = -1): bị báo lỗi, không tạo region
- [ ] **TC-AI01VE-AI01-008-06** [authorization] AI (nguồn Auto) sinh region có mọi đỉnh trong ảnh: region Auto được hiển thị
- [ ] **TC-AI01VE-AI01-008-11** [boundary] Dán cùng frame + slice, đỉnh bị đẩy +10 px vẫn trong ảnh (cách mép 11 px): region được tạo

## REQ-AI01VE-AI01-009 — Tạo region PN: kết quả sau khi vẽ xong
- [ ] **TC-AI01VE-AI01-009-01** [happy] Vẽ xong 1 Polygon thêm đúng một dòng mới vào bảng
- [ ] **TC-AI01VE-AI01-009-02** [happy] Dòng mới có Source = Manual
- [ ] **TC-AI01VE-AI01-009-03** [happy] Cột Time của dòng mới bằng frame đang xem
- [ ] **TC-AI01VE-AI01-009-04** [happy] Cột Slice của dòng mới bằng slice đang xem
- [ ] **TC-AI01VE-AI01-009-05** [happy] Region vừa vẽ có màu PN và badge trên ảnh
- [ ] **TC-AI01VE-AI01-009-06** [happy] Timeline có mốc tại frame hiện tại khi frame chưa có mốc
- [ ] **TC-AI01VE-AI01-009-07** [happy] Timeline giữ một mốc khi vẽ thêm region cùng frame
- [ ] **TC-AI01VE-AI01-009-08** [happy] Key Point hoàn tất tạo đúng một dòng, không hiện tên công cụ
- [ ] **TC-AI01VE-AI01-009-09** [happy] Sau khi vẽ xong, component và nhãn vẫn được chọn để vẽ region tiếp theo
- [ ] **TC-AI01VE-AI01-009-10** [authorization] Người dùng (annotator) vẽ xong region được tạo với Source = Manual
- [ ] **TC-AI01VE-AI01-009-11** [authorization] Region do AI sinh giữ Source = Auto, không thành dòng Manual
- [ ] **TC-AI01VE-AI01-009-12** [exception] Double-click kết thúc Key Point không tạo region hoặc dòng trùng
- [ ] **TC-AI01VE-AI01-009-13** [negative] Chưa chọn component và nhãn: vẽ không tạo region và không thêm dòng
- [ ] **TC-AI01VE-AI01-009-14** [negative] Polygon cạnh cắt nhau không đóng được nên không thêm dòng
- [ ] **TC-AI01VE-AI01-009-15** [negative] Hình có đỉnh ngoài ảnh không đóng được nên không thêm dòng
- [ ] **TC-AI01VE-AI01-009-16** [negative] Esc giữa chừng khi vẽ hủy hình dở, không thêm dòng

## REQ-AI01VE-AI01-010 — Hình Key Point dở dang được giữ khi đổi frame/slice
- [ ] **TC-AI01VE-AI01-010-01** [happy] Đổi frame bằng ← / → rồi quay lại: hình Key Point dở còn và vẽ tiếp được
- [ ] **TC-AI01VE-AI01-010-02** [happy] Đổi slice bằng ↑ / ↓ rồi quay lại: hình Key Point dở vẫn còn
- [ ] **TC-AI01VE-AI01-010-03** [happy] Đổi frame / slice bằng wheel, thanh trượt, timeline, dòng bảng: hình dở không bị hủy
- [ ] **TC-AI01VE-AI01-010-04** [happy] Hoàn tất hình dở sau khi quay lại: region lưu theo frame và slice của ảnh gốc
- [ ] **TC-AI01VE-AI01-010-05** [happy] Chip hiển thị đúng F và S của hình dở khi đang giữ hình ở ảnh khác
- [ ] **TC-AI01VE-AI01-010-06** [negative] Không có hình dở đang được giữ thì không có chip trên đầu ảnh
- [ ] **TC-AI01VE-AI01-010-07** [negative] Đổi frame khi đang giữ hình dở không tạo region, không thêm dòng bảng, không thêm mốc timeline
- [ ] **TC-AI01VE-AI01-010-08** [boundary] Chỉ đổi sang ảnh khác mà chưa bắt đầu hình mới: hình dở ở ảnh cũ vẫn được giữ
- [ ] **TC-AI01VE-AI01-010-09** [boundary] Cùng frame nhưng khác slice là ảnh khác: bắt đầu hình mới ở slice khác thì hình dở ở slice cũ bị bỏ
- [ ] **TC-AI01VE-AI01-010-11** [boundary] Chỉ giữ một hình dở: chuỗi A dở -> B bắt đầu -> C bắt đầu chỉ còn hình ở C
- [ ] **TC-AI01VE-AI01-010-12** [happy] Esc hủy hình dở đang được giữ: chip biến mất và quay lại ảnh cũ không còn hình
- [ ] **TC-AI01VE-AI01-010-13** [boundary] Khi đang xem đúng frame + slice của hình dở: chip hiển thị hay không [CẦN XÁC NHẬN]
- [ ] **TC-AI01VE-AI01-010-14** [exception] Đổi giếng khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-15** [exception] Đổi dish khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-16** [exception] Đổi công cụ khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-17** [exception] Đổi nhãn khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-18** [exception] Đổi module khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-19** [exception] Đổi tab khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-20** [exception] Vào chế độ edit mode khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-21** [exception] Paste (Ctrl+V) khi đang giữ hình dở: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-010-22** [authorization] Người dùng (annotator) được phép giữ hình dở qua đổi frame và vẽ tiếp
- [ ] **TC-AI01VE-AI01-010-24** [exception] Đổi frame lặp nhiều lần khi đang giữ hình dở: vẫn chỉ một hình dở, không nhân bản

## REQ-AI01VE-AI01-011 — Chọn region và sửa đỉnh (Move vertex) ở chế độ edit
- [ ] **TC-AI01VE-AI01-011-01** [happy] Click region trên ảnh khi không có công cụ vẽ thì region được chọn
- [ ] **TC-AI01VE-AI01-011-02** [happy] Click dòng bảng của region thì region được chọn trên ảnh
- [ ] **TC-AI01VE-AI01-011-03** [happy] Ở edit mode, kéo một đỉnh sang vị trí hợp lệ thì đỉnh di chuyển và hình cập nhật
- [ ] **TC-AI01VE-AI01-011-04** [happy] Một lần kéo đỉnh là một bước undo, Ctrl+Z hoàn tác cả lần kéo
- [ ] **TC-AI01VE-AI01-011-05** [happy] Hai lần kéo đỉnh liên tiếp tạo hai bước undo tách biệt
- [ ] **TC-AI01VE-AI01-011-06** [negative] Kéo đỉnh của region không ở edit mode thì đỉnh không di chuyển
- [ ] **TC-AI01VE-AI01-011-07** [negative] Ở edit mode của region A, kéo đỉnh của region B (không edit) thì B không di chuyển
- [ ] **TC-AI01VE-AI01-011-09** [exception] Nhấn Delete khi đang kéo đỉnh thì region không bị xóa
- [ ] **TC-AI01VE-AI01-011-10** [authorization] Người dùng được phép kéo đỉnh region Auto ở edit mode
- [ ] **TC-AI01VE-AI01-011-11** [authorization] Vai trò AI (nguồn Auto) không có quyền kéo đỉnh: cơ chế chặn chưa được spec mô tả

## REQ-AI01VE-AI01-012 — Di chuyển cả polygon bằng kéo bên trong region (edit mode)
- [ ] **TC-AI01VE-AI01-012-01** [happy] Kéo bên trong region đang edit tới vị trí hợp lệ: toàn bộ polygon tịnh tiến theo
- [ ] **TC-AI01VE-AI01-012-02** [happy] Một lần kéo là một bước undo: Ctrl+Z đưa polygon về hình trước khi kéo
- [ ] **TC-AI01VE-AI01-012-03** [happy] Mỗi lần kéo là một bước undo riêng: hai lần kéo liên tiếp, một Ctrl+Z chỉ hoàn tác lần thứ hai
- [ ] **TC-AI01VE-AI01-012-04** [negative] Ngoài edit mode, kéo bên trong region không di chuyển region
- [ ] **TC-AI01VE-AI01-012-06** [negative] Kéo bên trong region làm hình ra ngoài ảnh: hiện viền đứt đỏ và gợi ý khi đang kéo, không clamp
- [ ] **TC-AI01VE-AI01-012-07** [negative] Thả chuột khi hình ra ngoài ảnh: region bị từ chối và quay về hình trước khi kéo
- [ ] **TC-AI01VE-AI01-012-09** [boundary] Ngưỡng bắt đầu kéo: rê dưới ngưỡng không di chuyển region, vượt ngưỡng thì mọi đỉnh tịnh tiến cùng delta
- [ ] **TC-AI01VE-AI01-012-10** [authorization] Người dùng kéo region Auto do AI sinh ở edit mode: được phép, region chuyển sang Manual
- [ ] **TC-AI01VE-AI01-012-12** [exception] Nhấn Delete khi đang giữ chuột kéo region: region không bị xóa

## REQ-AI01VE-AI01-013 — Di chuyển cả polygon bằng badge số (edit mode)
- [ ] **TC-AI01VE-AI01-013-02** [happy] Hover badge ở edit mode: con trỏ là bàn tay mở
- [ ] **TC-AI01VE-AI01-013-03** [happy] Kéo badge ở edit mode: con trỏ là bàn tay nắm
- [ ] **TC-AI01VE-AI01-013-04** [happy] Kéo badge tịnh tiến mọi đỉnh cùng một delta, hình không đổi
- [ ] **TC-AI01VE-AI01-013-05** [happy] Badge đi theo polygon sau khi kéo badge
- [ ] **TC-AI01VE-AI01-013-06** [happy] Sau khi kéo badge, region vẫn được chọn và vẫn ở edit mode
- [ ] **TC-AI01VE-AI01-013-07** [happy] Chế độ edit thắng công cụ vẽ đang chọn khi kéo badge
- [ ] **TC-AI01VE-AI01-013-08** [happy] Nhấn (không kéo) trong vùng badge không kết thúc edit mode
- [ ] **TC-AI01VE-AI01-013-09** [happy] Ưu tiên badge khi điểm nhấn vừa trong vùng badge vừa gần đỉnh
- [ ] **TC-AI01VE-AI01-013-12** [negative] Kéo dưới ngưỡng kéo hệ thống không làm badge di chuyển
- [ ] **TC-AI01VE-AI01-013-13** [negative] Kéo badge làm hình ra ngoài ảnh bị từ chối khi thả
- [ ] **TC-AI01VE-AI01-013-15** [boundary] Vùng bắt badge 13 px tính theo màn hình, không đổi theo zoom
- [ ] **TC-AI01VE-AI01-013-16** [authorization] Người dùng kéo badge region Auto: hình đổi và Source chuyển Manual
- [ ] **TC-AI01VE-AI01-013-18** [negative] Badge của region khác không có tay kéo và không đổi con trỏ
- [ ] **TC-AI01VE-AI01-013-19** [exception] Nhấn Delete khi đang kéo badge không xóa region

## REQ-AI01VE-AI01-014 — Quy tắc chung của các thao tác kéo khi edit: ưu tiên bắt, ngưỡng kéo, cảnh báo trực tiếp, từ chối khi thả
- [ ] **TC-AI01VE-AI01-014-01** [happy] Kéo đỉnh hợp lệ sau khi vượt ngưỡng kéo
- [ ] **TC-AI01VE-AI01-014-02** [happy] Badge được ưu tiên hơn đỉnh khi vùng bắt chồng nhau
- [ ] **TC-AI01VE-AI01-014-03** [happy] Đỉnh được ưu tiên hơn cạnh khi cùng nằm trong vùng bắt
- [ ] **TC-AI01VE-AI01-014-04** [happy] Nhấn bên trong region (thấp nhất trong thứ tự ưu tiên) kéo tịnh tiến cả polygon
- [ ] **TC-AI01VE-AI01-014-05** [happy] Cạnh được ưu tiên hơn bên trong region: kéo sinh đỉnh mới
- [ ] **TC-AI01VE-AI01-014-06** [happy] Click trên cạnh dưới ngưỡng kéo thì thêm đỉnh tại điểm nhấn
- [ ] **TC-AI01VE-AI01-014-08** [negative] Thả đỉnh ra ngoài ảnh: region quay về hình cũ kèm gợi ý
- [ ] **TC-AI01VE-AI01-014-09** [happy] Kéo đỉnh làm hình tự cắt: viền đứt đỏ và gợi ý khi đang kéo
- [ ] **TC-AI01VE-AI01-014-11** [happy] Một lần kéo hợp lệ là một bước undo
- [ ] **TC-AI01VE-AI01-014-12** [happy] Kéo hợp lệ region Auto chuyển Source từ Auto sang Manual
- [ ] **TC-AI01VE-AI01-014-13** [negative] Kéo bị từ chối không chuyển Source của region Auto
- [ ] **TC-AI01VE-AI01-014-14** [negative] Kéo bị từ chối không tạo bước undo
- [ ] **TC-AI01VE-AI01-014-15** [boundary] Đỉnh cách đúng 8 px vẫn được bắt là đỉnh (giới hạn trên)
- [ ] **TC-AI01VE-AI01-014-16** [boundary] Điểm cách đỉnh 9 px không còn là vùng đỉnh (vượt giới hạn trên)
- [ ] **TC-AI01VE-AI01-014-17** [boundary] Điểm cách cạnh đúng 6 px vẫn được bắt là cạnh (giới hạn trên)
- [ ] **TC-AI01VE-AI01-014-18** [boundary] Điểm cách cạnh 7 px không còn là vùng cạnh (vượt giới hạn trên)
- [ ] **TC-AI01VE-AI01-014-19** [boundary] Di chuyển dưới ngưỡng kéo trên đỉnh không làm thay đổi hình
- [ ] **TC-AI01VE-AI01-014-20** [boundary] Kéo bắt đầu khi di chuyển vượt đúng ngưỡng kéo (T+1)
- [ ] **TC-AI01VE-AI01-014-21** [exception] Kéo ra ngoài ảnh rồi kéo lại vào trong trước khi thả: hình được chấp nhận
- [ ] **TC-AI01VE-AI01-014-22** [authorization] Người dùng kéo đỉnh region Manual ở edit mode được phép

## REQ-AI01VE-AI01-015 — Thêm đỉnh (Add vertex) ở chế độ edit
- [ ] **TC-AI01VE-AI01-015-01** [happy] Click đúng trên cạnh mở: thêm đỉnh ngay sau đỉnh đầu của cạnh
- [ ] **TC-AI01VE-AI01-015-02** [happy] Click trên cạnh đóng: đỉnh được thêm vào cuối đường bao
- [ ] **TC-AI01VE-AI01-015-03** [happy] Nhấn và kéo cạnh tới vị trí hợp lệ: đỉnh mới đi theo con trỏ và dừng tại nơi thả
- [ ] **TC-AI01VE-AI01-015-04** [happy] Ctrl+Z sau khi thêm đỉnh: một bước undo tên 'Add vertex'
- [ ] **TC-AI01VE-AI01-015-05** [happy] Thêm đỉnh trên region Auto: Source chuyển Manual, ai_original giữ hình AI gốc
- [ ] **TC-AI01VE-AI01-015-06** [happy] Thêm đỉnh lần thứ hai trên region đã Manual: ai_original vẫn là hình trước lần sửa đầu tiên
- [ ] **TC-AI01VE-AI01-015-07** [negative] Ngoài chế độ edit: nhấn trên cạnh không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-10** [negative] Nhấn trên badge ở chế độ edit: badge được ưu tiên, không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-12** [boundary] Biên vùng đỉnh 8 px: cách đỉnh 7 px không thêm, cách đỉnh 9 px thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-13** [boundary] Ngưỡng kéo: dưới ngưỡng là click thêm đỉnh tại chỗ nhấn, vượt ngưỡng là kéo đỉnh theo con trỏ
- [ ] **TC-AI01VE-AI01-015-14** [boundary] Điểm cách đỉnh không quá 0.001 px ảnh: không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-15** [boundary] Cạnh ngắn khoảng 16 px: giữa cạnh không bắt được ở zoom thường, zoom vào thì bắt được
- [ ] **TC-AI01VE-AI01-015-16** [authorization] Vai trò Người dùng (annotator) thêm đỉnh ở chế độ edit: được phép
- [ ] **TC-AI01VE-AI01-015-18** [exception] Esc khi đang kéo đỉnh mới: hủy, không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-19** [exception] Nhấn đúp trên cạnh: chỉ thêm đúng một đỉnh
- [ ] **TC-AI01VE-AI01-015-20** [happy] Hover cue: rê chuột trong 6 px của cạnh hiện vòng tròn trắng có dấu '+' và con trỏ chữ thập
- [ ] **TC-AI01VE-AI01-015-21** [boundary] Biên 6 px của hover cue: cách cạnh 6 px có cue, 7 px không có
- [ ] **TC-AI01VE-AI01-015-22** [negative] Hover gần đỉnh trong 8 px: không hiện cue
- [ ] **TC-AI01VE-AI01-015-23** [negative] Hover trên badge: không hiện cue
- [ ] **TC-AI01VE-AI01-015-24** [negative] Ngoài chế độ edit: rê gần cạnh không hiện cue
- [ ] **TC-AI01VE-AI01-015-25** [negative] Đang kéo (nhấn giữ): hover cue bị ẩn
- [ ] **TC-AI01VE-AI01-015-26** [exception] Con trỏ rời ảnh: hover cue bị ẩn

## REQ-AI01VE-AI01-016 — Xóa đỉnh (Delete vertex) bằng menu chuột phải
- [ ] **TC-AI01VE-AI01-016-01** [happy] Chuột phải gần đỉnh ở edit mode mở menu có Delete vertex ở trạng thái bật
- [ ] **TC-AI01VE-AI01-016-02** [happy] Chọn Delete vertex trên polygon 5 đỉnh thì đỉnh bị xóa
- [ ] **TC-AI01VE-AI01-016-03** [happy] Sau khi mở menu Delete vertex, region vẫn được chọn và ở edit mode
- [ ] **TC-AI01VE-AI01-016-05** [happy] Xóa đỉnh trên region Auto chuyển Source thành Manual và giữ ai_original
- [ ] **TC-AI01VE-AI01-016-06** [happy] Phím Delete khi đang nhắm một đỉnh vẫn xóa cả region
- [ ] **TC-AI01VE-AI01-016-07** [authorization] Người dùng (annotator) được phép xóa đỉnh ở edit mode
- [ ] **TC-AI01VE-AI01-016-09** [negative] Chuột phải gần đỉnh khi region không ở edit mode không mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-12** [boundary] Biên 7 px (max-1) của vùng 8 px: mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-13** [boundary] Biên 8 px (max) của vùng đỉnh: kết quả cần xác nhận
- [ ] **TC-AI01VE-AI01-016-15** [boundary] Polygon đúng 3 đỉnh: mục Delete vertex bị vô hiệu
- [ ] **TC-AI01VE-AI01-016-16** [boundary] Polygon 4 đỉnh (min+1): mục Delete vertex bật, xóa xong còn 3 đỉnh
- [ ] **TC-AI01VE-AI01-016-18** [exception] Sau khi xóa bị từ chối, Ctrl+Z hoàn tác bước trước đó chứ không phải Delete vertex

## REQ-AI01VE-AI01-017 — Sao chép một polygon (Ctrl+C)
- [ ] **TC-AI01VE-AI01-017-02** [happy] Ctrl+C không làm thay đổi region nguồn
- [ ] **TC-AI01VE-AI01-017-03** [boundary] Clipboard giữ đúng một polygon: copy region B sau region A thì chỉ còn B
- [ ] **TC-AI01VE-AI01-017-04** [negative] Ctrl+C khi chưa chọn region nào: không làm gì, không thông báo
- [ ] **TC-AI01VE-AI01-017-05** [authorization] Người dùng sao chép region do AI sinh (Auto): được phép, nguồn vẫn Auto
- [ ] **TC-AI01VE-AI01-017-07** [exception] Clipboard theo từng module: copy ở AI-02 không ghi đè polygon đã copy ở AI-01

## REQ-AI01VE-AI01-018 — Dán một polygon (Ctrl+V)
- [ ] **TC-AI01VE-AI01-018-01** [happy] Dán cùng frame + slice: region mới lệch +10 px ảnh theo x và y
- [ ] **TC-AI01VE-AI01-018-02** [happy] Region dán có ID mới và Source = Manual
- [ ] **TC-AI01VE-AI01-018-03** [happy] Region dán ở trạng thái visible
- [ ] **TC-AI01VE-AI01-018-04** [happy] Region dán được chọn và ở edit mode
- [ ] **TC-AI01VE-AI01-018-05** [happy] Copy region Auto rồi dán: region mới là Manual và không có ai_original
- [ ] **TC-AI01VE-AI01-018-06** [happy] Dán ở frame/slice khác: region mới ở cùng tọa độ ảnh, không lệch
- [ ] **TC-AI01VE-AI01-018-07** [happy] Chế độ composite: frame hiện tại và slice của region nguồn
- [ ] **TC-AI01VE-AI01-018-08** [happy] Clipboard giữ khi đổi frame/slice và dán được tiếp
- [ ] **TC-AI01VE-AI01-018-10** [happy] Ctrl+Z sau khi dán gỡ region mới
- [ ] **TC-AI01VE-AI01-018-11** [boundary] Dán khi cùng frame + slice, đỉnh cách mép phải ảnh 1 px sau khi dịch: region được tạo
- [ ] **TC-AI01VE-AI01-018-13** [boundary] Dán khi đỉnh sau khi dịch +10 px vượt mép phải 1 px: bị từ chối, không tạo region
- [ ] **TC-AI01VE-AI01-018-14** [boundary] Dán khi đỉnh sau khi dịch +10 px vượt mép dưới 1 px (trục y): bị từ chối
- [ ] **TC-AI01VE-AI01-018-16** [negative] Clipboard rỗng: Ctrl+V im lặng, không thay đổi
- [ ] **TC-AI01VE-AI01-018-17** [negative] Clipboard chỉ dùng trong module gốc: Ctrl+V ở AI-02 không dán
- [ ] **TC-AI01VE-AI01-018-18** [exception] Đổi giếng: clipboard bị xóa, Ctrl+V không làm gì
- [ ] **TC-AI01VE-AI01-018-19** [exception] Đổi dish: clipboard bị xóa, Ctrl+V không làm gì
- [ ] **TC-AI01VE-AI01-018-21** [authorization] Người dùng (annotator) dán một region thành công

## REQ-AI01VE-AI01-019 — Sao chép / dán nhiều region
- [ ] **TC-AI01VE-AI01-019-01** [happy] Ctrl+V sau khi copy 3 region tạo 3 region mới trên cùng frame + slice
- [ ] **TC-AI01VE-AI01-019-02** [happy] Ctrl+V nhiều region là một bước undo tên 'Paste 3 regions'
- [ ] **TC-AI01VE-AI01-019-03** [happy] Menu bảng 'Copy 3 regions' sao chép đúng 3 region đã chọn
- [ ] **TC-AI01VE-AI01-019-05** [happy] Sao chép nhiều region theo thứ tự bảng, không theo thứ tự chọn
- [ ] **TC-AI01VE-AI01-019-06** [happy] Dán nhiều region cùng frame + slice: mỗi region lệch +10 px theo x và y
- [ ] **TC-AI01VE-AI01-019-07** [happy] Chế độ composite: mỗi region dán giữ slice của region nguồn
- [ ] **TC-AI01VE-AI01-019-08** [happy] Dán nhiều region từ nguồn Auto: Source = Manual, không có ai_original
- [ ] **TC-AI01VE-AI01-019-09** [happy] Dán nhiều region sang frame khác: giữ tọa độ ảnh, không lệch +10 px
- [ ] **TC-AI01VE-AI01-019-10** [negative] Dán 3 region, 1 region ra ngoài ảnh: dán 2 và hiện gợi ý '2 of 3 regions pasted – 1 outside the image'
- [ ] **TC-AI01VE-AI01-019-11** [boundary] Dán 3 region đều ra ngoài ảnh: không tạo region nào, gợi ý theo dạng '0 of 3'
- [ ] **TC-AI01VE-AI01-019-12** [boundary] Ranh giới +10 px: đỉnh cách mép 11 px được dán; đỉnh đúng mép sau dịch cần xác nhận
- [ ] **TC-AI01VE-AI01-019-13** [happy] Sau khi dán nhiều region: tất cả được chọn và không ở edit mode
- [ ] **TC-AI01VE-AI01-019-14** [happy] Copy đúng 1 region rồi dán: region mới được chọn và ở edit mode
- [ ] **TC-AI01VE-AI01-019-15** [authorization] Vai trò Người dùng được phép sao chép và dán nhiều region
- [ ] **TC-AI01VE-AI01-019-17** [exception] Đổi giếng hoặc dish sau khi copy nhiều region: clipboard bị xóa, Ctrl+V không làm gì
- [ ] **TC-AI01VE-AI01-019-19** [negative] Dán nhiều region khi kích thước ảnh khác ảnh nguồn: không region nào được dán, không scale

## REQ-AI01VE-AI01-020 — Kết quả sửa: Auto chuyển Manual, giữ hình gốc AI, cập nhật tức thì
- [ ] **TC-AI01VE-AI01-020-01** [happy] Kéo đỉnh region Auto hợp lệ: Source chuyển Auto → Manual
- [ ] **TC-AI01VE-AI01-020-02** [happy] Kéo bên trong region Auto (di chuyển cả polygon) hợp lệ: Source chuyển Manual
- [ ] **TC-AI01VE-AI01-020-03** [authorization] Người dùng sửa region Auto bằng kéo badge: Source chuyển Manual
- [ ] **TC-AI01VE-AI01-020-04** [happy] Sau lần sửa đầu tiên, ai_original giữ hình AI trước khi sửa
- [ ] **TC-AI01VE-AI01-020-05** [exception] Sửa lần thứ hai trên region đã Manual: ai_original vẫn là hình AI gốc
- [ ] **TC-AI01VE-AI01-020-06** [happy] Dòng bảng cập nhật ngay sau khi sửa, không cần thao tác thêm
- [ ] **TC-AI01VE-AI01-020-07** [happy] Hình region trên ảnh cập nhật ngay sau khi sửa, không cần thao tác thêm
- [ ] **TC-AI01VE-AI01-020-08** [negative] Kéo đỉnh ra ngoài ảnh rồi thả: bị từ chối, Source vẫn Auto
- [ ] **TC-AI01VE-AI01-020-09** [negative] Click dưới ngưỡng kéo trên đỉnh không chuyển Source
- [ ] **TC-AI01VE-AI01-020-10** [negative] Kéo đỉnh khi region không ở edit mode không chuyển Source
- [ ] **TC-AI01VE-AI01-020-11** [authorization] Vai trò AI: region do AI sinh giữ Source Auto khi không có thao tác sửa
- [ ] **TC-AI01VE-AI01-020-12** [exception] Ctrl+Z sau khi sửa lần đầu: hoàn tác một bước, trạng thái Source

## REQ-AI01VE-AI01-021 — Ẩn/hiện và xóa region qua biểu tượng trên dòng bảng
- [ ] **TC-AI01VE-AI01-021-02** [happy] Bấm thùng rác để xóa region và hiện toast Undo
- [ ] **TC-AI01VE-AI01-021-03** [happy] Chọn region rồi nhấn Delete để xóa và hiện toast Undo
- [ ] **TC-AI01VE-AI01-021-04** [happy] Bấm Undo trên toast để khôi phục region vừa xóa bằng thùng rác
- [ ] **TC-AI01VE-AI01-021-05** [happy] Xóa bằng Delete một region đang ẩn
- [ ] **TC-AI01VE-AI01-021-06** [happy] Xóa bằng Delete một region không nằm ở frame đang hiển thị
- [ ] **TC-AI01VE-AI01-021-07** [authorization] Người dùng (annotator) được ẩn/hiện và xóa region
- [ ] **TC-AI01VE-AI01-021-09** [negative] Nhấn Delete khi chưa chọn region nào
- [ ] **TC-AI01VE-AI01-021-10** [negative] Nhấn Delete khi đang ở tab khác Feedback
- [ ] **TC-AI01VE-AI01-021-11** [negative] Nhấn Delete khi đang gõ trong ô Memo
- [ ] **TC-AI01VE-AI01-021-12** [exception] Nhấn Delete khi đang giữ chuột kéo chỉnh sửa region
- [ ] **TC-AI01VE-AI01-021-13** [exception] Nhấn Delete khi đang kéo timeline
- [ ] **TC-AI01VE-AI01-021-14** [exception] Nhấn Delete khi đang vẽ dở một Key Point

## REQ-AI01VE-AI01-022 — Phím Delete xóa region đang chọn
- [ ] **TC-AI01VE-AI01-022-01** [happy] Delete xóa region đang chọn, hiện toast Region removed có Undo
- [ ] **TC-AI01VE-AI01-022-02** [happy] Bấm Undo trên toast khôi phục region đã xóa bằng Delete
- [ ] **TC-AI01VE-AI01-022-03** [happy] Ctrl+Z khôi phục region vừa xóa bằng Delete
- [ ] **TC-AI01VE-AI01-022-04** [happy] Mỗi lần Delete là một bước undo riêng
- [ ] **TC-AI01VE-AI01-022-05** [happy] Delete xóa region ở frame và slice khác đang hiển thị
- [ ] **TC-AI01VE-AI01-022-06** [happy] Delete xóa region đang ẩn
- [ ] **TC-AI01VE-AI01-022-07** [happy] Delete khi region đang ở edit mode: xóa region, kết thúc edit mode và selection
- [ ] **TC-AI01VE-AI01-022-08** [negative] Delete khi không chọn region thì không làm gì
- [ ] **TC-AI01VE-AI01-022-09** [negative] Delete bị bỏ qua khi đang vẽ dở Key Point
- [ ] **TC-AI01VE-AI01-022-10** [negative] Delete bị bỏ qua khi đang vẽ Polygon dở (click từng đỉnh)
- [ ] **TC-AI01VE-AI01-022-11** [negative] Delete bị bỏ qua khi đang giữ chuột kéo đỉnh (edit drag)
- [ ] **TC-AI01VE-AI01-022-12** [negative] Delete bị bỏ qua khi đang kéo timeline
- [ ] **TC-AI01VE-AI01-022-13** [negative] Delete không xóa region khi đang ở tab khác Feedback
- [ ] **TC-AI01VE-AI01-022-15** [negative] Delete khi đang gõ trong ô Memo chỉ xóa ký tự, không xóa region
- [ ] **TC-AI01VE-AI01-022-16** [authorization] Người dùng (annotator) được phép xóa region bằng Delete
- [ ] **TC-AI01VE-AI01-022-19** [exception] Delete chỉ xóa region của module hiện tại

## REQ-AI01VE-AI01-023 — Mô hình dữ liệu Region của AI-01
- [ ] **TC-AI01VE-AI01-023-02** [happy] Region PN vẽ ở AI-01 có module = AI01 và label = PN
- [ ] **TC-AI01VE-AI01-023-03** [happy] Region PN do người dùng vẽ có source = Manual và ai_original = null
- [ ] **TC-AI01VE-AI01-023-04** [happy] Region PN Auto chưa được sửa có ai_original = null
- [ ] **TC-AI01VE-AI01-023-09** [authorization] Người dùng sửa region Auto: source chuyển Manual, ai_original giữ hình AI trước lần sửa đầu tiên
- [ ] **TC-AI01VE-AI01-023-10** [authorization] Region PN do AI sinh ra có source = Auto, module = AI01, label = PN

## REQ-AI01BANG-TIMELINE-001 — Dải Legend và cờ "現在" của timeline
- [ ] **TC-AI01BANG-TIMELINE-001-03** [happy] Năm dải xếp đúng thứ tự trên xuống với Y quy định
- [ ] **TC-AI01BANG-TIMELINE-001-06** [boundary] Biên Y của Label lane: Y=17 và Y=29
- [ ] **TC-AI01BANG-TIMELINE-001-07** [boundary] Biên Y của Hour axis: Y=62 và Y=80

## REQ-AI01BANG-TIMELINE-002 — Dải Phase band và trục giờ (Hour axis)
- [ ] **TC-AI01BANG-TIMELINE-002-04** [boundary] Vạch 0 h và 240 h nằm đúng mép thang, không vẽ vạch ngoài mép
- [ ] **TC-AI01BANG-TIMELINE-002-06** [boundary] Biên trên và biên dưới của trục giờ khớp Y 62–80
- [ ] **TC-AI01BANG-TIMELINE-002-08** [authorization] Người dùng (annotator) xem được phase band và trục giờ, rê chuột xem tooltip

## REQ-AI01BANG-TIMELINE-003 — Dải Image availability (có ảnh / chưa có ảnh)
- [ ] **TC-AI01BANG-TIMELINE-003-02** [happy] Dải Image availability đổi theo giếng đang chọn
- [ ] **TC-AI01BANG-TIMELINE-003-06** [boundary] Biên ngang của dải: frame 0 h và frame 240 h
- [ ] **TC-AI01BANG-TIMELINE-003-09** [authorization] Người dùng (annotator) nhìn thấy phân biệt đậm/nhạt và xem tooltip khi hover
- [ ] **TC-AI01BANG-TIMELINE-003-10** [authorization] Annotator click vào vùng mờ trước frame đầu trên dải bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-003-11** [authorization] Annotator không kéo được đường 現在 xuyên qua dải Image availability
- [ ] **TC-AI01BANG-TIMELINE-003-13** [exception] Dải repaint theo dữ liệu ảnh mới khi model thay đổi

## REQ-AI01BANG-TIMELINE-004 — Công thức vị trí ngang trên timeline
- [ ] **TC-AI01BANG-TIMELINE-004-01** [happy] Vị trí x của 50 h theo công thức ở width 1000
- [ ] **TC-AI01BANG-TIMELINE-004-02** [happy] Ranh giới giai đoạn 20 h, 68 h, 168 h đặt đúng theo công thức ở width 1000
- [ ] **TC-AI01BANG-TIMELINE-004-07** [boundary] Giờ 0 (min) cho x = 8 px
- [ ] **TC-AI01BANG-TIMELINE-004-08** [boundary] Giờ 240 (max) cho x = width − 8 px
- [ ] **TC-AI01BANG-TIMELINE-004-15** [authorization] Annotator kéo marker hiện tại tại x = 770,6 px vẫn scrub được
- [ ] **TC-AI01BANG-TIMELINE-004-16** [authorization] Annotator không kéo được đường '現在' ở x ≈ 770,6 px
- [ ] **TC-AI01BANG-TIMELINE-004-17** [authorization] Record do AI tạo (Source = Auto) ở frame 120 h hiển thị đúng x = 500 px
- [ ] **TC-AI01BANG-TIMELINE-004-18** [exception] Đổi width từ 1000 sang 800 px thì đường '現在' được đặt lại theo công thức

## REQ-AI01BANG-TIMELINE-005 — Đường dọc "現在" cắt toàn bộ timeline và không kéo được
- [ ] **TC-AI01BANG-TIMELINE-005-02** [happy] Đường 現在 cùng hiển thị với marker frame hiện tại
- [ ] **TC-AI01BANG-TIMELINE-005-03** [happy] Đổi frame bằng slider: đường 現在 đứng yên, marker di chuyển
- [ ] **TC-AI01BANG-TIMELINE-005-05** [authorization] Annotator kéo được marker frame hiện tại, còn đường 現在 thì không
- [ ] **TC-AI01BANG-TIMELINE-005-06** [authorization] Annotator bị chặn khi kéo đường 現在
- [ ] **TC-AI01BANG-TIMELINE-005-07** [exception] Kéo marker đi qua đường 現在: đường 現在 không bị kéo theo

## REQ-AI01BANG-TIMELINE-006 — Label lane: mỗi frame có ≥ 1 region hiển thị có một dấu chấm (AI-01)
- [ ] **TC-AI01BANG-TIMELINE-006-01** [happy] Frame có 1 region trên 1 slice: đúng 1 chấm đặc tại frame đó
- [ ] **TC-AI01BANG-TIMELINE-006-07** [boundary] Biên slice: region chỉ ở slice đầu (1/101) hoặc slice cuối (101/101) vẫn có chấm
- [ ] **TC-AI01BANG-TIMELINE-006-09** [boundary] Biên số region hiển thị: 2 region, ẩn dần đến 0 thì chấm mất đúng lúc
- [ ] **TC-AI01BANG-TIMELINE-006-10** [exception] Đang kéo marker: chấm của frame có region vẫn hiển thị dưới marker
- [ ] **TC-AI01BANG-TIMELINE-006-11** [authorization] Annotator bị chặn: click vùng mờ trước frame đầu / sau frame cuối bị bỏ qua, chấm không đổi

## REQ-AI01BANG-TIMELINE-007 — Mark của label lane cập nhật trực tiếp và bỏ qua record bị ẩn
- [ ] **TC-AI01BANG-TIMELINE-007-01** [happy] Tạo region mới trên frame chưa có record: chấm xuất hiện ngay
- [ ] **TC-AI01BANG-TIMELINE-007-03** [happy] Ẩn region duy nhất của frame: chấm mất; hiện lại: chấm quay lại
- [ ] **TC-AI01BANG-TIMELINE-007-04** [happy] Frame có 2 region, ẩn 1: vẫn còn chấm
- [ ] **TC-AI01BANG-TIMELINE-007-05** [happy] Copy qua menu chuột phải rồi dán sang frame/slice khác: chấm ở frame đích xuất hiện, frame nguồn không đổi
- [ ] **TC-AI01BANG-TIMELINE-007-06** [happy] Chuyển region sang frame/slice khác: mark frame cũ mất, frame mới có chấm
- [ ] **TC-AI01BANG-TIMELINE-007-07** [happy] Redo sau Undo xoá region: chấm mất lại
- [ ] **TC-AI01BANG-TIMELINE-007-08** [boundary] Frame có 2 region đều ẩn: không có chấm; hiện 1 region: chấm trở lại
- [ ] **TC-AI01BANG-TIMELINE-007-11** [negative] Kéo region vi phạm ràng buộc hình học khi thả: bị từ chối, chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-007-12** [authorization] Annotator sửa region đang ở edit mode (được phép): region vẫn hiển thị, chấm giữ nguyên
- [ ] **TC-AI01BANG-TIMELINE-007-14** [exception] Xoá record ẩn khi frame còn region hiển thị khác: chấm giữ nguyên
- [ ] **TC-AI01BANG-TIMELINE-007-15** [exception] Xoá record ẩn duy nhất của frame: frame vẫn không có chấm
- [ ] **TC-AI01BANG-TIMELINE-007-17** [exception] Bấm mắt hai lần liên tiếp: trạng thái cuối khớp với chấm
- [ ] **TC-AI01BANG-TIMELINE-007-18** [exception] Chuyển frame rồi quay lại khi region đang ẩn: vẫn ẩn, không có chấm

## REQ-AI01BANG-TIMELINE-008 — Chấm của frame hiện tại được vẽ lớn hơn kèm vòng
- [ ] **TC-AI01BANG-TIMELINE-008-03** [happy] Khi đổi frame bằng phím →, kiểu chấm lớn chuyển sang frame mới
- [ ] **TC-AI01BANG-TIMELINE-008-04** [happy] Frame hiện tại có nhiều region trên nhiều slice chỉ có một chấm lớn
- [ ] **TC-AI01BANG-TIMELINE-008-05** [negative] Frame hiện tại có region nhưng tất cả đang ẩn: không có chấm lớn
- [ ] **TC-AI01BANG-TIMELINE-008-08** [exception] Xóa region cuối cùng của frame hiện tại: chấm lớn biến mất, Undo khôi phục

## REQ-AI01BANG-TIMELINE-009 — Mỗi module cung cấp mark cho timeline qua TimelineMarks(currentFrame)
- [ ] **TC-AI01BANG-TIMELINE-009-01** [happy] Chấm timeline khớp bảng Feedback khi record nằm ở hai frame
- [ ] **TC-AI01BANG-TIMELINE-009-03** [negative] Record bị ẩn không được vẽ chấm trên timeline
- [ ] **TC-AI01BANG-TIMELINE-009-04** [negative] Kéo region vi phạm A-3 / A-5 bị từ chối thì chấm timeline không đổi
- [ ] **TC-AI01BANG-TIMELINE-009-05** [boundary] Chấm timeline ở frame đầu và frame cuối của dải hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-009-06** [boundary] Record ở slice đầu và slice cuối đều tạo chấm cho frame
- [ ] **TC-AI01BANG-TIMELINE-009-08** [authorization] Record Source = Auto do AI tạo ra xuất hiện chấm trên timeline
- [ ] **TC-AI01BANG-TIMELINE-009-09** [authorization] Annotator không sửa được record khi không ở edit mode, chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-009-10** [exception] Undo và Redo cập nhật chấm timeline theo bảng
- [ ] **TC-AI01BANG-TIMELINE-009-11** [exception] Đổi module AI rồi quay lại: timeline chỉ vẽ mark của module đang chọn

## REQ-AI01BANG-TIMELINE-010 — Phạm vi hợp lệ của timeline và vùng bị làm mờ
- [ ] **TC-AI01BANG-TIMELINE-010-01** [happy] Press-and-drag trong vùng hợp lệ scrub tới frame cuối hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-010-02** [happy] Vùng trước frame đầu và sau frame cuối được vẽ mờ, vùng hợp lệ không mờ
- [ ] **TC-AI01BANG-TIMELINE-010-03** [negative] Hover vùng mờ hiển thị con trỏ not-allowed
- [ ] **TC-AI01BANG-TIMELINE-010-04** [negative] Press và kéo bắt đầu trong vùng mờ không scrub
- [ ] **TC-AI01BANG-TIMELINE-010-07** [boundary] Press đúng vạch frame cuối (biên hợp lệ trên) nhảy tới frame cuối
- [ ] **TC-AI01BANG-TIMELINE-010-09** [boundary] Tại frame cuối, press 3 px trong hit area nằm ở vùng mờ vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-010-11** [boundary] Kéo marker vượt frame cuối bị giới hạn tại frame cuối
- [ ] **TC-AI01BANG-TIMELINE-010-12** [authorization] Annotator click trong vùng hợp lệ được phép nhảy tới frame gần nhất
- [ ] **TC-AI01BANG-TIMELINE-010-14** [authorization] Annotator click vùng mờ sau frame cuối bị chặn

## REQ-AI01BANG-TIMELINE-012 — Click/nhấn trên timeline nhảy tới frame gần nhất và bắt marker
- [ ] **TC-AI01BANG-TIMELINE-012-02** [happy] Nhả chuột không di chuyển là click điều hướng
- [ ] **TC-AI01BANG-TIMELINE-012-03** [happy] Press-and-drag từ điểm trong phạm vi hợp lệ: marker và viewer bám theo con trỏ
- [ ] **TC-AI01BANG-TIMELINE-012-04** [happy] Con trỏ pointing hand ở vùng hợp lệ ngoài hit area marker
- [ ] **TC-AI01BANG-TIMELINE-012-09** [authorization] Annotator nhấn trong phạm vi hợp lệ gần frame cuối: nhảy tới 18:30
- [ ] **TC-AI01BANG-TIMELINE-012-10** [authorization] Annotator nhấn vùng mờ trước frame đầu bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-012-11** [exception] Mất chuột khi đang scrub (Alt+Tab): kết thúc kéo như nhả tại frame snap cuối
- [ ] **TC-AI01BANG-TIMELINE-012-12** [exception] Đổi giếng khi đang kéo: kết thúc kéo, không yêu cầu frame nào

## REQ-AI01BANG-TIMELINE-013 — Marker frame hiện tại
- [ ] **TC-AI01BANG-TIMELINE-013-04** [happy] Chấm mark AI-01 ở frame hiện tại vẫn hiển thị dưới marker

## REQ-AI01BANG-TIMELINE-014 — Kéo marker: vùng bắt (hit area)
- [ ] **TC-AI01BANG-TIMELINE-014-02** [authorization] Annotator (được phép) nhấn vào tam giác marker rồi kéo để scrub
- [ ] **TC-AI01BANG-TIMELINE-014-04** [boundary] Nhấn cách đường marker đúng 6 px phía trái: bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-05** [boundary] Nhấn cách đường marker 7 px: không bắt marker, xử lý như click thường
- [ ] **TC-AI01BANG-TIMELINE-014-07** [boundary] Nhấn ở mép trên label lane (y = 17 px) trong ±6 px: bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-08** [boundary] Nhấn cách đường 3 px ở dưới đáy hit area (y = 54 px): không thuộc hit area, xử lý như click thường
- [ ] **TC-AI01BANG-TIMELINE-014-10** [boundary] Frame cuối: nhấn phần hit area nằm trong vùng mờ vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-11** [boundary] Frame đầu: nhấn phần hit area nằm trước frame đầu vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-12** [authorization] Annotator nhấn vùng mờ ngoài hit area sau frame cuối: bị bỏ qua

## REQ-AI01BANG-TIMELINE-015 — Kéo marker: bám theo con trỏ, snap vào frame hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-015-01** [happy] Kéo marker giữa hai frame: marker nhảy tới frame gần nhất
- [ ] **TC-AI01BANG-TIMELINE-015-03** [boundary] Kéo quá frame cuối: marker dừng ở frame cuối 18:30
- [ ] **TC-AI01BANG-TIMELINE-015-04** [boundary] Kéo quá frame đầu: marker dừng ở frame đầu 10:00
- [ ] **TC-AI01BANG-TIMELINE-015-05** [happy] Kéo marker ra ngoài timeline theo chiều ngang: vẫn snap vào frame hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-015-07** [boundary] Đưa con trỏ ra ngoài phạm vi rồi quay lại: snap lại frame hợp lệ gần nhất
- [ ] **TC-AI01BANG-TIMELINE-015-09** [authorization] Annotator kéo marker frame hiện tại để scrub: được phép
- [ ] **TC-AI01BANG-TIMELINE-015-10** [authorization] Annotator kéo đường 現在: bị chặn, marker và frame không đổi
- [ ] **TC-AI01BANG-TIMELINE-015-11** [exception] Đổi well khi đang kéo marker: kết thúc kéo, không yêu cầu frame
- [ ] **TC-AI01BANG-TIMELINE-015-12** [exception] Mất focus cửa sổ khi đang kéo marker: kết thúc như nhả chuột tại frame snap cuối

## REQ-AI01BANG-TIMELINE-016 — Giới hạn tần suất yêu cầu frame khi kéo (throttle 100 ms)
- [ ] **TC-AI01BANG-TIMELINE-016-01** [happy] Kéo nhanh qua nhiều frame: khoảng cách giữa các yêu cầu frame ≥ 100 ms
- [ ] **TC-AI01BANG-TIMELINE-016-02** [happy] Dừng con trỏ ở frame mới trước 100 ms: yêu cầu vẫn được gửi sau khi đủ 100 ms
- [ ] **TC-AI01BANG-TIMELINE-016-03** [happy] Nhả chuột: frame snap cuối được yêu cầu ngay và viewer hiển thị đúng frame đó
- [ ] **TC-AI01BANG-TIMELINE-016-04** [happy] Nhiều thay đổi snap trong 100 ms: chỉ gửi frame đang chờ mới nhất khi đủ 100 ms
- [ ] **TC-AI01BANG-TIMELINE-016-05** [negative] Con trỏ di chuyển trong cùng vùng snap của frame: không yêu cầu frame mới

## REQ-AI01BANG-TIMELINE-017 — Ngưỡng bắt đầu kéo marker
- [ ] **TC-AI01BANG-TIMELINE-017-05** [boundary] Kéo đúng N+1 px thì scrub bắt đầu

## REQ-AI01BANG-TIMELINE-018 — Con trỏ chuột trên timeline
- [ ] **TC-AI01BANG-TIMELINE-018-01** [happy] Hover hit area marker hiển thị bàn tay mở
- [ ] **TC-AI01BANG-TIMELINE-018-02** [happy] Hover vùng hợp lệ ngoài marker hiển thị bàn tay chỉ
- [ ] **TC-AI01BANG-TIMELINE-018-03** [happy] Hover vùng mờ hiển thị con trỏ not-allowed
- [ ] **TC-AI01BANG-TIMELINE-018-05** [negative] Nhấn trong vùng mờ rồi kéo vào vùng hợp lệ không hiển thị bàn tay nắm
- [ ] **TC-AI01BANG-TIMELINE-018-06** [negative] Kéo marker sang vùng mờ vẫn giữ bàn tay nắm
- [ ] **TC-AI01BANG-TIMELINE-018-08** [boundary] Biên vùng hợp lệ đầu và cuối timeline
- [ ] **TC-AI01BANG-TIMELINE-018-10** [authorization] Annotator kéo marker để scrub được phép
- [ ] **TC-AI01BANG-TIMELINE-018-11** [authorization] Annotator click vùng mờ bị bỏ qua

## REQ-AI01BANG-TIMELINE-019 — Tooltip khi đang kéo marker
- [ ] **TC-AI01BANG-TIMELINE-019-02** [happy] Tooltip cập nhật theo frame snap khi kéo qua nhiều frame
- [ ] **TC-AI01BANG-TIMELINE-019-03** [happy] Hover tooltip thông thường bị chặn khi đang kéo marker
- [ ] **TC-AI01BANG-TIMELINE-019-04** [happy] Hover tooltip thông thường hoạt động lại sau khi thả marker
- [ ] **TC-AI01BANG-TIMELINE-019-05** [negative] Nhấn marker rồi thả dưới ngưỡng kéo không tạo tooltip kéo
- [ ] **TC-AI01BANG-TIMELINE-019-11** [authorization] Hover (không nhấn) chỉ hiện tooltip hover, không hiện tooltip kéo

## REQ-AI01BANG-TIMELINE-020 — Thay đổi frame từ bên ngoài khi đang kéo
- [ ] **TC-AI01BANG-TIMELINE-020-01** [happy] Đang kéo marker, nhấn ←/→ thì marker vẫn theo con trỏ
- [ ] **TC-AI01BANG-TIMELINE-020-02** [happy] Đang kéo marker, đổi frame bằng slider thì marker không di chuyển; nhả chuột thì kéo thắng
- [ ] **TC-AI01BANG-TIMELINE-020-03** [happy] Không kéo: đổi frame bằng slider thì marker theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-020-05** [happy] Không kéo: nhảy frame bằng click hàng bảng thì marker theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-020-07** [authorization] Annotator không kéo được đường 現在 trong lúc đổi frame
- [ ] **TC-AI01BANG-TIMELINE-020-09** [exception] Đang kéo marker, nhảy frame từ hàng bảng thì marker không di chuyển

## REQ-AI01BANG-TIMELINE-021 — Esc huỷ thao tác kéo timeline
- [ ] **TC-AI01BANG-TIMELINE-021-01** [happy] Esc huỷ kéo marker: marker và viewer về frame trước khi press
- [ ] **TC-AI01BANG-TIMELINE-021-02** [happy] Esc huỷ kéo bắt đầu từ vùng ngoài marker (press-elsewhere drag)
- [ ] **TC-AI01BANG-TIMELINE-021-12** [authorization] Người dùng (annotator) được huỷ kéo marker bằng Esc
- [ ] **TC-AI01BANG-TIMELINE-021-13** [authorization] Annotator nhấn vùng mờ trước frame đầu rồi Esc: click bị bỏ qua, Esc không huỷ kéo
- [ ] **TC-AI01BANG-TIMELINE-021-16** [exception] Đổi well khi đang kéo: kéo kết thúc không yêu cầu frame; Esc sau đó không đưa marker về frame cũ
- [ ] **TC-AI01BANG-TIMELINE-021-17** [exception] Esc khi có yêu cầu frame đang chờ (throttle 100 ms) vẫn đưa về frame trước khi press

## REQ-AI01BANG-TIMELINE-022 — Mất chuột khi đang kéo (đổi cửa sổ, ẩn widget, đổi giếng/dish)
- [ ] **TC-AI01BANG-TIMELINE-022-01** [happy] Alt+Tab khi đang kéo: viewer hiển thị frame snap cuối và kéo kết thúc
- [ ] **TC-AI01BANG-TIMELINE-022-02** [exception] Alt+Tab khi con trỏ đã kéo ra ngoài timeline: lấy frame snap cuối đã snap trước đó
- [ ] **TC-AI01BANG-TIMELINE-022-03** [exception] Widget timeline bị ẩn khi đang kéo: kéo kết thúc như release tại frame snap cuối

## REQ-AI01BANG-TIMELINE-023 — Quy tắc điều hướng của timeline
- [ ] **TC-AI01BANG-TIMELINE-023-02** [happy] Chuyển frame bằng timeline giữ nguyên chế độ composite
- [ ] **TC-AI01BANG-TIMELINE-023-03** [happy] Shape chưa hoàn tất còn nguyên khi quay lại frame của nó

## REQ-AI01BANG-TIMELINE-024 — Timeline không có tiêu điểm bàn phím riêng
- [ ] **TC-AI01BANG-TIMELINE-024-07** [exception] Nhấn ←/→ sau click timeline khi đang có shape dở

## REQ-AI01BANG-TIMELINE-025 — Timeline vẽ lại mỗi khi model thay đổi
- [ ] **TC-AI01BANG-TIMELINE-025-03** [happy] Đổi frame hiện tại bằng slider: marker chuyển tới frame mới, số chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-025-05** [boundary] Frame có 2 region, ẩn lần lượt: chấm còn khi còn 1 region hiển thị, mất khi 0 region hiển thị
- [ ] **TC-AI01BANG-TIMELINE-025-10** [authorization] Người dùng ẩn region bằng icon mắt: chấm biến mất; hiện lại: chấm quay lại
- [ ] **TC-AI01BANG-TIMELINE-025-11** [authorization] Người dùng xoá region cuối bằng thùng rác: chấm mất; Undo trên toast: chấm quay lại
- [ ] **TC-AI01BANG-TIMELINE-025-12** [authorization] Người dùng kéo đỉnh khi region không ở edit mode bị chặn: region và chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-025-13** [authorization] AI tạo record Source = Auto khi Sync AI Data: chấm PN xuất hiện ngay trên timeline
- [ ] **TC-AI01BANG-TIMELINE-025-17** [exception] Chuyển module AI-01 -> AI-02 -> AI-01: chấm AI-01 giữ đúng dữ liệu

## REQ-AI01BANG-FBTABLE-001 — Cột và lưới của Feedback table AI-01
- [ ] **TC-AI01BANG-FBTABLE-001-02** [happy] Độ rộng cột khớp lưới 34 / 76 / 1fr / 64 / 76 / 46 / 60 px
- [ ] **TC-AI01BANG-FBTABLE-001-05** [authorization] Vai trò Người dùng (annotator) xem được bảng với đủ 7 cột

## REQ-AI01BANG-FBTABLE-002 — Cột # là số thứ tự trên frame + slice (khớp badge)
- [ ] **TC-AI01BANG-FBTABLE-002-02** [happy] Region đầu tiên trên frame + slice khác bắt đầu lại từ 1
- [ ] **TC-AI01BANG-FBTABLE-002-03** [happy] Ẩn region số 1: region còn lại không bị đánh số lại
- [ ] **TC-AI01BANG-FBTABLE-002-04** [happy] Hai hàng cùng # = 1 được phân biệt bằng cột Time và Slice
- [ ] **TC-AI01BANG-FBTABLE-002-07** [authorization] Annotator sửa region ở edit mode: # và badge không đổi
- [ ] **TC-AI01BANG-FBTABLE-002-08** [authorization] Sửa region không ở edit mode bị chặn: # và badge không đổi

## REQ-AI01BANG-FBTABLE-003 — Cột Source (Auto / Manual)
- [ ] **TC-AI01BANG-FBTABLE-003-01** [happy] Bảng có region hỗn hợp: region AI hiển thị Auto, region người dùng hiển thị Manual
- [ ] **TC-AI01BANG-FBTABLE-003-02** [authorization] AI tạo region: hàng trong bảng có Source = Auto
- [ ] **TC-AI01BANG-FBTABLE-003-03** [authorization] Người dùng vẽ region mới: hàng trong bảng có Source = Manual
- [ ] **TC-AI01BANG-FBTABLE-003-04** [authorization] Người dùng không sửa được region Auto khi không ở edit mode, Source giữ Auto
- [ ] **TC-AI01BANG-FBTABLE-003-07** [happy] Người dùng sửa hình region Auto: cột Source đổi từ Auto sang Manual

## REQ-AI01BANG-FBTABLE-004 — Cột Label: ô màu và tên PN
- [ ] **TC-AI01BANG-FBTABLE-004-03** [boundary] Swatch đo đúng 11 px ở 100% zoom
- [ ] **TC-AI01BANG-FBTABLE-004-04** [negative] Hàng AI-01 không hiển thị tên nhãn của module khác
- [ ] **TC-AI01BANG-FBTABLE-004-05** [authorization] Annotator chọn hàng PN thì ô Label không đổi

## REQ-AI01BANG-FBTABLE-005 — Cột Time hiển thị frame dạng HH:MM
- [ ] **TC-AI01BANG-FBTABLE-005-01** [happy] Region tạo ở frame 46:11 hiển thị Time 46:11
- [ ] **TC-AI01BANG-FBTABLE-005-11** [authorization] Annotator không ở edit mode không sửa được region; Time không đổi
- [ ] **TC-AI01BANG-FBTABLE-005-13** [exception] Frame trước thời điểm thụ tinh: báo lỗi khi lưu

## REQ-AI01BANG-FBTABLE-006 — Cột Slice dạng index/total
- [ ] **TC-AI01BANG-FBTABLE-006-01** [happy] Cột Slice hiển thị index/total cho region vẽ ở slice 51 trên 101 slice
- [ ] **TC-AI01BANG-FBTABLE-006-02** [happy] Nhiều region cùng frame ở các slice khác nhau hiển thị index/total riêng

## REQ-AI01BANG-FBTABLE-007 — Cột Hide (mắt) và Remove (thùng rác)
- [ ] **TC-AI01BANG-FBTABLE-007-02** [happy] Bấm mắt: region biến mất khỏi ảnh, hàng còn, biểu tượng mờ
- [ ] **TC-AI01BANG-FBTABLE-007-03** [happy] Ẩn region duy nhất của frame: chấm timeline biến mất
- [ ] **TC-AI01BANG-FBTABLE-007-04** [happy] Bấm mắt lần thứ hai: region hiện lại
- [ ] **TC-AI01BANG-FBTABLE-007-06** [happy] Bấm thùng rác: hàng và region bị xoá, hàng khác còn nguyên
- [ ] **TC-AI01BANG-FBTABLE-007-07** [happy] Undo (Ctrl+Z) khôi phục hàng và region vừa bị xoá
- [ ] **TC-AI01BANG-FBTABLE-007-09** [happy] Bấm mắt hàng khác không đổi hàng đang chọn
- [ ] **TC-AI01BANG-FBTABLE-007-10** [happy] Bấm thùng rác hàng khác không đổi hàng đang chọn

## REQ-AI01BANG-FBTABLE-008 — Chuỗi tóm tắt cạnh tiêu đề bảng
- [ ] **TC-AI01BANG-FBTABLE-008-03** [authorization] Annotator xoá region Auto bằng thùng rác, chuỗi tóm tắt giảm tương ứng
- [ ] **TC-AI01BANG-FBTABLE-008-04** [authorization] Annotator kéo vi phạm A-3/A-5 bị từ chối, chuỗi tóm tắt không đổi
- [ ] **TC-AI01BANG-FBTABLE-008-05** [boundary] Bảng chỉ có region Manual (m = n, a = 0) hiển thị Auto ×0
- [ ] **TC-AI01BANG-FBTABLE-008-06** [boundary] Bảng chỉ có region Auto (a = n, m = 0) hiển thị Manual ×0
- [ ] **TC-AI01BANG-FBTABLE-008-07** [boundary] Bảng rỗng hiển thị chuỗi tóm tắt với n = 0

## REQ-AI01BANG-FBTABLE-009 — Dòng gợi ý (footer) của bảng
- [ ] **TC-AI01BANG-FBTABLE-009-01** [happy] Footer hiển thị đúng văn bản gợi ý dưới bảng khi chọn AI-01
- [ ] **TC-AI01BANG-FBTABLE-009-02** [authorization] Annotator vẫn thấy footer đúng sau khi click hàng bảng để chọn

## REQ-AI01BANG-FBTABLE-010 — Click và double-click hàng theo quy ước §3.6
- [ ] **TC-AI01BANG-FBTABLE-010-01** [happy] Click hàng ở frame/slice khác: slider frame, timeline và slice slider nhảy tới record
- [ ] **TC-AI01BANG-FBTABLE-010-03** [happy] Chế độ composite (slice view tắt): click hàng chỉ đổi frame, slice giữ nguyên
- [ ] **TC-AI01BANG-FBTABLE-010-04** [happy] Double-click hàng: nhảy tới record, vào edit mode và hiện tay cầm đỉnh
- [ ] **TC-AI01BANG-FBTABLE-010-06** [happy] Click ra ngoài region khi edit mode: thoát edit mode, bỏ chọn, không bắt đầu shape
- [ ] **TC-AI01BANG-FBTABLE-010-07** [negative] Single click hàng không đưa record vào edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-08** [boundary] Click cách cạnh 7 px khi edit mode (ngoài ngưỡng 6 px): thoát edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-09** [boundary] Click cách cạnh đúng 6 px khi edit mode (trong ngưỡng): thêm đỉnh, vẫn edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-10** [boundary] Click hàng đúng frame và slice đang xem: chọn và làm nổi bật, không đổi frame/slice
- [ ] **TC-AI01BANG-FBTABLE-010-11** [authorization] Người dùng (annotator) được phép click hàng và double-click vào edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-16** [happy] Thứ tự hàng: frame tăng dần, hàng của frame sớm hơn đứng trên dù được vẽ sau
- [ ] **TC-AI01BANG-FBTABLE-010-17** [happy] Thứ tự hàng cùng frame: slice giảm dần, slice cao hơn đứng trên dù được vẽ sau
- [ ] **TC-AI01BANG-FBTABLE-010-20** [happy] Ctrl+click bỏ một hàng khỏi lựa chọn: hàng còn lại vẫn được chọn
- [ ] **TC-AI01BANG-FBTABLE-010-21** [happy] Ctrl+A trong bảng: chọn toàn bộ hàng
- [ ] **TC-AI01BANG-FBTABLE-010-22** [happy] Chuột phải trên hàng đang chọn: menu có Copy n regions và Delete n regions
- [ ] **TC-AI01BANG-FBTABLE-010-24** [happy] Ctrl+Z sau xoá nhiều hàng: một bước Undo khôi phục đủ 3 region
- [ ] **TC-AI01BANG-FBTABLE-010-25** [happy] Hàng của frame và slice đang xem: nền #D6E6FB và thanh 3 px #1976D2 bên trái
- [ ] **TC-AI01BANG-FBTABLE-010-26** [happy] Hàng cùng frame khác slice: nền #EEF4FC, không có thanh bên trái
- [ ] **TC-AI01BANG-FBTABLE-010-27** [happy] Rê chuột lên hàng: region hiện viền 3 px không halo, lựa chọn không đổi, không tạo bước Undo
- [ ] **TC-AI01BANG-FBTABLE-010-28** [happy] Rê chuột lên hàng của region đang ẩn: không hiện gì trên ảnh

## REQ-AI01BANG-FBTABLE-011 — Chế độ edit: thao tác trên region/đỉnh/cạnh/badge kể cả khi đang chọn công cụ vẽ
- [ ] **TC-AI01BANG-FBTABLE-011-01** [happy] Edit mode + Polygon: kéo đỉnh region, không bắt đầu shape mới
- [ ] **TC-AI01BANG-FBTABLE-011-02** [happy] Edit mode + Polygon: kéo cả region (vùng bên trong), region được sửa
- [ ] **TC-AI01BANG-FBTABLE-011-04** [happy] Edit mode + Polygon: nhấn trên cạnh thêm một đỉnh
- [ ] **TC-AI01BANG-FBTABLE-011-07** [authorization] Người dùng (annotator) kéo đỉnh region đang edit mode khi không chọn công cụ vẽ

## REQ-AI01BANG-FBTABLE-012 — Chuột phải vào đỉnh: Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-04** [authorization] Annotator không ở edit mode: chuột phải đỉnh không hiện Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-07** [happy] Chuột phải đỉnh ở edit mode khi đang chọn công cụ vẽ vẫn hiện Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-08** [exception] Đóng app ngay sau khi xoá đỉnh: thay đổi được ghi vào file feedback

## REQ-AI01BANG-FBTABLE-013 — Kéo vi phạm A-3 / A-5: cảnh báo trực tiếp và từ chối khi thả
- [ ] **TC-AI01BANG-FBTABLE-013-07** [negative] Kéo đỉnh không vi phạm: không hiện cảnh báo và thả được

## REQ-AI01BANG-FBTABLE-014 — Dữ liệu mẫu AI-01 của bảng
- [ ] **TC-AI01BANG-FBTABLE-014-01** [happy] Bảng hiển thị đúng 3 hàng mẫu với giá trị cột Source, Label, Time, Slice
- [ ] **TC-AI01BANG-FBTABLE-014-03** [happy] Chuỗi tóm tắt cạnh tiêu đề bảng khớp dữ liệu mẫu
- [ ] **TC-AI01BANG-FBTABLE-014-04** [negative] Thiếu region Manual: bảng còn 2 hàng và chuỗi tóm tắt tương ứng
- [ ] **TC-AI01BANG-FBTABLE-014-05** [authorization] Annotator click hàng 3 để chọn và nhảy tới frame / slice của region
- [ ] **TC-AI01BANG-FBTABLE-014-07** [exception] Sang well khác rồi quay lại: bảng mẫu vẫn đúng 3 hàng

## REQ-AI01BANG-FBTABLE-015 — Biến thể bảng cho module Region khác (AI-05, AI-06)
- [ ] **TC-AI01BANG-FBTABLE-015-01** [happy] AI-05: chuỗi tóm tắt dùng 'cells' với 2 Auto và 1 Manual
- [ ] **TC-AI01BANG-FBTABLE-015-02** [happy] AI-05: cột Label hiển thị 'Cell' cho mọi hàng
- [ ] **TC-AI01BANG-FBTABLE-015-03** [happy] AI-01 và AI-02: nhãn hiển thị 'PN' và 'microPN' đúng module
- [ ] **TC-AI01BANG-FBTABLE-015-04** [happy] AI-06 mẫu: bảng có 5 hàng đúng tên nhãn và thứ tự
- [ ] **TC-AI01BANG-FBTABLE-015-08** [authorization] Annotator bấm hàng AI-05 để chọn và nhảy frame
- [ ] **TC-AI01BANG-FBTABLE-015-10** [exception] Chuyển AI-05 sang AI-06 rồi quay lại: chuỗi tóm tắt và nhãn không lẫn

## REQ-AI01EVAL-REVIEW-001 — Hàng Frame review với một nút toggle khóa/mở frame hiện tại
- [ ] **TC-AI01EVAL-REVIEW-001-01** [happy] Bấm nút khi frame đang Open: khóa frame
- [ ] **TC-AI01EVAL-REVIEW-001-02** [happy] Bấm nút khi frame đang Locked: mở khóa frame
- [ ] **TC-AI01EVAL-REVIEW-001-03** [happy] Hàng Frame review đúng cấu trúc và kích thước nút
- [ ] **TC-AI01EVAL-REVIEW-001-05** [happy] Khóa frame áp dụng cho mọi slice của frame
- [ ] **TC-AI01EVAL-REVIEW-001-06** [happy] Khóa frame A không đổi trạng thái frame khác cùng well và module
- [ ] **TC-AI01EVAL-REVIEW-001-07** [happy] Khóa frame của well 01 không đổi trạng thái frame cùng số ở well 02
- [ ] **TC-AI01EVAL-REVIEW-001-08** [happy] Khóa frame ở AI-01 không đổi trạng thái ở AI-02 cùng well
- [ ] **TC-AI01EVAL-REVIEW-001-09** [boundary] Nút enabled khi có đúng 1 frame hiển thị, disabled khi 0 frame
- [ ] **TC-AI01EVAL-REVIEW-001-10** [negative] Bấm nút đang disabled không đổi trạng thái khóa
- [ ] **TC-AI01EVAL-REVIEW-001-11** [happy] Tooltip đúng nguyên văn khi trạng thái Open
- [ ] **TC-AI01EVAL-REVIEW-001-12** [happy] Tooltip đúng nguyên văn khi trạng thái Locked
- [ ] **TC-AI01EVAL-REVIEW-001-13** [happy] Không còn nút Correct / Incorrect trên giao diện
- [ ] **TC-AI01EVAL-REVIEW-001-14** [happy] Frame đã khóa không bị Sync AI Data thay đổi
- [ ] **TC-AI01EVAL-REVIEW-001-18** [exception] Bấm nút khi không kiểm tra được khóa well (mất kết nối share)

## REQ-AI01EVAL-REVIEW-002 — Khóa/mở khóa frame là một bước undo
- [ ] **TC-AI01EVAL-REVIEW-002-02** [happy] Undo sau khi khóa đưa frame về `Open`
- [ ] **TC-AI01EVAL-REVIEW-002-05** [happy] Undo sau khi mở khóa đưa frame về `Locked`
- [ ] **TC-AI01EVAL-REVIEW-002-06** [happy] Mỗi lần bấm là một bước undo riêng, undo lần lượt về đúng trạng thái trước
- [ ] **TC-AI01EVAL-REVIEW-002-07** [authorization] PC giữ khóa well (editor) được khóa frame và undo bước khóa
- [ ] **TC-AI01EVAL-REVIEW-002-08** [authorization] PC chỉ xem (view only) không được bấm Frame review
- [ ] **TC-AI01EVAL-REVIEW-002-09** [authorization] PC chỉ xem (view only) không được undo bước khóa
- [ ] **TC-AI01EVAL-REVIEW-002-12** [exception] Bấm đúp nút Frame review tạo hai bước undo riêng

## REQ-AI01EVAL-REVIEW-003 — Ngữ nghĩa khóa frame: chỉ nút mới khóa, Sync AI Data không đổi frame đã khóa
- [ ] **TC-AI01EVAL-REVIEW-003-01** [happy] Sync AI Data trên frame Open: region Auto thay bằng kết quả AI mới, region Manual giữ nguyên; PC giữ khóa well (editor) được phép Sync
- [ ] **TC-AI01EVAL-REVIEW-003-02** [happy] Frame Locked: Sync AI Data không thay đổi bất kỳ region nào (Auto lẫn Manual)
- [ ] **TC-AI01EVAL-REVIEW-003-03** [happy] Bấm Frame review trên frame Open: frame chuyển sang Locked
- [ ] **TC-AI01EVAL-REVIEW-003-04** [happy] Bấm Frame review trên frame Locked: frame mở khóa, nút về Open
- [ ] **TC-AI01EVAL-REVIEW-003-05** [happy] Thêm region trên frame Open: nút Frame review vẫn Open
- [ ] **TC-AI01EVAL-REVIEW-003-07** [happy] Xóa region trên frame Open: nút Frame review vẫn Open
- [ ] **TC-AI01EVAL-REVIEW-003-08** [happy] AI-09: đặt grade, Move to và xóa group trên frame Open không khóa frame
- [ ] **TC-AI01EVAL-REVIEW-003-15** [authorization] PC giữ khóa well (editor) bấm Frame review: được phép, frame chuyển sang Locked
- [ ] **TC-AI01EVAL-REVIEW-003-16** [authorization] PC chỉ xem (view only) bấm Frame review: bị chặn, trạng thái frame không đổi
- [ ] **TC-AI01EVAL-REVIEW-003-17** [authorization] PC chỉ xem (view only) bấm Sync AI Data: bị chặn, region Auto không được thay
- [ ] **TC-AI01EVAL-REVIEW-003-19** [exception] Frame Locked có region Auto đã bị xóa: Sync không làm region quay lại
- [ ] **TC-AI01EVAL-REVIEW-003-20** [exception] Mất khóa well khi đang bấm Frame review: thay đổi khóa frame chưa ghi bị bỏ, có thông báo

## REQ-AI01EVAL-REVIEW-004 — Hàng Frame review chỉ hiện trên AI-01, AI-02, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-004-01** [happy] Hàng Frame review và dòng phân cách hiển thị trên AI-01, AI-02, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-004-02** [happy] Hàng Frame review và dòng phân cách ẩn trên AI-03, AI-04, AI-06, AI-07
- [ ] **TC-AI01EVAL-REVIEW-004-04** [authorization] PC giữ khóa well (editor): hàng Frame review hiển thị và nút bấm được trên AI-01, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-004-05** [authorization] PC chỉ xem (view only): hàng Frame review vẫn hiển thị nhưng mờ, bấm nút bị chặn

## REQ-AI01EVAL-REVIEW-005 — Lưu trạng thái khóa frame vào file NN-aiXX-lock.json
- [ ] **TC-AI01EVAL-REVIEW-005-03** [happy] aiModuleType đúng cho AI-02, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-005-04** [happy] Khóa nhiều frame: locked_frames sắp xếp tăng dần
- [ ] **TC-AI01EVAL-REVIEW-005-05** [happy] Gỡ khóa frame cuối cùng: file được ghi với danh sách rỗng, không xóa file
- [ ] **TC-AI01EVAL-REVIEW-005-06** [happy] Mở well mà chưa đổi khóa không tạo hoặc ghi lại file lock
- [ ] **TC-AI01EVAL-REVIEW-005-07** [happy] Khóa rồi hoàn tác trước khi autosave: không ghi lại file
- [ ] **TC-AI01EVAL-REVIEW-005-08** [happy] Thay đổi khóa không làm đổi file fb
- [ ] **TC-AI01EVAL-REVIEW-005-09** [happy] File lock có .bak một thế hệ: ghi lần 3 thay .bak bằng nội dung lần 2
- [ ] **TC-AI01EVAL-REVIEW-005-10** [boundary] Time folder TL4 14 chữ số (biên trên) được ghi đúng
- [ ] **TC-AI01EVAL-REVIEW-005-14** [negative] AI-03, AI-04, AI-06, AI-07 không có hàng Frame review và không có file lock
- [ ] **TC-AI01EVAL-REVIEW-005-17** [authorization] PC chỉ xem (view only) không đổi được khóa frame và không ghi file lock
- [ ] **TC-AI01EVAL-REVIEW-005-19** [exception] Lock well đã bị PC khác chiếm trước khi ghi: không ghi đè file
- [ ] **TC-AI01EVAL-REVIEW-005-20** [exception] Đổi well ngay sau khi khóa: ghi file lock trước khi chuyển well
- [ ] **TC-AI01EVAL-REVIEW-005-21** [happy] Vòng đời lưu-đọc: khóa 2 frame, thoát app, mở lại thì vẫn Locked và Sync AI Data không đổi
- [ ] **TC-AI01EVAL-REVIEW-005-22** [happy] Vòng đời lưu-đọc TL4: time folder 14 chữ số vẫn Locked sau khi mở lại dish
- [ ] **TC-AI01EVAL-REVIEW-005-23** [exception] Khóa rồi đổi dish trong độ trễ autosave: khóa được ghi trước khi chuyển dish
- [ ] **TC-AI01EVAL-REVIEW-005-24** [exception] Khóa rồi thoát app trong độ trễ autosave: khóa được ghi trước khi thoát

## REQ-AI01EVAL-REVIEW-006 — Đọc file khóa frame khi mở well và xử lý file lỗi
- [ ] **TC-AI01EVAL-REVIEW-006-02** [happy] Mở well có cả file lock và file fb: khóa lấy từ file lock, region Manual trong fb không khóa frame
- [ ] **TC-AI01EVAL-REVIEW-006-05** [negative] File lock có time folder không thuộc well: folder đó bị bỏ qua, folder hợp lệ vẫn được áp dụng
- [ ] **TC-AI01EVAL-REVIEW-006-07** [exception] Sau khi file lock hỏng bị bỏ qua, đổi khóa trong session không ghi đè file lỗi
- [ ] **TC-AI01EVAL-REVIEW-006-10** [authorization] Vai trò editor (PC giữ khóa well) mở well có file lock: thấy khóa từ file và bấm mở khóa frame được phép
- [ ] **TC-AI01EVAL-REVIEW-006-14** [happy] Mở well có file lock của AI-05: frame trong locked_frames hiển thị Locked ở module AI-05

## REQ-AI01EVAL-EVAL-001 — Panel Evaluation: vị trí, khung chứa và phạm vi module
- [ ] **TC-AI01EVAL-EVAL-001-05** [happy] Panel Evaluation không có Blastocyst score, Analysis, Treatment
- [ ] **TC-AI01EVAL-EVAL-001-07** [boundary] Ranh giới module: AI-02 có panel, AI-03 / AI-07 / AI-09 không có

## REQ-AI01EVAL-EVAL-002 — Bố cục một hàng: card AI value, card Annotator, dropdown Set
- [ ] **TC-AI01EVAL-EVAL-002-09** [happy] Hint `Only if AI is wrong` hiển thị dưới dropdown
- [ ] **TC-AI01EVAL-EVAL-002-10** [happy] Click vào card AI hoặc card annotator không làm thay đổi gì
- [ ] **TC-AI01EVAL-EVAL-002-11** [negative] AI-02: dropdown `Set Micro PN` không chứa lựa chọn của PN
- [ ] **TC-AI01EVAL-EVAL-002-12** [negative] Card AI value là read-only: double-click và kéo không sửa được giá trị
- [ ] **TC-AI01EVAL-EVAL-002-14** [authorization] Annotator có quyền sửa well: chọn giá trị trong dropdown thì card annotator hiển thị giá trị đó
- [ ] **TC-AI01EVAL-EVAL-002-15** [authorization] PC chỉ xem (view only): chọn giá trị trong dropdown bị chặn, hiện thông báo view only
- [ ] **TC-AI01EVAL-EVAL-002-17** [exception] Well chưa có dữ liệu AI: card AI hiển thị `None`

## REQ-AI01EVAL-EVAL-003 — Kiểu hiển thị card và giá trị
- [ ] **TC-AI01EVAL-EVAL-003-01** [happy] Card AI và card Annotator có nền trắng, bo góc 8 px, đổ bóng nhẹ
- [ ] **TC-AI01EVAL-EVAL-003-02** [happy] Giá trị căn giữa card; tên PN / Micro PN đậm ở dưới card
- [ ] **TC-AI01EVAL-EVAL-003-04** [happy] Card AI-02: True màu #2E9E4F, False màu #C62828, đậm khoảng 19 px
- [ ] **TC-AI01EVAL-EVAL-003-05** [happy] Card Annotator AI-02: giá trị True / False hiển thị đúng màu
- [ ] **TC-AI01EVAL-EVAL-003-08** [boundary] Ngưỡng PN trên card Annotator: giá trị 3 hiển thị '3', giá trị 4 hiển thị '4+'

## REQ-AI01EVAL-EVAL-004 — Hành vi dropdown Set: đặt/xóa giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-06** [boundary] Giá trị 0 là giá trị đã đặt, khác None và khác Select value...
- [ ] **TC-AI01EVAL-EVAL-004-07** [negative] Module ngoài AI-01 và AI-02 không hiển thị dropdown Set và card Annotator
- [ ] **TC-AI01EVAL-EVAL-004-08** [authorization] Annotator giữ khóa well (editor) được đặt giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-12** [authorization] Take over khi khóa đang giữ: hộp xác nhận mặc định No, bấm No thì khóa giữ nguyên
- [ ] **TC-AI01EVAL-EVAL-004-13** [authorization] Retry khi khóa trống: PC lấy được khóa và đặt được giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-14** [authorization] Retry khi khóa vẫn đang giữ: PC vẫn view only và không đổi trạng thái khóa
- [ ] **TC-AI01EVAL-EVAL-004-16** [exception] Không thao tác 10 phút: khóa được nhả và banner báo released after 10 min

## REQ-AI01EVAL-EVAL-005 — Viền cam khi giá trị annotator khác giá trị AI (Corrected)
- [ ] **TC-AI01EVAL-EVAL-005-03** [happy] Viền cam biến mất khi chọn None sau khi đã có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-04** [happy] Viền cam khi AI-02 AI = True và annotator chọn False
- [ ] **TC-AI01EVAL-EVAL-005-05** [happy] Không viền cam khi AI-02 AI = True và annotator chọn True
- [ ] **TC-AI01EVAL-EVAL-005-07** [negative] Không có khung Evaluation và viền cam ở module ngoài AI-01/AI-02
- [ ] **TC-AI01EVAL-EVAL-005-08** [boundary] Biên dưới của nhóm 4+: AI = 3, annotator 4+ có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-09** [boundary] Biên 4+: AI = 4, annotator 4+ không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-10** [boundary] Biên trên của nhóm 4+: AI = 5, annotator 4+ không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-11** [boundary] Biên dưới của giá trị: AI = 0, annotator 0 không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-17** [exception] Ghi file lỗi: giá trị annotator vẫn giữ và viền cam vẫn hiển thị

## REQ-AI01EVAL-EVAL-006 — Giá trị AI chỉ đọc và nguồn của giá trị AI
- [ ] **TC-AI01EVAL-EVAL-006-01** [happy] Trạng thái ban đầu: card AI hiển thị 'None' khi well chưa Sync và chưa có file
- [ ] **TC-AI01EVAL-EVAL-006-02** [happy] Sync AI Data nạp number_of_pns = 3: card AI-01 hiển thị 3
- [ ] **TC-AI01EVAL-EVAL-006-08** [happy] Giá trị annotator của well 01 không ảnh hưởng well 02 hay module AI-02
- [ ] **TC-AI01EVAL-EVAL-006-09** [happy] Giá trị annotator được lưu theo dish: cùng well 01 nhưng khác dish thì không dùng chung
- [ ] **TC-AI01EVAL-EVAL-006-11** [negative] Đặt giá trị annotator khi AI chưa có: card AI vẫn 'None', không nhận giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-006-16** [authorization] Vai trò editor (PC giữ khóa well) đặt giá trị annotator: được phép, card AI không đổi
- [ ] **TC-AI01EVAL-EVAL-006-17** [authorization] Vai trò editor thực hiện Sync AI Data: được phép, card AI nhận giá trị mới
- [ ] **TC-AI01EVAL-EVAL-006-18** [authorization] Vai trò view only đặt giá trị Evaluation: bị chặn, card annotator và card AI không đổi

## REQ-AI01EVAL-EVAL-007 — Mỗi thay đổi giá trị Evaluation là một bước undo
- [ ] **TC-AI01EVAL-EVAL-007-01** [happy] Đặt giá trị 3 rồi Undo đưa card 2 và dropdown về trạng thái trước
- [ ] **TC-AI01EVAL-EVAL-007-02** [happy] Sau Undo, Redo đưa card 2 và dropdown trở lại giá trị 3
- [ ] **TC-AI01EVAL-EVAL-007-03** [happy] Mỗi lần đổi giá trị là một bước undo riêng
- [ ] **TC-AI01EVAL-EVAL-007-05** [happy] Đổi giá trị annotator không hiện toast
- [ ] **TC-AI01EVAL-EVAL-007-08** [happy] AI-02: Undo rồi Redo cập nhật card và dropdown
- [ ] **TC-AI01EVAL-EVAL-007-09** [happy] Undo ở well này không hoàn tác thay đổi ở well khác
- [ ] **TC-AI01EVAL-EVAL-007-11** [authorization] View only: đặt giá trị bị chặn và không tạo bước undo

## REQ-AI01EVAL-EVAL-008 — Upload Annotation Data mang giá trị Evaluation cuối cùng
- [ ] **TC-AI01EVAL-EVAL-008-01** [happy] AI-01: annotator đặt 3, AI = 2 thì number_of_pns trong file = 3 (PC giữ khóa well, editor)
- [ ] **TC-AI01EVAL-EVAL-008-02** [happy] AI-01: annotator chưa đặt, AI = 2 thì number_of_pns trong file = 2
- [ ] **TC-AI01EVAL-EVAL-008-03** [happy] AI-02: annotator chưa đặt, AI = True thì has_micro_pn trong file = true
- [ ] **TC-AI01EVAL-EVAL-008-04** [happy] AI-02: annotator = False, AI = True thì has_micro_pn trong file = false
- [ ] **TC-AI01EVAL-EVAL-008-05** [happy] AI-01: annotator chọn '4+' thì number_of_pns trong file = 4 (số, không phải chuỗi '4+')
- [ ] **TC-AI01EVAL-EVAL-008-06** [happy] Upload Annotation Data gửi thư mục feedback/ chứa file AI-01 có number_of_pns đúng giá trị cuối
- [ ] **TC-AI01EVAL-EVAL-008-07** [boundary] Annotator đặt 0 (biên dưới của dropdown), AI = 2 thì number_of_pns = 0, không lấy giá trị AI
- [ ] **TC-AI01EVAL-EVAL-008-08** [boundary] Annotator chưa đặt, AI = 0 thì number_of_pns = 0 (không thành null)
- [ ] **TC-AI01EVAL-EVAL-008-09** [negative] Bỏ đặt annotator (chọn None) sau khi đã đặt 3 thì number_of_pns quay về giá trị AI = 2

## REQ-AI01EVAL-EVAL-009 — Lưu hai giá trị thô (ai_predicted, annotator) và giá trị cuối cho từng embryo
- [ ] **TC-AI01EVAL-EVAL-009-02** [happy] AI-01: annotator chưa đặt thì number_of_pns = giá trị AI (2) và number_of_pns_annotator = null
- [ ] **TC-AI01EVAL-EVAL-009-03** [happy] AI-02: annotator = False khác AI = True thì file ghi has_micro_pn = false, has_micro_pn_ai_predicted = true, has_micro_pn_annotator = false
- [ ] **TC-AI01EVAL-EVAL-009-04** [happy] AI-02: annotator chưa đặt (null) thì has_micro_pn = giá trị AI (true) và has_micro_pn_annotator = null
- [ ] **TC-AI01EVAL-EVAL-009-05** [happy] Đặt, đổi, xóa annotator nhiều lần không ghi đè number_of_pns_ai_predicted
- [ ] **TC-AI01EVAL-EVAL-009-06** [happy] Reload AI-01: card AI lấy number_of_pns_ai_predicted, card Annotator lấy number_of_pns_annotator
- [ ] **TC-AI01EVAL-EVAL-009-07** [happy] Reload AI-02: card AI lấy has_micro_pn_ai_predicted, card Annotator lấy has_micro_pn_annotator
- [ ] **TC-AI01EVAL-EVAL-009-11** [negative] Reload AI-01: file không có number_of_pns_ai_predicted thì card AI hiển thị None (không lấy từ number_of_pns_annotator)
- [ ] **TC-AI01EVAL-EVAL-009-13** [boundary] Annotator = 0 (giá trị thấp nhất) được ghi là 0, không bị coi là null
- [ ] **TC-AI01EVAL-EVAL-009-14** [boundary] AI = 0 và annotator chưa đặt thì number_of_pns = 0 (không phải null) và number_of_pns_ai_predicted = 0
- [ ] **TC-AI01EVAL-EVAL-009-18** [exception] Ghi file thất bại (thư mục chỉ đọc) khi đặt annotator: thông báo 'Not saved', file cũ giữ nguyên, thử lại sau
- [ ] **TC-AI01EVAL-EVAL-009-19** [exception] Lock well bị PC khác chiếm trước khi ghi: thay đổi annotator không được ghi và hiện thông báo 'Lock lost'
- [ ] **TC-AI01EVAL-EVAL-009-20** [exception] Reload file feedback không đọc được (JSON lỗi): không load, không ghi đè file khi đổi annotator
- [ ] **TC-AI01EVAL-EVAL-009-21** [happy] Reload AI-01 file không có number_of_pns_annotator: card Annotator lấy number_of_pns, card AI lấy number_of_pns_ai_predicted

## REQ-AI01EVAL-FBFILE-001 — Trường nội dung file feedback AI-01/AI-02/AI-05
- [ ] **TC-AI01EVAL-FBFILE-001-11** [happy] AI-01 ghi polygonlabels = ["PN"]
- [ ] **TC-AI01EVAL-FBFILE-001-12** [happy] AI-02 ghi nhãn microPN thành polygonlabels = ["MicroPN"]
- [ ] **TC-AI01EVAL-FBFILE-001-14** [happy] Đọc file AI-02 chấp nhận Micro PN, MicroPN, microPN
- [ ] **TC-AI01EVAL-FBFILE-001-15** [boundary] Thời điểm frame đúng bằng insemination: time = 0000000
- [ ] **TC-AI01EVAL-FBFILE-001-17** [boundary] Frame trước insemination 1 giây: báo lỗi, không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-19** [negative] Chưa đặt giờ insemination: báo lỗi, không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-20** [negative] Mở well không thay đổi gì thì không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-21** [negative] Nội dung không đổi so với file trên đĩa (bỏ qua updatedAt): không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-23** [authorization] PC chỉ xem không được vẽ, không ghi file khi well đang bị PC khác giữ
- [ ] **TC-AI01EVAL-FBFILE-001-25** [authorization] PC giữ khóa bị PC khác chiếm: thay đổi chưa ghi bị bỏ, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-30** [negative] TL3 có StartTime không đọc được: báo lỗi, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-32** [negative] Frame không có time folder: báo lỗi, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-33** [happy] TL3 ghi shot_time = StartTime + offset thư mục và time = thời gian trôi từ InsemiTime

## REQ-AI01EVAL-FBFILE-002 — Quy tắc mảng annotations[] của file AI-01/AI-02/AI-05
- [ ] **TC-AI01EVAL-FBFILE-002-01** [happy] Mỗi region Polygon và Key Point ghi đúng một entry trong annotations[]
- [ ] **TC-AI01EVAL-FBFILE-002-02** [happy] Sắp xếp annotations[] theo frame, rồi slice, rồi thứ tự tạo
- [ ] **TC-AI01EVAL-FBFILE-002-03** [boundary] Hai region cùng frame và slice: entry xếp theo thứ tự tạo
- [ ] **TC-AI01EVAL-FBFILE-002-04** [happy] Ghi region của mọi slice; region ở slice khác slice hiện tại vẫn có trong file
- [ ] **TC-AI01EVAL-FBFILE-002-05** [happy] Region đang ẩn (Hide) vẫn được ghi vào annotations[]
- [ ] **TC-AI01EVAL-FBFILE-002-06** [happy] Region đã xóa không được ghi vào annotations[]
- [ ] **TC-AI01EVAL-FBFILE-002-07** [happy] Xóa hết region ở mọi frame: annotations là mảng rỗng
- [ ] **TC-AI01EVAL-FBFILE-002-08** [boundary] Xóa region cuối cùng còn lại (1 về 0) ghi annotations: []
- [ ] **TC-AI01EVAL-FBFILE-002-11** [exception] Lỗi ghi khi xóa hết region: file cũ không bị thay bằng annotations: []
- [ ] **TC-AI01EVAL-FBFILE-002-12** [exception] Mất khóa well trước khi ghi: thay đổi xóa hết region không được ghi
- [ ] **TC-AI01EVAL-FBFILE-002-14** [authorization] PC chỉ xem: Delete region bị chặn, file không đổi
- [ ] **TC-AI01EVAL-FBFILE-002-15** [authorization] PC chỉ xem: Hide region bị chặn, entry trong file không đổi

## REQ-AI01EVAL-FBFILE-003 — Các trường của từng region: slice, source, points
- [ ] **TC-AI01EVAL-FBFILE-003-01** [happy] Ghi slice của region (UI 51/101 → slice 50) ngay sau shot_time
- [ ] **TC-AI01EVAL-FBFILE-003-03** [happy] Contour ngoài không đóng: 4 đỉnh ghi đúng 4 điểm, không lặp đỉnh đầu
- [ ] **TC-AI01EVAL-FBFILE-003-04** [happy] Tọa độ nguyên được ghi dạng số thập phân (498.0, 200.0)
- [ ] **TC-AI01EVAL-FBFILE-003-05** [happy] Region Auto chưa sửa ghi source = auto
- [ ] **TC-AI01EVAL-FBFILE-003-06** [happy] Region vẽ tay ghi source = manual
- [ ] **TC-AI01EVAL-FBFILE-003-08** [happy] Đọc file có key slice_index (không có slice): slice được nhận đúng
- [ ] **TC-AI01EVAL-FBFILE-003-09** [happy] Ghi lại file sau khi đọc slice_index: chỉ dùng key slice
- [ ] **TC-AI01EVAL-FBFILE-003-11** [negative] Đọc entry thiếu source: region là Manual
- [ ] **TC-AI01EVAL-FBFILE-003-12** [boundary] Biên dưới của slice: UI 1/101 ghi slice = 0
- [ ] **TC-AI01EVAL-FBFILE-003-13** [boundary] Biên trên của slice: UI 101/101 ghi slice = 100
- [ ] **TC-AI01EVAL-FBFILE-003-15** [boundary] Làm tròn 2 chữ số có nhớ lên số nguyên: 12.9956 → 13.0
- [ ] **TC-AI01EVAL-FBFILE-003-17** [authorization] PC giữ khóa well (editor) vẽ region: slice và source được ghi
- [ ] **TC-AI01EVAL-FBFILE-003-18** [authorization] PC chỉ xem (view only) không tạo region, file slice/source không đổi
- [ ] **TC-AI01EVAL-FBFILE-003-19** [exception] Ghi file lỗi hệ thống (thư mục chỉ đọc): báo lỗi, file cũ còn nguyên
- [ ] **TC-AI01EVAL-FBFILE-003-20** [exception] Mất kết nối share khi đang ghi: file giữ nội dung cũ, không có region mới và không có file dở dang

## REQ-AI01EVAL-FBFILE-004 — Ghi file an toàn: định dạng, QSaveFile, .bak, đường dẫn non-ASCII
- [ ] **TC-AI01EVAL-FBFILE-004-02** [happy] Ghi file: thụt lề 4 dấu cách và xuống dòng LF
- [ ] **TC-AI01EVAL-FBFILE-004-04** [happy] Ghi tọa độ luôn có dấu thập phân
- [ ] **TC-AI01EVAL-FBFILE-004-06** [boundary] BVA số thế hệ .bak: chỉ giữ một thế hệ sau 3 lần ghi
- [ ] **TC-AI01EVAL-FBFILE-004-07** [happy] Ghi và đọc lại file khi đường dẫn dish có ký tự tiếng Việt có dấu
- [ ] **TC-AI01EVAL-FBFILE-004-09** [authorization] Phân quyền: PC giữ khóa well được ghi file khi có thay đổi
- [ ] **TC-AI01EVAL-FBFILE-004-11** [authorization] Phân quyền: PC chỉ xem sau khi Take over được ghi file

## REQ-AI01EVAL-FBFILE-005 — Kiểm tra hợp lệ trước khi ghi: lỗi chặn ghi, warning vẫn ghi
- [ ] **TC-AI01EVAL-FBFILE-005-04** [exception] Sau lỗi, dữ liệu vẫn đánh dấu đã đổi và được ghi lại ở thay đổi kế tiếp khi hợp lệ
- [ ] **TC-AI01EVAL-FBFILE-005-05** [exception] Sau lỗi, sửa về hợp lệ rồi đổi well: flush ghi file ngay
- [ ] **TC-AI01EVAL-FBFILE-005-06** [exception] Lỗi và warning cùng lúc: lỗi chặn ghi, warning không làm file được ghi
- [ ] **TC-AI01EVAL-FBFILE-005-07** [boundary] Biên warning PN: đúng 3 PN tại một time không có warning
- [ ] **TC-AI01EVAL-FBFILE-005-08** [boundary] Biên warning PN: 4 PN tại một time vẫn ghi file và ghi log warning
- [ ] **TC-AI01EVAL-FBFILE-005-09** [boundary] Biên warning cell: đúng 12 cell tại một time không có warning
- [ ] **TC-AI01EVAL-FBFILE-005-11** [boundary] Warning khi giá trị cuối (final value) là null: vẫn ghi file và ghi log
- [ ] **TC-AI01EVAL-FBFILE-005-13** [authorization] Phân quyền: PC chỉ xem (view only) bị chặn thay đổi, không phát sinh ghi file

## REQ-AI01EVAL-FBFILE-006 — Xử lý lỗi ghi file: giữ dữ liệu, retry, báo cáo
- [ ] **TC-AI01EVAL-FBFILE-006-02** [happy] Đổi dish sau khi khôi phục quyền: file chưa lưu được ghi ở flush đổi dish
- [ ] **TC-AI01EVAL-FBFILE-006-06** [boundary] Đổi dish khi có đúng 1 file chưa lưu: thông báo số ít
- [ ] **TC-AI01EVAL-FBFILE-006-07** [exception] Đổi dish khi có 2 file chưa lưu ở 2 well: thông báo đếm đúng n
- [ ] **TC-AI01EVAL-FBFILE-006-09** [exception] Đầy đĩa khi ghi: toast lỗi hệ thống, dữ liệu giữ trạng thái đã đổi
- [ ] **TC-AI01EVAL-FBFILE-006-10** [exception] Mất share mạng khi ghi: toast lỗi, dữ liệu được ghi lại ở thay đổi kế tiếp
- [ ] **TC-AI01EVAL-FBFILE-006-11** [exception] Nhiều thay đổi liên tiếp khi vẫn lỗi: chỉ hiện toast một lần
- [ ] **TC-AI01EVAL-FBFILE-006-12** [exception] Sau một lần ghi thành công, lỗi cùng loại xuất hiện lại: toast hiện thêm một lần
- [ ] **TC-AI01EVAL-FBFILE-006-13** [exception] Đóng app khi còn 2 file chưa lưu: hộp thoại hỏi Retry / Quit anyway
- [ ] **TC-AI01EVAL-FBFILE-006-14** [exception] Thoát app từ dish khác: file chưa lưu của dish cũ vẫn được tính vào hộp thoại
- [ ] **TC-AI01EVAL-FBFILE-006-19** [exception] Well còn file chưa ghi: khóa well không được nhả khi đổi well

## REQ-AI01EVAL-FBFILE-007 — Reload: đọc file feedback khi mở dish + well
- [ ] **TC-AI01EVAL-FBFILE-007-01** [happy] Mở well lần đầu: region lấy Source từ file, hiển thị đủ
- [ ] **TC-AI01EVAL-FBFILE-007-02** [happy] AI-07: mỗi entry thành một stage mark Manual ở frame của start_time
- [ ] **TC-AI01EVAL-FBFILE-007-05** [happy] AI-04: pattern 'dc1' + ranges rỗng thành một event DC1 không khoảng
- [ ] **TC-AI01EVAL-FBFILE-007-06** [happy] AI-01: *_annotator là giá trị annotator, *_ai_predicted là giá trị AI của Evaluation
- [ ] **TC-AI01EVAL-FBFILE-007-07** [negative] AI-01 không có *_annotator: final value của file thành giá trị annotator
- [ ] **TC-AI01EVAL-FBFILE-007-08** [negative] AI-01: number_of_pns_ai_predicted = null được đọc thành None
- [ ] **TC-AI01EVAL-FBFILE-007-10** [happy] Reload không tạo bước undo và không kích hoạt ghi file
- [ ] **TC-AI01EVAL-FBFILE-007-11** [negative] Entry không có slice được đặt vào slice mặc định của frame
- [ ] **TC-AI01EVAL-FBFILE-007-13** [boundary] Biên trên hợp lệ: slice = 100 (max) được nạp, region nằm ở slice 101/101
- [ ] **TC-AI01EVAL-FBFILE-007-19** [exception] File region chỉ đọc khi ảnh của well đã hiển thị
- [ ] **TC-AI01EVAL-FBFILE-007-20** [authorization] Vai trò PC giữ khóa (editor): mở well đọc file, không undo, không ghi
- [ ] **TC-AI01EVAL-FBFILE-007-21** [authorization] Vai trò PC chỉ xem (view only): mở well đọc file, không undo, không ghi
- [ ] **TC-AI01EVAL-FBFILE-007-22** [exception] Reload khi take over: well được đọc lại từ file đã đổi, undo history bị xóa

## REQ-AI01EVAL-FBFILE-008 — Reload: file không đọc được hoàn toàn hoặc sai kích thước ảnh
- [ ] **TC-AI01EVAL-FBFILE-008-01** [happy] Đọc file có image_size = ảnh gốc: tọa độ được quy đổi sang pixel hiển thị
- [ ] **TC-AI01EVAL-FBFILE-008-02** [happy] Đọc file có image_size = kích thước hiển thị (file TL4 cũ): tọa độ giữ nguyên
- [ ] **TC-AI01EVAL-FBFILE-008-09** [exception] Autosave tắt chỉ áp dụng cho dish + well + module lỗi; well và module khác vẫn tự ghi

## REQ-AI01EVAL-FBFILE-009 — Những dữ liệu không ghi vào file và quy ước chưa xác nhận với đội AI
- [ ] **TC-AI01EVAL-FBFILE-009-02** [authorization] PC giữ khóa well (editor) khóa frame: chỉ 01-ai01-lock.json đổi, file fb không đổi
- [ ] **TC-AI01EVAL-FBFILE-009-03** [happy] AI-09 đặt grade: file không chứa grade / ai_grade, grade không được khôi phục sau khi mở lại
- [ ] **TC-AI01EVAL-FBFILE-009-12** [boundary] shot_time của AI-05 (TL3): 7 chữ số được chấp nhận; 6 và 8 chữ số không khớp frame nào
- [ ] **TC-AI01EVAL-FBFILE-009-13** [boundary] shot_time của AI-09 (TL4): 14 chữ số được chấp nhận; 13 và 15 chữ số không khớp frame nào
- [ ] **TC-AI01EVAL-FBFILE-009-15** [boundary] Chưa có giá trị AI và annotator: number_of_pns và các key *_ai_predicted, *_annotator được ghi null, file vẫn được ghi
- [ ] **TC-AI01EVAL-FBFILE-009-16** [boundary] File TL4 ghi trước D-129 với image_size bằng kích thước hiển thị: vẫn load được, sửa lại thì ghi theo ảnh gốc
- [ ] **TC-AI01EVAL-FBFILE-009-18** [authorization] PC chỉ xem (view only) bấm Frame review: bị chặn, lock file và fb file không đổi
- [ ] **TC-AI01EVAL-FBFILE-009-22** [boundary] AI-01 annotator chưa đặt (None), AI = 2: number_of_pns lấy giá trị AI, number_of_pns_annotator = null
- [ ] **TC-AI01EVAL-FBFILE-009-23** [happy] AI-02 annotator đặt False (AI = True): has_micro_pn = False, giá trị AI và annotator giữ riêng, đúng thứ tự key
- [ ] **TC-AI01EVAL-FBFILE-009-24** [boundary] AI-02 annotator chưa đặt (None), AI = True: has_micro_pn lấy giá trị AI, has_micro_pn_annotator = null
- [ ] **TC-AI01EVAL-FBFILE-009-26** [boundary] Gỡ khóa frame cuối cùng: 01-ai01-lock.json vẫn tồn tại với locked_frames [] (không bị xóa)

## REQ-AI01EVAL-FBFILE-010 — Sync AI Data nạp kết quả NN-ai01.json / NN-ai02.json
- [ ] **TC-AI01EVAL-FBFILE-010-01** [happy] Sync AI-01 đặt region PN đúng frame theo shot_time và card AI hiển thị number_of_pns
- [ ] **TC-AI01EVAL-FBFILE-010-02** [happy] Sync AI-02 đặt card AI bằng has_micro_pn = true
- [ ] **TC-AI01EVAL-FBFILE-010-03** [happy] Sync AI-02 đặt card AI bằng has_micro_pn = false
- [ ] **TC-AI01EVAL-FBFILE-010-04** [happy] Sync TL3 khớp entry với frame theo shot_time, không theo trường time
- [ ] **TC-AI01EVAL-FBFILE-010-06** [happy] Sync giữ kết quả thô, không làm mượt giữa các frame
- [ ] **TC-AI01EVAL-FBFILE-010-11** [authorization] Annotator PC giữ khóa well được phép Sync AI Data
- [ ] **TC-AI01EVAL-FBFILE-010-12** [authorization] Annotator PC chỉ xem bị chặn Sync AI Data
- [ ] **TC-AI01EVAL-FBFILE-010-15** [happy] Sync không ghi đè giá trị annotator đã đặt
- [ ] **TC-AI01EVAL-FBFILE-010-16** [happy] Sync không đổi frame đang Locked: giữ nguyên cả region Auto và Manual dù kết quả AI khác
- [ ] **TC-AI01EVAL-FBFILE-010-17** [happy] Sync trên frame Open: region Auto được thay bằng kết quả AI mới, region Manual giữ nguyên
- [ ] **TC-AI01EVAL-FBFILE-010-19** [happy] Sync trên frame Open: region Auto đã bị xóa quay lại sau Sync

## REQ-AI01EVAL-WELLLOCK-001 — File khóa well thư mục feedback-edit/NN-edit.json
- [ ] **TC-AI01EVAL-WELLLOCK-001-02** [happy] PC B mở well 03 khi PC A giữ khóa thì ở chế độ view only
- [ ] **TC-AI01EVAL-WELLLOCK-001-03** [happy] Upload Annotation Data không đưa thư mục feedback-edit lên
- [ ] **TC-AI01EVAL-WELLLOCK-001-08** [boundary] Tên file khóa theo NN hai chữ số tại biên well 01 và well 25
- [ ] **TC-AI01EVAL-WELLLOCK-001-09** [authorization] PC giữ khóa được vẽ và sửa well 03
- [ ] **TC-AI01EVAL-WELLLOCK-001-10** [authorization] PC chỉ xem không vẽ được trên well 03 đang bị PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-001-11** [authorization] PC chỉ xem nhấn Retry lấy được khóa khi khóa đã trống
- [ ] **TC-AI01EVAL-WELLLOCK-001-12** [authorization] Take over khi khóa đang held: hộp xác nhận mặc định No, chọn No thì giữ nguyên
- [ ] **TC-AI01EVAL-WELLLOCK-001-13** [authorization] Take over khi xác nhận Yes: PC cũ mất khóa và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-001-15** [exception] PC giữ khóa treo (crash / mất mạng) quá 5 phút thì PC khác thấy khóa hết hạn

## REQ-AI01EVAL-WELLLOCK-002 — Điều kiện lấy và nhả khóa well
- [ ] **TC-AI01EVAL-WELLLOCK-002-01** [happy] Chọn well khi đang ở sub-tab AI Annotation tạo khóa well
- [ ] **TC-AI01EVAL-WELLLOCK-002-02** [negative] Chọn well khi đang ở tab Image không lấy khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-04** [happy] Đổi dish nhả khóa well đang giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-05** [happy] Rời sub-tab AI Annotation nhả khóa well đang giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-08** [happy] Thu nhỏ cửa sổ không nhả khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-09** [boundary] Idle 9 phút 59 giây khóa vẫn được giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-12** [boundary] Input lúc 9 phút 30 giây làm mốc idle 10 phút mới
- [ ] **TC-AI01EVAL-WELLLOCK-002-13** [happy] Input ở vùng ngoài sub-tab AI Annotation (wheel) reset idle
- [ ] **TC-AI01EVAL-WELLLOCK-002-16** [exception] Idle 10 phút khi well còn file chưa ghi vẫn giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-19** [exception] Chọn well đang do PC khác giữ không lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-21** [negative] Không có thư mục annotation: khóa không được sử dụng
- [ ] **TC-AI01EVAL-WELLLOCK-002-22** [exception] Không đọc được file khóa: banner 'cannot be checked' khi chọn well
- [ ] **TC-AI01EVAL-WELLLOCK-002-23** [authorization] PC giữ khóa vẽ và ghi được khi khóa còn của mình
- [ ] **TC-AI01EVAL-WELLLOCK-002-24** [authorization] PC chỉ xem bị chặn thao tác vẽ khi well đang do PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-26** [authorization] PC chỉ xem Take over khi khóa held: hộp xác nhận mặc định No
- [ ] **TC-AI01EVAL-WELLLOCK-002-27** [authorization] PC giữ khóa bị PC khác takeover: thay đổi chưa ghi bị bỏ và ghi bị chặn
- [ ] **TC-AI01EVAL-WELLLOCK-002-28** [boundary] Phím bấm lúc 9 phút 30 giây làm mốc idle 10 phút mới
- [ ] **TC-AI01EVAL-WELLLOCK-002-29** [boundary] Bấm chuột ngoài vùng AI Annotation (ô Memo) reset mốc idle

## REQ-AI01EVAL-WELLLOCK-003 — Refresh khóa 30 giây và quy tắc hết hạn 5 phút
- [ ] **TC-AI01EVAL-WELLLOCK-003-02** [happy] Khóa còn giữ trong 5 phút: PC khác thấy banner held
- [ ] **TC-AI01EVAL-WELLLOCK-003-05** [boundary] Biên trên 5 phút (5 phút 1 giây): khóa expired
- [ ] **TC-AI01EVAL-WELLLOCK-003-07** [exception] PC giữ khóa crash: sau hơn 5 phút PC khác thấy khóa expired và có thể Take over

## REQ-AI01EVAL-WELLLOCK-004 — Chế độ view only: banner, làm mờ điều khiển, bỏ công cụ vẽ
- [ ] **TC-AI01EVAL-WELLLOCK-004-01** [happy] Khóa do PC-LAB2 giữ: banner held ở đầu trang và có Retry + Take over
- [ ] **TC-AI01EVAL-WELLLOCK-004-04** [happy] Khóa nhả do idle: banner idle chỉ có Retry
- [ ] **TC-AI01EVAL-WELLLOCK-004-06** [boundary] Biên thời gian hết hạn khóa: 5 phút không refresh
- [ ] **TC-AI01EVAL-WELLLOCK-004-08** [authorization] Phân quyền PC chỉ xem: nút Retry và Take over (held) bấm được
- [ ] **TC-AI01EVAL-WELLLOCK-004-09** [authorization] Phân quyền PC giữ khóa: không có banner view only, khối sửa không mờ
- [ ] **TC-AI01EVAL-WELLLOCK-004-10** [authorization] Phân quyền PC chỉ xem: thao tác sửa bị chặn và báo toast người giữ khóa

## REQ-AI01EVAL-WELLLOCK-005 — Từ chối mọi hành động đổi dữ liệu ở view only; giữ điều hướng
- [ ] **TC-AI01EVAL-WELLLOCK-005-02** [happy] View only: chọn dòng bảng, zoom/pan và copy vẫn hoạt động
- [ ] **TC-AI01EVAL-WELLLOCK-005-04** [authorization] View only: thùng rác, Hide/Show và grade bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-05** [authorization] View only: sửa interval/stage, Evaluation, AI-08/AI-10 Save bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-06** [authorization] View only: Sync AI Data và Frame review bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-07** [authorization] View only: Undo (Ctrl+Z) và Redo (Ctrl+Y) bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-08** [authorization] View only: phím tắt Delete và Ctrl+V bị từ chối, không xóa hoặc dán dữ liệu
- [ ] **TC-AI01EVAL-WELLLOCK-005-09** [authorization] View only: kéo đỉnh, kéo region qua badge và thêm đỉnh trực tiếp trên ảnh bị từ chối
- [ ] **TC-AI01EVAL-WELLLOCK-005-10** [negative] View only khi không kiểm tra được khóa: thao tác đổi dữ liệu bị từ chối kèm toast 'cannot be checked'
- [ ] **TC-AI01EVAL-WELLLOCK-005-11** [authorization] PC giữ khóa vẫn vẽ, Undo và Redo được (đối chứng vai trò editor)

## REQ-AI01EVAL-WELLLOCK-006 — Retry và Take over
- [ ] **TC-AI01EVAL-WELLLOCK-006-01** [happy] Retry lấy được khóa khi khóa đang trống
- [ ] **TC-AI01EVAL-WELLLOCK-006-03** [happy] Take over khi khóa held, chọn Yes thì PC mới lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-006-04** [happy] Hộp xác nhận Take over khi held hiển thị đúng văn bản
- [ ] **TC-AI01EVAL-WELLLOCK-006-05** [happy] Hộp xác nhận Take over khi expired hiển thị đúng văn bản
- [ ] **TC-AI01EVAL-WELLLOCK-006-06** [negative] Hộp Take over mặc định No: không chọn gì thì không có thay đổi
- [ ] **TC-AI01EVAL-WELLLOCK-006-09** [happy] PC cũ hiện thông báo khi well khác đã bị PC khác sửa
- [ ] **TC-AI01EVAL-WELLLOCK-006-11** [happy] Lấy khóa sau Take over khi file đã đổi hiện thông báo reloaded
- [ ] **TC-AI01EVAL-WELLLOCK-006-12** [authorization] PC chỉ xem được Take over khi khóa expired và chọn Yes

## REQ-AI01EVAL-WELLLOCK-007 — PC chỉ xem tự kiểm tra lại mỗi 30 giây
- [ ] **TC-AI01EVAL-WELLLOCK-007-01** [happy] PC chỉ xem tự lấy khóa khi người giữ nhả khóa và hiện toast
- [ ] **TC-AI01EVAL-WELLLOCK-007-03** [boundary] Người giữ nhả khóa đúng 1 giây trước mốc kiểm tra lại: PC chỉ xem lấy khóa ở mốc đó
- [ ] **TC-AI01EVAL-WELLLOCK-007-05** [negative] Khóa còn được người giữ refresh thì PC chỉ xem không tự lấy khóa, không hiện toast
- [ ] **TC-AI01EVAL-WELLLOCK-007-06** [authorization] PC chỉ xem bị chặn vẽ khi khóa đang được PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-007-07** [authorization] PC chỉ xem sau khi tự lấy khóa được phép vẽ và lưu
- [ ] **TC-AI01EVAL-WELLLOCK-007-09** [authorization] PC chỉ xem vẫn điều hướng, chọn dòng, zoom và copy được trong lúc kiểm tra lại
- [ ] **TC-AI01EVAL-WELLLOCK-007-10** [exception] Lần kiểm tra lại không kiểm tra được khóa do lỗi mạng share

## REQ-AI01EVAL-WELLLOCK-008 — Reload khi lấy khóa và kiểm tra khóa trước mỗi lần ghi
- [ ] **TC-AI01EVAL-WELLLOCK-008-01** [happy] Lấy khóa khi file well đã đổi: well được đọc lại và lịch sử Undo bị xóa
- [ ] **TC-AI01EVAL-WELLLOCK-008-02** [happy] Lấy khóa khi file well không đổi: không reload, lịch sử Undo giữ nguyên
- [ ] **TC-AI01EVAL-WELLLOCK-008-03** [happy] Thông báo khi lấy khóa và well được reload do file đổi
- [ ] **TC-AI01EVAL-WELLLOCK-008-07** [authorization] PC chỉ xem bị chặn ghi: thao tác ghi bị từ chối và không ghi file
- [ ] **TC-AI01EVAL-WELLLOCK-008-09** [exception] Khóa bị PC khác chiếm trước khi ghi: lần ghi bị chặn và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-008-10** [exception] Khóa không kiểm tra được khi ghi: lần ghi bị chặn

## REQ-AI01EVAL-WELLLOCK-009 — Sau khi nhả do idle: click chuột kế tiếp lấy lại khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-01** [happy] Sau idle 10 phút, file không đổi: click kế tiếp lấy lại khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-02** [exception] Sau idle, file đã bị PC khác đổi: click lấy lại khóa, well được reload và click đó không được thực hiện
- [ ] **TC-AI01EVAL-WELLLOCK-009-03** [happy] Sau reload do idle, lần nhấn chuột tiếp theo được thực hiện bình thường
- [ ] **TC-AI01EVAL-WELLLOCK-009-04** [exception] Sau idle, khóa đã bị PC khác giữ: click không lấy được khóa, trang ở view only
- [ ] **TC-AI01EVAL-WELLLOCK-009-05** [authorization] Ở view only do khóa bị PC khác giữ: thao tác vẽ bị chặn, Take over mặc định No
- [ ] **TC-AI01EVAL-WELLLOCK-009-06** [authorization] Sau khi lấy lại khóa, vai trò PC giữ khóa được thực hiện thao tác chỉnh sửa
- [ ] **TC-AI01EVAL-WELLLOCK-009-07** [authorization] Ở view only sau idle, khi khóa đã trống: Retry lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-09** [boundary] Idle 9 phút 59 giây: khóa còn giữ, click bình thường không cần lấy lại
- [ ] **TC-AI01EVAL-WELLLOCK-009-11** [exception] Sau idle, khóa của PC khác đã hết hạn: click không tự lấy khóa, cần Take over có xác nhận

## REQ-AI01EVAL-WELLLOCK-010 — Không dùng khóa well khi không có thư mục annotation
- [ ] **TC-AI01EVAL-WELLLOCK-010-01** [happy] Dish không có thư mục annotation: chọn well không tạo file khóa
- [ ] **TC-AI01EVAL-WELLLOCK-010-02** [authorization] Annotator (vai trò PC giữ khóa) vẽ region khi không có thư mục annotation: được phép
- [ ] **TC-AI01EVAL-WELLLOCK-010-03** [authorization] PC chỉ xem (vai trò view only) không bị chặn thao tác sửa khi không có thư mục annotation
- [ ] **TC-AI01EVAL-WELLLOCK-010-04** [negative] Dish không có thư mục annotation: không hiện banner View only và không có nút Retry / Take over
- [ ] **TC-AI01EVAL-WELLLOCK-010-05** [boundary] Dish không có thư mục annotation: không có hành vi nhả khóa theo 10 phút không thao tác
- [ ] **TC-AI01EVAL-WELLLOCK-010-07** [exception] Hai PC cùng mở dish không có thư mục annotation: cả hai không bị khóa

## REQ-AI01EVAL-WELLLOCK-011 — Bảng thông báo khóa well (tiếng Anh, tr())
- [ ] **TC-AI01EVAL-WELLLOCK-011-01** [happy] Banner khóa held hiển thị đúng nguyên văn và điền đúng giá trị ngữ cảnh
- [ ] **TC-AI01EVAL-WELLLOCK-011-02** [happy] Banner khóa expired hiển thị đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-03** [exception] Banner khi không kiểm tra được khóa hiển thị lỗi thực tế thay cho <error>
- [ ] **TC-AI01EVAL-WELLLOCK-011-04** [happy] Banner nhả do idle hiển thị đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-05** [happy] Banner held và expired đều có hai nút Retry và Take over
- [ ] **TC-AI01EVAL-WELLLOCK-011-07** [boundary] Biên dưới: 9 min 59 s không thao tác, khóa vẫn thuộc PC hiện tại
- [ ] **TC-AI01EVAL-WELLLOCK-011-11** [authorization] PC giữ khóa: không có banner và hành động đổi dữ liệu được phép
- [ ] **TC-AI01EVAL-WELLLOCK-011-13** [negative] Retry khi khóa còn do PC khác giữ: vẫn view only, banner giữ nguyên
- [ ] **TC-AI01EVAL-WELLLOCK-011-14** [happy] Hộp Take over khi held hiển thị đúng nguyên văn và có Yes / No
- [ ] **TC-AI01EVAL-WELLLOCK-011-15** [negative] Hộp Take over held có No làm mặc định: xác nhận bằng Enter không đổi khóa
- [ ] **TC-AI01EVAL-WELLLOCK-011-16** [happy] Hộp Take over khi expired hiển thị đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-17** [authorization] PC chỉ xem Take over và chọn Yes khi held: PC lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-011-18** [exception] PC bị chiếm khóa: thông báo đúng nguyên văn và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-011-19** [exception] PC bị chiếm khóa, well khác đang có file chưa ghi: thông báo Not saved đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-20** [happy] Lấy khóa khi file well đã đổi: thông báo có hậu tố reloaded, changed on another PC
- [ ] **TC-AI01EVAL-WELLLOCK-011-24** [exception] Thao tác đổi dữ liệu khi không kiểm tra được khóa: toast đúng nguyên văn

## REQ-AI01EVAL-WELLLOCK-012 — Cách hiển thị tên người giữ khóa và định dạng giờ
- [ ] **TC-AI01EVAL-WELLLOCK-012-01** [happy] Holder hiển thị tên PC kèm app user khi lock đang held
- [ ] **TC-AI01EVAL-WELLLOCK-012-02** [happy] Holder chỉ hiển thị tên PC khi không có app user đăng nhập
- [ ] **TC-AI01EVAL-WELLLOCK-012-03** [happy] Giờ mở khóa trong ngày hôm nay hiển thị HH:mm
- [ ] **TC-AI01EVAL-WELLLOCK-012-04** [happy] Giờ mở khóa ngày khác hiển thị yyyy-MM-dd HH:mm
- [ ] **TC-AI01EVAL-WELLLOCK-012-12** [exception] Lock đã expired: holder có app user và giờ last seen
- [ ] **TC-AI01EVAL-WELLLOCK-012-15** [negative] Tên PC và app user có ký tự Unicode tiếng Việt
