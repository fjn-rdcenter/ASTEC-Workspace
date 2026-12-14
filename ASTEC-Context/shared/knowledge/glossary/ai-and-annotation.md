---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#9-10, doc:JP_20250721_Report_AI, doc:JP_ASTEC_AI_RD_Summary_20250717, doc:JP_Application_20261127_v2_phiendich, doc:Technical-reports_20261203-interpreter, doc:JP_TongHopAI_Technical-reports_20261203, user:quan-nm2@2026-11-26, user:quan-nm2@2026-11-30, user:quan-nm2@2026-12-01, user:quan-nm2@2026-12-02]
---
# AI, data, and annotation

Sources, from strongest to weakest: the PL-BrSE's decisions, the interpreter's translations (AI report slides 2025-07, application deck 2026-11-27, technical report deck 2026-12-03), then an AI translation of the 2026-12-03 deck that no interpreter has reviewed. Rows from that AI translation are marked "AI translation".

## Models and metrics

| English | JA | VI | Rule |
|---|---|---|---|
| AI model / model version | AIモデル / モデルバージョン | mô hình AI / phiên bản mô hình | |
| AI module count | AIモジュール6件 / 6つのAIモジュール | 6 module AI | Not 「AI 6 モジュール」 |
| AI output value | AIの出力値 | giá trị AI | |
| Foundation model | 基盤モデル | mô hình nền tảng | Keep "Foundation Model" when it is part of a model name (AI06 Foundation Model) |
| Model architecture | モデルアーキテクチャ | kiến trúc mô hình | |
| Detection / classification / segmentation | 検出 / 分類 / セグメンテーション | phát hiện / phân loại / segmentation, phân vùng ảnh | |
| Identify and classify | 識別・分類 | xác định và phân loại | |
| Recognition | 認識 | nhận dạng, nhận diện | |
| Position identification | 位置特定 | chỉ ra vị trí | |
| Prediction / inference | 推論結果・予測結果 / 推論 | kết quả dự đoán / suy luận AI, inference | |
| Decision logic | 判定ロジック | logic, quy tắc quyết định | "Decision Rules" stays as a name |
| Pipeline | パイプライン | pipeline | |
| Accuracy / overall accuracy | Accuracy・正解率 / 全体精度 (Overall) | độ chính xác / độ chính xác tổng | |
| Precision / recall / F1-score | Precision・適合率 / Recall・再現率 / F1スコア | precision / recall / F1-score | Keep English in AI reports |
| Confidence score | 信頼度 | độ tin cậy | |
| False positive / false negative | 偽陽性 / 偽陰性 | dương tính giả / âm tính giả | |
| Score / demo score | スコア / デモ用スコア | score / score demo | |
| ASTEC Score (AI12) | 「ASTEC Score（AI12）」 | Astec Score | |
| Cell count (AI05) | 割卵数の特定 (task and module name); 細胞数, 1細胞〜9細胞以上 (running text) | đếm cells | English names already in a Vietnamese source ("AI05 Counting Cells") stay English. "Mô hình đếm cells" → 割卵数の特定モデル |
| AI06 / AI07 / AI09 section names | 胚構造セグメンテーション / 発生段階分類 / ICM・TEグレード分類 | — | |
| Existing AI / new AI | 既存AI / 新規AI | AI cũ / AI mới | |
| Implemented / not implemented | 実装済み / 未実装 | đã / chưa triển khai | |
| Latent embedding | 潜在埋め込み | latent embedding | |
| Within AI scope / extend existing AI / new AI model needed | AIの対応範囲内 / 既存AIの拡張で対応 / 新規AIモデルが必要 | đã có trong phạm vi AI / mở rộng từ AI hiện có / cần mô hình AI mới | |

## Training and data

| English | JA | VI | Rule |
|---|---|---|---|
| Training / test / validation data | 学習データ / テストデータ / 検証データ | dữ liệu huấn luyện / kiểm thử / validation | |
| Training / test dataset | 学習用・テスト用データセット | tập train / test | Not 学習セット / テストセット |
| Dataset / test dataset | データセット / テストデータセット | bộ dữ liệu / tập kiểm thử | |
| Input data | 入力データ | dữ liệu đầu vào | |
| Ground truth | 正解データ / Ground Truth | nhãn chuẩn / ground truth | 正解ラベル only when the text is about the labels themselves |
| Data imbalance | データの不均衡 | mất cân bằng dữ liệu | |
| Data augmentation | データ拡張 | tăng cường dữ liệu | Keep "Data Augmentation" when the source writes English |
| Fine-tuning / retraining | ファインチューニング / 再学習 | fine-tuning / huấn luyện lại | |
| Rare samples / difficult data | 希少なサンプル / 難易度の高いデータ | mẫu hiếm / dữ liệu khó | |
| Extraction / filtering | 抽出 / フィルタリング | trích xuất / lọc dữ liệu | |
| Shape | 形状 | hình thù | |
| Feature / output / value | 特徴量 / AIの出力 / 値 | feature / output / value | |
| Feature integration / reference range | 特徴量の統合 / 基準範囲 | — | |
| Scoring / adapting | スコア算出（Scoring）/ 施設別のモデル適応（Adapting） | scoring / adapting | |
| General / custom function | General function / 施設別モデル（Custom function） | — | |
| Gradient boosting / decision tree / adding trees | 勾配ブースティング / 決定木 / 決定木の追加 | — / — / phương pháp thêm cây | |
| Preprocess / postprocess / combination / activation function | 前処理 / 後処理 / 結合関数 / 活性化関数 | — | |
| Scoring time point | 評価時点 / スコア算出時点 | mốc chấm | Not 採点時点 |
| Cross-validation / test / difference | 交差検証 / テスト / 差分 | — / — / chênh lệch | |
| Features that raise or lower the score / contribution | スコアの増減に寄与した特徴量 / 寄与度 | feature kéo score lên / xuống; ảnh hưởng | |
| Context / pretrained weights | コンテキスト / 事前学習済み | context / weights gốc | |
| Self-supervised learning | 自己教師あり学習 | tự giám sát | |
| Meets the transfer criteria | 移植基準を満たす | đủ điều kiện chuyển | |
| Virtual clinic by first-visit year | 患者の初診年に基づく仮想クリニック | clinic giả lập theo năm đến lần đầu | |
| Human and environmental factors | 人的・環境要因 | yếu tố con người, môi trường | |
| Image-derived items / human factors / environmental factors | 画像由来の項目 / 人的要因 / 環境要因 | — | |
| Quantitative / semi-quantitative / qualitative items | 定量29項目 / 半定量項目 / 定性項目 | định lượng / bán định lượng / định tính | Count after the noun |
| Metadata / mapping | メタデータ / 紐付け | thông tin meta / mapping | |
| Federated AI | Federated AI | FedAI | Write "Federated AI" |
| Training source code / run environment / local run check | ソースコード（学習部分） / 実行環境 / ローカル環境での実行確認 | — | |

## Labels and annotation

| English | JA | VI | Rule |
|---|---|---|---|
| Label / labeling | ラベル / ラベリング | nhãn / gắn nhãn | "Đánh nhãn", "dán nhãn" → ラベリング |
| Labeled / unlabeled | ラベル付き / 未ラベル | đã gắn nhãn / chưa gắn nhãn | New slides. The 2025-07 decks keep ラベリング済み / 未ラベリング |
| Labeling method | ラベリング方式 | cách đánh nhãn | |
| Annotator | ラベル付け担当者 | người gán nhãn | |
| Pseudo-label | 擬似ラベル | nhãn giả | Not 疑似ラベル |
| Reviewing specialist | 専門家 | chuyên viên duyệt / chuyên gia | When the source names the embryologist: 胚培養士 |
| Labeling stage 1–4 | 段階1–段階4 | giai đoạn 1–4 | Stage of the labeling work, not of the embryo. AI translation |
| Annotation | アノテーション | annotation / chú thích dữ liệu | ラベリング, ラベル付け, アノテーション and セグメンテーション are not always the same |
| Frame-level / range annotation | フレーム単位アノテーション / 範囲アノテーション | annotation theo frame / theo khoảng | |
| Start / end frame | 開始フレーム / 終了フレーム | frame bắt đầu / kết thúc | |
| Frame count | フレーム数 | số frame | |
| Object annotation | オブジェクトアノテーション | annotation đối tượng | |
| Region / contour / mask | 領域 / 輪郭 / マスク | vùng / đường viền / mask | |
| Contour of the embryo / membrane | 胚の輪郭 / 膜の輪郭 | viền phôi / viền màng | Not 胚縁 / 膜縁 |
| Apply to all frames | 全フレームに適用 | áp dụng cho toàn bộ frame | |
| Bounding box / polygon / key point | バウンディングボックス / ポリゴン / キーポイント | bounding box / polygon / key point | |
| Polygon format / ellipse | ポリゴン形式 / 楕円形 | dạng polygon / ellipse | |
| Slice selection / frame selection / result image | スライス選択 / フレーム選択 / 結果画像 | chọn slice / chọn frame / hình ảnh kết quả | |
| Feedback function | フィードバック機能 | tính năng Feedback | |

## Delivery and integration

| English | JA | VI | Rule |
|---|---|---|---|
| Deliver (a model) | 納品 | giao model | |
| Model rollout to an app | 展開 (デモアプリへのモデル展開) | triển khai mô hình | Server deploy is デプロイ |
| Integration | 統合 | tích hợp | |
| Production / staging environment | 本番環境 / ステージング環境 | môi trường production / staging | |
| Acceptance inspection | 検収 | nghiệm thu | For ASTEC: ご検収 |
| Analysis task | 解析タスク | tác vụ phân tích | |
| Measure AI accuracy | AIの精度を評価する | đo độ chính xác AI | |
| Engine stops or returns a wrong result without an error notice | エラー通知なしにEngineが停止したり、誤った結果を返したりすることを防ぎ | tránh Engine dừng hoặc trả kết quả sai mà không báo lỗi | "No error notice" covers both cases |
| Life Whisperer WebApp features | 多言語対応 / プリペイド決済 / 税計算機能 / 管理者ページ | — | Multilingual support, prepaid payment, tax calculation, admin page |

## Candidate terms, not confirmed

From a list made with another AI. Confirm before use.

| Group | EN / JA |
|---|---|
| Algorithm | Hough transform / ハフ変換 · Affine / アフィン変換 · Cyclic polar DP / 循環型極座標DP · Region line strength / 領域内ライン強度 · Contour score / 輪郭の評価値 · Cell count / 細胞数カウント |
| Development and test | PR / プルリクエスト · Unit test / 単体テスト · Integration test / 結合テスト · Regression test / 回帰テスト · Manual / auto test / 手動・自動テスト · MSVC runtime / MSVCランタイム · Proxy / プロキシ · VRAM · Security hook / セキュリティフック · Claude Skill / Plugin |
| Hardware and light | HW cutoff / ハードウェア遮断 · Light board power ON/OFF / 照明基板電源ON/OFF · LED on / off / LED点灯・消灯 · Modbus · RS-485 · CRC |
