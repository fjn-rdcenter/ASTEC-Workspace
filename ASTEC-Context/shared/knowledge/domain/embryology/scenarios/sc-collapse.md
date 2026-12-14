---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Collapse and re-expansion — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Collapse and re-expansion | Co sụp và tái giãn nở | collapseと再拡張 | `sc-collapse` |

## Summary

Development case with [Collapse](../phenomena/blastocyst-dynamics.md#co-sup--collapse): Blastocyst shrinkage and re-expansion; [EU-744, 2020]: ≥ 50 % volume reduction is collapse, < 50 % is contraction.

Plain explanation: The blastocyst cavity collapses and re-expands. Repeated contractions after tB are associated with aneuploidy.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | no |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 23 |
| Time span | 0–133 hpi |
| Phenomenon shown | [Collapse](../phenomena/blastocyst-dynamics.md#co-sup--collapse) |
| Evidence | ⚠ needs-check |
| Record cites | EU-744 methods [U]; INT-313 [O] |

The expanded blastocyst contracts (volume reduction ≥ 50 %) and re-expands.

TL4 relevance: Contraction < 50 % is physiological 'breathing'; ≥ 2 events after tB relate to poorer outcomes.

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
| 18 | 113 | `ph-collapse#f0` | | [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) | | | |
| 19 | 117 | `ph-collapse#f1` | | | | Illustration ⚠ | |
| 20 | 118 | `ph-collapse#f2` | | | 90 | Illustration ⚠ | |
| 21 | 121 | `ph-collapse#f3` | | | | | |
| 22 | 123.0 | `bl-exp-5` | | | | No tHN cohort (03 §2) – illustrative position ⚠, not a label | {"diameterRel": 1.32} |
| 23 | 133 | `bl-exp-6` | | [tHB](../timeline-events-d4-d7-2.md#thb--complete-hatching-thb) | | | {"diameterRel": 1.39} |

Decisive frames of the phenomenon:
- Frame 0: Expanded blastocyst, TE against the zona.
- Frame 1: TE begins separating from the zona, creating a gap.
- Frame 2: The cavity collapses, volume decreases ≥ 50 % ([EU-744]) – count as one collapse.
- Frame 3: The embryo re-expands; count collapses after tB.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: t0, tPB2, tPNa, tPNf, t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB
- Milestones of the normal course without a labelled keyframe here: none

Figures of the phenomenon ([Collapse](../phenomena/blastocyst-dynamics.md#co-sup--collapse)):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | Meta-analysis | median 37 % (P3–P97 17.4–56.2) | | INT-312 [O] | 🔶 conflict |
| Rate | [IMG-260, 2024] | 20–50 % | 1–9 events | IMG-260 [O] | 🔶 conflict |
| Rate | Istanbul 2025 | ~1/4 | Blastocysts | EU-001 [R] | 🔶 conflict |
| Rate | app display text | ~1/4–1/2 of blastocysts | | | 🔶 conflict |
| Rate | note | 17.4–56.2 is a meta-analysis confidence interval, not P3–P97. | | | |
| Prognosis ★ | ≥ 2 events after tB | 2.6; OR 2.6 | Aneuploidy | INT-313 [O] | ✔ verified |
| Prognosis | Meta-analysis | 0.7; RR 0.70 | Euploidy | INT-312 [O] | ✔ verified |
| Prognosis | app display text | ≥ 2 events after tB: aneuploidy OR 2.6 | | | ✔ verified |
| Prognosis | note | Effect on pregnancy remains unclear (Istanbul 2025). | | | |

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Physiological 'breathing' (contraction < 50 %)](../look-alikes.md#tho-sinh-ly--physiological-breathing-contraction--50-) | Volume reduction ≥ 50 %, TE separates from the zona | Continuous D5–D6 |
| [Post-warming blastocyst](../phenomena/post-warm.md#post-warm--post-warming-blastocyst) | Post-warm metadata | Metadata |
| [Artificial shrinkage](../look-alikes.md#thu-nho-nhan-tao--artificial-shrinkage) | Metadata on pre-cryopreservation laser manipulation | Metadata |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Post-warming blastocyst](sc-post-warm.md) · [Hatching](sc-hatching.md)

## Search keywords (VI / JA / EN)

- VI: Co sụp và tái giãn nở
- JA: collapseと再拡張
- EN: Collapse and re-expansion
- IDs / labels: `sc-collapse` · `co-sup`
- Phenomenon keywords: Co sụp (collapse) · 虚脱（collapse） · Collapse

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-744` (2020, observational, unknown, fulltext) · `IMG-260` (2024, review, open, fulltext) · `INT-312` (2023, rct-meta, open, excerpt) · `INT-313` (2024, observational, open, abstract)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#co-sup`

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Cryopreservation — vitrification and warming steps](../cryo.md)
- [Gardner grading of the blastocyst (expansion, ICM, TE, ranking rules)](../gardner.md)
- [Blastocyst — stage (D5–D7)](../stages/blastocyst.md)
- [Cleavage – 2 cells — stage (D1–D2)](../stages/cleavage-2.md)
- [Cleavage – 4 cells — stage (D2)](../stages/cleavage-4.md)
- [Cleavage – 8 cells — stage (D3)](../stages/cleavage-8.md)
- [Morula — stage (D4)](../stages/morula.md)
- [Zygote — stage (D1)](../stages/zygote.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
