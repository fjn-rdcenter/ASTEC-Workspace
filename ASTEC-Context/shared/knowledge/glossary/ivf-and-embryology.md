---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4-glossary#2, doc:CHRONOS-manual-20260729, doc:TD210209R03, doc:MD09-DS65101M-4, doc:MD09-DS65101M-5, doc:MD09-DS61001M-3, doc:DS651, doc:JP_20250721_Report_AI, doc:Technical-reports_20261203-interpreter, doc:embryo-explorer-v1.1.1-glossary, user:quan-nm2@2026-11-26, user:quan-nm2@2026-11-30]
---
# IVF and embryology terms

Terms only. Explanations of the domain belong in the domain pages. The terms at first use (PN, DC, RC, ICM, TE) are in [core.md](core.md). Do not invent medical translations. If a term is uncertain, ask.

## Confirmed terms

| English | JA | VI | Rule |
|---|---|---|---|
| Embryologist | 胚培養士 | chuyên viên phôi học / chuyên viên nuôi phôi | By context |
| Doctor | 医師 | bác sĩ | The customer's doctors on slides: 先生方 |
| Assisted reproductive technology (ART) | 生殖補助医療 | hỗ trợ sinh sản | |
| Fertilization | 受精 | thụ tinh | |
| Fertilized egg, zygote | 受精卵 | trứng đã thụ tinh; hợp tử | |
| Sperm | 精子 | tinh trùng | |
| Insemination | 媒精 / インセミ | insemination | |
| Insemination start | 媒精開始 | bắt đầu thực hiện thụ tinh | Confirmed by the PL-BrSE, 2026-11-30 |
| Insemination time | 媒精時間 | — | Confirm the Vietnamese with ASTEC or ASD.LC |
| Human / mouse embryo | ヒト胚 / マウス胚 | phôi người / phôi chuột | |
| Embryo culture / culture laboratory | 胚培養 / 培養室 | nuôi cấy phôi / phòng nuôi cấy | |
| Embryo No. | 胚番号 / EmbryoNo | số phôi | Project habit, not in a design document |
| WOWNo | WOWNo | WOWNo | Project habit, not in a design document |
| Excel labels | 媒精後インキュ、D1インキュ | 媒精後インキュ, D1インキュ | Project habit. Keep |
| 0PN, 1PN, 2PN, 3PN | 0PN, 1PN, 2PN, 3PN | 0PN, 1PN, 2PN, 3PN | Keep |
| MultiPN | 多前核 / MultiPN | đa tiền nhân / MultiPN | Prefer MultiPN in AI and model context |
| MicroPN present / absent | MicroPNあり / MicroPNなし | có / không có MicroPN | |
| DC1 / DC2, RC1 / RC2 | DC1 / DC2, RC1 / RC2 | DC1 / DC2, RC1 / RC2 | Subtypes of DC and RC. Keep. The difference is not documented: ask before explaining |
| Cleavage | 卵割 | phân cắt | |
| First / second / third cleavage division | 第1分割 / 第2分割 / 第3分割 | lần phân chia thứ nhất / thứ 2 / thứ 3 | |
| Re-fusion after division / division failure | 再融合 / 分割に失敗 | — / phân chia thất bại | |
| Blastomere | 割球 | phôi bào | |
| 1 / 2 / 4 / 8-cell stage | 1／2／4／8細胞期 | giai đoạn 1/2/4/8 tế bào | |
| Blastocyst | 胚盤胞 | phôi nang | |
| Expanded blastocyst | 拡張胚盤胞期 | phôi nang giãn nở | In running Japanese text. Tables and headings keep "Expanded blastocyst" |
| Blastocyst arrival prediction score | 胚盤胞到達予測スコア | điểm dự đoán đạt đến giai đoạn phôi nang | Demo app label |
| Gardner grade | Gardner Grade / ガードナー分類 | phân loại Gardner | Japanese: ガードナー分類, not Gardner分類 |
| ICM grade | ICMグレード (text), ICM Grade (label) | ICM grade | |
| Embryo developmental stage | 胚の発生段階 | giai đoạn phát triển của phôi | Not the same as 胚の発育過程 |
| Embryo development process | 胚の発育過程 | sự phát triển của phôi | |
| Provided embryo images | 提供された胚画像 | ảnh phôi khách hàng đã gửi | |

## Stages and morphological features on report slides

From the interpreter's Japanese edition of the AI technical-report deck (2026-12-03).

| English | JA |
|---|---|
| Fertilization / cleavage / compaction / blastocyst / whole course | 受精 / 卵割 / コンパクション / 胚盤胞 / 培養全期間 |
| PN count / PN size difference / asynchronous PN fading | 前核数 / 前核サイズの差 / 非同期の前核消失 |
| Multinucleation / blastomere size evenness / developmental arrest | 多核 / 割球サイズの均一性 / 発育停止 |
| Day of blastulation / expansion grade / blastocyst area / ZP thickness | 胚盤胞形成日 / 拡張度 / 胚盤胞面積 / 透明帯の厚さ |
| Time of cleavage / duration at the 2-cell stage | 卵割時点 / 2細胞期の継続時間 |
| Day 0 (PN stage) | Day 0（前核期） |

## Candidate terms, not confirmed

These come from the Embryo Explorer app (version 1.1.1, its own AI translation, not reviewed by an expert) and from a list made with another AI. Use them only as candidates. Flag a term marked "unverified" when you use it.

Where they differ from the confirmed terms above or in [core.md](core.md), the confirmed terms win:

| Term | Confirmed | Candidate list says |
|---|---|---|
| ICM | 内細胞塊 | 内部細胞塊 |
| Gardner | ガードナー分類 | Gardner分類 |
| Reverse cleavage | 逆卵割 | 逆分割 (unverified) |
| Direct cleavage | 直接卵割 | Direct cleavage（DC） (English kept) |
| TE (Vietnamese) | lớp tế bào lá nuôi | lá nuôi phôi |

| English (abbr.) | VI | JA | Status |
|---|---|---|---|
| In vitro fertilization (IVF, cIVF) | thụ tinh trong ống nghiệm | 体外受精 | ok |
| Intracytoplasmic sperm injection (ICSI) | tiêm tinh trùng vào bào tương noãn | 顕微授精 | ok |
| Split insemination | chia đôi IVF + ICSI | Split (IVF+ICSI) | ok |
| Oocyte | noãn (trứng) | 卵子 / 卵母細胞 | ok |
| Ooplasm | bào tương noãn | 卵細胞質 | unverified |
| Cumulus cells (COC) | tế bào cumulus | 卵丘細胞 | unverified |
| Perivitelline space (PVS) | khoang quanh noãn | 囲卵腔 | unverified |
| Germinal vesicle / metaphase I / II (GV, MI, MII) | túi mầm / kỳ giữa I / II | 卵核胞期 / 第一減数分裂中期 / 第二減数分裂中期 | ok |
| Meiotic spindle | thoi giảm phân (II) | 紡錘体 | unverified |
| Polar body (PB1, PB2) | thể cực | 極体 (第一極体 / 第二極体) | ok |
| Parental genomes | bộ gen cha / mẹ | 両親由来ゲノム | unverified |
| PN not observed (old name 0PN) | không thấy tiền nhân | 前核なし | unverified |
| Nucleolar precursor bodies (NPB) | tiểu thể tiền hạch nhân | 核小体前駆体（NPB） | ok |
| Cytoplasmic halo | quầng bào tương | cytoplasmic halo, ハロー | English kept |
| Multipronuclear (3PN) | đa tiền nhân / 3 tiền nhân | 多前核胚, 3前核胚 | ok |
| Abnormal fertilization | thụ tinh bất thường | 異常受精胚 | ok |
| Cleavage furrow | rãnh phân cắt | 分割溝 | unverified |
| Early cleavage failure | phân cắt sớm kém | 初期卵割不良 | ok |
| Embryonic genome activation (EGA, ZGA) | hoạt hóa bộ gen phôi | 胚性ゲノム活性化 | unverified |
| Nucleus | nhân | 核 | unverified |
| Fragmentation, fragment | mảnh vỡ bào tương | フラグメンテーション | ok |
| Multinucleation (MNB) | đa nhân | 多核, 多核胚, 多核割球 | ok |
| Compaction | nén chặt | コンパクション | ok |
| Apical polarity | phân cực đỉnh | 頂端極性, アピカルドメイン | unverified |
| Cell exclusion / excluded cell | loại tế bào / tế bào bị loại | — / 排除細胞 | unverified |
| Morula | phôi dâu | 桑実胚 | ok |
| Early blastocyst cells | tế bào phôi nang sớm | 初期胚盤胞 | unverified |
| Blastocoel | khoang phôi nang | 胞胚腔, 胚盤胞腔 | ok |
| Blastocyst collapse / re-expansion | co sụp / tái giãn nở phôi nang | 収縮 / 再拡張 | ok |
| Cytoplasmic strings | sợi bào tương | 細胞質ストリングス | ok |
| ICM lineage: epiblast / primitive endoderm (EPI, PrE) | nguyên bào phôi / nội bì nguyên thủy | エピブラスト／原始内胚葉 | unverified |
| Hatching | thoát màng | 孵化 / ハッチング | ok |
| Herniating trophectoderm | TE thoát vị qua lỗ zona | 透明帯から脱出する栄養外胚葉 | unverified |
| Zona opening | lỗ mở zona | 透明帯開口部 | unverified |
| Assisted hatching (AH) | hỗ trợ thoát màng | アシステッドハッチング, レーザー孵化補助術 | ok |
| Zona pellucida (ZP) | màng trong suốt | 透明帯 | ok. The JP / EN pair also occurs in a customer text |
| Cell membrane | — | 細胞膜 | The JP / EN pair occurs in a customer text |
| Vacuole | không bào | 空胞 | unverified |
| Smooth ER cluster (SER-a, SERC) | cụm lưới nội chất trơn | 滑面小胞体凝集 (SERC) | unverified |
| Refractile body | thể khúc xạ | 屈折体 | unverified |
| Morphokinetics | động học hình thái | 発生動態 | Use the new term only |
| Time-lapse (TLT) | chụp tua nhanh thời gian | タイムラプス | ok |
| Euploid / aneuploid / ploidy | nguyên bội / lệch bội / bội thể | 正倍数性 / 異数性 / 倍数性 | ok |
| Mosaic embryo | phôi khảm | モザイク胚 | ok |
| Vitrification / freeze-all | thủy tinh hóa / trữ toàn bộ phôi | ガラス化法 / 全胚凍結 | ok |
| Frozen embryo transfer (FET) / single embryo transfer (SET) | chuyển phôi trữ / chuyển một phôi | 凍結融解胚移植 / 単一胚移植 | ok |
| PGT-A | xét nghiệm lệch bội tiền làm tổ | 着床前胚染色体異数性検査 | ok |
| OHSS | hội chứng quá kích buồng trứng | 卵巣過剰刺激症候群 | ok |
| Implantation / clinical pregnancy / live birth / miscarriage | làm tổ / thai lâm sàng / sinh sống / sảy thai | 着床 / 臨床妊娠（GS＋） / 生産 / 流産（22週未満） | ok |
| Hours post insemination (hpi) | số giờ sau thụ tinh | 媒精後時間 | ok |
| Advanced medical care (Japan) | y tế tiên tiến | 先進医療 (A / B) | ok |
| Boundary / anchoring bias | — | 境界 / アンカリングバイアス | Other-AI list |
| tSB, tB | — | tSB, tB | Other-AI list. Keep |
