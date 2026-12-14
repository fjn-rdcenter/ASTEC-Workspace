---
owner: quan-nm2
updated: 2026-12-10
---
# Open questions (shared)

Questions and conflicts that concern more than one scope or the whole project, at behaviour level. Questions inside one scope belong to that scope's `knowledge/open-questions.md`. A closed question stays with status "closed". An ID is never reused.

Each entry: status, the question, what is known, who must answer ("to decide" = no one is named), and where it came from.

## Q-SH-001: Owners of the Image Intelligence components and scope of Astec AI

- Status: open
- Question: who owns the Image Intelligence components other than the Viewer (Engine, Transfer, EMR API, installer, feedback)? What exactly is in the Astec AI scope?
- Known: Viewer = Khối 3. AI models = AIIC. The rest is "to confirm" in the old KB.
- Who answers: PL-BrSE
- Source: [project-overview.md](../knowledge/project-overview.md)

## Q-SH-002: Owners of TL4 firmware, side programs and installer

- Status: open
- Question: who owns the culture-board firmware and hardware, the watchdog and overlay-monitor programs, and the TL4 installer?
- Known: the only statement is "Khối 3: other devices, logs, settings". The old board documents come from Pulstec for ASTEC.
- Who answers: to decide
- Source: [project-overview.md](../knowledge/project-overview.md)

## Q-SH-003: Final decider on a conflict across parts

- Status: open
- Question: who decides when two parts (scopes or teams) disagree and the owners cannot settle it?
- Known: the old KB says "not set".
- Who answers: PL-BrSE
- Source: [project-overview.md](../knowledge/project-overview.md)

## Q-SH-004: TL4 software version in delivery

- Status: open
- Question: which TL4 source is the delivered one now?
- Known: the old KB's version table names the delivery of 2026-11-14 (base of the Phase 3 test at ASD.LC). Its page header names a source received on 2026-12-01 as the reference since 2026-12-02. Both are recorded in [system-overview.md](../knowledge/system-overview.md).
- Who answers: Khối 3 / AIIC
- Source: old KB system overview

## Q-SH-005: TL4 → Image Intelligence contract

- Status: open
- Question: the open questions of the TL4 → Image Intelligence interface (focus stacking off, AI validation settings, image size, the `Error/<well>` folders, incubator lists kept by hand).
- Known: listed in [tl4-to-image-intelligence.md](../knowledge/interfaces/tl4-to-image-intelligence.md), section "Open questions".
- Who answers: AIIC / Khối 3 / ASTEC
- Source: old KB conflicts C-49, C-96, C-97

## Q-SH-006: AI policy open points

- Status: open
- Question: medical-institution information and ASD.LC staff names; conditions for class C; result of the 2026-11-17 joint rule v1; delivery of ASTEC's patient-ID detection hook.
- Known: listed in [ai-policy.md](../rules/ai-policy.md), sections "Open points" and "Customer approval".
- Who answers: PL-BrSE / ASTEC
- Source: AI policy

## Q-SH-007: ASTEC development procedure versus the FJS workflow

- Status: open
- Question: must FJS deliverables follow the quality records of ASTEC's procedure AP15-04-R04 (forms QF269 to QF284, QF275 detailed design)?
- Known: the FJS team works with cards and tickets. Map to the QF forms only when a deliverable for ASTEC asks for it.
- Who answers: to decide
- Source: old KB conflicts C-89

## Q-SH-008: AI10 and the clinical action rule

- Status: open (decided internally, waiting for ASTEC)
- Question: is AI10 an AI suggestion (Transfer / Freeze / Discard) or a label that records the user's decision?
- Known: ASTEC's request of 2026-07-29 forbids "select / recommend embryo" on screens, reports and API fields. The PL-BrSE chose on 2026-12-07 to treat it as a label recording the user's decision (VW03). Inference, medium confidence, until ASTEC confirms.
- Who answers: ASTEC
- Source: [customer-requests](customer-requests/README.md), MR-20260818-60, MR-20260731-63, -64

## Q-SH-009: Item count on slide 42 of the technical report deck

- Status: open
- Question: the interpreter's JP edition (slide 42) writes 「未対応・12項目」, while the Vietnamese source and the AI translation give 13 (16 + 13 = 29). Which is right?
- Who answers: to decide
- Source: interpreter's JP edition of the 2026-12-03 technical report deck

## Q-SH-010: Multi-AI tool ideas versus the AI policy

- Status: open
- Question: M1 discussed multi-tool or multi-AI review (another AI reviewing, GPU) as options. These conflict with P8 and the decision not to use Codex.
- Known: not allowed until decided. Do not treat as allowed.
- Who answers: PL-BrSE
- Source: [meetings](meetings/2026-astec-fjs-asdlc.md), M1

## Q-SH-011: "IDA Score" in the M2 transcript

- Status: open
- Question: does "IDA Score" mean iDAScore (EmbryoScope / Vitrolife)?
- Known: the note-taker's inference (medium), not stated by ASTEC.
- Who answers: to decide
- Source: M2

## Q-SH-012: "TPE", "T-cell", "ICL" in the M2 transcript

- Status: open
- Question: do these mean ICM / TE?
- Known: most likely (note-taker's inference, medium). No basis for a model named "TPE".
- Who answers: to decide
- Source: M2

## Q-SH-013: Exact dates of M1, M5, M6, M7 and M8

- Status: open
- Question: the exact dates are not recorded. Approximate mid-range dates are in use.
- Known: M7 is probably the ASD.LC meeting of 2026-03-18 (DOC-2), see [meetings](meetings/README.md).
- Who answers: to decide
- Source: meeting summaries

## Q-SH-014: Version mapping FJS ↔ ASTEC / ASD.LC

- Status: open
- Question: a table mapping FJS model versions to ASTEC / ASD.LC version names (the DNP AI counts as version 1 for ASTEC) does not exist yet.
- Who answers: AIIC / ASTEC
- Source: M5

## Q-SH-015: Group mapping in the AI PN version 4 evaluation

- Status: open
- Question: how did ASD.LC map AI "3PN" against 3PN, 4PN, 5PN and MultiPN?
- Known: check the Excel before official use.
- Who answers: ASD.LC / AIIC
- Source: M6

## Q-SH-016: Parent and child models

- Status: open
- Question: architecture of a parent model (ASTEC) with per-clinic child models, and which indices are shared or per clinic.
- Who answers: ASTEC / AIIC
- Source: M1

## Q-SH-017: Rules for using clinic images and data in AI

- Status: open
- Question: masking, permission, patient consent and clinic approval for using clinic images and data in AI.
- Known: to be discussed with ASD.LC in December 2026. Until then the AI policy applies.
- Who answers: ASTEC / ASD.LC
- Source: M1

## Q-SH-018: Effort estimates

- Status: open
- Question: the 136 and 48 man-month estimates are at planning stage, and a two-year scope is not agreed.
- Who answers: FJS / ASTEC
- Source: M3, M4

## Q-SH-019: ICM/TE priority and grading criteria

- Status: open
- Question: ICM/TE priority against the current AIs, and the day and stage criteria for ICM/TE grading.
- Who answers: ASTEC / ASD.LC
- Source: M3, M4

## Q-SH-020: Fragmentation

- Status: open
- Question: separate AI or a score feature?
- Who answers: ASTEC / AIIC
- Source: M4

## Q-SH-021: Patent statements

- Status: open
- Question: the statements on image selection, time points, event combination and scoring (Stanford / Auxogyn, a Vitrolife dispute) need a legal check before any official use.
- Who answers: ASTEC
- Source: M6

## Q-SH-022: Real-time verification of AI PN version 4

- Status: open
- Question: real-time verification at another clinic was not done. Is it a release condition?
- Who answers: ASTEC
- Source: M6

## Q-SH-023: Polygon feedback rules

- Status: open
- Question: delete wrong AI polygons or redraw; which frames to re-annotate; outline precision; Correct / Incorrect criteria.
- Who answers: ASTEC / ASD.LC
- Source: M6, [meetings](meetings/2026-astec-fjs-asdlc.md) section 8

## Q-SH-024: Bovine embryo expansion

- Status: open
- Question: the expansion was paused until feedback after the 26/08 Kyushu meeting. The outcome is not in the meeting summaries.
- Known: later customer requests (2026-08-27, 2026-09-18, 2026-11-23) continue the bovine work ([customer-requests](customer-requests/README.md)).
- Who answers: ASTEC
- Source: M3, M4

## Q-SH-025: Embryo Pot tab

- Status: open
- Question: option A needs a 3D-printed prototype. Long-range RFID may remove the tab. Transcript errors to confirm with drawings or mail.
- Who answers: ASTEC / ASD.LC
- Source: M8

## Q-SH-026: AI research structure at ASTEC

- Status: open
- Question: roles and titles (Director, Medical Advisor, new researchers) to be checked against official documents.
- Who answers: ASTEC
- Source: M1
