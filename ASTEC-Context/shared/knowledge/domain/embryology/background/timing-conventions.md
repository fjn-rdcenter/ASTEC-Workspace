---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Timing conventions: observation hours, time-lapse nomenclature and time normalisation

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

Hours in embryology are used in two ways, and the source document keeps them apart:

1. **Static observation hours**: the times at which a laboratory looks at the embryo without time-lapse and expects a stage (D2, D3, D4 ...). They come from the Istanbul consensus (2011 and 2025).
2. **Time-lapse milestones** (t2, t3 ... tHB): the time at which an event is first seen completed in the images. They are medians of cohorts.

A third number sits beside them: the **share of embryos that are at the expected stage** at an observation time. At D2 and D3 only about one half to two thirds are ✔ [EU-001].

Rule for every milestone: the mark is the **first frame that shows the event completed**. Definitions follow the ESHRE 2020 time-lapse good-practice recommendations, Table II ✔ [EU-007], adapted from a 2014 nomenclature [EU-006] whose original text was not read ⚠.

All times are in hpi from t0 (injection for ICSI; insemination for IVF). Because the true t0 of conventional IVF is not known, IVF and ICSI are compared with **tPNf as time 0** ✔ [INT-004][INT-007].

Meaning for TL4: labels should be written as operating rules, the focal plane used for each decision should be stored, and both definitions should be kept when they differ (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#tl4`).

Page-by-page values are in [Timeline D0 to D3](../timeline-events-d0-d3.md), [Timeline D4 to D7](../timeline-events-d4-d7.md), [Static observation times](../timeline-observations.md), [Derived intervals](../timeline-indices.md) and the [Quick reference](../quick-reference.md).

## Recognition features

**How observation hours relate to time-lapse milestones** (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#gio-quan-sat`):

- Source of the 2025 hours: Istanbul 2025 Table 1, 140,872 2PN zygotes from fresh oocytes (registry named in the source, 2013–2022) ✔ [EU-001]. The earlier version used a secondary source [EU-009].
- Compared with 2011, the 2025 hours moved: fertilization check from 17 ± 1 to 16–17 hpi; PN disappearance from 23 ± 1 to 25 (ICSI) and 26 (IVF) hpi; early cleavage from 26 ± 1 (ICSI) and 28 ± 1 (IVF) to 31 and 32 hpi; D2 from 44 ± 1 to 43 and 45 hpi; D3 from 68 ± 1 to 63 and 65 hpi; D4 from 92 ± 2 to 93 and 95 hpi; D5 from 116 ± 2 to two landmarks, tB at 108 hpi and tEB at 111 (ICSI) and 112 (IVF) hpi.
- Observation hour and median event time are different even for the same event: for example D2 is 43/45 hpi but the median t4 is 38/39 hpi; D3 is 63/65 hpi but the median t8 is 57/58 hpi. Earlier versions mixed them up and were corrected ✔ [EU-001].
- Table 1 has no D6 and D7 data; the old estimates of about 140 and 164 hpi are ⚠. A D7 blastocyst can still be used ✔ [EU-001].
- For blastocysts that led to a live birth, cavitation was seen at 98.4 (D4), 112.4 (D5), 131.6 (D6) and 151.2 (D7) hpi [author omitted, 2023], quoted in [EU-001] section 6 ✔.
- IVF times are later than ICSI by about 1–2 h ✔ [EU-001] (another section of the document says about 1 h).

**The cohort behind the time-lapse medians** (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#danh-phap`):

- Values are the median with the range P3–P97 of [INT-001, 2024] Table 2: 340 euploid blastocysts transferred singly, 100% ICSI, EmbryoScope, one image every 20 minutes ✔.
- The P3–P97 range is the "normal range" for **euploid ICSI** embryos only, not for all embryos.
- Version 0.2 of the document took the P75 column by mistake for t5, t8, tSB and tB. The medians are t5 49.9, t8 58.7, tSB 99.0 and tB 109.9 hpi; the P75 values (51.6, 61.2, 102.7, 113.9) must not be quoted as medians ✔ [INT-001].
- Where other cohorts differ, the document shows them side by side and marks 🔶: t5 (49.9, 50.4 [EU-741], 51.8 [INT-005]); t8 (58.7, 57/58 [EU-001], 61.9 [EU-741]); tSB (99.0, 103.4 [EU-741]); tB (about 108–110).

**Derived indices** (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#chi-so`):

- Two notation systems exist 🔶: the cc/s system (from [EU-006], in the ploidy-variable table [INT-702]) and the ESHRE 2020 system (cc2a, cc2b, cc3a–d, ECC1–3) ✔ [EU-007].
- "About" values in the app are differences of medians of [INT-001], **not** medians of differences ⚠. Table 2 of [INT-001] gives percentiles only for single milestones (tPB2 to tHB), with no cc2, s2 or s3 column, so these indices are not raised to ✔; the app shows them with ⚠ "derived".
- A directly reported median of cc2 exists only in a 2010 study (11.1 ± 2.2 h), quoted second-hand ⚠ [US-006, 2010].
- Details: [Derived intervals](../timeline-indices.md).

**Annotation milestones t5 to t8** are hard to count because cells overlap; several focal planes are needed. In the document, t6 and t7 are separate rows with their own anchors; the old combined anchor `t6-t7` was kept on the t6 row (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#t6-t7`).

**Time normalisation** (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#chuan-hoa`):

- Because t0 of IVF is not exact, use **tPNf as time 0** when IVF and ICSI are compared. After normalisation the cleavage phase no longer differs; only tSB − t2 still differs (faster in IVF) ✔ [INT-004][INT-007].
- The image interval of the device (usually 5–20 minutes; [INT-001] 20 minutes; CCM-CHRONOS 15 minutes) limits the precision of every milestone and must be reported with the values.
- Post-thaw embryos: times are **not counted from t0** but from thawing; ESHRE 2020 has tRE and tCRE for re-expansion ✔ [EU-007].

**Annotation consequences for TL4** (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#tl4`):

- Write each label as an operating rule, for example "t2 = first frame with a complete cleavage furrow in the best focal plane".
- Hardest milestones for automation: t5–t8 (overlapping cells), tSC and tM (boundaries fade slowly), and tB versus tEB (the ESHRE and [EU-006] definitions differ 🔶).
- Store the **focal plane** used for the decision (related to the focus-stacking task).
- Store both `definition_ESHRE2020` and `definition_Ciray2014` when the two versions differ.

## Figures (numbers)

- Data set of the observation hours: 140,872 zygotes (2013–2022) ✔ [EU-001].
- Data set of the medians: 340 euploid blastocysts, one image every 20 minutes ✔ [INT-001].
- Images intervals: 5–20 minutes in general; 20 minutes in [INT-001]; 15 minutes for CCM-CHRONOS.
- P75 values wrongly used in version 0.2: t5 51.6; t8 61.2; tSB 102.7; tB 113.9 hpi.
- Share of embryos at the expected stage: see the page of each observation time in [Static observation times](../timeline-observations.md).

## Differentiate from

- **Observation hour versus event median**: not the same number (see above).
- **ESHRE versus the 2014 nomenclature**: tB (last frame before the zona starts to thin versus "zona thinning"), tEB (first frame of zona thinning versus zona thinned to about one half), tHB (blastocyst completely outside the zona; one manufacturer blog uses the first sign of emergence), cc3 (cc3a–d from t4 versus t5 − t3) 🔶 [EU-007][EU-006].
- **Static check versus time-lapse**: a static check can miss early- or late-appearing pronuclei.
- **Fresh versus post-thaw** time bases: see [Cryopreservation](../cryo.md).

## Related scenarios

- [Normal development with ICSI](../scenarios/sc-normal-icsi.md)
- [Normal development with conventional IVF](../scenarios/sc-normal-ivf.md)

## Search keywords (VI / JA / EN)

- VI: giờ quan sát chuẩn; mốc time-lapse; danh pháp morphokinetic; trung vị P3–P97; chuẩn hóa thời gian; tPNf làm mốc 0; khoảng chụp; chỉ số dẫn xuất; cc2 s2 s3; định nghĩa annotation; mặt phẳng tiêu cự
- JA: タイムラプス · 発生動態 · 媒精後時間 · 前核出現 · 前核消失 · 桑実胚 · 胚盤胞形成開始 · 完全胚盤胞 · 拡張胚盤胞 · 孵化開始 · 完全孵化 · 細胞周期1 · 細胞周期2 · 細胞周期3 · 胚周期3
- EN: observation times; time-lapse nomenclature; morphokinetics; hpi; median and percentile range; time normalisation; tPNf as time 0; frame interval; derived indices; annotation definition; ESHRE 2020; Istanbul consensus
- IDs / labels: `03-moc-thoi-gian-D0-D6` · `gio-quan-sat` · `danh-phap` · `chi-so` · `chuan-hoa` · `tl4` · `t6-t7`

## Sources

- `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6` (anchors `gio-quan-sat`, `danh-phap`, `t6-t7`, `chi-so`, `chuan-hoa`, `tl4`)
- Source IDs used: `EU-001` (2025, consensus guideline, restricted) · `EU-007` (2020, consensus guideline, restricted) · `EU-006` (2014) · `EU-009` · `INT-001` (2024, observational, open) · `EU-741` (2016, observational, private) · `INT-005` · `INT-702` · `INT-004` · `INT-007` · `US-006` · `EU-701` · `INT-701`
