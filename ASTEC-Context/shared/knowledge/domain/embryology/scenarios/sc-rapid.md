---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Rapid cleavage (cc2 < 5 h) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Rapid cleavage (cc2 < 5 h) | Phân cắt nhanh (cc2 < 5 h) | 急速分割（cc2 < 5 h） | `sc-rapid` |

## Summary

Development case with [Rapid cleavage](../phenomena/cleavage-division-patterns.md#phan-cat-nhanh--rapid-cleavage): 2-cell duration > 0 and < 5 h (DC = 0 h), per [IMG-260, 2024]. [EU-307, 2012] still calls this DC.

Plain explanation: The embryo remains at 2 cells for only a few hours before dividing again – between normal and DC.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | step |
| Keyframes | 21 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Rapid cleavage](../phenomena/cleavage-division-patterns.md#phan-cat-nhanh--rapid-cleavage) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R]; IMG-260 [O] |

A real 2-cell stage lasts less than 5 hours before 3 cells form.

TL4 relevance: Unlike DC, a 2-cell frame exists; a 30-minute interval may miss it.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `oocyte-mii` | 1 | [t0](../timeline-events-d0-d3.md#t0--fertilization-t0) | | | |
| 2 | 3.5 | `zygote-pb2-only` | 1 | [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 60 | | |
| 3 | 8.3 | `zygote-2pn` | 1 | [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | | | |
| 4 | 23.3 | `zygote-pn-faded` | 1 | [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | | | |
| 5 | 25.8 | `ph-rapid-cleavage#f0` | 2 | | | | |
| 6 | 27.5 | `ph-rapid-cleavage#f1` | 2 | | 20 | Illustrative landmark ⚠ | |
| 7 | 29.5 | `ph-rapid-cleavage#f2` | 3 | | | cc2 ≈ 3.7 h – illustration ⚠ | |
| 8 | 38.3 | `cleavage-4` | 4 | [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) | | | |
| 9 | 49.9 | `cleavage-5` | 5 | [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) | | | |
| 10 | 52.5 | `cleavage-6` | 6 | [t6](../timeline-events-d0-d3-2.md#t6--6-cells-t6) | | | |
| 11 | 55.2 | `cleavage-7` | 7 | [t7](../timeline-events-d0-d3-2.md#t7--7-cells-t7) | | | |
| 12 | 58.7 | `cleavage-8` | 8 | [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) | | | |
| 13 | 70.1 | `cleavage-8` | 9 | [t9+](../timeline-events-d4-d7.md#t9---9-cells-t9) | | | |
| 14 | 80.2 | `morula` | | [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | | | {"morphParam": {"boundary": 0.5}} |
| 15 | 88.9 | `morula` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 16 | 99 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | | {"diameterRel": 1.0} |
| 17 | 104.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 18 | 109.9 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 19 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 20 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 21 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

Decisive frames of the phenomenon:
- Frame 0: t2: the zygote becomes 2 cells; start measuring cc2.
- Frame 1: The 2-cell stage lasts > 0 and < 5 h (upper-right clock).
- Frame 2: T3 occurs early: cc2 = t3 − t2 < 5 h, but a true 2-cell frame is present.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: t2, t3

Figures of the phenomenon ([Rapid cleavage](../phenomena/cleavage-division-patterns.md#phan-cat-nhanh--rapid-cleavage)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [IMG-260, 2024] | 7–12 % | | IMG-260 [O] | ✔ verified |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Direct cleavage (DC)](../phenomena/cleavage-division-patterns.md#dc--direct-cleavage-dc) | A true 2-cell frame (cc2 > 0), per [IMG-260]; still DC under [EU-307, 2012] | Frame interval ≤ 10–15 minutes |
| [Later DC (2→5) and immediate DC (IDC 1→4)](../phenomena/cleavage-division-patterns.md#dc2-idc--later-dc-25-and-immediate-dc-idc-14) | IDC/FC: zygote reaches 3–4 cells; rapid cleavage only shortens the 2-cell stage | Frames at 15–40 hpi |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Direct cleavage 1→3 (DC)](sc-dc.md) · [Reverse cleavage 4→3 (RC)](sc-rc.md) · [Absent cleavage (AC)](sc-ac.md) · [Cell lysis 4→3 (CL)](sc-cl.md) · [Multinucleation at 2 cells (MNB)](sc-mnb.md)

## Search keywords (VI / JA / EN)

- VI: Phân cắt nhanh (cc2 < 5 h)
- JA: 急速分割（cc2 < 5 h）
- EN: Rapid cleavage (cc2 < 5 h)
- IDs / labels: `sc-rapid` · `phan-cat-nhanh`
- Phenomenon keywords: Phân cắt nhanh · 急速分割 · Rapid cleavage

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-nhanh`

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
