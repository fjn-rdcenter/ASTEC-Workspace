---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PDPROJ-1-TS, doc:PDPROJ-1-TD-04, doc:PDPROJ-1-UG-EN, doc:PDPROJ-11-TD-04, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-18, user:quan-nm2@2026-11-19]
---
# lifewhisperer: overview

LifeWhisperer is a third-party AI product of Life Whisperer Diagnostics that scores embryo and oocyte images. ASTEC uses it in two forms (PL-BrSE, 2026-11-03): the web LifeWhisperer app, and the LifeWhisperer scores shown in ASTEC Image Intelligence. Since 2026-11-19 its code is treated as ASTEC-side code ([ai-policy.md](../../shared/rules/ai-policy.md), P7). The only design documents in hand are the old TechTransfer set, reference only (PL-BrSE, 2026-11-18).

## Main functions

| App | Input | Score (0.0–10.0) | Details |
|---|---|---|---|
| LWV Viability | one Day 5 blastocyst image | confidence in clinical pregnancy | [user guide](external-docs/lw-reg-user.md), [design](external-docs/lw-design.md) |
| LWG Genetics | one Day 5 blastocyst image | confidence in euploidy | same |
| Combined / total | LWV + LWG | (2.4 × Genetics + Viability) / 3.4 | [design](external-docs/lw-design.md) |
| LWO Oocytes | denuded MII oocyte image, up to 15 oocytes | likelihood of a usable blastocyst | same |
| LWEQ Embryo Quality (US edition) | one Day 5 blastocyst image | EQ score from the same two models | [EQ design](external-docs/lw-eq-design.md) |

- Each score is an ensemble of deep-learning models behind a Faster R-CNN detection and crop step. The models are frozen per release and do not learn in use.
- How the models were built and released: [AI data and training](external-docs/lw-ai-data.md). How the original manufacturer controlled design and release: [QMS procedures](external-docs/lw-qms-procedures.md).
- In the original design the product is a cloud web platform (client app, management app, model server). Regulatory position per country (Japan and Vietnam: not regulated as a medical device): [user guide and regulatory](external-docs/lw-reg-user.md).

## In the ASTEC software

- **Image Intelligence**: the Viewer sends blastocyst requests (viability, genetics, total) to the LifeWhisperer engine and oocyte requests to the Engine, on the same PC. Results are one CSV line per request in `NN-lw.txt`. The blastocyst part runs on Python 3.7 so that results match the web version. See [image-intelligence system overview](../../image-intelligence/knowledge/system-overview.md) and [internal channels](../../image-intelligence/knowledge/internal-channels.md).
- **Web LifeWhisperer app**: AIIC develops changes for ASTEC (prepaid purchase, tax, languages). Release facts: [image-intelligence release history](../../image-intelligence/knowledge/release-history.md). Which scope the app belongs to is still open: [Q-IMG-009](../../image-intelligence/knowledge/open-questions.md).

## Dependencies on other scopes

| Scope | Contract |
|---|---|
| `image-intelligence` | The Engine and the LifeWhisperer engine call the local LifeWhisperer module. The contract is not described yet ([Q-LW-001](open-questions.md)) |
| `astec-ai` | None. The FJS AI models are separate. ASTEC asked FJS to study a pregnancy score from time-lapse data rather than from a single image as LifeWhisperer does ([AI R&D process](../../shared/knowledge/domain/ai-rd-process-and-milestones.md)) |

## Version in delivery

- Old documents: software 3.0.1 (2024-08-23, oocyte model added), user guide rev.10.
- Web app 3.0.13 (2025-12-18) waits for ASTEC acceptance ([release history](../../image-intelligence/knowledge/release-history.md)).
- Which LifeWhisperer module and model versions run inside Image Intelligence: [Q-LW-002](open-questions.md).
