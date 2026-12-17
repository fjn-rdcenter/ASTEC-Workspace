*** Settings ***
Documentation     Thư viện keyword điều khiển giao diện Microsoft Excel (desktop) bằng FlaUILibrary (UI Automation).
...
...               QUY ƯỚC
...               - Chỉ import FlaUILibrary (KHÔNG import Browser cùng lúc: trùng tên keyword như Click).
...               - Mọi lời gọi keyword thư viện đều viết đầy đủ tiền tố: FlaUILibrary.Click, ...
...               - Toàn bộ locator nằm ở mục *** Variables *** bên dưới: healer chỉ cần sửa tại đây.
...               - Không dùng Sleep trần; chỉ chờ tường minh (Wait Until ...) hoặc settle <= 0.5s sau phím.
...               - Giao diện Excel tiếng Anh (Name của nút/hộp thoại: "Microsoft Excel", "Save", "Don't Save").
...
...               - Keyword dùng chung (Dua App Len Truoc, Dat Clipboard, Ghi Va Doc Lai O Mot Dong, Chup Man Hinh Neu Loi...)
...                 nằm ở desktop.resource (được import ở dưới).
...
...               CÁCH DÙNG: Resource  keywords/excel.resource ; Suite Setup: Mo Excel Voi File  ${TESTCASE_FILE}
Resource          desktop.resource
Library           FlaUILibrary    screenshot_on_failure=True    screenshot_suffix=png
Library           Process
Library           OperatingSystem
Library           String

*** Variables ***
# --- Cấu hình ---
${EXCEL_EXE}                  C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE
${EXCEL_TIMEOUT_MO}           40x      # số lần thử chờ cửa sổ Excel hiện (x 1s)
${EXCEL_RETRY_INTERVAL}       1s
${EXCEL_SETTLE}               0.3s     # chờ rất ngắn sau khi gửi phím

# --- Locator (XPath tính từ Desktop). ${EXCEL_WIN} được gán lúc mở file (chứa tên file) ---
${LOC_WIN_TEMPLATE}           /Window[contains(@Name,'{BASENAME}')]
${LOC_FORMULA_BAR}            /Edit[@AutomationId='FormulaBar']
${LOC_NAME_BOX}               //ComboBox[@Name='Name Box']/Edit
${LOC_SHEET_TAB_TEMPLATE}     //TabItem[@Name='{SHEET}']
${LOC_BTN_ENABLE_EDITING}     //Button[@Name='Enable Editing']
${LOC_DIALOG_EXCEL}           //Window[@Name='Microsoft Excel']
${LOC_DLG_BTN_SAVE}           //Button[@Name='Save']
${LOC_DLG_BTN_DONT_SAVE}      //Button[@Name="Don't Save"]
${LOC_DLG_BTN_KEEP_FORMAT}    //Button[@Name='Yes']
${LOC_BTN_BOLD}               //Button[@Name='Bold']
${LOC_BTN_ITALIC}             //Button[@Name='Italic']

# --- Trạng thái nội bộ (gán khi chạy) ---
${EXCEL_WIN}                  ${EMPTY}
${EXCEL_HANDLE}               ${NONE}
${EXCEL_FILE}                 ${EMPTY}

*** Keywords ***
Mo Excel Voi File
    [Documentation]    Mở file bằng EXCEL.EXE (instance riêng /x), chờ cửa sổ chính + thanh công thức sẵn sàng,
    ...                tự đóng Protected View ("Enable Editing") nếu có. Lưu PID/handle để đóng đúng instance này.
    ...                Tham số: ${path} đường dẫn tuyệt đối file .xlsx.
    [Arguments]    ${path}
    File Should Exist    ${path}
    ${path}=    Normalize Path    ${path}
    ${base}=    Evaluate    __import__('os').path.splitext(__import__('os').path.basename(r'''${path}'''))[0]
    ${win}=    Replace String    ${LOC_WIN_TEMPLATE}    {BASENAME}    ${base}
    Set Suite Variable    ${EXCEL_WIN}    ${win}
    Set Suite Variable    ${EXCEL_FILE}    ${path}
    ${handle}=    Start Process    ${EXCEL_EXE}    /x    ${path}    alias=excel_${base}
    Set Suite Variable    ${EXCEL_HANDLE}    ${handle}
    FlaUILibrary.Wait Until Element Exist    ${EXCEL_WIN}    retry=${EXCEL_TIMEOUT_MO}    retry_interval=${EXCEL_RETRY_INTERVAL}
    Bo Qua Protected View
    FlaUILibrary.Wait Until Element Exist    ${EXCEL_WIN}${LOC_FORMULA_BAR}    retry=${EXCEL_TIMEOUT_MO}    retry_interval=${EXCEL_RETRY_INTERVAL}
    FlaUILibrary.Wait Until Element Exist    ${EXCEL_WIN}${LOC_NAME_BOX}    retry=${EXCEL_TIMEOUT_MO}    retry_interval=${EXCEL_RETRY_INTERVAL}

Bo Qua Protected View
    [Documentation]    Nếu có thanh Protected View thì bấm "Enable Editing" và chờ nó biến mất. Không có thì bỏ qua.
    ${found}    ${r}=    Run Keyword And Ignore Error    FlaUILibrary.Wait Until Element Exist    ${EXCEL_WIN}${LOC_BTN_ENABLE_EDITING}    retry=2x    retry_interval=0.5s
    IF    '${found}' == 'PASS'
        FlaUILibrary.Click    ${EXCEL_WIN}${LOC_BTN_ENABLE_EDITING}
        FlaUILibrary.Wait Until Element Does Not Exist    ${EXCEL_WIN}${LOC_BTN_ENABLE_EDITING}    retry=20x    retry_interval=0.5s
    END

Chon Sheet
    [Documentation]    Chọn sheet theo tên bằng cách bấm tab sheet. Tham số: ${name} tên sheet (vd TestCases).
    ...                Lưu ý: tab phải đang hiển thị trên thanh tab (workbook ít sheet).
    [Arguments]    ${name}
    ${loc}=    Replace String    ${LOC_SHEET_TAB_TEMPLATE}    {SHEET}    ${name}
    FlaUILibrary.Wait Until Element Exist    ${EXCEL_WIN}${loc}    retry=20x    retry_interval=0.5s
    FlaUILibrary.Click    ${EXCEL_WIN}${loc}
    Sleep    ${EXCEL_SETTLE}

Chon O
    [Documentation]    Chọn ô theo địa chỉ (vd B2) qua Name Box: bấm vào Name Box, gõ địa chỉ, Enter.
    [Arguments]    ${ref}
    FlaUILibrary.Click    ${EXCEL_WIN}${LOC_NAME_BOX}
    FlaUILibrary.Press Key    s'CTRL+A'
    FlaUILibrary.Press Key    t'${ref}'
    FlaUILibrary.Press Key    s'ENTER'
    Sleep    ${EXCEL_SETTLE}

Nhap Gia Tri O
    [Documentation]    Chọn ô ${ref} rồi gõ ${text} và Enter (ghi đè nội dung cũ). Có phím DELETE trước Enter để
    ...                loại gợi ý AutoComplete của Excel. Văn bản bắt đầu bằng "=" sẽ thành công thức.
    [Arguments]    ${ref}    ${text}
    Chon O    ${ref}
    FlaUILibrary.Press Key    t'${text}'
    FlaUILibrary.Press Key    s'DELETE'
    FlaUILibrary.Press Key    s'ENTER'
    Sleep    ${EXCEL_SETTLE}

Lay Gia Tri O
    [Documentation]    Chọn ô ${ref} và trả về nội dung đọc từ Formula Bar (công thức/giá trị gốc, không phải
    ...                chuỗi hiển thị đã định dạng). Ô trống trả về chuỗi rỗng.
    [Arguments]    ${ref}
    Chon O    ${ref}
    ${value}=    FlaUILibrary.Get Text From Textbox    ${EXCEL_WIN}${LOC_FORMULA_BAR}
    RETURN    ${value}

In Dam
    [Documentation]    Bật/tắt in đậm cho ô ${ref} bằng Ctrl+B (toggle). CHƯA kiểm chứng trạng thái tự động.
    [Arguments]    ${ref}
    Chon O    ${ref}
    FlaUILibrary.Press Key    s'CTRL+B'
    Sleep    ${EXCEL_SETTLE}

In Nghieng
    [Documentation]    Bật/tắt in nghiêng cho ô ${ref} bằng Ctrl+I (toggle). CHƯA kiểm chứng trạng thái tự động.
    [Arguments]    ${ref}
    Chon O    ${ref}
    FlaUILibrary.Press Key    s'CTRL+I'
    Sleep    ${EXCEL_SETTLE}

Luu File
    [Documentation]    Ctrl+S, chờ cho tới khi file trên đĩa được ghi (mtime đổi); tự xử lý hộp thoại
    ...                "Keep format"/tương thích nếu xuất hiện.
    ${before}=    Get Modified Time    ${EXCEL_FILE}    epoch
    FlaUILibrary.Press Key    s'CTRL+S'
    Wait Until Keyword Succeeds    30x    0.5s    Xac Nhan File Da Luu    ${before}

Xac Nhan File Da Luu
    [Arguments]    ${before}
    Bam Hop Thoai Giu Dinh Dang Neu Co
    ${now}=    Get Modified Time    ${EXCEL_FILE}    epoch
    Should Be True    ${now} > ${before}    File chưa được ghi sau Ctrl+S

Bam Hop Thoai Giu Dinh Dang Neu Co
    [Documentation]    Nếu hộp thoại Microsoft Excel (keep format) đang hiện thì bấm Yes/Keep.
    ${found}    ${r}=    Run Keyword And Ignore Error    FlaUILibrary.Element Should Exist    ${EXCEL_WIN}${LOC_DIALOG_EXCEL}${LOC_DLG_BTN_KEEP_FORMAT}
    IF    '${found}' == 'PASS'
        FlaUILibrary.Click    ${EXCEL_WIN}${LOC_DIALOG_EXCEL}${LOC_DLG_BTN_KEEP_FORMAT}
    END

Dong Excel
    [Documentation]    Đóng instance Excel do keyword Mo Excel Voi File mở, không để lại EXCEL.EXE.
    ...                ${luu}=False (mặc định): chọn "Don't Save" nếu Excel hỏi lưu; ${luu}=True: chọn "Save".
    ...                Nếu quá hạn mà tiến trình chưa thoát thì kết thúc tiến trình (chỉ PID do mình mở).
    [Arguments]    ${luu}=${FALSE}
    IF    $EXCEL_HANDLE is None    RETURN
    ${running}=    Is Process Running    ${EXCEL_HANDLE}
    IF    not ${running}    RETURN
    ${ok}    ${r}=    Run Keyword And Ignore Error    FlaUILibrary.Close Window    ${EXCEL_WIN}
    ${btn}=    Set Variable If    ${luu}    ${LOC_DLG_BTN_SAVE}    ${LOC_DLG_BTN_DONT_SAVE}
    ${ask}    ${r}=    Run Keyword And Ignore Error    FlaUILibrary.Wait Until Element Exist    ${EXCEL_WIN}${LOC_DIALOG_EXCEL}${btn}    retry=6x    retry_interval=0.5s
    IF    '${ask}' == 'PASS'
        FlaUILibrary.Click    ${EXCEL_WIN}${LOC_DIALOG_EXCEL}${btn}
    END
    ${res}=    Run Keyword And Ignore Error    Wait For Process    ${EXCEL_HANDLE}    timeout=20s
    ${running}=    Is Process Running    ${EXCEL_HANDLE}
    IF    ${running}
        Log    Excel không tự thoát, kết thúc tiến trình do mình khởi chạy.    WARN
        Terminate Process    ${EXCEL_HANDLE}    kill=True
    END
    Set Suite Variable    ${EXCEL_HANDLE}    ${NONE}
