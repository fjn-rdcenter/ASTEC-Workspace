---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-conflicts#C-94-C-98, doc:astec-kb-image-intelligence-notes, doc:astec-kb-viewer-engine-interface, doc:astec-kb-engine-ai-models]
---
# Open questions (image-intelligence)

Questions inside this scope, at behaviour level. Cross-scope questions are in [shared open questions](../../shared/registers/open-questions.md) (component ownership: Q-SH-001; TL4 contract: Q-SH-005). An ID is never reused.

## Q-IMG-001: Revision proposal of 2026-01-14 versus the Viewer

- Status: open
- Question: which of the proposed items 1② (settable report frame times), 1③ (embryo-state mark), 3 (loading screen at database initialisation) and 4 (PostgreSQL performance) were implemented?
- Known: 1① is implemented; the fixed times 19 / 45 / 107 / 123 h exist; item 2 appears in release 1.0.50. See [revision-20260114.md](external-docs/revision-20260114.md).
- Who answers: to decide
- Source: old KB conflicts C-94

## Q-IMG-002: Unused or renamed Engine settings

- Status: open
- Question: should the settings file keys that the Engine does not read (or reads under another name) be removed or used?
- Known: no effect today, the default values are the same. See [engine-settings.md](engine-settings.md).
- Who answers: to decide
- Source: old KB conflicts C-95

## Q-IMG-003: Viewer and Engine deployment

- Status: open
- Question: must the Viewer and the Engine run on the same PC, and must the operator keep their two incubator lists identical by hand?
- Known: re-analysis and LifeWhisperer requests and the Engine start from the Viewer work only on the same PC. Result files alone would work over a shared folder. Nothing synchronizes the two lists.
- Who answers: AIIC
- Source: old KB conflicts C-97

## Q-IMG-004: GPU settings file without a reader

- Status: open
- Question: who reads the GPU settings file (temperature, normal, high load) that the Viewer's GPU tab writes?
- Known: no reader in the Viewer or the Engine. Probably the Python side (inference).
- Who answers: AIIC
- Source: old KB conflicts C-97

## Q-IMG-005: Collection of the feedback files

- Status: open
- Question: how are the `NN-fb.json` feedback files collected after Transfer uploads them (ESHRE feedback)?
- Known: not in the Viewer, Engine or Transfer software.
- Who answers: to decide
- Source: old KB conflicts C-97

## Q-IMG-006: Released Engine version and model files

- Status: open
- Question: is Engine 1.0.80 (or 1.0.82) released? Which ICM and State model files (main or "provisional final") are released, and why do they differ?
- Known: only ASTEC can answer the model question.
- Who answers: ASTEC
- Source: old KB conflicts C-98

## Q-IMG-007: Missing LifeWhisperer oocyte module

- Status: open
- Question: does the Engine stop when the LifeWhisperer oocyte module is missing?
- Known: the code path suggests it. Not run.
- Who answers: to decide
- Source: old KB notes 2026-11-12

## Q-IMG-008: Second image channel in the Viewer

- Status: open
- Question: for each slice the Viewer also looks for an image with the same name in the result folder. Is it the PN overlay (`06_00.jpg` for TL4) that the Engine writes there?
- Known: inference, not confirmed end to end.
- Who answers: to decide
- Source: old KB Viewer–Engine interface

## Q-IMG-009: Astec Oocyte Intelligence and the LifeWhisperer web app

- Status: open
- Question: where do these applications belong in the project (scope)?
- Known: classification pending (PL-BrSE, 2026-11-18). Facts in [release-history.md](release-history.md).
- Who answers: PL-BrSE
- Source: old KB app development reports

## Q-IMG-010: Releases 1.0.51 to 1.0.79

- Status: open
- Question: what changed between the last reported release (1.0.50) and the delivered 1.0.80?
- Known: not in the reports. The version history belongs to the code repositories.
- Who answers: to decide
- Source: old KB app development reports
