# BRD-driven automated testing workflow

Phase 1 (sinh test case có truy vết từ BRD/spec, dừng ở cổng duyệt QA) chạy bằng plugin `testgen`:
1 orchestrator + nhiều subagent, phần tất định do `tgkit` làm.

- Cách dùng (dev, QA): [docs/guides/testgen.md](../../docs/guides/testgen.md)
- Plugin: [plugins/testgen/](../../plugins/testgen/README.md)

## Luồng tổng thể

```mermaid
flowchart TB
    IN["BRD / Specification<br/>+ Project Context (ASTEC-Context)"]

    subgraph P1["PHASE 1 · Requirement-based test design · đã có (plugin testgen)"]
        direction TB
        A["1. Requirement Analysis<br/>requirement, BR/AC có ID, ma trận vai trò, câu hỏi mở"]
        B["2. Test Design<br/>test case theo từng requirement, khai báo BR/AC được phủ"]
        C["3. Test Review<br/>rà soát theo module; finding major → làm lại"]
        D["4. Test Coverage<br/>code tính BR/AC chưa phủ + subagent tìm scenario còn thiếu"]
        E["5. Human Approval<br/>QA duyệt trên Excel"]
        A --> B --> C --> D --> E
    end

    subgraph P2["PHASE 2 · Test automation & execution · dự kiến, chưa có"]
        direction TB
        F["1. Automation Feasibility Analysis"]
        G["2. Test Script Generation"]
        H["3. Build & Test Execution"]
        I["4. Failure Analysis"]
        J["5. Test Result & Quality Report<br/>coverage · PASS / FAIL / BLOCKED · evidence · defects"]
        F --> G --> H --> I --> J
    end

    AP[("approved_spec_v&lt;n&gt;.json<br/>Approved Test Specification")]

    IN --> A
    E --> AP
    AP -.->|đầu vào| F

    classDef todo stroke-dasharray: 5 5,fill:#f5f5f5,color:#666
    class P2,F,G,H,I,J todo
```

## Phase 1 chi tiết

### Một spec

```mermaid
flowchart LR
    P["tgkit prepare<br/>gắn ID đoạn, tạo context"] --> AN["analysis<br/>requirement-analyst"]
    AN --> D0["design r0<br/>test-designer, mỗi requirement một task"]
    D0 --> R0{"review r0<br/>test-reviewer theo module<br/>+ kiểm tự động"}
    R0 -- "có finding major" --> RD{"đã đạt max_review_rounds?"}
    RD -- "chưa" --> DN["design r+1<br/>chỉ requirement có finding major"]
    DN --> R0N["review r+1<br/>chỉ module bị ảnh hưởng"]
    R0N -- "có finding major" --> RD
    R0N -- "hết major" --> CV
    RD -- "rồi, còn major" --> CV
    R0 -- "không còn major" --> CV["coverage<br/>code tính BR/AC chưa phủ<br/>+ coverage-analyst tìm scenario thiếu"]
    CV --> BD["bundle.json"]
    BD --> AW(["await_approval<br/>tự xuất testcases.xlsx"])

    classDef sub fill:#e8f1fb,stroke:#3b78c4
    classDef code fill:#fff7e6,stroke:#c98a1b
    class AN,D0,DN,R0,R0N,CV sub
    class P,RD,BD code
```

Màu xanh là bước có subagent (LLM). Màu cam là bước do code (`tgkit`) làm.

### Project nhiều spec

```mermaid
flowchart LR
    Y["project.yaml"] --> S1["spec LOGIN<br/>luồng một spec"]
    Y --> S2["spec BOOKING<br/>luồng một spec"]
    S1 --> W{"mọi spec xong?"}
    S2 --> W
    W -- "có spec lỗi" --> PT(["partial: báo lỗi,<br/>các spec khác vẫn giữ kết quả"])
    W -- "xong, ≥ 2 spec" --> SC["spec-consolidator<br/>liên kết chéo, luồng E2E,<br/>mâu thuẫn, trùng lặp"]
    W -- "xong, 1 spec" --> M
    SC --> M["gộp bằng code<br/>+ xung đột vai trò giữa spec"]
    M --> BP["bundle.json cấp project"]
    BP --> AW(["await_approval"])

    classDef sub fill:#e8f1fb,stroke:#3b78c4
    classDef code fill:#fff7e6,stroke:#c98a1b
    class S1,S2,SC sub
    class W,M,BP code
```

Các spec chạy song song; task của mọi spec gom chung và không quá `max_parallel` task mỗi lượt.

### Cổng duyệt (QA)

```mermaid
flowchart LR
    X["testcases.xlsx<br/>QA điền cột màu vàng"] --> IM["tgkit import<br/>đọc kết quả duyệt"]
    IM -- "lỗi theo dòng" --> X
    IM --> CK{"tgkit approve --check<br/>6 điều kiện duyệt"}
    CK -- "còn điều kiện chưa đạt" --> EX["tgkit export<br/>xuất lại Excel đã điền sẵn"]
    EX --> X
    CK -- "đạt hết" --> AP["tgkit approve --by &lt;tên&gt;"]
    AP --> V(["approved/approved_spec_v&lt;n&gt;.json<br/>+ .xlsx + checklist"])
```

Điều kiện duyệt (`--check`): đã import và kết quả AI không đổi sau lần import; mọi spec chạy xong; không còn
case chưa duyệt hoặc "Cần sửa", và có case được duyệt; case đã duyệt không còn `[CẦN XÁC NHẬN]`; mọi câu hỏi mở
có trả lời; gap major được xử lý.

## Nguyên tắc (áp dụng cho cả hai phase)

- **Expected result lấy từ BRD, Specification và Business Rules đã xác nhận**, không lấy từ hành vi hiện tại của source code.
  Nếu source khác tài liệu, đó là defect cần ghi nhận, không phải lý do sửa expected result theo source.
- Chỗ chưa có trong tài liệu được ghi `[CẦN XÁC NHẬN]` và tạo câu hỏi mở. Test case còn tiền tố này không được duyệt.
- Con người duyệt **Approved Test Specification** trước khi sang Phase 2. Phase 2 chỉ đọc file đã duyệt.
- Điều phối luồng bằng code, không bằng LLM. LLM chỉ làm các bước cần phán đoán, mỗi subagent một nhiệm vụ hẹp,
  các bước trao nhau bằng JSON có schema.

## Chú thích thuật ngữ

### Tham số cấu hình

Nằm trong [agentic/config.yaml](agentic/config.yaml). Mỗi lần chạy `tgkit` đọc file này; sửa xong, lần `next` tiếp theo có hiệu lực.
Muốn dùng file khác: `tgkit --config <đường dẫn> next <run>`.

| Tham số | Ý nghĩa | Ảnh hưởng khi đổi |
|---|---|---|
| `max_review_rounds` (mặc định 2) | Số lần **làm lại tối đa**. Test-reviewer rà soát tối đa `max_review_rounds + 1` lượt (r0, r1, r2). Mỗi lượt có finding major thì designer làm lại đúng các requirement đó | Tăng: thêm thời gian và chi phí, có thể bớt finding major. Đặt 0: không làm lại, finding major vẫn được đưa ra cổng duyệt |
| `max_parallel` (mặc định 4) | Số task tối đa trong **một lượt** giao cho subagent chạy song song (cả project cộng lại) | Tăng: nhanh hơn, nhưng tốn nhiều lượt gọi đồng thời hơn |
| `max_task_failures` (mặc định 3) | Một task bị `tgkit accept` từ chối bấy nhiêu lần liên tiếp thì `next` dừng với `error` | Tăng: thử lại nhiều hơn trước khi dừng. Sau khi sửa nguyên nhân, chạy `tgkit reset <run>` để đếm lại |
| `output_language` | Ngôn ngữ cho mọi trường văn bản người đọc (`vi`) | Nên chạy lại run từ đầu sau khi đổi, để kết quả đồng nhất |
| `agents_dir`, `rules_file`, `shared_dir`, `testcases_dir`, `schemas_dir` | Đường dẫn tới chỉ dẫn subagent, quy tắc thiết kế, context dùng chung, ví dụ test case, JSON Schema | Đổi đường dẫn khi chuyển thư mục. Sửa nội dung file thì không cần đổi config |

Hiệu chỉnh khác, không nằm trong `config.yaml`:

| Muốn đổi | Sửa ở đâu |
|---|---|
| Cách subagent phân tích, thiết kế, rà soát, tìm scenario thiếu | `plugins/testgen/agents/<agent>.md` |
| `effort` (mức suy luận) của từng subagent | Dòng `effort:` trong frontmatter của file agent (giống `effort` trong `legacy/config.yaml`) |
| Quy tắc thiết kế test dùng chung (BVA, EP, mức độ finding...) | `plugins/testgen/references/test_design_rules.md` |
| Quy ước chung, thuật ngữ, context dự án | `ASTEC-Context/` (`shared/`, `projects/`); context riêng của một project khai báo trong `project.yaml` (`context_files`) |
| Mã spec, file spec, phụ thuộc giữa spec | `project.yaml` (xem `evaluation/samples/project_sample.yaml`) |
| Quyết định của QA cho một gap, trả lời câu hỏi mở, trạng thái từng test case | Excel `testcases.xlsx` (các cột màu vàng), rồi `tgkit import` |
| Mức độ `major`/`minor`, loại gap, loại finding | Mã nguồn `agentic/tgkit/schemas.py` (enum cố định, không đổi bằng cấu hình) |

### Thuật ngữ

| Thuật ngữ | Ý nghĩa |
|---|---|
| **Spec** | Một tài liệu đặc tả (BRD, Specification) đầu vào. Mỗi spec có mã (`LOGIN`, `BOOKING`...) gắn vào mọi ID |
| **Đoạn spec (`§...`)** | Đơn vị trích dẫn của spec: `tgkit prepare` gắn ID cho từng đoạn (vd `§3.1-p2`). Mỗi requirement và test case phải trỏ về đoạn nguồn |
| **Run** | Thư mục chứa toàn bộ kết quả của một lần chạy: `manifest.json`, `work/`, `bundle.json`, `testcases.xlsx`... |
| **Project** | Nhiều spec được chạy chung theo một `project.yaml`, kết quả gộp thành một `bundle.json` và một Excel |
| **Task** | Một việc giao cho một subagent (vd phân tích một spec, thiết kế một requirement, rà soát một module) |
| **Input pack** | File JSON `work/in/<task>.json` chứa mọi dữ liệu subagent cần. Mọi thay đổi đầu vào đều đổi pack, nên task đó chạy lại |
| **Output** | File JSON subagent ghi vào `work/out/<task>.json`. `tgkit accept` kiểm schema và hợp đồng; đạt thì chuyển sang `work/accepted/` |
| **Dispatch** | Lượt `tgkit next` trả về danh sách task (không quá `max_parallel`) để orchestrator giao cho subagent |
| **Review round (vòng rà soát)** | Một lượt test-reviewer chạy trên các module; vòng r0 là lượt đầu tiên |
| **BR / AC** | Business rule (quy tắc nghiệp vụ, ràng buộc dữ liệu) và acceptance criteria (tiêu chí chấp nhận) của một requirement. Mỗi BR/AC có ID riêng và test case phải khai báo phủ những ID này |
| **Finding** | Vấn đề reviewer ghi nhận về test case của một requirement: thiếu phủ, trùng, mơ hồ, sai expected result... |
| **Finding major** | Finding mà bỏ qua có thể để lọt lỗi hoặc gây hiểu sai. Finding major kích hoạt làm lại (tối đa `max_review_rounds`). Còn lại là **minor** |
| **Gap** | Chỗ hổng phát hiện trong coverage. Hai loại: do **code** tính (BR/AC chưa phủ, đoạn spec không được requirement nào trỏ tới, vai trò vừa được phép vừa bị cấm giữa các spec) và do **LLM** tìm (scenario còn thiếu, luồng E2E, mâu thuẫn hoặc trùng lặp giữa các spec) |
| **Gap major** | Gap cần QA quyết định trước khi duyệt. Gap do code tính chỉ hết khi thật sự có test case phủ, hoặc QA chọn "Chấp nhận bỏ qua". Gap do LLM tìm cần QA quyết định |
| **Liên kết chéo (cross link)** | Hai requirement ở hai spec khác nhau có ảnh hưởng lẫn nhau (dữ liệu hoặc quyền) |
| **Consolidation** | Bước đối chiếu giữa các spec của một project, do `testgen:spec-consolidator` làm. Chỉ chạy khi có từ hai spec trở lên |
| **`partial`** | Trạng thái project khi có spec lỗi nhưng các spec khác đã xong. Sửa nguyên nhân, `tgkit reset`, rồi `next` lại |
| **`await_approval`** | Trạng thái cuối của Phase 1: `bundle.json` và `testcases.xlsx` đã sẵn sàng, chờ QA |
| **`[CẦN XÁC NHẬN]`** | Tiền tố trong expected result khi tài liệu chưa nói rõ. Test case còn tiền tố này không được duyệt; tương ứng có một câu hỏi mở |
| **Câu hỏi mở (open question)** | Điều tài liệu chưa rõ, AI ghi lại để BA trả lời trong sheet OpenQuestions |
| **Trạng thái duyệt** | Cột QA điền cho mỗi test case: Đã duyệt, Cần sửa hoặc Loại bỏ. Xóa dòng trong Excel được coi là Loại bỏ |
| **Approved Test Specification** | File `approved/approved_spec_v<n>.json`: kết quả đã được người duyệt, đầu vào của Phase 2. Không bao giờ bị ghi đè; mỗi lần duyệt lại có nội dung khác tạo version mới |

## Trạng thái

| Bước | Trạng thái | Thực hiện |
|---|---|---|
| Requirement Analysis | Có | `testgen:requirement-analyst` (LLM); ID và kiểm tra do `tgkit` |
| Test Design | Có | `testgen:test-designer`, mỗi requirement một task |
| Test Review | Có | `testgen:test-reviewer` theo module; `tgkit` tự kiểm thêm (ID, phủ, trích dẫn) |
| Test Coverage | Có | `tgkit` tính BR/AC chưa phủ; `testgen:coverage-analyst` tìm scenario còn thiếu |
| Chạy nhiều spec | Có | `tgkit` gom task, `testgen:spec-consolidator`, gộp kết quả |
| Human Approval | Có | Excel, `tgkit import / approve`; Approved Test Specification có version |
| Phase 2 | Chưa có | Đầu vào sẽ là `approved/approved_spec_v<n>.json` |

## Thư mục

| Thư mục | Nội dung |
|---|---|
| [agentic/](agentic/README.md) | `tgkit`: trạng thái run, input pack, kiểm output subagent, coverage, Excel, cổng duyệt, eval |
| [legacy/](legacy/README.md) | Pipeline Python cũ (do code điều phối), đã đóng băng. Dùng làm baseline so sánh |

Kế hoạch chuyển đổi và kết quả từng giai đoạn: [docs/plans/testgen-agentic-plan.md](../../docs/plans/testgen-agentic-plan.md)
