*** Settings ***
# Mẫu file test sinh từ test case ngôn ngữ tự nhiên. Một file = một (hoặc một nhóm) TC.
# Resource: desktop.resource (keyword dùng chung, BẮT BUỘC) + resource của app đang test (vd excel.resource, word.resource).
# Chỉ import resource (đã gồm FlaUILibrary). KHÔNG import thêm Browser.
Documentation     <Tên suite / module>
Resource          ../keywords/desktop.resource
Resource          ../keywords/<app>.resource
# Suite Setup: mở app/file (đường dẫn file test case truyền bằng --variable TESTCASE_FILE:...). Đổi theo app.
Suite Setup       <Mo App Voi File>    ${TESTCASE_FILE}
# Suite Teardown: luôn đóng app (không lưu), không để lại tiến trình
Suite Teardown    <Dong App>    luu=${FALSE}
# Test Teardown: chụp màn hình khi FAIL
Test Teardown     Chup Man Hinh Neu Loi

*** Variables ***
${TESTCASE_FILE}    ${EMPTY}
# Dữ liệu test (lấy từ cột "Dữ liệu test" của TC). KHÔNG sửa khi heal.
${GIA_TRI_NHAP}     <giá trị>

*** Test Cases ***
<TC-ID>
    [Documentation]    <TC-ID>: <Tiêu đề test case>
    [Tags]    <TC-ID>
    # Tiền điều kiện (kiểm tra, không tự dựng) nằm TRONG [Setup] của test, KHÔNG dùng tag.
    # Fail ở [Setup] -> rtkit run trả failures[].phase = "setup" -> TC là BLOCKED, không heal.
    [Setup]    <Kiem Tien Dieu Kien>    <tham số>
    # --- Các bước: mỗi dòng "N. hành động → mong đợi" ánh xạ 1-1 ---
    # Mỗi thao tác phím/click cần app ở foreground: keyword của app đã gọi Dua App Len Truoc; nếu tự viết
    # bước thao tác thì gọi Dua App Len Truoc    <TÊN_PROCESS>    trước.
    # Bước 1: <hành động>
    Chon Sheet    <TenSheet>
    # Bước 2: <hành động>
    Nhap Gia Tri O    <B2>    ${GIA_TRI_NHAP}
    # Bước 3: <hành động>
    Luu File
    # --- Kiểm tra (assertion) = phần "→ mong đợi" / "Kết quả mong đợi" ---
    ${v}=    Lay Gia Tri O    <B2>
    Should Be Equal As Strings    ${v}    ${GIA_TRI_NHAP}
    # Đọc nội dung qua clipboard: dùng Copy Va Doc Clipboard (sentinel "-"), không tự copy rồi đọc.
    # Ghi chữ vào ô một dòng: dùng Ghi Va Doc Lai O Mot Dong (UIA, đọc lại).
    # Nếu cần kiểm tra sau khi mở lại: <Dong App> luu=${FALSE} -> <Mo App Voi File> ${TESTCASE_FILE}
