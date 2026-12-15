---
type: explanation
owner: quan-nm2
updated: 2026-12-15
sources: [doc:astec-kb-readme#ownership, doc:astec-tl4#1-3, doc:astec-tl4#10, doc:openproject-snapshot-20261208, user:quan-nm2@2026-11-02, user:quan-nm2@2026-11-03, user:quan-nm2@2026-11-16, user:quan-nm2@2026-11-26]
---
# ASTEC project overview

## What the project is

FJS (Fujinet) develops and supports software for ASTEC's IVF systems. ASTEC is the customer and product owner. The ASD.LC clinic evaluates the systems in clinical use.

- **ProjectID** for deliverables: `PJ-AST-202511-0001`, project name **ASTEC-AI-RD**. Rules for its use: [document-production.md](../rules/document-production.md).
- The work covers four products, one scope each:

| Scope | Product | Content |
|---|---|---|
| `tl4` | TL4 = CCM Chronos, the time-lapse incubator | PC software, boards, imaging (AutoSearch, AutoFocus, focus stacking) |
| `image-intelligence` | ASTEC Image Intelligence | Viewer, Engine, Transfer, EMR API, installer, feedback |
| `lifewhisperer` | LifeWhisperer | Web LifeWhisperer, LifeWhisperer score |
| `astec-ai` | Astec AI | The AI models (AI01 to AI12). ⚠️ The exact scope is not confirmed |

- Applications in use (PL-BrSE, 2026-11-03): web LifeWhisperer, TL3 and TL4 (with ASTEC Image Intelligence), the ASTEC demo app, the Viewer and the Engine.
- FJS work includes requirement analysis, design, troubleshooting, testing, reports, OpenProject tickets, and Japanese ↔ Vietnamese communication with ASTEC and ASD.LC.
- **Embryo Explorer** is an internal FJS project that belongs to ASTEC and shares this context: the AI policy, the rules and the glossary (PL-BrSE, 2026-11-26). It is an offline web app that teaches embryo development (Day 0 to Day 7) to TL4 software staff. It is not a deliverable to ASTEC. Owner: quan-nm2.

## Parties and roles

### ASTEC

Customer and product owner: product requirements, TL4 system decisions, test coordination, communication with ASD.LC, AI and application integration requirements.

Usual participants: Miyamoto, Inoue (課長, section manager), Furuta. Inoue (井上) approves code changes in high-risk areas ([ai-policy.md](../rules/ai-policy.md), P9).

### ASD.LC

The customer clinic, the clinical evaluation and user side. Its doctors and embryologists evaluate embryos and focus (Center Slice), give AI feedback, annotate, use the Viewer and the TL systems, and judge clinical usability.

Usual participants: Fukunaga, Watanabe, Kida, Nada. Whether staff names count as medical-institution information is an open point in [ai-policy.md](../rules/ai-policy.md).

### FJS

Two Fujinet divisions work together on the project:

| Team | Other name | Role |
|---|---|---|
| **AIIC** | RD Center, "RD" (old names) | AI models, web LifeWhisperer, AI pipelines, AI development and evaluation. In TL4: XYZ stage motor control and image processing |
| **Khối 3** | — | Main application developer: TL3, TL4 application, Viewer, integration |

Write AIIC in new documents, and Khối 3 in full (never "K3"). Japanese names: [communication.md](../rules/communication.md).

### Other parties

- **Pulstec**: the previous TL4 vendor. Only its design documents remain. AIIC redesigned the TL4 imaging and stage software from scratch, so Pulstec documents describe the old processing.
- **DNP** and **Life Whisperer**: third parties whose code is part of the ASTEC software. Since 2026-11-19 their code is treated as ASTEC-side code ([ai-policy.md](../rules/ai-policy.md), P7).

## Who owns which part

| Part of the context | Owner on the FJS side | Context leader |
|---|---|---|
| `shared/` (rules, knowledge, registers) | — | huy-nvq |
| `tl4` | Khối 3 (application, UI) and AIIC (XYZ motor, image processing), split by function | quan-nm2 |
| `image-intelligence` | Viewer: Khối 3. ⚠️ Other components not confirmed | huy-nv2 |
| `lifewhisperer` | AIIC | huy-nv2 |
| `astec-ai` | AIIC | hoc-nt |
| Embryo Explorer (internal) | quan-nm2 | — |

The work account IDs come from the PL-BrSE (2026-11-26). huy-nv2 and huy-nvq are two different people.

### TL4 by function

Decided 2026-11-02: ownership follows the function, not the file.

| AIIC | Khối 3 |
|---|---|
| XYZ stage motor control (drivers, Modbus communication, unit conversion) | All screens, including Dish-in and the retry that leads to Manual Search |
| Image processing: well, dish and embryo detection, AutoFocus methods, focus stacking, tone curve | The task queue and the time-lapse task loop |
| Inside the time-lapse worker: the AutoSearch flow, the AF scan, the XY correction to the well center, the Z planning of continuous-Z (takt) capture | The general time-lapse shooting flow (move to the well, light, camera settings, save queue) and manual control |
| — | Other devices (camera, Incubator A board, USB-IO), image save and composite, NAS transfer, logs, settings |

AIIC design documents describe Khối 3 parts only as call context. AutoFocus methods: membrane (new) is AIIC's change of ASTEC's membrane method and the default; membrane-edge (old) is ASTEC's; Envelope (AIIC) is no longer called (PL-BrSE, 2026-11-16). Terms: [imaging.md](glossary/imaging.md).

### Not stated anywhere

- Owners of the culture-board firmware and hardware, the watchdog and overlay-monitor programs, and the TL4 installer. The only statement is "Khối 3: other devices, logs, settings".
- Owners of the Image Intelligence components other than the Viewer.
- The final decider on a conflict that spans several parts.

## Tools and registers

- **OpenProject**: the team tracks ASTEC work in six OpenProject projects: `ASTEC`, `AST_AI` (AST-AI), `AST_TL4` (AST-TL4), `AST_AII_LW` (AST-AII-LW-AOI), `AST_AI_OX` (AST-AI-Ox) and `ASF` (AST-Feedback). All have `ASTEC` as parent. The tickets stay in OpenProject. This context does not copy them.
- **Meeting minutes** are stored in Jira ([communication.md](../rules/communication.md)).
- **Customer requests** from ASTEC ↔ FJS mail and documents are registered in `shared/registers/` with their code, status and OpenProject ticket.

## Who decides when sources disagree

- Record both sources. Never overwrite one in silence. Ask the owner of that part (table above).
- When one must be chosen, the order is in [knowledge/README.md](README.md).
- ASTEC approves code changes in high-risk areas ([ai-policy.md](../rules/ai-policy.md)).
- Changes to this context go through a PR. The context leader of the folder reviews it (`CODEOWNERS`). Members only read the context and send change requests to the context leader ([context-changes.md](../rules/context-changes.md)).
