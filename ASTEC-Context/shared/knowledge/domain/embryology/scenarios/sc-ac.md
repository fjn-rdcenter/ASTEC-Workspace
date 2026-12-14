---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Absent cleavage (AC) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Absent cleavage (AC) | Phân cắt vắng (AC) | 分割欠如（Absent cleavage、AC） | `sc-ac` |

## Summary

Development case with [Absent cleavage (AC)](../phenomena/cleavage-division-patterns-2.md#ac--absent-cleavage-ac): Apparent cell division without two separate cells – one multinucleated cell.

Plain explanation: A furrow forms but cells do not separate; ultimately one binucleated cell remains.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | step |
| Keyframes | 7 |
| Time span | 0–50 hpi |
| Phenomenon shown | [Absent cleavage (AC)](../phenomena/cleavage-division-patterns-2.md#ac--absent-cleavage-ac) |
| Evidence | ⚠ needs-check |
| Record cites | IMG-260 [O] |

A cleavage furrow appears and disappears; cells do not separate, leaving one binucleated cell.

TL4 relevance: Unlike RC, AC never completely separates into two cells.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `oocyte-mii` | 1 | [t0](../timeline-events-d0-d3.md#t0--fertilization-t0) | | | |
| 2 | 3.5 | `zygote-pb2-only` | 1 | [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 60 | | |
| 3 | 8.3 | `zygote-2pn` | 1 | [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | | | |
| 4 | 23.3 | `zygote-pn-faded` | 1 | [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | | | |
| 5 | 25.8 | `ph-ac#f0` | 1 | | | Apparent division – illustration ⚠ | |
| 6 | 28 | `ph-ac#f1` | 1 | | | | |
| 7 | 50 | `ph-ac#f1` | 1 | | | | |

Decisive frames of the phenomenon:
- Frame 0: A cleavage furrow appears transiently without completely dividing the cell.
- Frame 1: The furrow disappears, leaving one binucleated cell; cell count does not increase.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf
- Milestones of the normal course without a labelled keyframe here: t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB

Figures of the phenomenon ([Absent cleavage (AC)](../phenomena/cleavage-division-patterns-2.md#ac--absent-cleavage-ac)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | [EU-308, 2017] | 0.84 % | | EU-308 [U] | ⚠ needs-check |
| Prognosis | [EU-308, 2017] | 25 %; 25 % (1/4) | Implantation rate | EU-308 [U] | ⚠ needs-check |
| Prognosis | note | Very small sample (4 transferred embryos). | | | |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Reverse cleavage (RC)](../phenomena/cleavage-division-patterns.md#rc--reverse-cleavage-rc) | AC never completely separates into two cells | Frames around division |
| [Occlusion](../look-alikes.md#che-khuat--occlusion) | With occlusion the furrow remains visible in another plane; with AC no complete furrow is seen in any plane | ≥ 3 FP |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Reverse cleavage 4→3 (RC)](sc-rc.md) · [Direct cleavage 1→3 (DC)](sc-dc.md) · [Rapid cleavage (cc2 < 5 h)](sc-rapid.md) · [Cell lysis 4→3 (CL)](sc-cl.md) · [Multinucleation at 2 cells (MNB)](sc-mnb.md)

## Search keywords (VI / JA / EN)

- VI: Phân cắt vắng (AC)
- JA: 分割欠如（Absent cleavage、AC）
- EN: Absent cleavage (AC)
- IDs / labels: `sc-ac` · `ac`
- Phenomenon keywords: Phân cắt vắng (AC) · 分割欠如（Absent cleavage、AC） · Absent cleavage (AC) · AC

## Sources

- Sources (year, kind, licence class, read level): `EU-308` (~2020, observational, unknown, excerpt) · `IMG-260` (2024, review, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#ac`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#rate-ac`

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
