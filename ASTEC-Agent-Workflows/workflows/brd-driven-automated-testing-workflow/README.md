# BRD-driven automated testing workflow

Agent Workflow tự động hóa quá trình **thiết kế test case, sinh test script, thực thi kiểm thử và phân tích kết quả** dựa trên yêu cầu nghiệp vụ của khách hàng.

## Nguyên tắc

- **Expected result được xác định từ BRD, Specification và Business Rules đã xác nhận**, không dựa trên hành vi hiện tại của source code. Nếu source code khác với tài liệu, đó là defect cần ghi nhận, không phải lý do để sửa expected result theo source.
- Kết quả mong đợi chưa có trong tài liệu được ghi tiền tố `[CẦN XÁC NHẬN]` và chờ người duyệt.
- Con người duyệt **Approved Test Specification** trước khi sang Phase 2.

## Luồng mục tiêu

```
BRD / Specification + Project Context
│
├─ PHASE 1 – Requirement-based test design
│    1. Requirement Analysis Agent   phân tích yêu cầu và business rules
│    2. Test Design Agent            sinh test scenarios, test cases và expected results
│    3. Test Coverage Agent          kiểm tra requirement coverage và missing scenarios
│    4. Human Approval               Approved Test Specification
│
└─ PHASE 2 – Test automation & execution
     Đầu vào: Approved test cases + Source, interface & test environment
     1. Automation Feasibility Analysis
     2. Test Script Generation Agent
     3. Build & Test Execution
     4. Failure Analysis Agent
     5. Test Result & Quality Report   requirement coverage · PASS / FAIL / BLOCKED · evidence · defects
```

## Trạng thái hiện tại

| Bước trong luồng mục tiêu | Trạng thái | Ghi chú |
|---|---|---|
| Requirement Analysis Agent | Có | `analyzer.py`: trích requirement, ma trận vai trò, câu hỏi mở |
| Test Design Agent | Có | `designer.py`: sinh test case theo từng requirement |
| Test Coverage Agent | Một phần | `reviewer.py` rà soát bằng code + LLM; chưa có bước đối chiếu coverage đầy đủ theo sơ đồ |
| Human Approval | Chưa có cơ chế duyệt chính thức | Hiện xuất Excel để QA duyệt thủ công |
| Phase 2 (feasibility, script, execution, failure analysis, report) | Chưa có | Code hiện chỉ đến bước sinh test case/checklist từ spec |

## Vị trí file

Thư mục workflow này chứa code Python và cấu hình. Context và dữ liệu dùng chung nằm ngoài thư mục này, đường dẫn khai báo trong `config.yaml`.

| Nội dung | Vị trí |
|---|---|
| Code pipeline, cấu hình, test | thư mục này (`src/`, `config.yaml`, `tests/`) |
| Quy tắc thiết kế test | `../../.claude/rules/test_design_rules.md` |
| Quy ước chung, thuật ngữ | `../../../ASTEC-Context/shared/common-standards.md`, `glossary.md` |
| Test case mẫu đã duyệt | `../../templates/testcases/` |
| Spec mẫu | `../../evaluation/samples/` |
| Bộ dữ liệu vàng | `../../evaluation/golden/` |

## Cài đặt

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[docs,dev]"
# Sử dụng khi backend là api, còn nếu dùng backend là claude_cli thì bỏ qua (Thay đổi ở config.yaml)
ant auth login        # hoặc đặt biến môi trường ANTHROPIC_API_KEY
```

## Sử dụng (Phase 1 hiện có)

Chạy các lệnh từ thư mục này. Đường dẫn context và dữ liệu lấy từ `config.yaml`, không phụ thuộc thư mục chạy lệnh.

```bash
testgen preview ../../evaluation/samples/login_spec.md                # xem spec sau khi gắn ID đoạn (không tốn phí)
testgen run ../../evaluation/samples/login_spec.md --out runs/login   # chạy cả pipeline
testgen run spec.docx wireframe.png --out runs/x                      # nhiều tài liệu + ảnh wireframe
testgen export runs/login                                             # xuất lại Excel từ bundle.json (không tốn phí)
testgen eval                                                          # chạy và chấm điểm trên golden_dir (config.yaml)
pytest                                                                # test offline, không gọi API
```

Pipeline Phase 1 hiện tại (do code điều phối):

```
spec (md/docx/pdf/ảnh) ─► [1] Analyzer ─► [2] Designer (song song, mỗi requirement 1 lần gọi)
                                             ▲          │
                                             │ làm lại  ▼
                                             └── [3] Reviewer (kiểm tra bằng code + LLM, theo module)
                                                        │
                                                        ▼
                                               [4] Exporter (code thuần) ─► Excel + checklist.md
```

Nội dung một thư mục run:

| File | Nội dung |
|---|---|
| `spec_tagged.md` | spec đã gắn ID đoạn `[§3.1-p2]` |
| `analysis.json` | requirement, ma trận vai trò, câu hỏi mở (Analyzer) |
| `designs_round<N>.json` | test case sau mỗi vòng (Designer) |
| `review_round<N>.json` | finding của từng vòng (Reviewer) |
| `bundle.json` | kết quả cuối, dữ liệu đầu vào của bước xuất |
| `testcases.xlsx` | các sheet Requirements / TestCases / Checklist / Traceability / OpenQuestions / ReviewFindings |
| `usage.jsonl` | token và cache của từng lời gọi, dùng để theo dõi chi phí |

**Chạy tiếp:** khi chạy lại với cùng `--out`, các bước đã có file sẽ được bỏ qua. Muốn chạy lại bước nào thì xóa file JSON của bước đó.

### Bố trí context

```
system[0] vai trò chung + quy tắc/quy ước/thuật ngữ dùng chung   ┐ giống nhau ở mọi agent → cache
system[1] spec đã gắn ID      ◄─ cache                             ┘
user      ảnh wireframe
user      nhiệm vụ của agent  ◄─ cache (dùng chung giữa các lần gọi cùng agent)
user      đầu vào riêng của lần gọi
```

- Các agent chỉ trao nhau JSON theo `schemas.py`, không trao hội thoại.
- Designer chỉ thấy requirement đang làm, các requirement liên quan, ma trận vai trò và câu hỏi mở liên quan, không thấy test case của requirement khác.
- Reviewer dùng context mới, không thấy lập luận của Designer.
- Ma trận truy vết và checklist do code tính từ JSON.

## Tùy chỉnh

- `config.yaml`: model, effort cho từng agent, số luồng song song, số vòng rà soát, ngôn ngữ đầu ra, và các đường dẫn context/dữ liệu.
- `../../.claude/rules/test_design_rules.md`: nơi chính để cải thiện chất lượng. Khi QA lead sửa cùng một kiểu lỗi nhiều lần, hãy thêm một quy tắc vào đây.
- `../../../ASTEC-Context/shared/`: quy ước chung (`common-standards.md`) và thuật ngữ (`glossary.md`).
- `../../templates/testcases/`: 2–3 bộ test case đã được duyệt, dùng làm ví dụ cho Designer.
- `src/testgen/agents/exporter.py`: đổi cột và sheet theo mẫu của công ty.
- `server_side_fallback`: khi model từ chối trả lời, API tự chạy lại trên model dự phòng (beta). Đặt `false` nếu không muốn dùng.

## Đánh giá

- `../../evaluation/golden/`: bộ dữ liệu vàng, mỗi case gồm spec gốc và test case QA lead đã duyệt. Xem [README](../../evaluation/golden/README.md).
- Chạy lại `testgen eval` sau mỗi lần sửa prompt, quy tắc hoặc context dùng chung để biết thay đổi tốt lên hay xấu đi.
