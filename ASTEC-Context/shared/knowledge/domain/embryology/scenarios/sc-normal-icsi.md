---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Normal (ICSI, [INT-001, 2024]) — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Normal (ICSI, [INT-001, 2024]) | Bình thường (ICSI, [INT-001, 2024]) | 正常（ICSI、[INT-001, 2024]） | `sc-normal-icsi` |

## Summary

Reference course of a normally developing embryo, as drawn by the app timeline player.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 20 |
| Time span | 0–133 hpi |
| Phenomenon shown | none (reference course) |
| Evidence | ✔ verified |
| Record cites | INT-001 table 2 [O] |

ICSI progression follows [INT-001, 2024] medians (euploid blastocysts, 20-minute imaging). Each landmark is a median; real embryos vary within P3–P97.

TL4 relevance: Use as a reference trajectory for video comparison; remember the reference population is euploid embryos.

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
| 14 | 88.9 | `morula` | | [tM](../timeline-events-d4-d7.md#tm--morula-tm) | | | {"morphParam": {"boundary": 0.15}} |
| 15 | 99 | `bl-exp-1` | | [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) | | | {"diameterRel": 1.0} |
| 16 | 104.5 | `bl-exp-2` | | | | Between tSB and tB – illustrative position ⚠ | {"diameterRel": 1.0} |
| 17 | 109.9 | `bl-exp-3` | | [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) | | | {"diameterRel": 1.04} |
| 18 | 113 | `bl-exp-4` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | {"diameterRel": 1.32} |
| 19 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 20 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

## Figures (numbers)

The keyframe times above are the ICSI reference values of the milestones; ranges are in [Timeline — events D0–D3](../timeline-events-d0-d3.md), [events D4–D7](../timeline-events-d4-d7.md) and [the quick reference](../quick-reference.md).

## Differentiate from

— (nothing recorded in the source for this item)

## Related scenarios

- [Normal (conventional IVF)](sc-normal-ivf.md)

## Search keywords (VI / JA / EN)

- VI: Bình thường (ICSI, [INT-001, 2024])
- JA: 正常（ICSI、[INT-001, 2024]）
- EN: Normal (ICSI, [INT-001, 2024])
- IDs / labels: `sc-normal-icsi`

## Sources

- Sources (year, kind, licence class, read level): `INT-001` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#danh-phap`

## Linked from

Pages that refer to this page (reverse links):

- [Before fertilisation: oocyte maturation, stimulation, sperm and oocyte preparation](../background/before-fertilisation.md)
- [Fertilisation: conventional IVF and ICSI](../background/fertilisation-ivf-icsi.md)
- [Process overview: from stimulation to implantation (one page)](../background/process-overview.md)
- [Timing conventions: observation hours, time-lapse nomenclature and time normalisation](../background/timing-conventions.md)
- [Variation by patient and by laboratory](../background/variation-patient-and-lab.md)
- [Gardner grading of the blastocyst (expansion, ICM, TE, ranking rules)](../gardner.md)
- [Structures of the cleavage embryo, morula and blastocyst (parts shown in the figures)](../parts-cleavage-blastocyst.md)
- [Structures not visible with normal optics, and drawing markers](../parts-molecular-markers.md)
- [Structures of the oocyte and zygote (parts shown in the figures)](../parts-oocyte-zygote.md)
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
