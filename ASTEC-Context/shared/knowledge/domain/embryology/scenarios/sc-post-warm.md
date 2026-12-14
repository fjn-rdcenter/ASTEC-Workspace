---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Post-warming blastocyst — scenario

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Post-warming blastocyst | Phôi nang sau rã đông | 融解後胚盤胞 | `sc-post-warm` |

## Summary

Development case with [Post-warming blastocyst](../phenomena/post-warm.md#post-warm--post-warming-blastocyst): Cavity shrinkage from cryopreservation/warming, followed by re-expansion within hours; new t0 = warming time.

Plain explanation: The embryo shrinks immediately after warming – not biological collapse. Time 0 is warming.

| Field | Value |
|---|---|
| Fertilisation method | icsi |
| Post-warming | yes |
| Transition between keyframes (`morph`) | linear |
| Keyframes | 3 |
| Time span | 0–12 hpi |
| Phenomenon shown | [Post-warming blastocyst](../phenomena/post-warm.md#post-warm--post-warming-blastocyst) |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R] |

Immediately after warming, the cavity is collapsed from cryopreservation/warming and re-expands within hours. Time 0 is warming.

TL4 relevance: Do not label newly warmed embryos as collapse; record fresh/warmed metadata.

## Recognition features

Course of the case, keyframe by keyframe (what the embryo looks like at each time):

| # | t (hpi) | Figure | Cells | Milestone | Shown for (min) | Note | Drawing parameters |
|---|---|---|---|---|---|---|---|
| 1 | 0 | `ph-post-warm#f0` | | | | | |
| 2 | 2 | `ph-post-warm#f1` | | | | Re-expansion 1–4 h ⚠ (06 §4) | |
| 3 | 12 | `bl-exp-4` | | | | | |

Decisive frames of the phenomenon:
- Frame 0: Immediately after warming: shrunken embryo and collapsed cavity; new t0 = warming time.
- Frame 1: Re-expansion (tRE onset → tCRE when the cavity fills the perivitelline space); usually within hours ⚠.

## Figures (numbers)

Keyframe times against [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) (comparison computed by this KB, not in the source):

- Same time as the normal ICSI course: none
- Milestones of the normal course without a labelled keyframe here: t0, tPB2, tPNa, tPNf, t2, t3, t4, t5, t6, t7, t8, t9+, tSC, tM, tSB, tB, tEB, tHB

## Differentiate from

| Do not confuse with | Decisive sign | Frames needed |
|---|---|---|
| [Collapse](../phenomena/blastocyst-dynamics.md#co-sup--collapse) | Fresh/warmed metadata; tRE/tCRE | Metadata |
| [Artificial shrinkage](../look-alikes.md#thu-nho-nhan-tao--artificial-shrinkage) | Artificial shrinkage is immediately before cryopreservation; post-warm is immediately after warming | Metadata |
| [Developmental arrest](../phenomena/cleavage-division-patterns-2.md#ngung-phat-trien--developmental-arrest) | Viable warmed embryos re-expand within a few hours | A few hours after warming |

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](sc-normal-icsi.md) · [Normal (conventional IVF)](sc-normal-ivf.md) · [Collapse and re-expansion](sc-collapse.md)

## Search keywords (VI / JA / EN)

- VI: Phôi nang sau rã đông
- JA: 融解後胚盤胞
- EN: Post-warming blastocyst
- IDs / labels: `sc-post-warm` · `post-warm`
- Phenomenon keywords: Phôi nang sau rã đông · 融解後胚盤胞 · Post-warming blastocyst

## Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`

## Linked from

Pages that refer to this page (reverse links):

- [International comparison — Japan, Europe, USA, Vietnam](../background/international-comparison.md)
- [Cryopreservation — vitrification and warming steps](../cryo.md)
- [What do I see? — from an observation to the candidate phenomena](../what-do-i-see.md)
