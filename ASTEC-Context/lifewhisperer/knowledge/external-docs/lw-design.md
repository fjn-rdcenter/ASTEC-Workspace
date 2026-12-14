---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PDPROJ-1-UR, doc:PDPROJ-1-SR, doc:PDPROJ-1-TS, doc:PDPROJ-1-TS-01, doc:PDPROJ-1-TD-01, doc:PDPROJ-1-TD-04, doc:PDPROJ-1-DD, doc:PDPROJ-1-CD, doc:PDPROJ-1-RH, doc:PDPROJ-1-PLAN-02, user:quan-nm2@2026-11-18]
authority: vendor
---
# LW-DESIGN — Life Whisperer (PDPROJ-1) requirements and technical design

Old design of the third-party Life Whisperer product (TechTransfer documents of Life Whisperer Diagnostics), reference only: the PL-BrSE classed the set as "old LW design, for reference" on 2026-11-18. Where it differs from the software ASTEC uses, the delivered software wins. How ASTEC runs LifeWhisperer: [image-intelligence system overview](../../../image-intelligence/knowledge/system-overview.md). Credentials, hosts, cloud account and bucket names, clinic names, people and addresses are not copied.
## 1. Document map
| Code | Title | Rev | Purpose (one line) |
|---|---|---|---|
| PDPROJ-1-UR | User Requirements Specification | rev.5 | Intended use, indications, users, input image limits |
| PDPROJ-1-SR | System Requirements Specification | Rev.4 | Roles / permissions matrix, languages, audit, UI common elements |
| PDPROJ-1-TS | Technical Summary | Rev.10 | Product identity, UDI, UI pages, architecture, frameworks, security, server regions |
| PDPROJ-1-TS-01 | OTS Software Components | Rev.2 | Third-party components with versions |
| PDPROJ-1-TD-01 | TD Specifications – Shared Elements | Rev.5 | Component breakdown (Java web + Python model server), login / roles / audit design outputs |
| PDPROJ-1-TD-03 | TD Specifications – Management Application | Rev.5 | Design outputs (UI page list) of the Management App |
| PDPROJ-1-TD-04 | TD Specifications – AI | Rev.2 | LWV / LWG model pre-processing, ensembles, Combined Score, Morphological Categories |
| PDPROJ-1-TD-04-LWO | TD Specifications – Oocytes AI | Rev.0 | LWO model (detector settings, ensemble, FedAI training parameters) |
| PDPROJ-1-DD | Data Design | Rev.2 | Data types, DTOs, DB (Aurora / PostgreSQL), audit entities |
| PDPROJ-1-CD | Cybersecurity Design and Documentation | Rev.1 | Security controls per FDA premarket cybersecurity guidance |
| PDPROJ-1-TPLC | Total Product Life Cycle | Rev.4 | Phases and documents per phase |
| PDPROJ-1-PLAN-01 | Project Plan | Rev.2 | Phases, software safety class A, architecture pointers (team table not copied) |
| PDPROJ-1-PLAN-02 | Software Verification and User Validation Plan | Rev.3 | V&V strategy |
| PDPROJ-1-RH | Revision History Log | Rev.9 | Release version table, model version table |
| PDPROJ-1-RM-PLAN | Risk Management Plan | Rev.3 | Risk process, rating tables (ISO 14971) |

Not in this set: TD-02 Client Application (referenced by TD-01 / TD-03 / TD-04, not in the extract list); the ERD (kept in Greenlight Guru, not in the files).

## 2. Product and components (UR rev.5, TS Rev.10)
- Product: cloud web platform "Life Whisperer", three applications (UR §Product): **LWO** Life Whisperer Oocytes (oocyte competence, likelihood of usable blastocyst), **LWG** Life Whisperer Genetics (embryo euploidy), **LWV** Life Whisperer Viability (clinical pregnancy). Clinical decision support only.
- Two web applications (TS §Product Design): **Client Application** (Login, Patients, Users, Invoices, Usage Reports, Support Materials, Help, About, Profile, Assessment page, Presagen Connect patient invitations) and **Management Application** (formerly "Admin Portal"; pages Owners, Distributors, Clients, Users, Invoices, Configuration Issues, Tax Types, Composite Tax Types, Countries, Event Logs, Sessions, Response Times, Query Tool, Clinic Usage, Expiring Pricing, Documents). TD-03 adds: Clinics, Cycles, Invoice Configuration, Distributor Default Pricing, Pricing Configuration, Clinic Branding, Languages, Multi-factor Authentication, Soft Delete, User Sessions.
- **Presagen Connect**: separate patient mobile app (Android / iPhone) for consent and patient reports; no PHI stored in it; linked by invitation (email / QR code / manual) (TS §Client Application).
- User types / roles: Client (Embryologist, Invoicing, Admin), Distributor (Admin, Read Only), Owner (Admin). Owner Admin and Distributor Admin require 2-factor authentication (CD §Prevent Unauthorized Use). Operator Group (e.g. Life Whisperer / a distributor) switches contact addresses and role scope (TD-01, SR).
- Workflow: patient → cycle → assessment page; images dragged and dropped; models run at once on upload; cycle accepts more images for 3 days, then closes; oocyte image may hold up to 15 oocytes (TS §Client Application, UR §Limitations).
- Product identity: product number 001-002-003 (oocyte + embryo genetics + embryo viability); UDI built from HIBCC code + product number + version, generated in the release build (TS §2.2).

## 3. AI models, inputs / outputs, scores (TD-04, TD-04-LWO, TS, UR)
| Item | Fact |
|---|---|
| Input image — embryo (LWG / LWV) | still 2D, Day 5 blastocyst, single embryo, original image (no rotate / crop), min 480 x 480 px, embryo min 84 x 84 px, whole embryo visible, before biopsy / freezing; optical light microscopy or time-lapse |
| Input image — oocyte (LWO) | still 2D, denuded MII oocyte(s), before insemination (ICSI) / freezing, free floating, min 620 x 620 px, oocyte min 290 x 290 px, whole oocyte incl. zona visible, max 15 oocytes in group image |
| Pre-processing (all) | Step 1 strip alpha → 3 channels; 2 to tensor; 3 pad to square with a Faster R-CNN detector (ResNet50 FPN backbone, NMS; filters: score, small box, NMS); 4 crop to detected box; 5 optional U-Net segmentation (zona only / IZC only) |
| LWO detector tuning | fine-tuned on group-culture images; min box 10, NMS 0.08, score 0.86; retry with relaxed NMS 0.25 / score 0.4 (one box); extra filters: centre-inside-other-box, relative-size filter (0.5) |
| LWV model | `EUDC-1ND-1ZD-1ID-1I`; ensemble of 4 binary models (ResNet50 full, Zona ResNet50, IZC ResNet50 x2), MEDIAN voting, knowledge distillation (teachers DenseNet / ResNet); in production 30 May 2020 → |
| LWG model | `NP-SUMO-1FL-1FLD-1IL`; ensemble of 3 (DenseNet-161 full, ResNet-50 full distilled, IZC DenseNet-121), MAJORITY-MEAN voting; in production 15 May 2021 → |
| LWO model | `Full.R34.V1.32.30_Full.R50.V1.32.gen_Full.R34.V1.32.gen_Full.R50.V1.32.ce`; 4 binary models, MEAN voting; label = Grade 3+ blastocyst by Day 5/6; trained with FedAI (RecordAI teacher models, image 240 x 240, CPU) |
| Score display | each score shown as value out of 10 (viability, genetics, oocyte); embryo colour band; oocyte panel shows count, score, likely blastocysts (TS §Client Application) |
| Combined Score | `(2.4 * Genetics_Score + Viability_Score) / 3.4`, normalized 0.0–10.0 (TD-04 §Combined Score) |
| Morphological Categories | `Poor` if Viability ≤ 4.0; else `Good` if Combined ≥ 9.0; else `Fair` (TD-04) |
| Runtime | ensemble constituents run in parallel (AWS Lambda), combined in a Lambda Stepper function, result returned to the web server (TS §Computer Vision ML) |
| Update policy | models frozen per release, no continual learning; data selection WI-02, V&V WI-04, productionization WI-06 (TD-01, TS §Product Maintenance) |

## 4. Architecture, cloud services, interfaces (TD-01, TS, DD)
- **Component 1 – Web server**: Java Spring Boot app on Apache Tomcat, AWS EC2 managed by AWS Fargate; AWS SQS for async messaging; AWS RDS (Aurora, PostgreSQL) database. **Component 2 – Model server**: hardened EC2 container running Python code and models; AWS S3 for de-identified images; Glacier for archived logs. Invoicing service is a stand-alone part of Component 1.
- Other services: VPC, ECS, ECR, Fargate, CloudWatch, WAF, GuardDuty, email service, cloud messaging service (patient notifications), Aviatrix gateway for egress (CD).
- Data flow (name level): Browser → HTTPS → web server → S3 (de-identified image) + SQS message → model server → result → web server → database. Messages carry no personal data (TS §Organization of Services).
- Interfaces at name level: HTTPS browser ↔ web server (GET views, POST updates, CSRF tokens); SQS web ↔ model; SSH with key pairs for server access; AWS SDK (Java) and Boto3 (Python) to AWS; Presagen Connect ↔ web server over HTTPS; Management App CSV export; Query Tool (read-only SQL). Ports named: 443 (HTTPS), 80 (deployment inside AWS) (TD-01). No REST endpoint list in these documents.
- Sizing note: from version 1.0.37 the model task needs 1 vCPU / 4 GB; web and invoicing tasks 1 vCPU / 2 GB each (TS).
- Server regions (TS): Australia, Canada, France (EEA / Turkey), India, Japan, Singapore (Singapore, Hong Kong, Malaysia, Indonesia, Vietnam), United Kingdom, USA.
- Client requirements (TS): Chrome 87 / Firefox 83 / Edge 87 and above (IE11 listed), Windows 8 & 10, Mac OS 10.12+, 1366 x 768, 4 GB RAM, 1 Mbps, TLS (2048-bit); English in all environments, 21 EU languages in the EU environment.

## 5. Data entities (DD Rev.2, TS)
- Global data = the database (Aurora / PostgreSQL via RDS); temporary data = DTOs (list in DD §3.5, not detailed in the text extract).
- Every entity has a UUID; most are audited (HIPAA audit trail, row snapshots on change). Not audited: the audit records themselves, user tokens and the database version. The password blacklist (NIST common passwords) is kept apart.
- Business entities named across TS / TD / SR: Patient, Cycle, Assessment, Embryo, Oocyte, Clinic, Client, Distributor, Owner, User, Role / Permission, Invoice, Pricing, Tax Type, Country, Document (consents, agreements, user guides). Soft delete flag `deleted` on every table (never physically removed; a hard-deletion script exists). Full ERD = "PDPROJ-1-DD-LifeWhisperer-ERD" in Greenlight Guru (not provided).

## 6. OTS components with versions (TS-01 Rev.2)
| Group | Components (version) |
|---|---|
| Web | Java OpenJDK 19 · Tomcat 10.1.10 · Spring Boot 3.1.1 · Velocity 2.3 · Bootstrap 5.3.2 (multiselect 1.1.0, table 1.22.1) · Bootbox 6.0.0 · Lombok 1.18.28 · Fontawesome 6.4.0 · Amazon SDK 2.20.101 · jQuery 3.7.0 |
| Model server | Python 3.7.3 · Miniconda py312_24.1.2-0 (two environments: viability/genetics and oocytes) · PyYAML 6.0 |
| ML libs (LWV/LWG → LWO) | NumPy 1.17.3 → 1.21.5 · Pillow 6.2.1 → 9.0.1 · OpenCV 4.1.1.26 → 4.6.0.66 · scikit-image 0.16.2 → 0.19.3 · Torchvision 0.4.2 → 0.13.1 · PyTorch 1.3.1 → 1.12.1 · Boto3 1.10.2 → 1.26.9 (botocore 1.13.2 → 1.29.9) · BLAS 1.0 · Albumentations (listed) |
| AWS (release date / version) | SQS 27/07/2023 · RDS / Aurora PostgreSQL 15.4 (24/08/2023) · S3 / Glacier 20/02/2024 · VPC 20/02/2024 · ECS 05/03/2024 · ECR 15/05/2024 · Fargate 1.4.0 · CloudWatch 10/06/2024 · WAF 06/06/2024 |
- Differences inside the source: TS Rev.10 lists "Spring Boot 2.3.7" (§Frameworks) vs TS-01 "3.1.1"; SR says Java 19 and Python 3.7.3 (matches TS-01). Jenkins is listed as a CI SaaS entry (version not read).
- No end-user action on OTS; OTS tested as part of the whole product; new OTS release checked before each release (TS-01, PLAN-02).

## 7. Security controls (CD Rev.1, TS, TD-01) — no hosts / keys copied
| Area | Control |
|---|---|
| Authentication | unique user ID (email) + password; min 8 characters, NIST blacklist, lockout after 5 failed logins (reset mail unlocks); BCrypt hashes only; MFA for Owner / Distributor Admin |
| Session | cookie session token; automatic logout 30 minutes; GET for views, POST for updates, CSRF tokens |
| Authorization | role = set of entity permissions (read < write < delete, each level requires the lower); deny by default; least privilege; Owner roles cannot view patient data unencrypted |
| Transport / storage | HTTPS / TLS (min 2048-bit), AES-256 at rest (RDS, S3, Glacier), VPC endpoints, SSH + key pairs per server type, egress limited to whitelisted domains via gateway |
| Audit | every page view and change raises an audit event; Envers row snapshots; Event Logs page; CloudWatch logs |
| Detection / response | AWS GuardDuty, WAF, vulnerability scanning; security SLA: Critical fix ≤ 4 weeks, High ≤ 6, Medium ≤ 8; CBOM linked in the About panel |
| Code integrity | Git repositories on Bitbucket, no direct commit to master / release, two-step verification, signed / checked release XML with version; all updates through staging → production with risk-based testing |
| Privacy | de-identified images before model server; emails and notifications carry no PHI; HIPAA and GDPR alignment |

## 8. Release versions (RH Rev.9, Table 1; current log `release_3.0.1_log`)
Versions use `major.minor.incremental`. Model names: viability `EUDC-1ND-1ZD-1ID-1I` from 1.0.12, genetics `NP-SUMO-1FL-1FLD-1IL` from 2.0.5, oocyte model from 3.0.1.
| Version | Date | One line |
|---|---|---|
| 0.3.25 | 30/05/2019 | user-testing study build (bench testing) |
| 0.3.29 | 21/06/2019 | updated after user testing |
| 0.3.36 | 28/10/2019 | no major change; new viability model |
| 1.0.4 | 19/02/2020 | invoicing, user guide menu, admin portal, legal agreements, new confidence-score presentation |
| 1.0.12 | 30/05/2020 | updated Viability AI |
| 1.0.16 | 17/06/2020 | more countries, monthly invoicing, re-acceptance, free-period notices |
| 1.0.22 | 16/07/2020 | usage reports, Platform Agreement print |
| 1.0.24 | 07/08/2020 | more distributor support, MFA for super users |
| 1.0.32 | 10/10/2020 | Patient Informed Consent sheet, Patient Report |
| 1.0.36 | 11/12/2020 | password-reset token window, security changes |
| 1.0.43 | 08/02/2021 | data structure / layout prepared for genetics model |
| 2.0.5 | 15/05/2021 | multi-model support; genetics model added |
| 2.0.6 | 07/08/2021 | Management App administrative changes |
| 2.0.9 | 18/09/2021 | Management App changes for distributors |
| 2.0.14 | 18/12/2021 | user guide upload, free-period emails, patient reports, security |
| 2.0.19 | 30/04/2022 | Support Materials menu, image requirements shown, extra patient fields, consent split |
| 2.0.23 | 23/07/2022 | co-branded patient report, clinics per user, EU/UK transfer agreements in app |
| 2.0.24 | 04/11/2022 | distributor roles hidden from Patient / Cycle IDs in the Japanese production environment |
| 2.0.36 | 11/08/2023 | user-guide read check, undelete patients, label changes, image-count limits |
| 2.0.38 | 14/10/2023 | LWG (USA, non-medical-device) assessment type; Morphological Categories |
| 2.0.44 | 28/01/2024 | UI update; Minimum Payment / Subscription |
| 2.0.46 | 16/03/2024 | same as 2.0.44 plus fixes; EU languages tested / enabled |
| 3.0.1 | 23/08/2024 | oocyte assessment model; English; FISI references removed |
- Known anomaly (RH): segmentation output depends on hardware because the PyTorch deterministic mode is not set (CAPA.0018, judged low risk; fix planned with a newer PyTorch).

## 9. V&V approach (PLAN-02 Rev.3, TPLC Rev.4, PLAN-01)
- Every requirement spec has a verification / validation procedure; sub-systems verified before integration; validation = after user validation; full V&V required before Prototype → Production; in production a risk-based level per change.
- Verification: design review of all software, code inspection of all code, automated tests (unit, regression, integration, stress; subset at check-in, full set at release), coverage reports, release verification walk-through (not for every release), release "sanity" check by an experienced tester, help-file review, SOUP / OTS verification (documented, tested, new-release check before each release).
- AI modules (also Oocyte): pass / fail verification by code review, training-log evaluation and protocols WI-02 / WI-04 / WI-06; validation linked to user needs (performance, speed, safety).
- User validation: internal user testing and external user testing with a checklist per user requirement; release validation by a user representative.
- Life cycle phases (TPLC): Proof of Concept (no design control) → Planning → Prototype → Deployment → Production; requirements and traceability in Greenlight Guru (design history file, risk project RISKPROJ-2). Software safety class A (IEC 62304); standards named: ISO 13485, IEC 62304, ISO 14971, ISO 62366-1, ISO 14155, GDPR, HIPAA.
- Risk plan (RM-PLAN): severity 1–5 x frequency 1–5; score ≤ 6 = LOW (acceptable), above = HIGH (must be reduced); deliverables per phase from Planning to Market Release.

## 10. Compared with the software ASTEC uses

How ASTEC runs the scores: [image-intelligence system overview](../../../image-intelligence/knowledge/system-overview.md), [internal channels](../../../image-intelligence/knowledge/internal-channels.md).

| Topic | Old design (this page) | ASTEC software | Result |
|---|---|---|---|
| Score names | Viability, Genetics, Combined, Oocyte | viability, genetics, total (blastocyst) and oocyte scores | match |
| Combined score | (2.4 × Genetics + Viability) / 3.4, 0–10 | fixed weighted mean, genetics weighted higher | consistent; weights not stated on the ASTEC side |
| Score range | each shown out of 10 | not stated; -1 on error | not comparable |
| Oocyte model | separate oocyte environment (newer libraries) | oocyte score runs in the Engine (Python 3.10); blastocyst scores in the LifeWhisperer engine (Python 3.7) | partly: the documents give Python 3.7.3 for LWV / LWG and no version for the oocyte environment |
| Detection step | Faster R-CNN box (padding / crop) | result carries a bounding box | consistent |
| Image limits | oocyte ≥ 620 px, embryo ≥ 480 px, original (uncropped) images | image passed as is | no size check on the ASTEC side |
| Interface | cloud web app + message queue + object storage + model server | local LifeWhisperer module on the same PC, request queues from the Viewer, one CSV result line per request in `NN-lw.txt` | different: the old design is the cloud product |
| Morphological Categories | Good / Fair / Poor from Combined and Viability | not used | new information |

## Open points
- TD-02 Client Application (Rev.?) is referenced but not in the extracted set, so Client UI design outputs are missing (TD-01 §Related documents)
- Spring Boot version differs: 2.3.7 (TS Rev.10) vs 3.1.1 (TS-01 Rev.2) (TS §Frameworks, TS-01)
- Python version of the oocyte environment and the allowed upload file formats are not stated (TS-01, UR)
- The documents describe only the cloud product, not a local module. Whether the local module is a packaged copy of the model server: [Q-LW-001](../open-questions.md).
- TS Rev.10 contains an unresolved note ("has been completed and will be removed from the next revision") in the anomalies section, so the anomaly list may be stale (RH §Unresolved Anomalies)
