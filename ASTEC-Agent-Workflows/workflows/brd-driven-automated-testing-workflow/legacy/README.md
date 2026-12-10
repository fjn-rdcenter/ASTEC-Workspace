# BRD-driven automated testing workflow

> **Đóng băng (legacy).** Đây là pipeline Python cũ, do code điều phối. Chỉ dùng để đối chiếu và làm baseline. Bộ agent mới (plugin `testgen`) xem kế hoạch: [testgen-agentic-plan.md](../../../docs/plans/testgen-agentic-plan.md). Chạy mọi lệnh bên dưới từ thư mục `legacy/`.

Agent Workflow tự động hóa quá trình **thiết kế test case, sinh test script, thực thi kiểm thử và phân tích kết quả** dựa trên yêu cầu nghiệp vụ của khách hàng.

## Nguyên tắc

- **Expected result được xác định từ BRD, Specification và Business Rules đã xác nhận**, không dựa trên hành vi hiện tại của source code. Nếu source code khác với tài liệu, đó là defect cần ghi nhận, không phải lý do để sửa expected result theo source.
- Kết quả mong đợi chưa có trong tài liệu được ghi tiền tố `[CẦN XÁC NHẬN]` và chờ người duyệt. Test case còn tiền tố này không được duyệt.
- Con người duyệt **Approved Test Specification** trước khi sang Phase 2. Phase 2 chỉ đọc file đã duyệt.
- Điều phối luồng bằng code, không bằng LLM. LLM chỉ làm các bước cần phán đoán, mỗi agent một nhiệm vụ hẹp, các agent trao nhau JSON.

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

| Bước trong luồng mục tiêu | Trạng thái | Thực hiện |
|---|---|---|
| Requirement Analysis Agent | Có | `agents/analyzer.py`: requirement, BR/AC có ID, ma trận vai trò, câu hỏi mở |
| Test Design Agent | Có | `agents/designer.py`: test case theo từng requirement, khai báo BR/AC được phủ (`covers`); `agents/reviewer.py` rà soát và yêu cầu làm lại |
| Test Coverage Agent | Có | `checks.compute_coverage` (code) và `agents/coverage.py` (LLM, tìm scenario còn thiếu) |
| Human Approval | Có | `review.py`: duyệt trên Excel, `testgen import`, `testgen approve`, Approved Test Specification có version |
| Chạy nhiều spec | Có | `project.py`: chạy song song theo `project.yaml`, gộp kết quả, `agents/consolidator.py` tìm quan hệ giữa các spec |
| Phase 2 (feasibility, script, execution, failure analysis, report) | Chưa có | Đầu vào sẽ là `approved/approved_spec_v<n>.json` |

## Vị trí file

Thư mục workflow này chứa code Python và cấu hình. Context và dữ liệu dùng chung nằm ngoài thư mục này, đường dẫn khai báo trong `config.yaml`.

| Nội dung | Vị trí |
|---|---|
| Code pipeline, cấu hình, test | thư mục này (`src/`, `config.yaml`, `tests/`) |
| Quy tắc thiết kế test | `../../../plugins/testgen/references/test_design_rules.md` |
| Quy ước chung, thuật ngữ | `../../../../ASTEC-Context/shared/common-standards.md`, `glossary.md` |
| Test case mẫu đã duyệt | `../../../templates/testcases/` |
| Spec mẫu, project mẫu | `../../../evaluation/samples/` (`project_sample.yaml`) |
| Bộ dữ liệu vàng | `../../../evaluation/golden/` |

## Cài đặt

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[docs,dev]"
```

Bộ chạy (`backend` trong `config.yaml`):

| backend | Cần gì | Ghi chú |
|---|---|---|
| `claude_cli` (đang dùng) | Claude Code đã đăng nhập, lệnh `claude` có trong PATH | Dùng để thử nghiệm, không cần API key. Mỗi lời gọi chạy một tiến trình `claude -p` (khoảng 1–2 phút). Không hỗ trợ ảnh wireframe, không điều khiển được prompt caching. |
| `api` | `ANTHROPIC_API_KEY` hoặc `ant auth login` | Đầy đủ tính năng: ảnh, prompt caching, fallback phía server. Nên dùng khi chạy nhiều spec. |

## Sử dụng

Chạy các lệnh từ thư mục này. Đường dẫn context và dữ liệu lấy từ `config.yaml`, không phụ thuộc thư mục chạy lệnh.

### Một spec

```bash
testgen preview ../../../evaluation/samples/login_spec.md                # xem spec sau khi gắn ID đoạn (không gọi LLM)
testgen run ../../../evaluation/samples/login_spec.md --out runs/login   # chạy Phase 1
testgen run spec.docx wireframe.png --out runs/x                      # nhiều tài liệu + ảnh (ảnh cần backend api)
```

### Nhiều spec (project)

```bash
testgen project ../../../evaluation/samples/project_sample.yaml --out runs/sample
```

`project.yaml` khai báo danh sách spec, mã spec và context dự án:

```yaml
name: booking-portal
spec_concurrency: 2              # tùy chọn; mặc định lấy từ config.yaml
context_files:                   # tùy chọn: tổng quan hệ thống, vai trò chung, quy ước riêng của dự án
  - ../../../ASTEC-Context/projects/<project>/overview.md
specs:
  - id: LOGIN                    # chữ HOA/số, 2–16 ký tự, bắt đầu bằng chữ
    files: [specs/login.md]
  - id: BOOKING
    files: [specs/booking.docx]
    depends_on: [LOGIN]          # tùy chọn: gợi ý cho Consolidation Agent
```

- Mỗi spec chạy pipeline riêng trong `runs/<project>/specs/<ID>/`. Mã spec được gắn vào mọi ID (`REQ-LOGIN-AUTH-001`, `TC-LOGIN-AUTH-001-01`, `§LOGIN.3.1-p2`, `Q-LOGIN-001`), nên kết quả gộp không bị trùng ID.
- Nội dung `context_files` được đưa vào phần context dùng chung của mọi agent, giúp các spec dùng cùng vai trò và thuật ngữ.
- Một spec lỗi không làm dừng spec khác. Project khi đó ở trạng thái `partial` và cổng duyệt sẽ chặn. Chạy lại cùng `--out` để thử lại: spec đã xong được bỏ qua.
- Sau khi các spec xong, code gộp kết quả và **Consolidation Agent** (1 lời gọi) tìm requirement liên quan giữa các spec, luồng E2E chưa được kiểm, mâu thuẫn và trùng lặp giữa các spec. Code cũng báo các trường hợp một hành động vừa được phép (ở spec này) vừa bị cấm (ở spec khác) cho cùng vai trò.
- Duyệt ở cấp project: dùng `runs/<project>/testcases.xlsx` và các lệnh `import` / `approve` với thư mục `runs/<project>`.
- Số lời gọi LLM đồng thời của cả tiến trình bị giới hạn bởi `max_parallel_calls`, dù chạy bao nhiêu spec.

### Duyệt (Human Approval)

```bash
# 1. QA mở <run>/testcases.xlsx, điền các cột màu vàng, lưu file
testgen import runs/login                 # đọc kết quả duyệt; file có lỗi thì báo theo dòng và không import gì
testgen approve runs/login --check        # liệt kê điều kiện chưa đạt
testgen export runs/login                 # (nếu chưa đạt) xuất lại Excel, giữ phần đã duyệt, QA làm tiếp rồi import lại
testgen approve runs/login --by "Tên QA"  # tạo runs/login/approved/approved_spec_v1.json (+ .xlsx, checklist)
```

Những gì QA làm trên Excel:

| Sheet | Cột cần điền | Ghi chú |
|---|---|---|
| TestCases | Trạng thái duyệt: `Đã duyệt` / `Loại bỏ` / `Cần sửa`; Ghi chú QA lead | Được sửa nội dung case (bước, dữ liệu, kết quả mong đợi, Phủ (BR/AC)...) và thêm dòng case mới với TC ID mới. Xóa một dòng được tính là `Loại bỏ`. Các bước viết theo dạng `1. hành động  → mong đợi`. |
| OpenQuestions | Trả lời (BA) | |
| Coverage | Quyết định QA: `Chấp nhận bỏ qua` / `Đã bổ sung TC`; Ghi chú QA | Bắt buộc với gap mức major |

Điều kiện để `approve` tạo được bản duyệt:

1. Đã import, và `bundle.json` không đổi kể từ lần import. Nếu pipeline chạy lại, phải xuất lại Excel và duyệt lại. Khi xuất lại, chỉ giữ trạng thái duyệt của những case có nội dung không đổi.
2. Mọi spec trong project đã chạy xong.
3. Không còn case `Chưa duyệt` hoặc `Cần sửa`. Có ít nhất một case được duyệt.
4. Case đã duyệt không còn `[CẦN XÁC NHẬN]`.
5. Mọi câu hỏi mở đã có trả lời.
6. Coverage được **tính lại trên tập case đã duyệt**. Gap major phải được xử lý:
   - BR/AC chưa có case phủ: chỉ hết khi thật sự có case đã duyệt phủ, hoặc QA chọn `Chấp nhận bỏ qua`. Chọn `Đã bổ sung TC` mà không thêm case thì vẫn bị chặn.
   - Gap do LLM tìm (scenario thiếu, luồng E2E, mâu thuẫn giữa các spec) hoặc xung đột vai trò: cần có quyết định QA.

Bản duyệt không bao giờ bị ghi đè. Duyệt lại khi có thay đổi sẽ tạo `v2`, `v3`... Duyệt lại khi không có thay đổi thì không tạo version mới.

### Lệnh khác

```bash
testgen export runs/login     # xuất lại Excel/checklist từ JSON (không gọi LLM)
testgen eval                  # chạy và chấm điểm trên golden_dir (config.yaml)
pytest                        # test offline, không gọi LLM
```

## Pipeline Phase 1 (do code điều phối)

```
spec (md/docx/pdf/ảnh)
  └─► [1] Analyzer ─► [2] Designer (song song, mỗi requirement 1 lần gọi)
                          ▲          │
                          │ làm lại  ▼
                          └── [3] Reviewer (kiểm tra bằng code + LLM, theo module)
                                     │   code: đủ 5 loại test, mọi BR/AC có case phủ, ID, truy vết
                                     ▼
                              [4] Coverage (code tính ma trận + LLM tìm scenario còn thiếu)
                                     ▼
                              [5] Exporter (code) ─► testcases.xlsx + checklist.md
                                     ▼
                              [6] Human Approval (Excel ─► import ─► approve) ─► approved_spec_v<n>.json

Project: chạy [1]–[4] cho từng spec song song ─► gộp + Consolidation Agent ─► [5] ─► [6]
```

**ID do code đánh, không giao cho LLM:**

- BR/AC: `BR-<phần sau REQ->-<n>`, `AC-...-<n>`.
- Prefix mã spec được gắn vào mọi ID.
- ID test case sai dạng hoặc trùng nhau được cấp số mới.
- ID của gap suy ra từ đối tượng bị thiếu, ví dụ `GAP-AC-AUTH-001-2`, nên ổn định giữa các lần tính.

**Chạy lại (manifest.json):** mỗi bước ghi hash đầu vào gồm spec, context dùng chung, prompt của agent, model, effort và kết quả bước trước. Khi chạy lại cùng `--out`:

- Bước đã xong và có đầu vào không đổi được bỏ qua.
- Sửa spec, `test_design_rules.md` hoặc prompt thì bước bị ảnh hưởng và các bước sau tự chạy lại.
- Muốn ép chạy lại một bước thì xóa file JSON của bước đó.
- Nếu `testcases.xlsx` bị sửa sau lần xuất trước mà chưa import, file được sao lưu thành `testcases.<thời gian>.bak.xlsx` trước khi ghi đè.

Nội dung một thư mục run:

| File | Nội dung |
|---|---|
| `manifest.json` | trạng thái run (`running` / `done` / `failed` / `partial`), hash đầu vào từng bước |
| `spec_tagged.md` | spec đã gắn ID đoạn `[§3.1-p2]` |
| `analysis.json` | requirement (BR/AC có ID), ma trận vai trò, câu hỏi mở (Analyzer) |
| `designs_round<N>.json` | test case sau mỗi vòng (Designer) |
| `review_round<N>.json` | finding của từng vòng (Reviewer) |
| `designs_final.json`, `findings.json` | kết quả sau vòng rà soát |
| `coverage.json` | thống kê coverage và gap (Coverage) |
| `bundle.json` | kết quả cuối của AI, dữ liệu đầu vào của bước xuất và bước duyệt |
| `testcases.xlsx` | Summary / Requirements / TestCases / Checklist / Traceability / Coverage / OpenQuestions / ReviewFindings |
| `review.json`, `reviewed_bundle.json` | kết quả duyệt đã import, bộ test case sau khi QA sửa (`bundle.json` giữ nguyên) |
| `review_log.jsonl` | lịch sử các lần import: case thêm / sửa / xóa, số lượng theo trạng thái |
| `approved/approved_spec_v<n>.json` | **Approved Test Specification**: case đã duyệt, câu trả lời, coverage, quyết định gap, người duyệt, hash nội dung |
| `usage.jsonl` | token, cache và chi phí của từng lời gọi |
| `specs/<ID>/`, `consolidation.json` | (chỉ ở run project) run của từng spec, kết quả Consolidation Agent |

### Bố trí context

```
system[0] vai trò chung + quy tắc/quy ước/thuật ngữ dùng chung + project context   ┐ giống nhau ở mọi agent → cache
system[1] spec đã gắn ID      ◄─ cache (Consolidation Agent không có phần này)       ┘
user      ảnh wireframe
user      nhiệm vụ của agent  ◄─ cache (dùng chung giữa các lần gọi cùng agent)
user      đầu vào riêng của lần gọi
```

- Các agent chỉ trao nhau JSON theo `schemas.py`, không trao hội thoại.
- Designer chỉ thấy requirement đang làm, các requirement liên quan, ma trận vai trò và câu hỏi mở liên quan, không thấy test case của requirement khác.
- Reviewer dùng context mới, không thấy lập luận của Designer.
- Coverage Agent chỉ tìm phần cần phán đoán. Phần đếm được (BR/AC chưa phủ, đoạn spec không được trích dẫn) do code tính.
- Consolidation Agent nhận bản rút gọn requirement của các spec, không nhận toàn văn spec.
- Ma trận truy vết, coverage và checklist do code tính từ JSON.

## Tùy chỉnh

- `config.yaml`: backend, model, effort cho từng agent (`analyzer`, `designer`, `reviewer`, `coverage`, `consolidator`), số lời gọi song song (`designer_concurrency`, `max_parallel_calls`), số spec chạy song song (`spec_concurrency`), số vòng rà soát, ngôn ngữ đầu ra, đường dẫn context/dữ liệu.
- `../../../plugins/testgen/references/test_design_rules.md`: nơi chính để cải thiện chất lượng. Khi QA lead sửa cùng một kiểu lỗi nhiều lần, hãy thêm một quy tắc vào đây.
- `../../../../ASTEC-Context/shared/`: quy ước chung (`common-standards.md`) và thuật ngữ (`glossary.md`).
- `../../../templates/testcases/`: 2–3 bộ test case đã được duyệt, dùng làm ví dụ cho Designer.
- `src/testgen/agents/exporter.py`: đổi cột và sheet theo mẫu của công ty. Các cột QA điền được `review.py` đọc theo tên cột; đổi tên cột thì sửa các hằng số `COL_*`.
- `server_side_fallback` (chỉ backend `api`): khi model từ chối trả lời, API tự chạy lại trên model dự phòng (beta). Đặt `false` nếu không muốn dùng.

## Đánh giá

- `../../../evaluation/golden/`: bộ dữ liệu vàng, mỗi case gồm spec gốc và test case QA lead đã duyệt. Xem [README](../../../evaluation/golden/README.md).
- Chạy lại `testgen eval` sau mỗi lần sửa prompt, quy tắc hoặc context dùng chung để biết thay đổi tốt lên hay xấu đi.

## Giới hạn hiện tại

- Gap do Coverage/Consolidation Agent tìm ra chỉ được báo cáo, chưa tự sinh test case bổ sung. QA thêm case trong Excel hoặc chọn `Chấp nhận bỏ qua`.
- Duyệt qua Excel và lệnh dòng lệnh, chưa có giao diện web hay đồng bộ Jira/Xray.
- Với backend `claude_cli`, mỗi lời gọi là một tiến trình `claude` riêng nên chậm hơn backend `api` và tốn tài nguyên máy. Nên giữ `max_parallel_calls` thấp (2–4).