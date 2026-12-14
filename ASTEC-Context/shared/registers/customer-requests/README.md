# Customer requests

One register of what ASTEC asked, answered or sent to FJS by mail, in documents and in meeting notes, from 2026-06-01 to 2026-11-23. Each row is tied to the OpenProject ticket that covers it. Built by FJS from the mail set as register v03 (2026-12-07). **Draft: no person has checked every row.**

| File | Content | Read when |
|---|---|---|
| `2026-06.md` | Batch of 01/06 (7 rows) | You look up a request code `MR-202606…` |
| `2026-07.md` | Batches of 01/07 to 31/07 (71 rows), with the follow-up of the 29/07 development request | You look up `MR-202607…`, or the answers to the 29/07 request |
| `2026-08.md` | Batches of 03/08 to 27/08 (58 rows) | You look up `MR-202608…` |
| `2026-09.md` | Batches of 07/09 to 18/09 (42 rows) | You look up `MR-202609…` |
| `2026-10.md` | Batches of 15/10 and 19/10 (14 rows) | You look up `MR-202610…` |
| `2026-11.md` | Batches of 19/11 and 23/11 (34 rows) | You look up `MR-202611…` |
| `gaps.md` | Open requests without a ticket (N1–N9), tickets without a mail source, attachments not processed, ambiguities in the sources | You plan new tickets or check what is not tracked |

## How to look up

- By request code `MR-<yyyymmdd>-<nn>`: open the month file and search for the code. `yyyymmdd` is the date of the mail or document batch, not of the request inside it.
- By OpenProject ticket (`AST_AI-12`, …): search the month files for the key.
- The original mails and documents stay in the project document store. Rows that need a figure say "see the figure in the original file".

## Conventions

- **Type**: feature request · bug fix · question · FJS commitment · ASTEC-side task · info.
- **Status (source)**: as stated in the mail or document itself, not in OpenProject: open · answered · done · unclear · info.
- **OP ticket**: display key, at most 3. Projects: `ASTEC` general · `AST_AI` AI development · `AST_TL4` TL4 / Khối 3 · `AST_AII_LW` Image Intelligence, LifeWhisperer and AOI · `AST_AI_OX` bovine embryos · `ASF` feedback.
- **OP match**: *match* = the ticket records exactly that request; *near* = same topic but wider, narrower or another task; *none* = not found. A row that matches only a Docs ticket (minutes, attachments) is lowered to *near*: Docs tickets do not count as tracking tickets.
- Match levels were proposed by AI agents. Many child tickets have a title only, so *near* is more frequent than *match*.
- No person names, money amounts, addresses or phone numbers. The clinic is written `ASD.LC`, ASTEC people "(ASTEC contact)".

## Figures (register v03)

226 rows in 21 batches. 3 rows are FJS internal drafts (MR-20261119-63, -64, -65), kept for reference and not compared.

| Type | Rows |
|---|---:|
| feature request | 66 |
| bug fix | 12 |
| question | 52 |
| FJS commitment | 17 |
| ASTEC-side task | 6 |
| info | 73 |

| OP match | Rows |
|---|---:|
| match | 51 |
| near | 137 |
| none | 35 |
| not compared (internal draft) | 3 |

| Status (source) | Rows |
|---|---:|
| open | 138 |
| answered | 31 |
| done | 3 |
| unclear | 40 |
| info | 14 |

Open rows: 138. Without a tracking ticket: 59 ([gaps.md](gaps.md)). With a *match* or *near* ticket: 79.

## Decisions

Decided by the PL-BrSE on 2026-12-07:

1. **AI10 and the "clinical action rule" (Transfer / Freeze / Discard)**, MR-20260818-60, MR-20260731-63, MR-20260731-64. FJS had asked ASTEC for the rule for AI10, while ASTEC's request of 29/07 forbids the words "select / recommend embryo" on screens, reports and API fields and has only function VW03, which records the decision the user enters. Decision: treat it as a label that records the user's decision (VW03), not an AI suggestion. This stays an inference (medium confidence) until ASTEC confirms.
2. **Two FJS answers on feedback annotation**, MR-20260723-04, -07, -10, -11. `Confirm_QA_ASTEC_label-feedback_20260727` is the final answer. The other version (`[Feedback] Nội dung trả lời câu hỏi khách hàng về tính năng feedback`) says the opposite and is not used. Accepted risk: there is no independent proof that it is the final one (file dated 27/07, folder 23/07).

## Open points

- The register is a draft. Match levels are agent proposals.
- OpenProject tickets for N1–N9 are created only when the PL-BrSE asks.
- Original files with images were not opened. Three pptx files of the 2026-08-10 mail held patient-identifying data and were deleted from the working folder (POLICY-1).
