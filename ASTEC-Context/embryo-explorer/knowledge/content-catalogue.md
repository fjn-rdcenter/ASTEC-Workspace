---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1]
---
# Content catalogue of Embryo Explorer 1.1.1 (IDs and names)

Read from the built app 1.1.1 (build 2026-10-30, docs v0.4), from the data inlined in the app, by 2.4_Research_H on 2026-11-12 (T-20261112-04). English names are the app's own AI translation, not reviewed by an expert.

Lists what the app contains, by entity type. Numeric values (medians, P3–P97, rates) are **not** copied here: read them in the [embryology pages](../../shared/knowledge/domain/embryology/README.md), in the app (deep mode), or in the content source of the Embryo workspace. Field meanings: [content-model](content-model.md). Names in three languages with synonyms: [names-vi-ja-en](../../shared/knowledge/domain/embryology/names-vi-ja-en.md).

## Stages (10)

| ID | Name (EN) | Name (VI) | Day | Route `/stage/…` | Figure | Evidence |
|---|---|---|---|---|---|---|
| oocyte-gv | GV oocyte (germinal vesicle) | Noãn GV (túi mầm) | D0 | noan | oocyte-gv | verified |
| oocyte-mi | MI oocyte | Noãn MI | D0 | noan | oocyte-mi | verified |
| oocyte-mii | MII oocyte (mature) | Noãn MII (trưởng thành) | D0 | noan | oocyte-mii | verified |
| zygote | Zygote | Hợp tử | D1 | hop-tu | zygote-2pn | verified |
| cleavage-2 | Cleavage – 2 cells | Phân cắt – 2 tế bào | D1–D2 | phan-cat | cleavage-2 | verified |
| cleavage-4 | Cleavage – 4 cells | Phân cắt – 4 tế bào | D2 | phan-cat | cleavage-4 | verified |
| cleavage-8 | Cleavage – 8 cells | Phân cắt – 8 tế bào | D3 | phan-cat | cleavage-8 | verified |
| morula | Morula | Phôi dâu | D4 | phoi-dau | morula | verified |
| blastocyst | Blastocyst | Phôi nang | D5–D7 | phoi-nang | bl-exp-4 | verified |
| post-d7 | After D7 – implantation and embryonic development | Sau D7 – làm tổ và phôi | D6–D56 | sau-d7 | bl-exp-6 | needs-check |


## Milestones (37)

`mkind`: `event` = morphokinetic event (19), `observation` = recommended static observation time (8), `index` = derived interval (10).

| ID | Symbol | Name (EN) | Name (VI) | mkind | Stage | Formula | ICSI values | IVF values | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| t0 | t0 | Fertilization | Thụ tinh | event | zygote |  | yes | yes | verified |
| tpb2 | tPB2 | Polar body 2 | Thể cực 2 | event | zygote |  | yes |  | verified |
| tpna | tPNa | Pronuclear appearance | Tiền nhân xuất hiện | event | zygote |  | yes |  | verified |
| tpnf | tPNf | Pronuclear disappearance | Tiền nhân biến mất | event | zygote |  | yes | yes | verified |
| t2 | t2 | 2 cells | 2 tế bào | event | cleavage-2 |  | yes | yes | verified |
| t3 | t3 | 3 cells | 3 tế bào | event | cleavage-4 |  | yes |  | verified |
| t4 | t4 | 4 cells | 4 tế bào | event | cleavage-4 |  | yes | yes | verified |
| t5 | t5 | 5 cells | 5 tế bào | event | cleavage-8 |  | yes |  | conflict |
| t6 | t6 | 6 cells | 6 tế bào | event | cleavage-8 |  | yes |  | verified |
| t7 | t7 | 7 cells | 7 tế bào | event | cleavage-8 |  | yes |  | verified |
| t8 | t8 | 8 cells | 8 tế bào | event | cleavage-8 |  | yes | yes | conflict |
| t9 | t9+ | ≥ 9 cells | ≥ 9 tế bào | event | morula |  | yes |  | verified |
| tsc | tSC | Start of compaction | Bắt đầu nén chặt | event | morula |  | yes |  | verified |
| tm | tM | Morula | Phôi dâu | event | morula |  | yes | yes | verified |
| tsb | tSB | Start of blastocyst formation | Bắt đầu phôi nang | event | blastocyst |  | yes |  | conflict |
| tb | tB | Full blastocyst | Phôi nang đầy | event | blastocyst |  | yes | yes | conflict |
| teb | tEB | Expanded blastocyst | Phôi nang giãn nở | event | blastocyst |  | yes | yes | conflict |
| thn | tHN | Start of hatching | Bắt đầu thoát màng | event | blastocyst |  |  |  | verified |
| thb | tHB | Complete hatching | Thoát màng hoàn toàn | event | blastocyst |  | yes |  | conflict |
| obs-fert | D1·PN | Fertilization check | Kiểm tra thụ tinh | observation | zygote |  | yes | yes | verified |
| obs-tpnf | D1·PNf | PN disappearance | PN biến mất | observation | zygote |  | yes | yes | verified |
| obs-early-cleavage | D1·2TB | Early cleavage | Phân cắt sớm | observation | cleavage-2 |  | yes | yes | verified |
| obs-d2 | D2 | D2 | D2 | observation | cleavage-4 |  | yes | yes | verified |
| obs-d3 | D3 | D3 | D3 | observation | cleavage-8 |  | yes | yes | verified |
| obs-d4 | D4 | D4 | D4 | observation | morula |  | yes | yes | verified |
| obs-d5 | D5 | D5 – full blastocyst (tB) | D5 – phôi nang đầy (tB) | observation | blastocyst |  | yes | yes | verified |
| obs-d6-d7 | D6–D7 | D6 / D7 | D6 / D7 | observation | blastocyst |  |  |  | needs-check |
| vp | VP | Pronuclear duration | Thời gian tiền nhân | index | zygote | tPNf − tPNa | yes |  | needs-check |
| cc1 | cc1 | Cell cycle 1 | Chu kỳ tế bào 1 | index | cleavage-2 | ESHRE: ECC1 = t2 − tPB2 ✔ |  |  | needs-check |
| cc2 | cc2 | Cell cycle 2 | Chu kỳ tế bào 2 | index | cleavage-4 | t3 − t2 | yes |  | needs-check |
| cc2b | cc2b | cc2b / ECC2 | cc2b / ECC2 | index | cleavage-4 | t4 − t2 |  |  | needs-check |
| cc3 | cc3 | Cell cycle 3 | Chu kỳ tế bào 3 | index | cleavage-8 | t5 − t3 (Ciray) | yes |  | conflict |
| ecc3 | ECC3 | Embryo cell cycle 3 | Chu kỳ phôi 3 | index | cleavage-8 | t8 − t4 |  |  | needs-check |
| s2 | s2 | Cleavage 2 synchrony | Đồng bộ lần phân cắt 2 | index | cleavage-4 | t4 − t3 | yes |  | needs-check |
| s3 | s3 | Cleavage 3 synchrony | Đồng bộ lần phân cắt 3 | index | cleavage-8 | t8 − t5 | yes |  | needs-check |
| t5-t2 | t5−t2 | t5 − t2 | t5 − t2 | index | cleavage-8 |  |  |  | needs-check |
| tb-tsb | tB−tSB | Blastocyst formation rate | Tốc độ tạo phôi nang | index | blastocyst |  | yes |  | needs-check |


## Phenomena (42)

`Label` = `label.tl4` (label name proposed for TL4 annotation; 30 of 42 have one; a proposal of the Embryo project, not an agreed TL4 scheme: [Q-EEX-014](open-questions.md#q-eex-014-tl4-label-names-in-the-app)). `Diff.` = `detectDifficulty`. `Scenario` = timeline scenario that plays the phenomenon.

| ID | Name (EN) | Name (VI) | Abbr | Group | Severity | Diff. | Label | Scenario | Figure | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| noan-khong-lo | Giant oocyte | Noãn khổng lồ |  | oocyte | adverse | 1 | oocyte_giant |  | ph-oocyte-dysmorphism#f3 | verified |
| noan-kich-thuoc | Small / large oocyte | Noãn nhỏ / lớn |  | oocyte | atypical | 2 | oocyte_size (lt100 \| ge125) + measure (ooplasm \| zona) |  | oocyte-mii | needs-check |
| khong-bao | Oocyte vacuole > 25 µm | Không bào noãn > 25 µm |  | oocyte | atypical | 2 | oocyte_vacuole_gt25 |  | ph-oocyte-dysmorphism#f0 | verified |
| the-khuc-xa | Refractile body > 5 µm | Thể khúc xạ > 5 µm |  | oocyte | atypical | 3 | oocyte_refractile_gt5 |  | ph-oocyte-dysmorphism#f2 | verified |
| ser-a | Smooth endoplasmic reticulum aggregate (SER-a) | Cụm lưới nội chất trơn (SER-a) |  | oocyte | atypical | 3 | oocyte_ser_a |  | ph-oocyte-dysmorphism#f1 | verified |
| pb1-pvs | Large PB1, wide perivitelline space | Thể cực 1 to, khoang quanh noãn rộng |  | oocyte | atypical | 3 |  |  | oocyte-mii | verified |
| pn-khong-thay | PN not observed (formerly 0PN) | Không thấy tiền nhân (0PN cũ) |  | zygote | atypical | 3 | fert_pn_not_observed |  | ph-pn-variants#f0 | verified |
| pn-1 | One pronucleus (1PN) | Một tiền nhân (1PN) |  | zygote | atypical | 3 | fert_1pn |  | ph-pn-variants#f1 | verified |
| pn-2-1 | 2.1PN (very small extra pronucleus) | 2.1PN (tiền nhân phụ rất nhỏ) |  | zygote | atypical | 4 | fert_2_1pn |  | ph-pn-variants#f3 | conflict |
| pn-3 | Three or more pronuclei (≥ 3PN) | Ba tiền nhân trở lên (≥ 3PN) |  | zygote | adverse | 2 | fert_ge3pn |  | ph-pn-variants#f4 | verified |
| pn-khong-ap-sat | Nonapposed pronuclei | Tiền nhân không áp sát |  | zygote | adverse | 3 | fert_pn_not_apposed |  | ph-pn-variants#f5 | conflict |
| halo | Cytoplasmic halo (halo) | Quầng bào tương (halo) |  | zygote | normal | 2 |  |  | zygote-2pn | verified |
| dc | Direct cleavage (DC) | Phân cắt trực tiếp (DC) | DC | cleavage | adverse | 2 | event_dc (+ khoảng chụp) | sc-dc | ph-dc | conflict |
| dc2-idc | Later DC (2→5) and immediate DC (IDC 1→4) | DC muộn (2→5) và DC tức thì (IDC 1→4) |  | cleavage | adverse | 2 | event_dc (idc \| dc2) + lần phân cắt |  | ph-dc-variants | verified |
| phan-cat-nhanh | Rapid cleavage | Phân cắt nhanh |  | cleavage | atypical | 2 | event_rapid_cleavage (cc2 giờ) | sc-rapid | ph-rapid-cleavage | conflict |
| rc | Reverse cleavage (RC) | Phân cắt ngược (RC) | RC | cleavage | adverse | 4 | event_rc (+ số lần) | sc-rc | ph-rc | conflict |
| ac | Absent cleavage (AC) | Phân cắt vắng (AC) | AC | cleavage | adverse | 3 | event_ac | sc-ac | ph-ac | needs-check |
| cc | Chaotic cleavage (CC) | Phân cắt hỗn loạn (CC) | CC | cleavage | adverse | 3 | event_cc |  | ph-cc | needs-check |
| cl | Cell lysis (CL) | Tiêu tế bào (CL) | CL | cleavage | adverse | 3 | event_cl | sc-cl | ph-cl | needs-check |
| mnb | Multinucleation (MNB) | Đa nhân (MNB) | MNB | cleavage | atypical | 4 | event_mnb (mnb_def: ge2\|ge3) | sc-mnb | ph-mnb | conflict |
| manh-vo | Fragmentation | Mảnh vỡ (fragmentation) |  | cleavage | atypical | 3 | fragmentation_level + scale_version |  | ph-fragmentation | conflict |
| uneven | Unequal cells (2/4/8-cell stages) | Tế bào không đều (2/4/8 TB) |  | cleavage | atypical | 3 |  |  | ph-uneven-2cell | verified |
| khong-bao-phoi-bao | Blastomere vacuole | Không bào trong phôi bào |  | cleavage | atypical | 3 | blastomere_vacuole (đối chứng MNB) |  | ph-blastomere-vacuole | needs-check |
| hap-thu-manh-vo | Fragment reabsorption | Hấp thu mảnh vỡ |  | cleavage | normal | 3 |  |  | ph-fragment-resorption | verified |
| ngung-phat-trien | Developmental arrest | Ngừng phát triển |  | cleavage | adverse | 2 |  |  | ph-arrest | needs-check |
| wobbling | Wobbling | Lắc lư (wobbling) |  | cleavage | normal | 1 |  |  | cleavage-4 | verified |
| twist-crumble | Twist-and-crumble | Xoắn và vỡ vụn (twist-and-crumble) |  | cleavage | atypical | 3 |  |  | cleavage-8 | verified |
| soi-quanh-noan | Perivitelline threads | Sợi quanh noãn |  | zygote | normal | 3 |  |  | zygote-2pn | verified |
| mat-phang-phan-cat | First cleavage plane | Mặt phẳng phân cắt đầu |  | cleavage | atypical | 4 |  |  | cleavage-2 | verified |
| nen-som | Early compaction (< 8 cells) | Nén sớm (< 8 tế bào) |  | morula | atypical | 3 | compaction_early (số TB lúc tSC) |  | morula | verified |
| exclusion | Partial compaction – exclusion | Nén một phần – loại tế bào |  | morula | atypical | 3 | event_exclusion | sc-exclusion | ph-exclusion | needs-check |
| extrusion | Partial compaction – extrusion | Nén một phần – đẩy tế bào ra |  | morula | atypical | 3 | event_extrusion | sc-extrusion | ph-extrusion | needs-check |
| co-sup | Collapse | Co sụp (collapse) |  | blastocyst | atypical | 2 | event_collapse (+ số lần, ngưỡng ≥ 50 %) | sc-collapse | ph-collapse | conflict |
| soi-bao-tuong | Cytoplasmic strings | Sợi bào tương |  | blastocyst | positive | 4 | blast_cytoplasmic_strings (dấu hiệu tốt) |  | ph-strings | verified |
| thoat-mang | Hatching | Thoát màng (hatching) |  | blastocyst | normal | 2 | mốc tHN, tHB | sc-hatching | ph-hatching | verified |
| thoat-mang-som-ky-thuat | Early hatching through a procedural opening | Thoát màng sớm qua lỗ kỹ thuật |  | blastocyst | technical | 2 |  |  | ph-hatching#f3 | needs-check |
| hai-icm | Two ICM clusters | Hai khối ICM |  | blastocyst | adverse | 3 | blast_two_icm |  | ph-two-icm | verified |
| phoi-nang-cham | Delayed blastocyst (D6/D7) | Phôi nang chậm (D6/D7) |  | blastocyst | atypical | 1 | blast_day (D5 \| D6 \| D7) |  | bl-exp-3 | verified |
| icm-te-thap | ICM / TE grade C–D | ICM / TE bậc C–D |  | blastocyst | adverse | 3 | blast_icm (A–D) + blast_te (A–D) |  | gardner-variants#f2 | verified |
| manh-trong-khoang | Intracavitary debris / degenerated TE | Mảnh / TE thoái hóa trong khoang |  | blastocyst | atypical | 3 |  |  | gardner-variants#f7 | needs-check |
| icm-vang | 'Absent' ICM | ICM 'vắng' |  | blastocyst | adverse | 4 |  |  | gardner-variants#f3 | needs-check |
| post-warm | Post-warming blastocyst | Phôi nang sau rã đông |  | post-warm | technical | 1 | meta post_warm = true (không gắn event_collapse) | sc-post-warm | ph-post-warm | needs-check |


## Scenarios (13)

| ID | Name (EN) | Name (VI) | Method | Post-warm | Keyframes | Morph | Evidence |
|---|---|---|---|---|---|---|---|
| sc-normal-icsi | Normal (ICSI, Bayram 2024) | Bình thường (ICSI, Bayram 2024) | icsi |  | 20 | linear | verified |
| sc-normal-ivf | Normal (conventional IVF) | Bình thường (IVF thường) | ivf |  | 20 | linear | needs-check |
| sc-dc | Direct cleavage 1→3 (DC) | Phân cắt trực tiếp 1→3 (DC) | icsi |  | 7 | step | needs-check |
| sc-rapid | Rapid cleavage (cc2 < 5 h) | Phân cắt nhanh (cc2 < 5 h) | icsi |  | 21 | step | needs-check |
| sc-rc | Reverse cleavage 4→3 (RC) | Phân cắt ngược 4→3 (RC) | icsi |  | 23 | step | needs-check |
| sc-ac | Absent cleavage (AC) | Phân cắt vắng (AC) | icsi |  | 7 | step | needs-check |
| sc-cl | Cell lysis 4→3 (CL) | Tiêu tế bào 4→3 (CL) | icsi |  | 10 | step | needs-check |
| sc-mnb | Multinucleation at 2 cells (MNB) | Đa nhân ở 2 tế bào (MNB) | icsi |  | 22 | linear | needs-check |
| sc-exclusion | Partial compaction – exclusion | Nén một phần – loại tế bào | icsi |  | 20 | linear | needs-check |
| sc-extrusion | Partial compaction – extrusion | Nén một phần – đẩy tế bào ra | icsi |  | 21 | linear | needs-check |
| sc-collapse | Collapse and re-expansion | Co sụp và tái giãn nở | icsi |  | 23 | linear | needs-check |
| sc-post-warm | Post-warming blastocyst | Phôi nang sau rã đông | icsi | yes | 3 | linear | needs-check |
| sc-hatching | Hatching | Thoát màng | icsi |  | 20 | linear | needs-check |


## Gardner grading (21)

| ID | Kind | Grade | Text (EN) | Figure / variant | Context |
|---|---|---|---|---|---|
| exp-1 | expansion | 1 | Early blastocyst – cavity < 1/2 of embryo volume | bl-exp-1 |  |
| exp-2 | expansion | 2 | Cavity ≥ 1/2 of volume | bl-exp-2 |  |
| exp-3 | expansion | 3 | Full blastocyst – cavity fills the embryo | bl-exp-3 |  |
| exp-4 | expansion | 4 | Expanded – increased volume, clearly thinner zona | bl-exp-4 |  |
| exp-5 | expansion | 5 | Hatching – TE emerges through the zona | bl-exp-5 |  |
| exp-6 | expansion | 6 | Completely hatched | bl-exp-6 |  |
| grade-a-icm | icm | A | Many tightly packed cells | icm-A |  |
| grade-a-te | te | A | Many cells, cohesive epithelium | te-A |  |
| grade-b-icm | icm | B | A few loosely grouped cells | icm-B |  |
| grade-b-te | te | B | Few cells, loose epithelium | te-B |  |
| grade-c-icm | icm | C | Very few cells | icm-C |  |
| grade-c-te | te | C | Very few, large cells | te-C |  |
| grade-d-icm | icm | D | No cells seen / degenerated cells | icm-D |  |
| grade-d-te | te | D | Sparse, degenerated cells around the ICM | te-D |  |
| rule-1 | rule |  | ICM/TE grades A or B rank above C. |  | both |
| rule-2 | rule |  | Stage 1/2 expanded blastocyst ranks above embryos with ICM or TE grade C. |  | both |
| rule-3 | rule |  | ICM C ranks above TE C. |  | both |
| rule-4 | rule |  | D5 blastocysts rank above D6. |  | frozen-d5-d6 |
| rule-5 | rule |  | Expansion 4–6 > 3 > 2 > 1. |  | both |
| rule-6 | rule |  | TE A ranks above TE B. |  | both |
| rule-7 | rule |  | ICM A ranks above ICM B. |  | both |


## Parts (47)

`layer`: `visible` (33), `marker` (9, drawing aids), `molecular` (5, not visible under normal optics). `visibility`: `hmc` (42), `stain-only` (4), `polscope-only` (1).

| ID / term | Name (EN) | Layer | Visibility | Stages | Evidence |
|---|---|---|---|---|---|
| zona | Zona pellucida | visible | hmc | 9 | needs-check |
| pvs | Perivitelline space | visible | hmc | 9 | verified |
| ooplasm | Ooplasm (oocyte cytoplasm) | visible | hmc | 4 | needs-check |
| germinal-vesicle | Germinal vesicle / Metaphase I / II | visible | hmc | 1 | needs-check |
| meiotic-spindle | Meiotic spindle (MII spindle) | molecular | polscope-only | 2 | needs-check |
| polar-body | Polar body | visible | hmc | 5 | needs-check |
| polar-body-1 | Polar body | visible | hmc | 3 | needs-check |
| polar-body-2 | Polar body | visible | hmc | 2 | needs-check |
| pronucleus | Pronucleus | visible | hmc | 1 | needs-check |
| npb | Nucleolar precursor bodies | visible | hmc | 1 | needs-check |
| halo | Cytoplasmic halo | visible | hmc | 1 | needs-check |
| parental-genomes | Parental genomes (on the first mitotic spindle) | molecular | stain-only | 1 | verified |
| blastomere | Blastomere | visible | hmc | 3 | needs-check |
| cleavage-furrow | Cleavage furrow | visible | hmc | 3 | verified |
| embryonic-genome-activation | Embryonic genome activation | molecular | stain-only | 2 | needs-check |
| fragment | Fragmentation / fragment | visible | hmc | 3 | verified |
| compaction | Compaction | visible | hmc | 1 | needs-check |
| morula | Morula | visible | hmc | 1 | needs-check |
| apical-polarity | Apical polarity (apical domain) | molecular | stain-only | 1 | verified |
| early-blastocyst-cells | Early blastocyst (cavitating) cells | visible | hmc | 1 | needs-check |
| blastocoel | Blastocoel (blastocyst cavity) | visible | hmc | 1 | needs-check |
| te | Trophectoderm | visible | hmc | 1 | needs-check |
| icm | Inner cell mass | visible | hmc | 1 | needs-check |
| icm-lineage-nanog-gata6 | ICM lineage: epiblast / primitive endoderm (NANOG / GATA6) | molecular | stain-only | 1 | needs-check |
| herniating-te | Herniating trophectoderm | visible | hmc | 1 | needs-check |
| zona-opening | Zona opening (hatching site / laser hole) | visible | hmc | 1 | needs-check |
| cytoplasmic-strings | Cytoplasmic strings | visible | hmc | 1 | needs-check |
| vacuole | Vacuole | visible | hmc | 3 | verified |
| ser-cluster | Smooth endoplasmic reticulum cluster / aggregate | visible | hmc | 3 | verified |
| refractile-body | Refractile body (lipofuscin inclusion) | visible | hmc | 3 | verified |
| nucleus | Nucleus (blastomere nuclear status) | visible | hmc | 3 | verified |
| excluded-cell | Excluded cell | visible | hmc | 1 | needs-check |
| marker-warn |  | marker | hmc | 0 | verified |
| marker-bad |  | marker | hmc | 0 | verified |
| interval-lt-5h |  | marker | hmc | 0 | verified |
| tripolar-spindle |  | marker | hmc | 0 | verified |
| te-zona-gap |  | marker | hmc | 0 | verified |
| technical-hole |  | marker | hmc | 0 | verified |
| normal-size-reference |  | marker | hmc | 0 | verified |
| post-warm |  | marker | hmc | 0 | verified |
| scale-20um |  | marker | hmc | 0 | verified |
| endometrium |  | visible | hmc | 1 | needs-check |
| syncytiotrophoblast |  | visible | hmc | 1 | needs-check |
| cytotrophoblast |  | visible | hmc | 1 | needs-check |
| embryonic-disc |  | visible | hmc | 1 | needs-check |
| amniotic-cavity |  | visible | hmc | 1 | needs-check |
| yolk-sac |  | visible | hmc | 1 | needs-check |


English part names come from the glossary entry with the same ID; 12 marker / helper terms have their names in the UI key `term.<id>` instead.


## After D7 — implantation steps (6) and Carnegie stages (23)

| ID | Name (EN) | Name (VI) | Carnegie | Evidence |
|---|---|---|---|---|
| ld-thoat-mang | Hatching | Thoát màng | cs3 | needs-check |
| ld-ap-sat | Apposition | Áp sát (apposition) | cs4 | needs-check |
| ld-bam-dinh | Adhesion | Bám dính (adhesion) | cs4 | needs-check |
| ld-xam-nhap | Invasion | Xâm nhập (invasion) | cs5 | needs-check |
| ld-hoan-tat-vui | Complete embedding | Hoàn tất vùi | cs5 | needs-check |
| ld-hcg | First appearance of hCG | hCG xuất hiện | cs5 | verified |


Carnegie: `cs1` … `cs23` (fields `cs`, `ageDays`, `features`); evidence: 20 `needs-check`, 3 `conflict`; main source US-205.


## Cryopreservation steps (8)

| ID | Name (EN) | Name (VI) | Post-warm flag | Evidence |
|---|---|---|---|---|
| cr-thu-nho | Artificial shrinkage | Thu nhỏ nhân tạo |  | needs-check |
| cr-es | Equilibration solution (ES) | Dung dịch cân bằng (ES) |  | needs-check |
| cr-vs | Vitrification solution (VS) | Dung dịch thủy tinh hóa (VS) |  | needs-check |
| cr-nap-que | Carrier loading and liquid nitrogen immersion | Nạp que và nhúng nitơ lỏng |  | needs-check |
| cr-ra-dong | Multistep warming | Rã đông nhiều bước |  | needs-check |
| cr-ra-dong-1-buoc | 1-step warming | Rã đông 1 bước |  | verified |
| cr-song-sau-ra | Reculture – survival rate | Nuôi lại – tỷ lệ sống | yes | verified |
| cr-sau-ra-dong-tl | Post-warming embryo on time-lapse | Phôi sau rã đông trên time-lapse | yes | needs-check |


## Ask — "what do I see?" (26 observations)

| ID | Stage group | Observation (EN) | Candidates |
|---|---|---|---|
| noan-to | noan | The oocyte appears abnormally large | phenomena:noan-khong-lo, phenomena:noan-kich-thuoc |
| noan-bong-tron | noan | Round / disc-like structures in the ooplasm | phenomena:khong-bao, phenomena:ser-a, free:giot-lipid |
| noan-hat-sang | noan | Bright, glistening granules | phenomena:the-khuc-xa, free:the-cuc |
| noan-pvs-rong | noan | Large polar body / wide perivitelline space | phenomena:pb1-pvs |
| hop-tu-so-pn | hop-tu | Pronuclear count other than 2 | phenomena:pn-khong-thay, phenomena:pn-1, phenomena:pn-3, phenomena:pn-2-1 |
| hop-tu-pn-xa | hop-tu | The two pronuclei are far apart | phenomena:pn-khong-ap-sat |
| hop-tu-vien-sang | hop-tu | Bright rim around the cytoplasm / strands in the space | phenomena:halo, phenomena:soi-quanh-noan |
| pc-nhay-1-3 | phan-cat | Cell count jumps 1 → 3 (or 2 → 5) | phenomena:dc, phenomena:phan-cat-nhanh, phenomena:dc2-idc, phenomena:pn-3 |
| pc-giam | phan-cat | Cell count decreases | phenomena:rc, phenomena:cl, free:che-khuat, phenomena:hap-thu-manh-vo |
| pc-ranh-khong-tach | phan-cat | A furrow forms without separation | phenomena:ac, phenomena:cc |
| pc-nhieu-nhan | phan-cat | A cell with multiple 'nuclei' / round structures | phenomena:mnb, phenomena:khong-bao-phoi-bao, free:che-khuat |
| pc-manh | phan-cat | Many small fragments between cells | phenomena:manh-vo, phenomena:cc, free:the-cuc, phenomena:hap-thu-manh-vo |
| pc-to-nho | phan-cat | Unequal cell sizes | phenomena:uneven, phenomena:mat-phang-phan-cat |
| pc-dung-lai | phan-cat | No further embryo cleavage / wobbling | phenomena:ngung-phat-trien, phenomena:wobbling, phenomena:twist-crumble |
| pd-te-bao-ngoai | phoi-dau | Cells outside the compacted mass | phenomena:exclusion, phenomena:extrusion, phenomena:manh-vo, phenomena:cl |
| pd-nen-som | phoi-dau | Compaction before reaching 8 cells | phenomena:nen-som |
| pn-khoang-xep | phoi-nang | The cavity collapses and re-expands | phenomena:co-sup, free:tho-sinh-ly, phenomena:post-warm, free:thu-nho-nhan-tao |
| pn-soi | phoi-nang | Fine strands within the cavity | phenomena:soi-bao-tuong |
| pn-icm | phoi-nang | ICM difficult to see / two clusters / intracavitary debris | phenomena:icm-vang, free:icm-ngoai-fp, phenomena:hai-icm, phenomena:manh-trong-khoang, phenomena:icm-te-thap |
| pn-thoat | phoi-nang | Trophectoderm protrudes beyond the zona | phenomena:thoat-mang, phenomena:thoat-mang-som-ky-thuat, free:te-ket-sinh-thiet |
| pn-cham | phoi-nang | No blastocyst formation by D5 | phenomena:phoi-nang-cham, phenomena:ngung-phat-trien |
| rd-co-nho | sau-ra-dong | The embryo shrinks immediately after warming | phenomena:post-warm |
| hop-tu-khong-thay-pn | hop-tu | PN not observed at assessment | phenomena:pn-khong-thay, parts:pronucleus, phenomena:pn-1 |
| pc-te-bao-tan | phan-cat | One cell darkens and disappears | phenomena:cl, phenomena:rc, phenomena:ngung-phat-trien |
| pc-manh-canh-zona | phan-cat | Small pieces next to the zona, outside the cells | free:the-cuc, phenomena:manh-vo |
| rd-khong-tai-gian | sau-ra-dong | A warmed embryo has not yet re-expanded | phenomena:post-warm, phenomena:ngung-phat-trien, free:thu-nho-nhan-tao |


## Free look-alikes (7)

Things that are not phenomena but are confused with them (targets `free:<id>`).

| ID | Name (EN) | Name (VI) |
|---|---|---|
| che-khuat | Occlusion | Che khuất (occlusion) |
| giot-lipid | Lipid droplets / cytoplasmic granules | Giọt lipid / hạt bào tương |
| the-cuc | Polar bodies / polar body fragments | Thể cực / mảnh thể cực |
| tho-sinh-ly | Physiological 'breathing' (contraction < 50 %) | 'Thở' sinh lý (co < 50 %) |
| thu-nho-nhan-tao | Artificial shrinkage | Thu nhỏ nhân tạo |
| te-ket-sinh-thiet | TE trapped in the biopsy opening | TE kẹt qua lỗ sinh thiết |
| icm-ngoai-fp | ICM outside the focal plane | ICM ngoài mặt phẳng tiêu cự |


## Abbreviations (61)

By kind: term 37, org 10, index 4, unit 3, milestone 3, score 2, day 1, product 1. Three entries match by regular expression (`match`), e.g. Carnegie stage codes.

| ID | Abbr | English | Kind | Link |
|---|---|---|---|---|
| fp | FP | focal plane | term |  |
| tb-cell | TB | blastomere / cell | term | glossary:blastomere |
| hmc | HMC | Hoffman modulation contrast | term |  |
| polscope | PolScope | PolScope (polarised light microscopy) | term | glossary:meiotic-spindle |
| pn0 | 0PN | no pronucleus observed | term | glossary:pn-not-observed |
| pn1 | 1PN | one pronucleus | term | phenomena:pn-1 |
| pn2 | 2PN | two pronuclei | term | glossary:pronucleus |
| pn21 | 2.1PN | 2.1PN (two pronuclei plus a micro-pronucleus) | term | phenomena:pn-2-1 |
| cc-chaotic | CC | chaotic cleavage | term | phenomena:cc |
| ac | AC | absent cleavage | term | phenomena:ac |
| cl | CL | cell lysis | term | phenomena:cl |
| idc | IDC | instant direct cleavage | term | phenomena:dc2-idc |
| dc2 | DC2 | direct cleavage at the second division | term | phenomena:dc2-idc |
| ser | SER | smooth endoplasmic reticulum | term | glossary:ser-cluster |
| cs | CS | Carnegie stage | index |  |
| p-pct | P3–P97 | 3rd–97th percentile | unit |  |
| d-day | D0–D7 | day after insemination | day |  |
| kid | KID | known implantation data | term |  |
| kidscore | KIDScore | KIDScore (Vitrolife) | score |  |
| idascore | iDAScore | iDAScore (Vitrolife) | score |  |
| tl4 | TL4 | TL4 (in-house time-lapse software) | product |  |
| ai | AI | artificial intelligence | term |  |
| rct | RCT | randomised controlled trial | term |  |
| pgt | PGT | preimplantation genetic testing | term | glossary:pgt-a |
| eshre | ESHRE | European Society of Human Reproduction and Embryology | org |  |
| asrm | ASRM | American Society for Reproductive Medicine | org |  |
| jsog | JSOG | Japan Society of Obstetrics and Gynecology | org |  |
| jsrm | JSRM | Japan Society for Reproductive Medicine | org |  |
| jsfi | JSFI | Japan Society of Fertilization and Implantation | org |  |
| hfea | HFEA | Human Fertilisation and Embryology Authority | org |  |
| sart | SART | Society for Assisted Reproductive Technology | org |  |
| unsw | UNSW | University of New South Wales | org |  |
| anzard | ANZARD | Australian and New Zealand Assisted Reproduction Database | org |  |
| fda | FDA | Food and Drug Administration | org |  |
| hcg | hCG | human chorionic gonadotropin | term |  |
| kpi | KPI | key performance indicator | index |  |
| cc-by | CC BY / CC BY-NC / CC0 | Creative Commons licence | term |  |
| pd | PD | public domain | term |  |
| doi | DOI | digital object identifier | term |  |
| url | URL | uniform resource locator | term |  |
| file-format | PDF / HTML / SVG / JSON / CSV / ZIP | file format | term |  |
| api | API | application programming interface | term |  |
| ofl | OFL / SIL | SIL Open Font License | term |  |
| id | ID | identifier | term |  |
| tre | tRE | time of re-expansion | milestone | phenomena:post-warm |
| tcre | tCRE | time of complete re-expansion | milestone | phenomena:post-warm |
| rr | RR | relative risk | unit |  |
| or | OR | odds ratio | unit |  |
| tpn-each | tPN1a / tPN2a / tPN1f / tPN2f | appearance / fading time of pronucleus 1 or 2 | milestone | milestones:tpna |
| es-vs | ES / VS | equilibration solution / vitrification solution | term |  |
| cpa | CPA | cryoprotectant agent | term |  |
| eg-dmso | EG / DMSO | ethylene glycol / dimethyl sulfoxide | term |  |
| cc3a | cc3a / cc3a–d | third cell cycle per blastomere (ESHRE) | index | milestones:cc3 |
| ecc2 | ECC2 | embryo cell cycle 2 | index | milestones:cc2b |
| nanog-gata6 | NANOG / GATA6 | NANOG / GATA6 lineage markers | term | glossary:icm-lineage-nanog-gata6 |
| micro-pn | micro-PN / Micro-PN | micro-pronucleus | term | phenomena:pn-2-1 |
| fc | FC | fast cleavage | term | phenomena:phan-cat-nhanh |
| dc1 | DC1 | direct cleavage at the first division | term | phenomena:dc |
| rc-plus | RC+ | embryo with reverse cleavage | term | phenomena:rc |
| nst | NST | chromosome | term |  |
| bv | BV | hospital | term |  |
