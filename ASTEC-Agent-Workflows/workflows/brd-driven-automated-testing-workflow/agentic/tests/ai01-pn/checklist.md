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
- [ ] **TC-AI01VE-AI01-002-11** [authorization] AI (nguồn Auto) sinh region không làm thay đổi trạng thái chọn của người dùng
- [ ] **TC-AI01VE-AI01-002-12** [exception] Mở lại module AI-01 PN thì không có component và nhãn nào được chọn
- [ ] **TC-AI01VE-AI01-002-13** [exception] [CẦN XÁC NHẬN] Trạng thái chọn khi chuyển tab, giếng hoặc dish

## REQ-AI01VE-AI01-003 — Điều kiện bắt đầu vẽ: phải chọn cả component và nhãn
- [ ] **TC-AI01VE-AI01-003-01** [happy] Chọn đủ component Polygon và nhãn PN, click lên ảnh thì bắt đầu vẽ
- [ ] **TC-AI01VE-AI01-003-02** [happy] Chọn đủ component Key Point và nhãn PN, click lên ảnh thì bắt đầu vẽ
- [ ] **TC-AI01VE-AI01-003-03** [happy] Chọn đủ component và nhãn, giữ Space và kéo thì ảnh được pan, không tạo hình
- [ ] **TC-AI01VE-AI01-003-04** [negative] Chưa chọn gì, click lên ảnh thì không có hình nào bắt đầu và hiện gợi ý
- [ ] **TC-AI01VE-AI01-003-05** [negative] Chỉ chọn component Polygon, chưa chọn nhãn PN, click lên ảnh thì không vẽ và hiện gợi ý
- [ ] **TC-AI01VE-AI01-003-06** [negative] Chỉ chọn chip PN, chưa chọn component, click lên ảnh thì không vẽ và hiện gợi ý
- [ ] **TC-AI01VE-AI01-003-07** [negative] Bỏ chọn component sau khi đã chọn đủ, click lên ảnh thì không vẽ và hiện gợi ý
- [ ] **TC-AI01VE-AI01-003-08** [exception] Chỉ chọn component, chưa chọn nhãn, giữ Space và kéo (trạng thái chưa rõ hành vi pan)
- [ ] **TC-AI01VE-AI01-003-09** [authorization] Người dùng (annotator) chọn đủ component và nhãn PN, click lên ảnh thì được bắt đầu vẽ
- [ ] **TC-AI01VE-AI01-003-10** [authorization] Vai trò AI (nguồn Auto): điều kiện chọn component và nhãn có áp dụng hay không

## REQ-AI01VE-AI01-004 — Công cụ Polygon: click đỉnh và cách kết thúc hình
- [ ] **TC-AI01VE-AI01-004-01** [happy] Double-click đóng hình Polygon với 4 đỉnh tạo region PN
- [ ] **TC-AI01VE-AI01-004-02** [happy] Phím Enter đóng hình Polygon với 4 đỉnh tạo region
- [ ] **TC-AI01VE-AI01-004-03** [happy] Click vào đỉnh đầu tiên đóng hình Polygon với 4 đỉnh tạo region
- [ ] **TC-AI01VE-AI01-004-04** [happy] Mỗi click thêm đỉnh theo đúng thứ tự, chưa đóng thì chưa có region
- [ ] **TC-AI01VE-AI01-004-05** [happy] Region lưu kết quả là Polygon, không hiển thị tên công cụ
- [ ] **TC-AI01VE-AI01-004-06** [boundary] Ranh giới đúng 3 đỉnh rồi double-click: hình đóng tạo region
- [ ] **TC-AI01VE-AI01-004-07** [boundary] Dưới 3 đỉnh: Enter, click đỉnh đầu và double-click đều không đóng hình
- [ ] **TC-AI01VE-AI01-004-08** [boundary] Vùng nhận click đỉnh đầu tiên: tại đúng đỉnh đóng hình, cách xa không xác định
- [ ] **TC-AI01VE-AI01-004-09** [negative] Chưa chọn nhãn PN thì click lên ảnh không thêm đỉnh
- [ ] **TC-AI01VE-AI01-004-10** [negative] Double-click khi các cạnh tự cắt nhau (hình nơ) không đóng được
- [ ] **TC-AI01VE-AI01-004-11** [negative] Enter khi có đỉnh nằm ngoài ảnh: region bị từ chối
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
- [ ] **TC-AI01VE-AI01-005-09** [negative] Backspace khi đang vẽ Polygon (ngoài phạm vi Key Point)
- [ ] **TC-AI01VE-AI01-005-10** [authorization] Người dùng được vẽ region PN bằng Key Point
- [ ] **TC-AI01VE-AI01-005-11** [authorization] Region do AI sinh (Auto) có dữ liệu polygon, không có trường công cụ
- [ ] **TC-AI01VE-AI01-005-13** [exception] Đổi công cụ sang Polygon khi đang vẽ Key Point dở thì hình dở bị hủy

## REQ-AI01VE-AI01-006 — Ràng buộc A-1 và A-2: số nhãn/frame/slice của region và số region mỗi frame+slice
- [ ] **TC-AI01VE-AI01-006-01** [happy] Vẽ 1 region PN: region có đúng 1 nhãn, 1 frame, 1 slice
- [ ] **TC-AI01VE-AI01-006-02** [happy] Vẽ 3 region PN liên tiếp trên cùng frame + slice: cả 3 đều được tạo và lưu
- [ ] **TC-AI01VE-AI01-006-03** [happy] Polygon và Key Point cùng nhãn PN trên cùng frame + slice đều được tạo
- [ ] **TC-AI01VE-AI01-006-04** [happy] Region chỉ gắn với 1 slice: sang slice khác thì region không hiển thị
- [ ] **TC-AI01VE-AI01-006-05** [negative] Click đỉnh khi chưa chọn nhãn (0 nhãn): không tạo region
- [ ] **TC-AI01VE-AI01-006-06** [boundary] Số nhãn tối đa của region là 1: AI-01 chỉ có một chip nhãn PN
- [ ] **TC-AI01VE-AI01-006-07** [boundary] Số region PN lớn trên cùng frame + slice (25 region): không bị từ chối
- [ ] **TC-AI01VE-AI01-006-08** [authorization] Người dùng (annotator) vẽ region Manual PN: region có đúng 1 nhãn, 1 frame, 1 slice
- [ ] **TC-AI01VE-AI01-006-09** [authorization] AI (nguồn Auto) sinh region PN: mỗi region có đúng 1 nhãn, 1 frame, 1 slice
- [ ] **TC-AI01VE-AI01-006-10** [exception] Mất kết nối khi đang vẽ region PN thứ 2: hành vi lưu region chưa được spec quy định
- [ ] **TC-AI01VE-AI01-006-11** [exception] Double-click kết thúc polygon: chỉ tạo 1 region, không tạo region trùng

## REQ-AI01VE-AI01-007 — Ràng buộc A-3: polygon tối thiểu 3 đỉnh và không tự cắt
- [ ] **TC-AI01VE-AI01-007-01** [happy] Đóng hình Polygon với đúng 3 đỉnh không tự cắt tạo region
- [ ] **TC-AI01VE-AI01-007-02** [negative] Cố đóng hình khi chỉ có 2 đỉnh bị từ chối, không tạo region
- [ ] **TC-AI01VE-AI01-007-03** [negative] Key Point: Backspace làm còn 2 đỉnh thì Enter không đóng được hình
- [ ] **TC-AI01VE-AI01-007-04** [negative] Đóng hình tự cắt (hình nơ) bị từ chối, không tạo region
- [ ] **TC-AI01VE-AI01-007-05** [boundary] Polygon 4 đỉnh không tự cắt (min+1) đóng được và tạo region
- [ ] **TC-AI01VE-AI01-007-06** [boundary] 3 đỉnh thẳng hàng (diện tích 0) khi đóng hình chưa xác định
- [ ] **TC-AI01VE-AI01-007-07** [exception] Thao tác lặp double-click khi hình tự cắt không tạo region trùng
- [ ] **TC-AI01VE-AI01-007-08** [exception] Sau khi đóng hình tự cắt thất bại, sửa thành hình hợp lệ rồi đóng tạo đúng 1 region

## REQ-AI01VE-AI01-008 — Ràng buộc A-5: region phải nằm trong vùng ảnh
- [ ] **TC-AI01VE-AI01-008-01** [happy] Vẽ polygon có mọi đỉnh trong ảnh: region được tạo
- [ ] **TC-AI01VE-AI01-008-02** [negative] Đóng hình có một đỉnh ngoài ảnh: bị báo lỗi, không tạo region
- [ ] **TC-AI01VE-AI01-008-03** [boundary] Đỉnh đúng trên mép ảnh (x = 0): kết quả theo quy tắc chưa xác nhận
- [ ] **TC-AI01VE-AI01-008-04** [boundary] Đỉnh cách mép trái 1 px (x = 1, trong ảnh): region được tạo
- [ ] **TC-AI01VE-AI01-008-05** [boundary] Đỉnh cách mép trái 1 px ra ngoài (x = -1): bị báo lỗi, không tạo region
- [ ] **TC-AI01VE-AI01-008-06** [authorization] AI (nguồn Auto) sinh region có mọi đỉnh trong ảnh: region Auto được hiển thị
- [ ] **TC-AI01VE-AI01-008-07** [authorization] AI (nguồn Auto) sinh region có đỉnh ngoài ảnh: xử lý chưa xác nhận
- [ ] **TC-AI01VE-AI01-008-08** [negative] Kéo đỉnh ra ngoài ảnh: viền đứt đỏ khi kéo, thả thì region quay về hình cũ
- [ ] **TC-AI01VE-AI01-008-09** [exception] Nhấn Enter lặp lại khi hình có đỉnh ngoài ảnh: không tạo region, không thêm hàng trùng
- [ ] **TC-AI01VE-AI01-008-10** [boundary] Dán cùng frame + slice, đỉnh bị đẩy +10 px ra ngoài ảnh (cách mép 9 px): bị từ chối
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
- [ ] **TC-AI01VE-AI01-010-10** [happy] Bắt đầu hình mới ở ảnh khác: hình cũ bị bỏ và hiện hint 'Previous unfinished shape discarded'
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
- [ ] **TC-AI01VE-AI01-010-23** [exception] Hình Polygon dở khi đổi frame / slice: hành vi chưa được spec [CẦN XÁC NHẬN]
- [ ] **TC-AI01VE-AI01-010-24** [exception] Đổi frame lặp nhiều lần khi đang giữ hình dở: vẫn chỉ một hình dở, không nhân bản

## REQ-AI01VE-AI01-011 — Chọn region và sửa đỉnh (Move vertex) ở chế độ edit
- [ ] **TC-AI01VE-AI01-011-01** [happy] Click region trên ảnh khi không có công cụ vẽ thì region được chọn
- [ ] **TC-AI01VE-AI01-011-02** [happy] Click dòng bảng của region thì region được chọn trên ảnh
- [ ] **TC-AI01VE-AI01-011-03** [happy] Ở edit mode, kéo một đỉnh sang vị trí hợp lệ thì đỉnh di chuyển và hình cập nhật
- [ ] **TC-AI01VE-AI01-011-04** [happy] Một lần kéo đỉnh là một bước undo, Ctrl+Z hoàn tác cả lần kéo
- [ ] **TC-AI01VE-AI01-011-05** [happy] Hai lần kéo đỉnh liên tiếp tạo hai bước undo tách biệt
- [ ] **TC-AI01VE-AI01-011-06** [negative] Kéo đỉnh của region không ở edit mode thì đỉnh không di chuyển
- [ ] **TC-AI01VE-AI01-011-07** [negative] Ở edit mode của region A, kéo đỉnh của region B (không edit) thì B không di chuyển
- [ ] **TC-AI01VE-AI01-011-08** [negative] Click region khi đang chọn công cụ vẽ: điều kiện chọn chưa được spec nêu
- [ ] **TC-AI01VE-AI01-011-09** [exception] Nhấn Delete khi đang kéo đỉnh thì region không bị xóa
- [ ] **TC-AI01VE-AI01-011-10** [authorization] Người dùng được phép kéo đỉnh region Auto ở edit mode
- [ ] **TC-AI01VE-AI01-011-11** [authorization] Vai trò AI (nguồn Auto) không có quyền kéo đỉnh: cơ chế chặn chưa được spec mô tả

## REQ-AI01VE-AI01-012 — Di chuyển cả polygon bằng kéo bên trong region (edit mode)
- [ ] **TC-AI01VE-AI01-012-01** [happy] Kéo bên trong region đang edit tới vị trí hợp lệ: toàn bộ polygon tịnh tiến theo
- [ ] **TC-AI01VE-AI01-012-02** [happy] Một lần kéo là một bước undo: Ctrl+Z đưa polygon về hình trước khi kéo
- [ ] **TC-AI01VE-AI01-012-03** [happy] Mỗi lần kéo là một bước undo riêng: hai lần kéo liên tiếp, một Ctrl+Z chỉ hoàn tác lần thứ hai
- [ ] **TC-AI01VE-AI01-012-04** [negative] Ngoài edit mode, kéo bên trong region không di chuyển region
- [ ] **TC-AI01VE-AI01-012-05** [negative] Kéo bên trong region khác (không phải region đang edit) không di chuyển region đó
- [ ] **TC-AI01VE-AI01-012-06** [negative] Kéo bên trong region làm hình ra ngoài ảnh: hiện viền đứt đỏ và gợi ý khi đang kéo, không clamp
- [ ] **TC-AI01VE-AI01-012-07** [negative] Thả chuột khi hình ra ngoài ảnh: region bị từ chối và quay về hình trước khi kéo
- [ ] **TC-AI01VE-AI01-012-08** [boundary] Biên mép ảnh: đỉnh vượt 1 px ra ngoài mép phải (x = W+1) bị từ chối; hành vi tại đúng biên x = W cần xác nhận
- [ ] **TC-AI01VE-AI01-012-09** [boundary] Ngưỡng bắt đầu kéo: rê dưới ngưỡng không di chuyển region, vượt ngưỡng thì mọi đỉnh tịnh tiến cùng delta
- [ ] **TC-AI01VE-AI01-012-10** [authorization] Người dùng kéo region Auto do AI sinh ở edit mode: được phép, region chuyển sang Manual
- [ ] **TC-AI01VE-AI01-012-11** [authorization] Vai trò AI (nguồn Auto): quyền kéo polygon chưa được xác định trong ma trận vai trò
- [ ] **TC-AI01VE-AI01-012-12** [exception] Nhấn Delete khi đang giữ chuột kéo region: region không bị xóa

## REQ-AI01VE-AI01-013 — Di chuyển cả polygon bằng badge số (edit mode)
- [ ] **TC-AI01VE-AI01-013-01** [happy] Badge của region đang edit hiển thị vòng dày và biểu tượng move
- [ ] **TC-AI01VE-AI01-013-02** [happy] Hover badge ở edit mode: con trỏ là bàn tay mở
- [ ] **TC-AI01VE-AI01-013-03** [happy] Kéo badge ở edit mode: con trỏ là bàn tay nắm
- [ ] **TC-AI01VE-AI01-013-04** [happy] Kéo badge tịnh tiến mọi đỉnh cùng một delta, hình không đổi
- [ ] **TC-AI01VE-AI01-013-05** [happy] Badge đi theo polygon sau khi kéo badge
- [ ] **TC-AI01VE-AI01-013-06** [happy] Sau khi kéo badge, region vẫn được chọn và vẫn ở edit mode
- [ ] **TC-AI01VE-AI01-013-07** [happy] Chế độ edit thắng công cụ vẽ đang chọn khi kéo badge
- [ ] **TC-AI01VE-AI01-013-08** [happy] Nhấn (không kéo) trong vùng badge không kết thúc edit mode
- [ ] **TC-AI01VE-AI01-013-09** [happy] Ưu tiên badge khi điểm nhấn vừa trong vùng badge vừa gần đỉnh
- [ ] **TC-AI01VE-AI01-013-10** [happy] Ctrl+Z hoàn tác một lần kéo badge
- [ ] **TC-AI01VE-AI01-013-11** [negative] Badge của region không ở edit mode không kéo được
- [ ] **TC-AI01VE-AI01-013-12** [negative] Kéo dưới ngưỡng kéo hệ thống không làm badge di chuyển
- [ ] **TC-AI01VE-AI01-013-13** [negative] Kéo badge làm hình ra ngoài ảnh bị từ chối khi thả
- [ ] **TC-AI01VE-AI01-013-14** [boundary] Vùng bắt badge 13 px: biên 12 px, 13 px, 14 px
- [ ] **TC-AI01VE-AI01-013-15** [boundary] Vùng bắt badge 13 px tính theo màn hình, không đổi theo zoom
- [ ] **TC-AI01VE-AI01-013-16** [authorization] Người dùng kéo badge region Auto: hình đổi và Source chuyển Manual
- [ ] **TC-AI01VE-AI01-013-17** [authorization] Vai trò AI: region Auto không tự thay đổi khi không có thao tác kéo
- [ ] **TC-AI01VE-AI01-013-18** [negative] Badge của region khác không có tay kéo và không đổi con trỏ
- [ ] **TC-AI01VE-AI01-013-19** [exception] Nhấn Delete khi đang kéo badge không xóa region

## REQ-AI01VE-AI01-014 — Quy tắc chung của các thao tác kéo khi edit: ưu tiên bắt, ngưỡng kéo, cảnh báo trực tiếp, từ chối khi thả
- [ ] **TC-AI01VE-AI01-014-01** [happy] Kéo đỉnh hợp lệ sau khi vượt ngưỡng kéo
- [ ] **TC-AI01VE-AI01-014-02** [happy] Badge được ưu tiên hơn đỉnh khi vùng bắt chồng nhau
- [ ] **TC-AI01VE-AI01-014-03** [happy] Đỉnh được ưu tiên hơn cạnh khi cùng nằm trong vùng bắt
- [ ] **TC-AI01VE-AI01-014-04** [happy] Nhấn bên trong region (thấp nhất trong thứ tự ưu tiên) kéo tịnh tiến cả polygon
- [ ] **TC-AI01VE-AI01-014-05** [happy] Cạnh được ưu tiên hơn bên trong region: kéo sinh đỉnh mới
- [ ] **TC-AI01VE-AI01-014-06** [happy] Click trên cạnh dưới ngưỡng kéo thì thêm đỉnh tại điểm nhấn
- [ ] **TC-AI01VE-AI01-014-07** [happy] Kéo đỉnh ra ngoài ảnh: viền đứt đỏ và gợi ý khi đang kéo, không clamp
- [ ] **TC-AI01VE-AI01-014-08** [negative] Thả đỉnh ra ngoài ảnh: region quay về hình cũ kèm gợi ý
- [ ] **TC-AI01VE-AI01-014-09** [happy] Kéo đỉnh làm hình tự cắt: viền đứt đỏ và gợi ý khi đang kéo
- [ ] **TC-AI01VE-AI01-014-10** [negative] Thả đỉnh làm hình tự cắt: region quay về hình cũ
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
- [ ] **TC-AI01VE-AI01-014-23** [authorization] Vai trò AI không thực hiện thao tác kéo; Source chỉ đổi khi người dùng kéo hợp lệ

## REQ-AI01VE-AI01-015 — Thêm đỉnh (Add vertex) ở chế độ edit
- [ ] **TC-AI01VE-AI01-015-01** [happy] Click đúng trên cạnh mở: thêm đỉnh ngay sau đỉnh đầu của cạnh
- [ ] **TC-AI01VE-AI01-015-02** [happy] Click trên cạnh đóng: đỉnh được thêm vào cuối đường bao
- [ ] **TC-AI01VE-AI01-015-03** [happy] Nhấn và kéo cạnh tới vị trí hợp lệ: đỉnh mới đi theo con trỏ và dừng tại nơi thả
- [ ] **TC-AI01VE-AI01-015-04** [happy] Ctrl+Z sau khi thêm đỉnh: một bước undo tên 'Add vertex'
- [ ] **TC-AI01VE-AI01-015-05** [happy] Thêm đỉnh trên region Auto: Source chuyển Manual, ai_original giữ hình AI gốc
- [ ] **TC-AI01VE-AI01-015-06** [happy] Thêm đỉnh lần thứ hai trên region đã Manual: ai_original vẫn là hình trước lần sửa đầu tiên
- [ ] **TC-AI01VE-AI01-015-07** [negative] Ngoài chế độ edit: nhấn trên cạnh không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-08** [negative] Kéo đỉnh mới ra ngoài ảnh rồi thả: hình về như cũ, không có đỉnh mới, có gợi ý
- [ ] **TC-AI01VE-AI01-015-09** [negative] Kéo đỉnh mới làm hình tự cắt rồi thả: bị từ chối
- [ ] **TC-AI01VE-AI01-015-10** [negative] Nhấn trên badge ở chế độ edit: badge được ưu tiên, không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-11** [boundary] Biên 6 px hai phía cạnh: 6 px thêm đỉnh, 7 px không thêm
- [ ] **TC-AI01VE-AI01-015-12** [boundary] Biên vùng đỉnh 8 px: cách đỉnh 7 px không thêm, cách đỉnh 9 px thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-13** [boundary] Ngưỡng kéo: dưới ngưỡng là click thêm đỉnh tại chỗ nhấn, vượt ngưỡng là kéo đỉnh theo con trỏ
- [ ] **TC-AI01VE-AI01-015-14** [boundary] Điểm cách đỉnh không quá 0.001 px ảnh: không thêm đỉnh
- [ ] **TC-AI01VE-AI01-015-15** [boundary] Cạnh ngắn khoảng 16 px: giữa cạnh không bắt được ở zoom thường, zoom vào thì bắt được
- [ ] **TC-AI01VE-AI01-015-16** [authorization] Vai trò Người dùng (annotator) thêm đỉnh ở chế độ edit: được phép
- [ ] **TC-AI01VE-AI01-015-17** [authorization] Vai trò AI (nguồn Auto): quyền thêm đỉnh chưa được spec quy định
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
- [ ] **TC-AI01VE-AI01-016-04** [happy] Delete vertex là một bước undo tên Delete vertex, Ctrl+Z khôi phục đỉnh
- [ ] **TC-AI01VE-AI01-016-05** [happy] Xóa đỉnh trên region Auto chuyển Source thành Manual và giữ ai_original
- [ ] **TC-AI01VE-AI01-016-06** [happy] Phím Delete khi đang nhắm một đỉnh vẫn xóa cả region
- [ ] **TC-AI01VE-AI01-016-07** [authorization] Người dùng (annotator) được phép xóa đỉnh ở edit mode
- [ ] **TC-AI01VE-AI01-016-08** [authorization] Vai trò AI (nguồn Auto) đối với thao tác xóa đỉnh
- [ ] **TC-AI01VE-AI01-016-09** [negative] Chuột phải gần đỉnh khi region không ở edit mode không mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-10** [negative] Chuột phải trong region nhưng xa đỉnh và cạnh không mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-11** [negative] Chuột phải trên badge gần đỉnh: badge được ưu tiên, không mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-12** [boundary] Biên 7 px (max-1) của vùng 8 px: mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-13** [boundary] Biên 8 px (max) của vùng đỉnh: kết quả cần xác nhận
- [ ] **TC-AI01VE-AI01-016-14** [boundary] Biên 9 px (max+1) ngoài vùng 8 px: không mở menu Delete vertex
- [ ] **TC-AI01VE-AI01-016-15** [boundary] Polygon đúng 3 đỉnh: mục Delete vertex bị vô hiệu
- [ ] **TC-AI01VE-AI01-016-16** [boundary] Polygon 4 đỉnh (min+1): mục Delete vertex bật, xóa xong còn 3 đỉnh
- [ ] **TC-AI01VE-AI01-016-17** [negative] Xóa đỉnh làm polygon tự cắt bị từ chối, hiện gợi ý, hình không đổi
- [ ] **TC-AI01VE-AI01-016-18** [exception] Sau khi xóa bị từ chối, Ctrl+Z hoàn tác bước trước đó chứ không phải Delete vertex

## REQ-AI01VE-AI01-017 — Sao chép một polygon (Ctrl+C)
- [ ] **TC-AI01VE-AI01-017-01** [happy] Ctrl+C một region rồi Ctrl+V: bản sao có hình và nhãn của nguồn, ID mới
- [ ] **TC-AI01VE-AI01-017-02** [happy] Ctrl+C không làm thay đổi region nguồn
- [ ] **TC-AI01VE-AI01-017-03** [boundary] Clipboard giữ đúng một polygon: copy region B sau region A thì chỉ còn B
- [ ] **TC-AI01VE-AI01-017-04** [negative] Ctrl+C khi chưa chọn region nào: không làm gì, không thông báo
- [ ] **TC-AI01VE-AI01-017-05** [authorization] Người dùng sao chép region do AI sinh (Auto): được phép, nguồn vẫn Auto
- [ ] **TC-AI01VE-AI01-017-06** [authorization] Vai trò AI (nguồn Auto): không có quyền sao chép do AI thực hiện
- [ ] **TC-AI01VE-AI01-017-07** [exception] Clipboard theo từng module: copy ở AI-02 không ghi đè polygon đã copy ở AI-01
- [ ] **TC-AI01VE-AI01-017-08** [exception] Xóa region nguồn sau khi copy: clipboard vẫn giữ polygon
- [ ] **TC-AI01VE-AI01-017-09** [exception] Ctrl+C khi đang vẽ shape dở: hành vi chưa được spec nêu

## REQ-AI01VE-AI01-018 — Dán một polygon (Ctrl+V)
- [ ] **TC-AI01VE-AI01-018-01** [happy] Dán cùng frame + slice: region mới lệch +10 px ảnh theo x và y
- [ ] **TC-AI01VE-AI01-018-02** [happy] Region dán có ID mới và Source = Manual
- [ ] **TC-AI01VE-AI01-018-03** [happy] Region dán ở trạng thái visible
- [ ] **TC-AI01VE-AI01-018-04** [happy] Region dán được chọn và ở edit mode
- [ ] **TC-AI01VE-AI01-018-05** [happy] Copy region Auto rồi dán: region mới là Manual và không có ai_original
- [ ] **TC-AI01VE-AI01-018-06** [happy] Dán ở frame/slice khác: region mới ở cùng tọa độ ảnh, không lệch
- [ ] **TC-AI01VE-AI01-018-07** [happy] Chế độ composite: frame hiện tại và slice của region nguồn
- [ ] **TC-AI01VE-AI01-018-08** [happy] Clipboard giữ khi đổi frame/slice và dán được tiếp
- [ ] **TC-AI01VE-AI01-018-09** [happy] Dán liên tiếp nhiều lần trên cùng frame + slice: mỗi lần tạo một region mới
- [ ] **TC-AI01VE-AI01-018-10** [happy] Ctrl+Z sau khi dán gỡ region mới
- [ ] **TC-AI01VE-AI01-018-11** [boundary] Dán khi cùng frame + slice, đỉnh cách mép phải ảnh 1 px sau khi dịch: region được tạo
- [ ] **TC-AI01VE-AI01-018-12** [boundary] Dán khi đỉnh sau khi dịch +10 px đúng bằng mép phải ảnh
- [ ] **TC-AI01VE-AI01-018-13** [boundary] Dán khi đỉnh sau khi dịch +10 px vượt mép phải 1 px: bị từ chối, không tạo region
- [ ] **TC-AI01VE-AI01-018-14** [boundary] Dán khi đỉnh sau khi dịch +10 px vượt mép dưới 1 px (trục y): bị từ chối
- [ ] **TC-AI01VE-AI01-018-15** [negative] Dán khi kích thước ảnh khác ảnh nguồn: bị từ chối, không scale
- [ ] **TC-AI01VE-AI01-018-16** [negative] Clipboard rỗng: Ctrl+V im lặng, không thay đổi
- [ ] **TC-AI01VE-AI01-018-17** [negative] Clipboard chỉ dùng trong module gốc: Ctrl+V ở AI-02 không dán
- [ ] **TC-AI01VE-AI01-018-18** [exception] Đổi giếng: clipboard bị xóa, Ctrl+V không làm gì
- [ ] **TC-AI01VE-AI01-018-19** [exception] Đổi dish: clipboard bị xóa, Ctrl+V không làm gì
- [ ] **TC-AI01VE-AI01-018-20** [exception] Ctrl+V khi đang vẽ dở Key Point: hình dở bị hủy
- [ ] **TC-AI01VE-AI01-018-21** [authorization] Người dùng (annotator) dán một region thành công
- [ ] **TC-AI01VE-AI01-018-22** [authorization] Vai trò AI (nguồn Auto): quyền dán không được spec nêu

## REQ-AI01VE-AI01-019 — Sao chép / dán nhiều region
- [ ] **TC-AI01VE-AI01-019-01** [happy] Ctrl+V sau khi copy 3 region tạo 3 region mới trên cùng frame + slice
- [ ] **TC-AI01VE-AI01-019-02** [happy] Ctrl+V nhiều region là một bước undo tên 'Paste 3 regions'
- [ ] **TC-AI01VE-AI01-019-03** [happy] Menu bảng 'Copy 3 regions' sao chép đúng 3 region đã chọn
- [ ] **TC-AI01VE-AI01-019-04** [boundary] Menu bảng khi chỉ chọn 1 region (n = 1): nhãn mục menu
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
- [ ] **TC-AI01VE-AI01-019-16** [authorization] Vai trò AI (nguồn Auto): quyền sao chép / dán nhiều region chưa được spec nêu
- [ ] **TC-AI01VE-AI01-019-17** [exception] Đổi giếng hoặc dish sau khi copy nhiều region: clipboard bị xóa, Ctrl+V không làm gì
- [ ] **TC-AI01VE-AI01-019-18** [exception] Xóa region nguồn sau khi copy nhiều region rồi Ctrl+V
- [ ] **TC-AI01VE-AI01-019-19** [negative] Dán nhiều region khi kích thước ảnh khác ảnh nguồn: không region nào được dán, không scale
- [ ] **TC-AI01VE-AI01-019-20** [boundary] Dán 3 region, 1 ra ngoài ảnh: tên bước undo khi số region được dán khác số region đã chọn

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
- [ ] **TC-AI01VE-AI01-021-01** [happy] Bấm biểu tượng mắt để ẩn rồi hiện lại region
- [ ] **TC-AI01VE-AI01-021-02** [happy] Bấm thùng rác để xóa region và hiện toast Undo
- [ ] **TC-AI01VE-AI01-021-03** [happy] Chọn region rồi nhấn Delete để xóa và hiện toast Undo
- [ ] **TC-AI01VE-AI01-021-04** [happy] Bấm Undo trên toast để khôi phục region vừa xóa bằng thùng rác
- [ ] **TC-AI01VE-AI01-021-05** [happy] Xóa bằng Delete một region đang ẩn
- [ ] **TC-AI01VE-AI01-021-06** [happy] Xóa bằng Delete một region không nằm ở frame đang hiển thị
- [ ] **TC-AI01VE-AI01-021-07** [authorization] Người dùng (annotator) được ẩn/hiện và xóa region
- [ ] **TC-AI01VE-AI01-021-08** [authorization] Quyền ẩn/xóa region của vai trò AI (nguồn Auto)
- [ ] **TC-AI01VE-AI01-021-09** [negative] Nhấn Delete khi chưa chọn region nào
- [ ] **TC-AI01VE-AI01-021-10** [negative] Nhấn Delete khi đang ở tab khác Feedback
- [ ] **TC-AI01VE-AI01-021-11** [negative] Nhấn Delete khi đang gõ trong ô Memo
- [ ] **TC-AI01VE-AI01-021-12** [exception] Nhấn Delete khi đang giữ chuột kéo chỉnh sửa region
- [ ] **TC-AI01VE-AI01-021-13** [exception] Nhấn Delete khi đang kéo timeline
- [ ] **TC-AI01VE-AI01-021-14** [exception] Nhấn Delete khi đang vẽ dở một Key Point
- [ ] **TC-AI01VE-AI01-021-15** [exception] Bấm nhanh hai lần biểu tượng mắt trên cùng một dòng
- [ ] **TC-AI01VE-AI01-021-16** [exception] Mất kết nối hoặc lỗi ghi khi ẩn region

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
- [ ] **TC-AI01VE-AI01-022-14** [negative] Delete không xóa region ở module có vẽ bị tắt
- [ ] **TC-AI01VE-AI01-022-15** [negative] Delete khi đang gõ trong ô Memo chỉ xóa ký tự, không xóa region
- [ ] **TC-AI01VE-AI01-022-16** [authorization] Người dùng (annotator) được phép xóa region bằng Delete
- [ ] **TC-AI01VE-AI01-022-17** [authorization] Vai trò AI (nguồn Auto) và thao tác Delete
- [ ] **TC-AI01VE-AI01-022-18** [exception] Toast Undo đã tự ẩn, Ctrl+Z vẫn khôi phục region vừa xóa
- [ ] **TC-AI01VE-AI01-022-19** [exception] Delete chỉ xóa region của module hiện tại

## REQ-AI01VE-AI01-023 — Mô hình dữ liệu Region của AI-01
- [ ] **TC-AI01VE-AI01-023-01** [happy] Region PN vẽ bằng Polygon có đủ 12 trường theo mô hình Region
- [ ] **TC-AI01VE-AI01-023-02** [happy] Region PN vẽ ở AI-01 có module = AI01 và label = PN
- [ ] **TC-AI01VE-AI01-023-03** [happy] Region PN do người dùng vẽ có source = Manual và ai_original = null
- [ ] **TC-AI01VE-AI01-023-04** [happy] Region PN Auto chưa được sửa có ai_original = null
- [ ] **TC-AI01VE-AI01-023-05** [happy] Region lưu frame_time, frame_index, slice, slice_offset của ảnh lúc tạo
- [ ] **TC-AI01VE-AI01-023-06** [happy] Region giữ frame_time, frame_index, slice, slice_offset lúc tạo khi chuyển frame / slice
- [ ] **TC-AI01VE-AI01-023-07** [happy] Region vẽ bằng Key Point có outer là Polygon và inner = null
- [ ] **TC-AI01VE-AI01-023-08** [happy] Dữ liệu region không có trường lưu công cụ vẽ (Polygon / Key Point)
- [ ] **TC-AI01VE-AI01-023-09** [authorization] Người dùng sửa region Auto: source chuyển Manual, ai_original giữ hình AI trước lần sửa đầu tiên
- [ ] **TC-AI01VE-AI01-023-10** [authorization] Region PN do AI sinh ra có source = Auto, module = AI01, label = PN
- [ ] **TC-AI01VE-AI01-023-16** [exception] Mất kết nối hoặc lỗi ghi khi lưu region PN vừa vẽ

## REQ-AI01BANG-TIMELINE-001 — Dải Legend và cờ "現在" của timeline
- [ ] **TC-AI01BANG-TIMELINE-001-01** [happy] Dải trên cùng hiển thị legend màu của AI-01 PN
- [ ] **TC-AI01BANG-TIMELINE-001-02** [happy] Cờ 現在 hiển thị đúng định dạng `現在 : <hours>h`
- [ ] **TC-AI01BANG-TIMELINE-001-03** [happy] Năm dải xếp đúng thứ tự trên xuống với Y quy định
- [ ] **TC-AI01BANG-TIMELINE-001-04** [boundary] Biên Y của dải Legend: Y=0 và Y=14 thuộc dải, Y=15 nằm ngoài
- [ ] **TC-AI01BANG-TIMELINE-001-05** [boundary] Điểm chạm Y=53 giữa Phase band và Image availability
- [ ] **TC-AI01BANG-TIMELINE-001-06** [boundary] Biên Y của Label lane: Y=17 và Y=29
- [ ] **TC-AI01BANG-TIMELINE-001-07** [boundary] Biên Y của Hour axis: Y=62 và Y=80
- [ ] **TC-AI01BANG-TIMELINE-001-08** [happy] Legend đổi theo module đang hoạt động khi chuyển sang AI-02
- [ ] **TC-AI01BANG-TIMELINE-001-10** [exception] Giếng không có frame: dải Legend và cờ 現在 ở trạng thái không xác định

## REQ-AI01BANG-TIMELINE-002 — Dải Phase band và trục giờ (Hour axis)
- [ ] **TC-AI01BANG-TIMELINE-002-01** [happy] Phase band hiển thị đúng 4 giai đoạn liền kề trong dải Y 31–53
- [ ] **TC-AI01BANG-TIMELINE-002-02** [happy] Ranh giới giai đoạn đặt đúng tại 20 h, 68 h, 168 h theo công thức vị trí
- [ ] **TC-AI01BANG-TIMELINE-002-03** [happy] Trục giờ hiển thị đúng 5 vạch 0, 20, 68, 168, 240 h
- [ ] **TC-AI01BANG-TIMELINE-002-04** [boundary] Vạch 0 h và 240 h nằm đúng mép thang, không vẽ vạch ngoài mép
- [ ] **TC-AI01BANG-TIMELINE-002-05** [boundary] Biên trên và biên dưới của phase band khớp Y 31–53
- [ ] **TC-AI01BANG-TIMELINE-002-06** [boundary] Biên trên và biên dưới của trục giờ khớp Y 62–80
- [ ] **TC-AI01BANG-TIMELINE-002-07** [negative] Frame có giờ ngoài 0–240 h: phase band và trục giờ không có kết quả xác định
- [ ] **TC-AI01BANG-TIMELINE-002-08** [authorization] Người dùng (annotator) xem được phase band và trục giờ, rê chuột xem tooltip
- [ ] **TC-AI01BANG-TIMELINE-002-09** [exception] Widget có width không đủ (≤ 16 px): hành vi vẽ không xác định
- [ ] **TC-AI01BANG-TIMELINE-002-10** [exception] Đổi width khi đang hiển thị: ranh giới và vạch tính lại theo công thức

## REQ-AI01BANG-TIMELINE-003 — Dải Image availability (có ảnh / chưa có ảnh)
- [ ] **TC-AI01BANG-TIMELINE-003-01** [happy] Vùng có ảnh được tô đậm, vùng chưa có ảnh tô nhạt trên dải Image availability
- [ ] **TC-AI01BANG-TIMELINE-003-02** [happy] Dải Image availability đổi theo giếng đang chọn
- [ ] **TC-AI01BANG-TIMELINE-003-03** [negative] Giếng chưa có ảnh nào: toàn bộ dải Image availability tô nhạt
- [ ] **TC-AI01BANG-TIMELINE-003-04** [negative] Frame có giờ ngoài khoảng 0–240 h: cách hiển thị dải chưa được spec quy định
- [ ] **TC-AI01BANG-TIMELINE-003-05** [boundary] Biên dọc của dải Image availability: Y 53 và Y 59
- [ ] **TC-AI01BANG-TIMELINE-003-06** [boundary] Biên ngang của dải: frame 0 h và frame 240 h
- [ ] **TC-AI01BANG-TIMELINE-003-07** [boundary] Ranh giới đậm/nhạt tại frame có ảnh cuối và frame chưa có ảnh đầu
- [ ] **TC-AI01BANG-TIMELINE-003-08** [happy] Dải có hiển thị chữ 画像あり / 画像なし hay không
- [ ] **TC-AI01BANG-TIMELINE-003-09** [authorization] Người dùng (annotator) nhìn thấy phân biệt đậm/nhạt và xem tooltip khi hover
- [ ] **TC-AI01BANG-TIMELINE-003-10** [authorization] Annotator click vào vùng mờ trước frame đầu trên dải bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-003-11** [authorization] Annotator không kéo được đường 現在 xuyên qua dải Image availability
- [ ] **TC-AI01BANG-TIMELINE-003-12** [exception] Không tải được dữ liệu ảnh của giếng: dải hiển thị ra sao chưa được spec quy định
- [ ] **TC-AI01BANG-TIMELINE-003-13** [exception] Dải repaint theo dữ liệu ảnh mới khi model thay đổi
- [ ] **TC-AI01BANG-TIMELINE-003-14** [exception] Đổi giếng khi đang kéo marker: dải hiển thị theo giếng mới

## REQ-AI01BANG-TIMELINE-004 — Công thức vị trí ngang trên timeline
- [ ] **TC-AI01BANG-TIMELINE-004-01** [happy] Vị trí x của 50 h theo công thức ở width 1000
- [ ] **TC-AI01BANG-TIMELINE-004-02** [happy] Ranh giới giai đoạn 20 h, 68 h, 168 h đặt đúng theo công thức ở width 1000
- [ ] **TC-AI01BANG-TIMELINE-004-03** [happy] Vạch marker frame 120 h đặt đúng theo công thức ở ba độ rộng widget
- [ ] **TC-AI01BANG-TIMELINE-004-04** [happy] Mark trên label lane của frame 68 h đặt theo công thức ở width 800
- [ ] **TC-AI01BANG-TIMELINE-004-05** [happy] Vạch trục giờ 168 h đặt đúng theo công thức ở width 1200
- [ ] **TC-AI01BANG-TIMELINE-004-06** [happy] Đường 現在 đặt đúng theo công thức ở 186 h, width 1000
- [ ] **TC-AI01BANG-TIMELINE-004-07** [boundary] Giờ 0 (min) cho x = 8 px
- [ ] **TC-AI01BANG-TIMELINE-004-08** [boundary] Giờ 240 (max) cho x = width − 8 px
- [ ] **TC-AI01BANG-TIMELINE-004-09** [boundary] Giờ 1 (min + 1) cho x ≈ 12,1 px
- [ ] **TC-AI01BANG-TIMELINE-004-10** [boundary] Giờ 239 (max − 1) cho x ≈ 987,9 px
- [ ] **TC-AI01BANG-TIMELINE-004-11** [boundary] Giờ −1 (min − 1) ngoài thang 0–240 h
- [ ] **TC-AI01BANG-TIMELINE-004-12** [boundary] Giờ 241 (max + 1) ngoài thang 0–240 h
- [ ] **TC-AI01BANG-TIMELINE-004-13** [boundary] Width 16 px (chiều rộng vùng vẽ bằng 0) cho mọi giờ x = 8 px
- [ ] **TC-AI01BANG-TIMELINE-004-14** [negative] Frame không có giá trị giờ, công thức không tính được x
- [ ] **TC-AI01BANG-TIMELINE-004-15** [authorization] Annotator kéo marker hiện tại tại x = 770,6 px vẫn scrub được
- [ ] **TC-AI01BANG-TIMELINE-004-16** [authorization] Annotator không kéo được đường '現在' ở x ≈ 770,6 px
- [ ] **TC-AI01BANG-TIMELINE-004-17** [authorization] Record do AI tạo (Source = Auto) ở frame 120 h hiển thị đúng x = 500 px
- [ ] **TC-AI01BANG-TIMELINE-004-18** [exception] Đổi width từ 1000 sang 800 px thì đường '現在' được đặt lại theo công thức
- [ ] **TC-AI01BANG-TIMELINE-004-19** [exception] Widget chưa có width (width = 0) khi chưa hiển thị

## REQ-AI01BANG-TIMELINE-005 — Đường dọc "現在" cắt toàn bộ timeline và không kéo được
- [ ] **TC-AI01BANG-TIMELINE-005-01** [happy] Đường 現在 chạy suốt chiều cao timeline qua mọi dải
- [ ] **TC-AI01BANG-TIMELINE-005-02** [happy] Đường 現在 cùng hiển thị với marker frame hiện tại
- [ ] **TC-AI01BANG-TIMELINE-005-03** [happy] Đổi frame bằng slider: đường 現在 đứng yên, marker di chuyển
- [ ] **TC-AI01BANG-TIMELINE-005-04** [negative] Click trên đường 現在 không đổi vị trí đường
- [ ] **TC-AI01BANG-TIMELINE-005-05** [authorization] Annotator kéo được marker frame hiện tại, còn đường 現在 thì không
- [ ] **TC-AI01BANG-TIMELINE-005-06** [authorization] Annotator bị chặn khi kéo đường 現在
- [ ] **TC-AI01BANG-TIMELINE-005-07** [exception] Kéo marker đi qua đường 現在: đường 現在 không bị kéo theo
- [ ] **TC-AI01BANG-TIMELINE-005-08** [exception] Giếng không có frame: đường 現在 hiển thị khi thiếu marker

## REQ-AI01BANG-TIMELINE-006 — Label lane: mỗi frame có ≥ 1 region hiển thị có một dấu chấm (AI-01)
- [ ] **TC-AI01BANG-TIMELINE-006-01** [happy] Frame có 1 region trên 1 slice: đúng 1 chấm đặc tại frame đó
- [ ] **TC-AI01BANG-TIMELINE-006-02** [happy] Frame có nhiều region trên nhiều slice: vẫn đúng 1 chấm
- [ ] **TC-AI01BANG-TIMELINE-006-03** [authorization] Tooltip chấm có nhiều region hiển thị thời gian, số thứ tự frame và số lượng
- [ ] **TC-AI01BANG-TIMELINE-006-04** [happy] Frame không có record không hiển thị chấm, kể cả khi frame liền kề có region
- [ ] **TC-AI01BANG-TIMELINE-006-05** [happy] Chấm AI-01 là chấm tròn đặc, màu nhãn PN theo bảng màu chung
- [ ] **TC-AI01BANG-TIMELINE-006-06** [boundary] Biên thời gian: region ở frame đầu và frame cuối của well đều có chấm
- [ ] **TC-AI01BANG-TIMELINE-006-07** [boundary] Biên slice: region chỉ ở slice đầu (1/101) hoặc slice cuối (101/101) vẫn có chấm
- [ ] **TC-AI01BANG-TIMELINE-006-08** [negative] Frame mà mọi record đều ẩn không có chấm
- [ ] **TC-AI01BANG-TIMELINE-006-09** [boundary] Biên số region hiển thị: 2 region, ẩn dần đến 0 thì chấm mất đúng lúc
- [ ] **TC-AI01BANG-TIMELINE-006-10** [exception] Đang kéo marker: chấm của frame có region vẫn hiển thị dưới marker
- [ ] **TC-AI01BANG-TIMELINE-006-11** [authorization] Annotator bị chặn: click vùng mờ trước frame đầu / sau frame cuối bị bỏ qua, chấm không đổi

## REQ-AI01BANG-TIMELINE-007 — Mark của label lane cập nhật trực tiếp và bỏ qua record bị ẩn
- [ ] **TC-AI01BANG-TIMELINE-007-01** [happy] Tạo region mới trên frame chưa có record: chấm xuất hiện ngay
- [ ] **TC-AI01BANG-TIMELINE-007-02** [happy] Xoá region cuối cùng của frame: chấm mất ngay; Undo: chấm trở lại
- [ ] **TC-AI01BANG-TIMELINE-007-03** [happy] Ẩn region duy nhất của frame: chấm mất; hiện lại: chấm quay lại
- [ ] **TC-AI01BANG-TIMELINE-007-04** [happy] Frame có 2 region, ẩn 1: vẫn còn chấm
- [ ] **TC-AI01BANG-TIMELINE-007-05** [happy] Copy qua menu chuột phải rồi dán sang frame/slice khác: chấm ở frame đích xuất hiện, frame nguồn không đổi
- [ ] **TC-AI01BANG-TIMELINE-007-06** [happy] Chuyển region sang frame/slice khác: mark frame cũ mất, frame mới có chấm
- [ ] **TC-AI01BANG-TIMELINE-007-07** [happy] Redo sau Undo xoá region: chấm mất lại
- [ ] **TC-AI01BANG-TIMELINE-007-08** [boundary] Frame có 2 region đều ẩn: không có chấm; hiện 1 region: chấm trở lại
- [ ] **TC-AI01BANG-TIMELINE-007-10** [negative] Nhấn Enter với shape 2 đỉnh: chấm tại 10:00 chỉ xuất hiện khi có record được tạo
- [ ] **TC-AI01BANG-TIMELINE-007-11** [negative] Kéo region vi phạm ràng buộc hình học khi thả: bị từ chối, chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-007-12** [authorization] Annotator sửa region đang ở edit mode (được phép): region vẫn hiển thị, chấm giữ nguyên
- [ ] **TC-AI01BANG-TIMELINE-007-13** [authorization] Annotator kéo region không ở edit mode (bị cấm): bị chặn, chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-007-14** [exception] Xoá record ẩn khi frame còn region hiển thị khác: chấm giữ nguyên
- [ ] **TC-AI01BANG-TIMELINE-007-15** [exception] Xoá record ẩn duy nhất của frame: frame vẫn không có chấm
- [ ] **TC-AI01BANG-TIMELINE-007-17** [exception] Bấm mắt hai lần liên tiếp: trạng thái cuối khớp với chấm
- [ ] **TC-AI01BANG-TIMELINE-007-18** [exception] Chuyển frame rồi quay lại khi region đang ẩn: vẫn ẩn, không có chấm

## REQ-AI01BANG-TIMELINE-008 — Chấm của frame hiện tại được vẽ lớn hơn kèm vòng
- [ ] **TC-AI01BANG-TIMELINE-008-01** [happy] Chấm frame hiện tại có bán kính 5 px, lớn hơn chấm frame khác
- [ ] **TC-AI01BANG-TIMELINE-008-02** [happy] Chấm frame hiện tại có vòng trắng mảnh và vòng ngoài cùng màu chấm
- [ ] **TC-AI01BANG-TIMELINE-008-03** [happy] Khi đổi frame bằng phím →, kiểu chấm lớn chuyển sang frame mới
- [ ] **TC-AI01BANG-TIMELINE-008-04** [happy] Frame hiện tại có nhiều region trên nhiều slice chỉ có một chấm lớn
- [ ] **TC-AI01BANG-TIMELINE-008-05** [negative] Frame hiện tại có region nhưng tất cả đang ẩn: không có chấm lớn
- [ ] **TC-AI01BANG-TIMELINE-008-06** [authorization] Annotator chọn hàng bảng để nhảy frame, chấm lớn chuyển theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-008-07** [exception] Esc khi đang kéo marker: chấm lớn trở về frame trước khi nhấn
- [ ] **TC-AI01BANG-TIMELINE-008-08** [exception] Xóa region cuối cùng của frame hiện tại: chấm lớn biến mất, Undo khôi phục

## REQ-AI01BANG-TIMELINE-009 — Mỗi module cung cấp mark cho timeline qua TimelineMarks(currentFrame)
- [ ] **TC-AI01BANG-TIMELINE-009-01** [happy] Chấm timeline khớp bảng Feedback khi record nằm ở hai frame
- [ ] **TC-AI01BANG-TIMELINE-009-02** [happy] Chấm timeline xuất hiện ngay khi tạo region mới
- [ ] **TC-AI01BANG-TIMELINE-009-03** [negative] Record bị ẩn không được vẽ chấm trên timeline
- [ ] **TC-AI01BANG-TIMELINE-009-04** [negative] Kéo region vi phạm A-3 / A-5 bị từ chối thì chấm timeline không đổi
- [ ] **TC-AI01BANG-TIMELINE-009-05** [boundary] Chấm timeline ở frame đầu và frame cuối của dải hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-009-06** [boundary] Record ở slice đầu và slice cuối đều tạo chấm cho frame
- [ ] **TC-AI01BANG-TIMELINE-009-07** [authorization] Annotator xóa region bằng thùng rác thì chấm timeline biến mất
- [ ] **TC-AI01BANG-TIMELINE-009-08** [authorization] Record Source = Auto do AI tạo ra xuất hiện chấm trên timeline
- [ ] **TC-AI01BANG-TIMELINE-009-09** [authorization] Annotator không sửa được record khi không ở edit mode, chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-009-10** [exception] Undo và Redo cập nhật chấm timeline theo bảng
- [ ] **TC-AI01BANG-TIMELINE-009-11** [exception] Đổi module AI rồi quay lại: timeline chỉ vẽ mark của module đang chọn

## REQ-AI01BANG-TIMELINE-010 — Phạm vi hợp lệ của timeline và vùng bị làm mờ
- [ ] **TC-AI01BANG-TIMELINE-010-01** [happy] Press-and-drag trong vùng hợp lệ scrub tới frame cuối hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-010-02** [happy] Vùng trước frame đầu và sau frame cuối được vẽ mờ, vùng hợp lệ không mờ
- [ ] **TC-AI01BANG-TIMELINE-010-03** [negative] Hover vùng mờ hiển thị con trỏ not-allowed
- [ ] **TC-AI01BANG-TIMELINE-010-04** [negative] Press và kéo bắt đầu trong vùng mờ không scrub
- [ ] **TC-AI01BANG-TIMELINE-010-05** [negative] Tooltip khi hover vùng mờ chưa được spec xác định
- [ ] **TC-AI01BANG-TIMELINE-010-06** [boundary] Press đúng vạch frame đầu (biên hợp lệ dưới) nhảy tới frame đầu
- [ ] **TC-AI01BANG-TIMELINE-010-07** [boundary] Press đúng vạch frame cuối (biên hợp lệ trên) nhảy tới frame cuối
- [ ] **TC-AI01BANG-TIMELINE-010-08** [boundary] Press cách vạch frame đầu 7 px (ngoài hit area, trong vùng mờ) bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-010-09** [boundary] Tại frame cuối, press 3 px trong hit area nằm ở vùng mờ vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-010-10** [boundary] Tại frame đầu, press 3 px trong hit area nằm ở vùng mờ vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-010-11** [boundary] Kéo marker vượt frame cuối bị giới hạn tại frame cuối
- [ ] **TC-AI01BANG-TIMELINE-010-12** [authorization] Annotator click trong vùng hợp lệ được phép nhảy tới frame gần nhất
- [ ] **TC-AI01BANG-TIMELINE-010-13** [authorization] Annotator click vùng mờ trước frame đầu bị chặn
- [ ] **TC-AI01BANG-TIMELINE-010-14** [authorization] Annotator click vùng mờ sau frame cuối bị chặn
- [ ] **TC-AI01BANG-TIMELINE-010-15** [exception] Đổi giếng khi đang kéo marker kết thúc kéo, không yêu cầu frame
- [ ] **TC-AI01BANG-TIMELINE-010-16** [exception] Mất focus cửa sổ khi đang kéo marker kết thúc kéo tại frame snap cuối

## REQ-AI01BANG-TIMELINE-011 — Tooltip khi hover timeline
- [ ] **TC-AI01BANG-TIMELINE-011-01** [happy] Hover chấm nhiều region: tooltip hiện thời gian, Frame n/N, nhãn PN và số lượng
- [ ] **TC-AI01BANG-TIMELINE-011-02** [authorization] Annotator được phép hover timeline để xem tooltip
- [ ] **TC-AI01BANG-TIMELINE-011-03** [negative] Hover vị trí frame không có mark: nội dung tooltip chưa được spec
- [ ] **TC-AI01BANG-TIMELINE-011-04** [boundary] Frame đầu (Frame 1/N) có 1 region: tooltip hiện Frame 1/120 và số lượng 1
- [ ] **TC-AI01BANG-TIMELINE-011-05** [boundary] Frame cuối (Frame N/N) có 2 region trên 2 slice: tooltip hiện Frame 120/120 và số lượng 2
- [ ] **TC-AI01BANG-TIMELINE-011-06** [exception] Đang kéo marker: đưa con trỏ lên chấm không hiện tooltip hover thông thường
- [ ] **TC-AI01BANG-TIMELINE-011-07** [exception] Thả chuột kết thúc kéo: hover chấm hiện lại tooltip hover thông thường
- [ ] **TC-AI01BANG-TIMELINE-011-08** [exception] Mất chuột khi đang kéo (Alt+Tab): drag kết thúc, hover tooltip hoạt động lại
- [ ] **TC-AI01BANG-TIMELINE-011-09** [exception] Thêm region trên frame đang hover: tooltip cập nhật số lượng

## REQ-AI01BANG-TIMELINE-012 — Click/nhấn trên timeline nhảy tới frame gần nhất và bắt marker
- [ ] **TC-AI01BANG-TIMELINE-012-01** [happy] Click giữa hai frame nhảy tới frame gần nhất và bắt marker
- [ ] **TC-AI01BANG-TIMELINE-012-02** [happy] Nhả chuột không di chuyển là click điều hướng
- [ ] **TC-AI01BANG-TIMELINE-012-03** [happy] Press-and-drag từ điểm trong phạm vi hợp lệ: marker và viewer bám theo con trỏ
- [ ] **TC-AI01BANG-TIMELINE-012-04** [happy] Con trỏ pointing hand ở vùng hợp lệ ngoài hit area marker
- [ ] **TC-AI01BANG-TIMELINE-012-05** [negative] Nhấn trong vùng mờ sau frame cuối rồi kéo vào phạm vi hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-012-06** [boundary] Biên hit area marker ±6 px: 6 px bắt marker, 7 px nhảy tới frame gần nhất
- [ ] **TC-AI01BANG-TIMELINE-012-07** [boundary] Biên hit area tại frame cuối: 6 px vào vùng mờ vẫn bắt marker, 7 px bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-012-08** [boundary] Nhấn đúng giữa hai frame cách đều: frame được chọn chưa xác định
- [ ] **TC-AI01BANG-TIMELINE-012-09** [authorization] Annotator nhấn trong phạm vi hợp lệ gần frame cuối: nhảy tới 18:30
- [ ] **TC-AI01BANG-TIMELINE-012-10** [authorization] Annotator nhấn vùng mờ trước frame đầu bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-012-11** [exception] Mất chuột khi đang scrub (Alt+Tab): kết thúc kéo như nhả tại frame snap cuối
- [ ] **TC-AI01BANG-TIMELINE-012-12** [exception] Đổi giếng khi đang kéo: kết thúc kéo, không yêu cầu frame nào
- [ ] **TC-AI01BANG-TIMELINE-012-13** [exception] Esc khi đang kéo: marker quay về frame trước khi nhấn

## REQ-AI01BANG-TIMELINE-013 — Marker frame hiện tại
- [ ] **TC-AI01BANG-TIMELINE-013-01** [happy] Marker frame hiện tại có đúng kiểu, phạm vi và tam giác phía trên
- [ ] **TC-AI01BANG-TIMELINE-013-02** [happy] Đổi frame bằng slider thì marker chuyển tới frame mới
- [ ] **TC-AI01BANG-TIMELINE-013-03** [happy] Đổi frame bằng phím ←/→ thì marker di chuyển theo
- [ ] **TC-AI01BANG-TIMELINE-013-04** [happy] Chấm mark AI-01 ở frame hiện tại vẫn hiển thị dưới marker
- [ ] **TC-AI01BANG-TIMELINE-013-05** [happy] Vạch mark AI-07 ở frame hiện tại vẫn hiển thị dưới marker
- [ ] **TC-AI01BANG-TIMELINE-013-06** [boundary] Marker tại frame đầu tiên (0 h) không vượt trước frame đầu
- [ ] **TC-AI01BANG-TIMELINE-013-07** [boundary] Marker tại frame cuối không vượt sau frame cuối
- [ ] **TC-AI01BANG-TIMELINE-013-08** [negative] Không có frame hiện tại thì marker không được vẽ
- [ ] **TC-AI01BANG-TIMELINE-013-09** [authorization] Annotator đổi frame bằng click hàng bảng thì marker nhảy tới frame của hàng
- [ ] **TC-AI01BANG-TIMELINE-013-10** [exception] Đổi frame liên tiếp nhanh thì marker khớp frame cuối cùng đang hiển thị
- [ ] **TC-AI01BANG-TIMELINE-013-11** [exception] Đổi frame bằng slider khi đang kéo marker thì marker không nhảy theo cho tới khi thả

## REQ-AI01BANG-TIMELINE-014 — Kéo marker: vùng bắt (hit area)
- [ ] **TC-AI01BANG-TIMELINE-014-01** [happy] Nhấn đúng đường marker rồi kéo ngang để scrub
- [ ] **TC-AI01BANG-TIMELINE-014-02** [authorization] Annotator (được phép) nhấn vào tam giác marker rồi kéo để scrub
- [ ] **TC-AI01BANG-TIMELINE-014-03** [boundary] Nhấn cách đường marker đúng 6 px phía phải: bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-04** [boundary] Nhấn cách đường marker đúng 6 px phía trái: bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-05** [boundary] Nhấn cách đường marker 7 px: không bắt marker, xử lý như click thường
- [ ] **TC-AI01BANG-TIMELINE-014-07** [boundary] Nhấn ở mép trên label lane (y = 17 px) trong ±6 px: bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-08** [boundary] Nhấn cách đường 3 px ở dưới đáy hit area (y = 54 px): không thuộc hit area, xử lý như click thường
- [ ] **TC-AI01BANG-TIMELINE-014-09** [happy] Trong hit area, marker thắng click-to-navigate: không nhảy frame khi nhấn
- [ ] **TC-AI01BANG-TIMELINE-014-10** [boundary] Frame cuối: nhấn phần hit area nằm trong vùng mờ vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-11** [boundary] Frame đầu: nhấn phần hit area nằm trước frame đầu vẫn bắt marker
- [ ] **TC-AI01BANG-TIMELINE-014-12** [authorization] Annotator nhấn vùng mờ ngoài hit area sau frame cuối: bị bỏ qua

## REQ-AI01BANG-TIMELINE-015 — Kéo marker: bám theo con trỏ, snap vào frame hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-015-01** [happy] Kéo marker giữa hai frame: marker nhảy tới frame gần nhất
- [ ] **TC-AI01BANG-TIMELINE-015-02** [boundary] Kéo tại điểm giữa hai frame: lệch 1 px mỗi phía chọn frame gần hơn
- [ ] **TC-AI01BANG-TIMELINE-015-03** [boundary] Kéo quá frame cuối: marker dừng ở frame cuối 18:30
- [ ] **TC-AI01BANG-TIMELINE-015-04** [boundary] Kéo quá frame đầu: marker dừng ở frame đầu 10:00
- [ ] **TC-AI01BANG-TIMELINE-015-05** [happy] Kéo marker ra ngoài timeline theo chiều ngang: vẫn snap vào frame hợp lệ
- [ ] **TC-AI01BANG-TIMELINE-015-06** [happy] Kéo marker ra ngoài timeline theo chiều dọc: marker vẫn theo con trỏ ngang
- [ ] **TC-AI01BANG-TIMELINE-015-07** [boundary] Đưa con trỏ ra ngoài phạm vi rồi quay lại: snap lại frame hợp lệ gần nhất
- [ ] **TC-AI01BANG-TIMELINE-015-08** [negative] Kéo bắt đầu ngoài marker rồi rời timeline: hành vi bám theo chưa được spec nêu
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
- [ ] **TC-AI01BANG-TIMELINE-016-06** [negative] Kéo ra ngoài phạm vi khi đã ở frame cuối: không yêu cầu frame mới
- [ ] **TC-AI01BANG-TIMELINE-016-07** [boundary] Giới hạn 100 ms: 99 ms bị chặn, 100 ms và 101 ms được gửi
- [ ] **TC-AI01BANG-TIMELINE-016-08** [authorization] Người dùng (annotator) được phép kéo marker để scrub: viewer theo frame snap
- [ ] **TC-AI01BANG-TIMELINE-016-09** [authorization] Người dùng (annotator) không được kéo đường 現在: đường không di chuyển
- [ ] **TC-AI01BANG-TIMELINE-016-10** [exception] Cửa sổ mất focus (Alt+Tab) khi đang kéo: kết thúc như nhả chuột tại frame snap cuối
- [ ] **TC-AI01BANG-TIMELINE-016-11** [exception] Đổi giếng hoặc dish khi đang kéo: kết thúc kéo, không yêu cầu frame nào
- [ ] **TC-AI01BANG-TIMELINE-016-12** [exception] Yêu cầu frame trước chưa hoàn tất khi đến lượt yêu cầu mới
- [ ] **TC-AI01BANG-TIMELINE-016-13** [exception] Nhả chuột khi frame cuối trùng frame đã yêu cầu trước đó: vẫn yêu cầu frame cuối

## REQ-AI01BANG-TIMELINE-017 — Ngưỡng bắt đầu kéo marker
- [ ] **TC-AI01BANG-TIMELINE-017-01** [happy] Kéo marker vượt ngưỡng thì scrub và snap tới frame gần nhất
- [ ] **TC-AI01BANG-TIMELINE-017-02** [negative] Press rồi release tại chỗ trên marker thì frame không đổi
- [ ] **TC-AI01BANG-TIMELINE-017-03** [boundary] Kéo đúng N-1 px rồi thả thì không scrub
- [ ] **TC-AI01BANG-TIMELINE-017-04** [boundary] Kéo đúng N px: hành vi tại biên ngưỡng
- [ ] **TC-AI01BANG-TIMELINE-017-05** [boundary] Kéo đúng N+1 px thì scrub bắt đầu
- [ ] **TC-AI01BANG-TIMELINE-017-06** [boundary] Kéo dọc vượt N px (không ngang): ngưỡng tính theo trục nào
- [ ] **TC-AI01BANG-TIMELINE-017-07** [authorization] Đường 現在 không kéo được dù kéo vượt ngưỡng
- [ ] **TC-AI01BANG-TIMELINE-017-08** [exception] Mất focus cửa sổ khi đang press dưới ngưỡng
- [ ] **TC-AI01BANG-TIMELINE-017-09** [exception] Mất focus cửa sổ sau khi đã scrub: drag kết thúc tại frame snap cuối

## REQ-AI01BANG-TIMELINE-018 — Con trỏ chuột trên timeline
- [ ] **TC-AI01BANG-TIMELINE-018-01** [happy] Hover hit area marker hiển thị bàn tay mở
- [ ] **TC-AI01BANG-TIMELINE-018-02** [happy] Hover vùng hợp lệ ngoài marker hiển thị bàn tay chỉ
- [ ] **TC-AI01BANG-TIMELINE-018-03** [happy] Hover vùng mờ hiển thị con trỏ not-allowed
- [ ] **TC-AI01BANG-TIMELINE-018-04** [happy] Kéo marker hiển thị bàn tay nắm
- [ ] **TC-AI01BANG-TIMELINE-018-05** [negative] Nhấn trong vùng mờ rồi kéo vào vùng hợp lệ không hiển thị bàn tay nắm
- [ ] **TC-AI01BANG-TIMELINE-018-06** [negative] Kéo marker sang vùng mờ vẫn giữ bàn tay nắm
- [ ] **TC-AI01BANG-TIMELINE-018-07** [boundary] Biên hit area marker 5 px, 6 px, 7 px
- [ ] **TC-AI01BANG-TIMELINE-018-08** [boundary] Biên vùng hợp lệ đầu và cuối timeline
- [ ] **TC-AI01BANG-TIMELINE-018-09** [boundary] Hit area marker tại frame cuối nằm trong vùng mờ
- [ ] **TC-AI01BANG-TIMELINE-018-10** [authorization] Annotator kéo marker để scrub được phép
- [ ] **TC-AI01BANG-TIMELINE-018-11** [authorization] Annotator click vùng mờ bị bỏ qua
- [ ] **TC-AI01BANG-TIMELINE-018-12** [authorization] Annotator không kéo được đường 現在
- [ ] **TC-AI01BANG-TIMELINE-018-13** [exception] Mất focus cửa sổ khi đang kéo marker

## REQ-AI01BANG-TIMELINE-019 — Tooltip khi đang kéo marker
- [ ] **TC-AI01BANG-TIMELINE-019-01** [happy] Tooltip hiện cạnh marker khi kéo, đúng định dạng HH:MM · Frame n/N
- [ ] **TC-AI01BANG-TIMELINE-019-02** [happy] Tooltip cập nhật theo frame snap khi kéo qua nhiều frame
- [ ] **TC-AI01BANG-TIMELINE-019-03** [happy] Hover tooltip thông thường bị chặn khi đang kéo marker
- [ ] **TC-AI01BANG-TIMELINE-019-04** [happy] Hover tooltip thông thường hoạt động lại sau khi thả marker
- [ ] **TC-AI01BANG-TIMELINE-019-05** [negative] Nhấn marker rồi thả dưới ngưỡng kéo không tạo tooltip kéo
- [ ] **TC-AI01BANG-TIMELINE-019-06** [negative] Esc khi đang kéo marker huỷ kéo và trả marker về frame trước khi nhấn
- [ ] **TC-AI01BANG-TIMELINE-019-07** [boundary] Tooltip tại frame đầu tiên (min) hiển thị Frame 1/N
- [ ] **TC-AI01BANG-TIMELINE-019-08** [boundary] Kéo ra trước frame đầu (min-1) vẫn snap frame đầu, tooltip giữ Frame 1/N
- [ ] **TC-AI01BANG-TIMELINE-019-09** [boundary] Tooltip tại frame cuối (max) hiển thị Frame N/N
- [ ] **TC-AI01BANG-TIMELINE-019-10** [boundary] Kéo ra sau frame cuối (max+1) vẫn snap frame cuối, tooltip giữ Frame N/N
- [ ] **TC-AI01BANG-TIMELINE-019-11** [authorization] Hover (không nhấn) chỉ hiện tooltip hover, không hiện tooltip kéo
- [ ] **TC-AI01BANG-TIMELINE-019-12** [authorization] Vai trò annotator không kéo được đường 現在 nên không có tooltip kéo
- [ ] **TC-AI01BANG-TIMELINE-019-13** [exception] Mất focus cửa sổ khi đang kéo kết thúc drag tại frame snap cuối
- [ ] **TC-AI01BANG-TIMELINE-019-14** [exception] Đổi well khi đang kéo kết thúc drag không yêu cầu frame nào
- [ ] **TC-AI01BANG-TIMELINE-019-15** [exception] Đổi frame bằng slider khi đang kéo không làm marker nhảy, tooltip vẫn theo con trỏ
- [ ] **TC-AI01BANG-TIMELINE-019-16** [exception] Kéo ra ngoài widget timeline theo chiều dọc vẫn bám frame snap

## REQ-AI01BANG-TIMELINE-020 — Thay đổi frame từ bên ngoài khi đang kéo
- [ ] **TC-AI01BANG-TIMELINE-020-01** [happy] Đang kéo marker, nhấn ←/→ thì marker vẫn theo con trỏ
- [ ] **TC-AI01BANG-TIMELINE-020-02** [happy] Đang kéo marker, đổi frame bằng slider thì marker không di chuyển; nhả chuột thì kéo thắng
- [ ] **TC-AI01BANG-TIMELINE-020-03** [happy] Không kéo: đổi frame bằng slider thì marker theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-020-04** [happy] Không kéo: nhấn ←/→ thì marker theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-020-05** [happy] Không kéo: nhảy frame bằng click hàng bảng thì marker theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-020-06** [negative] Nhấn giữ marker chưa vượt ngưỡng kéo, đổi frame bằng slider thì marker theo frame mới
- [ ] **TC-AI01BANG-TIMELINE-020-07** [authorization] Annotator không kéo được đường 現在 trong lúc đổi frame
- [ ] **TC-AI01BANG-TIMELINE-020-08** [exception] Đang kéo marker, nhấn giữ ←/→ liên tục rồi nhả thì marker không bị kẹt và bám frame khi nhả
- [ ] **TC-AI01BANG-TIMELINE-020-09** [exception] Đang kéo marker, nhảy frame từ hàng bảng thì marker không di chuyển

## REQ-AI01BANG-TIMELINE-021 — Esc huỷ thao tác kéo timeline
- [ ] **TC-AI01BANG-TIMELINE-021-01** [happy] Esc huỷ kéo marker: marker và viewer về frame trước khi press
- [ ] **TC-AI01BANG-TIMELINE-021-02** [happy] Esc huỷ kéo bắt đầu từ vùng ngoài marker (press-elsewhere drag)
- [ ] **TC-AI01BANG-TIMELINE-021-03** [happy] Esc khi kéo timeline ở edit mode không thoát edit mode
- [ ] **TC-AI01BANG-TIMELINE-021-04** [happy] Esc khi kéo timeline không huỷ shape đang vẽ dở
- [ ] **TC-AI01BANG-TIMELINE-021-05** [happy] Esc khi kéo timeline không xoá pending event AI-03
- [ ] **TC-AI01BANG-TIMELINE-021-06** [happy] Esc khi không kéo ở edit mode vẫn kết thúc edit mode (hành vi cũ)
- [ ] **TC-AI01BANG-TIMELINE-021-07** [negative] Esc lần hai khi vẫn giữ chuột sau khi đã huỷ kéo
- [ ] **TC-AI01BANG-TIMELINE-021-08** [negative] Esc trong lúc kéo đỉnh region không được timeline bắt
- [ ] **TC-AI01BANG-TIMELINE-021-09** [boundary] Esc huỷ kéo bắt đầu từ frame cuối 18:30: marker về 18:30
- [ ] **TC-AI01BANG-TIMELINE-021-10** [boundary] Esc sau khi thả chuột (kéo đã kết thúc) không huỷ kéo
- [ ] **TC-AI01BANG-TIMELINE-021-11** [boundary] Esc khi đã nhấn marker nhưng chưa vượt ngưỡng bắt đầu kéo
- [ ] **TC-AI01BANG-TIMELINE-021-12** [authorization] Người dùng (annotator) được huỷ kéo marker bằng Esc
- [ ] **TC-AI01BANG-TIMELINE-021-13** [authorization] Annotator nhấn vùng mờ trước frame đầu rồi Esc: click bị bỏ qua, Esc không huỷ kéo
- [ ] **TC-AI01BANG-TIMELINE-021-14** [authorization] Annotator kéo đường 現在: không kéo được, Esc không ảnh hưởng marker
- [ ] **TC-AI01BANG-TIMELINE-021-15** [exception] Mất focus cửa sổ khi đang kéo (Alt+Tab) kết thúc kéo; Esc sau đó không huỷ
- [ ] **TC-AI01BANG-TIMELINE-021-16** [exception] Đổi well khi đang kéo: kéo kết thúc không yêu cầu frame; Esc sau đó không đưa marker về frame cũ
- [ ] **TC-AI01BANG-TIMELINE-021-17** [exception] Esc khi có yêu cầu frame đang chờ (throttle 100 ms) vẫn đưa về frame trước khi press

## REQ-AI01BANG-TIMELINE-022 — Mất chuột khi đang kéo (đổi cửa sổ, ẩn widget, đổi giếng/dish)
- [ ] **TC-AI01BANG-TIMELINE-022-01** [happy] Alt+Tab khi đang kéo: viewer hiển thị frame snap cuối và kéo kết thúc
- [ ] **TC-AI01BANG-TIMELINE-022-02** [exception] Alt+Tab khi con trỏ đã kéo ra ngoài timeline: lấy frame snap cuối đã snap trước đó
- [ ] **TC-AI01BANG-TIMELINE-022-03** [exception] Widget timeline bị ẩn khi đang kéo: kéo kết thúc như release tại frame snap cuối
- [ ] **TC-AI01BANG-TIMELINE-022-04** [exception] Đổi giếng khi đang kéo: kéo kết thúc ngay, không yêu cầu frame theo danh sách cũ
- [ ] **TC-AI01BANG-TIMELINE-022-05** [exception] Đổi dish khi đang kéo: kéo kết thúc ngay, không yêu cầu frame theo danh sách cũ

## REQ-AI01BANG-TIMELINE-023 — Quy tắc điều hướng của timeline
- [ ] **TC-AI01BANG-TIMELINE-023-01** [happy] Chuyển frame bằng timeline giữ nguyên slice
- [ ] **TC-AI01BANG-TIMELINE-023-02** [happy] Chuyển frame bằng timeline giữ nguyên chế độ composite
- [ ] **TC-AI01BANG-TIMELINE-023-03** [happy] Shape chưa hoàn tất còn nguyên khi quay lại frame của nó
- [ ] **TC-AI01BANG-TIMELINE-023-04** [happy] Edit mode được giữ khi chuyển frame bằng click timeline
- [ ] **TC-AI01BANG-TIMELINE-023-05** [happy] Edit mode được giữ khi chuyển frame bằng kéo marker timeline
- [ ] **TC-AI01BANG-TIMELINE-023-06** [negative] Nhấn vùng mờ ngoài frame hợp lệ không làm mất shape dở
- [ ] **TC-AI01BANG-TIMELINE-023-07** [authorization] Người dùng (annotator) chuyển frame bằng timeline chỉ đổi frame
- [ ] **TC-AI01BANG-TIMELINE-023-08** [authorization] Chuyển frame bằng timeline không cho phép sửa region khi không ở edit mode
- [ ] **TC-AI01BANG-TIMELINE-023-09** [exception] Đổi well khi đang có shape dở sau khi chuyển frame bằng timeline
- [ ] **TC-AI01BANG-TIMELINE-023-10** [exception] Chuyển frame bằng timeline khi frame đích lỗi tải

## REQ-AI01BANG-TIMELINE-024 — Timeline không có tiêu điểm bàn phím riêng
- [ ] **TC-AI01BANG-TIMELINE-024-01** [happy] Sau khi click timeline, ←/→ vẫn bước frame toàn ứng dụng
- [ ] **TC-AI01BANG-TIMELINE-024-02** [happy] Timeline không nhận focus bàn phím riêng
- [ ] **TC-AI01BANG-TIMELINE-024-03** [negative] Click vùng mờ trước frame đầu rồi nhấn ← ở frame đầu
- [ ] **TC-AI01BANG-TIMELINE-024-04** [negative] Nhấn ←/→ khi con trỏ đang ở ô Memo
- [ ] **TC-AI01BANG-TIMELINE-024-05** [authorization] Annotator bước frame bằng ←/→ sau khi click timeline
- [ ] **TC-AI01BANG-TIMELINE-024-06** [exception] Nhấn ←/→ khi đang kéo marker timeline
- [ ] **TC-AI01BANG-TIMELINE-024-07** [exception] Nhấn ←/→ sau click timeline khi đang có shape dở

## REQ-AI01BANG-TIMELINE-025 — Timeline vẽ lại mỗi khi model thay đổi
- [ ] **TC-AI01BANG-TIMELINE-025-01** [happy] Tạo region trên frame chưa có record: chấm PN xuất hiện ngay trên timeline
- [ ] **TC-AI01BANG-TIMELINE-025-02** [happy] Dán region sang frame chưa có record: chấm xuất hiện ở frame đích, chấm frame nguồn không đổi
- [ ] **TC-AI01BANG-TIMELINE-025-03** [happy] Đổi frame hiện tại bằng slider: marker chuyển tới frame mới, số chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-025-04** [boundary] Số record trên một frame 0 -> 1 -> 2: luôn một chấm, tooltip đếm đúng
- [ ] **TC-AI01BANG-TIMELINE-025-05** [boundary] Frame có 2 region, ẩn lần lượt: chấm còn khi còn 1 region hiển thị, mất khi 0 region hiển thị
- [ ] **TC-AI01BANG-TIMELINE-025-06** [boundary] Region chỉ có ở slice khác slice đang xem: frame vẫn có chấm
- [ ] **TC-AI01BANG-TIMELINE-025-08** [negative] Shape dở 2 đỉnh nhấn Enter: chưa tạo record nên label lane không có chấm mới
- [ ] **TC-AI01BANG-TIMELINE-025-09** [negative] Ctrl+Z khi không có bước undo: timeline không đổi, không toast
- [ ] **TC-AI01BANG-TIMELINE-025-10** [authorization] Người dùng ẩn region bằng icon mắt: chấm biến mất; hiện lại: chấm quay lại
- [ ] **TC-AI01BANG-TIMELINE-025-11** [authorization] Người dùng xoá region cuối bằng thùng rác: chấm mất; Undo trên toast: chấm quay lại
- [ ] **TC-AI01BANG-TIMELINE-025-12** [authorization] Người dùng kéo đỉnh khi region không ở edit mode bị chặn: region và chấm không đổi
- [ ] **TC-AI01BANG-TIMELINE-025-13** [authorization] AI tạo record Source = Auto khi Sync AI Data: chấm PN xuất hiện ngay trên timeline
- [ ] **TC-AI01BANG-TIMELINE-025-14** [exception] Đổi well khi đang kéo marker: drag kết thúc không request frame, chấm theo well mới
- [ ] **TC-AI01BANG-TIMELINE-025-15** [exception] Model đổi khi widget timeline đang bị ẩn: khi hiện lại, chấm đúng với model hiện tại
- [ ] **TC-AI01BANG-TIMELINE-025-16** [exception] Chuỗi undo/redo xen kẽ nhanh: trạng thái chấm cuối cùng khớp model
- [ ] **TC-AI01BANG-TIMELINE-025-17** [exception] Chuyển module AI-01 -> AI-02 -> AI-01: chấm AI-01 giữ đúng dữ liệu

## REQ-AI01BANG-FBTABLE-001 — Cột và lưới của Feedback table AI-01
- [ ] **TC-AI01BANG-FBTABLE-001-01** [happy] Header hiển thị đủ 7 cột đúng thứ tự
- [ ] **TC-AI01BANG-FBTABLE-001-02** [happy] Độ rộng cột khớp lưới 34 / 76 / 1fr / 64 / 76 / 46 / 60 px
- [ ] **TC-AI01BANG-FBTABLE-001-03** [happy] Khi đổi kích thước panel, chỉ cột Label co giãn
- [ ] **TC-AI01BANG-FBTABLE-001-04** [boundary] Bảng 0 bản ghi và 1 bản ghi vẫn hiển thị đủ 7 cột, độ rộng không đổi
- [ ] **TC-AI01BANG-FBTABLE-001-05** [authorization] Vai trò Người dùng (annotator) xem được bảng với đủ 7 cột
- [ ] **TC-AI01BANG-FBTABLE-001-06** [exception] Đổi kích thước panel liên tiếp: cột cố định không lệch

## REQ-AI01BANG-FBTABLE-002 — Cột # là số thứ tự trên frame + slice (khớp badge)
- [ ] **TC-AI01BANG-FBTABLE-002-01** [happy] Hai region cùng frame + slice: # 1 và 2 khớp badge trên ảnh
- [ ] **TC-AI01BANG-FBTABLE-002-02** [happy] Region đầu tiên trên frame + slice khác bắt đầu lại từ 1
- [ ] **TC-AI01BANG-FBTABLE-002-03** [happy] Ẩn region số 1: region còn lại không bị đánh số lại
- [ ] **TC-AI01BANG-FBTABLE-002-04** [happy] Hai hàng cùng # = 1 được phân biệt bằng cột Time và Slice
- [ ] **TC-AI01BANG-FBTABLE-002-07** [authorization] Annotator sửa region ở edit mode: # và badge không đổi
- [ ] **TC-AI01BANG-FBTABLE-002-08** [authorization] Sửa region không ở edit mode bị chặn: # và badge không đổi
- [ ] **TC-AI01BANG-FBTABLE-002-10** [exception] Region Auto do Sync AI Data thêm vào frame + slice đã có region Manual
- [ ] **TC-AI01BANG-FBTABLE-002-11** [exception] Đổi well rồi quay lại: badge và # khớp nhau, thứ tự số sau khi tải lại
- [ ] **TC-AI01BANG-FBTABLE-002-12** [happy] Xoá region giữa dãy số: badge và # của region còn lại khớp nhau

## REQ-AI01BANG-FBTABLE-003 — Cột Source (Auto / Manual)
- [ ] **TC-AI01BANG-FBTABLE-003-01** [happy] Bảng có region hỗn hợp: region AI hiển thị Auto, region người dùng hiển thị Manual
- [ ] **TC-AI01BANG-FBTABLE-003-02** [authorization] AI tạo region: hàng trong bảng có Source = Auto
- [ ] **TC-AI01BANG-FBTABLE-003-03** [authorization] Người dùng vẽ region mới: hàng trong bảng có Source = Manual
- [ ] **TC-AI01BANG-FBTABLE-003-04** [authorization] Người dùng không sửa được region Auto khi không ở edit mode, Source giữ Auto
- [ ] **TC-AI01BANG-FBTABLE-003-05** [negative] Giá trị Source ngoài Auto / Manual không được hiển thị
- [ ] **TC-AI01BANG-FBTABLE-003-06** [exception] Lưu region do người dùng vẽ thất bại: không ghi Source Auto
- [ ] **TC-AI01BANG-FBTABLE-003-07** [happy] Người dùng sửa hình region Auto: cột Source đổi từ Auto sang Manual

## REQ-AI01BANG-FBTABLE-004 — Cột Label: ô màu và tên PN
- [ ] **TC-AI01BANG-FBTABLE-004-01** [happy] Ô Label hiển thị ô màu và tên PN bằng màu chữ của nhãn (hàng Manual)
- [ ] **TC-AI01BANG-FBTABLE-004-02** [happy] Mọi hàng AI-01 (Auto và Manual) đều hiển thị swatch và PN cùng màu chữ
- [ ] **TC-AI01BANG-FBTABLE-004-03** [boundary] Swatch đo đúng 11 px ở 100% zoom
- [ ] **TC-AI01BANG-FBTABLE-004-04** [negative] Hàng AI-01 không hiển thị tên nhãn của module khác
- [ ] **TC-AI01BANG-FBTABLE-004-05** [authorization] Annotator chọn hàng PN thì ô Label không đổi
- [ ] **TC-AI01BANG-FBTABLE-004-06** [exception] Nhãn PN chưa có màu trong bảng màu

## REQ-AI01BANG-FBTABLE-005 — Cột Time hiển thị frame dạng HH:MM
- [ ] **TC-AI01BANG-FBTABLE-005-01** [happy] Region tạo ở frame 46:11 hiển thị Time 46:11
- [ ] **TC-AI01BANG-FBTABLE-005-02** [happy] Cột Time hiển thị bằng font monospace Consolas
- [ ] **TC-AI01BANG-FBTABLE-005-03** [happy] Hai region cùng frame khác slice hiển thị cùng Time
- [ ] **TC-AI01BANG-FBTABLE-005-04** [negative] Ô Time không nhận nhập liệu
- [ ] **TC-AI01BANG-FBTABLE-005-05** [boundary] Frame 00:00 hiển thị Time 00:00 (giá trị nhỏ nhất)
- [ ] **TC-AI01BANG-FBTABLE-005-06** [boundary] Frame 00:59 hiển thị Time 00:59 (phút lớn nhất)
- [ ] **TC-AI01BANG-FBTABLE-005-07** [boundary] Frame 99:59 hiển thị Time 99:59 (giờ 2 chữ số lớn nhất)
- [ ] **TC-AI01BANG-FBTABLE-005-08** [boundary] Frame từ 100 giờ: cách hiển thị Time chưa được spec nêu
- [ ] **TC-AI01BANG-FBTABLE-005-09** [boundary] Frame có chữ số 3 trong Time: cách hiển thị chưa được spec nêu
- [ ] **TC-AI01BANG-FBTABLE-005-10** [authorization] Annotator xem được cột Time trong bảng Feedback
- [ ] **TC-AI01BANG-FBTABLE-005-11** [authorization] Annotator không ở edit mode không sửa được region; Time không đổi
- [ ] **TC-AI01BANG-FBTABLE-005-12** [exception] Dish chưa đặt thời điểm thụ tinh: Time và thông báo khi lưu
- [ ] **TC-AI01BANG-FBTABLE-005-13** [exception] Frame trước thời điểm thụ tinh: báo lỗi khi lưu

## REQ-AI01BANG-FBTABLE-006 — Cột Slice dạng index/total
- [ ] **TC-AI01BANG-FBTABLE-006-01** [happy] Cột Slice hiển thị index/total cho region vẽ ở slice 51 trên 101 slice
- [ ] **TC-AI01BANG-FBTABLE-006-02** [happy] Nhiều region cùng frame ở các slice khác nhau hiển thị index/total riêng
- [ ] **TC-AI01BANG-FBTABLE-006-03** [boundary] Biên giá trị slice: slice đầu và slice cuối của tổng 101 slice
- [ ] **TC-AI01BANG-FBTABLE-006-04** [exception] Well chỉ có 1 slice: hiển thị index/total với total = 1
- [ ] **TC-AI01BANG-FBTABLE-006-05** [exception] Sau khi rời well rồi quay lại, cột Slice của region vẫn giữ 51/101
- [ ] **TC-AI01BANG-FBTABLE-006-06** [authorization] Annotator click hàng bảng: slider slice nhảy tới slice 51 và hiển thị 51/101
- [ ] **TC-AI01BANG-FBTABLE-006-07** [authorization] Annotator không ở edit mode không sửa được region: cột Slice vẫn 51/101

## REQ-AI01BANG-FBTABLE-007 — Cột Hide (mắt) và Remove (thùng rác)
- [ ] **TC-AI01BANG-FBTABLE-007-01** [happy] Mỗi hàng có biểu tượng mắt ở cột Hide và thùng rác ở cột Remove
- [ ] **TC-AI01BANG-FBTABLE-007-02** [happy] Bấm mắt: region biến mất khỏi ảnh, hàng còn, biểu tượng mờ
- [ ] **TC-AI01BANG-FBTABLE-007-03** [happy] Ẩn region duy nhất của frame: chấm timeline biến mất
- [ ] **TC-AI01BANG-FBTABLE-007-04** [happy] Bấm mắt lần thứ hai: region hiện lại
- [ ] **TC-AI01BANG-FBTABLE-007-05** [happy] Region đang ẩn vẫn có trong dữ liệu được upload
- [ ] **TC-AI01BANG-FBTABLE-007-06** [happy] Bấm thùng rác: hàng và region bị xoá, hàng khác còn nguyên
- [ ] **TC-AI01BANG-FBTABLE-007-07** [happy] Undo (Ctrl+Z) khôi phục hàng và region vừa bị xoá
- [ ] **TC-AI01BANG-FBTABLE-007-08** [happy] Sau khi xoá có thông báo kèm nút Undo
- [ ] **TC-AI01BANG-FBTABLE-007-09** [happy] Bấm mắt hàng khác không đổi hàng đang chọn
- [ ] **TC-AI01BANG-FBTABLE-007-10** [happy] Bấm thùng rác hàng khác không đổi hàng đang chọn
- [ ] **TC-AI01BANG-FBTABLE-007-11** [happy] Ẩn 1 trong 2 region của frame: chấm timeline vẫn còn
- [ ] **TC-AI01BANG-FBTABLE-007-12** [authorization] Người dùng (annotator) được phép ẩn và xoá region
- [ ] **TC-AI01BANG-FBTABLE-007-13** [negative] Bảng không có hàng: không có biểu tượng Hide/Remove nào
- [ ] **TC-AI01BANG-FBTABLE-007-14** [exception] Bấm thùng rác liên tiếp 2 lần nhanh trên cùng một hàng
- [ ] **TC-AI01BANG-FBTABLE-007-15** [exception] Bấm thùng rác khi region đang ở edit mode

## REQ-AI01BANG-FBTABLE-008 — Chuỗi tóm tắt cạnh tiêu đề bảng
- [ ] **TC-AI01BANG-FBTABLE-008-01** [happy] Hiển thị chuỗi tóm tắt đúng định dạng với bảng 2 Auto và 1 Manual
- [ ] **TC-AI01BANG-FBTABLE-008-02** [happy] Thêm region Manual cập nhật chuỗi tóm tắt
- [ ] **TC-AI01BANG-FBTABLE-008-03** [authorization] Annotator xoá region Auto bằng thùng rác, chuỗi tóm tắt giảm tương ứng
- [ ] **TC-AI01BANG-FBTABLE-008-04** [authorization] Annotator kéo vi phạm A-3/A-5 bị từ chối, chuỗi tóm tắt không đổi
- [ ] **TC-AI01BANG-FBTABLE-008-05** [boundary] Bảng chỉ có region Manual (m = n, a = 0) hiển thị Auto ×0
- [ ] **TC-AI01BANG-FBTABLE-008-06** [boundary] Bảng chỉ có region Auto (a = n, m = 0) hiển thị Manual ×0
- [ ] **TC-AI01BANG-FBTABLE-008-07** [boundary] Bảng rỗng hiển thị chuỗi tóm tắt với n = 0
- [ ] **TC-AI01BANG-FBTABLE-008-08** [boundary] Chuỗi tóm tắt khi chỉ có 1 region (dạng số ít)
- [ ] **TC-AI01BANG-FBTABLE-008-09** [exception] Hoàn tác (Undo) thao tác xoá khôi phục chuỗi tóm tắt
- [ ] **TC-AI01BANG-FBTABLE-008-10** [exception] Ẩn region bằng icon mắt: chuỗi tóm tắt có tính region ẩn hay không

## REQ-AI01BANG-FBTABLE-009 — Dòng gợi ý (footer) của bảng
- [ ] **TC-AI01BANG-FBTABLE-009-01** [happy] Footer hiển thị đúng văn bản gợi ý dưới bảng khi chọn AI-01
- [ ] **TC-AI01BANG-FBTABLE-009-02** [authorization] Annotator vẫn thấy footer đúng sau khi click hàng bảng để chọn
- [ ] **TC-AI01BANG-FBTABLE-009-03** [exception] Footer giữ nguyên văn bản khi bảng chuyển sang edit mode và thoát edit mode

## REQ-AI01BANG-FBTABLE-010 — Click và double-click hàng theo quy ước §3.6
- [ ] **TC-AI01BANG-FBTABLE-010-01** [happy] Click hàng ở frame/slice khác: slider frame, timeline và slice slider nhảy tới record
- [ ] **TC-AI01BANG-FBTABLE-010-02** [happy] Click hàng: region được làm nổi bật bằng viền 3 px và halo, region khác không đổi
- [ ] **TC-AI01BANG-FBTABLE-010-03** [happy] Chế độ composite (slice view tắt): click hàng chỉ đổi frame, slice giữ nguyên
- [ ] **TC-AI01BANG-FBTABLE-010-04** [happy] Double-click hàng: nhảy tới record, vào edit mode và hiện tay cầm đỉnh
- [ ] **TC-AI01BANG-FBTABLE-010-05** [happy] Esc thoát edit mode, không bắt đầu shape mới
- [ ] **TC-AI01BANG-FBTABLE-010-06** [happy] Click ra ngoài region khi edit mode: thoát edit mode, bỏ chọn, không bắt đầu shape
- [ ] **TC-AI01BANG-FBTABLE-010-07** [negative] Single click hàng không đưa record vào edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-08** [boundary] Click cách cạnh 7 px khi edit mode (ngoài ngưỡng 6 px): thoát edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-09** [boundary] Click cách cạnh đúng 6 px khi edit mode (trong ngưỡng): thêm đỉnh, vẫn edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-10** [boundary] Click hàng đúng frame và slice đang xem: chọn và làm nổi bật, không đổi frame/slice
- [ ] **TC-AI01BANG-FBTABLE-010-11** [authorization] Người dùng (annotator) được phép click hàng và double-click vào edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-12** [authorization] Sửa record không ở edit mode bị chặn
- [ ] **TC-AI01BANG-FBTABLE-010-13** [exception] Click hàng khi đang vẽ shape dở ở frame khác: shape dở được giữ và quay lại frame của nó
- [ ] **TC-AI01BANG-FBTABLE-010-14** [exception] Click hàng trong lúc đang kéo marker timeline: marker không nhảy theo hàng, drag thắng đến khi thả
- [ ] **TC-AI01BANG-FBTABLE-010-15** [exception] Đang edit mode của A, click đơn hàng B: B không vào edit mode
- [ ] **TC-AI01BANG-FBTABLE-010-16** [happy] Thứ tự hàng: frame tăng dần, hàng của frame sớm hơn đứng trên dù được vẽ sau
- [ ] **TC-AI01BANG-FBTABLE-010-17** [happy] Thứ tự hàng cùng frame: slice giảm dần, slice cao hơn đứng trên dù được vẽ sau
- [ ] **TC-AI01BANG-FBTABLE-010-18** [happy] Thứ tự hàng cùng frame và slice: theo thứ tự tạo, region tạo trước đứng trên
- [ ] **TC-AI01BANG-FBTABLE-010-19** [happy] Chọn khoảng bằng Shift+click: chọn liên tiếp 3 hàng, không nhảy frame
- [ ] **TC-AI01BANG-FBTABLE-010-20** [happy] Ctrl+click bỏ một hàng khỏi lựa chọn: hàng còn lại vẫn được chọn
- [ ] **TC-AI01BANG-FBTABLE-010-21** [happy] Ctrl+A trong bảng: chọn toàn bộ hàng
- [ ] **TC-AI01BANG-FBTABLE-010-22** [happy] Chuột phải trên hàng đang chọn: menu có Copy n regions và Delete n regions
- [ ] **TC-AI01BANG-FBTABLE-010-23** [happy] Xoá nhiều hàng đang chọn: không hỏi xác nhận, toast '3 regions removed' kèm Undo
- [ ] **TC-AI01BANG-FBTABLE-010-24** [happy] Ctrl+Z sau xoá nhiều hàng: một bước Undo khôi phục đủ 3 region
- [ ] **TC-AI01BANG-FBTABLE-010-25** [happy] Hàng của frame và slice đang xem: nền #D6E6FB và thanh 3 px #1976D2 bên trái
- [ ] **TC-AI01BANG-FBTABLE-010-26** [happy] Hàng cùng frame khác slice: nền #EEF4FC, không có thanh bên trái
- [ ] **TC-AI01BANG-FBTABLE-010-27** [happy] Rê chuột lên hàng: region hiện viền 3 px không halo, lựa chọn không đổi, không tạo bước Undo
- [ ] **TC-AI01BANG-FBTABLE-010-28** [happy] Rê chuột lên hàng của region đang ẩn: không hiện gì trên ảnh

## REQ-AI01BANG-FBTABLE-011 — Chế độ edit: thao tác trên region/đỉnh/cạnh/badge kể cả khi đang chọn công cụ vẽ
- [ ] **TC-AI01BANG-FBTABLE-011-01** [happy] Edit mode + Polygon: kéo đỉnh region, không bắt đầu shape mới
- [ ] **TC-AI01BANG-FBTABLE-011-02** [happy] Edit mode + Polygon: kéo cả region (vùng bên trong), region được sửa
- [ ] **TC-AI01BANG-FBTABLE-011-03** [happy] Edit mode + Polygon: kéo badge region, region được sửa
- [ ] **TC-AI01BANG-FBTABLE-011-04** [happy] Edit mode + Polygon: nhấn trên cạnh thêm một đỉnh
- [ ] **TC-AI01BANG-FBTABLE-011-05** [happy] Edit mode + Key Point: kéo đỉnh region, không thêm đỉnh hay shape mới
- [ ] **TC-AI01BANG-FBTABLE-011-06** [negative] Chưa ở edit mode: nhấn trên cạnh khi chọn công cụ vẽ không thêm đỉnh
- [ ] **TC-AI01BANG-FBTABLE-011-07** [authorization] Người dùng (annotator) kéo đỉnh region đang edit mode khi không chọn công cụ vẽ
- [ ] **TC-AI01BANG-FBTABLE-011-08** [authorization] Người dùng (annotator) không được kéo đỉnh region không ở edit mode
- [ ] **TC-AI01BANG-FBTABLE-011-09** [exception] Mất focus cửa sổ khi đang kéo đỉnh ở edit mode

## REQ-AI01BANG-FBTABLE-012 — Chuột phải vào đỉnh: Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-01** [happy] Chuột phải vào đỉnh ở edit mode hiện Delete vertex và xoá đỉnh
- [ ] **TC-AI01BANG-FBTABLE-012-02** [happy] Xoá đỉnh của region Auto chuyển Source sang Manual
- [ ] **TC-AI01BANG-FBTABLE-012-03** [boundary] Xoá đỉnh khi region chỉ còn 3 đỉnh (biên tối thiểu, chưa xác định)
- [ ] **TC-AI01BANG-FBTABLE-012-04** [authorization] Annotator không ở edit mode: chuột phải đỉnh không hiện Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-05** [negative] Chuột phải vào thân region (không trên đỉnh) ở edit mode không hiện Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-06** [negative] Mở menu Delete vertex rồi nhấn Esc: đỉnh không bị xoá
- [ ] **TC-AI01BANG-FBTABLE-012-07** [happy] Chuột phải đỉnh ở edit mode khi đang chọn công cụ vẽ vẫn hiện Delete vertex
- [ ] **TC-AI01BANG-FBTABLE-012-08** [exception] Đóng app ngay sau khi xoá đỉnh: thay đổi được ghi vào file feedback
- [ ] **TC-AI01BANG-FBTABLE-012-09** [exception] Lỗi ghi file feedback khi autosave sau khi xoá đỉnh
- [ ] **TC-AI01BANG-FBTABLE-012-10** [happy] Ctrl+Z sau khi xoá đỉnh khôi phục đỉnh

## REQ-AI01BANG-FBTABLE-013 — Kéo vi phạm A-3 / A-5: cảnh báo trực tiếp và từ chối khi thả
- [ ] **TC-AI01BANG-FBTABLE-013-01** [happy] Kéo đỉnh làm vi phạm A-5: hiện cảnh báo trực tiếp trong lúc kéo
- [ ] **TC-AI01BANG-FBTABLE-013-02** [happy] Kéo đỉnh làm vi phạm A-3: hiện cảnh báo trực tiếp trong lúc kéo
- [ ] **TC-AI01BANG-FBTABLE-013-03** [happy] Thả khi vi phạm A-5: region trở về hình dạng trước khi kéo
- [ ] **TC-AI01BANG-FBTABLE-013-04** [happy] Thả khi vi phạm A-3: region trở về hình dạng trước khi kéo
- [ ] **TC-AI01BANG-FBTABLE-013-05** [happy] Thả khi vi phạm A-5: hiện gợi ý ngắn
- [ ] **TC-AI01BANG-FBTABLE-013-06** [negative] Thả khi vi phạm ra ngoài ảnh: không kẹp (clamp) region vào vùng hợp lệ
- [ ] **TC-AI01BANG-FBTABLE-013-07** [negative] Kéo đỉnh không vi phạm: không hiện cảnh báo và thả được
- [ ] **TC-AI01BANG-FBTABLE-013-08** [negative] Thả khi vi phạm bị từ chối: nguồn Auto giữ nguyên
- [ ] **TC-AI01BANG-FBTABLE-013-09** [authorization] Người dùng (annotator) kéo vi phạm A-3 / A-5 ở edit mode: bị từ chối
- [ ] **TC-AI01BANG-FBTABLE-013-10** [authorization] Người dùng (annotator) kéo đỉnh hợp lệ ở edit mode: được phép và đỉnh di chuyển
- [ ] **TC-AI01BANG-FBTABLE-013-11** [exception] Mất focus cửa sổ giữa lúc kéo vi phạm rồi thả
- [ ] **TC-AI01BANG-FBTABLE-013-12** [exception] Kéo vi phạm liên tiếp hai lần: lần thứ hai bắt đầu từ hình đã khôi phục

## REQ-AI01BANG-FBTABLE-014 — Dữ liệu mẫu AI-01 của bảng
- [ ] **TC-AI01BANG-FBTABLE-014-01** [happy] Bảng hiển thị đúng 3 hàng mẫu với giá trị cột Source, Label, Time, Slice
- [ ] **TC-AI01BANG-FBTABLE-014-02** [boundary] Cột # của region đầu tiên trên slice 46/101 (Q-AI01BANG-005)
- [ ] **TC-AI01BANG-FBTABLE-014-03** [happy] Chuỗi tóm tắt cạnh tiêu đề bảng khớp dữ liệu mẫu
- [ ] **TC-AI01BANG-FBTABLE-014-04** [negative] Thiếu region Manual: bảng còn 2 hàng và chuỗi tóm tắt tương ứng
- [ ] **TC-AI01BANG-FBTABLE-014-05** [authorization] Annotator click hàng 3 để chọn và nhảy tới frame / slice của region
- [ ] **TC-AI01BANG-FBTABLE-014-06** [authorization] Annotator không sửa được region hàng 3 khi chưa ở edit mode
- [ ] **TC-AI01BANG-FBTABLE-014-07** [exception] Sang well khác rồi quay lại: bảng mẫu vẫn đúng 3 hàng
- [ ] **TC-AI01BANG-FBTABLE-014-08** [exception] Đổi sang AI-02 rồi quay lại AI-01: dữ liệu mẫu còn hiển thị
- [ ] **TC-AI01BANG-FBTABLE-014-09** [exception] File feedback của well bị hỏng khi mở well

## REQ-AI01BANG-FBTABLE-015 — Biến thể bảng cho module Region khác (AI-05, AI-06)
- [ ] **TC-AI01BANG-FBTABLE-015-01** [happy] AI-05: chuỗi tóm tắt dùng 'cells' với 2 Auto và 1 Manual
- [ ] **TC-AI01BANG-FBTABLE-015-02** [happy] AI-05: cột Label hiển thị 'Cell' cho mọi hàng
- [ ] **TC-AI01BANG-FBTABLE-015-03** [happy] AI-01 và AI-02: nhãn hiển thị 'PN' và 'microPN' đúng module
- [ ] **TC-AI01BANG-FBTABLE-015-04** [happy] AI-06 mẫu: bảng có 5 hàng đúng tên nhãn và thứ tự
- [ ] **TC-AI01BANG-FBTABLE-015-05** [happy] AI-06 mẫu: cột Source của ICM là Auto và của Fragment là Manual
- [ ] **TC-AI01BANG-FBTABLE-015-06** [happy] AI-06 mẫu: ô nhãn gồm swatch và chữ đậm có màu nhãn
- [ ] **TC-AI01BANG-FBTABLE-015-07** [negative] AI-05 không có cell nào: chuỗi tóm tắt chưa được spec xác định
- [ ] **TC-AI01BANG-FBTABLE-015-08** [authorization] Annotator bấm hàng AI-05 để chọn và nhảy frame
- [ ] **TC-AI01BANG-FBTABLE-015-09** [authorization] Annotator sửa region AI-05 khi không ở edit mode bị chặn
- [ ] **TC-AI01BANG-FBTABLE-015-10** [exception] Chuyển AI-05 sang AI-06 rồi quay lại: chuỗi tóm tắt và nhãn không lẫn
- [ ] **TC-AI01BANG-FBTABLE-015-11** [exception] Dữ liệu AI-06 không đọc được: hành vi hiển thị chưa được spec xác định

## REQ-AI01EVAL-REVIEW-001 — Hàng Frame review với một nút toggle khóa/mở frame hiện tại
- [ ] **TC-AI01EVAL-REVIEW-001-01** [happy] Bấm nút khi frame đang Open: khóa frame
- [ ] **TC-AI01EVAL-REVIEW-001-02** [happy] Bấm nút khi frame đang Locked: mở khóa frame
- [ ] **TC-AI01EVAL-REVIEW-001-03** [happy] Hàng Frame review đúng cấu trúc và kích thước nút
- [ ] **TC-AI01EVAL-REVIEW-001-04** [happy] Frame chưa khóa hiển thị nút Open kèm icon khóa mở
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
- [ ] **TC-AI01EVAL-REVIEW-001-15** [authorization] PC giữ khóa well (editor) bấm được nút Frame review
- [ ] **TC-AI01EVAL-REVIEW-001-16** [authorization] PC chỉ xem (view only) không đổi được khóa frame
- [ ] **TC-AI01EVAL-REVIEW-001-17** [exception] Bấm nút sau khi khóa đã bị PC khác take over
- [ ] **TC-AI01EVAL-REVIEW-001-18** [exception] Bấm nút khi không kiểm tra được khóa well (mất kết nối share)
- [ ] **TC-AI01EVAL-REVIEW-001-19** [exception] Double-click nhanh trên nút Frame review

## REQ-AI01EVAL-REVIEW-002 — Khóa/mở khóa frame là một bước undo
- [ ] **TC-AI01EVAL-REVIEW-002-01** [happy] Khóa frame tạo bước undo `Lock frame`
- [ ] **TC-AI01EVAL-REVIEW-002-02** [happy] Undo sau khi khóa đưa frame về `Open`
- [ ] **TC-AI01EVAL-REVIEW-002-03** [happy] Redo sau khi undo khóa frame khóa lại frame
- [ ] **TC-AI01EVAL-REVIEW-002-04** [happy] Mở khóa frame tạo bước undo `Unlock frame`
- [ ] **TC-AI01EVAL-REVIEW-002-05** [happy] Undo sau khi mở khóa đưa frame về `Locked`
- [ ] **TC-AI01EVAL-REVIEW-002-06** [happy] Mỗi lần bấm là một bước undo riêng, undo lần lượt về đúng trạng thái trước
- [ ] **TC-AI01EVAL-REVIEW-002-07** [authorization] PC giữ khóa well (editor) được khóa frame và undo bước khóa
- [ ] **TC-AI01EVAL-REVIEW-002-08** [authorization] PC chỉ xem (view only) không được bấm Frame review
- [ ] **TC-AI01EVAL-REVIEW-002-09** [authorization] PC chỉ xem (view only) không được undo bước khóa
- [ ] **TC-AI01EVAL-REVIEW-002-10** [exception] Thay đổi khóa frame chưa ghi bị bỏ khi PC khác chiếm khóa well
- [ ] **TC-AI01EVAL-REVIEW-002-11** [exception] Ghi file khóa frame lỗi: thay đổi giữ trong bộ nhớ và báo lỗi
- [ ] **TC-AI01EVAL-REVIEW-002-12** [exception] Bấm đúp nút Frame review tạo hai bước undo riêng

## REQ-AI01EVAL-REVIEW-003 — Ngữ nghĩa khóa frame: chỉ nút mới khóa, Sync AI Data không đổi frame đã khóa
- [ ] **TC-AI01EVAL-REVIEW-003-01** [happy] Sync AI Data trên frame Open: region Auto thay bằng kết quả AI mới, region Manual giữ nguyên; PC giữ khóa well (editor) được phép Sync
- [ ] **TC-AI01EVAL-REVIEW-003-02** [happy] Frame Locked: Sync AI Data không thay đổi bất kỳ region nào (Auto lẫn Manual)
- [ ] **TC-AI01EVAL-REVIEW-003-03** [happy] Bấm Frame review trên frame Open: frame chuyển sang Locked
- [ ] **TC-AI01EVAL-REVIEW-003-04** [happy] Bấm Frame review trên frame Locked: frame mở khóa, nút về Open
- [ ] **TC-AI01EVAL-REVIEW-003-05** [happy] Thêm region trên frame Open: nút Frame review vẫn Open
- [ ] **TC-AI01EVAL-REVIEW-003-06** [happy] Sửa region (kéo đỉnh, di chuyển, Move to) trên frame Open: nút Frame review vẫn Open
- [ ] **TC-AI01EVAL-REVIEW-003-07** [happy] Xóa region trên frame Open: nút Frame review vẫn Open
- [ ] **TC-AI01EVAL-REVIEW-003-08** [happy] AI-09: đặt grade, Move to và xóa group trên frame Open không khóa frame
- [ ] **TC-AI01EVAL-REVIEW-003-09** [happy] Hide region, mở / xem / chọn frame không làm frame chuyển sang Locked
- [ ] **TC-AI01EVAL-REVIEW-003-10** [happy] Frame Open, region Auto đã sửa: sau Sync region trở lại bản copy AI
- [ ] **TC-AI01EVAL-REVIEW-003-11** [happy] Frame Open, region Auto đã bị xóa: sau Sync region quay lại
- [ ] **TC-AI01EVAL-REVIEW-003-12** [happy] Bấm Sync AI Data: hộp xác nhận hiện với cảnh báo về frame Open bị ảnh hưởng
- [ ] **TC-AI01EVAL-REVIEW-003-13** [negative] Hộp xác nhận Sync khi không có frame Open nào bị ảnh hưởng
- [ ] **TC-AI01EVAL-REVIEW-003-14** [negative] Bấm hủy ở hộp xác nhận Sync: region Auto đã sửa trên frame Open không bị thay đổi
- [ ] **TC-AI01EVAL-REVIEW-003-15** [authorization] PC giữ khóa well (editor) bấm Frame review: được phép, frame chuyển sang Locked
- [ ] **TC-AI01EVAL-REVIEW-003-16** [authorization] PC chỉ xem (view only) bấm Frame review: bị chặn, trạng thái frame không đổi
- [ ] **TC-AI01EVAL-REVIEW-003-17** [authorization] PC chỉ xem (view only) bấm Sync AI Data: bị chặn, region Auto không được thay
- [ ] **TC-AI01EVAL-REVIEW-003-19** [exception] Frame Locked có region Auto đã bị xóa: Sync không làm region quay lại
- [ ] **TC-AI01EVAL-REVIEW-003-20** [exception] Mất khóa well khi đang bấm Frame review: thay đổi khóa frame chưa ghi bị bỏ, có thông báo
- [ ] **TC-AI01EVAL-REVIEW-003-21** [exception] Frame Open, kết quả AI không đổi, region Auto đã sửa: Sync không được thay region đã sửa (cần xác nhận)

## REQ-AI01EVAL-REVIEW-004 — Hàng Frame review chỉ hiện trên AI-01, AI-02, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-004-01** [happy] Hàng Frame review và dòng phân cách hiển thị trên AI-01, AI-02, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-004-02** [happy] Hàng Frame review và dòng phân cách ẩn trên AI-03, AI-04, AI-06, AI-07
- [ ] **TC-AI01EVAL-REVIEW-004-03** [negative] Chọn AI-08 hoặc AI-10: hiển thị hàng Frame review chưa được spec xác định
- [ ] **TC-AI01EVAL-REVIEW-004-04** [authorization] PC giữ khóa well (editor): hàng Frame review hiển thị và nút bấm được trên AI-01, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-004-05** [authorization] PC chỉ xem (view only): hàng Frame review vẫn hiển thị nhưng mờ, bấm nút bị chặn
- [ ] **TC-AI01EVAL-REVIEW-004-06** [exception] Đổi qua lại giữa module hiển thị và module ẩn: hàng Frame review không sót lại

## REQ-AI01EVAL-REVIEW-005 — Lưu trạng thái khóa frame vào file NN-aiXX-lock.json
- [ ] **TC-AI01EVAL-REVIEW-005-01** [happy] Khóa 1 frame (PC editor) tạo file lock đúng cấu trúc
- [ ] **TC-AI01EVAL-REVIEW-005-02** [happy] Mỗi dish + well + module có một file lock riêng
- [ ] **TC-AI01EVAL-REVIEW-005-03** [happy] aiModuleType đúng cho AI-02, AI-05, AI-09
- [ ] **TC-AI01EVAL-REVIEW-005-04** [happy] Khóa nhiều frame: locked_frames sắp xếp tăng dần
- [ ] **TC-AI01EVAL-REVIEW-005-05** [happy] Gỡ khóa frame cuối cùng: file được ghi với danh sách rỗng, không xóa file
- [ ] **TC-AI01EVAL-REVIEW-005-06** [happy] Mở well mà chưa đổi khóa không tạo hoặc ghi lại file lock
- [ ] **TC-AI01EVAL-REVIEW-005-07** [happy] Khóa rồi hoàn tác trước khi autosave: không ghi lại file
- [ ] **TC-AI01EVAL-REVIEW-005-08** [happy] Thay đổi khóa không làm đổi file fb
- [ ] **TC-AI01EVAL-REVIEW-005-09** [happy] File lock có .bak một thế hệ: ghi lần 3 thay .bak bằng nội dung lần 2
- [ ] **TC-AI01EVAL-REVIEW-005-10** [boundary] Time folder TL4 14 chữ số (biên trên) được ghi đúng
- [ ] **TC-AI01EVAL-REVIEW-005-11** [boundary] Time folder 6 chữ số (dưới biên TL3) được xử lý theo spec
- [ ] **TC-AI01EVAL-REVIEW-005-12** [boundary] Time folder 15 chữ số (trên biên TL4) được xử lý theo spec
- [ ] **TC-AI01EVAL-REVIEW-005-13** [boundary] Độ trễ autosave: chưa ghi trước ngưỡng, ghi sau ngưỡng
- [ ] **TC-AI01EVAL-REVIEW-005-14** [negative] AI-03, AI-04, AI-06, AI-07 không có hàng Frame review và không có file lock
- [ ] **TC-AI01EVAL-REVIEW-005-15** [negative] Thư mục annotation của dish không tồn tại khi khóa frame
- [ ] **TC-AI01EVAL-REVIEW-005-17** [authorization] PC chỉ xem (view only) không đổi được khóa frame và không ghi file lock
- [ ] **TC-AI01EVAL-REVIEW-005-18** [exception] Ghi file lock lỗi giữa chừng (mất share/đầy đĩa): file cũ giữ nguyên
- [ ] **TC-AI01EVAL-REVIEW-005-19** [exception] Lock well đã bị PC khác chiếm trước khi ghi: không ghi đè file
- [ ] **TC-AI01EVAL-REVIEW-005-20** [exception] Đổi well ngay sau khi khóa: ghi file lock trước khi chuyển well
- [ ] **TC-AI01EVAL-REVIEW-005-21** [happy] Vòng đời lưu-đọc: khóa 2 frame, thoát app, mở lại thì vẫn Locked và Sync AI Data không đổi
- [ ] **TC-AI01EVAL-REVIEW-005-22** [happy] Vòng đời lưu-đọc TL4: time folder 14 chữ số vẫn Locked sau khi mở lại dish
- [ ] **TC-AI01EVAL-REVIEW-005-23** [exception] Khóa rồi đổi dish trong độ trễ autosave: khóa được ghi trước khi chuyển dish
- [ ] **TC-AI01EVAL-REVIEW-005-24** [exception] Khóa rồi thoát app trong độ trễ autosave: khóa được ghi trước khi thoát

## REQ-AI01EVAL-REVIEW-006 — Đọc file khóa frame khi mở well và xử lý file lỗi
- [ ] **TC-AI01EVAL-REVIEW-006-01** [happy] Mở well có file lock hợp lệ: frame trong locked_frames hiển thị Locked
- [ ] **TC-AI01EVAL-REVIEW-006-02** [happy] Mở well có cả file lock và file fb: khóa lấy từ file lock, region Manual trong fb không khóa frame
- [ ] **TC-AI01EVAL-REVIEW-006-03** [happy] Khóa trong session thắng khóa đọc từ file khi mở lại well đã có dữ liệu session trong cùng phiên
- [ ] **TC-AI01EVAL-REVIEW-006-04** [negative] Mở well không có file lock, có region Manual trong fb: không frame nào Locked
- [ ] **TC-AI01EVAL-REVIEW-006-05** [negative] File lock có time folder không thuộc well: folder đó bị bỏ qua, folder hợp lệ vẫn được áp dụng
- [ ] **TC-AI01EVAL-REVIEW-006-06** [exception] File lock hỏng (JSON sai cú pháp): toast đúng văn bản hiện một lần, mọi frame Open
- [ ] **TC-AI01EVAL-REVIEW-006-07** [exception] Sau khi file lock hỏng bị bỏ qua, đổi khóa trong session không ghi đè file lỗi
- [ ] **TC-AI01EVAL-REVIEW-006-08** [exception] File lock không đọc được do lỗi truy cập (mất kết nối share / không có quyền đọc): toast và mọi frame Open
- [ ] **TC-AI01EVAL-REVIEW-006-09** [negative] File lock đúng cú pháp JSON nhưng locked_frames sai kiểu: không frame nào Locked [CẦN XÁC NHẬN] về toast
- [ ] **TC-AI01EVAL-REVIEW-006-10** [authorization] Vai trò editor (PC giữ khóa well) mở well có file lock: thấy khóa từ file và bấm mở khóa frame được phép
- [ ] **TC-AI01EVAL-REVIEW-006-11** [authorization] Vai trò view only mở well có file lock: thấy khóa đúng như editor nhưng bị chặn đổi Frame review
- [ ] **TC-AI01EVAL-REVIEW-006-12** [negative] Well không có time folder hợp lệ nào trong locked_frames: không có frame nào Locked
- [ ] **TC-AI01EVAL-REVIEW-006-13** [exception] Mở well có file lock hợp lệ nhưng file fb cắt cụt: trạng thái khóa sau khi well hiển thị [CẦN XÁC NHẬN]
- [ ] **TC-AI01EVAL-REVIEW-006-14** [happy] Mở well có file lock của AI-05: frame trong locked_frames hiển thị Locked ở module AI-05
- [ ] **TC-AI01EVAL-REVIEW-006-15** [negative] Mở well có file lock của AI-02 nhưng không có file lock AI-01: mọi frame AI-01 Open
- [ ] **TC-AI01EVAL-REVIEW-006-16** [happy] Chiếm lại well sau khi file lock bị sửa ngoài app: well đọc lại từ file (Reload on take) [CẦN XÁC NHẬN] ưu tiên khóa session

## REQ-AI01EVAL-EVAL-001 — Panel Evaluation: vị trí, khung chứa và phạm vi module
- [ ] **TC-AI01EVAL-EVAL-001-01** [happy] Panel Evaluation nằm giữa Feedback table và nút Upload ở AI-01 và AI-02
- [ ] **TC-AI01EVAL-EVAL-001-03** [happy] Khung Evaluation: bo góc, nền #f0f0f0, tiêu đề Evaluation căn giữa đậm
- [ ] **TC-AI01EVAL-EVAL-001-04** [happy] Panel Evaluation cuộn cùng nội dung trang
- [ ] **TC-AI01EVAL-EVAL-001-05** [happy] Panel Evaluation không có Blastocyst score, Analysis, Treatment
- [ ] **TC-AI01EVAL-EVAL-001-06** [boundary] Kích thước bo góc (≈ 8 px) và tiêu đề (≈ 21 px) không có dung sai
- [ ] **TC-AI01EVAL-EVAL-001-07** [boundary] Ranh giới module: AI-02 có panel, AI-03 / AI-07 / AI-09 không có
- [ ] **TC-AI01EVAL-EVAL-001-08** [negative] Chuyển từ AI-01 sang module ngoài phạm vi thì panel biến mất và hiện lại khi quay về
- [ ] **TC-AI01EVAL-EVAL-001-09** [boundary] Trạng thái panel ở AI-08 và AI-10 (ngoài danh sách module của AC-3)
- [ ] **TC-AI01EVAL-EVAL-001-10** [authorization] PC giữ khóa well (editor) thấy panel Evaluation đúng vị trí và khung
- [ ] **TC-AI01EVAL-EVAL-001-11** [authorization] PC chỉ xem (view only) vẫn thấy panel đúng vị trí, khối Evaluation bị làm mờ
- [ ] **TC-AI01EVAL-EVAL-001-12** [authorization] PC chỉ xem bị chặn khi đặt giá trị Evaluation
- [ ] **TC-AI01EVAL-EVAL-001-13** [exception] Thu nhỏ cửa sổ: panel không đè lên Feedback table hay nút Upload
- [ ] **TC-AI01EVAL-EVAL-001-14** [exception] Đổi module rồi quay lại khi trang đang cuộn: panel vẫn đúng vị trí

## REQ-AI01EVAL-EVAL-002 — Bố cục một hàng: card AI value, card Annotator, dropdown Set
- [ ] **TC-AI01EVAL-EVAL-002-01** [happy] AI-01: ba phần tử trên một hàng, đúng thứ tự trái → phải
- [ ] **TC-AI01EVAL-EVAL-002-02** [happy] AI-01: card AI value hiển thị số PN và tên `PN`
- [ ] **TC-AI01EVAL-EVAL-002-03** [happy] AI-01: card annotator mặc định `None`
- [ ] **TC-AI01EVAL-EVAL-002-04** [happy] AI-01: label `Set PN` và dropdown có đúng 6 lựa chọn
- [ ] **TC-AI01EVAL-EVAL-002-05** [happy] AI-02: card AI value hiển thị True/False và tên `Micro PN`
- [ ] **TC-AI01EVAL-EVAL-002-06** [happy] AI-02: card annotator mặc định `None`
- [ ] **TC-AI01EVAL-EVAL-002-07** [happy] AI-02: label `Set Micro PN` và dropdown có đúng 3 lựa chọn
- [ ] **TC-AI01EVAL-EVAL-002-08** [happy] Caption `AI Predicted` nằm dưới card AI, caption `Annotator` nằm dưới card annotator
- [ ] **TC-AI01EVAL-EVAL-002-09** [happy] Hint `Only if AI is wrong` hiển thị dưới dropdown
- [ ] **TC-AI01EVAL-EVAL-002-10** [happy] Click vào card AI hoặc card annotator không làm thay đổi gì
- [ ] **TC-AI01EVAL-EVAL-002-11** [negative] AI-02: dropdown `Set Micro PN` không chứa lựa chọn của PN
- [ ] **TC-AI01EVAL-EVAL-002-12** [negative] Card AI value là read-only: double-click và kéo không sửa được giá trị
- [ ] **TC-AI01EVAL-EVAL-002-13** [boundary] Biên lựa chọn PN: `0` (nhỏ nhất) và `4+` (lớn nhất) được chấp nhận, không có `5`
- [ ] **TC-AI01EVAL-EVAL-002-14** [authorization] Annotator có quyền sửa well: chọn giá trị trong dropdown thì card annotator hiển thị giá trị đó
- [ ] **TC-AI01EVAL-EVAL-002-15** [authorization] PC chỉ xem (view only): chọn giá trị trong dropdown bị chặn, hiện thông báo view only
- [ ] **TC-AI01EVAL-EVAL-002-16** [authorization] PC chỉ xem (view only): panel vẫn hiển thị giá trị AI và annotator, các điều khiển Evaluation bị làm mờ
- [ ] **TC-AI01EVAL-EVAL-002-17** [exception] Well chưa có dữ liệu AI: card AI hiển thị `None`
- [ ] **TC-AI01EVAL-EVAL-002-18** [exception] Click lặp lại nhiều lần trên card không tạo thay đổi

## REQ-AI01EVAL-EVAL-003 — Kiểu hiển thị card và giá trị
- [ ] **TC-AI01EVAL-EVAL-003-01** [happy] Card AI và card Annotator có nền trắng, bo góc 8 px, đổ bóng nhẹ
- [ ] **TC-AI01EVAL-EVAL-003-02** [happy] Giá trị căn giữa card; tên PN / Micro PN đậm ở dưới card
- [ ] **TC-AI01EVAL-EVAL-003-03** [happy] Giá trị PN của AI-01 đậm, màu #2E9E4F, gạch chân, cỡ khoảng 26 px
- [ ] **TC-AI01EVAL-EVAL-003-04** [happy] Card AI-02: True màu #2E9E4F, False màu #C62828, đậm khoảng 19 px
- [ ] **TC-AI01EVAL-EVAL-003-05** [happy] Card Annotator AI-02: giá trị True / False hiển thị đúng màu
- [ ] **TC-AI01EVAL-EVAL-003-06** [happy] Khi AI-01 không có giá trị, card hiển thị 'None' màu #888, cỡ khoảng 16 px
- [ ] **TC-AI01EVAL-EVAL-003-07** [happy] Đặt annotator = 4+ (AI-01): card Annotator hiển thị '4+'
- [ ] **TC-AI01EVAL-EVAL-003-08** [boundary] Ngưỡng PN trên card Annotator: giá trị 3 hiển thị '3', giá trị 4 hiển thị '4+'
- [ ] **TC-AI01EVAL-EVAL-003-09** [negative] AI-02 không có giá trị: card hiển thị 'None', không hiển thị 'False'
- [ ] **TC-AI01EVAL-EVAL-003-10** [boundary] Giá trị PN 0 trên card Annotator hiển thị '0', không hiển thị 'None'
- [ ] **TC-AI01EVAL-EVAL-003-11** [boundary] Kích thước card khoảng 100 x 90 px: đo thực tế và xác nhận dung sai
- [ ] **TC-AI01EVAL-EVAL-003-12** [boundary] AI value = 4 trên card AI: hiển thị '4' hay '4+'
- [ ] **TC-AI01EVAL-EVAL-003-13** [authorization] PC chỉ xem (view only) không đổi được card Annotator khi đặt giá trị Evaluation
- [ ] **TC-AI01EVAL-EVAL-003-14** [authorization] PC chỉ xem thấy card Annotator '4+' do PC giữ khóa đã đặt
- [ ] **TC-AI01EVAL-EVAL-003-15** [exception] Không kiểm tra được khóa well: đặt 4+ bị từ chối, card không đổi
- [ ] **TC-AI01EVAL-EVAL-003-16** [exception] Mất khóa well sau khi đặt 4+ (chưa ghi): card và thông báo

## REQ-AI01EVAL-EVAL-004 — Hành vi dropdown Set: đặt/xóa giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-01** [happy] Trạng thái ban đầu của dropdown Set PN và card Annotator
- [ ] **TC-AI01EVAL-EVAL-004-02** [happy] Chọn từng giá trị PN 0, 1, 2, 3, 4+ hiển thị lên card Annotator và dropdown
- [ ] **TC-AI01EVAL-EVAL-004-03** [happy] Chọn True và False của AI-02 hiển thị lên card Annotator và dropdown
- [ ] **TC-AI01EVAL-EVAL-004-04** [happy] Chọn None sau khi đã có giá trị đưa card Annotator và dropdown về trạng thái ban đầu
- [ ] **TC-AI01EVAL-EVAL-004-05** [happy] Chọn giá trị trùng giá trị AI được chấp nhận và hiển thị lên card Annotator
- [ ] **TC-AI01EVAL-EVAL-004-06** [boundary] Giá trị 0 là giá trị đã đặt, khác None và khác Select value...
- [ ] **TC-AI01EVAL-EVAL-004-07** [negative] Module ngoài AI-01 và AI-02 không hiển thị dropdown Set và card Annotator
- [ ] **TC-AI01EVAL-EVAL-004-08** [authorization] Annotator giữ khóa well (editor) được đặt giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-09** [authorization] PC chỉ xem (view only) không đặt được giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-12** [authorization] Take over khi khóa đang giữ: hộp xác nhận mặc định No, bấm No thì khóa giữ nguyên
- [ ] **TC-AI01EVAL-EVAL-004-13** [authorization] Retry khi khóa trống: PC lấy được khóa và đặt được giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-004-14** [authorization] Retry khi khóa vẫn đang giữ: PC vẫn view only và không đổi trạng thái khóa
- [ ] **TC-AI01EVAL-EVAL-004-15** [exception] Khóa không refresh quá 5 phút: banner expired và Take over không ghi chữ active
- [ ] **TC-AI01EVAL-EVAL-004-16** [exception] Không thao tác 10 phút: khóa được nhả và banner báo released after 10 min
- [ ] **TC-AI01EVAL-EVAL-004-17** [exception] Nhấn chuột đầu tiên sau idle: lấy lại khóa, file đổi thì well được đọc lại và lần nhấn không được dùng
- [ ] **TC-AI01EVAL-EVAL-004-18** [exception] PC chỉ xem tự lấy khóa khi holder nhả, trong tối đa 30 s, và đặt được giá trị
- [ ] **TC-AI01EVAL-EVAL-004-19** [exception] Rời tab Feedback (chuyển sang tab Image) nhả khóa well để PC khác lấy được

## REQ-AI01EVAL-EVAL-005 — Viền cam khi giá trị annotator khác giá trị AI (Corrected)
- [ ] **TC-AI01EVAL-EVAL-005-01** [happy] Viền cam khi annotator đặt 3 trong khi AI-01 = 2
- [ ] **TC-AI01EVAL-EVAL-005-02** [happy] Không viền cam khi annotator chọn đúng giá trị AI-01 = 2
- [ ] **TC-AI01EVAL-EVAL-005-03** [happy] Viền cam biến mất khi chọn None sau khi đã có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-04** [happy] Viền cam khi AI-02 AI = True và annotator chọn False
- [ ] **TC-AI01EVAL-EVAL-005-05** [happy] Không viền cam khi AI-02 AI = True và annotator chọn True
- [ ] **TC-AI01EVAL-EVAL-005-07** [negative] Không có khung Evaluation và viền cam ở module ngoài AI-01/AI-02
- [ ] **TC-AI01EVAL-EVAL-005-08** [boundary] Biên dưới của nhóm 4+: AI = 3, annotator 4+ có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-09** [boundary] Biên 4+: AI = 4, annotator 4+ không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-10** [boundary] Biên trên của nhóm 4+: AI = 5, annotator 4+ không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-11** [boundary] Biên dưới của giá trị: AI = 0, annotator 0 không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-12** [boundary] Viền cam khi AI-01 chưa có giá trị (None) và annotator đặt 0
- [ ] **TC-AI01EVAL-EVAL-005-13** [boundary] AI-02 chưa có giá trị (None), annotator đặt True có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-14** [authorization] PC giữ khóa well được đặt giá trị annotator khác AI và thấy viền cam
- [ ] **TC-AI01EVAL-EVAL-005-15** [authorization] PC chỉ xem bị chặn khi đặt giá trị annotator, không có viền cam
- [ ] **TC-AI01EVAL-EVAL-005-16** [exception] Mất khóa well giữa chừng: thay đổi chưa ghi bị bỏ, không còn viền cam
- [ ] **TC-AI01EVAL-EVAL-005-17** [exception] Ghi file lỗi: giá trị annotator vẫn giữ và viền cam vẫn hiển thị
- [ ] **TC-AI01EVAL-EVAL-005-18** [exception] Undo rồi Redo giá trị annotator: viền cam theo trạng thái giá trị
- [ ] **TC-AI01EVAL-EVAL-005-19** [exception] Mở lại well: viền cam hiển thị lại theo giá trị annotator đọc từ file
- [ ] **TC-AI01EVAL-EVAL-005-20** [exception] Sync AI Data đổi AI value: viền cam tính lại theo AI value mới

## REQ-AI01EVAL-EVAL-006 — Giá trị AI chỉ đọc và nguồn của giá trị AI
- [ ] **TC-AI01EVAL-EVAL-006-01** [happy] Trạng thái ban đầu: card AI hiển thị 'None' khi well chưa Sync và chưa có file
- [ ] **TC-AI01EVAL-EVAL-006-02** [happy] Sync AI Data nạp number_of_pns = 3: card AI-01 hiển thị 3
- [ ] **TC-AI01EVAL-EVAL-006-03** [happy] Sync AI Data nạp has_micro_pn = true: card AI-02 hiển thị 'True'
- [ ] **TC-AI01EVAL-EVAL-006-04** [happy] Sync AI Data nạp has_micro_pn = false: card AI-02 hiển thị 'False'
- [ ] **TC-AI01EVAL-EVAL-006-05** [happy] Đặt và xóa giá trị annotator nhiều lần: card AI-01 giữ nguyên
- [ ] **TC-AI01EVAL-EVAL-006-06** [happy] Mở lại well có file AI-01 chứa number_of_pns_ai_predicted: card AI lấy giá trị đó
- [ ] **TC-AI01EVAL-EVAL-006-07** [happy] Mở lại well có file AI-02 chứa has_micro_pn_ai_predicted: card AI hiển thị 'True'
- [ ] **TC-AI01EVAL-EVAL-006-08** [happy] Giá trị annotator của well 01 không ảnh hưởng well 02 hay module AI-02
- [ ] **TC-AI01EVAL-EVAL-006-09** [happy] Giá trị annotator được lưu theo dish: cùng well 01 nhưng khác dish thì không dùng chung
- [ ] **TC-AI01EVAL-EVAL-006-10** [negative] Sync AI Data khi thiếu file 05-ai01.json: card AI là 'None', không dùng giá trị mẫu
- [ ] **TC-AI01EVAL-EVAL-006-11** [negative] Đặt giá trị annotator khi AI chưa có: card AI vẫn 'None', không nhận giá trị annotator
- [ ] **TC-AI01EVAL-EVAL-006-12** [negative] Mở lại well có file với number_of_pns_ai_predicted = null: card AI hiển thị 'None'
- [ ] **TC-AI01EVAL-EVAL-006-13** [boundary] Giá trị AI-01 = 0 khác với chưa có giá trị: card hiển thị '0', không hiển thị 'None'
- [ ] **TC-AI01EVAL-EVAL-006-14** [boundary] Ngưỡng PN 3 / 4: card AI hiển thị 3, còn giá trị 4 chưa rõ '4' hay '4+'
- [ ] **TC-AI01EVAL-EVAL-006-15** [boundary] Micro PN: chưa có giá trị (None) khác với giá trị False
- [ ] **TC-AI01EVAL-EVAL-006-16** [authorization] Vai trò editor (PC giữ khóa well) đặt giá trị annotator: được phép, card AI không đổi
- [ ] **TC-AI01EVAL-EVAL-006-17** [authorization] Vai trò editor thực hiện Sync AI Data: được phép, card AI nhận giá trị mới
- [ ] **TC-AI01EVAL-EVAL-006-18** [authorization] Vai trò view only đặt giá trị Evaluation: bị chặn, card annotator và card AI không đổi
- [ ] **TC-AI01EVAL-EVAL-006-19** [authorization] Vai trò view only thực hiện Sync AI Data: bị chặn, card AI giữ giá trị cũ
- [ ] **TC-AI01EVAL-EVAL-006-20** [authorization] Vai trò view only điều hướng sang well có file: card AI hiển thị giá trị ai_predicted
- [ ] **TC-AI01EVAL-EVAL-006-21** [exception] File feedback AI-01 bị hỏng khi mở well: card AI hiển thị 'None', không dùng giá trị mẫu
- [ ] **TC-AI01EVAL-EVAL-006-22** [exception] Lỗi ghi file khi đặt giá trị annotator: thông báo lỗi, card AI không đổi, giá trị giữ trong phiên
- [ ] **TC-AI01EVAL-EVAL-006-23** [exception] Khóa well bị PC khác chiếm: thay đổi annotator chưa ghi bị bỏ, card AI không bị ghi đè

## REQ-AI01EVAL-EVAL-007 — Mỗi thay đổi giá trị Evaluation là một bước undo
- [ ] **TC-AI01EVAL-EVAL-007-01** [happy] Đặt giá trị 3 rồi Undo đưa card 2 và dropdown về trạng thái trước
- [ ] **TC-AI01EVAL-EVAL-007-02** [happy] Sau Undo, Redo đưa card 2 và dropdown trở lại giá trị 3
- [ ] **TC-AI01EVAL-EVAL-007-03** [happy] Mỗi lần đổi giá trị là một bước undo riêng
- [ ] **TC-AI01EVAL-EVAL-007-04** [negative] Chọn lại đúng giá trị hiện tại không thêm bước undo
- [ ] **TC-AI01EVAL-EVAL-007-05** [happy] Đổi giá trị annotator không hiện toast
- [ ] **TC-AI01EVAL-EVAL-007-06** [happy] Tên bước undo của AI-01 là 'Set PN'
- [ ] **TC-AI01EVAL-EVAL-007-07** [happy] Tên bước undo của AI-02 là 'Set Micro PN'
- [ ] **TC-AI01EVAL-EVAL-007-08** [happy] AI-02: Undo rồi Redo cập nhật card và dropdown
- [ ] **TC-AI01EVAL-EVAL-007-09** [happy] Undo ở well này không hoàn tác thay đổi ở well khác
- [ ] **TC-AI01EVAL-EVAL-007-10** [authorization] Annotator đang giữ khóa well được đặt giá trị và có đúng một bước undo
- [ ] **TC-AI01EVAL-EVAL-007-11** [authorization] View only: đặt giá trị bị chặn và không tạo bước undo
- [ ] **TC-AI01EVAL-EVAL-007-12** [authorization] View only: Undo / Redo bị chặn, card và dropdown không đổi
- [ ] **TC-AI01EVAL-EVAL-007-13** [exception] Well được đọc lại khi take over thì xóa lịch sử undo
- [ ] **TC-AI01EVAL-EVAL-007-14** [exception] Chọn liên tiếp nhanh tạo đúng một bước undo cho mỗi thay đổi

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
- [ ] **TC-AI01EVAL-EVAL-008-10** [negative] Cả AI và annotator đều chưa có: number_of_pns trong file là null
- [ ] **TC-AI01EVAL-EVAL-008-11** [exception] Upload thất bại do mất kết nối AstecImageTransfer: giá trị cuối trong file local không bị mất
- [ ] **TC-AI01EVAL-EVAL-008-13** [authorization] PC chỉ xem (view only) chọn giá trị annotator bị chặn, file giữ giá trị cuối cũ
- [ ] **TC-AI01EVAL-EVAL-008-14** [authorization] PC chỉ xem (view only) bấm Upload Annotation Data: quyền chưa được spec quy định
- [ ] **TC-AI01EVAL-EVAL-008-15** [exception] Annotator vừa đặt 3 rồi bấm Upload trước khi autosave kết thúc: upload flush ghi trước, feedback/ gửi đi chứa number_of_pns = 3

## REQ-AI01EVAL-EVAL-009 — Lưu hai giá trị thô (ai_predicted, annotator) và giá trị cuối cho từng embryo
- [ ] **TC-AI01EVAL-EVAL-009-01** [happy] AI-01: annotator = 3 khác AI = 2 thì file ghi number_of_pns = 3, number_of_pns_ai_predicted = 2, number_of_pns_annotator = 3
- [ ] **TC-AI01EVAL-EVAL-009-02** [happy] AI-01: annotator chưa đặt thì number_of_pns = giá trị AI (2) và number_of_pns_annotator = null
- [ ] **TC-AI01EVAL-EVAL-009-03** [happy] AI-02: annotator = False khác AI = True thì file ghi has_micro_pn = false, has_micro_pn_ai_predicted = true, has_micro_pn_annotator = false
- [ ] **TC-AI01EVAL-EVAL-009-04** [happy] AI-02: annotator chưa đặt (null) thì has_micro_pn = giá trị AI (true) và has_micro_pn_annotator = null
- [ ] **TC-AI01EVAL-EVAL-009-05** [happy] Đặt, đổi, xóa annotator nhiều lần không ghi đè number_of_pns_ai_predicted
- [ ] **TC-AI01EVAL-EVAL-009-06** [happy] Reload AI-01: card AI lấy number_of_pns_ai_predicted, card Annotator lấy number_of_pns_annotator
- [ ] **TC-AI01EVAL-EVAL-009-07** [happy] Reload AI-02: card AI lấy has_micro_pn_ai_predicted, card Annotator lấy has_micro_pn_annotator
- [ ] **TC-AI01EVAL-EVAL-009-08** [happy] Thứ tự key trong file: number_of_pns, rồi number_of_pns_ai_predicted, rồi number_of_pns_annotator; tương tự cho has_micro_pn
- [ ] **TC-AI01EVAL-EVAL-009-09** [negative] AI-01: cả AI và annotator chưa có thì number_of_pns = null, file vẫn được ghi và log có warning
- [ ] **TC-AI01EVAL-EVAL-009-10** [negative] AI-02: cả AI và annotator chưa có thì has_micro_pn = null (các key *_ai_predicted, *_annotator null), file vẫn được ghi
- [ ] **TC-AI01EVAL-EVAL-009-11** [negative] Reload AI-01: file không có number_of_pns_ai_predicted thì card AI hiển thị None (không lấy từ number_of_pns_annotator)
- [ ] **TC-AI01EVAL-EVAL-009-12** [negative] Reload AI-02: has_micro_pn_annotator sai kiểu (chuỗi 'yes') thì file không được load và hiện thông báo lỗi
- [ ] **TC-AI01EVAL-EVAL-009-13** [boundary] Annotator = 0 (giá trị thấp nhất) được ghi là 0, không bị coi là null
- [ ] **TC-AI01EVAL-EVAL-009-14** [boundary] AI = 0 và annotator chưa đặt thì number_of_pns = 0 (không phải null) và number_of_pns_ai_predicted = 0
- [ ] **TC-AI01EVAL-EVAL-009-15** [boundary] Annotator = 4+ (giá trị cao nhất) được ghi là 4 trong cả number_of_pns và number_of_pns_annotator
- [ ] **TC-AI01EVAL-EVAL-009-16** [authorization] Editor PC (giữ khóa well) đặt annotator được phép, giá trị được ghi vào file
- [ ] **TC-AI01EVAL-EVAL-009-17** [authorization] View-only PC không đặt được annotator: dropdown bị làm mờ, thao tác bị từ chối kèm thông báo, file không đổi
- [ ] **TC-AI01EVAL-EVAL-009-18** [exception] Ghi file thất bại (thư mục chỉ đọc) khi đặt annotator: thông báo 'Not saved', file cũ giữ nguyên, thử lại sau
- [ ] **TC-AI01EVAL-EVAL-009-19** [exception] Lock well bị PC khác chiếm trước khi ghi: thay đổi annotator không được ghi và hiện thông báo 'Lock lost'
- [ ] **TC-AI01EVAL-EVAL-009-20** [exception] Reload file feedback không đọc được (JSON lỗi): không load, không ghi đè file khi đổi annotator
- [ ] **TC-AI01EVAL-EVAL-009-21** [happy] Reload AI-01 file không có number_of_pns_annotator: card Annotator lấy number_of_pns, card AI lấy number_of_pns_ai_predicted
- [ ] **TC-AI01EVAL-EVAL-009-22** [happy] Reload AI-02 file không có has_micro_pn_annotator: card Annotator lấy has_micro_pn (False), card AI lấy has_micro_pn_ai_predicted (True)
- [ ] **TC-AI01EVAL-EVAL-009-23** [happy] Đặt annotator rồi đổi well ngay (trong 1 s): giá trị vẫn được ghi vào file (flush khi đổi well)
- [ ] **TC-AI01EVAL-EVAL-009-24** [exception] Ghi thất bại rồi đổi well: well chưa ghi được giữ khóa, PC khác thấy well đang bị chỉnh sửa (view only) cho đến khi ghi xong

## REQ-AI01EVAL-FBFILE-001 — Trường nội dung file feedback AI-01/AI-02/AI-05
- [ ] **TC-AI01EVAL-FBFILE-001-01** [happy] AI-01 ghi aiModuleType = AI_01
- [ ] **TC-AI01EVAL-FBFILE-001-02** [happy] AI-02 ghi aiModuleType = AI_02
- [ ] **TC-AI01EVAL-FBFILE-001-03** [happy] AI-05 ghi aiModuleType = AI_05
- [ ] **TC-AI01EVAL-FBFILE-001-04** [happy] updatedAt là 14 chữ số YYYYMMDDhhmmss theo giờ local lúc ghi
- [ ] **TC-AI01EVAL-FBFILE-001-05** [boundary] updatedAt ở biên 00:00:00 và 23:59:59 vẫn đủ 14 chữ số
- [ ] **TC-AI01EVAL-FBFILE-001-06** [happy] image_size của dish TL4 là kích thước gốc 2048 x 2048
- [ ] **TC-AI01EVAL-FBFILE-001-07** [happy] image_size của dish TL3 là kích thước gốc 964 x 1288
- [ ] **TC-AI01EVAL-FBFILE-001-08** [negative] Region có display size khác nhau: không ghi file, báo Not saved
- [ ] **TC-AI01EVAL-FBFILE-001-09** [negative] Chưa biết kích thước ảnh: file không được ghi
- [ ] **TC-AI01EVAL-FBFILE-001-10** [happy] Mỗi entry annotations[] có time, shot_time và type = polygonlabels
- [ ] **TC-AI01EVAL-FBFILE-001-11** [happy] AI-01 ghi polygonlabels = ["PN"]
- [ ] **TC-AI01EVAL-FBFILE-001-12** [happy] AI-02 ghi nhãn microPN thành polygonlabels = ["MicroPN"]
- [ ] **TC-AI01EVAL-FBFILE-001-13** [happy] AI-05 ghi polygonlabels = ["Cell"]
- [ ] **TC-AI01EVAL-FBFILE-001-14** [happy] Đọc file AI-02 chấp nhận Micro PN, MicroPN, microPN
- [ ] **TC-AI01EVAL-FBFILE-001-15** [boundary] Thời điểm frame đúng bằng insemination: time = 0000000
- [ ] **TC-AI01EVAL-FBFILE-001-16** [boundary] Thời điểm cuối được phép 9 ngày 23:59:59 : time = 9235959
- [ ] **TC-AI01EVAL-FBFILE-001-17** [boundary] Frame trước insemination 1 giây: báo lỗi, không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-18** [boundary] Frame từ 10 ngày trở lên sau insemination: báo lỗi, không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-19** [negative] Chưa đặt giờ insemination: báo lỗi, không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-20** [negative] Mở well không thay đổi gì thì không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-21** [negative] Nội dung không đổi so với file trên đĩa (bỏ qua updatedAt): không ghi
- [ ] **TC-AI01EVAL-FBFILE-001-22** [authorization] PC giữ khóa well: vẽ thay đổi được ghi file, không bị chặn
- [ ] **TC-AI01EVAL-FBFILE-001-23** [authorization] PC chỉ xem không được vẽ, không ghi file khi well đang bị PC khác giữ
- [ ] **TC-AI01EVAL-FBFILE-001-24** [authorization] PC chỉ xem Take over: hộp xác nhận mặc định No; chọn Yes thì PC được ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-25** [authorization] PC giữ khóa bị PC khác chiếm: thay đổi chưa ghi bị bỏ, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-26** [exception] Thư mục feedback chỉ đọc: báo Not saved, giữ dữ liệu đã đổi và thử lại
- [ ] **TC-AI01EVAL-FBFILE-001-27** [exception] Mất kết nối share khi đang ghi: file cũ không bị ghi dở
- [ ] **TC-AI01EVAL-FBFILE-001-28** [exception] Thư mục dish không tồn tại: báo lỗi, không tạo feedback/
- [ ] **TC-AI01EVAL-FBFILE-001-29** [negative] TL3 không có StartTime: báo lỗi, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-30** [negative] TL3 có StartTime không đọc được: báo lỗi, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-001-31** [happy] TL4 không cần StartTime: StartTime rỗng vẫn ghi file, time tính từ InsemiTime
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
- [ ] **TC-AI01EVAL-FBFILE-002-09** [negative] Region thiếu slice: lỗi, không ghi file
- [ ] **TC-AI01EVAL-FBFILE-002-10** [exception] Thứ tự entry sau Undo khi cùng frame và slice
- [ ] **TC-AI01EVAL-FBFILE-002-11** [exception] Lỗi ghi khi xóa hết region: file cũ không bị thay bằng annotations: []
- [ ] **TC-AI01EVAL-FBFILE-002-12** [exception] Mất khóa well trước khi ghi: thay đổi xóa hết region không được ghi
- [ ] **TC-AI01EVAL-FBFILE-002-13** [authorization] Annotator PC giữ khóa xóa region: được phép, region biến khỏi file
- [ ] **TC-AI01EVAL-FBFILE-002-14** [authorization] PC chỉ xem: Delete region bị chặn, file không đổi
- [ ] **TC-AI01EVAL-FBFILE-002-15** [authorization] PC chỉ xem: Hide region bị chặn, entry trong file không đổi

## REQ-AI01EVAL-FBFILE-003 — Các trường của từng region: slice, source, points
- [ ] **TC-AI01EVAL-FBFILE-003-01** [happy] Ghi slice của region (UI 51/101 → slice 50) ngay sau shot_time
- [ ] **TC-AI01EVAL-FBFILE-003-02** [happy] Quy đổi points từ pixel hiển thị sang pixel ảnh gốc (hệ số 2.0)
- [ ] **TC-AI01EVAL-FBFILE-003-03** [happy] Contour ngoài không đóng: 4 đỉnh ghi đúng 4 điểm, không lặp đỉnh đầu
- [ ] **TC-AI01EVAL-FBFILE-003-04** [happy] Tọa độ nguyên được ghi dạng số thập phân (498.0, 200.0)
- [ ] **TC-AI01EVAL-FBFILE-003-05** [happy] Region Auto chưa sửa ghi source = auto
- [ ] **TC-AI01EVAL-FBFILE-003-06** [happy] Region vẽ tay ghi source = manual
- [ ] **TC-AI01EVAL-FBFILE-003-07** [happy] Region Auto đã sửa (kéo 1 đỉnh) ghi source = manual, không có ai_original trong file
- [ ] **TC-AI01EVAL-FBFILE-003-08** [happy] Đọc file có key slice_index (không có slice): slice được nhận đúng
- [ ] **TC-AI01EVAL-FBFILE-003-09** [happy] Ghi lại file sau khi đọc slice_index: chỉ dùng key slice
- [ ] **TC-AI01EVAL-FBFILE-003-10** [negative] Region không có slice: báo lỗi và không ghi file
- [ ] **TC-AI01EVAL-FBFILE-003-11** [negative] Đọc entry thiếu source: region là Manual
- [ ] **TC-AI01EVAL-FBFILE-003-12** [boundary] Biên dưới của slice: UI 1/101 ghi slice = 0
- [ ] **TC-AI01EVAL-FBFILE-003-13** [boundary] Biên trên của slice: UI 101/101 ghi slice = 100
- [ ] **TC-AI01EVAL-FBFILE-003-14** [boundary] Làm tròn 2 chữ số: phần thập phân thứ 3 là 4 thì làm tròn xuống (246.914 → 246.91)
- [ ] **TC-AI01EVAL-FBFILE-003-15** [boundary] Làm tròn 2 chữ số có nhớ lên số nguyên: 12.9956 → 13.0
- [ ] **TC-AI01EVAL-FBFILE-003-16** [boundary] Làm tròn đúng điểm 5 ở chữ số thứ 3 (246.915): quy tắc chưa xác định
- [ ] **TC-AI01EVAL-FBFILE-003-17** [authorization] PC giữ khóa well (editor) vẽ region: slice và source được ghi
- [ ] **TC-AI01EVAL-FBFILE-003-18** [authorization] PC chỉ xem (view only) không tạo region, file slice/source không đổi
- [ ] **TC-AI01EVAL-FBFILE-003-19** [exception] Ghi file lỗi hệ thống (thư mục chỉ đọc): báo lỗi, file cũ còn nguyên
- [ ] **TC-AI01EVAL-FBFILE-003-20** [exception] Mất kết nối share khi đang ghi: file giữ nội dung cũ, không có region mới và không có file dở dang

## REQ-AI01EVAL-FBFILE-004 — Ghi file an toàn: định dạng, QSaveFile, .bak, đường dẫn non-ASCII
- [ ] **TC-AI01EVAL-FBFILE-004-01** [happy] Ghi file: key giữ đúng thứ tự file mẫu, không sắp xếp theo bảng chữ cái
- [ ] **TC-AI01EVAL-FBFILE-004-02** [happy] Ghi file: thụt lề 4 dấu cách và xuống dòng LF
- [ ] **TC-AI01EVAL-FBFILE-004-03** [happy] Ghi file: UTF-8 không BOM
- [ ] **TC-AI01EVAL-FBFILE-004-04** [happy] Ghi tọa độ luôn có dấu thập phân
- [ ] **TC-AI01EVAL-FBFILE-004-05** [happy] Ghi lần 2: .bak chứa nội dung của file lần 1
- [ ] **TC-AI01EVAL-FBFILE-004-06** [boundary] BVA số thế hệ .bak: chỉ giữ một thế hệ sau 3 lần ghi
- [ ] **TC-AI01EVAL-FBFILE-004-07** [happy] Ghi và đọc lại file khi đường dẫn dish có ký tự tiếng Việt có dấu
- [ ] **TC-AI01EVAL-FBFILE-004-08** [happy] Ghi thành công không để lại file tạm
- [ ] **TC-AI01EVAL-FBFILE-004-09** [authorization] Phân quyền: PC giữ khóa well được ghi file khi có thay đổi
- [ ] **TC-AI01EVAL-FBFILE-004-10** [authorization] Phân quyền: PC chỉ xem không ghi được file, file giữ nguyên
- [ ] **TC-AI01EVAL-FBFILE-004-11** [authorization] Phân quyền: PC chỉ xem sau khi Take over được ghi file
- [ ] **TC-AI01EVAL-FBFILE-004-12** [exception] Dữ liệu đồng thời: mất khóa well, thay đổi chưa ghi bị bỏ, không ghi đè
- [ ] **TC-AI01EVAL-FBFILE-004-13** [exception] Mô phỏng crash giữa chừng khi ghi: file cũ còn nguyên, không có file dở
- [ ] **TC-AI01EVAL-FBFILE-004-14** [exception] Đầy đĩa khi ghi: file cũ giữ nguyên, không có file dở
- [ ] **TC-AI01EVAL-FBFILE-004-15** [exception] Mất share mạng giữa chừng khi ghi: file cũ giữ nguyên, không có file dở

## REQ-AI01EVAL-FBFILE-005 — Kiểm tra hợp lệ trước khi ghi: lỗi chặn ghi, warning vẫn ghi
- [ ] **TC-AI01EVAL-FBFILE-005-01** [happy] Dữ liệu hợp lệ được ghi, không có toast lỗi và không có warning
- [ ] **TC-AI01EVAL-FBFILE-005-02** [negative] Lỗi hợp lệ (region có display size khác nhau): không ghi file, toast Not saved không có Undo
- [ ] **TC-AI01EVAL-FBFILE-005-03** [negative] Thiếu kích thước ảnh gốc (chưa biết): không ghi file
- [ ] **TC-AI01EVAL-FBFILE-005-04** [exception] Sau lỗi, dữ liệu vẫn đánh dấu đã đổi và được ghi lại ở thay đổi kế tiếp khi hợp lệ
- [ ] **TC-AI01EVAL-FBFILE-005-05** [exception] Sau lỗi, sửa về hợp lệ rồi đổi well: flush ghi file ngay
- [ ] **TC-AI01EVAL-FBFILE-005-06** [exception] Lỗi và warning cùng lúc: lỗi chặn ghi, warning không làm file được ghi
- [ ] **TC-AI01EVAL-FBFILE-005-07** [boundary] Biên warning PN: đúng 3 PN tại một time không có warning
- [ ] **TC-AI01EVAL-FBFILE-005-08** [boundary] Biên warning PN: 4 PN tại một time vẫn ghi file và ghi log warning
- [ ] **TC-AI01EVAL-FBFILE-005-09** [boundary] Biên warning cell: đúng 12 cell tại một time không có warning
- [ ] **TC-AI01EVAL-FBFILE-005-10** [boundary] Biên warning cell: 13 cell tại một time vẫn ghi file và ghi log warning
- [ ] **TC-AI01EVAL-FBFILE-005-11** [boundary] Warning khi giá trị cuối (final value) là null: vẫn ghi file và ghi log
- [ ] **TC-AI01EVAL-FBFILE-005-12** [authorization] Phân quyền: PC giữ khóa (editor) thay đổi hợp lệ thì được ghi file
- [ ] **TC-AI01EVAL-FBFILE-005-13** [authorization] Phân quyền: PC chỉ xem (view only) bị chặn thay đổi, không phát sinh ghi file
- [ ] **TC-AI01EVAL-FBFILE-005-14** [authorization] Phân quyền: PC bị PC khác chiếm khóa thì thay đổi chưa ghi bị bỏ, không ghi file

## REQ-AI01EVAL-FBFILE-006 — Xử lý lỗi ghi file: giữ dữ liệu, retry, báo cáo
- [ ] **TC-AI01EVAL-FBFILE-006-01** [happy] Khôi phục quyền ghi: thay đổi kế tiếp ghi thành công
- [ ] **TC-AI01EVAL-FBFILE-006-02** [happy] Đổi dish sau khi khôi phục quyền: file chưa lưu được ghi ở flush đổi dish
- [ ] **TC-AI01EVAL-FBFILE-006-03** [negative] Thử lại khi dữ liệu vi phạm luật kiểm tra: không ghi, báo lý do
- [ ] **TC-AI01EVAL-FBFILE-006-04** [boundary] Thử lại đúng mốc 30 giây sau khi quyền ghi được khôi phục
- [ ] **TC-AI01EVAL-FBFILE-006-05** [boundary] Đổi dish khi không còn file chưa lưu (n = 0): không có thông báo
- [ ] **TC-AI01EVAL-FBFILE-006-06** [boundary] Đổi dish khi có đúng 1 file chưa lưu: thông báo số ít
- [ ] **TC-AI01EVAL-FBFILE-006-07** [exception] Đổi dish khi có 2 file chưa lưu ở 2 well: thông báo đếm đúng n
- [ ] **TC-AI01EVAL-FBFILE-006-08** [exception] Thư mục chỉ đọc: toast lỗi hệ thống, dữ liệu giữ trạng thái đã đổi
- [ ] **TC-AI01EVAL-FBFILE-006-09** [exception] Đầy đĩa khi ghi: toast lỗi hệ thống, dữ liệu giữ trạng thái đã đổi
- [ ] **TC-AI01EVAL-FBFILE-006-10** [exception] Mất share mạng khi ghi: toast lỗi, dữ liệu được ghi lại ở thay đổi kế tiếp
- [ ] **TC-AI01EVAL-FBFILE-006-11** [exception] Nhiều thay đổi liên tiếp khi vẫn lỗi: chỉ hiện toast một lần
- [ ] **TC-AI01EVAL-FBFILE-006-12** [exception] Sau một lần ghi thành công, lỗi cùng loại xuất hiện lại: toast hiện thêm một lần
- [ ] **TC-AI01EVAL-FBFILE-006-13** [exception] Đóng app khi còn 2 file chưa lưu: hộp thoại hỏi Retry / Quit anyway
- [ ] **TC-AI01EVAL-FBFILE-006-14** [exception] Thoát app từ dish khác: file chưa lưu của dish cũ vẫn được tính vào hộp thoại
- [ ] **TC-AI01EVAL-FBFILE-006-15** [boundary] Đóng app khi không còn file chưa lưu (n = 0): không có hộp thoại
- [ ] **TC-AI01EVAL-FBFILE-006-16** [exception] Chọn Quit anyway: app đóng, file chưa lưu không được ghi
- [ ] **TC-AI01EVAL-FBFILE-006-17** [exception] Retry trong hộp thoại khi quyền đã khôi phục: file được ghi
- [ ] **TC-AI01EVAL-FBFILE-006-18** [exception] Retry trong hộp thoại khi quyền vẫn lỗi: hành vi chưa xác định
- [ ] **TC-AI01EVAL-FBFILE-006-19** [exception] Well còn file chưa ghi: khóa well không được nhả khi đổi well
- [ ] **TC-AI01EVAL-FBFILE-006-20** [authorization] PC chỉ xem: không tạo file chưa lưu, đổi dish không hiện 'Not saved yet'
- [ ] **TC-AI01EVAL-FBFILE-006-21** [authorization] Khóa bị PC khác take over sau khi đã đổi well có file chưa ghi: thông báo 'Lock lost, other well', không ghi đè

## REQ-AI01EVAL-FBFILE-007 — Reload: đọc file feedback khi mở dish + well
- [ ] **TC-AI01EVAL-FBFILE-007-01** [happy] Mở well lần đầu: region lấy Source từ file, hiển thị đủ
- [ ] **TC-AI01EVAL-FBFILE-007-02** [happy] AI-07: mỗi entry thành một stage mark Manual ở frame của start_time
- [ ] **TC-AI01EVAL-FBFILE-007-03** [happy] AI-03: range với pattern 'dc1' thành một event DC1 có khoảng Start-End
- [ ] **TC-AI01EVAL-FBFILE-007-04** [happy] AI-03: pattern 'none' + ranges rỗng thành một event Normal không khoảng
- [ ] **TC-AI01EVAL-FBFILE-007-05** [happy] AI-04: pattern 'dc1' + ranges rỗng thành một event DC1 không khoảng
- [ ] **TC-AI01EVAL-FBFILE-007-06** [happy] AI-01: *_annotator là giá trị annotator, *_ai_predicted là giá trị AI của Evaluation
- [ ] **TC-AI01EVAL-FBFILE-007-07** [negative] AI-01 không có *_annotator: final value của file thành giá trị annotator
- [ ] **TC-AI01EVAL-FBFILE-007-08** [negative] AI-01: number_of_pns_ai_predicted = null được đọc thành None
- [ ] **TC-AI01EVAL-FBFILE-007-09** [exception] Dữ liệu session thắng: file không ghi đè dữ liệu đã có trong session
- [ ] **TC-AI01EVAL-FBFILE-007-10** [happy] Reload không tạo bước undo và không kích hoạt ghi file
- [ ] **TC-AI01EVAL-FBFILE-007-11** [negative] Entry không có slice được đặt vào slice mặc định của frame
- [ ] **TC-AI01EVAL-FBFILE-007-12** [boundary] Biên dưới hợp lệ: slice = 0 (min) được nạp, region nằm ở slice 1/101
- [ ] **TC-AI01EVAL-FBFILE-007-13** [boundary] Biên trên hợp lệ: slice = 100 (max) được nạp, region nằm ở slice 101/101
- [ ] **TC-AI01EVAL-FBFILE-007-14** [boundary] Biên trên vượt: slice = 101 (max+1) không load file và hiện thông báo
- [ ] **TC-AI01EVAL-FBFILE-007-15** [boundary] Biên dưới vượt: slice = -1 (min-1) không load file và hiện thông báo
- [ ] **TC-AI01EVAL-FBFILE-007-16** [exception] Không biết số slice của frame: file không được load
- [ ] **TC-AI01EVAL-FBFILE-007-17** [happy] time / shot_time được khớp với frame của well bằng tính lại theo §14.3
- [ ] **TC-AI01EVAL-FBFILE-007-18** [exception] time / shot_time không khớp frame nào: file không được load
- [ ] **TC-AI01EVAL-FBFILE-007-19** [exception] File region chỉ đọc khi ảnh của well đã hiển thị
- [ ] **TC-AI01EVAL-FBFILE-007-20** [authorization] Vai trò PC giữ khóa (editor): mở well đọc file, không undo, không ghi
- [ ] **TC-AI01EVAL-FBFILE-007-21** [authorization] Vai trò PC chỉ xem (view only): mở well đọc file, không undo, không ghi
- [ ] **TC-AI01EVAL-FBFILE-007-22** [exception] Reload khi take over: well được đọc lại từ file đã đổi, undo history bị xóa

## REQ-AI01EVAL-FBFILE-008 — Reload: file không đọc được hoàn toàn hoặc sai kích thước ảnh
- [ ] **TC-AI01EVAL-FBFILE-008-01** [happy] Đọc file có image_size = ảnh gốc: tọa độ được quy đổi sang pixel hiển thị
- [ ] **TC-AI01EVAL-FBFILE-008-02** [happy] Đọc file có image_size = kích thước hiển thị (file TL4 cũ): tọa độ giữ nguyên
- [ ] **TC-AI01EVAL-FBFILE-008-03** [negative] File JSON hỏng (parse error): không nạp dữ liệu nào và hiện thông báo lỗi
- [ ] **TC-AI01EVAL-FBFILE-008-04** [negative] File đúng cú pháp JSON nhưng tọa độ không phải số: không load, kể cả phần hợp lệ
- [ ] **TC-AI01EVAL-FBFILE-008-05** [negative] time không khớp frame nào của well: file không được load và có thông báo
- [ ] **TC-AI01EVAL-FBFILE-008-06** [negative] shot_time (14 chữ số) lệch 1 giây so với frame: file không được load và có thông báo
- [ ] **TC-AI01EVAL-FBFILE-008-07** [boundary] image_size lệch 1 px so với ảnh gốc (2048x2047): không load, thông báo image_size
- [ ] **TC-AI01EVAL-FBFILE-008-08** [exception] Sau khi load lỗi, sửa dữ liệu trong session và rời well, đóng app: file lỗi không bị ghi đè
- [ ] **TC-AI01EVAL-FBFILE-008-09** [exception] Autosave tắt chỉ áp dụng cho dish + well + module lỗi; well và module khác vẫn tự ghi
- [ ] **TC-AI01EVAL-FBFILE-008-10** [exception] Khởi động lại phiên: file lỗi được đọc lại, thông báo hiện lại, autosave tắt lại
- [ ] **TC-AI01EVAL-FBFILE-008-11** [authorization] PC giữ khóa well (editor): mở file lỗi thấy thông báo, vẫn vẽ được trong session, file lỗi không bị ghi đè
- [ ] **TC-AI01EVAL-FBFILE-008-12** [authorization] PC chỉ xem (view only): mở file lỗi, thao tác sửa bị từ chối, file lỗi không bị ghi

## REQ-AI01EVAL-FBFILE-009 — Những dữ liệu không ghi vào file và quy ước chưa xác nhận với đội AI
- [ ] **TC-AI01EVAL-FBFILE-009-01** [happy] Ẩn region, thoát và mở lại well: region hiện lại nhưng vẫn có trong file, file không có cờ hidden
- [ ] **TC-AI01EVAL-FBFILE-009-02** [authorization] PC giữ khóa well (editor) khóa frame: chỉ 01-ai01-lock.json đổi, file fb không đổi
- [ ] **TC-AI01EVAL-FBFILE-009-03** [happy] AI-09 đặt grade: file không chứa grade / ai_grade, grade không được khôi phục sau khi mở lại
- [ ] **TC-AI01EVAL-FBFILE-009-04** [happy] AI-01 annotator đặt 3 (AI = 2): file ghi đủ key mở rộng number_of_pns, *_ai_predicted, *_annotator theo thứ tự
- [ ] **TC-AI01EVAL-FBFILE-009-05** [happy] Region vẽ trên dish TL4 được ghi theo pixel ảnh gốc 2048 x 2048
- [ ] **TC-AI01EVAL-FBFILE-009-06** [happy] Trường time tính từ insemination, khác shot_time của frame
- [ ] **TC-AI01EVAL-FBFILE-009-07** [happy] File AI-06: bố cục như AI-09, label snake_case, mọi region là Ring, ICM/TE/Blastocoel nằm trong file AI-09
- [ ] **TC-AI01EVAL-FBFILE-009-08** [happy] File AI-07: results[] gồm stage và range { start_frame, end_frame }, cùng key start_time / end_time
- [ ] **TC-AI01EVAL-FBFILE-009-09** [negative] Well có cả DC1 và DC2: ghi bị từ chối bằng thông báo lỗi, file không bị ghi
- [ ] **TC-AI01EVAL-FBFILE-009-10** [happy] Sửa region Auto thành Manual: file có source = manual và không có key ai_original
- [ ] **TC-AI01EVAL-FBFILE-009-11** [happy] Event AI-03 có Source Auto, sửa rồi lưu: file không có Source, mở lại event là Manual
- [ ] **TC-AI01EVAL-FBFILE-009-12** [boundary] shot_time của AI-05 (TL3): 7 chữ số được chấp nhận; 6 và 8 chữ số không khớp frame nào
- [ ] **TC-AI01EVAL-FBFILE-009-13** [boundary] shot_time của AI-09 (TL4): 14 chữ số được chấp nhận; 13 và 15 chữ số không khớp frame nào
- [ ] **TC-AI01EVAL-FBFILE-009-14** [boundary] Giá trị PN annotator 3 và 4+: 3 ghi là 3, 4+ ghi là 4, không ghi chuỗi '4+'
- [ ] **TC-AI01EVAL-FBFILE-009-15** [boundary] Chưa có giá trị AI và annotator: number_of_pns và các key *_ai_predicted, *_annotator được ghi null, file vẫn được ghi
- [ ] **TC-AI01EVAL-FBFILE-009-16** [boundary] File TL4 ghi trước D-129 với image_size bằng kích thước hiển thị: vẫn load được, sửa lại thì ghi theo ảnh gốc
- [ ] **TC-AI01EVAL-FBFILE-009-17** [boundary] Well chỉ có 1 event DC1 (không DC2): ghi thành công
- [ ] **TC-AI01EVAL-FBFILE-009-18** [authorization] PC chỉ xem (view only) bấm Frame review: bị chặn, lock file và fb file không đổi
- [ ] **TC-AI01EVAL-FBFILE-009-19** [authorization] PC chỉ xem (view only) đặt grade AI-09: bị chặn, file không có grade
- [ ] **TC-AI01EVAL-FBFILE-009-20** [exception] Mất khóa well trước khi autosave: thay đổi khóa frame chưa ghi bị bỏ, lock file và fb không đổi
- [ ] **TC-AI01EVAL-FBFILE-009-21** [exception] Lỗi ghi file lock (thuộc tính read-only): file fb không bị ảnh hưởng, thay đổi khóa được giữ để ghi lại
- [ ] **TC-AI01EVAL-FBFILE-009-22** [boundary] AI-01 annotator chưa đặt (None), AI = 2: number_of_pns lấy giá trị AI, number_of_pns_annotator = null
- [ ] **TC-AI01EVAL-FBFILE-009-23** [happy] AI-02 annotator đặt False (AI = True): has_micro_pn = False, giá trị AI và annotator giữ riêng, đúng thứ tự key
- [ ] **TC-AI01EVAL-FBFILE-009-24** [boundary] AI-02 annotator chưa đặt (None), AI = True: has_micro_pn lấy giá trị AI, has_micro_pn_annotator = null
- [ ] **TC-AI01EVAL-FBFILE-009-25** [boundary] File AI-01 TL3 có shot_time 7 chữ số (ghi trước D-125): được đọc khớp frame, sau thay đổi ghi lại 14 chữ số
- [ ] **TC-AI01EVAL-FBFILE-009-26** [boundary] Gỡ khóa frame cuối cùng: 01-ai01-lock.json vẫn tồn tại với locked_frames [] (không bị xóa)
- [ ] **TC-AI01EVAL-FBFILE-009-27** [exception] File lock JSON hỏng: báo 'Frame lock file not loaded' một lần, không khóa frame nào, file lock không bị ghi đè trong phiên
- [ ] **TC-AI01EVAL-FBFILE-009-28** [exception] Khóa trong session thắng khóa trong file lock khi đọc lại well: frame khóa trong session vẫn khóa

## REQ-AI01EVAL-FBFILE-010 — Sync AI Data nạp kết quả NN-ai01.json / NN-ai02.json
- [ ] **TC-AI01EVAL-FBFILE-010-01** [happy] Sync AI-01 đặt region PN đúng frame theo shot_time và card AI hiển thị number_of_pns
- [ ] **TC-AI01EVAL-FBFILE-010-02** [happy] Sync AI-02 đặt card AI bằng has_micro_pn = true
- [ ] **TC-AI01EVAL-FBFILE-010-03** [happy] Sync AI-02 đặt card AI bằng has_micro_pn = false
- [ ] **TC-AI01EVAL-FBFILE-010-04** [happy] Sync TL3 khớp entry với frame theo shot_time, không theo trường time
- [ ] **TC-AI01EVAL-FBFILE-010-05** [happy] Sync TL4 khớp entry với frame có time folder 14 chữ số
- [ ] **TC-AI01EVAL-FBFILE-010-06** [happy] Sync giữ kết quả thô, không làm mượt giữa các frame
- [ ] **TC-AI01EVAL-FBFILE-010-07** [negative] Sync entry có shot_time không khớp time folder nào
- [ ] **TC-AI01EVAL-FBFILE-010-08** [negative] Sync khi well chưa có file kết quả AI
- [ ] **TC-AI01EVAL-FBFILE-010-09** [exception] Sync khi file kết quả AI không đọc được (JSON hỏng)
- [ ] **TC-AI01EVAL-FBFILE-010-10** [exception] Sync bị gián đoạn khi mất kết nối network share
- [ ] **TC-AI01EVAL-FBFILE-010-11** [authorization] Annotator PC giữ khóa well được phép Sync AI Data
- [ ] **TC-AI01EVAL-FBFILE-010-12** [authorization] Annotator PC chỉ xem bị chặn Sync AI Data
- [ ] **TC-AI01EVAL-FBFILE-010-13** [happy] Sync TL4 đặt region theo giả định toạ độ gốc pixel 2048 không offset
- [ ] **TC-AI01EVAL-FBFILE-010-14** [negative] Sync file kết quả của module ngoài AI-01 / AI-02
- [ ] **TC-AI01EVAL-FBFILE-010-15** [happy] Sync không ghi đè giá trị annotator đã đặt
- [ ] **TC-AI01EVAL-FBFILE-010-16** [happy] Sync không đổi frame đang Locked: giữ nguyên cả region Auto và Manual dù kết quả AI khác
- [ ] **TC-AI01EVAL-FBFILE-010-17** [happy] Sync trên frame Open: region Auto được thay bằng kết quả AI mới, region Manual giữ nguyên
- [ ] **TC-AI01EVAL-FBFILE-010-18** [happy] Sync trên frame Open: region Auto đã bị sửa được trả lại bản copy AI
- [ ] **TC-AI01EVAL-FBFILE-010-19** [happy] Sync trên frame Open: region Auto đã bị xóa quay lại sau Sync
- [ ] **TC-AI01EVAL-FBFILE-010-20** [happy] Hộp xác nhận Sync cảnh báo về frame Open sẽ bị ảnh hưởng

## REQ-AI01EVAL-WELLLOCK-001 — File khóa well thư mục feedback-edit/NN-edit.json
- [ ] **TC-AI01EVAL-WELLLOCK-001-01** [happy] PC chọn well 03 tạo file khóa đúng vị trí và đủ nội dung
- [ ] **TC-AI01EVAL-WELLLOCK-001-02** [happy] PC B mở well 03 khi PC A giữ khóa thì ở chế độ view only
- [ ] **TC-AI01EVAL-WELLLOCK-001-03** [happy] Upload Annotation Data không đưa thư mục feedback-edit lên
- [ ] **TC-AI01EVAL-WELLLOCK-001-04** [happy] File khóa là file app-only, không đi qua kiểm tra FEEDBACK_SCHEMA
- [ ] **TC-AI01EVAL-WELLLOCK-001-05** [negative] Dish chưa có thư mục annotation thì không tạo file khóa
- [ ] **TC-AI01EVAL-WELLLOCK-001-06** [negative] File khóa hỏng (không đọc được) thì PC khác ở view only với holder là 'an unknown PC'
- [ ] **TC-AI01EVAL-WELLLOCK-001-07** [negative] Banner nhả do idle chỉ có Retry, không có Take over
- [ ] **TC-AI01EVAL-WELLLOCK-001-08** [boundary] Tên file khóa theo NN hai chữ số tại biên well 01 và well 25
- [ ] **TC-AI01EVAL-WELLLOCK-001-09** [authorization] PC giữ khóa được vẽ và sửa well 03
- [ ] **TC-AI01EVAL-WELLLOCK-001-10** [authorization] PC chỉ xem không vẽ được trên well 03 đang bị PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-001-11** [authorization] PC chỉ xem nhấn Retry lấy được khóa khi khóa đã trống
- [ ] **TC-AI01EVAL-WELLLOCK-001-12** [authorization] Take over khi khóa đang held: hộp xác nhận mặc định No, chọn No thì giữ nguyên
- [ ] **TC-AI01EVAL-WELLLOCK-001-13** [authorization] Take over khi xác nhận Yes: PC cũ mất khóa và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-001-14** [exception] Hai PC cùng chọn well 03 đồng thời: chỉ một PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-001-15** [exception] PC giữ khóa treo (crash / mất mạng) quá 5 phút thì PC khác thấy khóa hết hạn
- [ ] **TC-AI01EVAL-WELLLOCK-001-16** [exception] Không kiểm tra được khóa (mất share) thì PC khác ở view only, chỉ có Retry
- [ ] **TC-AI01EVAL-WELLLOCK-001-17** [exception] Không ghi được file khóa khi chọn well thì PC không giữ khóa

## REQ-AI01EVAL-WELLLOCK-002 — Điều kiện lấy và nhả khóa well
- [ ] **TC-AI01EVAL-WELLLOCK-002-01** [happy] Chọn well khi đang ở sub-tab AI Annotation tạo khóa well
- [ ] **TC-AI01EVAL-WELLLOCK-002-02** [negative] Chọn well khi đang ở tab Image không lấy khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-03** [happy] Đổi well nhả khóa well cũ và lấy khóa well mới
- [ ] **TC-AI01EVAL-WELLLOCK-002-04** [happy] Đổi dish nhả khóa well đang giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-05** [happy] Rời sub-tab AI Annotation nhả khóa well đang giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-06** [happy] Rời tab Feedback nhả khóa well đang giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-07** [happy] Thoát app nhả khóa well đang giữ khi không còn file chưa ghi
- [ ] **TC-AI01EVAL-WELLLOCK-002-08** [happy] Thu nhỏ cửa sổ không nhả khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-09** [boundary] Idle 9 phút 59 giây khóa vẫn được giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-10** [boundary] Idle 10 phút 01 giây khóa được nhả
- [ ] **TC-AI01EVAL-WELLLOCK-002-12** [boundary] Input lúc 9 phút 30 giây làm mốc idle 10 phút mới
- [ ] **TC-AI01EVAL-WELLLOCK-002-13** [happy] Input ở vùng ngoài sub-tab AI Annotation (wheel) reset idle
- [ ] **TC-AI01EVAL-WELLLOCK-002-14** [negative] Chỉ di chuyển chuột (không bấm) không nằm trong danh sách input của spec
- [ ] **TC-AI01EVAL-WELLLOCK-002-15** [exception] Đổi well khi còn file chưa ghi giữ khóa well cũ
- [ ] **TC-AI01EVAL-WELLLOCK-002-16** [exception] Idle 10 phút khi well còn file chưa ghi vẫn giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-17** [exception] Khóa được nhả sau khi file chưa ghi đã ghi thành công
- [ ] **TC-AI01EVAL-WELLLOCK-002-18** [exception] Thoát app khi còn file chưa ghi: hộp thoại Retry / Quit anyway và khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-19** [exception] Chọn well đang do PC khác giữ không lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-002-21** [negative] Không có thư mục annotation: khóa không được sử dụng
- [ ] **TC-AI01EVAL-WELLLOCK-002-22** [exception] Không đọc được file khóa: banner 'cannot be checked' khi chọn well
- [ ] **TC-AI01EVAL-WELLLOCK-002-23** [authorization] PC giữ khóa vẽ và ghi được khi khóa còn của mình
- [ ] **TC-AI01EVAL-WELLLOCK-002-24** [authorization] PC chỉ xem bị chặn thao tác vẽ khi well đang do PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-002-25** [authorization] PC chỉ xem bấm Retry và lấy được khóa khi khóa trống
- [ ] **TC-AI01EVAL-WELLLOCK-002-26** [authorization] PC chỉ xem Take over khi khóa held: hộp xác nhận mặc định No
- [ ] **TC-AI01EVAL-WELLLOCK-002-27** [authorization] PC giữ khóa bị PC khác takeover: thay đổi chưa ghi bị bỏ và ghi bị chặn
- [ ] **TC-AI01EVAL-WELLLOCK-002-28** [boundary] Phím bấm lúc 9 phút 30 giây làm mốc idle 10 phút mới
- [ ] **TC-AI01EVAL-WELLLOCK-002-29** [boundary] Bấm chuột ngoài vùng AI Annotation (ô Memo) reset mốc idle

## REQ-AI01EVAL-WELLLOCK-003 — Refresh khóa 30 giây và quy tắc hết hạn 5 phút
- [ ] **TC-AI01EVAL-WELLLOCK-003-01** [happy] PC giữ khóa refresh khóa khoảng mỗi 30 giây khi đang thao tác
- [ ] **TC-AI01EVAL-WELLLOCK-003-02** [happy] Khóa còn giữ trong 5 phút: PC khác thấy banner held
- [ ] **TC-AI01EVAL-WELLLOCK-003-03** [boundary] Biên dưới ngay trước 5 phút (4 phút 59 giây): khóa vẫn held
- [ ] **TC-AI01EVAL-WELLLOCK-003-04** [boundary] Biên đúng 5 phút (5:00): theo nghĩa đen khóa vẫn held, cần xác nhận
- [ ] **TC-AI01EVAL-WELLLOCK-003-05** [boundary] Biên trên 5 phút (5 phút 1 giây): khóa expired
- [ ] **TC-AI01EVAL-WELLLOCK-003-06** [negative] Lock file có last-refresh sai định dạng: banner not checkable, chỉ có Retry
- [ ] **TC-AI01EVAL-WELLLOCK-003-07** [exception] PC giữ khóa crash: sau hơn 5 phút PC khác thấy khóa expired và có thể Take over
- [ ] **TC-AI01EVAL-WELLLOCK-003-08** [exception] PC giữ khóa mất mạng quá 5 phút rồi có lại mạng khi chưa bị chiếm
- [ ] **TC-AI01EVAL-WELLLOCK-003-09** [exception] Refresh 30 giây của PC giữ khóa thất bại do mất mạng ngắn
- [ ] **TC-AI01EVAL-WELLLOCK-003-10** [authorization] PC giữ khóa vẫn vẽ được region khi khóa đang được refresh
- [ ] **TC-AI01EVAL-WELLLOCK-003-11** [authorization] PC chỉ xem không làm mới khóa của PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-003-12** [boundary] Chu kỳ refresh quanh mốc 30 giây (29 giây, 31 giây): dung sai chưa được spec nêu
- [ ] **TC-AI01EVAL-WELLLOCK-003-13** [negative] Lock file thiếu trường last-refresh: banner not checkable, chỉ có Retry

## REQ-AI01EVAL-WELLLOCK-004 — Chế độ view only: banner, làm mờ điều khiển, bỏ công cụ vẽ
- [ ] **TC-AI01EVAL-WELLLOCK-004-01** [happy] Khóa do PC-LAB2 giữ: banner held ở đầu trang và có Retry + Take over
- [ ] **TC-AI01EVAL-WELLLOCK-004-02** [happy] Khóa hết hạn: banner expired có Retry + Take over
- [ ] **TC-AI01EVAL-WELLLOCK-004-03** [exception] Không kiểm tra được khóa: banner not checkable chỉ có Retry
- [ ] **TC-AI01EVAL-WELLLOCK-004-04** [happy] Khóa nhả do idle: banner idle chỉ có Retry
- [ ] **TC-AI01EVAL-WELLLOCK-004-05** [happy] Chuyển view only do PC khác Take over: khối sửa bị làm mờ và công cụ vẽ bị bỏ chọn
- [ ] **TC-AI01EVAL-WELLLOCK-004-06** [boundary] Biên thời gian hết hạn khóa: 5 phút không refresh
- [ ] **TC-AI01EVAL-WELLLOCK-004-07** [boundary] Biên thời gian nhả do idle: 10 phút không thao tác
- [ ] **TC-AI01EVAL-WELLLOCK-004-08** [authorization] Phân quyền PC chỉ xem: nút Retry và Take over (held) bấm được
- [ ] **TC-AI01EVAL-WELLLOCK-004-09** [authorization] Phân quyền PC giữ khóa: không có banner view only, khối sửa không mờ
- [ ] **TC-AI01EVAL-WELLLOCK-004-10** [authorization] Phân quyền PC chỉ xem: thao tác sửa bị chặn và báo toast người giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-004-11** [exception] Refresh thất bại của PC giữ khóa do mất mạng ngắn (câu hỏi mở Q-AI01EVAL-008)
- [ ] **TC-AI01EVAL-WELLLOCK-004-12** [negative] File khóa không đọc được: holder hiển thị 'an unknown PC'

## REQ-AI01EVAL-WELLLOCK-005 — Từ chối mọi hành động đổi dữ liệu ở view only; giữ điều hướng
- [ ] **TC-AI01EVAL-WELLLOCK-005-01** [happy] View only: điều hướng well, frame, slice, module và timeline vẫn hoạt động
- [ ] **TC-AI01EVAL-WELLLOCK-005-02** [happy] View only: chọn dòng bảng, zoom/pan và copy vẫn hoạt động
- [ ] **TC-AI01EVAL-WELLLOCK-005-03** [authorization] View only: vẽ, sửa, thêm/xóa đỉnh và đổi label bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-04** [authorization] View only: thùng rác, Hide/Show và grade bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-05** [authorization] View only: sửa interval/stage, Evaluation, AI-08/AI-10 Save bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-06** [authorization] View only: Sync AI Data và Frame review bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-07** [authorization] View only: Undo (Ctrl+Z) và Redo (Ctrl+Y) bị từ chối kèm toast PC giữ khóa
- [ ] **TC-AI01EVAL-WELLLOCK-005-08** [authorization] View only: phím tắt Delete và Ctrl+V bị từ chối, không xóa hoặc dán dữ liệu
- [ ] **TC-AI01EVAL-WELLLOCK-005-09** [authorization] View only: kéo đỉnh, kéo region qua badge và thêm đỉnh trực tiếp trên ảnh bị từ chối
- [ ] **TC-AI01EVAL-WELLLOCK-005-10** [negative] View only khi không kiểm tra được khóa: thao tác đổi dữ liệu bị từ chối kèm toast 'cannot be checked'
- [ ] **TC-AI01EVAL-WELLLOCK-005-11** [authorization] PC giữ khóa vẫn vẽ, Undo và Redo được (đối chứng vai trò editor)
- [ ] **TC-AI01EVAL-WELLLOCK-005-12** [exception] Khóa hết hạn (expired): thao tác đổi dữ liệu vẫn bị từ chối, toast chưa có văn bản
- [ ] **TC-AI01EVAL-WELLLOCK-005-13** [exception] Đã nhả khóa do idle: Ctrl+Z bị từ chối, toast chưa có văn bản

## REQ-AI01EVAL-WELLLOCK-006 — Retry và Take over
- [ ] **TC-AI01EVAL-WELLLOCK-006-01** [happy] Retry lấy được khóa khi khóa đang trống
- [ ] **TC-AI01EVAL-WELLLOCK-006-02** [negative] Retry khi khóa còn do PC khác giữ vẫn view only
- [ ] **TC-AI01EVAL-WELLLOCK-006-03** [happy] Take over khi khóa held, chọn Yes thì PC mới lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-006-04** [happy] Hộp xác nhận Take over khi held hiển thị đúng văn bản
- [ ] **TC-AI01EVAL-WELLLOCK-006-05** [happy] Hộp xác nhận Take over khi expired hiển thị đúng văn bản
- [ ] **TC-AI01EVAL-WELLLOCK-006-06** [negative] Hộp Take over mặc định No: không chọn gì thì không có thay đổi
- [ ] **TC-AI01EVAL-WELLLOCK-006-07** [happy] PC cũ thành view only ở lần refresh kế tiếp và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-006-08** [happy] PC bị chiếm hiện thông báo khi well đang xem bị chiếm
- [ ] **TC-AI01EVAL-WELLLOCK-006-09** [happy] PC cũ hiện thông báo khi well khác đã bị PC khác sửa
- [ ] **TC-AI01EVAL-WELLLOCK-006-10** [authorization] PC bị chiếm bị chặn ghi file khi khóa đã về PC khác
- [ ] **TC-AI01EVAL-WELLLOCK-006-11** [happy] Lấy khóa sau Take over khi file đã đổi hiện thông báo reloaded
- [ ] **TC-AI01EVAL-WELLLOCK-006-12** [authorization] PC chỉ xem được Take over khi khóa expired và chọn Yes
- [ ] **TC-AI01EVAL-WELLLOCK-006-13** [negative] Khi không kiểm tra được khóa, banner chỉ có Retry và không có Take over
- [ ] **TC-AI01EVAL-WELLLOCK-006-14** [boundary] Biên thời gian idle 10 phút: chưa nhả ở 9 phút 59 giây, nhả ở 10 phút 1 giây và không còn Take over
- [ ] **TC-AI01EVAL-WELLLOCK-006-15** [boundary] Biên 5 phút sau lần refresh cuối: held tại 5:00, expired tại 5:01
- [ ] **TC-AI01EVAL-WELLLOCK-006-16** [exception] Mất kết nối khi chọn Yes thì PC không lấy được khóa

## REQ-AI01EVAL-WELLLOCK-007 — PC chỉ xem tự kiểm tra lại mỗi 30 giây
- [ ] **TC-AI01EVAL-WELLLOCK-007-01** [happy] PC chỉ xem tự lấy khóa khi người giữ nhả khóa và hiện toast
- [ ] **TC-AI01EVAL-WELLLOCK-007-02** [happy] PC chỉ xem đọc lại dữ liệu người giữ khóa đã lưu khi khóa vẫn còn giữ
- [ ] **TC-AI01EVAL-WELLLOCK-007-03** [boundary] Người giữ nhả khóa đúng 1 giây trước mốc kiểm tra lại: PC chỉ xem lấy khóa ở mốc đó
- [ ] **TC-AI01EVAL-WELLLOCK-007-04** [boundary] Người giữ nhả khóa đúng 1 giây sau mốc kiểm tra lại: PC chỉ xem lấy khóa ở mốc kế tiếp
- [ ] **TC-AI01EVAL-WELLLOCK-007-05** [negative] Khóa còn được người giữ refresh thì PC chỉ xem không tự lấy khóa, không hiện toast
- [ ] **TC-AI01EVAL-WELLLOCK-007-06** [authorization] PC chỉ xem bị chặn vẽ khi khóa đang được PC khác giữ
- [ ] **TC-AI01EVAL-WELLLOCK-007-07** [authorization] PC chỉ xem sau khi tự lấy khóa được phép vẽ và lưu
- [ ] **TC-AI01EVAL-WELLLOCK-007-08** [authorization] PC giữ khóa vẫn chỉnh sửa và lưu được khi PC chỉ xem đang kiểm tra lại; PC chỉ xem không ghi file
- [ ] **TC-AI01EVAL-WELLLOCK-007-09** [authorization] PC chỉ xem vẫn điều hướng, chọn dòng, zoom và copy được trong lúc kiểm tra lại
- [ ] **TC-AI01EVAL-WELLLOCK-007-10** [exception] Lần kiểm tra lại không kiểm tra được khóa do lỗi mạng share
- [ ] **TC-AI01EVAL-WELLLOCK-007-11** [exception] Khóa của người giữ hết hạn (PC treo) khi đang chỉ xem
- [ ] **TC-AI01EVAL-WELLLOCK-007-12** [exception] Người giữ còn file chưa ghi được thì không nhả khóa, PC chỉ xem không tự lấy khóa
- [ ] **TC-AI01EVAL-WELLLOCK-007-13** [exception] PC chỉ xem tự lấy khóa khi file đã đổi: toast có hậu tố reloaded, lịch sử Undo bị xóa
- [ ] **TC-AI01EVAL-WELLLOCK-007-14** [exception] Hai PC chỉ xem cùng lúc khi khóa được nhả: chỉ một PC tự lấy khóa
- [ ] **TC-AI01EVAL-WELLLOCK-007-15** [exception] Người giữ bỏ quên máy (10 phút không thao tác) nhả khóa, PC chỉ xem tự lấy khóa

## REQ-AI01EVAL-WELLLOCK-008 — Reload khi lấy khóa và kiểm tra khóa trước mỗi lần ghi
- [ ] **TC-AI01EVAL-WELLLOCK-008-01** [happy] Lấy khóa khi file well đã đổi: well được đọc lại và lịch sử Undo bị xóa
- [ ] **TC-AI01EVAL-WELLLOCK-008-02** [happy] Lấy khóa khi file well không đổi: không reload, lịch sử Undo giữ nguyên
- [ ] **TC-AI01EVAL-WELLLOCK-008-03** [happy] Thông báo khi lấy khóa và well được reload do file đổi
- [ ] **TC-AI01EVAL-WELLLOCK-008-04** [happy] Thông báo khi chọn well và well được reload do file đổi
- [ ] **TC-AI01EVAL-WELLLOCK-008-05** [happy] Ghi khi khóa vẫn thuộc PC này: kiểm tra khóa trước khi ghi và ghi thành công
- [ ] **TC-AI01EVAL-WELLLOCK-008-06** [authorization] PC chỉ xem nhấn Retry khi khóa trống: lấy được khóa và reload khi file đã đổi
- [ ] **TC-AI01EVAL-WELLLOCK-008-07** [authorization] PC chỉ xem bị chặn ghi: thao tác ghi bị từ chối và không ghi file
- [ ] **TC-AI01EVAL-WELLLOCK-008-08** [negative] Retry khi khóa còn do PC khác giữ: không lấy khóa, không reload
- [ ] **TC-AI01EVAL-WELLLOCK-008-09** [exception] Khóa bị PC khác chiếm trước khi ghi: lần ghi bị chặn và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-008-10** [exception] Khóa không kiểm tra được khi ghi: lần ghi bị chặn
- [ ] **TC-AI01EVAL-WELLLOCK-008-11** [exception] Đọc lại file thất bại khi reload lúc lấy khóa
- [ ] **TC-AI01EVAL-WELLLOCK-008-12** [negative] File của well khác đổi: lấy khóa well 03 không reload well 03

## REQ-AI01EVAL-WELLLOCK-009 — Sau khi nhả do idle: click chuột kế tiếp lấy lại khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-01** [happy] Sau idle 10 phút, file không đổi: click kế tiếp lấy lại khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-02** [exception] Sau idle, file đã bị PC khác đổi: click lấy lại khóa, well được reload và click đó không được thực hiện
- [ ] **TC-AI01EVAL-WELLLOCK-009-03** [happy] Sau reload do idle, lần nhấn chuột tiếp theo được thực hiện bình thường
- [ ] **TC-AI01EVAL-WELLLOCK-009-04** [exception] Sau idle, khóa đã bị PC khác giữ: click không lấy được khóa, trang ở view only
- [ ] **TC-AI01EVAL-WELLLOCK-009-05** [authorization] Ở view only do khóa bị PC khác giữ: thao tác vẽ bị chặn, Take over mặc định No
- [ ] **TC-AI01EVAL-WELLLOCK-009-06** [authorization] Sau khi lấy lại khóa, vai trò PC giữ khóa được thực hiện thao tác chỉnh sửa
- [ ] **TC-AI01EVAL-WELLLOCK-009-07** [authorization] Ở view only sau idle, khi khóa đã trống: Retry lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-08** [negative] Sau idle, input không phải mouse press (phím, wheel, di chuyển chuột) không lấy lại khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-09** [boundary] Idle 9 phút 59 giây: khóa còn giữ, click bình thường không cần lấy lại
- [ ] **TC-AI01EVAL-WELLLOCK-009-10** [boundary] Idle đúng 10 phút: khóa được nhả, banner view only xuất hiện
- [ ] **TC-AI01EVAL-WELLLOCK-009-11** [exception] Sau idle, khóa của PC khác đã hết hạn: click không tự lấy khóa, cần Take over có xác nhận
- [ ] **TC-AI01EVAL-WELLLOCK-009-12** [exception] Sau idle, không kiểm tra được trạng thái khóa (mất kết nối share): click không lấy khóa
- [ ] **TC-AI01EVAL-WELLLOCK-009-13** [exception] Well còn file chưa ghi khi hết 10 phút idle: khóa được giữ đến khi ghi xong

## REQ-AI01EVAL-WELLLOCK-010 — Không dùng khóa well khi không có thư mục annotation
- [ ] **TC-AI01EVAL-WELLLOCK-010-01** [happy] Dish không có thư mục annotation: chọn well không tạo file khóa
- [ ] **TC-AI01EVAL-WELLLOCK-010-02** [authorization] Annotator (vai trò PC giữ khóa) vẽ region khi không có thư mục annotation: được phép
- [ ] **TC-AI01EVAL-WELLLOCK-010-03** [authorization] PC chỉ xem (vai trò view only) không bị chặn thao tác sửa khi không có thư mục annotation
- [ ] **TC-AI01EVAL-WELLLOCK-010-04** [negative] Dish không có thư mục annotation: không hiện banner View only và không có nút Retry / Take over
- [ ] **TC-AI01EVAL-WELLLOCK-010-05** [boundary] Dish không có thư mục annotation: không có hành vi nhả khóa theo 10 phút không thao tác
- [ ] **TC-AI01EVAL-WELLLOCK-010-06** [negative] Vẽ region khi không có thư mục annotation: không có thông báo liên quan khóa well
- [ ] **TC-AI01EVAL-WELLLOCK-010-07** [exception] Hai PC cùng mở dish không có thư mục annotation: cả hai không bị khóa
- [ ] **TC-AI01EVAL-WELLLOCK-010-08** [exception] Mất kết nối share khi dish không có thư mục annotation: không báo lỗi kiểm tra khóa well
- [ ] **TC-AI01EVAL-WELLLOCK-010-09** [exception] Chuyển từ dish có thư mục annotation sang dish không có thư mục annotation: không tạo khóa mới

## REQ-AI01EVAL-WELLLOCK-011 — Bảng thông báo khóa well (tiếng Anh, tr())
- [ ] **TC-AI01EVAL-WELLLOCK-011-01** [happy] Banner khóa held hiển thị đúng nguyên văn và điền đúng giá trị ngữ cảnh
- [ ] **TC-AI01EVAL-WELLLOCK-011-02** [happy] Banner khóa expired hiển thị đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-03** [exception] Banner khi không kiểm tra được khóa hiển thị lỗi thực tế thay cho <error>
- [ ] **TC-AI01EVAL-WELLLOCK-011-04** [happy] Banner nhả do idle hiển thị đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-05** [happy] Banner held và expired đều có hai nút Retry và Take over
- [ ] **TC-AI01EVAL-WELLLOCK-011-06** [negative] Banner không kiểm tra được và nhả do idle chỉ có nút Retry
- [ ] **TC-AI01EVAL-WELLLOCK-011-07** [boundary] Biên dưới: 9 min 59 s không thao tác, khóa vẫn thuộc PC hiện tại
- [ ] **TC-AI01EVAL-WELLLOCK-011-08** [boundary] Biên 10 min: thời điểm đúng 10 min 00 s không thao tác
- [ ] **TC-AI01EVAL-WELLLOCK-011-09** [boundary] Biên trên: 10 min 01 s không thao tác, khóa được nhả và banner idle hiện
- [ ] **TC-AI01EVAL-WELLLOCK-011-10** [authorization] PC chỉ xem: hành động đổi dữ liệu bị từ chối kèm toast khi khóa held
- [ ] **TC-AI01EVAL-WELLLOCK-011-11** [authorization] PC giữ khóa: không có banner và hành động đổi dữ liệu được phép
- [ ] **TC-AI01EVAL-WELLLOCK-011-12** [authorization] PC chỉ xem bấm Retry khi khóa trống: lấy được khóa và hiện Well 03 is now editable
- [ ] **TC-AI01EVAL-WELLLOCK-011-13** [negative] Retry khi khóa còn do PC khác giữ: vẫn view only, banner giữ nguyên
- [ ] **TC-AI01EVAL-WELLLOCK-011-14** [happy] Hộp Take over khi held hiển thị đúng nguyên văn và có Yes / No
- [ ] **TC-AI01EVAL-WELLLOCK-011-15** [negative] Hộp Take over held có No làm mặc định: xác nhận bằng Enter không đổi khóa
- [ ] **TC-AI01EVAL-WELLLOCK-011-16** [happy] Hộp Take over khi expired hiển thị đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-17** [authorization] PC chỉ xem Take over và chọn Yes khi held: PC lấy được khóa
- [ ] **TC-AI01EVAL-WELLLOCK-011-18** [exception] PC bị chiếm khóa: thông báo đúng nguyên văn và thay đổi chưa ghi bị bỏ
- [ ] **TC-AI01EVAL-WELLLOCK-011-19** [exception] PC bị chiếm khóa, well khác đang có file chưa ghi: thông báo Not saved đúng nguyên văn
- [ ] **TC-AI01EVAL-WELLLOCK-011-20** [happy] Lấy khóa khi file well đã đổi: thông báo có hậu tố reloaded, changed on another PC
- [ ] **TC-AI01EVAL-WELLLOCK-011-21** [happy] Chọn well có file đã đổi: thông báo Well 03 reloaded – changed on another PC
- [ ] **TC-AI01EVAL-WELLLOCK-011-22** [exception] Thao tác đổi dữ liệu khi khóa expired: toast từ chối chưa có văn bản trong spec
- [ ] **TC-AI01EVAL-WELLLOCK-011-23** [exception] Thao tác đổi dữ liệu khi nhả do idle: toast từ chối chưa có văn bản trong spec
- [ ] **TC-AI01EVAL-WELLLOCK-011-24** [exception] Thao tác đổi dữ liệu khi không kiểm tra được khóa: toast đúng nguyên văn

## REQ-AI01EVAL-WELLLOCK-012 — Cách hiển thị tên người giữ khóa và định dạng giờ
- [ ] **TC-AI01EVAL-WELLLOCK-012-01** [happy] Holder hiển thị tên PC kèm app user khi lock đang held
- [ ] **TC-AI01EVAL-WELLLOCK-012-02** [happy] Holder chỉ hiển thị tên PC khi không có app user đăng nhập
- [ ] **TC-AI01EVAL-WELLLOCK-012-03** [happy] Giờ mở khóa trong ngày hôm nay hiển thị HH:mm
- [ ] **TC-AI01EVAL-WELLLOCK-012-04** [happy] Giờ mở khóa ngày khác hiển thị yyyy-MM-dd HH:mm
- [ ] **TC-AI01EVAL-WELLLOCK-012-05** [negative] File khóa không đọc được: holder là an unknown PC
- [ ] **TC-AI01EVAL-WELLLOCK-012-06** [negative] Tên PC trống trong file khóa đọc được
- [ ] **TC-AI01EVAL-WELLLOCK-012-07** [boundary] Giờ mở khóa tại biên 00:00 của ngày hôm nay
- [ ] **TC-AI01EVAL-WELLLOCK-012-08** [boundary] Giờ mở khóa 23:59 hôm trước khi qua nửa đêm
- [ ] **TC-AI01EVAL-WELLLOCK-012-09** [boundary] Giờ mở khóa tại biên 23:59 của ngày hôm nay
- [ ] **TC-AI01EVAL-WELLLOCK-012-10** [authorization] PC chỉ xem bị chặn vẽ, toast nêu holder
- [ ] **TC-AI01EVAL-WELLLOCK-012-11** [authorization] PC chỉ xem Take over được, hộp xác nhận nêu holder
- [ ] **TC-AI01EVAL-WELLLOCK-012-12** [exception] Lock đã expired: holder có app user và giờ last seen
- [ ] **TC-AI01EVAL-WELLLOCK-012-13** [exception] Đọc file khóa lỗi mạng khi xem: holder là an unknown PC
- [ ] **TC-AI01EVAL-WELLLOCK-012-14** [exception] Lệch giờ giữa hai PC khi xác định hôm nay
- [ ] **TC-AI01EVAL-WELLLOCK-012-15** [negative] Tên PC và app user có ký tự Unicode tiếng Việt
