---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#16-19, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-30, user:quan-nm2@2026-12-01]
---
# Core terms

Terms used in every scope, and the pairs that are most often mistranslated. Other terms are in the group files listed in [README.md](README.md).

## Golden rule

Consistency is more important than elegance. If ASTEC or FJS already uses a term repeatedly in a UI, specification, ticket or report, keep it even when another translation sounds more natural. When unsure: search the project documents, reuse the existing wording, and if several forms exist, report the inconsistency instead of choosing one.

## Keep unchanged

Keep these in English or project notation. Explain them only for readers new to the project.

TL3 · TL4 · CCM iBIS · CCM Chronos · NEXT · ASTEC Image Intelligence (AII) · Viewer · Engine · Transfer · LifeWhisperer · AI01–AI12 · PN · 0PN · 1PN · 2PN · 3PN · MultiPN · MicroPN · DC · RC · DC1 / DC2 · RC1 / RC2 · ICM · TE · GPU · NAS · SSD · HDD · S3 · API · Swagger · AutoSearch · AutoFocus · Focus Index · Center Slice · Frame · Slice · Pipeline

Do not translate product or module names unless an official translation exists.

## Organizations

| Name | Use |
|---|---|
| FJS | Fujinet. Japanese: FJS側 |
| ASTEC | The customer. Chat: ASTEC側. Documents and slides for ASTEC: ASTEC様, 御社 |
| ASD.LC | Abbreviated name of the customer clinic. Japanese: ASD.LC様, ASD.LC様側. The full name is not written in the context |
| Khối 3 | Never "K3". Project team → 第3課, whole division → 第3部 |
| AIIC | Former RD Center |

Full rules: [communication.md](../../rules/communication.md).

## IVF terms at first use

At the first use in an explanation, write `English / 日本語 / Vietnamese`. After that the abbreviation is enough.

| English | JA | VI |
|---|---|---|
| Embryo | 胚 | phôi (never "fetus") |
| Pronucleus (PN) | 前核 | tiền nhân |
| Micro-pronucleus (MicroPN) | 微小前核 | tiền nhân nhỏ |
| Direct Cleavage (DC) | 直接卵割 | phân cắt trực tiếp |
| Reverse Cleavage (RC) | 逆卵割 | phân cắt ngược |
| Inner Cell Mass (ICM) | 内細胞塊 | khối tế bào bên trong |
| Trophectoderm (TE) | 栄養外胚葉 | lớp tế bào lá nuôi |

- Direct and Reverse Cleavage: titles and model names in English. First explanation 「直接卵割（Direct Cleavage）」, 「逆卵割（Reverse Cleavage）」. Never ディレクトクレバージ.
- Do not invent medical translations. If a term is uncertain, ask.

## Pairs that must not be merged

| Pair | Rule |
|---|---|
| Frame / Slice | Frame is a time point. Slice is a Z (depth) layer. Never swap them |
| Center Slice / Best Focus | Not the same concept unless the source says so |
| Focus Index / Sharpness / Laplacian Variance | Different calculations. Never replace one with another |
| 検出 / 検索・サーチ | Detection (phát hiện) / search (tìm kiếm) |
| 通知 / 警報 / エラー | Notice / alarm / error. Never translate all of them as "cảnh báo" |
| 撮影 / 撮像 | Capture (chụp ảnh) / image acquisition (thu nhận ảnh) |
| 確認 / 承認 / 合意 / 了承 | Check or confirm / approve / agree / acknowledge |
| 非表示 / 無効・操作不可 | Not shown / shown but not usable |
| 精度 / Accuracy | General accuracy (độ chính xác) / the formal metric. Keep "Accuracy" when the source writes it |

## Words chosen by context

| Word | Rule |
|---|---|
| 対応 | xử lý, hỗ trợ, triển khai, tương thích or thực hiện thay đổi, by context. 対応済み = đã xử lý, 未対応 = chưa xử lý |
| 検討 | xem xét. 「検討します」 does not mean the work is approved |
| 確認 | kiểm tra, xác nhận or verify, by whether the speaker asks for an investigation or a confirmation |
| 評価 | đánh giá or test / evaluation. Not "review" |
| 処理 | xử lý, processing or logic, by context |
| 制御 | điều khiển, not xử lý |
| 補正 | hiệu chỉnh (位置補正 = hiệu chỉnh vị trí), never sửa lỗi |
| 画像 | ảnh. Avoid "hình ảnh" in technical text |
| 基板 | board, bo mạch. Not "bảng" |
| 解析 / 分析 | 解析 by default. 分析 only where a screen label says so |
| "thử nghiệm" | Check of a model result 検証, trial run 試験, test case テストケース, test set テストデータセット. Validation data stays 検証データ |
| 恒久対応 / 恒久対策 | 恒久対応 (xử lý lâu dài) by default. 恒久対策 when the text is about a measure |
