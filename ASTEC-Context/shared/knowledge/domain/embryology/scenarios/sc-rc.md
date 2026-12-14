---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Reverse cleavage 4→3 (RC) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Reverse cleavage 4→3 (RC) | Phân cắt ngược 4→3 (RC) | 逆分割 4→3（RC） | `sc-rc` |

## Summary

Development case with [Reverse cleavage (RC)](../phenomena/cleavage-division-patterns.md#rc--reverse-cleavage-rc): Two separated cells fuse again (failed cytokinesis); cell count decreases before the 8-cell stage.

Plain explanation: Previously divided cells fuse, reducing count (e.g., 4 → 3), often leaving one large cell with 2 nuclei.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | step |
| Keyframes | 23 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Reverse cleavage (RC)](../phenomena/cleavage-division-patterns.md#rc--reverse-cleavage-rc) |
| Evidence | ⚠ needs-check |
| Record cites | IMG-260 [O]; EU-318 [U] |

Separated cells fuse again, reducing count from 4 to 3; often a large cell with 2 nuclei is seen.

TL4 relevance: Distinguish from occlusion (furrow visible in another plane) and fragment reabsorption (nuclear count unchanged).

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
| 7 | 38.3 | `ph-rc#f0` | 4 | | | | |
| 8 | 41 | `ph-rc#f1` | 4 | | | Illustration ⚠ | |
| 9 | 42.5 | `ph-rc#f2` | 3 | | | | |
| 10 | 47 | `cleavage-4` | 4 | | | Redivision – illustration ⚠ | |
| 11 | 49.9 | `cleavage-5` | 5 | [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) | | | |
| 12 | 52.5 | `cleavage-6` | 6 | [t6](../timeline-events-d0-d3-2.md#t6--6-cells-t6) | | | |
| 13 | 55.2 | `cleavage-7` | 7 | [t7](../timeline-events-d0-d3-2.md#t7--7-cells-t7) | | | |
| 14 | 58.7 | `cleavage-8` | 8 | [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) | | | |
| 15 | 70.1 | `cleavage-8` | 9 | [t9+](../timeline-events-d4-d7.md#t9---9-cells-t9) | | | |
| 16 | 80.2 | `morula` | | [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | | | {"morphParam": {"boundary": 0.5}} |
| 17 | 88.9 | `morula` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 18 | 99 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | | {"diameterRel": 1.0} |
| 19 | 104.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 20 | 109.9 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 21 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 22 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 23 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

Decisive frames of the phenomenon:
- Frame 0: A 4-cell embryo with clear furrows.
- Frame 1: The furrow between two cells fades in every plane; cells are merging.
- Frame 2: 3 cells remain, one large with 2 nuclei; count decreases 4 → 3.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t2, t3, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: t4

Figures of the phenomenon ([Reverse cleavage (RC)](../phenomena/cleavage-division-patterns.md#rc--reverse-cleavage-rc)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | [EU-308, 2017] | 0.41 % | All time-lapse embryos | EU-308 [U] | 🔶 conflict |
| Rate | [IMG-015, 2022] | 25.9 % | 1,453 biopsied blastocysts | IMG-015 [O] | 🔶 conflict |
| Rate | [IMG-260, 2024] | 5–8 % | First division | IMG-260 [O] | 🔶 conflict |
| Rate | app display text | 0,4 – 26 % | | | 🔶 conflict |
| Rate | note | Large differences reflect definitions, imaging frequency and embryo populations. | | | |
| Prognosis | [EU-308, 2017] | 0 %; 0 % (0/9) | Implantation rate | EU-308 [U] | ✔ verified |
| Prognosis | note | Very small sample (9 transferred embryos). | | | |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Occlusion](../look-alikes.md#che-khuat--occlusion) | Furrow disappears in all FP, usually leaving two nuclei; only two cells involved | ≥ 3 FP, ±2 h |
| [Fragment reabsorption](../phenomena/cleavage-morphology.md#hap-thu-manh-vo--fragment-reabsorption) | Fragment reabsorption: cell and nuclear counts unchanged | Multiple frames |
| [Early compaction (< 8 cells)](../phenomena/morula.md#nen-som--early-compaction--8-cells) | Early compaction blurs all cell boundaries simultaneously; RC merges only two cells | ≥ 3 FP, ±2 h |
| [Absent cleavage (AC)](../phenomena/cleavage-division-patterns-2.md#ac--absent-cleavage-ac) | RC cells fully separated before fusion; AC never separated | Frames around division |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Absent cleavage (AC)](sc-ac.md) · [Direct cleavage 1→3 (DC)](sc-dc.md) · [Rapid cleavage (cc2 < 5 h)](sc-rapid.md) · [Cell lysis 4→3 (CL)](sc-cl.md) · [Multinucleation at 2 cells (MNB)](sc-mnb.md)

## Search keywords (VI / JA / EN)

- VI: Phân cắt ngược 4→3 (RC)
- JA: 逆分割 4→3（RC）
- EN: Reverse cleavage 4→3 (RC)
- IDs / labels: `sc-rc` · `rc`
- Phenomenon keywords: Phân cắt ngược (RC) · 逆分割（RC） · Reverse cleavage (RC) · RC

## Sources

- Sources (year, kind, licence class, read level): `EU-308` (~2020, observational, unknown, excerpt) · `EU-318` (2022, rct-meta, unknown, excerpt) · `IMG-015` (2022, other, open, excerpt) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rate-rc`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rc`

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
