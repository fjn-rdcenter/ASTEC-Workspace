*** Settings ***
# Mẫu file test sinh từ test case ngôn ngữ tự nhiên. Một file = một (hoặc một nhóm) TC.
# Chỉ import resource (đã gồm FlaUILibrary). KHÔNG import thêm Browser.
Documentation     <Tên suite / module>
Resource          ../keywords/excel.resource
# Suite Setup: mở Excel với file test case (đường dẫn truyền bằng --variable TESTCASE_FILE:...)
Suite Setup       Mo Excel Voi File    ${TESTCASE_FILE}
# Suite Teardown: luôn đóng Excel (không lưu), không để lại EXCEL.EXE
Suite Teardown    Dong Excel    luu=${FALSE}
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
    # Tiền điều kiện (kiểm tra, không tự dựng): vd ô phải trống
    # --- Các bước: mỗi dòng "N. hành động → mong đợi" ánh xạ 1-1 ---
    # Bước 1: <hành động>
    Chon Sheet    <TenSheet>
    # Bước 2: <hành động>
    Nhap Gia Tri O    <B2>    ${GIA_TRI_NHAP}
    # Bước 3: <hành động>
    Luu File
    # --- Kiểm tra (assertion) = phần "→ mong đợi" / "Kết quả mong đợi" ---
    ${v}=    Lay Gia Tri O    <B2>
    Should Be Equal As Strings    ${v}    ${GIA_TRI_NHAP}
    # Nếu cần kiểm tra sau khi mở lại: Dong Excel luu=${FALSE} -> Mo Excel Voi File ${TESTCASE_FILE}
