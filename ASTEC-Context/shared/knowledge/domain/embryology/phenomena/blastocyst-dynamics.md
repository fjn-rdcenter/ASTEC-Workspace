---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Blastocyst phenomena — collapse, hatching, timing (D5–D7)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


On this page:

| Phenomenon | Vietnamese | Severity | Scenario | Evidence |
|---|---|---|---|---|
| [Collapse](blastocyst-dynamics.md#co-sup--collapse) | Co sụp (collapse) | atypical | [Collapse and re-expansion](../scenarios/sc-collapse.md) | 🔶 conflict |
| [Cytoplasmic strings](blastocyst-dynamics.md#soi-bao-tuong--cytoplasmic-strings) | Sợi bào tương | positive | | ✔ verified |
| [Hatching](blastocyst-dynamics.md#thoat-mang--hatching) | Thoát màng (hatching) | normal | [Hatching](../scenarios/sc-hatching.md) | ✔ verified |
| [Early hatching through a procedural opening](blastocyst-dynamics.md#thoat-mang-som-ky-thuat--early-hatching-through-a-procedural-opening) | Thoát màng sớm qua lỗ kỹ thuật | technical | | ⚠ needs-check |
| [Delayed blastocyst (D6/D7)](blastocyst-dynamics.md#phoi-nang-cham--delayed-blastocyst-d6d7) | Phôi nang chậm (D6/D7) | atypical | | ✔ verified |

Each block below uses the fixed frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords · Sources.

## co-sup — Collapse

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Collapse | Co sụp (collapse) | 虚脱（collapse） | `co-sup` |

### Summary

Blastocyst shrinkage and re-expansion; [EU-744, 2020]: ≥ 50 % volume reduction is collapse, < 50 % is contraction.

Plain explanation: The blastocyst cavity collapses and re-expands. Repeated contractions after tB are associated with aneuploidy.

| Field | Value |
|---|---|
| Group | blastocyst |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) p3 (88.9 hpi, ICSI) → end of the timeline |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `event_collapse (+ số lần, ngưỡng ≥ 50 %)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | 🔶 conflict |
| Record cites | EU-744 methods [U]; EU-001 [R]; IMG-260 [O]; INT-312 [O]; INT-313 [O] |

TL4 relevance: Record collapse count; do not label immediately warmed embryos.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Expanded blastocyst, TE against the zona. (figure `ph-collapse#f0`)
- Frame 1: TE begins separating from the zona, creating a gap. (figure `ph-collapse#f1`)
- Frame 2: The cavity collapses, volume decreases ≥ 50 % ([EU-744]) – count as one collapse. (figure `ph-collapse#f2`)
- Frame 3: The embryo re-expands; count collapses after tB. (figure `ph-collapse#f3`)

Definitions by source:
- [EU-744, 2020]: Collapse = volume reduction ≥ 50 %; < 50 % = contraction. — EU-744 methods [U]
- Istanbul 2025 / [IMG-260]: No cutoff specified; the literature lacks consensus. — EU-001 [R]; IMG-260 [O]

### Figures (numbers)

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

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Physiological 'breathing' (contraction < 50 %)](../look-alikes.md#tho-sinh-ly--physiological-breathing-contraction--50-) | Volume reduction ≥ 50 %, TE separates from the zona | Continuous D5–D6 | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-co-sup` |
| [Post-warming blastocyst](post-warm.md#post-warm--post-warming-blastocyst) | Post-warm metadata | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-co-sup` |
| [Artificial shrinkage](../look-alikes.md#thu-nho-nhan-tao--artificial-shrinkage) | Metadata on pre-cryopreservation laser manipulation | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-co-sup` |

Named as a look-alike in: [Cytoplasmic strings](blastocyst-dynamics.md#soi-bao-tuong--cytoplasmic-strings) · [Post-warming blastocyst](post-warm.md#post-warm--post-warming-blastocyst)

Observation entries that lead here: [The cavity collapses and re-expands](../what-do-i-see.md#pn-khoang-xep--the-cavity-collapses-and-re-expands)

### Related scenarios

- [Collapse and re-expansion](../scenarios/sc-collapse.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Blastocyst](../stages/blastocyst.md)

### Search keywords (VI / JA / EN)

- VI: Co sụp (collapse)
- JA: 虚脱（collapse）
- EN: Collapse
- IDs / labels: `co-sup` · `event_collapse (+ số lần, ngưỡng ≥ 50 %)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-744` (2020, observational, unknown, fulltext) · `IMG-260` (2024, review, open, fulltext) · `INT-312` (2023, rct-meta, open, excerpt) · `INT-313` (2024, observational, open, abstract)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#co-sup`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-co-sup`

## soi-bao-tuong — Cytoplasmic strings

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cytoplasmic strings | Sợi bào tương | 細胞質ストリングス | `soi-bao-tuong` |

### Summary

Fine cytoplasmic strings connect TE to ICM or TE cells to each other as the cavity expands.

Plain explanation: Fine strands across the blastocoel – favorable, not abnormal.

| Field | Value |
|---|---|
| Group | blastocyst |
| Severity (app class) | positive |
| When it can occur | basis: milestone; window [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) p3 (88.9 hpi, ICSI) → end of the timeline |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `blast_cytoplasmic_strings (dấu hiệu tốt)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 4 |
| Evidence | ✔ verified |
| Record cites | INT-316→IMG-252 [O]; INT-315 [O]; EU-001 [R] |

TL4 relevance: Visible only in certain focal planes.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Fine intracavitary strands connect ICM–TE or TE–TE; clear only in a few planes. (figure `ph-strings#f0`)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate ★ | Blastocysts | 81.2 % | | INT-316→IMG-252 [O] | ✔ verified |
| Rate | Istanbul 2025 / [IMG-260] | 55–85 % | Expanded blastocysts | EU-001 [R]; IMG-260 [O] | ✔ verified |
| Prognosis | Clinical pregnancy, live birth | positive | | INT-315 [O] | ✔ verified |
| Prognosis | note | Istanbul 2025: increased implantation; independent ranking value remains unclear. | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Collapse](blastocyst-dynamics.md#co-sup--collapse) | TE folds/edges remain near the wall during contraction; cytoplasmic strings span the cavity and connect two cells | ≥ 3 FP | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-soi-bao-tuong` |
| [Perivitelline threads](zygote-2.md#soi-quanh-noan--perivitelline-threads) | Perivitelline threads are in the perivitelline space from D1; cytoplasmic strings lie within the blastocoel | ≥ 3 FP | `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#soi-quanh-noan` |

Named as a look-alike in: [Perivitelline threads](zygote-2.md#soi-quanh-noan--perivitelline-threads)

Observation entries that lead here: [Fine strands within the cavity](../what-do-i-see.md#pn-soi--fine-strands-within-the-cavity)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Blastocyst](../stages/blastocyst.md)

### Further detail (source documents)

- Istanbul 2025 states that cytoplasmic strings are associated with higher implantation and may be used clinically ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#soi-bao-tuong`).

### Search keywords (VI / JA / EN)

- VI: Sợi bào tương
- JA: 細胞質ストリングス
- EN: Cytoplasmic strings
- IDs / labels: `soi-bao-tuong` · `blast_cytoplasmic_strings (dấu hiệu tốt)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `IMG-252` (2023, observational, open, fulltext) · `IMG-260` (2024, review, open, fulltext) · `INT-315` (2022, observational, open, abstract)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#soi-bao-tuong`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#soi-quanh-noan`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-soi-bao-tuong`

## thoat-mang — Hatching

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Hatching | Thoát màng (hatching) | 孵化（hatching） | `thoat-mang` |

### Summary

TE emerges through the zona pellucida (tHN), then exits completely (tHB).

Plain explanation: The blastocyst emerges from its outer coat – necessary before implantation.

| Field | Value |
|---|---|
| Group | blastocyst |
| Severity (app class) | normal |
| When it can occur | basis: milestone; window [tEB](../timeline-events-d4-d7.md#teb--expanded-blastocyst-teb) median (113 hpi, ICSI) → end of the timeline; note: tHB (fully hatched) median ~133 hpi in euploid embryos ([EU-741]); no cohort yet for tHN.; EU-741 [P]; `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#thb` |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `mốc tHN, tHB` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | ✔ verified |
| Record cites | EU-007 table II [R] |

TL4 relevance: No cohort data for tHN; hatching position relative to ICM varies 🔶.

### Recognition features

On time-lapse, frame by frame:
- Frame 0: Expansion (stage 4) – thin zona. (figure `ph-hatching#f0`)
- Frame 1: TE emerges through the zona opening (stage 5, tHN). (figure `ph-hatching#f1`)
- Frame 2: Fully hatched, empty zona left behind (stage 6, tHB). (figure `ph-hatching#f2`)
- Frame 3: Reference frame – early emergence through a procedural opening (see separate card). (figure `ph-hatching#f3`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Early hatching through a procedural opening](blastocyst-dynamics.md#thoat-mang-som-ky-thuat--early-hatching-through-a-procedural-opening) | Manipulation history (ICSI / laser / biopsy) | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thoat-mang-som` |

Named as a look-alike in: [Early hatching through a procedural opening](blastocyst-dynamics.md#thoat-mang-som-ky-thuat--early-hatching-through-a-procedural-opening)

Observation entries that lead here: [Trophectoderm protrudes beyond the zona](../what-do-i-see.md#pn-thoat--trophectoderm-protrudes-beyond-the-zona)

### Related scenarios

- [Hatching](../scenarios/sc-hatching.md) — plays this phenomenon in the timeline player.
- Stage pages that list it: [Blastocyst](../stages/blastocyst.md)

### Search keywords (VI / JA / EN)

- VI: Thoát màng (hatching)
- JA: 孵化（hatching）
- EN: Hatching
- IDs / labels: `thoat-mang` · `mốc tHN, tHB`

### Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext) · `EU-741` (2016, observational, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#thb`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoat-mang`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thoat-mang-som`

## thoat-mang-som-ky-thuat — Early hatching through a procedural opening

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Early hatching through a procedural opening | Thoát màng sớm qua lỗ kỹ thuật | 操作孔からの早期孵化 | `thoat-mang-som-ky-thuat` |

### Summary

Early emergence through an ICSI or biopsy-laser zona opening – procedure-related.

Plain explanation: The embryo emerges early through a procedural opening, not from an intrinsic biological feature.

| Field | Value |
|---|---|
| Group | blastocyst |
| Severity (app class) | technical |
| When it can occur | basis: milestone; window [tSB](../timeline-events-d4-d7.md#tsb--start-of-blastocyst-formation-tsb) p3 (88.9 hpi, ICSI) → end of the timeline |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 2 |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R] |

TL4 relevance: Record procedure metadata; do not label as spontaneous hatching.

### Recognition features

On time-lapse, frame by frame:
- Frame 3: Early TE protrusion through an ICSI/laser zona opening, at the same location. (figure `ph-hatching#f3`)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [TE trapped in the biopsy opening](../look-alikes.md#te-ket-sinh-thiet--te-trapped-in-the-biopsy-opening) | Protrusion coincides with the zona opening; manipulation history | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thoat-mang-som` |
| [Hatching](blastocyst-dynamics.md#thoat-mang--hatching) | Natural hatching in stage 4–5 embryos without a procedural opening | Metadata | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thoat-mang-som` |

Named as a look-alike in: [Hatching](blastocyst-dynamics.md#thoat-mang--hatching)

Observation entries that lead here: [Trophectoderm protrudes beyond the zona](../what-do-i-see.md#pn-thoat--trophectoderm-protrudes-beyond-the-zona)

### Related scenarios

- No scenario in the app plays this phenomenon.

### Search keywords (VI / JA / EN)

- VI: Thoát màng sớm qua lỗ kỹ thuật
- JA: 操作孔からの早期孵化
- EN: Early hatching through a procedural opening
- IDs / labels: `thoat-mang-som-ky-thuat`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoat-mang`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-thoat-mang-som`

## phoi-nang-cham — Delayed blastocyst (D6/D7)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Delayed blastocyst (D6/D7) | Phôi nang chậm (D6/D7) | 遅延胚盤胞（D6/D7） | `phoi-nang-cham` |

### Summary

Late blastocyst formation on D6–D7; implantation is lower than D5, but embryos may still be usable.

Plain explanation: Later blastocyst formation can still result in healthy babies.

| Field | Value |
|---|---|
| Group | blastocyst |
| Severity (app class) | atypical |
| When it can occur | basis: milestone; window [tB](../timeline-events-d4-d7.md#tb--full-blastocyst-tb) p97 (121 hpi, ICSI) → end of the timeline; note: Slow blastocysts leading to live birth cavitate at a median of 131.6 hpi on D6 / 151.2 hpi on D7 ([author omitted, 2023]).; EU-001 [R]; `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#gio-quan-sat` |
| Label proposed for TL4 (proposal of the Embryo project, not an agreed TL4 scheme) | `blast_day (D5 \| D6 \| D7)` |
| Detection difficulty (`detectDifficulty`; values 1–4 occur in the app) | 1 |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

TL4 relevance: Record blastocyst formation day (D5/D6/D7).

### Recognition features

On time-lapse, frame by frame:
- Frame 0: tB occurs on D6 or D7 rather than D5; record blastocyst formation day.

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Rate | Istanbul 2025 | 5–10 % | Usable D7 | EU-001 [R] | ✔ verified |
| Prognosis ★ | D5 versus D6 (fresh) | 1.74; RR 1.74 | | EU-001 [R] | ✔ verified |
| Prognosis | D5 versus D6 (FET) | 1.38; RR 1.38 | | EU-001 [R] | ✔ verified |
| Prognosis | app display text | D5 vs D6: RR 1.74 (fresh) / 1.38 (FET) | | | ✔ verified |
| Prognosis | note | D7 has more aneuploidy and lower implantation, but healthy births still occur. | | | |

### Differentiate from

| Do not confuse with | Decisive sign | Frames needed | Source doc |
|---|---|---|---|
| [Developmental arrest](cleavage-division-patterns-2.md#ngung-phat-trien--developmental-arrest) | Delayed embryos continue expanding | D5–D7 | `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ngung-phat-trien` |

Named as a look-alike in: [Developmental arrest](cleavage-division-patterns-2.md#ngung-phat-trien--developmental-arrest)

Observation entries that lead here: [No blastocyst formation by D5](../what-do-i-see.md#pn-cham--no-blastocyst-formation-by-d5)

### Related scenarios

- No scenario in the app plays this phenomenon.
- Stage pages that list it: [Blastocyst](../stages/blastocyst.md)

### Further detail (source documents)

- Ordering by implantation rate is D5 > D6 > D7 ✔ [EU-001]; embryos that reach the blastocyst stage on D7 and the embryos graded ICM or TE C may still have clinical value ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoi-diem-phoi-nang`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#gardner-icm-te`).

### Search keywords (VI / JA / EN)

- VI: Phôi nang chậm (D6/D7)
- JA: 遅延胚盤胞（D6/D7）
- EN: Delayed blastocyst (D6/D7)
- IDs / labels: `phoi-nang-cham` · `blast_day (D5 | D6 | D7)`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#gio-quan-sat`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoi-diem-phoi-nang`, `doc:EE-docs/embryo-development/04b-ma-tran-phan-biet#pb-ngung-phat-trien`

## Linked from

Pages that refer to this page (reverse links):

- [After D7 — implantation steps and Carnegie stages](../after-d7.md)
- [Label proposal for TL4 annotation (draft of the Embryo project)](../background/tl4-label-proposal.md)
- [Cryopreservation — vitrification and warming steps](../cryo.md)
- [Gardner grading of the blastocyst (expansion, ICM, TE, ranking rules)](../gardner.md)
- [Post-warming blastocyst — scenario](../scenarios/sc-post-warm.md)
