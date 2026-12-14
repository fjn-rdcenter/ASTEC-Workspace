---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-ai-data-structure-anonymized#slides-01-31, user:quan-nm2@2026-12-07]
---
# Clinic sample data: structure and integrated AI

Analysis of a 32-slide Japanese deck (analysis dated 2026-08-06) attached to ASTEC's mail of 2026-08-10. The PL-BrSE supplied an **anonymised** Markdown version on 2026-12-07 in place of the original deck. In it, names are replaced (医療施設A = ASD.LC, メーカーX = ASTEC, TL-ALPHA = NEXT, TL-BETA = Chronos; full list in the alias map at the end). Case IDs, case dates and dish folder names in the source are **fake values**, so this page records structure only, no case values. Related customer requests: MR-20260810-02 and -03 ([customer requests, August 2026](../../registers/customer-requests/2026-08.md)).

📌 Real clinic data of this kind (patient ID, birth date, outcomes) is class A: 🚫 STOP in AI tools ([ai-policy.md](../../rules/ai-policy.md)).
## 1. Purpose and conclusion

- The deck checks with real received samples whether DP01 ("case data intake pipeline", the critical path of the development request) can be built. It answers "which AI can this data build?" (slide 01).
- Verification method (slide 01): all columns (up to 133) and all rows of the 7 received Excel files (10 sheets) were read; the NAS folder structure and frame counts of 6 dishes (177,540 images) were checked against the viewer export Excel; the join-key hypotheses were confirmed by looking at the images (chapter 4).
- One-line conclusion (slide 31): the clinic's data can be joined to the images fully automatically without asking the clinic to edit anything, so DP01 can be built. The one remaining issue is the **range** of the data, not its kind: all embryos of the same cycle are needed, not only the transferred one. With that, AI11 (development curve) and AI12 (maker score) can start; the October conference demo depends on it.

## 2. Received data (slide 04)

Sample: 3 cases, all ICSI · M2 · 2PN · all-embryo freeze · Day5 blastocyst · PGT-A euploid · frozen-thawed transfer · live birth. Only success cases, so this sample cannot teach "good vs bad embryo"; it is meant for structure checks.

| Group | Item | Unit | Size | Content |
|---|---|---|---|---|
| Case Excel | 受精結果 (fertilisation result) | 1 embryo / row | 40 columns | oocyte retrieval, insemination (ICSI), D1 pronucleus check |
| | 採卵胚観察 (embryo observation) | 1 embryo / row | 133 columns | daily observation D1–D7 (growth, uniformity, rank, ICM, TE, grade) |
| | PGT | 1 embryo / row | 77 columns | freeze, thaw, biopsy, PGT-A result (euploidy, external society grade) |
| | T-ET | 1 transfer / row | 66 columns | thaw transfer, pregnancy test, GS / FHB, fetus count |
| | 出産 (birth) | 1 pregnancy / row | 64 columns | birth date, gestational weeks, birth weight, sex, congenital anomaly |
| Viewer export | TL-ALPHA viewer Excel (3) | 1 well / row | 52 columns | old format: PN detection, Grade detection, score prediction, t2–tHdB |
| | TL-BETA viewer Excel (2) | 1 well / row | 61 columns | new format: adds insemination time, SCORE-SVC score columns, microPN, RC1 / RC2 |
| Images | 6 dish folders | 1 dish | 177,540 images / 65 GB | raw images, multi-Z 11 slices, whole period |
| Note | join note from the clinic | — | 2 lines | joins among the case Excel files only; nothing on the image join |

The 2nd header row of the case Excel files keeps the internal column names of the clinic's management system (for example `oprsvno`), so the data arrives unedited; only the patient name is blanked (slide 02).

## 3. Clinical data: five tables in one chain (slides 07–09)

| Key | Internal name | Joins | Note |
|---|---|---|---|
| 胚No (embryo no.) | `embrno` | 受精結果 → 採卵胚観察 → PGT → T-ET (as 移植胚No1) | primary key, one per oocyte, across the whole period |
| 妊娠No (pregnancy no.) | `pregno` | T-ET → 出産 | one per transfer |
| 移植No (transfer no.) | `ebtrno` | T-ET → 出産 | cross-check of 妊娠No |
| 胚観察No (observation no.) | `obsrno` | 受精結果 ⇔ 採卵胚観察 | same observation record |
| 治療システムNo (treatment cycle no.) | `oprsvno` | cycle id in every table | different numbers at retrieval and at thaw — do not mix them up |
| 凍結No (freeze no.) | `frezno` | 採卵胚観察 (D5 freeze no.) ⇔ PGT | frozen embryo; paired with the thaw no. |

- 患者ID (`custid`) and birth date are in all 5 tables and serve as a check.
- The clinic's own join note matches the values in all 3 cases (measured).
- Input side (slide 08): 受精結果 has identifiers, background (age, IVF / Clomid, insurance flag, time-lapse flag), insemination (dates, embryo number, oocyte state, ICSI / c-IVF, sperm, operator, **insemination time**, spindle), culture (**medium and incubator after insemination**) and D1 (PN, PB, PCC, D1 result culture / discard). 採卵胚観察 adds D1–D7 observations in long format: D1 medium, incubator, **WOWNo**, operator; D2–D4 growth, uniformity, flag, rank, grade, freeze no., action after; D5–D7 also ICM / TE (morning and afternoon); summary columns 胚利用 (embryo use, e.g. VT5), grade at transfer / freeze, real culture days, retrieval count.
- Output side (slide 09): PGT (freeze, thaw, biopsy grades, **biopsy cell count**, diagnosis method, copy-number result, **euploidy**, **external society grade A–D**, karyotype, lab); T-ET (history, transfer, **pregnancy test**, **GS**, **FHB**, final fetus count, links 移植胚No1 / 2, 妊娠No); 出産 (outcome, **live-birth flag**, birth date, **gestational weeks**, delivery mode, sex, Apgar, **birth weight**, **congenital anomaly**, survival < 7 / < 28 days).
- Valuable asset (slide 09): each embryo has three independent Gardner grades (at freeze, after thaw, at biopsy), so the variation between embryologists and time points can be measured (label-reliability check of chapter 8 of the development request).

## 4. Image data (slides 12–14)

### 4.1 Viewer export Excel (slide 12)

Two header rows (block name, item name); one row = one well (one embryo). Blocks:
1. Dish Information: PtID (= patient ID), Name (blank), Dish (= shooting start timestamp = folder name), Dish No, **Device**, **Chamber**, Well ID (A1–C2), **Insemi time** (TL-BETA only), Start / Last / Elapse time, Frames.
2. Automatic annotation (AI01–05): PN detection / PN input (0, 1, 2, 3, PN to check), Grade detection / input (Good / Fair / Poor), DC detection, DC hidden, score prediction (A–D), Treatment.
3. Sequence Annotation: 0PN / 1PN / 2PN / ≥3PN, microPN (TL-BETA only), UB, DC1 / DC2, MN, RC → RC1 / RC2 (TL-BETA), Clps.
4. Frame Annotation (hpi): tPB2, tPNa, tPNf, t2–t8, t≥9 → t9 / t10 / t11 / t12 (TL-BETA), tSC, tM, tSB, tB, tEB, tHB (old format also tHdB), Deg, Length, Area.

| Item | TL-ALPHA (NEXT) viewer (52 col.) | TL-BETA (Chronos) viewer (61 col.) | Meaning for AI |
|---|---|---|---|
| Insemination time | none | Insemi time | base of the hpi axis; required for MVS reference bands |
| SCORE-SVC | none | Viability / Genetics / Total / Oocytes (empty in the sample) | keeps the existing score in the same table |
| microPN | none | yes | differentiating item of the maker |
| Reverse cleavage | RC (1 col.) | RC1 / RC2 | finer AI04 output |
| Cell-count steps | t≥9 (1 col.) | t9 / t10 / t11 / t12 | later cleavage times separately |

Training data should use the TL-BETA viewer format. In the sample, tSC and later (tM / tSB / tB …) are empty in every well: blastocyst-stage automatic annotation is not implemented.

### 4.2 NAS folder structure (slide 13)

`<dish = shooting start timestamp>/DISH<chamber>/<elapsed time D-HH-MM-SS, first digit = day>/<00001.jpg …>`

- Level 1 equals the Dish column; level 2 the Chamber column; the number of level-3 folders equals Frames.
- File index = (well number − 1) × 11 + Z slice; images per frame = wells × 11, true for all 6 dishes; frame counts match Frames in every case.

### 4.3 One patient = two dishes (slide 14)

| Dish | Period | Wells | Case Excel column | Annotation present |
|---|---|---|---|---|
| Insemination dish (Day0) | about 18 h, 70–80 frames | = mature oocytes | 媒精後インキュ | PN detection only (t2 etc. mostly empty or wrong) |
| Culture dish (D1 onward) | about 5–6 days, 470–570 frames | = embryos moved to culture | D1インキュ | t2–t5, Grade detection, score prediction |

Well numbers restart in the culture dish, so the image well ID alone does not give the clinical embryo number; a second key (WOWNo) is needed.

## 5. Joining images and case data (slides 16–19)

Only patient ID is common to both sides, and one patient has up to 12 embryos. Option C (decide from existing case-Excel columns only) works; manual matching (A) and image-trajectory matching (B) are rejected (slide 16).

| # | Case-Excel column | Meaning | Gives |
|---|---|---|---|
| 1 | 媒精後インキュ (e.g. "<device> 11-4") | device no. – chamber no. | insemination dish |
| 2 | D1インキュ | device no. – chamber no. | culture dish |
| 3 | 胚番号 `embrid` | serial well number of the insemination dish (A1=1 … A5=5, B1=6 … C2=12) | well in the Day0 dish |
| 4 | WOWNo | serial well number of the culture dish (same order) | well in the culture dish |

- Device-name variants exist on the image side (an update history may follow the name) → normalise with a regex on the device number. Different chambers of one device exist → never join on the device number alone (slide 17).
- Side effect: knowing device and chamber per embryo links each embryo to the culture-environment log (temperature, CO2, O2, door opening) with no extra data collection (slide 17).
- Check on 3 cases × 2 dishes: PN values, freeze date and "day the well becomes empty" in the images all agree (slide 18). Still n = 3; the numbering when one retrieval needs two or more insemination dishes is not verified. Three yes / no questions for the clinic (slide 18).

**DP01 join algorithm** (slide 19):
1. Join the case Excel files: 受精結果 / 採卵胚観察 / PGT on 胚No; T-ET on 移植胚No1 and 出産 on 妊娠No (outer joins) → one row per embryo.
2. Identify the dishes: split the incubator columns into device + chamber; pick the dish whose shooting start date equals the insemination date / D1 observation date → Dish values (folder names).
3. Identify the wells: insemination dish well = 胚番号; culture dish well = WOWNo → Well ID.
4. Index the images: scan `Dish/DISH{chamber}/{elapsed time}/`; file index = (well − 1) × 11 + Z slice → all frames and Z slices of the embryo.
5. Self-check: frame count = Frames; day the well becomes empty = freeze / discard date; PN agreement between image detection and case Excel → mismatches go to a human review queue.

Steps 1–4 are deterministic (no machine learning).

## 6. Integrated analysis table (slide 20)

One row per embryo with: identifiers (`patient_id`, `embryo_no`, `embrid`, `cycle_id`, `dish_fert` / `dish_culture`, `well_fert` / `well_culture`); background (age, birth date, IVF / Clomid, insurance, retrieval / transfer counts, history, sperm, ICSI, medium, incubator); image-derived inputs (image paths, time points tPB2 … tHB, PN, microPN, DC1 / DC2, RC1 / RC2, MN, Clps, UB, Deg / Length / Area, score prediction, Grade detection); embryologist grades (D1–D7, at freeze / after thaw / at biopsy, culture days, embryo use); outcomes (blastocyst reached, frozen, PGT-A, transfer, pregnancy, GS, FHB, live birth, gestational weeks, birth weight, anomaly).

| Target | Population | Label | In this sample | AI |
|---|---|---|---|---|
| Blastocyst reached (Day5/6) | all fertilised embryos | includes observed true negatives (ideal) | needs rows for all embryos | AI12 pre-training / early score |
| Good blastocyst (3BB or better …) | all fertilised embryos | threshold set per clinic | same | AI09 / AI10 evaluation |
| Euploidy (PGT-A) | biopsied embryos | objective, binary | available | new theme (§ 8) |
| Pregnancy (GS / FHB) | transferred embryos only | selection bias; censoring needed | available | AI12 maker score |
| Live birth | transferred embryos only | same; most valuable, rarest | available | AI12 / AI11 reference band |

## 7. AI themes and priority (slides 22–24)

| ID | Theme | Feasible with this data | Missing | Priority |
|---|---|---|---|---|
| DP01 | case data intake pipeline | yes | nothing (keys fixed) | start now |
| AI11 | development-curve score (MVS) | format yes | rows for all embryos of the cycle; blastocyst-stage time points (empty now) | highest |
| AI12 | maker score = アステックスコア (late fusion) | format yes | rows for all embryos (transferred only → selection bias) | high |
| AI06 | embryo structure segmentation | images only | mask annotations for some hundred embryos | highest |
| AI07 | development stage classification | yes | none (daily grades are the teacher) | high |
| AI08 | morphometry (µm, expansion speed, collapse) | images only | µm-per-pixel calibration from device specs | high |
| AI09 | ICM / TE grading | yes | none (three time points of grades) | medium |
| AI13 | time-series version of AI01–05 | yes | DC / RC annotations (only PN now) | highest |

- AI06, AI08, AI13 need images only and can start now; AI11 and AI12 need case data with outcomes (critical path). August plan: run both groups in parallel.
- AI11 plan (slide 23): needs time points, insemination time (TL-BETA) as hpi base, outcomes, clinic / medium / device info; missing: all embryos of the cycle and blastocyst-stage time points (wait for AI07 or use daily grades for now). Phases: 1 reference band (median and 2.5–97.5 percentile per event from live-birth embryos) → 2 deviation score (0–10 from Z-scores) → 3 rescue (no penalty if the trajectory returns into the band after DC / RC / collapse) → 4 re-estimate per clinic. Reference: Bayram 2024 (340 cycles, single site). Wording: never "judges aneuploidy"; only "shows whether development went ideally".
- Two-stage score (slide 24): stage 1 predicts blastocyst for all fertilised embryos (arrested embryos are true negatives; Day3 AUC 0.80–0.87 in the literature); stage 2 predicts pregnancy / live birth for transferred embryos only (non-transferred = censored, not negative), output = estimate + confidence interval narrowing over time; one model that accepts missing values with sequential update, not one model per day; never compare Day3 and Day5 AUC directly.

## 8. Themes only this data allows (slide 25)

- A — time-lapse images × PGT-A euploidy (objective label; research / conference use only; never "judges aneuploidy").
- B — proof of the rescue logic (DC / RC / collapse vs live birth; literature is split).
- C — culture-environment log × outcome (device + chamber per embryo; the maker owns the logs).

## 9. Do-nots (slide 26)

| Area | Do not | Do instead |
|---|---|---|
| Statistics | train non-transferred embryos as "not pregnant" | pregnancy model on transferred embryos only; all embryos for blastocyst prediction |
| Statistics | report AUC without the population | always receive accuracy with the evaluation population (AUC 0.62 vs 0.87 by population) |
| Statistics | draw accuracy / correlation from n = 3 | use the sample for structure and spec only |
| Statistics | fine-tune the model body on 50–100 cases | recalibrate outputs and re-estimate reference bands per clinic |
| Regulatory | claim "judges aneuploidy" / "raises pregnancy rate" | "shows whether development went ideally"; "reduces variation, saves time, keeps evidence" (internal view, not legal advice) |
| Personal data | bring patient names / birth dates into the training environment | replace with an in-clinic ID at intake; convert birth date to age and discard it |

## 10. Gaps and requests to the clinic (slides 28–31)

- Gaps #1 (no rows for all embryos of the cycle) and #2 (blastocyst-stage time points empty) decide whether the AI11 demo is possible (slide 28; the gap table itself is not in the anonymised source).
- Request A (most important): extract **all embryos of the same retrieval cycle** one row per embryo (unfertilised, arrested, discarded, frozen not transferred); first 20–30 cycles (about 150–300 embryos), later all cases.
- Request B (yes / no): WOWNo = serial well number of the culture dish; 胚番号 = well order of the insemination dish; WOWNo rule with two or more insemination dishes; incubator column = device no. – chamber no.
- Request C: full item list and explanations; values of 胚利用 / culture days / action after observation / D1 result; symbol system of growth, uniformity, flag, rank; master lists.
- Request D: images of the added cycles (both dishes, about 10–25 GB per cycle), hand-over method to agree, no renaming at the clinic; viewer export in TL-BETA format (61 columns).
- Schedule (slide 30): early Aug 2026 key spec to the contractor, AI06 / AI13 start, requests A–D to the clinic → late Aug intake program for the 3 cases with self-check, AI08 calibration, receive request A → Sep bulk intake of 20–30 cycles, AI06 first model, AI07 start, AI11 band → Oct conference demo of AI06 and AI11 → Nov 2026 – early 2027 multi-site, AI09, AI10, AI12, external validation, papers.
- Decision points (slide 31): automate the join (DP01 steps 1–5); change extraction to all embryos; four yes / no key checks; unify on the TL-BETA format; how to fill blastocyst time points; accuracy always with population; start image-only themes first; PGT-A themes as research use after regulatory / legal check.

## Open points

- The source is anonymised. The names are mapped back in the alias map (PL-BrSE, 2026-12-07). The clinic appears only as ASD.LC.
- Join-key rules are a strong hypothesis from 3 cases, to be confirmed by the clinic (request B).
- Whether requests A–D were sent or answered is not recorded here. See the later customer requests and the [meetings register](../../registers/meetings/2026-astec-fjs-asdlc.md).

## Alias map — anonymised source

The PL-BrSE allowed on 2026-12-07 these words of the anonymised Markdown to be linked to the original names, so that a search by the original name finds this page. The source file stays anonymised.

| Original name | In the anonymised Markdown |
|---|---|
| NEXT | TL-ALPHA |
| Chronos / CHRONOS | TL-BETA |
| Astec Embryo AI | 胚タイムラプス AI |
| アステック (ASTEC) | メーカーX |
| アステックスコア (ASTEC score) | メーカーXスコア |
| Astec Image Transfer | メーカーX画像転送ツール |
| AIIC | VIEWER-DB |
| LifeWhisperer | SCORE-SVC |
| LWスコア (LifeWhisperer score) | SCORE-SVCスコア |
| ASD.LC | 医療施設A |
| an IVF clinic (generic, not a name) | 医療施設B |
