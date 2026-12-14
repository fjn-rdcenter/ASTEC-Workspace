---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PDPROJ-11-UR, doc:PDPROJ-11-SR, doc:PDPROJ-11-TS, doc:PDPROJ-11-TD-04, doc:PDPROJ-11-DD, doc:PDPROJ-11-CD, doc:PDPROJ-11-REG-1, doc:PDPROJ-11-UG-USA, user:quan-nm2@2026-11-18]
authority: vendor
---
# LW-EQ — Life Whisperer EQ (PDPROJ-11) requirements and technical design

Old design of the third-party Life Whisperer product (TechTransfer documents of Life Whisperer Diagnostics), reference only: the PL-BrSE classed the set as "old LW design, for reference" on 2026-11-18. Where it differs from the software ASTEC uses, the delivered software wins. How ASTEC runs LifeWhisperer: [image-intelligence system overview](../../../image-intelligence/knowledge/system-overview.md). Credentials, hosts, cloud account and bucket names, clinic names, people and addresses are not copied.
## 1. Document map
| Doc code | Title | Rev | Purpose (one line) |
|---|---|---|---|
| PDPROJ-11-UR | User Requirements Specification | Rev.0 | Product description, user types, environment, limitations for EQ Client + EQ Management apps |
| PDPROJ-11-SR | System Requirements Specification | Rev.0 | Cloud architecture, languages, roles / permission matrices, common UI behaviours (save, banner, audit, soft delete, screen types) |
| PDPROJ-11-TS | Technical Summary | Rev.1 | Technical-file overview: product info, UI pages, frameworks, AWS services, security, ML techniques |
| PDPROJ-11-TS-01 | OTS Software Components | Rev.0 | List of off-the-shelf software with manufacturer, version, suitability |
| PDPROJ-11-TD-01 | TD Shared Elements | Rev.0 | Common design: components, services, login / password, roles, banners, audit logs, soft delete, free period |
| PDPROJ-11-TD-02 | TD Client Application | Rev.1 (file title) | Design outputs of the client UI (see §6) |
| PDPROJ-11-TD-02 | TD EQ Client Application | Rev.0 | Same outline as above, titled "EQ Client Application" |
| PDPROJ-11-TD-03 | TD EQ Management Application | Rev.0 | Design outputs of the management UI (Admin Portal) |
| PDPROJ-11-TD-04 | TD AI | Rev.0 | Final AI algorithms: morphology score, genetics score, EQ score, morphology category |
| PDPROJ-11-DD | Data Design | Rev.0 | Data structures, DTOs, database description, audit rules |
| PDPROJ-11-CD | Cybersecurity Design and Documentation | Rev.0 | Security design controls (identify / protect, detect / respond / recover) |
| PDPROJ-11-CFU | Consent for Use | rev.0 | Patient-facing consent text for using LWEQ on embryo images |
| PDPROJ-11-REG-1 | US Non-Device Review | rev.0 | Argument that LWEQ is not a medical device in the USA |
| PDPROJ-11-UG-USA | User Guide (USA) | rev.0 | Instructions for use for the US edition |
| LifeWhispererEQ-ERDv2.0.30 | Entity Relationship Diagram (docx) | v2.0.30 | See §14 (no readable content) |

Also in the folder: `LW_PDPROJ-11-TS Technical Summary_Rev.1.csv` = one-row metadata record of the TS (doc id, title "Technical Summary", version field 0, classification "Record - Not Routed", category Specifications, status **Draft**, effective date N/A, links to the document-control system [MASKED host]; owner / author names not copied). It is not content.

## 2. What "EQ" is (UR §2; TD-04 §3)
- LWEQ = "Life Whisperer Embryo Quality": AI software assisting identification of good-quality IVF embryos from 2-D still images of blastocyst-stage embryos (day 5 post-insemination, standard optical light microscopy).
- Two aspects evaluated: (1) likely morphological quality (expansion grade, ICM grade, TE grade); (2) likely ploidy status, based on invasive PGT-A results. Together = combined morphologic + genetic assessment.
- Output: **EQ score 0.0–10.0** (10.0 = most likely good overall quality) used as a pre-screen for which embryos go to definitive PGT-A; plus a **Morphology Category** good / fair / poor correlated with SART reporting grades.
- Not a substitute for conventional evaluation; not diagnostic; confirmatory PGT-A expected on selected embryos; healthcare professional decides (UR §Limitations).
- GMDN / UDI: not applicable, "not a medical device" (UR; TS "Unique Device Identifier").
- Names: trade name Life Whisperer (incl. Life Whisperer Embryo Quality); alternates "Life Whisperer EQ application", "LWEQ" (TS §Product Names).

## 3. Users and environment (UR §2.4–2.6; TS)
| Side | User type | Notes |
|---|---|---|
| EQ Client Application | Embryologist | Manage patient / embryo info, run assessments |
| | Invoicing | Invoices and usage only; no patient / embryo data, no assessment |
| | Client Admin | Embryologist rights + add users, set roles, limit to clinics |
| EQ Management Application | Owner-level (Life Whisperer staff) | Accounting, support, sales, maintenance |
| | Distributor-level | Support, sales, admin for a region; roles Admin and Read Only |
- A user can hold several roles. Owner Admin = super user of the management app (TS §Permissions).
- Access via user-supplied computer / mobile device and browser; client app in lab or office, management app in company / distributor offices.
- Input limits: day-5 images before freezing or biopsy, still images, at least 480 x 480 px, uncompressed format or JPEG (UR); TS lists JPEG or PNG; whole embryo visible, focal plane on ICM.

## 4. Product components (SR §1; TD-01 §Component Breakdown; TS)
| Component | Content |
|---|---|
| EQ Client Application | Standard UI for clinics (patients, assessment, users, invoices, usage reports, help, about, profile) |
| EQ Management Application | Admin UI, internally also called "Admin Portal" (SR) |
| Web server | Java Spring Boot app on Apache Tomcat in an AWS EC2 container, managed by AWS Fargate |
| Model server | Hardened AWS EC2 running Python assessment models (OpenCV, PyTorch) |
| Messaging | AWS SQS, async between web server and model server |
| Database | Amazon RDS / Aurora, PostgreSQL-compatible: patient, user, embryo, clinic data |
| Storage | S3 for images stored de-identified before inference; Glacier for archived logs |
| Invoicing service | Stand-alone part of component 1, not connected to AI inference; own Fargate task |
| Network | VPC (HIPAA / GDPR oriented); browser port 443 HTTPS, port 80 inside AWS for deployment |
- Other AWS items named in TS: ECS, ECR, Fargate, CloudWatch, Lambda (parallel ensemble inference).
- Initial release 2.0.30 Fargate sizing: model task 1 vCPU / 4 GB; web app and invoicing app tasks 1 vCPU / 2 GB each (TS §AWS Fargate Configuration).
- Stack (SR, TS): Java 15, Python 3.5.4 (SR) —; Spring Boot 2.3.7 (Spring Security, Spring Data Envers, Liquibase), Velocity, Bootstrap 4 + table / multiselect, Bootbox, Fontawesome, jQuery; Miniconda, NumPy, OpenBLAS, Boto3, Pillow, OpenCV, scikit-image, PyYAML, Torchvision, PyTorch.
- Supported client environment (TS): English only; Chrome 87, Firefox 83, IE 11, Edge 87 and above; Windows 8 / 10, macOS 10.12+; min 1024 x 768, 4 GB memory, 1 GHz, 1 Mbps; 2048-bit SSL.

## 5. Common behaviour (SR §3; TD-01)
- Roles are collections of Read / Write / Delete permissions per entity; checked at every page and database operation; user without a role can only edit profile and open Help / About. Company hierarchy: Owners > Distributors > Clients.
- Save: mandatory-field highlight in red; success / failure banner on every login or save. Audit logs for login attempts, page views, user operations, database requests (HIPAA).
- Soft delete in client app (confirmation Yes / No, record flagged "deleted"); management app soft delete by Delete toggle then save, deleted rows shown red, only restore allowed; hard delete only in the management app. Export (CSV) only in management app.
- Screen types: client — pre-login form, in-application pages (header with logo, top menu, profile panel, patient info bar, notification banner), standard form / display / list, custom pages (Embryos, Add Embryo); management — top bar, side menu, breadcrumb, list, tabbed form / list, standalone form.
- Clinic **free period**: toggle plus end date (no more than 30 days ahead in the TD-01 example); free assessments are not invoiced and not in paid usage reports; "about to expire" and "expired" emails go to client users.
- Password rules: min 8 characters, NIST common-password blacklist; password emails depend on the Operator Group (TD-01).

## 6. Client / management app design outputs (TD-01, TD-02, TD-03)
| Doc | Main sections (headings only; screenshots not in the text) |
|---|---|
| TD-01 | Login page, password verification, reset / new password, roles and permissions, banners, audit logs, patient / user / embryo soft delete, browsers (Chrome, Firefox, Edge), save, clinic free period |
| TD-02 (Client) | About, profile, users list / add / edit, soft delete, top menu per role (Admin / Embryologist / Invoicing), notification banners (free period, agreement), patients list / search / add / edit, patient info bar, patient details + add-cycle dialog, assessment page (new cycle, embryo list, edit, search, sort, clinic Excel report), invoices, invoice details, help page, tax invoice PDF, usage reports, AI-related validations (file format / size, image axis, bounding box, unknown failure), embryo entry colour by confidence score and by status (transfer / freeze / discard), clinical notes, e-mail address update (3-step confirmation) |
| TD-03 (Management) | Top bar, side menu (restricted by role: Owner Admin, Distributor Admin, Distributor Read Only), clients, clinics, users, cycles + assessments tabs, invoice configuration, client invoices (overview / usage / taxes / PDF), distributor default pricing, pricing configuration and summary, all invoices, clinic assessment types, clinic usage report, event logs, owner invoice details; each list has filter and CSV export |
- TD-02: "Patient Reports" and dynamic User Guide links are stated as not available in the initial release; "Support Materials" menu is not shown in the EQ app.
- TS adds management pages: Owners, Distributors, Clients, Users, Invoices, Configuration Issues, Tax Types, Composite Tax Types, Countries, Event Logs, Sessions, Response Times, Query Tool (read-only SQL), Clinic Usage, Expiring Pricing, Documents (upload guides / policies / agreements shown in Help / About).
- The two TD-02 files differ in about 25 lines, all in document / component naming (TD-02 Rev.1 "Client Application" vs Rev.0 "EQ Client Application"); checked by diff.

## 7. AI model: inputs and outputs (TD-04 §3)
| Item | Content |
|---|---|
| Input | One image per embryo (see §3), alpha channel stripped, 3-channel |
| Pre-processing | tensor conversion; pad to square using Faster R-CNN bounding-box detection (ResNet50 FPN backbone); crop to box; optional U-Net segmentation (zona-only or intra-zonal cavity region) per constituent model |
| Morphology score | Ensemble of 4 binary deep-learning models (ResNet50-based, some distilled with DenseNet / ResNet teachers), median-based voting. Model file = the PDPROJ-1 "Viability" model `EUDC-1ND-1ZD-1ID-1I` (in production since 30 May 2020), used with a different intended purpose |
| Genetics score | Ensemble of 3 models (DenseNet-161, ResNet-50 distilled, IZC DenseNet-121), majority-mean voting. Model file = the PDPROJ-1 "Genetics" model `NP-SUMO-1FL-1FLD-1IL` (in production since 15 May 2021) |
| EQ score | `EQScore = (2.4*genetics_score + morphology_score)/3.4`, normalised to 0.0–10.0 |
| Morphology Category | morphology_score <= 4.0 → Poor; else EQScore >= 9.0 → Good; else Fair |
- Training hyper-parameters per model (learning rate, dropout, batch size, distillation alpha) are in TD-04 §3.3 / §4.3; not copied.
- Models are frozen per release; no continual learning (TD-01 §Major Constraints).
- User guide interpretation (UG-USA §5): score = confidence the embryo is good overall quality (high morphology and euploid) at day 5; not pregnancy / live-birth prediction, no mutation or sequencing information. Validation dataset (aggregate): 1,474 images from 23 IVF clinics in 6 countries (UG-USA §6.1).

## 8. Data design (DD §3)
- Global data = the database only (Java web part + Python model part). Temporary structures = DTOs wrapping DB entries (named list is in DD §3.3, not reproduced in the text extract beyond the intro).
- Database: Aurora PostgreSQL-compatible on Amazon RDS. Every entity has a UUID; most are audited (HIPAA audit trail).
- Not audited: the audit records, user tokens and the database version. The password blacklist (NIST common-password check) is kept apart.
- Entities named elsewhere in the EQ texts: patient, user, embryo, clinic, client, distributor, cycle, assessment, invoice (+ invoice configuration, taxes), pricing, tax types, countries, documents, event logs (TD-02, TD-03, TS). Full ERD is a separate image (§14).

## 9. OTS software (TS-01)
| Component | Manufacturer | Version |
|---|---|---|
| Java | Oracle | 15 |
| Tomcat | Apache | 8.5 |
| Python | Python Software Foundation | 3.7 |
| Docker | Docker, Inc. | 18.09.6 |
| Jenkins | (individual author named) | 2.293 |
| Aviatrix Secure Networking Platform | Aviatrix Systems | 011620 |
| Velocity | Apache | 2.0 |
| Bootbox | individual author | 5.1.3 |
| Amazon SDK | AWS | 2.5.21 |
| jQuery | individual author | 3.4.1 |
| OpenBLAS | individual author | 0.3.7 (BLAS 3.8.0) |
| Boto3 / botocore | AWS | 1.10.2 (botocore 1.13.2) |
| Pillow | PIL authors | 6.2.1 |
| OpenCV | Willow Garage / Itseez / Intel | 4.1.1 |
| PyYAML | authors | 5.1.2 (YAML 1.1) |
| PyTorch | PyTorch authors | 1.3.1 |
| Amazon RDS / Aurora | AWS | 2.3 (PostgreSQL 10.7) |
- Table above lists the items readable in the extract; the text states no OTS item is used for error control or messaging, all OTS are tested only as part of the whole product, versions are managed with the product release (TS-01 closing sections).

## 10. Security controls (CD)
| Area | Control (summary) |
|---|---|
| Authentication | Unique user id (e-mail) + password; BCrypt hashes only; min 8 chars, blacklist; lockout after 5 failed logins (reset e-mail unlocks) |
| Session | Cookie-based; automatic logout after 10 minutes (CD); session token on every request |
| Authorization | Layered roles (Embryologist, Admin, Invoicing, Privileged User); least privilege; "deny by default"; permission check on every resource |
| Privileged access | Central user management; formal request to the Security Officer; SSH with key pairs, different key per server type |
| Network | VPC, egress gateway allowing only whitelisted outbound domains, AWS Shield (DDoS), WAF in front of load balancer, VPC endpoints for AWS services |
| Crypto | TLS/SSL (2048-bit minimum), AES-256 at rest, CSRF tokens, NIST Suite B style algorithms |
| Integrity | Release only with version increment through development / staging / production / testing; no direct commits to master / release branches; automated deployment for fast security patches |
| Detect / log | Audit logs of all read / write access with before / after snapshots (Envers), encrypted at rest, archived; AWS GuardDuty; all AWS services with logging and encryption enabled |
| Response | Breach notification to users is not automated (staff inform by e-mail / phone); security issue SLA: critical 4 weeks, high 6 weeks, medium 8 weeks |
| Recovery | RDS replicated manually across availability zones; no offline version of the app; cybersecurity bill of materials (CBOM) not provided because LWEQ is non-medical software |
- Policies referenced (names only): POL-04, POL-06, POL-08, POL-09, POL-10, POL-13, POL-14, FRM-29-02, SOP-03-01.

## 11. US non-device position (REG-1; TS)
- Conclusion: LWEQ is **not a medical device in the USA** and not regulated under CLIA; it is a non-diagnostic test on a human cell / tissue product (embryo as HCT/P), released as non-medical software (REG-1 §3.4, §5.1; TS "Unique Device Identifier").
- Reasons stated: not for diagnosis or treatment of a person; genetic part is a non-invasive alternative to PGT (itself not a regulated device) used only as a pre-screen; morphology part mirrors manual grading; clinical benefit described as cost saving only; no existing FDA product code fits the intended use (REG-1 §5.2).
- Currently available only in the USA (TS §Regulatory Considerations). Design still refers to ISO 13485, IEC 62304, ISO 62366-1, ISO 14155 "while remaining a non-medical device" (TS §Standards).

## 12. Consent for Use (CFU)
- Patient consent for the clinic to use LWEQ on embryo images for choosing embryos for PGT-A; states no physical risk, algorithm not 100% accurate, not to be used to decide freezing / discarding, no outcome guarantee, liability release.

## 13. User guide outline (UG-USA)
1 General description · 2 Important (cryopreserve embryos after LWEQ evaluation as applicable) · 3 Software requirements (installation, input requirements, technical specs) · 4 Instructions for use (access, user types, top menu, symbols, patients, assessment, users, invoices, usage reports, profile) · 5 Interpretation of results · 6 Performance (EQ score correlation, morphology category vs SART) · 7 Data security · 8 Troubleshooting (support, error-message table: field entry, login / password, embryo analysis) · 9 Additional information (manufacturer, trademarks, revision history).
- Image provisions: not validated on thawed / biopsied, collapsed, multi-embryo or manipulated images; upload originals; image all embryos of a cohort at the same time on day 5 where possible.

## 14. ERD file
- `LifeWhispererEQ-ERDv2.0.30.txt` is empty. The docx has 9 small XML parts (document.xml about 3 KB) and no media, embedded-object or image part, so nothing readable. DD refers to the ERD as a ".png" file, which is not in the zip folder.

## 15. Differences from PDPROJ-1 (LW) — only as the EQ texts say
- Product: EQ = embryo-quality score (morphology + ploidy) for PGT-A pre-screening; EQ texts do not describe the viability use of PDPROJ-1 beyond reusing its models.
- Models: EQ morphology score reuses the PDPROJ-1 Viability model file and the genetics score reuses the PDPROJ-1 Genetics model file, with a different intended use (TD-04).
- Regulatory: US non-device, released as non-medical software (REG-1); no UDI.
- Apps: EQ names its UIs "EQ Client Application" and "EQ Management Application" (TD-02 Rev.0, TD-03 Rev.0); invoicing / free period / distributor pricing appear in EQ design.
- Release: initial EQ release version 2.0.30 (TS).

## Open points
- Python version differs: SR says 3.5.4, TS-01 lists 3.7 (SR §1; TS-01 §1)
- DD and TD-01 scope lines say "EQ Application Project (PDPROJ-1)" while other texts say PDPROJ-11 (DD §2; TD-01 §2)
- Input image format: UR says uncompressed format or JPEG; TS says JPEG or PNG (UR §2.6; TS §Technical Specifications)
- TD-02 exists as "Client Application Rev.1" and "EQ Client Application Rev.0" with near-identical content; which is current is unclear (TD-02)
- TS Rev.1 metadata marks status Draft with effective date N/A; TS clinical evaluation section is "TBA" (TS metadata csv; TS §Clinical Evaluation)
- Session timeout: CD states 10 minutes; TS defers to request type (no value in extract) (CD §3; TS §Sessions)
- Entity-level data model (ERD v2.0.30) and DTO list are not readable in the extract; only the DD intro text is covered (DD §3.3, §3.5; ERD file)
- Inference (medium): "v2.0.30" of the ERD matches the initial release 2.0.30 named in TS, so the ERD likely belongs to that release (TS §AWS Fargate Configuration; ERD file name)
