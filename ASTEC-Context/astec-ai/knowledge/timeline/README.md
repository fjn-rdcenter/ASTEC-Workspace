# Project timeline (astec-ai)

The AI project from the Phase 1 report (2025-03) to the Phase 5 report (2026-12): goals, data, versions, metrics, decisions and plans per period, as reported by the AIIC AI team to ASTEC. Model details are on the [model pages](../models/README.md); the phase overview with headline results is in [AI R&D process and milestones](../../../shared/knowledge/domain/ai-rd-process-and-milestones.md).

| File | Period | Read when |
|---|---|---|
| `2025-phase-1.md` | Phase 1 report (2025-03) and progress decks (2025-07): data received, first models, logic variants, Demo App, Life Whisperer source investigation | You need the origin of a model or a 2025 figure |
| `2025-phase-2.md` | Phase 2 (2025-03 → 2025-11) and the 2025-12 update: switch from the DNP pipeline to the FJS pipeline, Smooth modules, integration status | You need why the pipeline changed, or late-2025 figures |
| `2026-phase-3-4.md` | Phase 3 (2025-11 → 2026-03) and Phase 4 (2026-03 → 2026-06) | You need 2026 versions, data and decisions |
| `2026-phase-5.md` | Phase 5 (2026-06 → 2026-12): PN, MicroPN newrule, DC / RC on Part 3, AI05 | You need the latest results |

## Sources

| Short | Document | Date |
|---|---|---|
| FR-0325 | Phase 1 full report (93 slides) | 2025-03-14 |
| RA-0725 | AI report for the customer (30 slides) | 2025-07-21 |
| SM-0725 | AI R&D summary (22 slides, with notes) | 2025-07-17 |
| P2510-R | Phase 2 period report (93 slides) | 2025-10-27 (data to 2025-11-17) |
| P2511-R | Pipeline note (51 slides) | 2025-11-13 |
| P2512-R | Update report (64 slides) | 2025-12-30 |
| P3-R | Phase 3 period report (68 slides) | 2026-03-12 |
| P4-R | Phase 4 period report (87 slides) | 2026-06-30 |
| P5-R2 / P5-R | Phase 5 report AI01–AI05 (36 / 34 slides) | 2026-12-01 |

All are AIIC (FJS AI team) reports for ASTEC, listed in the [external documents register](../../../shared/registers/external-documents.md). A customer facility is masked as [CƠ SỞ] in the older reports.

## Open points

- AI01 unknown labels: "70 TL unknown" (SM-0725 - slide 4) vs "67 unidentified frames from the DNP's model" (slides 8–9) and "78 TL labelled Unknown" (slide 6); the relation is not stated in the text.
- FR-0325 slide 4 lists DC3 9 TL, slide 23 lists DC3 5 TL (unlabelled set) and 4 TL (ASTEC); totals Normal 399 / DC1 343 / DC2 87 do not equal the ASTEC + FJS rows (270 / 146 / 68, by addition). Not reconciled in the text.
- AI03 stage 1 completion is written "2025/11/06 → 2025/07/01" (SM-0725 - slide 5); looks like a typo, not corrected here.
- report dates: FR-0325 file name 20250312 vs slide 1 2025-03-14; RA-0725 file 20250721 vs results 2025/07/11; SM-0725 slide 1 2025/07/17.
- Fujinet-Model-v1 78,2% (2025/05/14) is a cell-count result; [ai05-cell-count](../models/ai05-cell-count.md) reports 82,25% (phase 1~2) and 85,72% (phase 3); whether v1 belongs to phase 1~2 is not stated.
- AI02 [IS-SEG] 89,26% (07/2025) is on the then test set; [ai02-micropn](../models/ai02-micropn.md) reports later [IS-SEG-DINO] versions on other sets; set equivalence not stated.
- RA-0725 slide 5 table header reads "FUNINET MODEL" (typo; slide 6 reads "FUJINET MODEL").
- Inference (medium): "Fujinet-Model-v2" in FR-0325 slide 73 is an empty row with only "Overall 78,2%", the same value as v1; not treated as a separate result.
- FR-0325 slide 56: the speaker-note Vietnamese pseudocode repeats the RC1 condition in the RC2 branch; formulas not copied.
- LW investigation matrix (SM-0725 - slide 17) is flattened in the text extract; the column assignment follows header order and should be checked against the original.
- ICM data tables show 0 labelled and plan dates 2025/05/08 → 06/20, while the work item runs 2025/09/01 → 12/05; whether the plan was shifted is not stated (P2510-R - slide 4, 83, 84).
- The A-RC row of the AI04 full-pipeline table (35 / 14 / 50 / 99 correct) prints the same percentages as the AI03 full-pipeline A-RC row (68,06 / 73,65 / 1,35 / 47.68%); counts and percentages do not match (P2510-R - slide 47, 63; P2512-R - slide 32, 48). Check the original.
- AI04 v1.0 full-pipeline Normal "60,66%" with 35 correct of 60 embryos does not match by division; check the original (P2510-R - slide 63).
- Slide 89 lists AI01 integration of v3.0 due 2025/11/20 while P2512-R reports v4.0 on 2025/12/29; which version runs on TL3/4 after 12/2025 is not stated.
- The cell-count "round 1 from 1 ~ 1,5%" improvement (P2512-R - slide 5) has no table or version number in the report.
- Inference (medium): the "FedAI mechanism" column of the LW table (P2510-R - slide 93) may mean a federated-learning run test; the report does not define it.
- Inference (high): "AI Team" and the masked assignees in P2512-R slide 16 are FJS-side staff; roles only are kept.
- Date typos as written in P2512-R ("2025/12/24 ~ 2025/12/02", "2025/12/23 ~ 2025/01/05"); confirm with FJS.
- AI01 Phase 3 data of 2300 + 1654 embryos (P2512-R - slide 7) is far above the 400 requested in the plan (P2511-R - slide 45); the relation is not stated.
- AI01 v4.0 — which date (2026/02/13, 2026/02/25, 2026/03/12) and which Overall (87,79% or 88,32%) is final. Ask the FJS AI team. Source P3-R - slide 14; P4-R - slides 8, 19.
- AI02 [IS-SEG-DINO] — date (2026/02/24, 2026/03/12, 2025/02/13) and which test set belongs to the deployed result. Source P3-R - slide 28; P4-R - slide 43.
- AI04 F-RC v3.1 / v4.0 — class sizes (RC1 59 / RC2 70 or reverse), the 95,36% vs 87,86% logic result of v3.1 after relabelling, RC2 v4.0 89,83% vs 91,52%. Source P4-R - slides 63, 71-74.
- Dates of F-DC v3.1, F-RC v3.1 / v4.0 and FJS-AI05 v6.0 are not given in P3-R; P4-R gives 2026/03/12 only as the deployment date of v3.1 (F-DC) and v6.0 (P4-R - slides 57, 84).
- Labelling tables in both reports write "Phase 3 (2025/01/08 → 2026/03/12)" (P3-R - slides 12, 26); the stage dates start in 2026/01. Inference (medium): "2025/01/08" is a typo for 2026/01/08.
- P4-R slide 54 field "DC - [CƠ SỞ] confirm: 128/100 (timelapses)" is unclear (128 confirmed vs 100 planned); see also P4-R slide 55 (128%).
- P4-R slide 18 PN training: total 3750 but the "used for training" row shows 9 (0PN) and 57 (MultiPN); batch-1 [ai01-pn](../models/ai01-pn.md) already flags 3750 vs 3773. Check with the FJS AI team.
- Images not in the text: timeline (P3-R slide 2); pipeline diagrams (P3-R slides 32, 45; P4-R slides 49, 61); feature map (P3-R slide 29); error examples (P4-R slides 22-27, 45, 69). See original, slides listed.
- `P5-R` / `P5-R2` s8: "MultiPN Max 15–19h tăng 12,50%" — 63.12 → 75.62 % is +12.50 points, not +12.50 %. Source kept.
- `P5-R` / `P5-R2` s8: row "ASTEC Max 19–21h" repeats every value of row "Max 0–24h" except Phase 4 overall (89.38 vs 89.13). To check with FUJINET.
- `P5-R` / `P5-R2` s10 writes 89.13 → 89.8 %; the s8 table gives 89.81 %.
- `P5-R` page numbers repeat (s10 / s11 both 8, s22 / s23 both 17) and tables after Bảng 7 are "Bảng __". `P5-R2` numbers the tables 8–21; its figure numbers jump Hình 3 → Hình 5 (s16 → s17).
- `P5-R` / `P5-R2` s2 dates Phase 5 2026/07 – 2026/11; the title slide gives 2026/06/30 → 2026/12/03.
- `P5-R` s20 / `P5-R2` s26 DC full pipeline v3.1 93.86 %: the mean of the 3 class values is 93.87 % (rounding).
- `P5-R` s26 / s29, `P5-R2` s32 "388*" Normal in Part 4: the asterisk has no note (`P5-R` s29 had "Mốc Normal cần xác nhận"; `P5-R2` s36 writes 388 without the asterisk).
- `P5-R2` s33: "trê Full pipeline" (letter missing) and "thấp hơn Logic khoảng 14%" = about 14 points (94.30 − 80.65 = 13.65).
- `P5-R2` s35 gives RC2 wrong 7 / 22, s34 gives 5 / 22 RC2 read as RC1 (the other 2 are not named).
