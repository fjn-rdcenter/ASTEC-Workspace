# Baseline legacy: project_sample

Chạy ngày 2026-12-10 bằng pipeline legacy (`testgen project evaluation/samples/project_sample.yaml`),
backend `claude_cli`, model `claude-haiku-5-5`, effort theo `legacy/config.yaml`, `max_review_rounds: 2`.
Dùng làm mốc so sánh cho bộ agent mới (Giai đoạn 6).

| Chỉ số | LOGIN | BOOKING | Project |
|---|---|---|---|
| Requirement | 16 | 14 | 30 |
| BR/AC được phủ | 59/59 | 67/67 | 126/126 |
| Gap (major) | 10 (4) | 10 (3) | 25 (11), gồm 5 gap giữa các spec |
| Liên kết chéo giữa spec | | | 7 |

- Test case: 243. Finding sau rà soát: 47 (5 major).
- Lời gọi LLM: 50; chi phí theo usage.jsonl: 1,22 USD; thời gian: 19 phút (15:53:59 → 16:13:04).

File: `bundle.json` (kết quả cuối), `consolidation.json`, `usage.jsonl`, `run.log`; `specs/<ID>/` gồm
`analysis.json`, `findings.json`, `coverage.json`, `usage.jsonl` của từng spec.
