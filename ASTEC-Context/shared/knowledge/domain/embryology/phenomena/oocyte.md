---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Oocyte phenomena (D0)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: part 1 · [part 2](oocyte-2.md)


On this page:

| Phenomenon | Vietnamese | Severity | Scenario | Evidence |
|---|---|---|---|---|
| [Giant oocyte](#noan-khong-lo--giant-oocyte) | Noãn khổng lồ | adverse | | ✔ verified |
| [Small / large oocyte](#noan-kich-thuoc--small--large-oocyte) | Noãn nhỏ / lớn | atypical | | ⚠ needs-check |
| [Oocyte vacuole > 25 µm](#khong-bao--oocyte-vacuole--25-μm) | Không bào noãn > 25 µm | atypical | | ✔ verified |
| [Refractile body > 5 µm](#the-khuc-xa--refractile-body--5-μm) | Thể khúc xạ > 5 µm | atypical | | ✔ verified |
| [Smooth endoplasmic reticulum aggregate (SER-a)](#ser-a--smooth-endoplasmic-reticulum-aggregate-ser-a) | Cụm lưới nội chất trơn (SER-a) | atypical | | ✔ verified |
| [Large PB1, wide perivitelline space](#pb1-pvs--large-pb1-wide-perivitelline-space) | Thể cực 1 to, khoang quanh noãn rộng | atypical | | ✔ verified |

Each block below uses the fixed frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords · Sources.

## noan-khong-lo — Giant oocyte

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Giant oocyte | Noãn khổng lồ | 巨大卵子 | `noan-khong-lo` |

### Summary

Oocyte diameter > 180 µm; exclusion is advised because of chromosomal abnormality risk.

Plain explanation: An abnormally large oocyte (> 180 µm, nearly one and a half times normal). The only oocyte feature for which Istanbul 2025 recommends exclusion.

| Field | Value |
|---|---|
| Group | oocyte |
| Severity (app class) | adverse |
| When it can occur | basis: stage |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `oocyte_giant` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 1 |
| Evidence | ✔ verified |
| Record cites | EU-001 section 2 [R] |

TL4 relevance: Measure diameter with a ruler at the same magnification; do not estimate visually.

### Recognition features

On time-lapse, frame by frame:
- Frame 3: 195 µm oocyte versus a 110 µm dashed reference ring – measure at the same magnification. (figure `ph-oocyte-dysmorphism#f3`)

Detection note: Easy to measure when the image has a scale bar.

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Small / large oocyte](#noan-kich-thuoc--small--large-oocyte) | Measure at the same magnification: giant means > 180 µm | 1 frame | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-noan-khong-lo` |

Named as a look-alike in: [Small / large oocyte](#noan-kich-thuoc--small--large-oocyte)

Observation entries that lead here: [The oocyte appears abnormally large](../what-do-i-see.md#noan-to--the-oocyte-appears-abnormally-large)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [GV oocyte (germinal vesicle)](../stages/oocyte-gv.md) · [MI oocyte](../stages/oocyte-mi.md) · [MII oocyte (mature)](../stages/oocyte-mii.md)

### Search keywords (VI / JA / EN)

- VI: Noãn khổng lồ
- JA: 巨大卵子
- EN: Giant oocyte
- IDs / labels: `noan-khong-lo` · `oocyte_giant`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-khong-lo`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-noan-khong-lo`

## noan-kich-thuoc — Small / large oocyte

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Small / large oocyte | Noãn nhỏ / lớn | 小型／大型卵子 | `noan-kich-thuoc` |

### Summary

Oocytes < 100 µm or ≥ 125 µm have very low potential; Istanbul 2025 does not specify cytoplasm-only versus zona-inclusive measurement.

Plain explanation: Oocytes < 100 µm or ≥ 125 µm generally perform poorly. Measurement is not standardized, so the app assumes cytoplasmic diameter.

| Field | Value |
|---|---|
| Group | oocyte |
| Severity (app class) | atypical |
| When it can occur | basis: stage |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `oocyte_size (lt100 \| ge125) + measure (ooplasm \| zona)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 table 2 [R] |

TL4 relevance: Specify measurement method (cytoplasm only or including the coat) in size labels.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Measure diameter in a denuded MII oocyte frame; specify cytoplasm-only or zona-inclusive.

Detection note: Measurement is not standardized ⚠.

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Giant oocyte](#noan-khong-lo--giant-oocyte) | Giant = > 180 µm; small/large = < 100 or ≥ 125 µm | 1 frame | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-noan-khong-lo` |

Named as a look-alike in: [Giant oocyte](#noan-khong-lo--giant-oocyte)

Observation entries that lead here: [The oocyte appears abnormally large](../what-do-i-see.md#noan-to--the-oocyte-appears-abnormally-large)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [GV oocyte (germinal vesicle)](../stages/oocyte-gv.md) · [MI oocyte](../stages/oocyte-mi.md) · [MII oocyte (mature)](../stages/oocyte-mii.md)

### Further detail (source documents)

- The favourable oocyte size is listed as 100 to < 125 µm, together with MII stage and only small vacuoles; below 100 µm or at 125 µm and above the potential is very low ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#tom-tat`).
- Istanbul 2025 (section 2 / Table 2) does not say whether the size is measured on the cytoplasm or on the whole oocyte including the zona ⚠. The app assumes the cytoplasm diameter because it fits the ~110 µm usually seen (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-kich-thuoc`).
- Example of the measurement problem 🔶: INT-203 measured 105.3 µm for the cytoplasm against 116.3 µm for the "oocyte diameter" (internal note R03-a) (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-kich-thuoc`).
- Evidence is split: the size limits are ✔ verified [EU-001]; the way of measuring is ⚠ needs-check (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-kich-thuoc`).

### Search keywords (VI / JA / EN)

- VI: Noãn nhỏ / lớn
- JA: 小型／大型卵子
- EN: Small / large oocyte
- IDs / labels: `noan-kich-thuoc` · `oocyte_size (lt100 | ge125) + measure (ooplasm | zona)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-kich-thuoc`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-noan-khong-lo`

## khong-bao — Oocyte vacuole > 25 µm

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Oocyte vacuole > 25 µm | Không bào noãn > 25 µm | 卵子空胞> 25 µm | `khong-bao` |

### Summary

A fluid-filled sac in the ooplasm; > 25 µm warrants attention.

Plain explanation: A fluid-filled sac inside the oocyte. Small ones are common; those > 25 µm warrant attention.

| Field | Value |
|---|---|
| Group | oocyte |
| Severity (app class) | atypical |
| When it can occur | basis: stage |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `oocyte_vacuole_gt25` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

TL4 relevance: Distinguish from SER and lipid droplets before labeling.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: A round sac > 25 µm with a sharp rim and clear lumen, stable across frames and planes. (figure `ph-oocyte-dysmorphism#f0`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Smooth endoplasmic reticulum aggregate (SER-a)](#ser-a--smooth-endoplasmic-reticulum-aggregate-ser-a) | SER is flat with soft margins and no sharp rim; vacuoles have sharp rims and clear lumens | ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-khong-bao` |
| [Lipid droplets / cytoplasmic granules](../look-alikes.md#giot-lipid--lipid-droplets--cytoplasmic-granules) | Lipid droplets are dark, without sharp rims or clear lumens | ≥ 3 FP, several frames | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-giot-lipid` |
| [Nucleus (blastomere nuclear status)](../parts-cleavage-blastocyst-2.md#nucleus--nucleus-blastomere-nuclear-status) | Vacuoles lack nucleoli and do not disappear before division | ≥ 3 FP, several frames | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-khong-bao` |

Named as a look-alike in: [Smooth endoplasmic reticulum aggregate (SER-a)](#ser-a--smooth-endoplasmic-reticulum-aggregate-ser-a) · [Large PB1, wide perivitelline space](#pb1-pvs--large-pb1-wide-perivitelline-space) · [2.1PN (very small extra pronucleus)](zygote.md#pn-2-1--21pn-very-small-extra-pronucleus) · [Three or more pronuclei (≥ 3PN)](zygote.md#pn-3--three-or-more-pronuclei--3pn)

Observation entries that lead here: [Round / disc-like structures in the ooplasm](../what-do-i-see.md#noan-bong-tron--round--disc-like-structures-in-the-ooplasm)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [MII oocyte (mature)](../stages/oocyte-mii.md)

### Search keywords (VI / JA / EN)

- VI: Không bào noãn > 25 µm
- JA: 卵子空胞> 25 µm
- EN: Oocyte vacuole > 25 µm
- IDs / labels: `khong-bao` · `oocyte_vacuole_gt25`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#khong-bao`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-giot-lipid`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-khong-bao`

## the-khuc-xa — Refractile body > 5 µm

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Refractile body > 5 µm | Thể khúc xạ > 5 µm | 屈折体 > 5 µm | `the-khuc-xa` |

### Summary

A refractile inclusion in the ooplasm; > 5 µm warrants attention.

Plain explanation: A glistening inclusion inside the oocyte; > 5 µm warrants attention.

| Field | Value |
|---|---|
| Group | oocyte |
| Severity (app class) | atypical |
| When it can occur | basis: stage |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `oocyte_refractile_gt5` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

TL4 relevance: Inside the oocyte membrane, not in the perivitelline space, unlike polar body fragments.

### Recognition features

On time-lapse, frame by frame:
- Frame 2: A bright inclusion inside the oocyte membrane, glistening across focal planes; > 5 µm warrants attention. (figure `ph-oocyte-dysmorphism#f2`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Polar bodies / polar body fragments](../look-alikes.md#the-cuc--polar-bodies--polar-body-fragments) | Refractile body lie inside the oocyte membrane; polar body fragments lie in the perivitelline space | ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-the-khuc-xa` |

Observation entries that lead here: [Bright, glistening granules](../what-do-i-see.md#noan-hat-sang--bright-glistening-granules)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [MII oocyte (mature)](../stages/oocyte-mii.md)

### Search keywords (VI / JA / EN)

- VI: Thể khúc xạ > 5 µm
- JA: 屈折体 > 5 µm
- EN: Refractile body > 5 µm
- IDs / labels: `the-khuc-xa` · `oocyte_refractile_gt5`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#the-khuc-xa`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-the-khuc-xa`

## ser-a — Smooth endoplasmic reticulum aggregate (SER-a)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Smooth endoplasmic reticulum aggregate (SER-a) | Cụm lưới nội chất trơn (SER-a) | 滑面小胞体凝集（SER-a） | `ser-a` |

### Summary

Visible SER aggregates in the ooplasm; fertilization is decided case by case, with offspring follow-up.

Plain explanation: A flat, softly bordered oocyte disc. Exclusion is not mandatory, but record it.

| Field | Value |
|---|---|
| Group | oocyte |
| Severity (app class) | atypical |
| When it can occur | basis: stage |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `oocyte_ser_a` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

TL4 relevance: Easily confused with vacuoles or PN; PN occur only after fertilization.

### Recognition features

On time-lapse, frame by frame:
- Frame 1: A flat disc with soft margins in the ooplasm, without a sharp rim or clear lumen. (figure `ph-oocyte-dysmorphism#f1`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Oocyte vacuole > 25 µm](#khong-bao--oocyte-vacuole--25-μm) | SER is flat with soft margins; vacuoles have sharp rims and clear lumens | 1 time point, ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ser` |
| [Pronucleus](../parts-oocyte-zygote-2.md#pronucleus--pronucleus) | PN occur only after fertilization and contain nucleolar precursor bodies (NPB) | 1 time point, ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ser` |

Named as a look-alike in: [Oocyte vacuole > 25 µm](#khong-bao--oocyte-vacuole--25-μm) · [2.1PN (very small extra pronucleus)](zygote.md#pn-2-1--21pn-very-small-extra-pronucleus)

Observation entries that lead here: [Round / disc-like structures in the ooplasm](../what-do-i-see.md#noan-bong-tron--round--disc-like-structures-in-the-ooplasm)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [MII oocyte (mature)](../stages/oocyte-mii.md)

### Search keywords (VI / JA / EN)

- VI: Cụm lưới nội chất trơn (SER-a)
- JA: 滑面小胞体凝集（SER-a）
- EN: Smooth endoplasmic reticulum aggregate (SER-a)
- IDs / labels: `ser-a` · `oocyte_ser_a`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#ser-a`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ser`

## pb1-pvs — Large PB1, wide perivitelline space

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Large PB1, wide perivitelline space | Thể cực 1 to, khoang quanh noãn rộng | 大きな第1極体、広い囲卵腔 | `pb1-pvs` |

### Summary

Large PB1 or wide perivitelline space; warrants attention, no µm cutoff.

Plain explanation: An enlarged polar body or wider-than-normal perivitelline space is only a feature warranting attention.

| Field | Value |
|---|---|
| Group | oocyte |
| Severity (app class) | atypical |
| When it can occur | basis: stage |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

TL4 relevance: No measurement cutoff – qualitative label.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: At MII, PB1 is large or the oocyte–zona gap is wider than usual; no µm cutoff.

Detection note: No quantitative cutoff.

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Oocyte vacuole > 25 µm](#khong-bao--oocyte-vacuole--25-μm) | The perivitelline space is outside the oocyte membrane; vacuoles are inside | 1 frame | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#khong-bao` |
| [Polar bodies / polar body fragments](../look-alikes.md#the-cuc--polar-bodies--polar-body-fragments) | Mark only abnormally large polar bodies; normal-sized polar bodies are normal | 1 frame | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-the-cuc` |

Observation entries that lead here: [Large polar body / wide perivitelline space](../what-do-i-see.md#noan-pvs-rong--large-polar-body--wide-perivitelline-space)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [MII oocyte (mature)](../stages/oocyte-mii.md)

### Search keywords (VI / JA / EN)

- VI: Thể cực 1 to, khoang quanh noãn rộng
- JA: 大きな第1極体、広い囲卵腔
- EN: Large PB1, wide perivitelline space
- IDs / labels: `pb1-pvs`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#khong-bao`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#pb1-pvs`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-the-cuc`
