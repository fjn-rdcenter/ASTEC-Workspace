---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#15, doc:astec-tl4-glossary#18, doc:JP_20250721_Report_AI, doc:JP_ASTEC_AI_RD_Summary_20250717, doc:Technical-reports_20261203-interpreter, doc:JP_QA_ASTEC_20261203, doc:TL4-unit-test-workbooks-JP, user:quan-nm2@2026-11-14]
---
# Japanese project expressions

Common verbs and the fixed labels of slides, Q&A sheets and test workbooks. Words that change meaning by context (対応, 検討, 確認) are in [core.md](core.md). Verb choice for VN → JP is in [communication.md](../../rules/communication.md).

## Common expressions JP → VN

| JA | VI |
|---|---|
| 対応する / 対応済み / 未対応 | xử lý, hỗ trợ, thực hiện tương ứng / đã xử lý / chưa xử lý, chưa hỗ trợ |
| 確認する / 検討する / 調査する | kiểm tra, xác nhận / xem xét / điều tra |
| 修正する / 改善する / 調整する | sửa / cải thiện / điều chỉnh |
| 実装する | implement, triển khai lập trình |
| 反映する / 適用する | áp dụng, cập nhật vào / áp dụng |
| 発生する / 再現する / 再現できない | phát sinh, xảy ra / tái hiện / không tái hiện được |
| 原因 / 現象 / 動作 | nguyên nhân / hiện tượng / hoạt động, hành vi hệ thống |
| 暫定対応 / 恒久対応 / 恒久対策 | xử lý tạm thời / xử lý lâu dài / biện pháp lâu dài |
| 回避策 | workaround, phương án né lỗi |
| 仕様 / 要求仕様 / 設計仕様 | đặc tả / đặc tả yêu cầu / đặc tả thiết kế |
| 想定動作 / 期待動作 | hành vi dự kiến / hành vi mong đợi |

## Chat examples VN → JP

| Vietnamese | Japanese |
|---|---|
| Phía FJS đang kiểm tra log và hình ảnh. | FJS側でログと画像を確認しています。 |
| Phía FJS dự định điều chỉnh AutoFocus. | FJS側ではAutoFocusの調整を予定しています。 |
| Cần confirm xem Center Slice và slice có Focus Index cao nhất có giống nhau hay không. | Center SliceとFocus Indexが最も高いSliceが一致するか確認する必要があります。 |

In the last example, the two concepts are never translated into the same word.

## Slide headings and status words

From the interpreter's translations of the AI report slides (2025-07) and the technical report deck (2026-12-03).

| VI | JA |
|---|---|
| Mục tiêu · Công việc thực hiện · Kết quả · Kết quả thử nghiệm | 目的 · 作業内容 · 結果 · 検証結果 |
| Công việc tương lai, nếu thực hiện tiếp · Công việc hiện tại | 今後の作業（継続実施の場合） · 現在の作業 |
| Danh sách công việc đã và đang thực hiện | 完了および進行中の作業一覧 |
| Bảng so sánh kết quả / độ chính xác | 結果比較表 / 精度比較表 |
| Mục tiêu · Hiện trạng dữ liệu · Quy trình · Kết quả · Đánh giá · Công việc tiếp theo | 目標 · データの現状 · 実施手順 · 結果 · 評価 · 今後の作業 |
| Đã hoàn thành · Đang thực hiện · Đã triển khai · Mới / Cũ | 完了 · 進行中 · 展開済み · 新版 / 旧版 |
| Tiến trình · Giai đoạn 1 / 2 (of a plan) · Tỉ lệ | 進捗状況 · フェーズ1 / 2 · 完了率 |
| (planned / actual completion period) | 予定完了期間 / 実際の完了期間 |
| Ngày · Ngày thực hiện · Phạm vi điều tra · Mục tiêu điều tra · Vấn đề còn tồn đọng | 作成日 · 実施期間 · 調査範囲 · 調査目的 · 現在の課題 |
| Báo cáo thực tích dự án ASTEC · Agenda · Mở đầu | ASTEC様の案件 実績報告 · 報告内容 · はじめに |
| Ưu tiên trước / Tiếp theo | 優先対応 / 次に対応 |
| Mạnh / Trung bình / Yếu / Không liên quan / Chưa có dữ liệu | 強い / 中程度 / 弱い / 関連なし / データなし |
| Đề nghị hỗ trợ | ご協力のお願い |
| Nguồn: … gửi ngày 17/11 | 出典：2026/11/17受領「…」 |
| Deck problem labels VĐ1–VĐ7 | 問題1–問題7 (AI translation) |

## Q&A sheet labels

For a Japanese Q&A sheet when the template has no Japanese label.

| VI | JA |
|---|---|
| Tên module · Số lượng câu hỏi · Tên dự án | モジュール名 · 質問数 · プロジェクト名 |
| Chưa được trả lời · Đã trả lời · Hoàn tất | 未回答 · 回答済み · 完了 |
| Ngày đặt câu hỏi · Nội dung câu hỏi · Người đặt | 質問日 · 質問内容 · 質問者 |
| Bên phản hồi · Nội dung câu trả lời · Ngày trả lời | 回答者 · 回答内容 · 回答日 |
| Xác nhận · Nhận xét câu trả lời | 確認 · 回答へのコメント |

## Unit-test workbook words

From the Japanese edition of the TL4 unit-test workbooks. The Vietnamese is the wording of the Vietnamese workbooks.

| JA | English | VI | Rule |
|---|---|---|---|
| 廃止 | Retired (no longer used after a source change) | không còn sử dụng | Not 使用停止 |
| 要確認 | To be confirmed at run time | confirm sau / cần xác nhận khi chạy | Not 後で確認 |
| 旧ソース結果（使用しない） | Result on an older source (not used) | kết quả source cũ (không dùng) | Column title |
| 過負荷 | Overload | quá tải | |
| 実施場所 | Where the case is run | thực hiện trên | Column title |
