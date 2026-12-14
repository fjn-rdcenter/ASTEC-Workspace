---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Post-warming blastocyst

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


On this page:

| Phenomenon | Vietnamese | Severity | Scenario | Evidence |
|---|---|---|---|---|
| [Post-warming blastocyst](post-warm.md#post-warm--post-warming-blastocyst) | Phôi nang sau rã đông | technical | [Post-warming blastocyst](../scenarios/sc-post-warm.md) | ⚠ needs-check |

Each block below uses the fixed frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords · Sources.

## post-warm — Post-warming blastocyst

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Post-warming blastocyst | Phôi nang sau rã đông | 融解後胚盤胞 | `post-warm` |

### Summary

Cavity shrinkage from cryopreservation/warming, followed by re-expansion within hours; new t0 = warming time.

Plain explanation: The embryo shrinks immediately after warming – not biological collapse. Time 0 is warming.

| Field | Value |
|---|---|
| Group | post-warm |
| Severity (app class) | technical |
| When it can occur | basis: stage; note: Blastocyst after warming – counted from warming, not in hpi |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `meta post_warm = true (không gắn event_collapse)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 1 |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R] |

TL4 relevance: Flag as post-warm; tRE/tCRE are re-expansion landmarks (ESHRE 2020).

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Immediately after warming: shrunken embryo and collapsed cavity; new t0 = warming time. (figure `ph-post-warm#f0`)
- Frame 1: Re-expansion (tRE onset → tCRE when the cavity fills the perivitelline space); usually within hours ⚠. (figure `ph-post-warm#f1`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Collapse](blastocyst-dynamics.md#co-sup--collapse) | Fresh/warmed metadata; tRE/tCRE | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-post-warm` |
| [Artificial shrinkage](../look-alikes.md#thu-nho-nhan-tao--artificial-shrinkage) | Artificial shrinkage is immediately before cryopreservation; post-warm is immediately after warming | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thu-nho-nhan-tao` |
| [Developmental arrest](cleavage-division-patterns-2.md#ngung-phat-trien--developmental-arrest) | Viable warmed embryos re-expand within a few hours | A few hours after warming | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-post-warm` |

Named as a look-alike in: [Developmental arrest](cleavage-division-patterns-2.md#ngung-phat-trien--developmental-arrest) · [Collapse](blastocyst-dynamics.md#co-sup--collapse)

Observation entries that lead here: [The cavity collapses and re-expands](../what-do-i-see.md#pn-khoang-xep--the-cavity-collapses-and-re-expands) · [The embryo shrinks immediately after warming](../what-do-i-see.md#rd-co-nho--the-embryo-shrinks-immediately-after-warming) · [A warmed embryo has not yet re-expanded](../what-do-i-see.md#rd-khong-tai-gian--a-warmed-embryo-has-not-yet-re-expanded)

### Related scenarios

- [Post-warming blastocyst](../scenarios/sc-post-warm.md) — plays this phenomenon in the timeline player.

### Further detail (source documents)

- Re-expansion within 1–4 h ⚠; the speed of re-expansion may predict outcome ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)
- ESHRE 2020 Table II was checked in full text [EU-007]: it defines tRE and tCRE (tCRE = cavity fills the perivitelline space) but gives no hour values, so "1–4 h" stays general knowledge ⚠ and the app draws the scene with a ⚠ badge. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)
- Other findings after warming: degenerating cells (dark, lost borders), used to judge the share of live cells in a D3 embryo; a laser hole in the zona, through which the embryo may hatch early. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)
- A warmed-embryo video has a new t0 = time of warming; its landmarks must not be mixed with those of fresh embryos. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)

### Search keywords (VI / JA / EN)

- VI: Phôi nang sau rã đông · thời điểm phôi nang bắt đầu giãn nở lại sau rã đông · thời điểm phôi nang giãn nở lại hoàn toàn sau rã đông
- JA: 融解後胚盤胞
- EN: Post-warming blastocyst · tRE · time of re-expansion · tCRE · time of complete re-expansion
- IDs / labels: `post-warm` · `meta post_warm = true (không gắn event_collapse)`

### Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-post-warm`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thu-nho-nhan-tao`, `doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`

## Linked from

Pages that refer to this page (reverse links):

- [Cryopreservation — vitrification and warming steps](../cryo.md)
- [Collapse and re-expansion — scenario](../scenarios/sc-collapse.md)
