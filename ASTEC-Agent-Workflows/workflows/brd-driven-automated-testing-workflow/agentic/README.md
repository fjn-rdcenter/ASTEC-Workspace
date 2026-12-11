# tgkit: phần tất định của plugin `testgen`

Orchestrator (`/testgen:brd-test-design`) gọi `tgkit` để biết bước tiếp theo và để kiểm output của subagent.
Subagent chỉ làm phần cần phán đoán. Trạng thái, đánh ID, kiểm tra tự động, coverage và gộp kết quả do `tgkit` làm.
Kế hoạch: [docs/plans/testgen-agentic-plan.md](../../../docs/plans/testgen-agentic-plan.md).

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
| `tgkit next <run>` | Chạy mọi bước code có thể chạy, rồi trả việc tiếp theo: `dispatch` (task cho subagent), `await_approval`, hoặc `error` |
| `tgkit accept <run> <task_id>` | Kiểm output của subagent theo schema (không trường thừa) và hợp đồng; đạt thì đánh ID và lưu vào `work/accepted/` |
| `tgkit prepare <project.yaml> --out <run>` | Chế độ nhiều spec: kiểm project.yaml, chuẩn bị `specs/<ID>/` cho từng spec (mã spec gắn vào mọi ID, context dự án dùng chung) |
| `tgkit reset <run>` | Xóa bộ đếm lần bị từ chối của mọi task (cả spec con) để thử lại task lỗi |
| `tgkit schemas` | Sinh `schemas/*.json` (`next` tự sinh nếu thiếu) |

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

## Thư mục run

| File | Nội dung |
|---|---|
| `manifest.json` | trạng thái, hash task đã chấp nhận, số lần bị từ chối và lỗi gần nhất |
| `spec_tagged.md`, `paragraph_ids.json`, `context/shared.md`, `inputs/` | do `prepare` tạo |
| `work/in/`, `work/out/`, `work/accepted/` | input pack, output của subagent, output đã chấp nhận |
| `analysis.json`, `designs_round<N>.json`, `review_round<N>.json`, `designs_final.json`, `findings.json`, `coverage.json`, `bundle.json` | kết quả do code gộp; cùng định dạng với legacy |

## Test

```bash
.venv/Scripts/python -m pytest workflows/brd-driven-automated-testing-workflow/agentic
```

Test offline: subagent được thay bằng hàm giả, kiểm toàn bộ vòng `next`/`accept`, vòng rà soát, giới hạn song song, chạy lại khi đầu vào đổi, các trường hợp bị từ chối, chế độ project và hook `guard.py`.

## Chưa có

- `export` / `import` / `approve` (Giai đoạn 5).
