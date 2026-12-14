---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Cleavage stage — abnormal division patterns and arrest (D1–D3)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: part 1 · [part 2](cleavage-division-patterns-2.md)


On this page:

| Phenomenon | Vietnamese | Severity | Scenario | Evidence |
|---|---|---|---|---|
| [Direct cleavage (DC)](#dc--direct-cleavage-dc) | Phân cắt trực tiếp (DC) | adverse | [Direct cleavage 1→3 (DC)](../scenarios/sc-dc.md) | 🔶 conflict |
| [Later DC (2→5) and immediate DC (IDC 1→4)](#dc2-idc--later-dc-25-and-immediate-dc-idc-14) | DC muộn (2→5) và DC tức thì (IDC 1→4) | adverse | | ✔ verified |
| [Rapid cleavage](#phan-cat-nhanh--rapid-cleavage) | Phân cắt nhanh | atypical | [Rapid cleavage (cc2 < 5 h)](../scenarios/sc-rapid.md) | 🔶 conflict |
| [Reverse cleavage (RC)](#rc--reverse-cleavage-rc) | Phân cắt ngược (RC) | adverse | [Reverse cleavage 4→3 (RC)](../scenarios/sc-rc.md) | 🔶 conflict |
| [Absent cleavage (AC)](cleavage-division-patterns-2.md#ac--absent-cleavage-ac) | Phân cắt vắng (AC) | adverse | [Absent cleavage (AC)](../scenarios/sc-ac.md) | ⚠ needs-check |
| [Chaotic cleavage (CC)](cleavage-division-patterns-2.md#cc--chaotic-cleavage-cc) | Phân cắt hỗn loạn (CC) | adverse | | ⚠ needs-check |
| [Cell lysis (CL)](cleavage-division-patterns-2.md#cl--cell-lysis-cl) | Tiêu tế bào (CL) | adverse | [Cell lysis 4→3 (CL)](../scenarios/sc-cl.md) | ⚠ needs-check |
| [Developmental arrest](cleavage-division-patterns-2.md#ngung-phat-trien--developmental-arrest) | Ngừng phát triển | adverse | | ⚠ needs-check |

Each block below uses the fixed frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords · Sources.

## dc — Direct cleavage (DC)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Direct cleavage (DC) | Phân cắt trực tiếp (DC) | Direct cleavage（DC） | `dc` |

### Summary

One cell produces 3 daughters through tripolar division, or two divisions occur < 5 h apart ([EU-307, 2012]). This overlaps [IMG-260, 2024]'s "rapid cleavage"; see definitions below.

Plain explanation: One cell divides directly into three instead of two. Early DC embryos rarely result in pregnancy.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | adverse |
| Abbreviation | DC |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t3](../timeline-events-d0-d3.md#t3--3-cells-t3) p3 (33.5 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_dc (+ khoảng chụp)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | 🔶 conflict |
| Record cites | EU-001 [R]; IMG-260 [O]; IMG-261 [R]; INT-306→INT-720 [O] |

TL4 relevance: Overlapping definitions (🔶): the app assigns event_dc when no 2-cell frame is present ([IMG-260, 2024]); cc2 > 0 and < 5 h is rapid cleavage. [EU-307, 2012] calls both DC. Record imaging interval with DC labels; long intervals create false DC.

In depth: Istanbul 2025 Table 5: deprioritize DC1 and continue culture to blastocyst. Later DC is less adverse than early DC ([US-306, 2016], US-306).

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Zygote after pronuclear fading (tPNf). (figure `ph-dc#f0`)
- Frame 1: Tripolar spindle: Y-shaped furrow. (figure `ph-dc#f1`)
- Frame 2: Three unequal cells, with no 2-cell stage. (figure `ph-dc#f2`)

Definitions by source:
- [EU-307, 2012] (broad definition): Tripolar 1 → 3 division or two divisions < 5 h apart, including a brief 2-cell stage. — EU-307 [P]
- [IMG-260, 2024] (app labeling definition): DC = 0 h at 2 cells (no 2-cell frame); a 2-cell duration > 0 and < 5 h is separately labeled "rapid cleavage". — IMG-260 [O]
- [INT-720, 2024]: IDC: direct zygote division into 3–4 cells; FC: 3–4 cells within < 5 h. Measured as cc2 = t3 − t2. — INT-306→INT-720 [O]

Detection note: Depends on imaging frequency.

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | [IMG-260, 2024] | 4–6 % | | IMG-260 [O] | 🔶 conflict |
| Rate | [IMG-261, 2024] | 3.8 % | 1→3, n = 884 | IMG-261 [R] | 🔶 conflict |
| Rate | Synthesis (via [INT-720, 2024]) | 8.3–26 % | First cleavage, 2PN embryos | INT-306→INT-720 [O] | 🔶 conflict |
| Prognosis ★ | [IMG-261, 2024] | 0/34 pregnancies | DC 1→3 | IMG-261 [R] | 🔶 conflict |
| Prognosis | [INT-720, 2024] | 0.43 % | IDC – usable blastocysts | INT-306→INT-720 [O] | 🔶 conflict |
| Prognosis | app display text | 1→3: 0/34 pregnancies · IDC: 0.43 % usable blastocysts | | | 🔶 conflict |
| Prognosis | note | [IMG-260]: once a blastocyst forms, DC does not affect live birth 🔶. | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Rapid cleavage](#phan-cat-nhanh--rapid-cleavage) | No 2-cell frame (cc2 ≈ 0) → DC; a 2-cell frame with cc2 < 5 h → rapid cleavage ([EU-307, 2012] groups both as DC). Imaging interval must be ≤ 10–15 minutes | Frames at 15–40 hpi | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc` |
| [Three or more pronuclei (≥ 3PN)](zygote.md#pn-3--three-or-more-pronuclei--3pn) | Check pronuclear count on D1 | D1 + t2/t3 | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc` |

Named as a look-alike in: [Three or more pronuclei (≥ 3PN)](zygote.md#pn-3--three-or-more-pronuclei--3pn) · [Later DC (2→5) and immediate DC (IDC 1→4)](#dc2-idc--later-dc-25-and-immediate-dc-idc-14) · [Rapid cleavage](#phan-cat-nhanh--rapid-cleavage) · [Chaotic cleavage (CC)](cleavage-division-patterns-2.md#cc--chaotic-cleavage-cc)

Observation entries that lead here: [Cell count jumps 1 → 3 (or 2 → 5)](../what-do-i-see.md#pc-nhay-1-3--cell-count-jumps-1--3-or-2--5)

### Related scenarios

- [Direct cleavage 1→3 (DC)](../scenarios/sc-dc.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Cleavage – 2 cells](../stages/cleavage-2.md)

### Further detail (source documents)

- DC can occur at the first, the second or a later cleavage (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).
- Recognition on time-lapse: the cell count jumps 1 → 3 (or 2 → 4 / 5) within one or a few frames, and t3 comes very close to t2 (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).
- Rate in a time-lapse cohort of 15,819 embryos: DC 4.38% of embryos, implantation 17.4% (4/23), not significantly different from the control ✔ [EU-308, 2017]. The total and the implantation rate were checked against the abstract; the rate of each single pattern comes from the manuscript and was not found in the abstract ⚠ (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rate-dc`).
- Second pattern 1 → 2 → 3: 5.9% of 884 embryos, live birth 13.5% versus 28.4% for normal cleavage ✔ [IMG-261] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).
- Istanbul 2025, Table 5: when a day-2 or day-3 embryo is transferred, DC1 (1 → 3), chaotic cleavage and RC are given lower priority and culture to the blastocyst stage is advised; DC2 (2 → 5) also ranks low ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-bat-thuong`).
- Multipolar division is described as the common mechanism behind DC (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#kieu-khac`).

### Search keywords (VI / JA / EN)

- VI: Phân cắt trực tiếp (DC) · phân cắt trực tiếp ở lần chia thứ nhất (1 → 3 tế bào)
- JA: Direct cleavage（DC）
- EN: Direct cleavage (DC) · DC · DC1 · direct cleavage at the first division
- IDs / labels: `dc` · `event_dc (+ khoảng chụp)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-307` (2012, observational, private, excerpt) · `IMG-260` (2024, review, open, fulltext) · `IMG-261` (2024, review, restricted, fulltext) · `INT-720` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-nhanh`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc`

## dc2-idc — Later DC (2→5) and immediate DC (IDC 1→4)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Later DC (2→5) and immediate DC (IDC 1→4) | DC muộn (2→5) và DC tức thì (IDC 1→4) | 後期DC（2→5）と即時DC（IDC 1→4） | `dc2-idc` |

### Summary

IDC: direct zygote division into 3–4 cells; DC2: one cell of a 2-cell embryo divides directly into 3 (2 → 5).

Plain explanation: DC variants: direct 1 → 4 division, or DC at the second division.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | adverse |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) p97 (54.6 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_dc (idc \| dc2) + lần phân cắt` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | ✔ verified |
| Record cites | INT-306→INT-720 [O]; IMG-261 [R] |

TL4 relevance: Record which cleavage shows DC (1, 2 or later).

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Reference frame – normal 2-cell embryo. (figure `ph-dc-variants#f0`)
- Frame 1: DC2: one cell of a 2-cell embryo divides directly into three (2 → 5 within one imaging interval). (figure `ph-dc-variants#f1`)
- Frame 2: Reference frame – zygote after pronuclear fading. (figure `ph-dc-variants#f2`)
- Frame 3: IDC: a zygote divides directly into four without a 2-cell stage. (figure `ph-dc-variants#f3`)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [INT-720, 2024] | 6.4 % | IDC, 14,462 2PN embryos | INT-306→INT-720 [O] | ✔ verified |
| Rate | [IMG-261, 2024] | 6.7 % | 2→5 | IMG-261 [R] | ✔ verified |
| Prognosis ★ | [INT-720, 2024] | 0.43 % | IDC – usable blastocysts (control 32.7 %) | INT-306→INT-720 [O] | ✔ verified |
| Prognosis | [IMG-261, 2024] | 15.3 % | 2→5 – live birth (normal 28.4 %) | IMG-261 [R] | ✔ verified |
| Prognosis | note | IDC developmental arrest: 95.5 %. | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Direct cleavage (DC)](#dc--direct-cleavage-dc) | Identify division number and daughter-cell count | Frames at 15–60 hpi | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc` |
| [Rapid cleavage](#phan-cat-nhanh--rapid-cleavage) | A true intervening 2- or 4-cell frame (cc > 0) indicates rapid cleavage | Frame interval ≤ 10–15 minutes | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc` |

Named as a look-alike in: [Rapid cleavage](#phan-cat-nhanh--rapid-cleavage)

Observation entries that lead here: [Cell count jumps 1 → 3 (or 2 → 5)](../what-do-i-see.md#pc-nhay-1-3--cell-count-jumps-1--3-or-2--5)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Cleavage – 4 cells](../stages/cleavage-4.md)

### Further detail (source documents)

- IDC carries a risk of chaotic distribution of chromosomes ✔ [INT-306] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).
- Istanbul 2025, Table 5: DC2 (2 → 5) is ranked low when a day-2 or day-3 embryo is chosen for transfer ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-bat-thuong`).

### Search keywords (VI / JA / EN)

- VI: DC muộn (2→5) và DC tức thì (IDC 1→4) · phân cắt trực tiếp tức thì 1 → 3–4 tế bào · phân cắt trực tiếp ở lần chia thứ hai (2 → 5 tế bào)
- JA: 後期DC（2→5）と即時DC（IDC 1→4）
- EN: Later DC (2→5) and immediate DC (IDC 1→4) · IDC · instant direct cleavage · DC2 · direct cleavage at the second division
- IDs / labels: `dc2-idc` · `event_dc (idc | dc2) + lần phân cắt`

### Sources

- Sources (year, kind, licence class, read level): `IMG-261` (2024, review, restricted, fulltext) · `INT-720` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc`

## phan-cat-nhanh — Rapid cleavage

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Rapid cleavage | Phân cắt nhanh | 急速分割 | `phan-cat-nhanh` |

### Summary

2-cell duration > 0 and < 5 h (DC = 0 h), per [IMG-260, 2024]. [EU-307, 2012] still calls this DC.

Plain explanation: The embryo remains at 2 cells for only a few hours before dividing again – between normal and DC.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t3](../timeline-events-d0-d3.md#t3--3-cells-t3) p97 (40.3 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_rapid_cleavage (cc2 giờ)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | 🔶 conflict |
| Record cites | IMG-260 [O]; EU-307 [P] |

TL4 relevance: Measure cc2 = t3 − t2; long imaging intervals may produce false DC.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: t2: the zygote becomes 2 cells; start measuring cc2. (figure `ph-rapid-cleavage#f0`)
- Frame 1: The 2-cell stage lasts > 0 and < 5 h (upper-right clock). (figure `ph-rapid-cleavage#f1`)
- Frame 2: T3 occurs early: cc2 = t3 − t2 < 5 h, but a true 2-cell frame is present. (figure `ph-rapid-cleavage#f2`)

Definitions by source:
- [IMG-260, 2024] (app labeling definition): 2-cell duration > 0 and < 5 h; DC requires a 0 h 2-cell stage. — IMG-260 [O]
- [EU-307, 2012]: Two divisions < 5 h apart were classified as DC. — EU-307 [P]

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [IMG-260, 2024] | 7–12 % | | IMG-260 [O] | ✔ verified |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Direct cleavage (DC)](#dc--direct-cleavage-dc) | A true 2-cell frame (cc2 > 0), per [IMG-260]; still DC under [EU-307, 2012] | Frame interval ≤ 10–15 minutes | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc` |
| [Later DC (2→5) and immediate DC (IDC 1→4)](#dc2-idc--later-dc-25-and-immediate-dc-idc-14) | IDC/FC: zygote reaches 3–4 cells; rapid cleavage only shortens the 2-cell stage | Frames at 15–40 hpi | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc` |

Named as a look-alike in: [Direct cleavage (DC)](#dc--direct-cleavage-dc) · [Later DC (2→5) and immediate DC (IDC 1→4)](#dc2-idc--later-dc-25-and-immediate-dc-idc-14)

Observation entries that lead here: [Cell count jumps 1 → 3 (or 2 → 5)](../what-do-i-see.md#pc-nhay-1-3--cell-count-jumps-1--3-or-2--5)

### Related scenarios

- [Rapid cleavage (cc2 < 5 h)](../scenarios/sc-rapid.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Cleavage – 2 cells](../stages/cleavage-2.md)

### Further detail (source documents)

- Fast cleavage (FC) as defined in [INT-306]: a zygote becomes 3–4 cells in < 5 h, measured as cc2 = t3 − t2. In a cohort of 14,462 2PN zygotes FC was 11.0% ✔ (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).
- Usable blastocysts: control 32.7%, FC 6.8%, IDC 0.43% ✔ [INT-306] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).
- FC embryos may be mosaic. Pregnancy per transfer was similar to the control in a small sample (42.6% versus 40.4%) ✔ [INT-306] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`).

### Search keywords (VI / JA / EN)

- VI: Phân cắt nhanh · phân cắt nhanh – từ 1 thành 3–4 tế bào trong < 5 h; biến thể của phân cắt trực tiếp ([INT-720, 2024]), khác IDC
- JA: 急速分割
- EN: Rapid cleavage · FC · fast cleavage
- IDs / labels: `phan-cat-nhanh` · `event_rapid_cleavage (cc2 giờ)`

### Sources

- Sources (year, kind, licence class, read level): `EU-307` (2012, observational, private, excerpt) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-nhanh`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-dc`

## rc — Reverse cleavage (RC)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Reverse cleavage (RC) | Phân cắt ngược (RC) | 逆分割（RC） | `rc` |

### Summary

Two separated cells fuse again (failed cytokinesis); cell count decreases before the 8-cell stage.

Plain explanation: Previously divided cells fuse, reducing count (e.g., 4 → 3), often leaving one large cell with 2 nuclei.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | adverse |
| Abbreviation | RC |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) p97 (65.5 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_rc (+ số lần)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 4 |
| Evidence | 🔶 conflict |
| Record cites | IMG-260 [O]; IMG-015 [O]; EU-318 [U]; EU-308 [U] |

TL4 relevance: Distinguish from occlusion and fragment reabsorption using nuclei and multiple planes.

In depth: Ploidy 🔶: [IMG-015, 2022] found no association with aneuploidy/mosaicism; [EU-318, 2022] meta-analysis (EU-318) associated RC with euploidy (RR 1.36, possibly spurious per authors). RC may recur: 1 event 18–22 %, 2 events 4–5 %, ≥ 3 events 0.6–1.3 %; RC+ embryos have poorer blastocyst quality.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: A 4-cell embryo with clear furrows. (figure `ph-rc#f0`)
- Frame 1: The furrow between two cells fades in every plane; cells are merging. (figure `ph-rc#f1`)
- Frame 2: 3 cells remain, one large with 2 nuclei; count decreases 4 → 3. (figure `ph-rc#f2`)

Definitions by source:
- [EU-308, 2017]: Among all time-lapse embryos (15,819 embryos) → 0.41 %. — EU-308 [U]
- [IMG-015, 2022]: Among biopsied blastocysts (1,453 embryos) → 25.9 %. — IMG-015 [O]
- [IMG-260, 2024]: First division only → 5–8 %. — IMG-260 [O]

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | [EU-308, 2017] | 0.41 % | All time-lapse embryos | EU-308 [U] | 🔶 conflict |
| Rate | [IMG-015, 2022] | 25.9 % | 1,453 biopsied blastocysts | IMG-015 [O] | 🔶 conflict |
| Rate | [IMG-260, 2024] | 5–8 % | First division | IMG-260 [O] | 🔶 conflict |
| Rate | app display text | 0,4 – 26 % | | | 🔶 conflict |
| Rate | note | Large differences reflect definitions, imaging frequency and embryo populations. | | | |
| Prognosis | [EU-308, 2017] | 0 %; 0 % (0/9) | Implantation rate | EU-308 [U] | ✔ verified |
| Prognosis | note | Very small sample (9 transferred embryos). | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Occlusion](../look-alikes.md#che-khuat--occlusion) | Furrow disappears in all FP, usually leaving two nuclei; only two cells involved | ≥ 3 FP, ±2 h | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-rc` |
| [Fragment reabsorption](cleavage-morphology.md#hap-thu-manh-vo--fragment-reabsorption) | Fragment reabsorption: cell and nuclear counts unchanged | Multiple frames | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc` |
| [Early compaction (< 8 cells)](morula.md#nen-som--early-compaction--8-cells) | Early compaction blurs all cell boundaries simultaneously; RC merges only two cells | ≥ 3 FP, ±2 h | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-rc` |
| [Absent cleavage (AC)](cleavage-division-patterns-2.md#ac--absent-cleavage-ac) | RC cells fully separated before fusion; AC never separated | Frames around division | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ac` |

Named as a look-alike in: [Absent cleavage (AC)](cleavage-division-patterns-2.md#ac--absent-cleavage-ac) · [Cell lysis (CL)](cleavage-division-patterns-2.md#cl--cell-lysis-cl) · [Fragment reabsorption](cleavage-morphology.md#hap-thu-manh-vo--fragment-reabsorption) · [Early compaction (< 8 cells)](morula.md#nen-som--early-compaction--8-cells)

Observation entries that lead here: [Cell count decreases](../what-do-i-see.md#pc-giam--cell-count-decreases) · [One cell darkens and disappears](../what-do-i-see.md#pc-te-bao-tan--one-cell-darkens-and-disappears)

### Related scenarios

- [Reverse cleavage 4→3 (RC)](../scenarios/sc-rc.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Cleavage – 4 cells](../stages/cleavage-4.md)

### Further detail (source documents)

- Ploidy detail 🔶: in 1,453 biopsied blastocysts RC was found in 27.2% of euploid, 26.6% of mosaic and 25.0% of aneuploid embryos, so no link with aneuploidy or mosaicism [author omitted, 2022]. The meta-analysis of 5 studies (n = 3,053) linked RC with euploidy (RR 1.36), which the authors consider possibly spurious [EU-318] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc`).
- Embryos with RC form blastocysts of lower quality: fewer ICM grade A, fewer TE grade B, and longer s2 and s3 (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc`).
- Istanbul 2025, Table 5: RC is given lower priority at day-2 or day-3 transfer and culture to the blastocyst stage is advised ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-bat-thuong`).
- The rates (0.41%, 25.9%, 5–8%) differ widely because of the definition, the imaging interval, the embryo population and how carefully the observer scores; this needs to be standardised when labelling (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rate-rc`).

### Search keywords (VI / JA / EN)

- VI: Phân cắt ngược (RC) · phôi có ít nhất một lần phân cắt ngược
- JA: 逆分割（RC）
- EN: Reverse cleavage (RC) · RC · RC+ · embryo with reverse cleavage
- IDs / labels: `rc` · `event_rc (+ số lần)`

### Sources

- Sources (year, kind, licence class, read level): `EU-308` (~2020, observational, unknown, excerpt) · `EU-318` (2022, rct-meta, unknown, excerpt) · `IMG-015` (2022, other, open, excerpt) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rate-rc`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ac`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-rc`
