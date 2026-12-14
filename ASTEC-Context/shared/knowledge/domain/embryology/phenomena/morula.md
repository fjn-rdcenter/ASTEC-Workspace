---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Morula phenomena — compaction (D4)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


On this page:

| Phenomenon | Vietnamese | Severity | Scenario | Evidence |
|---|---|---|---|---|
| [Early compaction (< 8 cells)](morula.md#nen-som--early-compaction--8-cells) | Nén sớm (< 8 tế bào) | atypical | | ✔ verified |
| [Partial compaction – exclusion](morula.md#exclusion--partial-compaction--exclusion) | Nén một phần – loại tế bào | atypical | [Partial compaction – exclusion](../scenarios/sc-exclusion.md) | ⚠ needs-check |
| [Partial compaction – extrusion](morula.md#extrusion--partial-compaction--extrusion) | Nén một phần – đẩy tế bào ra | atypical | [Partial compaction – extrusion](../scenarios/sc-extrusion.md) | ⚠ needs-check |

Each block below uses the fixed frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords · Sources.

## nen-som — Early compaction (< 8 cells)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Early compaction (< 8 cells) | Nén sớm (< 8 tế bào) | 早期コンパクション（< 8細胞） | `nen-som` |

### Summary

Compaction begins at < 8 cells; < 20 % form good-quality blastocysts.

Plain explanation: Cells adhere too early, before reaching 8 cells.

| Field | Value |
|---|---|
| Group | morula |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) p3 (34.3 hpi, ICSI) → [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) median (58.7 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `compaction_early (số TB lúc tSC)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ✔ verified |
| Record cites | IMG-260 [O]; EU-001 [R] |

TL4 relevance: Record cell count at tSC.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Cell boundaries fade before 8 cells (record cell count at tSC).

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [IMG-260, 2024] | 10 % | | IMG-260 [O] | ✔ verified |
| Prognosis | [IMG-260, 2024] / Istanbul 2025 | max 20 %; < 20 % | Good-quality blastocyst formation | IMG-260 [O]; EU-001 [R] | ✔ verified |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Reverse cleavage (RC)](cleavage-division-patterns.md#rc--reverse-cleavage-rc) | All cell boundaries fade simultaneously; nuclear count does not decrease | Multiple frames | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-rc` |

Named as a look-alike in: [Reverse cleavage (RC)](cleavage-division-patterns.md#rc--reverse-cleavage-rc)

Observation entries that lead here: [Compaction before reaching 8 cells](../what-do-i-see.md#pd-nen-som--compaction-before-reaching-8-cells)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Morula](../stages/morula.md)

### Further detail (source documents)

- Compaction already at day 2 is not typical (atypical) in the consensus text, in addition to compaction at < 8 cells ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#nen-som`).

### Search keywords (VI / JA / EN)

- VI: Nén sớm (< 8 tế bào)
- JA: 早期コンパクション（< 8細胞）
- EN: Early compaction (< 8 cells)
- IDs / labels: `nen-som` · `compaction_early (số TB lúc tSC)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#nen-som`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-rc`

## exclusion — Partial compaction – exclusion

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Partial compaction – exclusion | Nén một phần – loại tế bào | 部分的コンパクション：細胞除外（exclusion） | `exclusion` |

### Summary

A cell excluded from the outset; count it as a cell only when a nucleus is seen.

Plain explanation: A cell left outside the morula mass from compaction onset.

| Field | Value |
|---|---|
| Group | morula |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) p3 (71.8 hpi, ICSI) → [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) p97 (109.2 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_exclusion` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ⚠ needs-check |
| Record cites | EU-314 [P]; EU-001 [R] |

TL4 relevance: Review D2–D4 backward to confirm prior nuclear presence and cleavage.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Compaction begins – cells move closer together. (figure `ph-exclusion#f0`)
- Frame 1: Compacted mass with one nucleated cell outside from the outset (never entered the mass). (figure `ph-exclusion#f1`)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [EU-314, 2021] | 24.8 % | 2,059 morulae | EU-314 [P] | ⚠ needs-check |
| Prognosis | [EU-314, 2021] | 20.7 % | Live birth / single embryo transfer | EU-314 [P] | ⚠ needs-check |
| Prognosis | [EU-314, 2021] | 30 % | Complete compaction | EU-314 [P] | ⚠ needs-check |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Fragmentation](cleavage-morphology.md#manh-vo--fragmentation) | Excluded cell previously had a nucleus and underwent cleavage | ≥ 3 FP, review back to D2–D4 | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-exclusion` |
| [Cell lysis (CL)](cleavage-division-patterns-2.md#cl--cell-lysis-cl) | CL occurs before compaction and the cell is permanently lost | ±3 h | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-exclusion` |
| [Partial compaction – extrusion](morula.md#extrusion--partial-compaction--extrusion) | Exclusion: never entered the mass; extrusion: previously within the compacted mass | D4 video | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion` |
| [Polar bodies / polar body fragments](../look-alikes.md#the-cuc--polar-bodies--polar-body-fragments) | Polar bodies are present from D0 and anucleate; excluded cell underwent cleavage | ≥ 3 FP, review back to D2–D4 | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-exclusion` |

Named as a look-alike in: [Cell lysis (CL)](cleavage-division-patterns-2.md#cl--cell-lysis-cl) · [Partial compaction – extrusion](morula.md#extrusion--partial-compaction--extrusion)

Observation entries that lead here: [Cells outside the compacted mass](../what-do-i-see.md#pd-te-bao-ngoai--cells-outside-the-compacted-mass)

### Related scenarios

- [Partial compaction – exclusion](../scenarios/sc-exclusion.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Morula](../stages/morula.md)

### Further detail (source documents)

- Distribution among 2,059 morulae ✔ [EU-314]: complete compaction (FCM) 39.0 %; exclusion only 24.8 %; extrusion only 16.6 %; both exclusion and extrusion 19.6 % (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`).
- Blastocyst formation by group ✔ [EU-314]: complete compaction 88.9 %; exclusion 88.7 %; extrusion 60.2 %; both 53.6 % (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`). Exclusion alone therefore has a blastocyst rate close to complete compaction, while extrusion and the combined pattern are clearly lower.
- Hypothesis (not proven): the embryo may remove aneuploid cells, a form of self-correction. A 2023 report [US-307] gives mosaicism of 3.6 % versus 15.6 %; the document does not name the two groups compared (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`).
- Detection: the excluded cell may lie in a different focal plane, and it is easily mistaken for a fragment (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`).

### Search keywords (VI / JA / EN)

- VI: Nén một phần – loại tế bào
- JA: 部分的コンパクション：細胞除外（exclusion）
- EN: Partial compaction – exclusion
- IDs / labels: `exclusion` · `event_exclusion`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-314` (2021, observational, private, title)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-exclusion`

## extrusion — Partial compaction – extrusion

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Partial compaction – extrusion | Nén một phần – đẩy tế bào ra | 部分的コンパクション：細胞排出（extrusion） | `extrusion` |

### Summary

A cell is extruded after complete morula compaction.

Plain explanation: The morula completes compaction, then expels a cell.

| Field | Value |
|---|---|
| Group | morula |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [tM](../timeline-events-d4-d7.md#tm--morula-tm) p3 (79.7 hpi, ICSI) → [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) p97 (109.2 hpi, ICSI) |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_extrusion` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 3 |
| Evidence | ⚠ needs-check |
| Record cites | EU-314 [P]; EU-001 [R] |

TL4 relevance: Combined exclusion and extrusion → poorest prognosis.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Completely compacted morula. (figure `ph-extrusion#f0`)
- Frame 1: One cell is expelled from the compacted mass (outward arrow). (figure `ph-extrusion#f1`)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [EU-314, 2021] | 16.6 % | 2,059 morulae | EU-314 [P] | ⚠ needs-check |
| Prognosis | [EU-314, 2021] | 18.9 % | Live birth / single embryo transfer | EU-314 [P] | ⚠ needs-check |
| Prognosis | note | Combined exclusion and extrusion: live birth 10.9 %, poorest outcome (complete compaction 30.0 %). | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Partial compaction – exclusion](morula.md#exclusion--partial-compaction--exclusion) | Extrusion: the cell was previously inside the compacted mass | D4 video | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion` |
| [Fragmentation](cleavage-morphology.md#manh-vo--fragmentation) | Extruded cells are nucleated; fragments are anucleate | ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-exclusion` |

Named as a look-alike in: [Partial compaction – exclusion](morula.md#exclusion--partial-compaction--exclusion)

Observation entries that lead here: [Cells outside the compacted mass](../what-do-i-see.md#pd-te-bao-ngoai--cells-outside-the-compacted-mass)

### Related scenarios

- [Partial compaction – extrusion](../scenarios/sc-extrusion.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Morula](../stages/morula.md)

### Further detail (source documents)

- Blastocyst formation after extrusion is 60.2 % versus 88.9 % after complete compaction; with both exclusion and extrusion it is 53.6 % ✔ [EU-314]. Extrusion alone occurs in 16.6 % and the combined pattern in 19.6 % of 2,059 morulae (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`).
- Detection: the extruded cell may lie in another focal plane and is easily mistaken for a fragment; count it as a cell only if a nucleus is seen (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`).
- Hypothesis (not proven) that partial compaction lets the embryo remove aneuploid cells is described on the exclusion block (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`).

### Search keywords (VI / JA / EN)

- VI: Nén một phần – đẩy tế bào ra
- JA: 部分的コンパクション：細胞排出（extrusion）
- EN: Partial compaction – extrusion
- IDs / labels: `extrusion` · `event_extrusion`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-314` (2021, observational, private, title)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-exclusion`

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Cell lysis 4→3 (CL) — scenario](../scenarios/sc-cl.md)
- [Reverse cleavage 4→3 (RC) — scenario](../scenarios/sc-rc.md)
