---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Cell lysis 4→3 (CL) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cell lysis 4→3 (CL) | Tiêu tế bào 4→3 (CL) | 細胞溶解4→3（CL） | `sc-cl` |

## Summary

Development case with [Cell lysis (CL)](../phenomena/cleavage-division-patterns-2.md#cl--cell-lysis-cl): Loss of a cell through lysis.

Plain explanation: A cell lyses and disappears; cell count decreases without fusion.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | step |
| Keyframes | 10 |
| Time span | 0–60 hpi |
| Phenomenon shown | [Cell lysis (CL)](../phenomena/cleavage-division-patterns-2.md#cl--cell-lysis-cl) |
| Evidence | ⚠ needs-check |
| Record cites | IMG-260 [O] |

One cell loses its membrane and lyses; count decreases without fusion.

TL4 relevance: CL occurs before compaction; excluded cell at D4 is different.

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
| 7 | 38.3 | `ph-cl#f0` | 4 | | | | |
| 8 | 44 | `ph-cl#f1` | 4 | | | Illustration ⚠ | |
| 9 | 46 | `ph-cl#f2` | 3 | | | | |
| 10 | 60 | `ph-cl#f2` | 3 | | | | |

Decisive frames of the phenomenon:
- Frame 0: A noncompacted 4-cell embryo.
- Frame 1: One cell darkens, loses its boundaries and lyses.
- Frame 2: The cell is permanently lost from the count; no fusion or binucleated cell.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t2, t3
- Milestones of the normal course without a labelled keyframe here: t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB

Figures of the phenomenon ([Cell lysis (CL)](../phenomena/cleavage-division-patterns-2.md#cl--cell-lysis-cl)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | Inferred | 0.52 % (derived: rounded, 11,4% − tổng bốn kiểu trên = 0,52%) | | EU-308 [U] | ⚠ needs-check |
| Rate | app display text | ~0,5 % | | | ⚠ needs-check |
| Rate | note | Inferred by subtracting four other patterns from the total 11.4 %; not stated in the abstract. | | | |
| Prognosis | [EU-308, 2017] | 0 %; 0 % | Implantation rate | EU-308 [U] | ⚠ needs-check |
| Prognosis | note | Not in the abstract – unverified. | | | |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Partial compaction – exclusion](../phenomena/morula.md#exclusion--partial-compaction--exclusion) | CL: cell lysis before compaction, permanently removed from the count | ±3 h |
| [Reverse cleavage (RC)](../phenomena/cleavage-division-patterns.md#rc--reverse-cleavage-rc) | RC leaves one large binucleated cell; CL leaves no cell | ±3 h |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Partial compaction – exclusion](sc-exclusion.md) · [Reverse cleavage 4→3 (RC)](sc-rc.md) · [Direct cleavage 1→3 (DC)](sc-dc.md) · [Rapid cleavage (cc2 < 5 h)](sc-rapid.md) · [Absent cleavage (AC)](sc-ac.md) · [Multinucleation at 2 cells (MNB)](sc-mnb.md)

## Search keywords (VI / JA / EN)

- VI: Tiêu tế bào 4→3 (CL)
- JA: 細胞溶解4→3（CL）
- EN: Cell lysis 4→3 (CL)
- IDs / labels: `sc-cl` · `cl`
- Phenomenon keywords: Tiêu tế bào (CL) · 細胞溶解（CL） · Cell lysis (CL) · CL

## Sources

- Sources (year, kind, licence class, read level): `EU-308` (~2020, observational, unknown, excerpt) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#cl`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rate-cl`

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Look-alikes — things that are not phenomena but are mistaken for them](../look-alikes.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Cleavage – 4 cells — stage (D2)](../stages/cleavage-4.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
