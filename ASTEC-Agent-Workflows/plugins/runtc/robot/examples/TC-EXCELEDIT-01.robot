*** Settings ***
Documentation     TC-EXCELEDIT-01 - Sửa nội dung một ô trống thành văn bản ngắn.
Resource          ../keywords/desktop.resource
Resource          ../keywords/excel.resource
Suite Setup       Mo Excel Voi File    ${TESTCASE_FILE}
Suite Teardown    Dong Excel    luu=${FALSE}
Test Teardown     Chup Man Hinh Neu Loi

*** Variables ***
# Truyền khi chạy: robot --variable TESTCASE_FILE:C:\duong\dan\testcases-excel.xlsx ...
${TESTCASE_FILE}    ${EMPTY}

*** Keywords ***
Kiem B2 Trong
    Should Not Be Empty    ${TESTCASE_FILE}    Thiếu --variable TESTCASE_FILE:<đường dẫn>
    Chon Sheet    TestCases
    ${truoc}=    Lay Gia Tri O    B2
    Should Be Empty    ${truoc}    Tiền điều kiện không khớp: B2 phải trống (đang là: ${truoc})

*** Test Cases ***
TC-EXCELEDIT-01
    [Documentation]    TC-EXCELEDIT-01: Sửa nội dung một ô trống thành văn bản ngắn
    [Tags]    TC-EXCELEDIT-01
    # Tiền điều kiện (trong [Setup]): B2 đang trống. Fail ở đây = BLOCKED.
    [Setup]    Kiem B2 Trong
    # Bước 1: chọn sheet TestCases (file đã mở ở Suite Setup)
    Chon Sheet    TestCases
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
