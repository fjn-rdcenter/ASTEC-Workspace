---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#4, doc:astec-tl4-glossary#6-8, doc:DS610, doc:DS651, doc:DS652, doc:VN-ImageProc, doc:REPO-DOCS, doc:GCRS, doc:PARAM-DB, doc:MD09-DS61001M-3, doc:MD09-DS65101M-4, doc:MD09-DS65201M-3, doc:STC-BxS500xx-spec-manual, doc:CHRONOS-initial-parameters-260220, user:quan-nm2@2026-11-16, user:quan-nm2@2026-11-26]
---
# Imaging, focus, and image processing

Camera, slices and frames, AutoSearch, AutoFocus and image evaluation. A Vietnamese term marked `*` is a proposal that is not confirmed. `—` means no source gives the term. The pairs that must never be merged are in [core.md](core.md).

## Camera and optics

| English | JA | VI | Rule |
|---|---|---|---|
| Camera | カメラ | camera | |
| Monochrome camera | モノクロカメラ | camera đơn sắc | |
| Lens / objective lens | レンズ / 対物レンズ | ống kính / vật kính | |
| Optical axis / optical unit | 光軸 / 光学ユニット | trục quang học / optical unit | |
| Magnification | 倍率 | độ phóng đại | |
| Illumination | 照明 | chiếu sáng / nguồn sáng | By context |
| LED illumination / camera illumination | LED照明 / カメラ照明 | đèn LED chiếu sáng / chiếu sáng camera | |
| Light source | 光源 | nguồn sáng | |
| Light on / off | 照明の点灯／非点灯 | bật/tắt đèn | The document says 非点灯, not 消灯 |
| Luminance, intensity | 輝度 | độ chói / cường độ pixel | |
| Field of view (FOV) | 視野 | trường nhìn | |
| Angle of view | 画角 | — | Keep the wording of the source (画角 or 視野) |
| Exposure / exposure time / exposure period | 露光 / 露光時間 / 露光期間 | phơi sáng / thời gian phơi sáng / khoảng thời gian phơi sáng | |
| Shutter time | シャッター時間 | thời gian shutter | `shutter time` is fine internally |
| Electronic / global shutter | 電子シャッタ / グローバルシャッタ | electronic shutter / global shutter | |
| Gain / analog gain / digital gain | ゲイン / アナログゲイン / デジタルゲイン | gain | |
| Frame rate | フレームレート | frame rate | |
| Trigger / hardware trigger / software trigger | トリガ / ハードウェアトリガ / ソフトウェアトリガ | trigger | |
| Free run / edge preset trigger / pulse width trigger | フリーラン / エッジプリセット・トリガ / パルス幅トリガ | free run / edge preset trigger / pulse width trigger | Camera trigger modes |
| Camera power on / off | カメラ電源ON／OFF / 電源投入 / 電源遮断 | bật/tắt nguồn camera | |

## Capture

| English | JA | VI | Rule |
|---|---|---|---|
| Capture | 撮影 | chụp ảnh | |
| Image acquisition | 撮像 / 画像取得 | thu nhận ảnh | 撮像 is acquisition, not just pressing capture |
| Live capture / re-capture | ライブ撮影 / 再撮影 | live capture / chụp lại | |
| Trial capture | 仮撮影 | chụp thử* | |
| High-quality imaging (focus stacking on) | 高画質撮影 | chụp chất lượng cao* | |
| Capture delay | 撮影ディレイ | delay chụp | |
| Imaging interval | 撮影インターバル / 撮影間隔 | interval chụp | |
| Imaging time / scheduled end time | 撮影時間 / 撮影終了予定時刻 | thời gian chụp / thời gian chụp dự kiến kết thúc | |
| Imaging sequence | 撮影シーケンス | trình tự chụp | |
| Tact time | タクト | tact time | The documents write タクト |
| Imaging takt | 撮影タクト | takt chụp* | |
| Takt-time shortening (takt mode) | タクトタイム短縮 | — | Not タクト短縮 |
| Image output / image resolution / pixel count | 画像出力 / 解像度 / 画素数 | xuất ảnh / độ phân giải ảnh / số pixel | |
| Image processing / image quality / image analysis | 画像処理 / 画質 / 画像解析 | xử lý ảnh / chất lượng ảnh / phân tích hình ảnh | |
| Playback | 動画再生 | phát video | |

## Slices, frames, and time-lapse

| English | JA | VI | Rule |
|---|---|---|---|
| Slice | スライス | slice / lớp ảnh theo trục Z | Keep `slice` in technical talk |
| Frame | フレーム | frame / khung hình | A time point |
| Time-lapse | タイムラプス | time-lapse | Keep |
| Time point | 時点 | thời điểm | |
| Z-stack | Zスタック | tập ảnh theo trục Z | Only when the source uses this concept |
| Focus stacking / depth composition | 焦点合成 / 深度合成 | ghép ảnh theo độ sâu / tổng hợp độ sâu | Keep the wording of the document |
| Depth-composited image / its source data | 深度合成画像 / 深度合成元データ | ảnh tổng hợp độ sâu / dữ liệu gốc tổng hợp | |
| Combined slice count / composition range | 合成スライス枚数 / 合成範囲（厚み） | số slice tổng hợp / phạm vi tổng hợp | |
| Slice image / slice imaging | スライス画像 / スライス撮影 | ảnh slice / chụp slice | |
| Slice count / pitch / thickness | スライス枚数 / スライスピッチ・スライス間隔 / スライス厚さ | số slice / khoảng cách slice / độ dày slice | |
| Imaging range | 撮影範囲（厚み） | phạm vi chụp | |
| Lower / upper limit of the imaging range | 撮影範囲下限位置 / 上限位置 | giới hạn dưới / trên của phạm vi chụp* | |
| Continuous Z scan | 連続Zスキャン | quét Z liên tục* | |
| Z batch setting | Zバッチ設定 | — | |
| Source image / thumbnail | 元画像 / サムネイル | ảnh gốc / ảnh thumbnail | |

## AutoSearch and detection

| English | JA | VI | Rule |
|---|---|---|---|
| AutoSearch / re-AutoSearch | オートサーチ / 再オートサーチ | AutoSearch / chạy lại AutoSearch | Keep the function name |
| AutoSearch without Mark E | マークEを使わないオートサーチ | AutoSearch không dùng Mark E* | |
| Manual Search | マニュアルサーチ | Manual Search | Keep when it means the UI function |
| Mark E (dish marker) | マークE | Mark E | Keep. ⚠️ The main TL4 software does not use it |
| Search reference position / setting | サーチ基準位置 / サーチ基準位置設定 | vị trí chuẩn tìm kiếm / cài đặt vị trí chuẩn search | |
| Reference position / initial position | 基準位置 / 初期位置 | vị trí chuẩn / vị trí ban đầu | |
| Embryo detection / well detection | 胚検出 / ウェル検出 | phát hiện phôi / phát hiện well | 検出 is never "search" |
| Embryo presence judgment | 胚の有無判定 | phán định có phôi | |
| Locate the embryo | 胚の位置を特定 | xác định vị trí phôi | Slide step name |
| Dish presence detection / dish position check | ディッシュ有無検出 / ディッシュの位置確認 | phát hiện có dish / xác nhận vị trí dish | |
| Designated well (E5 / 01) | 指定ウェル | well chỉ định* | |
| Reference well (anchor) | 基準ウェル | well chuẩn | Confirmed. Not "well tham chiếu" |
| Anchor-well position adjustment (Anchor Adjust) | 基準ウェル位置調整 | điều chỉnh vị trí well chuẩn* | Keep `Anchor Adjust` |
| Final well correction / per-well position correction | 最終ウェル補正 / ウェル位置補正（個別） | hiệu chỉnh well cuối* / hiệu chỉnh vị trí từng well* | |
| Position correction / relative movement | 位置補正 / 相対移動 | hiệu chỉnh vị trí / di chuyển tương đối | |
| Well center / center coordinates / center correction | ウェルの中心 / ウェルの中心座標 / 中心補正 | tâm well / tọa độ tâm well / hiệu chỉnh tâm | |
| Well edge | ウェルの縁 | mép well | On slides: ウェルの縁 for noise from the rim, ウェルの輪郭 for the detection step |
| Grid well mode (Full / VerifyOnly / Trust / Auto) | Grid well mode | — | Keep the mode names |
| Image shift | 画像をシフトする | dịch ảnh | |
| Incorrect judgment / detection failed | 誤判定 / 検出できない | phán định sai / không phát hiện được | |

## AutoFocus

| English | JA | VI | Rule |
|---|---|---|---|
| Focus / focus position | フォーカス / フォーカス位置 | focus, lấy nét / vị trí focus | |
| Focus reference position | フォーカス基準位置 | vị trí chuẩn focus | |
| AF reference-position correction | オートフォーカス基準位置補正 | hiệu chỉnh vị trí chuẩn AF* | |
| Focal point | 焦点 / 合焦点 | điểm nét | |
| Pint (in-focus point) | ピント | — | The point that is in focus. Z is the focus axis |
| Best Focus | ベストフォーカス | vị trí nét tốt nhất | Not the same as Center Slice |
| Just Focus / Just Focus image | ジャストフォーカス / ジャストフォーカス画像 | vị trí focus tối ưu / ảnh Just Focus | Keep when the source uses ジャストフォーカス |
| Well-edge just focus | ウェル縁ジャストフォーカス | — | |
| Center Slice | Center Slice | slice trung tâm | Keep `Center Slice` in project talk and in headings and tables. Running text on slides for ASTEC may write `Center slice`. The AI technical decks (AI06–AI12) write 中心スライス |
| Per-well AutoFocus | オートフォーカス（個別） | AutoFocus từng well* | |
| Embryo AF / manual AF | 胚AF / 手動AF | AF phôi / AF tay | Manual AF is the AT FOCUS button |
| Focus score | フォーカススコア | focus score | Slide step name: フォーカススコアの算出 |
| Envelope (AF method) | — | Envelope* | AIIC's AF method, also called Center Slice 法. It follows the real outline of the embryo and uses normal sharpness. Since a TL4 source update of 2026-11 the application no longer calls it. Not the same as the "envelope" embryo-detection method, which was removed |
| Membrane, new (AF method) | — | membrane mới* | AIIC's change of ASTEC's membrane method: the circle is searched on all slices. The default since 2026-11 (PL-BrSE, 2026-11-16). It now runs on the AF method setting value that used to mean Center Slice 法, so do not call that value "Center Slice 法" in new text |
| Membrane-edge method (contour / region), old | 膜エッジ法（輪郭法／領域法） | phương pháp cạnh màng* (membrane cũ) | ASTEC's method: the embryo is assumed to be a circle found on one reference slice, with contour or region sharpness |
| Envelope outline | 包絡線 | đường bao | 「胚の細胞の実際の輪郭に沿って包絡線を生成」 |
| Large circle | 大径円 | — | 「各スライスから胚の輪郭に対応する大径円を検出」 |
| Smoothing (of the score) | 平滑化 | — | 「スコアの平滑化・ピーク検出」 |
| Membrane AF step names on slides | 「フォーカススコアの算出（領域内の線強度に基づく）」 / 「フォーカススコアの算出（胚の膜の輪郭付近の鮮明度に基づく）」 | — | Region line strength / contour score. Technical names 領域内ライン強度 / 輪郭の評価値 stay |

## Image evaluation

| English | JA | VI | Rule |
|---|---|---|---|
| Focus index | フォーカス指数 / Focus Index | chỉ số focus | Keep apart from sharpness and Laplacian variance |
| Focus indicator / focus value | フォーカス指標 / フォーカス値 | chỉ báo focus / giá trị focus* | |
| Per-pixel in-focus index | 焦点合成指数 | — | |
| Sharpness / brightness / contrast | シャープネス / 明るさ / コントラスト | độ sắc nét / độ sáng / độ tương phản | |
| Brightness judgment / brightness difference | 明るさ判定 / 輝度差 | đánh giá độ sáng* / chênh lệch độ sáng | |
| Tone curve | トーンカーブ | Tone Curve / đường cong tone | |
| Tone curve A / B / C | トーンカーブ A / B / C | — | A no adjustment, B negative-positive inversion, C S-curve. Keep A/B/C |
| Tone adjustment | トーン調整 | điều chỉnh tone | |
| Blur / out of focus | ぼけ / ピンぼけ | mờ, mất nét / lệch focus | |
| Noise / threshold / pixel | ノイズ / 閾値 / ピクセル | nhiễu / ngưỡng / pixel | |
| Difference between neighboring pixels | 隣接画素間の差分 / 隣接画素差 | độ chênh giữa các pixel lân cận | When quoting the architecture document verbatim, keep its 隣接するピクセルの輝度差 |
| Local difference mean | 局所差分平均 | trung bình chênh lệch cục bộ* | |
| 4-neighborhood | 4近傍 | lân cận 4 điểm | |
| Laplacian / Laplacian variance | ラプラシアン / ラプラシアン分散 | Laplacian / phương sai Laplacian | |
| Gradient vote / lattice hint (grid constraint) | 勾配投票 / 格子拘束 | — | |
| Utilization factor U | 利用率 U | — | |
| Maximum / local maximum | 最大値 / 極大値 | giá trị lớn nhất / giá trị cực đại | |
| Fitted curve / interpolation | 近似曲線 / 補間 | đường cong xấp xỉ / nội suy | |
| Nearest neighbor | ニアレストネイバー法 | nearest neighbor | |
| Area / perimeter / sum | 面積 / 周囲長 / 総和・合計 | diện tích / chu vi / tổng | |
