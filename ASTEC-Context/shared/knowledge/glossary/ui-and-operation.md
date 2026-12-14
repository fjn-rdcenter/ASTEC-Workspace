---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#14, doc:MD09-DS61001M-3, doc:MD09-DS65101M-4, doc:MD09-DS65201M-3, doc:CHRONOS-initial-parameters-260220, doc:GCRS, doc:PARAM-DB, doc:HM-60423J]
---
# UI, modes, and operation

When you name a real TL4 screen or mode, keep its official UI name. Use official screen names only (通常モード, not メイン画面). A Vietnamese term marked `*` is a proposal that is not confirmed.

## Operations

| English | JA | VI | Rule |
|---|---|---|---|
| Dish In / Dish Out | ディッシュイン / ディッシュアウト | Dish In, đưa dish vào / Dish Out, lấy dish ra | |
| Place dish / remove dish | ディッシュを設置する / ディッシュを取り出す | đặt dish / lấy dish ra | |
| Dish position | ディッシュ位置 | vị trí dish | |
| Drawer opening / closing / open | ドロワー開閉 / ドロワー開放 | đóng/mở drawer / drawer mở | |
| Drawer left open | ドロワー閉め忘れ | quên đóng ngăn chứa dish* | |
| Pause / resume | 一時停止 / 再開 | tạm dừng / tiếp tục | |
| Release pause | 一時停止解除 | bỏ tạm dừng | |
| Resume capture / end capture | 撮影再開 / 撮影終了 | tiếp tục chụp / kết thúc chụp | 撮影停止 ≠ 一時停止 ≠ 撮影終了 |
| Image Check | イメージチェック | Image Check / kiểm tra ảnh | |
| Initialization | 初期化 | khởi tạo / reset | Not the same as 原状復帰 |
| Restore original state (before a test) | 原状復帰 | khôi phục trạng thái ban đầu | Project habit, not in a design document |
| Software update | ソフトウェアアップデート | cập nhật phần mềm | |
| Shutdown | シャットダウン | tắt máy | |
| Elapsed time / accumulated time | 経過時間 / 積算時間 | thời gian trôi qua / thời gian tích lũy | |
| Elapsed time reference | 経過時間の基準 | mốc tính thời gian | |
| Day switch timing | Day切り替わりタイミング | thời điểm chuyển Day | |

## Modes

| English | JA | VI | Rule |
|---|---|---|---|
| Startup mode / normal mode | 起動モード / 通常モード | chế độ khởi động / chế độ thông thường | |
| Dish In mode / Image Check mode | ディッシュインモード / イメージチェックモード | Dish In mode / Image Check mode | UI mode names |
| User setting mode / user settings | ユーザー設定モード / ユーザー設定 | User setting mode / cài đặt người dùng | |
| Log viewing mode | ログ閲覧モード | Log viewing mode | |
| Sampling mode | サンプリングモード | Sampling Mode | |
| Maintenance mode | メンテナンス設定モード | chế độ Maintenance | |
| Factory mode | 工場設定モード | chế độ Factory | |
| Imaging test mode / drawer open/close test mode | 撮影テストモード / ドロワー開閉テストモード | — | UI names |
| Cleaning mode | 清掃モード | chế độ vệ sinh* | ⚠️ Specification pending. The button does nothing yet |

## Settings screens

| English | JA | VI |
|---|---|---|
| Time-lapse setting / depth composition setting | タイムラプス設定 / 深度合成設定 | cài đặt time-lapse / cài đặt tổng hợp độ sâu |
| Language setting / time setting | 言語設定 / 時刻設定 | cài đặt ngôn ngữ / cài đặt thời gian |
| Setting value / default value / initial value | 設定値 / デフォルト値 / 初期値 | giá trị cài đặt / giá trị mặc định / giá trị ban đầu |

初期値 and デフォルト値 are separate rows: 初期値 = giá trị ban đầu, デフォルト値 = giá trị mặc định.

## Screen elements

| English | JA | VI | Rule |
|---|---|---|---|
| Screen / screen transition | 画面 / 画面遷移・画面推移 | màn hình / chuyển màn hình | |
| Dual screen | 2画面化 | hai màn hình | |
| Screen mockup | 画面イメージ | hình minh họa màn hình | |
| Dialog / confirmation dialog / change value dialog | ダイアログ / 確認ダイアログ / 設定値変更ダイアログ | hộp thoại / hộp thoại xác nhận / hộp thoại đổi setting | |
| Button / press a button | ボタン / ボタンを押下する | nút / nhấn nút | クリック時 or 押下時: one form per document |
| Input field / allowed input range | 入力欄 / 入力可能範囲 | ô nhập / phạm vi nhập | |
| Input focus | フォーカス時 | focus ô nhập | |
| Scrollbar / tab / tab key | スクロールバー / タブ / タブキー | scrollbar / tab / tab key | |
| Item | 項目 | mục | |
| Chart, graph | グラフ / チャート | biểu đồ | |
| Display / hide | 表示 / 非表示 | hiển thị / ẩn | 非表示 is not 無効 or 操作不可 |
| Enable / disable | 有効／無効 | bật/tắt | |
| Inoperable | 操作不可 | không thể thao tác | |
| Select / select all / select-all display | 選択 / 全選択 / 全選択表示 | chọn / chọn hết / hiển thị chọn hết | 選択解除 ≠ 設定解除 ≠ 初期化 |
| Direct input / enlarge | 直接入力 / 拡大表示 | nhập trực tiếp / phóng to | |
| Text color / field background | 文字色 / 枠内・背景 | màu chữ / nền khung | |
| Save / update | 保存 / 更新 | lưu / cập nhật | |
