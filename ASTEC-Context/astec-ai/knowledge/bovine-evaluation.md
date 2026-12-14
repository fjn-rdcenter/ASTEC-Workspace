---
type: explanation
owner: AIIC
updated: 2026-12-10
sources: [doc:BOV-1127]
---
# AI evaluation on bovine embryos

Source: BOV-1127, "Báo cáo đánh giá AI trên phôi bò" (AIIC, AI01 PN and AI05 cell count, updated 2026-11-27; 28 slides, s26 hidden; "sN" = slide N). Text only. The images of this report are approved for AI use ([ai-policy.md](../../shared/rules/ai-policy.md), POLICY-2) but none is copied; embryo codes and an internal link are not copied. Human-embryo models: [AI01](models/ai01-pn.md), [AI05](models/ai05-cell-count.md). Originals: [external documents register](../../shared/registers/external-documents.md).
## 1. Overview (s3–s4)

- Milestones (s3): 1 first evaluation of AI01 → AI05 on mouse and bovine embryos, TL3 and TL4 · 2 brightness tests by ASTEC / a university to see PN · 3 ASTEC feedback, FJS plan for the light source · 4 Kyushu University fixed the best imaging condition, FJS confirmed it · 5 (now) expert PN confirmation, labelling with ASTEC · 6 (future) AI05 improvement round 1: fine-tune on public bovine data, results on 61 embryos sent (11/2026).
- State (s4, table 1): **AI01** (PN per embryo image) — predictions on the 3 brightness conditions sent to doctors; the light set "2 centre + 3 surrounding lamps" tested in this round: 2PN found right in 5 / 6 cases, positions still off; a stable light set is fixed. **AI05** (cells per image; input of AI03 / AI04) — fine-tune round 1 on public bovine data, trial on 61 ASTEC embryos, correct count 47 % → 90 % (1–4 cells), more stable at 1–3 cells; waiting for experts to correct the segments of the 61 embryos.

## 2. AI01 — PN detection on bovine embryos (s5–s15)

- Main limit (s6): bovine embryos are lipid-rich, so PN are hidden on TL3 and TL4, even for experts. Kyushu University found a lighting (2 centre + 3 surrounding lamps) that lets the human eye see PN; FUJINET tested each lighting and this one gave the model its best confidence so far.
- Goal (s7): choose a lighting where doctors see PN well and the model reacts steadily, to collect labelled data. AI01 is trained on human embryos only, never on bovine data; it was tried on images that doctors shot with each lamp group.
- FJS reading of the results (s8): with the new lighting the PN count is right on 5 / 6 images; the PN positions miss the positions the doctor gave. Shot 2: 1 PN at the right place; shots 4 and 6: low confidence but attention close to the doctor's PN (lipid covers much of the embryo); shots 1, 3, 5: clearly off. AI01 is a sequence (timelapse) model, so FJS expects better positions with time-series images.
- Per shot (s9–s14, GT / original / prediction images not copied): s9 right 2PN, wrong position · s10 right position of one PN · s11 right 2PN, wrong position · s12 right 2PN, near the expert area · s13 wrong PN count · s14 right 2PN, near the expert area.
- Next (s15): (1) ASTEC / experts provide zygote-stage timelapse data shot with the Kyushu lighting (TL3), because AI01 needs a sequence and only single frames exist — waiting for ASTEC; (2) FJS infers with that lighting, doctors label, then fine-tune on bovine data — not started; goal: AI01 accurate and stable on TL3 / TL4.

## 3. AI05 — cell count on bovine embryos (s16–s25)

- State (s17): the current (human) model over-counts on bovine embryos: 33 / 38 TL3 embryos (86.8 %) and 13 / 23 TL4 embryos (56.5 %); 4+ cells not yet acceptable on either machine. Example TL3 curve: the true count rises step by step, the old model jumps up and down and over-counts.
- Round 1 (Loop 1) idea (s18): first test on public bovine data (HuggingFace) at easy stages, before using expert time. Fine-tune AI05 from the human model with 151 public bovine frames (1–4 cells); measure on a public test set (136 frames, 1–4 cells); compare cell-count curves on ASTEC data; run the new model on 61 ASTEC embryos and put the result on the label tool so experts only correct.
- Steps (s19): 1 data — 344 public bovine videos split into frames, 191 training + 154 test frames labelled ✓ · 2 fine-tune from the human model V4.0 (23/09/2025) with 151 bovine frames ✓ · 3 evaluation on 136 public test frames: correct count 47 % → 90 % ✓ · 4 run on ASTEC: 61 embryos (38 TL3, 23 TL4), curves compared, segments on the label tool ✓ · 5 expert check and correction of 3,360 frames → data for round 2 — waiting for ASTEC. Public data have one image plane only, so only 1–4 cells are measured; 4+ cells (overlap) need ASTEC data with depth (11 slices).

| Data (s20) | Embryos / videos | Frames | Labelled | Note |
|---|---|---|---|---|
| Public (HuggingFace, 344 IVF / SCNT videos, 1 plane) — pilot (from Train) | 24 | 191 | – | full-process trial |
| Public — Train | 176 | 1,404 | 191 (151 Train + 40 Val) | fine-tune |
| Public — Val | 46 | 366 | 0 | |
| Public — Test | 46 | 367 | 154 | evaluation (136 frames of 1–4 cells) |
| ASTEC iBIS-TL3 (Day 0–7) | 38 | 1,920 | waiting for experts | same 38 embryos as AI01 (3 lighting conditions) |
| ASTEC CHRONOS-TL4 (Day 0–8) | 23 | 1,440 | waiting for experts | |
| ASTEC total | 61 | 3,360 | | frames proposed for review / correction |

- Results on the public test set (s21; 136 frames of 1–4 cells = 58 + 31 + 33 + 14): count accuracy 47.06 % → 90.44 %; count macro recall 43.63 % → 86.55 %; segmentation mean IoU 81.90 % → 87.20 %. Class 4 cells still low (35.71 % → 64.29 %, s24): one image plane, no overlapping cells.
- Results on ASTEC data (s22–s23, curves and images not copied): iBIS-TL3 mostly stable at 1–3 cells; CHRONOS-TL4 improves less (the old model was already good there); 4+ cells not stable.
- Evaluation (s24): fine-tuning works (47 → 90 % with only 151 public frames); clearly more stable at 1–3 cells on ASTEC data, especially iBIS-TL3; not for operation yet (4+ cells wrong, no measured figure on ASTEC data). Experts must check and correct the 61 embryos to train round 2 and measure on real data.
- Next (s25): (1) ASTEC / experts — per embryo right / over / under / wrong position, correct cell regions, 4+ cells and over-counted frames first (3,360 frames) — waiting for ASTEC; (2) FJS — round 2 fine-tune with TL3 / TL4 labels with depth (11 slices), target 1 to 6+ cells — not started; (3) FJS + experts — measure on a separate ASTEC test set, experts confirm before use — not started.

## 4. Answers to ASTEC's questions as of 2026/11/27 (s26, hidden slide)

| Question | AI01 PN | AI05 cell count |
|---|---|---|
| Usable on bovine embryos now? | No: lipid hides PN; only a weak signal at suspected PN areas | No: the old model over-counts on 33 / 38 TL3 and 13 / 23 TL4 embryos |
| Needs changes? | Yes: fix the imaging (light source) first, then add expert PN labels and retrain | Yes, started: round 1 clearly better at 1–4 cells; round 2 with TL3 / TL4 labels for 4+ cells |
| (B) How much data? | Estimated after the 38-embryo confirmation and the imaging decision; data shared for AI01 → AI05 | Reference: 151 public frames already helped 1–4 cells; round-2 volume estimated after correcting 61 embryos (3,360 frames) |
| (C) Nucleus roundness | AI measures + user draws a polygon when the AI is unsure; not applicable to bovine embryos yet | – |

## 5. Requests to ASTEC / experts (s27)

1. Finish PN confirmation / marking for the remaining 34 embryos and send the finished list in batches (AI01; Excel sheets "AI01 - Hướng dẫn đánh PN", "AI01 - Theo dõi xác nhận").
2. Say which light-source configuration to use for the next shooting (suggestion: Condition 2) (AI01; sheet "AI01 - Nhận định FJS").
3. Review predictions and correct segments on the label tool for the 61 embryos, 4+ cells and over-counted frames first (AI05; sheets "AI05 - Hướng dẫn chỉnh segment", "AI05 - Danh sách phôi").
4. Agree how results are sent and the completion dates (sheet "Kế hoạch & Next step").
- Expert confirmation is the condition for measuring accuracy, answering question (B) and starting the next round for AI01 and AI05.

## Open points

- s20: row Val shows 0 labelled frames, while row Train shows "191 (151 Train + 40 Val)". Source kept.
- s26 (hidden): two questions carry the same letter "A." ("Usable now?" and "Needs changes?"). Source kept.
- Table / figure numbers jump: Bảng 1, 2, 3, then 7–10; Hình 2, then 6–8.
- s15 title: the original source wrote "3."; the corrected edition writes "2.".
- s27 says 34 embryos remain for PN confirmation; s20 / s26 speak of 38 embryos for AI01. The number already confirmed is not stated.
