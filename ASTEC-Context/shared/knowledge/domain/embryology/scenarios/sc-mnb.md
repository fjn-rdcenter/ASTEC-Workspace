---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Multinucleation at 2 cells (MNB) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Multinucleation at 2 cells (MNB) | Đa nhân ở 2 tế bào (MNB) | 2細胞期の多核（MNB） | `sc-mnb` |

## Summary

Development case with [Multinucleation (MNB)](../phenomena/cleavage-morphology.md#mnb--multinucleation-mnb): A cell has more than one nucleus between divisions.

Plain explanation: Normally one nucleus per cell. Multinucleation means at least two nuclei; major sources differ on counting from 2 or 3.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 22 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Multinucleation (MNB)](../phenomena/cleavage-morphology.md#mnb--multinucleation-mnb) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R]; IMG-260 [O] |

Nuclei are visible briefly between divisions; here one cell has 3 nuclei.

TL4 relevance: Static observation may miss it because nuclei disappear before the next division.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `oocyte-mii` | 1 | [t0](../timeline-events-d0-d3.md#t0--fertilization-t0) | | | |
| 2 | 3.5 | `zygote-pb2-only` | 1 | [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 60 | | |
| 3 | 8.3 | `zygote-2pn` | 1 | [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | | | |
| 4 | 23.3 | `zygote-pn-faded` | 1 | [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | | | |
| 5 | 25.8 | `ph-mnb#f0` | 2 | | | | |
| 6 | 28 | `ph-mnb#f1` | 2 | | | Nuclear visibility window – illustration ⚠ | |
| 7 | 35 | `ph-mnb#f2` | 2 | | | | |
| 8 | 36.9 | `cleavage-3` | 3 | [t3](../timeline-events-d0-d3.md#t3--3-cells-t3) | | | |
| 9 | 38.3 | `cleavage-4` | 4 | [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) | | | |
| 10 | 49.9 | `cleavage-5` | 5 | [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) | | | |
| 11 | 52.5 | `cleavage-6` | 6 | [t6](../timeline-events-d0-d3-2.md#t6--6-cells-t6) | | | |
| 12 | 55.2 | `cleavage-7` | 7 | [t7](../timeline-events-d0-d3-2.md#t7--7-cells-t7) | | | |
| 13 | 58.7 | `cleavage-8` | 8 | [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) | | | |
| 14 | 70.1 | `cleavage-8` | 9 | [t9+](../timeline-events-d4-d7.md#t9---9-cells-t9) | | | |
| 15 | 80.2 | `morula` | | [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | | | {"morphParam": {"boundary": 0.5}} |
| 16 | 88.9 | `morula` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 17 | 99 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | | {"diameterRel": 1.0} |
| 18 | 104.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 19 | 109.9 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 20 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 21 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 22 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

Decisive frames of the phenomenon:
- Frame 0: Immediately after cleavage, nuclei are not yet visible.
- Frame 1: After 1–3 h: nuclei reappear; one cell has 3 nuclei.
- Frame 2: Before the next division: nuclei disappear from view.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: t2

Figures of the phenomenon ([Multinucleation (MNB)](../phenomena/cleavage-morphology.md#mnb--multinucleation-mnb)):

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

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Blastomere vacuole](../phenomena/cleavage-morphology.md#khong-bao-phoi-bao--blastomere-vacuole) | Nuclei contain nucleoli, appear 1–3 h after cleavage and disappear; vacuoles persist through division | ≥ 5 FP, correct observation window |
| [Occlusion](../look-alikes.md#che-khuat--occlusion) | Overlapping cells show a boundary in another plane | ≥ 3 FP |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Direct cleavage 1→3 (DC)](sc-dc.md) · [Rapid cleavage (cc2 < 5 h)](sc-rapid.md) · [Reverse cleavage 4→3 (RC)](sc-rc.md) · [Absent cleavage (AC)](sc-ac.md) · [Cell lysis 4→3 (CL)](sc-cl.md)

## Search keywords (VI / JA / EN)

- VI: Đa nhân ở 2 tế bào (MNB)
- JA: 2細胞期の多核（MNB）
- EN: Multinucleation at 2 cells (MNB)
- IDs / labels: `sc-mnb` · `mnb`
- Phenomenon keywords: Đa nhân (MNB) · 多核（MNB） · Multinucleation (MNB) · MNB

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-309` (2017, observational, private, abstract) · `EU-318` (2022, rct-meta, unknown, excerpt) · `IMG-260` (2024, review, open, fulltext) · `INT-308` (2024, observational, open, excerpt)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#mnb`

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
