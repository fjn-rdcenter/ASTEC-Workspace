# tgkit: phần tất định của plugin `testgen`

Orchestrator (`/testgen:brd-test-design`) gọi `tgkit` để biết bước tiếp theo và để kiểm output của subagent.
Subagent chỉ làm phần cần phán đoán. Trạng thái, đánh ID, kiểm tra tự động, coverage và gộp kết quả do `tgkit` làm.
Hướng dẫn sử dụng: [docs/guides/testgen.md](../../../docs/guides/testgen.md). Kế hoạch: [docs/plans/testgen-agentic-plan.md](../../../docs/plans/testgen-agentic-plan.md).

## Cài đặt

```bash
cd ASTEC-Agent-Workflows
python -m venv .venv
.venv/Scripts/python -m pip install -e "workflows/brd-driven-automated-testing-workflow/agentic[docs,dev]"
```

## Lệnh

Mọi lệnh in một object JSON ra stdout.

| Lệnh | Việc |
|---|---|
| `tgkit prepare <spec...> --out <run> [--spec-id X] [--context-file f]` | Gắn ID đoạn spec, tạo `context/shared.md` (quy tắc thiết kế test + quy ước + thuật ngữ + context dự án), chép ảnh vào `inputs/` |
| `tgkit next <run>` | Chạy mọi bước code có thể chạy, rồi trả việc tiếp theo: `dispatch` (task cho subagent), `await_approval` (kèm tình trạng duyệt; tự xuất Excel nếu chưa có hoặc `bundle.json` đã đổi), `approved` (bản duyệt mới nhất còn khớp `bundle.json`), hoặc `error` |
| `tgkit accept <run> <task_id>` | Kiểm output của subagent theo schema (không trường thừa) và hợp đồng; đạt thì đánh ID và lưu vào `work/accepted/` |
| `tgkit prepare <project.yaml> --out <run>` | Chế độ nhiều spec: kiểm project.yaml, chuẩn bị `specs/<ID>/` cho từng spec (mã spec gắn vào mọi ID, context dự án dùng chung) |
| `tgkit reset <run>` | Xóa bộ đếm lần bị từ chối của mọi task (cả spec con) để thử lại task lỗi |
| `tgkit doctor` | Kiểm môi trường: venv, thư viện, `python` cho hook, file agent, context, plugin, settings, trust; mục chưa đạt kèm `fix` |
| `tgkit schemas` | Sinh `schemas/*.json` (`next` tự sinh nếu thiếu) |
| `tgkit export <run>` | Xuất lại `testcases.xlsx` + `checklist.md`, điền sẵn kết quả duyệt đã import. Excel đã bị sửa sau lần xuất trước thì được sao lưu `testcases.<thời điểm>.bak.xlsx` trước khi ghi đè |
| `tgkit import <run> [--xlsx f]` | Đọc kết quả duyệt từ Excel vào `review.json` + `reviewed_bundle.json`. Có lỗi thì liệt kê theo dòng và không import gì |
| `tgkit approve <run> --check` | Liệt kê điều kiện duyệt chưa đạt (exit 1 nếu còn) |
| `tgkit approve <run> --by <tên>` | Đạt mọi điều kiện thì sinh `approved/approved_spec_v<n>.json` (+ `.xlsx`, checklist); nội dung không đổi thì không tạo version mới |
| `tgkit compare <run> --baseline <run> [--md f]` | Chỉ số tất định của hai run: số đếm, BR/AC mỗi requirement, tỉ lệ đoạn spec được requirement/test case trích dẫn, case theo loại, gap, finding, `[CẦN XÁC NHẬN]`, chi phí (nếu có `usage.json`) |
| `tgkit eval <run> --reference <run \| golden.json> --out <eval>` | Chuẩn bị chấm độ phủ chéo; `tgkit next <eval>` giao task cho `testgen:eval-judge` rồi trả `done` kèm `eval_report.md` |

## Luồng một spec

```
analysis ─► design r0 (mỗi requirement 1 task) ─► review r0 (mỗi module 1 task)
                 ▲                                      │ requirement có finding major?
                 └── design r<n+1> (chỉ requirement đó) ◄┘ (tối đa max_review_rounds vòng; chỉ rà lại module bị ảnh hưởng)
─► coverage (code tính BR/AC chưa phủ + 1 task tìm scenario thiếu) ─► bundle.json ─► await_approval
```

- **Input pack** (`work/in/<task>.json`) chứa mọi dữ liệu ảnh hưởng tới output, kể cả hash của `context/shared.md`, spec, ảnh và ví dụ mẫu. Hash của task là hash(input pack, file chỉ dẫn agent). Khi một đầu vào đổi, pack đổi theo, task đó chạy lại và các bước sau chạy lại theo. Không có hash riêng cho từng bước.
- **Output cũ bị xóa** khi pack đổi, để không chấp nhận nhầm output của pack cũ.
- **Bị từ chối:** `next` giao lại task, prompt kèm lỗi. Bị từ chối `max_task_failures` lần thì `next` trả `error`.
- **Mỗi lượt `dispatch`** có tối đa `max_parallel` task. Mọi đường dẫn trả về là đường dẫn tuyệt đối.

## Chế độ project (nhiều spec)

```
project.yaml ─► specs/<ID>/ chạy luồng một spec (task của các spec gom chung, mỗi lượt ≤ max_parallel)
             ─► khi mọi spec xong: spec-consolidator (≥ 2 spec; chỉ nhận bản rút gọn requirement)
             ─► gộp bằng code (+ xung đột vai trò giữa spec) ─► bundle.json cấp project ─► await_approval
```

- Định dạng `project.yaml` giống legacy (xem docstring `tgkit/project.py`).
- Một spec lỗi không chặn spec khác. Khi các spec khác đã xong, `next` trả `error` kèm tên spec lỗi và project ở trạng thái `partial`. Sửa nguyên nhân, chạy `tgkit reset <run>` rồi `next` để thử lại.
- Mỗi task trong `dispatch` có `label` dạng `<SPEC>/<task_id>`.

## Human Approval

```
await_approval ─► testcases.xlsx (tự xuất) ─► QA điền cột vàng ─► tgkit import ─► tgkit approve --by <tên>
                                  ▲                                     │ còn điều kiện chưa đạt
                                  └──────── tgkit export (điền sẵn) ◄───┘
```

Giữ nguyên từ legacy (`review.py`, `exporter.py`): tên sheet và cột Excel, cách đọc lại, và các điều kiện duyệt:

1. đã import và kết quả duyệt còn mới (`bundle.json` không đổi sau lần import);
2. mọi spec chạy xong;
3. không còn test case chưa duyệt hoặc đang "Cần sửa", và có ít nhất một case được duyệt;
4. case đã duyệt không còn `[CẦN XÁC NHẬN]` trong kết quả mong đợi;
5. mọi câu hỏi mở có trả lời;
6. gap major được xử lý: gap tính bằng code (BR/AC, đoạn spec chưa phủ) được tính lại trên tập case ĐÃ DUYỆT và chỉ hết khi thật sự được phủ hoặc QA "Chấp nhận bỏ qua"; gap do LLM tìm cần một quyết định của QA.

Khác legacy: `format_steps` không còn gộp khoảng trắng bên trong một bước (legacy làm đổi dữ liệu test như `'   '`, nên import lại báo case "đã sửa").

Thư mục run lưu đường dẫn tuyệt đối trong input pack: chép run sang chỗ khác thì `next` coi là đầu vào đổi và chạy lại. `export`/`import`/`approve` không bị ảnh hưởng.

Khi chạy ngoài Claude Code: `ASTEC-Agent-Workflows/.venv/Scripts/tgkit import <run>`.

## So sánh và eval

- `tgkit compare`: so được giữa hai cách tách requirement khác nhau nhờ các chỉ số theo ĐOẠN SPEC (ID đoạn giống nhau ở hai bên).
- `/testgen:eval <run> --reference <tham chiếu>` (hoặc `tgkit eval` rồi vòng `tgkit next`): judge chấm theo lô 40 case tham chiếu, mỗi lô gặp toàn bộ case ứng viên cùng spec.
  - Tham chiếu là run (vd `tests/baseline/project_sample`): chấm hai chiều. `recall` là phần trăm case của tham chiếu được run phủ; `reverse` là phần trăm case của run có trong tham chiếu (phần còn lại là case mới).
  - Tham chiếu là golden `approved_testcases.json`: chỉ chấm `recall`.
  - Code kiểm judge trả đủ mọi case tham chiếu và không bịa ID; tỉ lệ do code tính.
- Chi phí: chạy `claude -p ... --output-format json`, lấy `total_cost_usd` (gồm cả subagent) ghi vào `<run>/usage.json` để `compare` hiển thị.

## Thư mục run

| File | Nội dung |
|---|---|
| `manifest.json` | trạng thái, hash task đã chấp nhận, số lần bị từ chối và lỗi gần nhất |
| `spec_tagged.md`, `paragraph_ids.json`, `context/shared.md`, `inputs/` | do `prepare` tạo |
| `work/in/`, `work/out/`, `work/accepted/` | input pack, output của subagent, output đã chấp nhận |
| `analysis.json`, `designs_round<N>.json`, `review_round<N>.json`, `designs_final.json`, `findings.json`, `coverage.json`, `bundle.json` | kết quả do code gộp; cùng định dạng với legacy |
| `testcases.xlsx`, `checklist.md` | phiếu duyệt cho QA (cấp project: chỉ ở thư mục project, gộp mọi spec) |
| `review.json`, `reviewed_bundle.json`, `review_log.jsonl` | kết quả duyệt đã import (không sửa `bundle.json`) |
| `approved/approved_spec_v<n>.json` (+ `.xlsx`, `_checklist.md`) | Approved Test Specification, đầu vào của Phase 2; không bao giờ bị ghi đè |

## Test

```bash
.venv/Scripts/python -m pytest workflows/brd-driven-automated-testing-workflow/agentic
```

Test offline: subagent được thay bằng hàm giả, kiểm toàn bộ vòng `next`/`accept`, vòng rà soát, giới hạn song song, chạy lại khi đầu vào đổi, các trường hợp bị từ chối, chế độ project, hook `guard.py` và vòng duyệt (export/import/approve).
