*** Settings ***
Documentation     TC-EXCELEDIT-01 - Sửa nội dung một ô trống thành văn bản ngắn.
Resource          ../keywords/excel.resource
Suite Teardown    Dong Excel    luu=${FALSE}
Test Teardown     Chup Man Hinh Neu Loi

*** Variables ***
# Truyền khi chạy: robot --variable TESTCASE_FILE:C:\duong\dan\testcases-excel.xlsx ...
${TESTCASE_FILE}    ${EMPTY}

*** Test Cases ***
TC-EXCELEDIT-01
    [Documentation]    TC-EXCELEDIT-01: Sửa nội dung một ô trống thành văn bản ngắn
    [Tags]    TC-EXCELEDIT-01
    Should Not Be Empty    ${TESTCASE_FILE}    Thiếu --variable TESTCASE_FILE:<đường dẫn>
    # Bước 1: mở file, chọn sheet TestCases
    Mo Excel Voi File    ${TESTCASE_FILE}
    Chon Sheet    TestCases
    # Tiền điều kiện: B2 đang trống
    ${truoc}=    Lay Gia Tri O    B2
    Should Be Empty    ${truoc}    B2 phải trống trước khi sửa (đang là: ${truoc})
    # Bước 2: nhập giá trị vào B2
    Nhap Gia Tri O    B2    REQ-DEMO-001
    # Bước 3: lưu rồi đóng Excel
    Luu File
    Dong Excel    luu=${FALSE}
    # Bước 4: mở lại file, kiểm tra
    Mo Excel Voi File    ${TESTCASE_FILE}
    Chon Sheet    TestCases
    ${b2}=    Lay Gia Tri O    B2
    Should Be Equal As Strings    ${b2}    REQ-DEMO-001
    ${a2}=    Lay Gia Tri O    A2
    Should Be Equal As Strings    ${a2}    TC-EXCELEDIT-01
