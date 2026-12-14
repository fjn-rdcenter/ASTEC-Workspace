---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Partial compaction – extrusion — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Partial compaction – extrusion | Nén một phần – đẩy tế bào ra | 部分的コンパクション：細胞排出（extrusion） | `sc-extrusion` |

## Summary

Development case with [Partial compaction – extrusion](../phenomena/morula.md#extrusion--partial-compaction--extrusion): A cell is extruded after complete morula compaction.

Plain explanation: The morula completes compaction, then expels a cell.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 21 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Partial compaction – extrusion](../phenomena/morula.md#extrusion--partial-compaction--extrusion) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R]; EU-314 [P] |

After compaction completes, a cell is expelled from the morula.

TL4 relevance: Unlike exclusion, this cell was previously within the compacted mass.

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
| 13 | 80.2 | `morula` | | [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | | | {"morphParam": {"boundary": 0.5}} |
| 14 | 88.9 | `ph-extrusion#f0` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 15 | 93 | `ph-extrusion#f1` | | | | Illustration ⚠ | |
| 16 | 99 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | | {"diameterRel": 1.0} |
| 17 | 104.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 18 | 109.9 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 19 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 20 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 21 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

Decisive frames of the phenomenon:
- Frame 0: Completely compacted morula.
- Frame 1: One cell is expelled from the compacted mass (outward arrow).

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: none

Figures of the phenomenon ([Partial compaction – extrusion](../phenomena/morula.md#extrusion--partial-compaction--extrusion)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [EU-314, 2021] | 16.6 % | 2,059 morulae | EU-314 [P] | ⚠ needs-check |
| Prognosis | [EU-314, 2021] | 18.9 % | Live birth / single embryo transfer | EU-314 [P] | ⚠ needs-check |
| Prognosis | note | Combined exclusion and extrusion: live birth 10.9 %, poorest outcome (complete compaction 30.0 %). | | | |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Partial compaction – exclusion](../phenomena/morula.md#exclusion--partial-compaction--exclusion) | Extrusion: the cell was previously inside the compacted mass | D4 video |
| [Fragmentation](../phenomena/cleavage-morphology.md#manh-vo--fragmentation) | Extruded cells are nucleated; fragments are anucleate | ≥ 3 FP |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Partial compaction – exclusion](sc-exclusion.md)

## Search keywords (VI / JA / EN)

- VI: Nén một phần – đẩy tế bào ra
- JA: 部分的コンパクション：細胞排出（extrusion）
- EN: Partial compaction – extrusion
- IDs / labels: `sc-extrusion` · `extrusion`
- Phenomenon keywords: Nén một phần – đẩy tế bào ra · 部分的コンパクション：細胞排出（extrusion） · Partial compaction – extrusion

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
