# Embryology

Human embryo development from the oocyte (Day 0) to the blastocyst (Day 7) and after, for TL4 and AI work. The content comes from **Embryo Explorer** (app 1.1.1, docs v0.4), an internal FJS teaching app owned by quan-nm2 (see [project-overview.md](../../project-overview.md)).

- **Not reviewed by an embryology expert.** About half of the items are ⚠ needs-check in the source. English and Japanese names are the app's AI translation.
- For ASTEC deliverables, the [ASTEC glossary](../../glossary/README.md) wins over the names here.
- Teaching material, not medical advice. Figures are drawings, not real embryo images.

Start with [index.md](index.md): by day and hour, by stage, by phenomenon, by scenario. From something seen on the screen: [what-do-i-see.md](what-do-i-see.md). Times at a glance: [quick-reference.md](quick-reference.md).

Content pages follow one frame: Summary · Recognition features · Figures (numbers) · Differentiate from · Related scenarios · Search keywords (VI / JA / EN) · Sources. Pages longer than about 400 lines are split into parts (`-2`, `-3`).

| File or folder | Content | Read when |
|---|---|---|
| `index.md` | Index by day, stage, phenomenon and scenario | Always first |
| `what-do-i-see.md`, `what-do-i-see-2.md` | From an observation to the candidate phenomena | You start from something seen in an image |
| `quick-reference.md` | Hour → stage → normal range | You need a time or range quickly |
| `timeline-events-d0-d3.md`, `timeline-events-d0-d3-2.md` | Morphokinetic events t0 to t8 | You need the timing of an event on Day 0–3 |
| `timeline-events-d4-d7.md`, `timeline-events-d4-d7-2.md` | Morphokinetic events t9+ to tHB | You need the timing of an event on Day 4–7 |
| `timeline-indices.md`, `timeline-indices-2.md` | Derived intervals: cell cycles, synchrony | You need cc2, cc3, s2, s3 and similar |
| `timeline-observations.md`, `timeline-observations-2.md` | Static observation times D1 to D7 | You need the classic check times |
| `parts-oocyte-zygote.md`, `parts-oocyte-zygote-2.md`, `parts-oocyte-zygote-3.md` | Structures of the oocyte and zygote | You need what a structure is and how it looks (D0–D1) |
| `parts-cleavage-blastocyst.md`, `parts-cleavage-blastocyst-2.md`, `parts-cleavage-blastocyst-3.md` | Structures of the cleavage embryo, morula and blastocyst | You need what a structure is and how it looks (D2–D7) |
| `parts-molecular-markers.md`, `parts-molecular-markers-2.md`, `parts-molecular-markers-3.md` | Structures not visible with normal optics, drawing markers | You meet a molecular or drawing-only term |
| `look-alikes.md` | Things mistaken for phenomena | You suspect a false positive |
| `gardner.md` | Gardner grading (expansion, ICM, TE, ranking) | You grade or read a blastocyst grade |
| `cryo.md` | Vitrification and warming | The task is about frozen or warmed embryos |
| `after-d7.md` | Implantation steps and Carnegie stages | You need what happens after Day 7 |
| `glossary-a-l.md`, `glossary-m-z.md` | Embryology terms EN / VI / JA with explanations | You need an embryology term not in the ASTEC glossary |
| `names-vi-ja-en.md` | Names of every entity in three languages, with synonyms | You translate an embryology name |
| `abbreviations.md` | Abbreviations | You meet an abbreviation |
| `sources-registry.md` | The literature cited by the source IDs (EU-001, INT-001 …) and its licence rules | You check a source ID or reuse a figure |
| `stages/` | One page per stage: GV, MI, MII, zygote, 2, 4, 8 cells, morula, blastocyst, after Day 7 | You need one stage |
| `phenomena/` | Oocyte, zygote, cleavage, morula, blastocyst and post-warm phenomena | You need one phenomenon |
| `scenarios/` | 13 development cases (normal IVF / ICSI, DC, RC, AC, CL, MNB, rapid, exclusion, extrusion, collapse, hatching, post-warm) | You follow one case over time |
| `background/` | IVF process, fertilisation, timing conventions, variation, international comparison, TL4 label proposal | You need context |

## Licence rule

Sources with class `restricted` (CC BY-NC) are only paraphrased and cited: never copy their tables or figures into a deliverable. Details in [sources-registry.md](sources-registry.md).

## Conflicts

Differences between the Embryo Explorer source documents and the app content. Both values are kept on the pages. Not resolved. IDs as in the source.

| ID | Page | Difference |
|---|---|---|
| OPEN-271 | timeline-indices (cc3) | cc3 = 13.1 h is labelled "difference of [INT-001] medians", but the medians give 13.0 h (t5 49.9 − t3 36.9). The document quotes 13.1 h from [INT-702] |
| OPEN-272 | timeline-events-d4-d7 (tHB, t5, t8, tM, tSB, tB, tEB) | [EU-741] population "biopsied blastocysts" on the pages, "euploid" in the document |
| OPEN-273 | scenarios/sc-normal-ivf | IVF delay against ICSI: "about 1 h" in one document section, "about 1–2 h" in another. The page uses +1 h for most key frames and Istanbul medians for tB / tM |
| OPEN-274 | scenarios/sc-normal-ivf | tPB2 4.5 / tPNa 9.3 hpi (ICSI + 1) against cIVF means PB2 2.5, PN 6.1 / 6.2 h after fertilisation: different zero points, not directly comparable (a note, not a contradiction) |
| OPEN-275 | stage pages (tB) | tB "~110" (diagram) against "108 hpi" (stage table): [INT-001] median 109.9 against Istanbul 2025 108. Both kept with their source |
| OPEN-276 | timeline-observations (D1·2TB, D1·PNf, D5) | Page values narrower than the document (26 hpi against 26 ± 1 ICSI / 28 ± 1 IVF; 53 % PNf share; tEB 34 %). Check completeness |
| OPEN-277 | phenomena/morula (exclusion, extrusion) | The page shows ⚠ needs-check; the document marks the definition and the [EU-314] figures ✔ (⚠ only on the old hypothesis wording) |
| OPEN-278 | look-alikes (polar bodies) | "From D0" against "present from D0 (PB2 from tPB2)" (wording) |
| OPEN-279 | cryo (warming) | The page shows ⚠ needs-check; the document marks the 1 M 1 min → 0.5 M 3 min warming scheme and trehalose kits ✔ [INT-504] |
| OPEN-280 | after-d7 (hatching) | The page maps hatching to CS3; the document lists CS3 = free blastocyst, CS4 = attached, and hatching on D5–D6. Possible stage mismatch |
| OPEN-281 | after-d7 (hCG) | Evidence ✔ on this block while the other implantation steps are ⚠ (consistency note, no value conflict) |
