---
id: SH-RULE-AI
title: AI usage policy
owner: quan-nm2
status: draft
version: 0.2
updated: 2026-12-10
sources: [doc:astec-ai-policy-mail#1-5, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-09, user:quan-nm2@2026-11-19, user:quan-nm2@2026-12-01]
---
# AI usage policy

These rules apply to every ASTEC task done with AI. They come from ASTEC's answer to the FJS sheet 「AI 活用方針」 (mail from an ASTEC manager, received 2026-11-03). The original Japanese text is in the project document store and is listed in the external documents register. Where this page and the original differ, the original wins. References such as (②-4) point to the item numbers of the original.

## Scope

- Work runs only on the **ASTEC-issued Claude Team account**. Class B data may be used there (②-1, ②-4).
- ASTEC deliverables are developed with Claude Team. FJS may use local AI for its own AI-model know-how, but not for ASTEC deliverables (②-4).
- The joint rule 「両社の AI 活用ルール v1」 was to be fixed at the meeting of 2026-11-17. Its result is not recorded yet (see Open points).

## Data classes

| Class | Content | What is allowed |
|---|---|---|
| A: patient and clinical | Patient data, clinical data, real embryo images, medical-institution information | Only ASTEC-approved, anonymized samples that ASTEC lists (file name and imaging conditions). Not even for translation (②-2, ②-12) |
| B: source and design | Source code (whole repository), design docs, requirements, API definitions, benchmark parameters, hardware specs, vulnerability reports with host names, IPs and credentials masked | Allowed on Claude Team (②-1, 3, 4, 7, 8, 11, 13). Project and algorithm names need no masking (②-12) |
| C: requirements and public | Requirements, public information | Allowed. The original sets no extra condition |
| Credentials | Passwords, API keys, tokens, private keys, connection strings | Never written anywhere: not in outputs, context files or chat. Write `[MASKED]` |

Identifiers already anonymized by ASTEC are not class A (PL-BrSE, 2026-11-09). Real patient IDs, names, birth dates and medical-record numbers stay class A. If you are not sure that an identifier is ASTEC-anonymized, treat it as class A and ask.

### Approved real embryo images

Only these sets may be used. Every other real embryo image is class A.

| Set | Approved | Limit |
|---|---|---|
| Embryo images of the TL4 test Phase 1 and Phase 2 | 2026-11-19, PL-BrSE after confirmation with ASTEC | The TL4 AutoFocus test phases only. They are not the AI-model research phases 1 to 4 |
| Bovine embryo images inside the report `VN_Bovine_Technical-reports_20261127.pptx` | 2026-12-01, PL-BrSE | That report only. Other bovine files need a new approval |

Patient names or IDs shown on approved images are still never copied.

## Warning levels

- `🚫 AI-Policy STOP`: likely violation. Stop processing that content, do not copy it into any output, tell the user where it is (file and location, without repeating the value), and wait.
- `⚠️ AI-Policy CHECK`: possible issue or a decision is needed. Continue only after the user confirms.
- `📌 AI-Policy NOTE`: a follow-up a person must do (review, approval, PR wording).

## Triggers

Rules P1 to P12 are also written POLICY-1 to POLICY-12, for example `🚫 AI-Policy STOP (POLICY-1)`. Both forms are valid.

| # | Trigger | Level | Action | Ref |
|---|---|---|---|---|
| P1 | Patient-identifying data: patient ID, name, birth date, medical-record number, or ID-like patterns next to 患者, patient, カルテ | 🚫 STOP | Do not process or translate. Ask for an anonymized version. ASTEC-anonymized identifiers are exempt | ②-2, ②-10, ②-12 |
| P2 | Real embryo images (image files, image folders, timelapse data) not in an approved set | 🚫 STOP | Do not open or analyze. Ask for the approved list. Code or design that only describes images is fine | ②-2 |
| P3 | Clinical or medical-institution information (EMR exports, clinical records, clinic-internal data) | 🚫 STOP | Same as P1, including translation | ②-12 |
| P4 | Credentials in any file | 🚫 STOP for output | Never copy. Write `[MASKED]`. Tell the user the file and line | ② principle |
| P5 | Vulnerability report with unmasked host names, IPs or credentials | ⚠️ CHECK | Recommend a masked version. Mask in all outputs | ②-7 |
| P6 | Logs that contain personal data or tokens | ⚠️ CHECK | Mask in all outputs. FJS's masking procedure applies | ②-10 |
| P7 | Code from DNP or Life Whisperer | none | Lifted 2026-11-19: this code is treated as ASTEC-side code (PL-BrSE, confirmed with ASTEC). All other rules still apply to it | ②-4(3) |
| P8 | Request to use another AI service, a personal or free AI tool, or a public translator for class B data | ⚠️ CHECK | ASTEC deliverables must use Claude Team | ②-4, ②-7 |
| P9 | Change proposal in a high-risk area: device control, image processing, patient data, authentication, EMR integration, installer | 📌 NOTE | Mark "requires FJS reviewer + ASTEC (井上) approval" | ②-5, ②-6 |
| P10 | Any edit to CI workflow definitions or DB migration files | 🚫 STOP | Do not edit. Propose the change as text only | ②-6 |
| P11 | Push to main or master, merge, deploy, production write, admin action | 🚫 STOP | AI only reads, proposes and creates PRs. No auto-merge or auto-deploy in FY2026 | ②-9, ②-14 |
| P12 | Writing a PR description or delivering AI-generated code | 📌 NOTE | Write two parts: "Human-defined spec and decisions" and "AI proposal". Remind about the SCA and license scan before delivery | ④ |

## Prohibitions

- No module is closed to AI. High-risk areas need approval instead (P9) (②-6).
- Code review before merge is mandatory: no direct push to main, PR required, one FJS reviewer, plus ASTEC approval for high-risk areas (②-5).
- AI agents get no auto-merge, production, main or master write, or admin rights (②-9).
- Tools that are not used in ASTEC work. Do not set up, enable or recommend them (P8):
	- GitHub Copilot (PL-BrSE, 2026-11-03). An old TL4 environment-setup document installs it. Ignore that step.
	- The TL4 repository git hook to the local "Clazy AI Tool" (PL-BrSE, 2026-11-03).
	- Codex (PL-BrSE, 2026-11-09).

## Intellectual property

- Under Japanese law, purely AI-generated parts without human creative contribution may not be protected by copyright (日本法では、人の創作的寄与がない純粋な AI 生成部分は著作物にならない可能性). The three measures below secure the rights (④).
- Rights to deliverables belong to ASTEC under the existing contract. A memorandum will state that this includes AI-generated parts (④).
- Every PR records the human spec and decisions apart from the AI proposal (P12). This is also how FJS shows that it can explain the generated code. Time to understand and verify AI code is part of the development estimate (④).
- An SCA or license scan checks similarity with third-party code before delivery (④).

## Customer approval

- ASTEC approves code changes in high-risk areas (P9).
- ASTEC approves every addition to the approved image sets. A new set is added to this page only after the PL-BrSE confirms the approval.
- The patient-ID detection hook that ASTEC promised (②-10) has not been delivered yet.

## Open points

- Does 「医療機関の情報」 (②-12) cover the names of ASD.LC staff in meeting notes? Until it is confirmed, staff names in project communication are allowed, and clinic-internal clinical data is class A.
- Class C has no explicit conditions in the original.
- The result of the 2026-11-17 meeting (joint rule v1) is not recorded. Update this page when it is known.
