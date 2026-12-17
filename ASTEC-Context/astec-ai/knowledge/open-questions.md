---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:astec-kb-conflicts#C-100-C-102, doc:P2510-R, doc:P2512-R, doc:AI-model-explain-VN_20260707]
---
# Open questions (astec-ai)

Questions that concern several pages of this scope, at behaviour level. Questions about one model or one report stay in the "Open points" of that page. Cross-scope questions are in the [shared open questions](../../shared/registers/open-questions.md) (version mapping FJS ↔ ASTEC: Q-SH-014; scope of Astec AI: Q-SH-001). An ID is never reused.

## Q-AAI-001: PN analysis window

- Status: open
- Question: is the AI01 window 0–20 h (old design) or 0–24 h?
- Known: [TIMEAXIS](external-docs/timeaxis.md) says 0–20 h, concentrated 15–19 h. The installed Engine settings use 0–20 h, the built-in default is 24 h. The model reports evaluate decision rules over 0–24 h, and ASTEC chose "Max 15–19 h" for deployment on 2025-08-10 ([Phase 2](timeline/2025-phase-2.md)).
- Who answers: AIIC
- Old KB conflicts list (C-100): with analysis version ≥ 2 the Engine code defaults the window to 0 / 24 h and the INI value 0 / 20 is overridden; verdict "code wins". The [engine settings](../../image-intelligence/knowledge/engine-settings.md) page reads it the other way: the installed ver700 file sets 0 / 20 and the 24 h default applies only when the key is missing. The two readings are not reconciled.
- Source: old KB conflicts C-100

## Q-AAI-002: Cleavage and cell-count window

- Status: open
- Question: should AI03, AI04 and AI05 look at all frames (old design) or only 0–88 h / 20–88 h as the Engine does?
- Known: the Engine analyses cleavage and cell count only inside its window ([engine settings](../../image-intelligence/knowledge/engine-settings.md)). F-RC v2.0 narrowed its own window from 0–68 h to 0–52 h ([AI04](models/ai04-reverse-cleavage.md)).
- Who answers: AIIC
- Old KB conflicts list (C-101): cleavage and cell count only in 20–88 h in the Engine code; verdict "code wins".
- Source: old KB conflicts C-101

## Q-AAI-003: Five models, three result files

- Status: open
- Question: how do the five models map to the Engine result files?
- Known: the reports name AI05 as the cell-count model that feeds AI03 and AI04. The Engine writes only `NN-ai01.json`, `NN-ai02.json` and `NN-ai03.json`, the last holding cell count, DC and RC together. The MicroPN 12–19 h, ≥ 12-frame rule and the DC / RC rules live in the Python pipeline, not in Engine settings ([interface](../../shared/knowledge/interfaces/image-intelligence-to-astec-ai.md)).
- Who answers: AIIC
- Old KB conflicts list (C-102): DC, RC and cell count all come from `ai03`; the AI02 concentration (11–19 h) and "continuous presence" rules are not C++ parameters (the Python pipeline is not delivered), so they cannot be compared. Status: "code wins; rules not compared", to decide. The AI05 → AI03 model-name mapping needs confirmation (old KB OP-019).
- Source: old KB conflicts C-102

## Q-AAI-004: Model versions running on TL3 / TL4

- Status: open
- Question: which model version of each AI runs in the delivered software now?
- Known: the integration table of 2025-11-17 planned AI01 v3.0 by 2025-11-20, while v4.0 was reported on 2025-12-29 ([Phase 2](timeline/2025-phase-2.md)). Later reports label versions "deployed on TL3/4" per table only. The model explanation deck of 2026-07 still says "Ver3.0" for the set in use ([model explanation](model-explanation.md)).
- Who answers: AIIC
- Source: P2510-R slide 89, P2512-R, EXP-S slide 2

## Q-AAI-005: Final figures where reports disagree

- Status: open
- Question: which date and figure is final where two reports give different values for the same version (for example AI01 v4.0: 87.79 % or 88.32 %; AI04 F-RC v4.0 results; F-DC / F-RC / AI05 version labels in the milestone report)?
- Known: each case is listed under "Conflicts" of the model pages, the timeline and [AI R&D process and milestones](../../shared/knowledge/domain/ai-rd-process-and-milestones.md). None is picked. The main cases:
  - AI01 v4.0: 2026/02/25, 87,79% (P3-R; AI01-R P3) · 2026/02/13, 88,32% on the revised test set (AI01-R P4) · deployed on TL3/4 2026/03/12 (P4-R) · 2025/12/29, 90,43% on the 250-TL set (P2512-R, another test set). Old KB OP-006, OP-053.
  - AI04 F-RC v3.1 on the 229-TL set: logic 95,36% (RC1 59 / RC2 70), pipeline 82,02% (P3-R) vs logic 87,86% (RC1 70 / RC2 59), pipeline 80,53% (P4-R); only the move of 11 embryos RC2 → RC1 is explained. Old KB OP-055.
  - Phase 4 labels: milestone report "F-DC v5.0", "F-RC v5.0" (80,53% → 85,29%), "AI05 v5.0" vs Phase 4 report F-DC v4.1, F-RC v4.0 (80,53% → 86,42%), AI05 v6.0 → v7.0.
- Who answers: AIIC
- Source: model pages, timeline

## Q-AAI-006: Labels waiting for ASTEC

- Status: open
- Question: when will ASTEC / ASD.LC confirm the labels that block the next steps?
- Known: as of 2026-12-03: PN 28 embryos; DC 6 Part 3 embryos and 34 Test 1 errors; RC 21 embryos and the RC1 / RC2 boundary; AI05 count labels (716 planned, 0 confirmed); bovine: PN marks of 34 embryos and segment correction of 61 embryos; AI06 / AI07 / AI09 masks and milestones on the label tool; 7 Q&A questions unanswered ([Phase 5](timeline/2026-phase-5.md), [roadmap](roadmap-ai06-ai12.md), [bovine](bovine-evaluation.md)).
- Who answers: ASTEC
- Source: P5-R2, TR-1203, BOV-1127
