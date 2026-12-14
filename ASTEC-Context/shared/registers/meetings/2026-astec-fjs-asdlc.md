---
owner: quan-nm2
updated: 2026-12-10
---
# ASTEC, FJS and ASD.LC meetings 2026 (M1–M8)

From the FJS note-taker's summaries of eight meetings (`VN_ASTEC-FJS-*_meeting-summaries_2026.txt`), written from partly misrecognised transcripts and hand notes.

- **Most items are directions or proposals, not decisions or commitments.** Every item keeps that status unless it says "decided".
- The competitor section is marked by ASTEC as **not public**.
- No class A data: only data categories are named.
- Meeting list and dates: [README.md](README.md). Open points: [open-questions.md](../open-questions.md) (Q-SH-010 to Q-SH-026).

## 1. AI items, priority and strategy

- AI projects run AI01 to AI13, but the full list to cover is **41 items** (M1).
- The 41 items are sorted by nature: quantitative (objective values, counts, time points) are developed first; qualitative (depends on the embryologist's judgement) need criteria first; mixed items are decided one by one (M1).
- ASTEC prefers clearly quantitative indices, especially developmental event timing. Items marked "T" relate to time points. Timing results may be shared between AIs (M1).
- Important does not mean "implement now" (missing evidence or criteria). AI07 may be more important than first rated (M1).
- Subjective criteria (for example the Gardner grade) differ between clinics. Tuning too early to one clinic risks retraining, so ASTEC may postpone subjective tuning (M1).
- Idea: a **Parent Model** (base model managed by ASTEC) and **Child Models** (per clinic). Architecture and which indices are shared are not decided (M1).
- The AI product has two goals: embryo evaluation, and scientific research (collect, statistics, export). Possible Viewer impact: Excel export, statistics, cross-AI data, hospital records. Direction only (M1).
- ASTEC wants FJS to assess how far the current models can still improve: AI05 (cell count), PN, MicroPN, DC, RC. If more data or a new architecture no longer clearly helps AI05, report it and move resources to new functions (M2, M3).
- Accuracy factors listed by ASTEC: image quality, label quality, data volume (including hard and rare cases), logic and architecture, pipeline (per frame versus sequence). For each model FJS must state where the limit is, what to change and the expected gain (M3).
- MicroPN, DC and RC may be differentiators: EmbryoScope has no matching functions (M3). FJS found little on MicroPN and RC in the Vitrolife / EmbryoScope references checked. Fragmentation appears in ASD.LC data (M4).

## 2. Model results and versions

- DC on a new data set ≈ 98 %, judged good and fairly stable (M2).
- RC1 clearly improved. RC2 not yet at target. Plan: adjust rules and decision logic, review labels, add hard cases, re-evaluate on new data (M2).
- New AI integration build: about 2 weeks of test and 2 weeks of integration, about 1 month. Delivery date to be sent via Slack (M2).
- Sequence pipeline: AI01 moved from per-frame to continuous-sequence processing. Accuracy **more than +10 %** and lower memory reported. FJS proposes the same for AI02 onward (M3, M4).
- Version 4 = added data, relabelling and retraining for AI01 to AI04, expected usable at the end of April or early May. ASTEC and ASD.LC agreed to stop deep testing of version 3 and focus on version 4 (M7).
- **AI PN Version 4**, evaluated by ASD.LC on about 1,300 embryos against the embryologists: recall-type index 0PN ≈ 91.7 %, 1PN ≈ 90 %, 2PN ≈ 94 %, 3PN ≈ 68 %. Better than NEXT AI in all PN groups. Precision for 2PN ≈ 99 %, for 1PN 55.4 % (example). ASD.LC: equal to or better than NEXT (M6).
- Group mapping in that evaluation: embryologists count up to 5PN, 6PN or more = MultiPN. AI "3PN" may count as correct for 3PN to MultiPN. **Check the exact mapping in the Excel before official use** (M6).
- Another clinic (name omitted) uses the new Chronos Viewer, but its AI part still reads NEXT AI results. Version 4 is not in production there. That clinic runs a standalone commercial system, not connected to ASTEC or FJS. Real-time verification is not done (M6).
- Release of 13/08: AI03–AI05 updates (DC/RC, cell count). End-of-August update mainly AI01 and AI02. ASD.LC prefers fewer, grouped updates (M4, M5).
- Version names differ between FJS and ASTEC / ASD.LC, because the original DNP AI counts as version 1. A mapping table is needed (M5).
- DC/RC "done this week" meant only the new AI model, not integration, test or release packaging. The integrated software was expected around Obon (M6).
- MicroPN data is still short. Uploaded to the labelling tool (M5).

## 3. MicroPN and image quality

- The MicroPN model favours sensitivity, so some false detections occur. The balance is still open. Option: show a "suspected MicroPN" warning instead of a firm result (M6).
- Improve MicroPN on Chronos first, then see whether it helps iBIS. Start from cases the embryologists can judge for sure. For normal PN counting iBIS is still usable (M6).
- Relative image quality given by ASTEC (subjective, **not a benchmark**): microscope 10, TL4 Chronos ≈ 9, EmbryoScope ≈ 8, TL3 iBIS ≈ 4–5 (M2). The same scale ×10 in M3: 100 / ≈ 90 / 80–85 / 40–50. Hand notes give "4" for TL3.
- Most training data comes from TL3, whose low quality may cap learning. Plan: run the current models on TL4 images (PN/MultiPN, MicroPN, cell count, DC/RC) and compare with TL3. Stable → keep the model. Unstable → fine-tune or retrain on TL4 (M2, M3).
- TL3 stays on sale as a lower-price line. TL4 is the flagship, "good image + good AI". TL3 AI and software must still improve to justify paid upgrades (M3).

## 4. Score direction

- KIDScore: the embryologist marks events manually (semi-automatic), linked to outcome. ASTEC: not a high priority (M2, M3).
- iDAScore: AI analyses the full time-lapse automatically, linked to outcome. Fits ASTEC's automation direction better. ASTEC wants to study a similar mechanism and its integration into the AI model, Engine, Image Intelligence and Viewer (M2). There is no need to copy either score: the goal is to understand the data use, the pros and cons, and ASTEC's own strengths (M3).
- ASTEC's target: link the separate AIs into one **explainable** composite score, each event and AI traceable, with event–outcome correlation. A possible differentiator against a single video score (M3, M6).
- Two directions (M6): (1) a statistical score from the existing AI outputs and patient / clinical data, sooner; (2) a new AI scoring the whole time-lapse, needing more data and time. ASTEC prefers (1) first. The data-based stage is provisionally called "Second Step".
- FJS proposal after checking ASD.LC data: do not weight every feature independently (correlated features, double counting). Group the features (about 20 features → about 5 groups), score per group, then a final score. Under consideration, not a design (M4).
- Important time points: fertilisation, PN fade, first and second cleavage, durations between events (M6).
- The clinic environment (culture media, temperature, operations) may change the meaning of image features. Study clinic factors and correction parameters in the score (M3).
- Patents: methods on image selection, time points and durations, event combinations and time-lapse scoring may be protected. Stanford / Auxogyn patents and a Vitrolife dispute were mentioned. ASTEC will investigate and consider its own IP. **Any patent statement needs a legal check before official use** (M6).

## 5. New AI candidates

- Next-stage items: ICM, TE, ICM and TE grades, cells in the blastocyst, an AutoFocus / focus-position model, a composite score (M2). Blastocyst models are new AIs, not a version-up of AI01–AI06 (M3).
- ICM priority is relatively high for ASD.LC. The final priority is not fixed: to balance with the current AIs and to ask Fukunaga (M3, M4).
- Also under review: developmental stage recognition, morphology and size, Gardner grading (M4). Fragmentation (ASD.LC Day 3 data uses a fragmentation ratio or rank): separate AI or score feature, not decided (M4).
- Compaction: when building a new base model, check whether it can later detect compaction, or whether a separate AI is needed (M3).
- ICM/TE grading timing depends on the blastocyst stage, freezing time and embryo speed. The criteria, day and stage are to be confirmed (M4).
- Ideas for own features: oocyte before and after fertilisation, PN shape and size, blastomere size, evenness and roundness, nuclei per cleavage stage and in the blastocyst, Chronos-specific features, animal-embryo knowledge (M6).

## 6. Effort, resources, roadmap

- New AI scope estimate ≈ **136 man-months** (planning stage). A new model has taken about half a year. Implementation into the software comes on top (M3, M4).
- About **48 man-months** of it relate to converting the AIs to sequence processing. To be confirmed (M4).
- The whole scope including integration, interface, verification, test and ASD.LC confirmation could become a two-year project (M4).
- ASTEC asked FJS for: people to keep, maximum people to add, a schedule with current and added resources, and the impact on TL4 work in parallel. Adding people does not speed up linearly (domain learning, data and labelling bottleneck) (M3).
- Options to compare in the overall schedule: improve AI01–AI06, convert AI02–AI05 to the continuous pipeline, prioritise Chronos (TL4) data, start ICM/TE/blastocyst, add resources, change priorities. One-year and two-year goals (M3, M4).
- Roadmap target: a large conference in the US or Europe at the end of September or early October. The roadmap must be clear by **the end of September**, with a 6 to 12 month horizon and items marked done, in progress or later (M2). Items finished in time are shown at ASRM. FJS starts the agreed items by the end of August (M6).
- Roadmap content: current models, ICM / TE / automatic score, TL4 data tests, Image Intelligence Viewer and Engine, UI/UX, Cloud/AWS, annotation and review, remote access, bovine and mouse, TL5 research (M2).
- Effort per function in hours (for example 5, 10, 20 h) before scheduling, to see what fits, what needs people and what needs an extra contract or phase (M2).
- A competitor is expected to launch a new product next year (autumn). ASTEC wants to speed up and accepts failed trials. Not all 41 items are needed at once (M1, M2).

## 7. Data from ASD.LC and annotation

- ASD.LC historical data: iBIS images (later Chronos) and Excel with patient and embryo data: age, pregnancy outcome, Gardner grade, ICM/TE, clinical information, child sex, birth weight, other outcomes. About 10 years, possibly more than 10,000 records. Images and Excel can be linked by ID. A sample was sent to FJS on 10/08 (M3). **Real records are class A: 🚫 STOP in AI tools. Only ASTEC-anonymised identifiers are exempt** ([ai-policy.md](../../rules/ai-policy.md)).
- FJS was asked to check the image–Excel mapping, the use for training and statistics, the cleaning needs, and existing versus missing labels. Reuse existing data before asking ASD.LC for more annotation (M3). Transfer by network upload or hand-carry (M3).
- Historical data lacks full annotation of developmental events and time points. Proposal: accumulate it through the software's annotation function (M4).
- FJS wants non-transferred embryos too, not only the selected ones, to avoid selection bias. ASD.LC to consider (M4).
- ASD.LC proposes linking more items: TE, PGT-A result, Gardner classification, pregnancy, birth, assisted hatching, embryo biopsy (M6). ES Plus / EmbryoViewer lets users choose which annotation items to show (M6).
- Rules for using clinic images and data in AI (masking, permission, patient consent, clinic approval) are **not decided**. To be discussed with Fukunaga / ASD.LC in December (M1).

## 8. AI feedback and polygon rules

- Keep the AI-generated polygons (display can be toggled) to compare AI and feedback (M5).
- Proposal: copy a polygon at the first frame, paste it at the last frame, and apply it to all frames in between (M5).
- Polygons are shown about 20 % larger than the real outline. Do not fix offsets caused only by this. After the enlargement is removed, fix and feed back only if still off (M5).
- Open for FJS (M6): delete wrong AI polygons or only draw correct ones; re-annotate all wrong frames or only start, transition and representative frames; keep frames without errors; required precision and Correct / Incorrect criteria. ASD.LC view: a polygon on the right PN is acceptable for display. Fix the outline only when it affects PN versus vesicle or model accuracy.

## 9. Viewer, Image Intelligence and TL4 application

- Target: bring Image Intelligence towards EmbryoViewer-level functions while keeping the familiar structure, to win customers at device replacement (M2, M6).
- Requests (M6): EMR integration; colour by embryo state or handling; simpler report editing; an **In Culture** checkbox on All Patients; the patient, dish and chamber list refresh (about 15 min) shorter without overloading the NAS, plus a manual reload; a layout for users reading both iBIS and Chronos data; **annotation per user** (per login, show or hide others, no editing of others, log deleted automatic annotations, history); a drag-and-drop report form per facility (idea only); input lag on repeated clicks (block repeats, loading state); automatic update check; barcode support.
- Use a second window or monitor for annotation and extended data. Chronos was designed for two screens (M6).
- Image Intelligence as a data platform: link fertilisation method, annotation and AI results, Gardner, assisted hatching, biopsy, PGT-A (euploid, aneuploid, mosaic), transfer, pregnancy, miscarriage, birth and follow-up. API to EMR and traceability systems. A full platform for facilities without one (M6).
- TL4 application feedback (M7): harder to read at a glance than TL3/iBIS (no emphasis, layout); keep the old timeline feel; AutoSearch and AutoFocus only slightly improved and may need a proper redo; dish registration: patient name default full-width katakana, patient ID default half-width alphanumeric, user may change; **pause, resume and dish handling** is the most criticised flow, and clearer separate buttons are under consideration.
- Cloud/AWS today is mainly upload. Wanted: remote viewing (doctor travelling), annotation and label review on the cloud, sync back to model development. Security: encryption, roles, per-clinic access, patient data, audit log, storage location. Data is encrypted today, so remote access needs a redesign (M2).
- Two ASTEC documents (M2): an English Voice of Customer from the London conference (wishes and concepts, not requirements) and a Japanese PPT by Inoue illustrating about 10 % of it (mainly UI). Clear items → FJS may design directly. Vague items → confirm with Miyamoto / Inoue, never turn them into requirements by inference. Small Viewer changes → update the existing design documents. New or large functions → their own requirements, basic and detailed design.
- AI logic explanation documents in two levels: technical (input, image processing, detection, polygon, tracking, pipeline, aggregation, output) and simple for sales and users (what the AI looks for, why, when it may be wrong, what to check). Pipeline reports show before and after, remaining issues and limits, not only overall accuracy (M8).

## 10. Organisation and collaboration

- ASTEC splits the work into two streams (M2): **new development** (Miyamoto, Inoue, FJS AIIC and the development team: new AI, roadmap, UI/UX, cloud, score, new requirements, estimates and contracts) and **operation and maintenance** (Furuta, an FJS member and onsite staff: current release, bug investigation, field issues, maintenance, support). Roadmap documents go to Miyamoto first.
- The AI research structure at ASTEC is changing (Director, Medical Advisor, more researchers and doctors besides Fukunaga). Names and titles to be checked against official documents (M1).
- ASTEC asks Khối 3 and AIIC to share AI-usage know-how (prompts, rules, context, tools) monthly. Khối 3's feedback on the report function: about 60–70 % of the points discussed for improvement (M1).
- Context for AI should add design and user documents, machine specifications and configuration, past bugs, change history and reasons, and domain knowledge from ASTEC, Fukunaga and ASD.LC, built jointly with ASTEC (Furuta, Inoue) (M1).
- AI tools (M1): some limits are set on purpose (especially computer-use features); check admin rights and gateway versus organisation settings; start strict, then loosen with control; keep Claude Desktop updated. Premium for about 20 % of members, Enterprise mentioned. Multi-tool and multi-AI review and GPU were discussed: **options only, not decisions and not allowed by this page**. Sending class B data to other AI tools is governed by [ai-policy.md](../../rules/ai-policy.md), P8.
- Possible future work for Khối 3 after TL4: operation support (automatic log and error collection, remote investigation, a direct incident path to FJS instead of clinic → ASTEC → FJS). Proposal only (M1).
- Ahead: a December meeting with Fukunaga and experts (03/12) on AI criteria, the 41-item priority, data needs, image data protection, clinic differences. FJS prepares questions beforehand (M1). ASTEC meeting with Kyushu University experts on 26/08 about bovine embryos (M3).

## 11. Animal embryos

- Purpose: can the human model be used or tuned, or does each species need its own model (M2, M3).
- Mouse: closer to human data, smaller, several embryos in one area. The current AIs generally work. Tested on Chronos images. Needs more validation (M3, M4).
- Bovine: darker images, oil and contrast differences. AI01/AI02 struggle (some unusable), AI03–AI05 give results, the detector finds the embryo in some cases. Trying Chronos-captured bovine data was proposed. Expansion paused until feedback after the 26/08 Kyushu meeting (M3, M4).
- Separate research (M1): bovine imaging with lighting combinations on CCM iBIS (two center lights plus peripheral lights). The best condition varies, so iBIS might capture one sample under several lighting combinations. ASTEC to send an annotated PowerPoint and raw images.

## 12. Competitor (ASTEC internal, not public)

- Main competitor EmbryoScope (Vitrolife ecosystem): a new product likely next year; image quality roughly unchanged; smaller device and PC; the main change is in software (merging scattered applications, better UI/UX) (M2).
- EmbryoScope strengths: device and image quality, market share, many papers. Reported weaknesses: AI logic not public, scattered software, slower maintenance. ASTEC: strong support, TL4 image close to a microscope (M2).
- Time-lapse devices are replaced about every 10 years. Many EmbryoScope systems are near replacement: TL4 launch + clear software roadmap + support (M2).
- Miyamoto and Inoue gather information on the EmbryoScope software within about a month. FJS may support with papers and feature, score and input analysis, compared with Image Intelligence: understand, not copy (M2, M3).

## 13. TL5 (concept only)

- Stage-dependent culture environment (CO2, O2, gas control, pH, other conditions) instead of fixed values. Temperature appears only in hand notes (M2).
- Camera and image-sensor upgrade, possibly depth or 3D-like images. No specifications. TL5 software after TL4 stabilises: programmed environment control, new camera, new culture-mode UI, AI and cloud link, human, bovine and mouse (M2).

## 14. Hardware and product items

- Embryo Pot add-on tab (identification, Dish In/Out, RFID): options A, B, C. ASTEC leans to **A** (less front cover, keeps the octagon grip). ASD.LC needs a 3D-printed prototype. Risks: finger contact, tab bending, pot tilt and oil spill, weak single-point fixing, Dish In/Out obstruction. Long-range RFID might make the tab unnecessary (M8). Transcript errors on file names, dates, RFID terms and tab shapes: confirm with drawings or mail.
- An image-check PC showed a recurring fault (also the summer before). Image checking was delayed about a month. ASTEC replaces it (M8). Customer PC SSD failure, data recovery, an older Image Intelligence issue still under investigation (M7).
- ASTEC / ASD.LC visit to FJS planned to discuss AI logic, pipeline, polygons, per-model criteria and data results (M8).
- Example for "scientific basis": osmotic pressure at most 300 up to Day 7: why 300, effect if exceeded, how Chronos and the dish limit it, evidence (example only, M6).

## Misheard transcript terms

| Heard | Means |
|---|---|
| テンション | Annotation / アノテーション |
| クロノス, 黒松 | CCM Chronos (TL4) |
| ネクスト | NEXT (previous AI) |
| アイビス | CCM iBIS (TL3) |
| 培養用紙, 栽培用紙, 販売用紙 | 胚培養士 (embryologist) |
| TN, TM, HPN | PN |
| マイク | MicroPN |
| tgta, pdta | PGT-A |
| キッズスコア, アジャスコア | KIDScore, iDAScore |
| エントリーをストップ | EmbryoScope |
| リトルライフ, レトロライフ | Vitrolife |
| "a Fukuoka" (M3) | Fukunaga |

## Conflicts kept

1. **Version numbering**: FJS counts versions its own way, ASTEC / ASD.LC count the original DNP AI as version 1. "Version 4" in M6 and M7 may not be the FJS model version. Neither side is picked.
2. **TL3 image quality**: "4" (hand notes), "4–5" and "40–50" (summaries). All kept.
3. **M2 versus the preparation notes of 2026-07-17**: the notes are the view before the meeting, M2 the outcome. Compare before use.
4. **Release scope**: "done this week" for DC/RC meant the model only (M6), while other text speaks of a 13/08 release with DC/RC (M5). Both kept.
5. **Multi-AI tool ideas versus policy**: M1 discusses multi-tool review as options; the AI policy (P8) and the "Codex not used" decision restrict other AI tools. Not allowed by this page.
