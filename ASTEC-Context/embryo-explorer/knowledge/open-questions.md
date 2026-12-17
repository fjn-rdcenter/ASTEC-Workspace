---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-README-EXPORT, doc:PhuNoiDung_v01#7, user:quan-nm2@2026-11-12, user:quan-nm2@2026-11-26]
---
# Open questions (embryo-explorer)

Open points and conflicts of Embryo Explorer, at behaviour level. A closed question stays with status "closed". An ID is never reused. Cross-scope questions: [shared open questions](../../shared/registers/open-questions.md).

Each entry: status, the question, what is known, who must answer ("to decide" = no one is named), and where it came from. Inferences keep the label `Suy luận:` with their confidence.

Q-EEX-001 … Q-EEX-011 are the 11 differences between the source documents and the app content found when the embryology pages were written (2026-12-02). Their detail (pages, values, sources) is in the [Conflicts table](../../shared/knowledge/domain/embryology/README.md#conflicts) under the same OPEN ID and is not repeated here. On the pages both values are kept with the flag `conflict`; the context does not choose.

## Q-EEX-001: OPEN-271 cc3 value and its source

- Status: open
- Question: cc3 = 13.1 h is labelled as a difference of medians, but those medians give 13.0 h; the document quotes 13.1 h from another source. Which value and source does the app show?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02 (coverage note PhuNoiDung_v01 § 7); [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-271

## Q-EEX-002: OPEN-272 population of EU-741

- Status: open
- Question: is the population of [EU-741] "biopsied blastocysts" (pages) or "euploid" (document)? Check the population field of the content.
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-272

## Q-EEX-003: OPEN-273 IVF delay against ICSI

- Status: open
- Question: is the IVF delay against ICSI "about 1 h" or "about 1–2 h"? The two document sections differ; the scenario uses +1 h for most keyframes.
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-273

## Q-EEX-004: OPEN-274 zero points of IVF and ICSI times

- Status: open (a note, not a contradiction)
- Question: the IVF scenario times (ICSI + 1) and the conventional-IVF means use different zero points. Should the app say so where both are shown?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-274

## Q-EEX-005: OPEN-275 tB about 110 or 108 hpi

- Status: open
- Question: the document overview gives tB "~110" in the diagram and "108 hpi" in the stage table. Both are kept with their source; which one does the stage page lead with?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-275

## Q-EEX-006: OPEN-276 observation values narrower than the document

- Status: open
- Question: some static observation values on the pages are narrower than in the document; they were added as fragments. Are they complete?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-276

## Q-EEX-007: OPEN-277 evidence of exclusion and extrusion

- Status: open
- Question: the app shows ⚠ needs-check for exclusion and extrusion, while the document marks the definition and the [EU-314] figures ✔. Should the app evidence be raised?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-277

## Q-EEX-008: OPEN-278 polar bodies wording

- Status: open (wording)
- Question: polar bodies "from D0" (app) against "present from D0 (PB2 from tPB2)" (document). Align the wording?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-278

## Q-EEX-009: OPEN-279 evidence of the warming scheme

- Status: open
- Question: the app shows ⚠ needs-check for warming, while the document marks the warming scheme and the trehalose kits ✔ [INT-504]. Should the app evidence be raised?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-279

## Q-EEX-010: OPEN-280 hatching and Carnegie stage

- Status: open
- Question: the app maps hatching to CS3; the document lists CS3 = free blastocyst, CS4 = attached, and hatching on D5–D6. Possible stage mismatch: which mapping is right?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-280

## Q-EEX-011: OPEN-281 evidence of the hCG step

- Status: open (consistency note, no value conflict)
- Question: the hCG step carries ✔ while the other implantation steps of the same document section are ⚠. Is that intended?
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-12-02; [Conflicts](../../shared/knowledge/domain/embryology/README.md#conflicts) OPEN-281

## Q-EEX-012: Research-note tables against CC BY-NC originals

- Status: open
- Question: do the tables in the research notes R01\*, R02\*, round2/R2-01\*, R2-02\* reproduce their CC BY-NC originals (EU-001, EU-007, EU-109, EU-302)?
- Known: not compared by the exporter (exporter's report §8), nor in the ASTEC workspace (the originals are not there). Rule until someone compares them: internal reading only; do not reuse those tables outside the team; the context copies none of them.
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-11-12 (open point 2), [ee-release-1-1-1](external-docs/ee-release-1-1-1.md)

## Q-EEX-013: Machine that builds a changed version

- Status: open
- Question: which machine builds a changed version: the original offline machine (offline toolchain already installed), or a networked machine?
- Known: a networked machine needs Node ≥ 22.22, pnpm ≥ 10, Python 3.12 + fontTools + brotli and the Playwright browsers. The environment script of the original machine points to its own tools path; another machine needs the offline setup or a normal installation ([build-and-release](build-and-release.md#environment)). The first build from the source export has not been tried (Q-EEX-026).
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-11-12 (open point 3)

## Q-EEX-014: TL4 label names in the app

- Status: open
- Question: are the TL4 label names of the phenomena in the app (30 items, for example `oocyte_giant`) an agreed TL4 annotation scheme, or only a proposal of the Embryo project?
- Known: `Suy luận:` (medium) the documents contain a section "proposed label table for TL4 (draft)" (document 04, heading F), so they are a proposal of the Embryo project, not an agreed TL4 scheme. Confirm with the PL-BrSE before using them in TL4 documents. The proposal: [tl4-label-proposal](../../shared/knowledge/domain/embryology/background/tl4-label-proposal.md).
- Who answers: the PL-BrSE
- Source: old KB notes 2026-11-12 (first ingest open point 3, export open point 4)

## Q-EEX-015: Data class and session prefix for Embryo work

- Status: open
- Question: which data class applies to Embryo material, and which session prefix does Embryo work use in the ASTEC workspace?
- Known: neither was defined in the old KB; the session prefix was not decided in the workspace rules (§ Session names). Since 2026-12-17 the context scope is `embryo-explorer` with ID prefix `EEX`; that is an ID prefix, not a session prefix.
- Who answers: the PL-BrSE
- Source: old KB notes 2026-11-12 (export open point 5, first ingest open point 2)

## Q-EEX-016: Unverified Japanese glossary terms

- Status: open
- Question: 21 Japanese terms of the app glossary are marked `unverified`. Who checks them?
- Known: not to be used in customer-facing Japanese text without checking against the [ASTEC glossary](../../shared/knowledge/glossary/README.md).
- Who answers: to decide
- Source: old KB notes 2026-11-12 (first ingest open point 4)

## Q-EEX-017: Expert review of the content and translations

- Status: open
- Question: who reviews the scientific content and the EN / JA translations?
- Known: the domain statements were not reviewed in the ASTEC workspace; the old KB only mapped what the app contains. About half of the items are ⚠ needs-check. 0 of 2,321 translated strings are reviewed. No embryology expert has reviewed the embryology pages.
- Who answers: to decide
- Source: old KB notes 2026-11-12 (first ingest open point 5), 2026-12-02

## Q-EEX-018: Own project or related to ASTEC

- Status: closed 2026-11-26
- Question: on 2026-11-12 the PL-BrSE said both "Đây là dự án riêng" (own project) and "có liên quan tới Astec, nhưng là dự án nội bộ, để tìm hiểu thông tin về phôi" (related to ASTEC, internal). How do they relate, for example which rules of the ASTEC AI policy apply?
- Answer: the PL-BrSE, 2026-11-26: "dự án nội bộ thuộc ASTEC, share cùng context ASTEC" (KB-REQ-20261126-1705 #5). The two earlier statements are history ([decisions](decisions.md)).
- Source: old KB notes 2026-11-12, 2026-11-26

## Q-EEX-019: Cache-read share of the token count

- Status: closed (recomputed by DOCS from the raw values; date of the recompute not recorded)
- Question: is the cache-read share of the input 98,1 % or 98,2 %?
- Answer: 1.1_Lead wrote 98,1 %. DOCS recomputed it from the raw values: 687.623.892 of 700.532.128 = 98,16 %, rounded 98,2 %.
- Source: old KB notes 2026-11-16 ([decisions](decisions.md))

## Q-EEX-020: Date of the translation

- Status: open
- Question: the translation meta of both EN and JA says 2026-10-29. The runs were on 2026-10-28 (ChatGPT), 2026-10-29 (Claude) and 2026-10-30 (Claude, direct edit of the translation memory for v1.1.1). Which date describes the bundled translation, and should the meta show the last change?
- Known: the old KB first wrote "AI-translated on 2026-10-29" from the meta, and later listed the runs from the exporter's report.
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB notes 2026-11-12 (first ingest), exporter's report §5

## Q-EEX-021: ChatGPT in the translation meta (P8)

- Status: closed 2026-11-12
- Question: the translation meta of EN and JA lists "ChatGPT" next to "Claude Fable 5.1 (internal)". Is the ChatGPT-assisted translation allowed under the AI policy?
- Answer: the PL-BrSE, verbatim: "xác nhận dùng chatgpt dịch hỗ trợ không có vấn đề" (REQ-20261112-1440). No further rule recorded.
- Source: old KB notes 2026-11-12

## Q-EEX-022: The 12 screenshots in the source export

- Status: closed 2026-11-12
- Question: the guard hook flagged one of the 12 PNG files of the v1.1 review. May they be stored?
- Answer: the PL-BrSE, GUARD-OK G-1558: app screens, not embryo photos; stored ([ee-release-1-1-1](external-docs/ee-release-1-1-1.md)).
- Source: old KB notes 2026-11-12 (export open point 1)

## Q-EEX-023: Location of the Embryo knowledge

- Status: closed 2026-11-12
- Question: where does the knowledge of Embryo Explorer live?
- Answer: the PL-BrSE, verbatim "kb/embryo/explorer" (REQ-20261112-1400). Since 2026-12-17: the scope `embryo-explorer` of the ASTEC context.
- Source: old KB notes 2026-11-12 (first ingest open point 2)

## Q-EEX-024: Content gaps listed by the exporter

- Status: open
- Question: who closes the content gaps that the exporter listed for app 1.1.1?
- Known: 8 phenomenon time windows not raised to `measured`; 22 abbreviations without a document anchor; the focal-plane count has no source (exporter's report §6).
- Who answers: Embryo project owner (quan-nm2)
- Source: [content-pipeline](content-pipeline.md#open-points)

## Q-EEX-025: Open document issues

- Status: open
- Question: the list of problems found in the scientific documents has 46 items, 27 of them open. Which of them affect values shown in the app?
- Known: count from the exporter's report §6. The list itself was not read for the context.
- Who answers: Embryo project owner (quan-nm2)
- Source: [content-pipeline](content-pipeline.md#source-of-truth-and-rules)

## Q-EEX-026: Build and tests from the export not verified

- Status: open
- Question: do install, generate, build, the check run and the end-to-end tests pass from the source export on a fresh machine?
- Known: not tried in the ASTEC workspace (no Node there). The exporter reports the check run (11 steps) green on 2026-10-30 08:04 and e2e 371 pass / 37 skip / 0 fail for this state. A rebuild is not byte-identical to the released file (the build date is in it).
- Who answers: Embryo project owner (quan-nm2)
- Source: old KB build-and-toolchain, editing-and-build, tests-and-checks ([quality-and-tests](quality-and-tests.md))

## Q-EEX-027: Fixed waits in the end-to-end tests

- Status: open
- Question: should the 4 fixed waits (`waitForTimeout`) in the end-to-end tests be replaced by waits on a condition?
- Known: listed as known test debt by the exporter (§6).
- Who answers: Embryo project owner (quan-nm2)
- Source: [quality-and-tests](quality-and-tests.md#not-covered)
