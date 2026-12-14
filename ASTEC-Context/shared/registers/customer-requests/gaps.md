---
owner: quan-nm2
updated: 2026-12-10
---
# Customer requests: gaps

From register v03 and the OpenProject snapshot of 2026-12-03. Draft, not QA-checked. Short codes omit the prefix `MR-` (`20260601-01` is `MR-20260601-01`).

## (a) Open requests without a tracking ticket

59 requests are open, are not internal drafts, and have no ticket other than a Docs ticket. Tickets for N1–N9 are created only when the PL-BrSE asks.

| # | Topic | Suggested project | Count | Requests | Proposal |
|---|---|---|---:|---|---|
| N1 | PN confirmation of 12 wells (Label Studio label versus Excel) | AST_AI (AI01 PN) | 7 | 20260601-01 to 20260601-07 | New task (QA): answer the 12 questions with a well → conclusion table. Needs confirmation from ASTEC / ASD.LC first |
| N2 | Infrastructure and test machine | AST_AI | 2 | 20260701-03, 20260916-04 | New task: more NAS capacity and a second test PC for AI and feedback. Link to the existing AST_AI hardware ticket |
| N3 | New AI requests and shared constraints (AI11 / MVS, CM01, licence, wording, ICM/TE priority) | AST_AI | 10 | 20260731-57, -59, -62, -63, 20260803-03, -04, 20260821-03, -05, -06, -07 | New feature: AI11 development-trajectory score and MVS chart in the Viewer; CM01 confidence and model version management. Tasks recording the licence constraint, the wording of outputs, and the decision on ICM/TE priority and Fragmentation Day 3 of ASD.LC |
| N4 | Annotation, labelling and data | ASF / AST_AI | 6 | 20260806-03, -06, 20260818-57, -61, 20260827-04, 20260907-63 | Bug fix (ASF): the annotation polygon is about 20% larger than the real shape. ASTEC-side tasks: MicroPN annotation, confirm candidate AI11/AI12, question on using PatientID as the matching key |
| N5 | Plan, versions and release | ASTEC / AST_AI | 6 | 20260806-05, -09, 20260818-54, 20260821-10, 20260916-07, -12 | New task: Phase 5 model improvement plan; version numbering; release at the end of 08/2026 (AI01, AI02); confirm VW07 / DP01; how to test embryos from 2 cells on; CHRONOS update after AutoSearch |
| N6 | Viewer / CHRONOS operation errors | AST_TL4 | 4 | 20260821-12, 20260916-09, -10, -14 | Four bug tickets: moving objects in the dish / grid, O2 sensor shown wrongly, unstable remote connection, Windows Update restarting by itself so that the Viewer does not run |
| N7 | Bovine embryos (Kyushu partner) | AST_AI_OX | 3 | 20260827-02, -03, -54 | New task: bring the partner's needs (PN recognition, cell roundness at the 2-cell stage, Gardner-equivalent classification) into the scope from AI06; confirm the IETS stage and quality criteria |
| N8 | Table of 41 indicators and AI priority roadmap | AST_AI | 13 | 20261019-01, -51 to -58, 20261119-09, -10, -56, -60 | New task and Docs: map the 41 indicators to the AI models and list the items without a model; one-year roadmap Phase 0–3 (ASTEC proposal); record the 34 FJS-side tasks before the 03/12 meeting (FJS internal source) |
| N9 | AI governance, data security and the visit | ASTEC | 8 | 20261015-01, -04, 20261119-01, -03, -04, -05, -06, -15 | New task: masking rule and data that must not leave; administrator role of the Claude organization; sharing context and rules; document on AI strengths; preparation of the 03/12 visit. Bug fix: the AI agent cannot reach the Internet (20261119-04) |
| | **Total** | | **59** | | |

Open requests that already have a *near* ticket, most-cited tickets. When many requests cite one ticket, the ticket is broader than each request: consider child tickets.

| Ticket | Requests citing it | Status |
|---|---:|---|
| AST_AII_LW-28 | 11 | In Progress |
| ASTEC-31 | 6 | In Progress |
| AST_AI-1 | 4 | Done |
| ASF-93 | 4 | New |
| AST_AI-60 | 4 | New |
| AST_AII_LW-48 | 4 | In Progress |
| AST_AI-6 | 3 | Closed |
| ASF-10 | 3 | New |

## (b) Open tickets with no source found in the mails

"Has a source" = at least one request with a *match* or *near* level cites the ticket. A ticket may come from another channel (Khối 3 weekly meeting, chat, FJS internal work), so "no source found" does not mean the ticket is useless.

| Project | Tickets | Open | Open with a mail source | Open without |
|---|---:|---:|---:|---:|
| ASTEC | 50 | 18 | 8 | 10 |
| AST_AI | 71 | 63 | 29 | 34 |
| AST_TL4 | 149 | 51 | 1 | 50 |
| AST_AII_LW | 73 | 38 | 5 | 33 |
| AST_AI_OX | 25 | 21 | 8 | 13 |
| ASF | 93 | 65 | 21 | 44 |
| **Total** | **461** | **256** | **72** | **184** |

AST_TL4 has most of the open tickets without a mail source because the mails hardly mention TL4: Khối 3 works through its own weekly meeting (26 sessions in OpenProject).

## Attachments not processed

| File | Status | Rows |
|---|---|---|
| 3 pptx of the 2026-08-10 mail | 🚫 POLICY-1 (patient-identifying data, ASD.LC). Not extracted, deleted from the working folder by the PL-BrSE | MR-20260810-03 |
| 2026-11-23: 66 png and an image zip | 🚫 Not opened (PL-BrSE decision) | MR-20261123-01 |
| Images embedded in 14 pptx / docx files | Text extracted, images not opened. Rows that need a figure say "see the figure in the original file" | rows of those batches |
| Image-only PDF, VN version of the 2026-07-16 ESHRE feedback document | No text. Content taken from the JP version of the same name | MR-20260717-01 to -09 |
| Bovine embryo paper of 2026-08-27 | Copyrighted. Only the topic is recorded | MR-20260827-57 |

## Ambiguities in the sources

Noted when the register was built. Not resolved.

- **06/01**: the Well_id column is a code date-time_well position. ASTEC must confirm that it is not a patient ID. The file holds no answer to the 12 questions.
- **07/01 and 07/24**: the detailed problem and solution rows of the hardware proposals have no extractable text (probably images). The 07/29 version proposes a workstation, the 07/01 version an i9 PC: whether these are two configurations of one proposal is unclear.
- **07/08**: the ICM quotation file is dated 2025-03-26 but sits in the 2026-07-08 batch. Confirm the document date.
- **07/17**: the VN PDF of the ESHRE feedback has a corrupted text layer. The JP PDF (ASTEC Development dept., 2026-07-16) and the VN docx were used.
- **07/23**: the docx is dated 07/27, the folder 07/23, the question 07/22.
- **07/31**: "open" means no reply was found in that file. The 08/18 and 09/07 batches are FJS's response to the 07/31 request.
- **08/05 minutes**: "Version 4.1" is FJS's, "Version 5" is ASTEC's. The minutes only say "attention is needed on the naming", not that it was decided.
- **08/18**: dates written yyyy/mm/dd: "2026/06/11" may be 11/06 or 06/11. The type "info" is used for ASTEC-side tasks (MR-20260818-56 to -61), because the type list had no such entry then.
- **08/19 minutes**: DC/RC and cell counting "delivered 13/08", while the 08/05 minutes record only a planned delivery on 13/08.
- **08/27**: the mail uses both ウシ胚 (bovine) and マウス胚 (mouse) for "reference material for the AI being worked on". The VN translation says mouse.
- **09/07**: the heading "as of 2026/10/09" is probably 2026/09/10. The "Day range" column shows a date (2026-01-07), probably "Day 1–7" changed by Excel. Option names A/B/C of sheet 1-1 differ from the draft in the 11/19 roadmap file.
- **09/16 minutes**: the number of test cases is "about 12" and "about 24". Who prepares the separate test PC is not stated.
- **10/19**: the ICM/TE scale is "A–D" in the table, A/B/C in other documents. The policy for the "importance of ploidy" column is unclear.
- **11/17 minutes**: section 14.6 follows 13.5 (14.1–14.5 missing). Section 17.2 says "at the meeting on 3/12", probably 17/11. No item is recorded as done.
- **11/19 documents**: the FJS AI report is dated 12/03 and the labelling plans 11/23, but they sit in the 11/19 batch. The labelling plans disagree (980 + 60 TL by 9/2027 versus 1,298 TL by 8/2027; AI07 milestone 450 versus 600 TL; number of doctors) and all say "not yet discussed with ASTEC".
