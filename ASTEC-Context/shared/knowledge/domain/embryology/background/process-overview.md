---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Process overview: from stimulation to implantation (one page)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

The source document set describes human embryo development in IVF with time-lapse imaging, from ovarian stimulation to pregnancy. It was written for the TL4 project (embryo detection, TL4 test app). Its status is "draft of background knowledge, version 0.4 of 27/10/2026": some numbers were checked against sources, the rest are reference values that still need checking before use in design or reports.

The whole process in order:

1. **Before fertilization**: stimulation, trigger, oocyte retrieval 34–36 h later, giving MII oocytes and sperm. See [Before fertilisation](before-fertilisation.md).
2. **Fertilization**: conventional IVF or ICSI. This defines t0. See [Fertilisation: IVF and ICSI](fertilisation-ivf-icsi.md).
3. **Cleavage**: 2, then 4, then 8 cells.
4. **Morula**: compaction.
5. **Blastocyst**: tSB, tB, tEB, then hatching (tHB).
6. **Implantation to pregnancy**: attachment and invasion about D6–D10, embryonic weeks 2–8.

Median times for ICSI (hpi): PB2 at 3.5; fertilization check at 16–17 (2PN); 2 cells about 26; 4 cells about 38; 8 cells about 58; morula about 89; start of blastocyst about 99; full blastocyst about 110; expansion about 113–119. Biopsy, freezing or transfer happen on D5–D7. Most of these medians come from one cohort of euploid ICSI blastocysts ✔ [INT-001] (`doc:EE-docs/embryo-development/00-README#toan-canh`).

The most important thing to observe at each step, as the overview gives it:

- **Oocyte (D0)**: MII (PB1 may be visible) and morphology; only a giant oocyte (> 180 µm) should be excluded ✔ [EU-001].
- **Zygote (16–17 hpi ✔)**: 2 pronuclei plus PB2 = normal fertilization; write "PN not observed" instead of "0PN".
- **Cleavage (D2–D3, observation at 43/45 and 63/65 hpi)**: cell number on time, cell size even for the stage, fragments below 10% ✔, one nucleus per cell.
- **Abnormal kinetics (D1–D3)**: DC, rapid cleavage, RC, AC, CC and CL; these are found mainly by time-lapse.
- **Morula (D4, observation at 93/95 hpi)**: full compaction, or exclusion / extrusion.
- **Blastocyst (D5–D7, tB at 108 hpi)**: expansion 1–6, ICM A–D, TE A–D (Gardner grading, Istanbul 2025 Table 9) ✔ [EU-001].
- **After D7 (in vivo)**: implantation, β-hCG, gestational sac, heartbeat (`doc:EE-docs/embryo-development/00-README#toan-canh`).

The document says ICM grade D and TE grade D closure are marked 🔶 in version 0.3 (`doc:EE-docs/embryo-development/00-README#lich-su-sua`).

## Recognition features

Marking conventions that matter when reading any value (`doc:EE-docs/embryo-development/00-README#quy-uoc`):

- ✔ = checked against the source in the writing round (the links are in the source list of the document set).
- ⚠ = reference value from general knowledge; **must be checked** before use in a design or report.
- 🔶 = sources disagree (used in the document for conflicts, for example t5, t8, tSB, tB, tEB, tHB and the 2.1PN rate).
- **hpi** = hours post insemination, counted from fertilization: for ICSI from the injection, for IVF from the moment sperm are added.
- **D0 to D7** = culture days; D0 is the day of oocyte retrieval and fertilization.
- A source ID in square brackets (for example [EU-001]) follows the value it supports. Modified text carries a version tag in the document (v0.2 to v0.4), and no anchor was ever changed or removed.

Document set (the content of each file, as listed in the table of contents; only 01–03 were read for this page) (`doc:EE-docs/embryo-development/00-README#muc-luc`):

- 01 before fertilization: oocytes (GV/MI/MII), stimulation, sperm, gamete preparation.
- 02 fertilization: mechanism, conventional IVF, ICSI and variants, abnormal fertilization.
- 03 timing: observation times, morphokinetic nomenclature, annotation definitions.
- 04 feature catalogue by stage plus abnormal cleavage patterns (DC, RC, AC, CC, CL ...); 04b matrix of look-alike phenomena (anchors start with `pb-`, one per row).
- 05 after D7 (implantation, weeks 2–8, Carnegie stages, 14-day limit); 06 cryopreservation; 07 variation by patient and by laboratory; 08 international comparison (Japan, Europe, USA); 09 sources and licences; 10 glossary English, Vietnamese, Japanese.

Reading tips for TL4 staff, in the order the document gives them (`doc:EE-docs/embryo-development/00-README#goi-y-tl4`):

1. Read the timing document (03) and the feature catalogue (04) first; they are used directly for data labels and for the embryo detection model. In this KB: [Timeline of D0 to D3](../timeline-events-d0-d3.md), [Timeline of D4 to D7](../timeline-events-d4-d7.md), and the [index](../index.md) of phenomena.
2. Document 02 explains why t0 differs between IVF and ICSI, so times must be normalised when data are compared. See [Timing conventions](timing-conventions.md).
3. Document 06 is for post-thaw embryos, whose morphology differs from fresh ones. In this KB: [Cryopreservation](../cryo.md).
4. Document 08 gives the market and legal background in Japan, Europe and the USA.

## Figures (numbers)

- Oocyte retrieval 34–36 h after the trigger ⚠ (`doc:EE-docs/embryo-development/00-README#toan-canh`).
- Fertilization check 16–17 hpi ✔ (`doc:EE-docs/embryo-development/00-README#toan-canh`).
- Fragments below 10% as the usual cleavage threshold ✔ [EU-001]; giant oocyte above 180 µm ✔ [EU-001] (`doc:EE-docs/embryo-development/00-README#toan-canh`).
- Observation hours used in the overview: D2 43/45 and D3 63/65 hpi (ICSI / IVF), D4 93/95, tB 108 (`doc:EE-docs/embryo-development/00-README#toan-canh`).
- Median times of ICSI (hpi): see the Summary; all are from [INT-001] (`doc:EE-docs/embryo-development/00-README#toan-canh`).
- The overview diagram quotes tB as "about 110 hpi" while the stage table says "tB 108 hpi"; they come from different sources (cohort median ✔ [INT-001], observation time [EU-001]) (`doc:EE-docs/embryo-development/00-README#toan-canh`).

## Differentiate from

- Observation hours (static check), median event times (time-lapse) and the share of embryos at the expected stage are three different layers of numbers; do not mix them. See [Timing conventions](timing-conventions.md).
- The overview is not a clinical guideline; the document says it is a draft of background knowledge with unchecked values (`doc:EE-docs/embryo-development/00-README#quy-uoc`).

## Related scenarios

- [Normal development with ICSI](../scenarios/sc-normal-icsi.md)
- [Normal development with conventional IVF](../scenarios/sc-normal-ivf.md)

## Search keywords (VI / JA / EN)

- VI: toàn cảnh quá trình phát triển phôi; quy ước ✔ ⚠; hpi; D0–D7; mục lục tài liệu; gợi ý đọc cho nhóm TL4
- JA: 体外受精 · 顕微授精 · 媒精後時間 · タイムラプス · 胚培養士
- EN: process overview; embryo development timeline; marking conventions; hpi; D0 to D7; reading guide for TL4; ICSI median times
- IDs / labels: `00-README` · `toan-canh` · `quy-uoc` · `goi-y-tl4`

## Sources

- `doc:EE-docs/embryo-development/00-README` (anchors `quy-uoc`, `muc-luc`, `toan-canh`, `lich-su-sua`, `goi-y-tl4`)
- Source IDs used: `EU-001` (2025, consensus guideline, restricted) · `INT-001` (2024, observational, open)
