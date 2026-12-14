---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Partial compaction – exclusion — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Partial compaction – exclusion | Nén một phần – loại tế bào | 部分的コンパクション：細胞除外（exclusion） | `sc-exclusion` |

## Summary

Development case with [Partial compaction – exclusion](../phenomena/morula.md#exclusion--partial-compaction--exclusion): A cell excluded from the outset; count it as a cell only when a nucleus is seen.

Plain explanation: A cell left outside the morula mass from compaction onset.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 20 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Partial compaction – exclusion](../phenomena/morula.md#exclusion--partial-compaction--exclusion) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R]; EU-314 [P] |

During compaction, one cell does not participate and remains outside the morula.

TL4 relevance: Excluded cell previously had a nucleus and divided; review backward to distinguish from fragments.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `oocyte-mii` | 1 | [t0](../timeline-events-d0-d3.md#t0--fertilization-t0) | | | |
| 2 | 3.5 | `zygote-pb2-only` | 1 | [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 60 | | |
| 3 | 8.3 | `zygote-2pn` | 1 | [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | | | |
| 4 | 23.3 | `zygote-pn-faded` | 1 | [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | | | |
| 5 | 25.8 | `cleavage-2` | 2 | [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) | | | |
| 6 | 36.9 | `cleavage-3` | 3 | [t3](../timeline-events-d0-d3.md#t3--3-cells-t3) | | | |
| 7 | 38.3 | `cleavage-4` | 4 | [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) | | | |
| 8 | 49.9 | `cleavage-5` | 5 | [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) | | | |
| 9 | 52.5 | `cleavage-6` | 6 | [t6](../timeline-events-d0-d3-2.md#t6--6-cells-t6) | | | |
| 10 | 55.2 | `cleavage-7` | 7 | [t7](../timeline-events-d0-d3-2.md#t7--7-cells-t7) | | | |
| 11 | 58.7 | `cleavage-8` | 8 | [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) | | | |
| 12 | 70.1 | `cleavage-8` | 9 | [t9+](../timeline-events-d4-d7.md#t9---9-cells-t9) | | | |
| 13 | 80.2 | `ph-exclusion#f0` | | [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | | | {"morphParam": {"boundary": 0.5}} |
| 14 | 88.9 | `ph-exclusion#f1` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 15 | 99 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | | {"diameterRel": 1.0} |
| 16 | 104.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 17 | 109.9 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 18 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 19 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 20 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

Decisive frames of the phenomenon:
- Frame 0: Compaction begins – cells move closer together.
- Frame 1: Compacted mass with one nucleated cell outside from the outset (never entered the mass).

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: none

Figures of the phenomenon ([Partial compaction – exclusion](../phenomena/morula.md#exclusion--partial-compaction--exclusion)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [EU-314, 2021] | 24.8 % | 2,059 morulae | EU-314 [P] | ⚠ needs-check |
| Prognosis | [EU-314, 2021] | 20.7 % | Live birth / single embryo transfer | EU-314 [P] | ⚠ needs-check |
| Prognosis | [EU-314, 2021] | 30 % | Complete compaction | EU-314 [P] | ⚠ needs-check |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Fragmentation](../phenomena/cleavage-morphology.md#manh-vo--fragmentation) | Excluded cell previously had a nucleus and underwent cleavage | ≥ 3 FP, review back to D2–D4 |
| [Cell lysis (CL)](../phenomena/cleavage-division-patterns-2.md#cl--cell-lysis-cl) | CL occurs before compaction and the cell is permanently lost | ±3 h |
| [Partial compaction – extrusion](../phenomena/morula.md#extrusion--partial-compaction--extrusion) | Exclusion: never entered the mass; extrusion: previously within the compacted mass | D4 video |
| [Polar bodies / polar body fragments](../look-alikes.md#the-cuc--polar-bodies--polar-body-fragments) | Polar bodies are present from D0 and anucleate; excluded cell underwent cleavage | ≥ 3 FP, review back to D2–D4 |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Cell lysis 4→3 (CL)](sc-cl.md) · [Partial compaction – extrusion](sc-extrusion.md)

## Search keywords (VI / JA / EN)

- VI: Nén một phần – loại tế bào
- JA: 部分的コンパクション：細胞除外（exclusion）
- EN: Partial compaction – exclusion
- IDs / labels: `sc-exclusion` · `exclusion`
- Phenomenon keywords: Nén một phần – loại tế bào · 部分的コンパクション：細胞除外（exclusion） · Partial compaction – exclusion

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-314` (2021, observational, private, title)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exclusion`

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Blastocyst — stage (D5–D7)](../stages/blastocyst.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Cleavage – 4 cells — stage (D2)](../stages/cleavage-4.md)
- [Cleavage – 8 cells — stage (D3)](../stages/cleavage-8.md)
- [Morula — stage (D4)](../stages/morula.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
