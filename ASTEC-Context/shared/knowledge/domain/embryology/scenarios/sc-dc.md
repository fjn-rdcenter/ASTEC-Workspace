---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Direct cleavage 1→3 (DC) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Direct cleavage 1→3 (DC) | Phân cắt trực tiếp 1→3 (DC) | Direct cleavage（DC） 1→3（DC） | `sc-dc` |

## Summary

Development case with [Direct cleavage (DC)](../phenomena/cleavage-division-patterns.md#dc--direct-cleavage-dc): One cell produces 3 daughters through tripolar division, or two divisions occur < 5 h apart ([EU-307, 2012]). This overlaps [IMG-260, 2024]'s "rapid cleavage"; see definitions below.

Plain explanation: One cell divides directly into three instead of two. Early DC embryos rarely result in pregnancy.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | step |
| Keyframes | 7 |
| Time span | 0–60 hpi |
| Phenomenon shown | [Direct cleavage (DC)](../phenomena/cleavage-division-patterns.md#dc--direct-cleavage-dc) |
| Evidence | ⚠ needs-check |
| Record cites | IMG-260 [O]; INT-306→INT-720 [O] |

The zygote divides directly into 3 cells via a tripolar spindle, without a stable 2-cell stage.

TL4 relevance: Long imaging intervals can make rapid cleavage appear falsely as DC; record interval in labels.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `oocyte-mii` | 1 | [t0](../timeline-events-d0-d3.md#t0--fertilization-t0) | | | |
| 2 | 3.5 | `zygote-pb2-only` | 1 | [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 60 | | |
| 3 | 8.3 | `zygote-2pn` | 1 | [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | | | |
| 4 | 23.3 | `ph-dc#f0` | 1 | [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | | | |
| 5 | 25.6 | `ph-dc#f1` | 1 | | 15 | Tripolar-spindle frame timing is illustrative ⚠ (C7) | |
| 6 | 26.0 | `ph-dc#f2` | 3 | | | | |
| 7 | 60 | `ph-dc#f2` | 3 | | | Hold at 3 cells – illustration | |

Decisive frames of the phenomenon:
- Frame 0: Zygote after pronuclear fading (tPNf).
- Frame 1: Tripolar spindle: Y-shaped furrow.
- Frame 2: Three unequal cells, with no 2-cell stage.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf
- Milestones of the normal course without a labelled keyframe here: t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB

Figures of the phenomenon ([Direct cleavage (DC)](../phenomena/cleavage-division-patterns.md#dc--direct-cleavage-dc)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | [IMG-260, 2024] | 4–6 % | | IMG-260 [O] | 🔶 conflict |
| Rate | [IMG-261, 2024] | 3.8 % | 1→3, n = 884 | IMG-261 [R] | 🔶 conflict |
| Rate | Synthesis (via [INT-720, 2024]) | 8.3–26 % | First cleavage, 2PN embryos | INT-306→INT-720 [O] | 🔶 conflict |
| Prognosis ★ | [IMG-261, 2024] | 0/34 pregnancies | DC 1→3 | IMG-261 [R] | 🔶 conflict |
| Prognosis | [INT-720, 2024] | 0.43 % | IDC – usable blastocysts | INT-306→INT-720 [O] | 🔶 conflict |
| Prognosis | app display text | 1→3: 0/34 pregnancies · IDC: 0.43 % usable blastocysts | | | 🔶 conflict |
| Prognosis | note | [IMG-260]: once a blastocyst forms, DC does not affect live birth 🔶. | | | |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Rapid cleavage](../phenomena/cleavage-division-patterns.md#phan-cat-nhanh--rapid-cleavage) | No 2-cell frame (cc2 ≈ 0) → DC; a 2-cell frame with cc2 < 5 h → rapid cleavage ([EU-307, 2012] groups both as DC). Imaging interval must be ≤ 10–15 minutes | Frames at 15–40 hpi |
| [Three or more pronuclei (≥ 3PN)](../phenomena/zygote.md#pn-3--three-or-more-pronuclei--3pn) | Check pronuclear count on D1 | D1 + t2/t3 |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Rapid cleavage (cc2 < 5 h)](sc-rapid.md) · [Reverse cleavage 4→3 (RC)](sc-rc.md) · [Absent cleavage (AC)](sc-ac.md) · [Cell lysis 4→3 (CL)](sc-cl.md) · [Multinucleation at 2 cells (MNB)](sc-mnb.md)

## Search keywords (VI / JA / EN)

- VI: Phân cắt trực tiếp 1→3 (DC)
- JA: Direct cleavage（DC） 1→3（DC）
- EN: Direct cleavage 1→3 (DC)
- IDs / labels: `sc-dc` · `dc`
- Phenomenon keywords: Phân cắt trực tiếp (DC) · Direct cleavage（DC） · Direct cleavage (DC) · DC

## Sources

- Sources (year, kind, licence class, read level): `IMG-260` (2024, review, open, fulltext) · `IMG-261` (2024, review, restricted, fulltext) · `INT-720` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
