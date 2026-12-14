---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Cleavage stage — morphology of cells, nuclei and fragments (D2–D3)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: part 1 · [part 2](cleavage-morphology-2.md)


On this page:

| Phenomenon | Vietnamese | Severity | Scenario | Evidence |
|---|---|---|---|---|
| [Multinucleation (MNB)](#mnb--multinucleation-mnb) | Đa nhân (MNB) | atypical | [Multinucleation at 2 cells (MNB)](../scenarios/sc-mnb.md) | 🔶 conflict |
| [Fragmentation](#manh-vo--fragmentation) | Mảnh vỡ (fragmentation) | atypical | | 🔶 conflict |
| [Unequal cells (2/4/8-cell stages)](#uneven--unequal-cells-248-cell-stages) | Tế bào không đều (2/4/8 TB) | atypical | | ✔ verified |
| [Blastomere vacuole](#khong-bao-phoi-bao--blastomere-vacuole) | Không bào trong phôi bào | atypical | | ⚠ needs-check |
| [Fragment reabsorption](#hap-thu-manh-vo--fragment-reabsorption) | Hấp thu mảnh vỡ | normal | | ✔ verified |
| [Wobbling](cleavage-morphology-2.md#wobbling--wobbling) | Lắc lư (wobbling) | normal | | ✔ verified |
| [Twist-and-crumble](cleavage-morphology-2.md#twist-crumble--twist-and-crumble) | Xoắn và vỡ vụn (twist-and-crumble) | atypical | | ✔ verified |
| [First cleavage plane](cleavage-morphology-2.md#mat-phang-phan-cat--first-cleavage-plane) | Mặt phẳng phân cắt đầu | atypical | | ✔ verified |

Each block below uses the fixed frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords · Sources.

## mnb — Multinucleation (MNB)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Multinucleation (MNB) | Đa nhân (MNB) | 多核（MNB） | `mnb` |

### Summary

A cell has more than one nucleus between divisions.

Plain explanation: Normally one nucleus per cell. Multinucleation means at least two nuclei; major sources differ on counting from 2 or 3.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | atypical |
| Abbreviation | MNB |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) p97 (54.6 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_mnb (mnb_def: ge2\|ge3)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 4 |
| Evidence | 🔶 conflict |
| Record cites | EU-001 [R]; IMG-260 [O]; EU-309 [P]; EU-318 [U] |

TL4 relevance: Specify ≥ 2 or ≥ 3 in labels; the short nuclear visibility window requires multiple planes.

In depth: Static observation misses cases: 6 % vs 23 % with TLT. Persistent MNB at 4 cells relates to ploidy (RR 0.52) [EU-318]; binucleation at 2 cells still reduces implantation/live birth [EU-309].

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Immediately after cleavage, nuclei are not yet visible. (figure `ph-mnb#f0`)
- Frame 1: After 1–3 h: nuclei reappear; one cell has 3 nuclei. (figure `ph-mnb#f1`)
- Frame 2: Before the next division: nuclei disappear from view. (figure `ph-mnb#f2`)

Definitions by source:
- Istanbul 2025: 'True' multinucleation = ≥ 3 nuclei; distinguish binucleation and micronuclei (< 10 µm). — EU-001 [R]
- [IMG-260, 2024] and many studies: ≥ 2 nuclei. — IMG-260 [O]

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | [IMG-260, 2024] | 40–65 % | 2 cells | IMG-260 [O] | 🔶 conflict |
| Rate | Istanbul 2025 | 29–43 % | 2-cell stage, time-lapse | EU-001 [R] | 🔶 conflict |
| Rate | app display text | 2 cells: 29–65 % | | | 🔶 conflict |
| Prognosis ★ | Live birth, 1 MNB cell | 22.7 % | Versus 29.8 % without MNB | EU-309 [P] | 🔶 conflict |
| Prognosis | Binucleation at 2 cells | 90 %; ~90 % recover | Return to mononucleation at 4 cells | INT-308 [O] | 🔶 conflict |
| Prognosis | MNB persisting at 4 cells | 0.52; RR 0.52 | Euploidy | EU-318 [U] | 🔶 conflict |
| Prognosis | app display text | Live birth 22.7 % vs 29.8 % · ~90 % resolve at 4 cells · euploidy RR 0.52 | | | 🔶 conflict |
| Prognosis | note | Istanbul 2025: binucleation in D2 4-cell embryos is not necessarily adverse; prioritize mononucleated cells. | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Blastomere vacuole](#khong-bao-phoi-bao--blastomere-vacuole) | Nuclei contain nucleoli, appear 1–3 h after cleavage and disappear; vacuoles persist through division | ≥ 5 FP, correct observation window | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-mnb` |
| [Occlusion](../look-alikes.md#che-khuat--occlusion) | Overlapping cells show a boundary in another plane | ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-mnb` |

Named as a look-alike in: [Blastomere vacuole](#khong-bao-phoi-bao--blastomere-vacuole)

Observation entries that lead here: [A cell with multiple 'nuclei' / round structures](../what-do-i-see.md#pc-nhieu-nhan--a-cell-with-multiple-nuclei--round-structures)

### Related scenarios

- [Multinucleation at 2 cells (MNB)](../scenarios/sc-mnb.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Cleavage – 2 cells](../stages/cleavage-2.md) · [Cleavage – 4 cells](../stages/cleavage-4.md)

### Further detail (source documents)

- Frequency by stage: 40–65% at the 2-cell stage falling to 15–30% at the 4-cell stage [IMG-260] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`).
- Static observation misses many cases: 6% versus 23% with time-lapse, and 7% versus 35% in a second comparison ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`).
- Implantation / live birth: 27.7% / 22.7% when one cell is multinucleated, 18.3% / 13.4% when both cells are, against 33.4% / 29.8% without MNB [EU-309] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`).
- Link with ploidy only when MNB is still present at the 4-cell stage: RR of euploidy 0.52 (0.29–0.91) [EU-318] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`).
- Binucleation at the 2-cell stage usually returns to one nucleus (~90%) by the 4-cell stage [INT-308], but implantation and live birth are still lower (see above) 🔶 (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`).
- Note for labelling: the nucleus is visible only in a short time window and in a suitable focal plane, so several planes are needed; the label must state which definition (≥ 2 or ≥ 3 nuclei) is used (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`).

### Search keywords (VI / JA / EN)

- VI: Đa nhân (MNB)
- JA: 多核（MNB）
- EN: Multinucleation (MNB) · MNB
- IDs / labels: `mnb` · `event_mnb (mnb_def: ge2|ge3)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-309` (2017, observational, private, abstract) · `EU-318` (2022, rct-meta, unknown, excerpt) · `IMG-260` (2024, review, open, fulltext) · `INT-308` (2024, observational, open, excerpt)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-mnb`

## manh-vo — Fragmentation

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Fragmentation | Mảnh vỡ (fragmentation) | フラグメンテーション | `manh-vo` |

### Summary

Membrane-bound anucleate cytoplasm detached from cells; assessed as % embryo volume (cell-equivalent volume).

Plain explanation: Detached anucleate cytoplasmic pieces. Low amounts (< 10 %) are favorable; level names differ between the 2011 / 2025 grading versions.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) p97 (65.5 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `fragmentation_level + scale_version` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | 🔶 conflict |
| Record cites | EU-001 [R]; EU-740 [U] |

TL4 relevance: Record grading version when assigning fragmentation levels.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: < 10 % (figure `ph-fragmentation#f0`)
- Frame 1: 10–25 % (figure `ph-fragmentation#f1`)
- Frame 2: > 25 % (figure `ph-fragmentation#f2`)

Definitions by source:
- Istanbul 2011: < 10 % mild · 10–25 % moderate · > 25 % severe. — EU-001 [R]
- Istanbul 2025: < 10 % absent/minimal · 10–25 % mild · > 25 % severe (cell-equivalent volume). — EU-001 [R]

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Polar bodies / polar body fragments](../look-alikes.md#the-cuc--polar-bodies--polar-body-fragments) | Fragments are small and anucleate; polar bodies are present from D0 beside the zona | ≥ 3 FP, monitor reabsorption | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-manh-vo` |
| [Fragment reabsorption](#hap-thu-manh-vo--fragment-reabsorption) | Monitor whether fragments are reabsorbed | Multiple frames | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo` |

Named as a look-alike in: [Chaotic cleavage (CC)](cleavage-division-patterns-2.md#cc--chaotic-cleavage-cc) · [Fragment reabsorption](#hap-thu-manh-vo--fragment-reabsorption) · [Partial compaction – exclusion](morula.md#exclusion--partial-compaction--exclusion) · [Partial compaction – extrusion](morula.md#extrusion--partial-compaction--extrusion)

Observation entries that lead here: [Many small fragments between cells](../what-do-i-see.md#pc-manh--many-small-fragments-between-cells) · [Cells outside the compacted mass](../what-do-i-see.md#pd-te-bao-ngoai--cells-outside-the-compacted-mass) · [Small pieces next to the zona, outside the cells](../what-do-i-see.md#pc-manh-canh-zona--small-pieces-next-to-the-zona-outside-the-cells)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Cleavage – 4 cells](../stages/cleavage-4.md) · [Cleavage – 8 cells](../stages/cleavage-8.md)

### Further detail (source documents)

- Blastomeres smaller than 45 µm (day 2) or 40 µm (day 3) mostly have no nucleus, so they are likely fragments ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`).
- The 2025 scale counts fragments as cell-equivalent volume: 25% in a 4-cell embryo equals one cell ✔ [EU-001]. The level names differ between the 2011 scale (⚠) and the 2025 scale (✔), so every label must state the scale version (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`).
- Recommendation 2025: prefer embryos with < 10% fragments ✔; an embryo with atypical features may be cultured on to the blastocyst stage and judged there ✔ (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`).
- Distribution types, 5 kinds, from a 1999 classification quoted through the secondary source [EU-740] ✔: type I minimal, attached to one cell; type II localised, mostly in the perivitelline space; type III small and scattered; type IV large as a cell, random, with unequal cells; type V necrotic, granular, with shrunken cytoplasm (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#alikani`).
- Time-lapse shows that fragments can be reabsorbed by the cells, so a single static picture can be misjudged (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`).
- Detection: small fragments are easily confused with small cells or granules, and they disturb cell counting (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`).

### Search keywords (VI / JA / EN)

- VI: Mảnh vỡ (fragmentation)
- JA: フラグメンテーション
- EN: Fragmentation
- IDs / labels: `manh-vo` · `fragmentation_level + scale_version`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-740` (2002, review, unknown, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-manh-vo`

## uneven — Unequal cells (2/4/8-cell stages)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Unequal cells (2/4/8-cell stages) | Tế bào không đều (2/4/8 TB) | 不均等割球（2/4/8細胞期） | `uneven` |

### Summary

At 2, 4 or 8 cells, smallest versus largest cell diameters differ > 25 %. Uneven sizes at 3/5/6/7 cells are normal.

Plain explanation: At even cell counts, sizes should be similar; at odd counts, unequal sizes are normal because cleavage is incomplete.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) p3 (22.9 hpi, ICSI) → [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) p97 (65.5 hpi, ICSI) |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R]; IMG-260 [O] |

TL4 relevance: Assess only at 2/4/8 cells; measure across multiple planes.

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [IMG-260, 2024] | 20–25 % | Unequal first cleavage | IMG-260 [O] | ✔ verified |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Occlusion](../look-alikes.md#che-khuat--occlusion) | Measure maximum diameter across multiple FP | ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-uneven` |

Named as a look-alike in: [First cleavage plane](cleavage-morphology-2.md#mat-phang-phan-cat--first-cleavage-plane)

Observation entries that lead here: [Unequal cell sizes](../what-do-i-see.md#pc-to-nho--unequal-cell-sizes)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Cleavage – 2 cells](../stages/cleavage-2.md) · [Cleavage – 8 cells](../stages/cleavage-8.md)

### Further detail (source documents)

- The "> 25% difference between the smallest and the largest cell" is the definition used in the literature and quoted by Istanbul 2025; it is not a consensus point ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#uneven`).
- Unequal first division (20–25% of zygotes) is linked to absence of the cytoplasmic halo ✔ [IMG-260] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#uneven`).
- The 2025 update prefers embryos whose cell size fits the stage ✔ (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#uneven`).
- Detection: hard to measure when cells overlap; the volume has to be estimated from several planes (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#uneven`).

### Search keywords (VI / JA / EN)

- VI: Tế bào không đều (2/4/8 TB)
- JA: 不均等割球（2/4/8細胞期）
- EN: Unequal cells (2/4/8-cell stages)
- IDs / labels: `uneven`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#uneven`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-uneven`

## khong-bao-phoi-bao — Blastomere vacuole

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Blastomere vacuole | Không bào trong phôi bào | 割球内空胞 | `khong-bao-phoi-bao` |

### Summary

A blastomere fluid-filled sac persisting through division without a nucleolus – a multinucleation mimic.

Plain explanation: A fluid-filled sac in a blastomere, easily mistaken for a nucleus; unlike a nucleus, it persists before the next division.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | atypical |
| When it can occur | basis: stage |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `blastomere_vacuole (đối chứng MNB)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R] |

TL4 relevance: Docs mention it only as an MNB mimic; no separate frequency.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Immediately after cleavage – one blastomere contains a round fluid-filled sac. (figure `ph-blastomere-vacuole#f0`)
- Frame 1: A nucleus is visible beside it; the sac persists without a nucleolus – not a second nucleus. (figure `ph-blastomere-vacuole#f1`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Multinucleation (MNB)](#mnb--multinucleation-mnb) | Nuclei have nucleoli and disappear before division; vacuoles persist | ≥ 5 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-mnb` |

Named as a look-alike in: [Multinucleation (MNB)](#mnb--multinucleation-mnb)

Observation entries that lead here: [A cell with multiple 'nuclei' / round structures](../what-do-i-see.md#pc-nhieu-nhan--a-cell-with-multiple-nuclei--round-structures)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Cleavage – 4 cells](../stages/cleavage-4.md)

### Search keywords (VI / JA / EN)

- VI: Không bào trong phôi bào
- JA: 割球内空胞
- EN: Blastomere vacuole
- IDs / labels: `khong-bao-phoi-bao` · `blastomere_vacuole (đối chứng MNB)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-mnb`

## hap-thu-manh-vo — Fragment reabsorption

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Fragment reabsorption | Hấp thu mảnh vỡ | フラグメント再吸収 | `hap-thu-manh-vo` |

### Summary

Fragments are reabsorbed over time; cell and nuclear counts remain unchanged.

Plain explanation: Small fragments gradually disappear as cells reabsorb them; static images may misjudge fragmentation.

| Field | Value |
|---|---|
| Group | cleavage |
| Severity (app class) | normal |
| When it can occur | basis: milestone; window [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) p3 (34.3 hpi, ICSI) → [tM](../timeline-events-d4-d7.md#tm--morula-tm) p97 (98.2 hpi, ICSI) |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R]; IMG-260 [O] |

TL4 relevance: Distinguish from reverse cleavage by nuclear count.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Many small anucleate fragments between cells. (figure `ph-fragment-resorption#f0`)
- Frame 1: Fragments shrink, approach and merge into adjacent cells. (figure `ph-fragment-resorption#f1`)
- Frame 2: Fragments disappear; cell and nuclear counts are unchanged. (figure `ph-fragment-resorption#f2`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Reverse cleavage (RC)](cleavage-division-patterns.md#rc--reverse-cleavage-rc) | Cell and nuclear counts unchanged | Multiple frames | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc` |
| [Fragmentation](#manh-vo--fragmentation) | Fragmentation assessed at one time point may decrease later – record assessment time | Monitor D2–D3 | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo` |

Named as a look-alike in: [Reverse cleavage (RC)](cleavage-division-patterns.md#rc--reverse-cleavage-rc) · [Fragmentation](#manh-vo--fragmentation)

Observation entries that lead here: [Cell count decreases](../what-do-i-see.md#pc-giam--cell-count-decreases) · [Many small fragments between cells](../what-do-i-see.md#pc-manh--many-small-fragments-between-cells)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Cleavage – 4 cells](../stages/cleavage-4.md)

### Search keywords (VI / JA / EN)

- VI: Hấp thu mảnh vỡ
- JA: フラグメント再吸収
- EN: Fragment reabsorption
- IDs / labels: `hap-thu-manh-vo`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc`
