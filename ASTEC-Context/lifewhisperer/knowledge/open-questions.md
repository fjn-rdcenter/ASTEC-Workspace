---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PDPROJ-1-TD-01, doc:PDPROJ-1-RH, user:quan-nm2@2026-11-18]
---
# Open questions (lifewhisperer)

Questions that concern several pages of this scope. Questions about one old document stay in the "Open points" of that page. Cross-scope questions are in the [shared open questions](../../shared/registers/open-questions.md). An ID is never reused.

## Q-LW-001: Contract of the local LifeWhisperer module

- Status: open
- Question: what does the local LifeWhisperer module called by the Engine and the LifeWhisperer engine take and return, and is it a packaged copy of the cloud model server?
- Known: the old documents describe only the cloud product (web server, message queue, model server). The ASTEC side passes an image and gets a CSV result line with the genetics / viability scores and a bounding box ([lw-design](external-docs/lw-design.md) §10). Inference (medium): the module reuses the model-server code, since the score types match. The boundary is also missing from the [shared interfaces](../../shared/knowledge/interfaces/README.md).
- Who answers: AIIC
- Source: PDPROJ-1-TD-01 §Component 2; old KB pages of the Engine

## Q-LW-002: Module and model versions in the ASTEC software

- Status: open
- Question: which LifeWhisperer release and which model versions (viability, genetics, oocyte) run inside Image Intelligence now?
- Known: the old revision history ends at 3.0.1 (2024-08-23) with viability model EUDC-1ND-1ZD-1ID-1I, genetics model NP-SUMO-1FL-1FLD-1IL and the first oocyte model. The integration on Python 3.7 was done in 2025-03. No current design document exists.
- Who answers: AIIC
- Source: PDPROJ-1-RH Rev.9; image-intelligence release history

## Q-LW-003: Current LifeWhisperer design documents

- Status: open
- Question: are there newer LifeWhisperer design documents than the TechTransfer set, and who keeps them?
- Known: the TechTransfer set is old design, reference only (PL-BrSE, 2026-11-18). Documents it refers to are missing: TD-02 Client Application of PDPROJ-1, the risk work instruction, and the release acceptance checklists kept in the document-control system.
- Who answers: AIIC
- Source: TechTransfer.zip
