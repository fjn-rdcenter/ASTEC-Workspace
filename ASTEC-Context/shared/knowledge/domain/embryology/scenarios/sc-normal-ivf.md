---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Normal (conventional IVF) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Normal (conventional IVF) | Bình thường (IVF thường) | 正常（通常IVF） | `sc-normal-ivf` |

## Summary

Reference course of a normally developing embryo, as drawn by the app timeline player.

| Field | Value |
|---|---|
| Fertilisation method | ivf |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 20 |
| Time span | 0–134 hpi |
| Phenomenon shown | none (reference course) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 table 1 [R]; INT-001 table 2 [O] |

Conventional IVF: use Istanbul 2025 IVF medians where available; otherwise ICSI + 1 hour (IVF is 1–2 hours later).

TL4 relevance: IVF time 0 is imprecise; normalize to tPNf when comparing with ICSI.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `oocyte-mii` | 1 | [t0](../timeline-events-d0-d3.md#t0--fertilization-t0) | | | |
| 2 | 4.5 | `zygote-pb2-only` | 1 | [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 60 | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 3 | 9.3 | `zygote-2pn` | 1 | [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 4 | 24 | `zygote-pn-faded` | 1 | [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | | | |
| 5 | 27 | `cleavage-2` | 2 | [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) | | | |
| 6 | 37.9 | `cleavage-3` | 3 | [t3](../timeline-events-d0-d3.md#t3--3-cells-t3) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 7 | 39 | `cleavage-4` | 4 | [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) | | | |
| 8 | 50.9 | `cleavage-5` | 5 | [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 9 | 53.5 | `cleavage-6` | 6 | [t6](../timeline-events-d0-d3-2.md#t6--6-cells-t6) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 10 | 56.2 | `cleavage-7` | 7 | [t7](../timeline-events-d0-d3-2.md#t7--7-cells-t7) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 11 | 58 | `cleavage-8` | 8 | [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) | | | |
| 12 | 71.1 | `cleavage-8` | 9 | [t9+](../timeline-events-d4-d7.md#t9---9-cells-t9) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | |
| 13 | 81.2 | `morula` | | [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | {"morphParam": {"boundary": 0.5}} |
| 14 | 91 | `morula` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 15 | 100 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | {"diameterRel": 1.0} |
| 16 | 103.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 17 | 107 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 18 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 19 | 123.5 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 20 | 134 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | IVF ≈ ICSI + 1 h ⚠ (03 §1) | {"diameterRel": 1.39} |

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

| Milestone | This scenario (hpi) | Normal ICSI (hpi) | Difference (h) |
|---|---|---|---|
| [tPB2](../timeline-events-d0-d3.md#tpb2--polar-body-2-tpb2) | 4.5 | 3.5 | +1.0 |
| [tPNa](../timeline-events-d0-d3.md#tpna--pronuclear-appearance-tpna) | 9.3 | 8.3 | +1.0 |
| [tPNf](../timeline-events-d0-d3.md#tpnf--pronuclear-disappearance-tpnf) | 24 | 23.3 | +0.7 |
| [t2](../timeline-events-d0-d3.md#t2--2-cells-t2) | 27 | 25.8 | +1.2 |
| [t3](../timeline-events-d0-d3.md#t3--3-cells-t3) | 37.9 | 36.9 | +1.0 |
| [t4](../timeline-events-d0-d3-2.md#t4--4-cells-t4) | 39 | 38.3 | +0.7 |
| [t5](../timeline-events-d0-d3-2.md#t5--5-cells-t5) | 50.9 | 49.9 | +1.0 |
| [t6](../timeline-events-d0-d3-2.md#t6--6-cells-t6) | 53.5 | 52.5 | +1.0 |
| [t7](../timeline-events-d0-d3-2.md#t7--7-cells-t7) | 56.2 | 55.2 | +1.0 |
| [t8](../timeline-events-d0-d3-2.md#t8--8-cells-t8) | 58 | 58.7 | -0.7 |
| [t9+](../timeline-events-d4-d7.md#t9---9-cells-t9) | 71.1 | 70.1 | +1.0 |
| [tSC](../timeline-events-d4-d7.md#tsc--start-of-compaction-tsc) | 81.2 | 80.2 | +1.0 |
| [tM](../timeline-events-d4-d7.md#tm--morula-tm) | 91 | 88.9 | +2.1 |
| [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | 100 | 99 | +1.0 |
| [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | 107 | 109.9 | -2.9 |
| [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | 134 | 133 | +1.0 |

- Same time as the normal ICSI course: t0, tEB
- Milestones of the normal course without a labelled keyframe here: none

## Differentiate from

— (nothing recorded in the source for this item)

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md)

## Search keywords (VI / JA / EN)

- VI: Bình thường (IVF thường)
- JA: 正常（通常IVF）
- EN: Normal (conventional IVF)
- IDs / labels: `sc-normal-ivf`

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `INT-001` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#gio-quan-sat`

## Linked from

Pages that refer to this page (reverse links):

- [Before fertilisation: oocyte maturation, stimulation, sperm and oocyte preparation](../background/before-fertilisation.md)
- [Fertilisation: conventional IVF and ICSI](../background/fertilisation-ivf-icsi.md)
- [Process overview: from stimulation to implantation (one page)](../background/process-overview.md)
- [Timing conventions: observation hours, time-lapse nomenclature and time normalisation](../background/timing-conventions.md)
- [Variation by patient and by laboratory](../background/variation-patient-and-lab.md)
- [Absent cleavage (AC) — scenario](sc-ac.md)
- [Cell lysis 4→3 (CL) — scenario](sc-cl.md)
- [Collapse and re-expansion — scenario](sc-collapse.md)
- [Direct cleavage 1→3 (DC) — scenario](sc-dc.md)
- [Partial compaction – exclusion — scenario](sc-exclusion.md)
- [Partial compaction – extrusion — scenario](sc-extrusion.md)
- [Hatching — scenario](sc-hatching.md)
- [Multinucleation at 2 cells (MNB) — scenario](sc-mnb.md)
- [Post-warming blastocyst — scenario](sc-post-warm.md)
- [Rapid cleavage (cc2 < 5 h) — scenario](sc-rapid.md)
- [Reverse cleavage 4→3 (RC) — scenario](sc-rc.md)
- [Blastocyst — stage (D5–D7)](../stages/blastocyst.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Cleavage – 4 cells — stage (D2)](../stages/cleavage-4.md)
- [Cleavage – 8 cells — stage (D3)](../stages/cleavage-8.md)
- [Morula — stage (D4)](../stages/morula.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
