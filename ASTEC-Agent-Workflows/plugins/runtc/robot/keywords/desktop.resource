*** Settings ***
Documentation     Keyword dùng chung cho MỌI app desktop (Word, Excel, ...). Resource của từng app import file này.
...
...               QUY ƯỚC (tc-runner BẮT BUỘC dùng các keyword này, không tự viết lại bản riêng)
...               - "Dua App Len Truoc" trước mọi phím/click: SetForegroundWindow + KIỂM foreground thuộc đúng process,
...                 không được thì FAIL ngay (không gửi phím vào cửa sổ khác, vd terminal). Không bấm ENTER "mù".
...               - Ô một dòng: "Ghi Va Doc Lai O Mot Dong" (UIA Set Text rồi đọc lại), không dán clipboard.
...               - Đọc nội dung qua clipboard: "Copy Va Doc Clipboard" (đặt sentinel "-" trước; còn "-" sau copy = FAIL).
...               - "Dat Clipboard" kiểm mã trả về và đọc lại.
...               - Không đặt biến tên ${OUTPUT_DIR} (trùng ${OUTPUT DIR} của Robot -> ảnh lỗi đổ sai chỗ).
...               - Chỉ import FlaUILibrary (KHÔNG import Browser cùng lúc: trùng tên keyword).
Library           FlaUILibrary    screenshot_on_failure=True    screenshot_suffix=png
Library           Process
Library           OperatingSystem
Library           String

*** Variables ***
${DESKTOP_SETTLE}             0.3s
${CLIP_SENTINEL}              -

*** Keywords ***
Dua App Len Truoc
    [Documentation]    Đưa cửa sổ chính của process ${process_name} (vd WINWORD, EXCEL) lên foreground và XÁC NHẬN
    ...                foreground thuộc process đó. Không được -> FAIL, không gửi phím/click nào.
    [Arguments]    ${process_name}
    ${r}=    Run Process    powershell    -NoProfile    -ExecutionPolicy    Bypass    -File
    ...    ${CURDIR}${/}desktop_foreground.ps1    -ProcessName    ${process_name}    output_encoding=UTF-8
    Should Be Equal As Integers    ${r.rc}    0
    ...    msg=Không đưa được ${process_name} lên foreground (${r.stdout.strip()}) - dừng để phím không rơi vào cửa sổ khác
    Sleep    ${DESKTOP_SETTLE}

Dat Clipboard
    [Documentation]    Đặt clipboard thành ${text} (qua biến môi trường, giữ nguyên Unicode), kiểm mã trả về và đọc lại.
    [Arguments]    ${text}
    Set Environment Variable    RT_CLIP    ${text}
    ${r}=    Run Process    powershell    -NoProfile    -Command    Set-Clipboard -Value $env:RT_CLIP    output_encoding=UTF-8
    Should Be Equal As Integers    ${r.rc}    0    msg=Set-Clipboard lỗi: ${r.stderr}
    ${got}=    Doc Clipboard
    Should Be Equal    ${got}    ${text}    msg=Clipboard không nhận đúng nội dung vừa đặt

Doc Clipboard
    [Documentation]    Trả về nội dung clipboard (UTF-8, đã bỏ xuống dòng cuối). Mã trả về khác 0 -> FAIL.
    ${r}=    Run Process    powershell    -NoProfile    -Command
    ...    [Console]::OutputEncoding\=[Text.Encoding]::UTF8; Get-Clipboard -Raw    output_encoding=UTF-8
    Should Be Equal As Integers    ${r.rc}    0    msg=Get-Clipboard lỗi: ${r.stderr}
    ${text}=    Strip String    ${r.stdout}    mode=right    characters=\r\n
    RETURN    ${text}

Copy Va Doc Clipboard
    [Documentation]    Đọc nội dung đang chọn qua clipboard: đặt clipboard = "-" (sentinel), nhấn CTRL+C, đọc.
    ...                Vẫn là "-" -> FAIL (copy không ăn), tuyệt đối không coi là nội dung rỗng/đúng.
    ...                Người gọi tự chọn vùng cần đọc (vd CTRL+A) trước, và bỏ vùng chọn sau đó.
    ...                ${process_name} (tuỳ chọn): đưa app lên foreground trước khi copy.
    [Arguments]    ${process_name}=${EMPTY}
    IF    '${process_name}' != ''    Dua App Len Truoc    ${process_name}
    Dat Clipboard    ${CLIP_SENTINEL}
    FlaUILibrary.Press Key    s'CTRL+C'
    Sleep    ${DESKTOP_SETTLE}
    ${text}=    Doc Clipboard
    Should Not Be Equal    ${text}    ${CLIP_SENTINEL}    msg=Copy không ăn: clipboard vẫn là sentinel "-"
    RETURN    ${text}

Ghi Va Doc Lai O Mot Dong
    [Documentation]    Ghi ${text} vào ô một dòng ${locator} bằng UI Automation (Set Text) rồi đọc lại, phải khớp
    ...                nguyên văn; thử tối đa 5 lần (0.5s). Dùng cho File name, Name Box, ô tìm kiếm...
    [Arguments]    ${locator}    ${text}
    Wait Until Keyword Succeeds    5x    0.5s    Ghi Roi So Khop O Mot Dong    ${locator}    ${text}

Ghi Roi So Khop O Mot Dong
    [Arguments]    ${locator}    ${text}
    FlaUILibrary.Set Text To Textbox    ${locator}    ${text}
    ${v}=    FlaUILibrary.Get Text From Textbox    ${locator}
    Should Be Equal    ${v}    ${text}    msg=Ô ${locator} chưa nhận đúng nội dung

Chup Man Hinh Neu Loi
    [Documentation]    Dùng làm Test Teardown: nếu test FAIL thì chụp màn hình desktop vào ${OUTPUT DIR}.
    IF    '${TEST STATUS}' == 'FAIL'
        Run Keyword And Ignore Error    FlaUILibrary.Take Screenshot
    END

Kiem Process Khong Chay
    [Documentation]    Tiền điều kiện (dùng trong [Setup] của test): không có process ${ten_exe} (vd WINWORD.EXE) đang chạy.
    [Arguments]    ${ten_exe}
    ${r}=    Run Process    tasklist    /FI    IMAGENAME eq ${ten_exe}    output_encoding=UTF-8
    Should Not Contain    ${r.stdout}    ${ten_exe}    msg=Tiền điều kiện không khớp: ${ten_exe} đang chạy sẵn
