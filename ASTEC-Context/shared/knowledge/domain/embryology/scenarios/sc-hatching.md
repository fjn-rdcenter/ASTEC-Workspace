---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Hatching — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Hatching | Thoát màng | 孵化（透明帯からの脱出） | `sc-hatching` |

## Summary

Development case with [Hatching](../phenomena/blastocyst-dynamics.md#thoat-mang--hatching): TE emerges through the zona pellucida (tHN), then exits completely (tHB).

Plain explanation: The blastocyst emerges from its outer coat – necessary before implantation.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 20 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Hatching](../phenomena/blastocyst-dynamics.md#thoat-mang--hatching) |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R]; EU-741 [P] |

Expanded blastocyst: TE emerges through the zona pellucida and then exits completely.

TL4 relevance: No cohort data for tHN; hatching position relative to ICM varies 🔶.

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
| 18 | 113 | `ph-hatching#f0` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | |
| 19 | 123 | `ph-hatching#f1` | | | | tHN – illustration ⚠ | |
| 20 | 133 | `ph-hatching#f2` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | |

Decisive frames of the phenomenon:
- Frame 0: Expansion (stage 4) – thin zona.
- Frame 1: TE emerges through the zona opening (stage 5, tHN).
- Frame 2: Fully hatched, empty zona left behind (stage 6, tHB).
- Frame 3: Reference frame – early emergence through a procedural opening (see separate card).

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: none

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Early hatching through a procedural opening](../phenomena/blastocyst-dynamics.md#thoat-mang-som-ky-thuat--early-hatching-through-a-procedural-opening) | Manipulation history (ICSI / laser / biopsy) | Metadata |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Collapse and re-expansion](sc-collapse.md)

## Search keywords (VI / JA / EN)

- VI: Thoát màng
- JA: 孵化（透明帯からの脱出）
- EN: Hatching
- IDs / labels: `sc-hatching` · `thoat-mang`
- Phenomenon keywords: Thoát màng (hatching) · 孵化（hatching） · Hatching

## Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext) · `EU-741` (2016, observational, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoat-mang`

## Linked from

Pages that refer to this page (reverse links):

- [After D7 — implantation steps and Carnegie stages](../after-d7.md)
- [Gardner grading of the blastocyst (expansion, ICM, TE, ranking rules)](../gardner.md)
- [Blastocyst — stage (D5–D7)](../stages/blastocyst.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Cleavage – 4 cells — stage (D2)](../stages/cleavage-4.md)
- [Cleavage – 8 cells — stage (D3)](../stages/cleavage-8.md)
- [Morula — stage (D4)](../stages/morula.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
