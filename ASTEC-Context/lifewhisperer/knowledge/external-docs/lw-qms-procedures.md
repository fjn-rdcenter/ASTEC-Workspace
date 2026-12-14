---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:SOP-01, doc:SOP-03-01, doc:SOP-03-02, doc:SOP-04, doc:SOP-21, doc:WI-01, doc:WI-04, doc:WI-05, user:quan-nm2@2026-11-18]
authority: vendor
---
# LW-QMS — Life Whisperer QMS procedures and forms

Old design of the third-party Life Whisperer product (TechTransfer documents of Life Whisperer Diagnostics), reference only: the PL-BrSE classed the set as "old LW design, for reference" on 2026-11-18. Where it differs from the software ASTEC uses, the delivered software wins. How ASTEC runs LifeWhisperer: [image-intelligence system overview](../../../image-intelligence/knowledge/system-overview.md). Credentials, hosts, cloud account and bucket names, clinic names, people and addresses are not copied.
## 1. Document map

| Code | Title | Rev | One-line purpose |
|---|---|---|---|
| SOP-01 | Document and Change Management | Rev.2 | Document control and record management (review / approval roles, retention matrix) |
| SOP-03-01 | Design and Development Procedure | Rev.4 | Design controls for SaMD: phases, deliverables, design review, AI development, design transfer |
| SOP-03-02 | Product Maintenance Procedure | Rev.2 | Production phase: monitoring, change order, significant change, versioning X.Y.Z |
| SOP-04 | Risk Management Procedure | Rev.4 | Risk process per ISO 14971:2019, IEC 62304, 21 CFR 820, EU MDR/IVDR |
| SOP-21 | Training Management | Rev.3 | Training requirements, effectiveness checks, retraining |
| WI-01 | Document and Change Management | Rev.10 | How documents and Change Orders are made in Greenlight Guru (GG); naming (Appendix A) |
| WI-02 | Software Installation Guide | Rev.1 | Software to install on new machines / for new hires |
| WI-04 | Code Task and Service Management | Rev.1 | Code, task, CI/CD, branching, release and deployment of the LW application |
| WI-05 | Software Release Management | Rev.5 | Release steps from analysis to deployment, documents to update, V&V cycle, design review |
| WI-21 | Training Management | Rev.3 | Training events / requirements in GG |
| FRM-04-01 | SaMD Risk Management Plan Form (Aug2021) | (no rev; date Aug2021) | Template of the Risk Management Plan |
| FRM-04-02 | Risk Management Report Form | rev.1 | Template of the Risk Management Report |
| FRM-21-01 | Position Description Template | Rev.3 | Template for job descriptions |

Common facts: QMS system = Greenlight Guru (GG); standards named: ISO 13485:2016, 21 CFR Part 820, IEC 62304:2006/A1:2015, ISO 14971:2019, EU MDR 2017/745 / IVDR 2018/746, MEDDEV 2.12-2 (PMCF).

## 2. Life-cycle phases and gates (SOP-03-01, SOP-03-02)

Phases (SOP-03-01 Table 1) and deliverables (Table 2):

| Phase | Purpose | Main deliverables (summary) |
|---|---|---|
| Proof of Concept | Feasibility research before formal requirements | none |
| Planning | Scope, user needs, design inputs | Risk Management Plan, hazard analysis; Project Plan (with Product Description, Development, Quality, Regulatory, Clinical Evaluation, Software Maintenance plans); design review |
| Prototype | Design outputs, verification, validation | Design Outputs / transfer, Design Verification Plan + report, Design Validation Plan + report, risk evaluation / control / residual risk, Risk Management Report, regulatory submissions as needed; design review |
| Deployment | Post-release V&V | Post-release V&V report(s) |
| Production | Launch, design changes | Production / post-production risk management, PMCF report(s), design changes, post-market surveillance report(s), regulatory clearances |

- Gates: formal Design Reviews at the end of Planning and Prototype (extra reviews per Project Plan); attendees = affected functions + an independent reviewer; recorded in GG (FRM-03-04 Planning, FRM-03-05 Prototype End of Phase Review templates) (SOP-03-01 §Design Review).
- Life-cycle model: agile; features tracked in a design-control traceability matrix in GG; details per Project Plan (SOP-03-01).
- SaMD term → design control mapping (Table 3): User Requirements = User Needs; System / Software Requirements Specification = Design Inputs; architectural / detailed design = Design Outputs; unit and integration testing = Design Verification; system testing = Design Validation; Software Release = Design Transfer.
- Traceability links: User Need ↔ Design Input ↔ Design Output ↔ Verification (to Inputs); Validation (to User Needs). Many-to-many allowed.
- AI development (SOP-03-01): product-specific work instructions: Data Selection Protocol, AI Model Training, AI Model (Production) Verification and Validation Protocol, AI Model Productionization Protocol; AI projects and repositories separate from software ones.
- Design transfer: code commit to Jira-linked branch → push → pull request → usually 2 peer reviewers → approve → merge; commit messages become the release notes of the pull request. Outputs feed the Device Master Record (SOP-09). Review checklist: functionality, code documentation, Confluence documentation, design, code style, testing, formatting.
- Production phase (SOP-03-02): monitoring (vigilance, post-market feedback in a per-product Jira helpdesk, PMCF generally every 2 years, load / stress / soak testing, audits, annual management review, literature review about every 2 years) → Initiation → Change Order → risk assessment → significant-change decision.
- Change Order review (SOP-03-02): considers risk assessment, V&V impact, regulatory impact, training impact; approved at least by managers responsible for development, quality, regulatory. Significant change = could affect safety or effectiveness; regional guidance named: EU MDCG 2020-3, US FDA 510(k) software guidance.

## 3. Document numbering scheme (WI-01 Appendix A; SOP-01)

| Type | Pattern | Example given |
|---|---|---|
| SOP | `SOP-XX` (sequential from 01) | SOP-01 |
| Work Instruction | `WI-XX` | WI-01 |
| Policy / data-protection doc | `POL-XX`, `GDP-XX` | POL-01, GDP-01 |
| Form / template of an SOP or WI | `FRM-XX-YY` (XX = SOP/WI no., YY = sequence); executed yearly: `FRM-XX-YY-ZZZZ` (ZZZZ = year) | FRM-21-01 |
| Management review minutes | `MRM-XXXX-YY` | MRM-2021-01 |
| Internal audit | `IA-YYYY-ZZ` (ZZ = start month) | (pattern only) |
| Supplier assessment | `FRM-05-XX-YYYY-ZZ` | (pattern only) |
| Study report | `SR-XXX` | (pattern only) |
| Historical records | `LW-HIST-XXXX` or legacy `D.XXX` | (pattern only) |
| GG-generated records | `CO`, `CF`, `NC`, `CAPA`, `AUDIT`, `TRN`, `TASK-XX` | CO-3 (Change Order numbering start can be set, e.g. CO-100) |
| Project documents | `PDPROJ-<n>-<suffix>` (n = GG project number) | PDPROJ-1-PLAN-01 |
| Release records | `DMR-X.Y.Z`, `DHF-X.Y.Z` (Design History File; WI-05 names the printed DHF `PDPROJ-X-DHF_Rev.Y`), `Zephyr-X.Y.Z-AAA` | (pattern) |
| Risk project | `RISKPROJ-<n>` (paired with PDPROJ, e.g. RISKPROJ-2) | RISKPROJ-2 |

PDPROJ suffixes listed in WI-01: PLAN (Project Plan; `-PLAN-01`, `-PLAN-02` in other files of the set), RM-PLAN, RM-RPT (contains Benefit-Risk Analysis), TS / TS-01 (Technical Summary / OTS components), UR, SR, TD / TD-01..04 (Technical Design Specifications), DD (Data Design), UG-<language>, WI-XX (product work instructions), CD (Cybersecurity Design), CBOM (Cyber Bill of Materials), RH (Revision History Log), TPLC (Total Product Life Cycle), PMCF, PMS, CEP, CER, PIC-XX, REG-X (regulatory docs, from -1), CFU, CSP (clinical study protocol), PB-XX (publication; `PDPROJ-A-PB-XX`).

Document classifications in GG (WI-01): Policy – Routed; Procedure – Routed; Work Form – Routed; Work Instruction – Routed; Record – Routed; Record – Not Routed; Reference Only – Not Routed. All routed types except "Record – Routed" go through a Change Order. Impact levels of a Change Order: Minor / Major / Critical (Priority is time-based only). Document and Change Order flow: create → classify → add to Change Order → evaluation (in-app or form) → routing / review (reject returns to draft) → approved → published by Document Control (immediate or scheduled). Required role approvals per classification: table in SOP-01 §Procedure (Policy, Procedure, Form / Template, Work Instruction, Record).

## 4. Document control and records (SOP-01)
- Purpose: document control and record management for the whole QMS (internal and external-origin documents, DOEO).
- Training must be completed before the effective date (SOP-21); obsolete medical-device document copies kept at least 10 years.
- Good documentation practices: legible, black or blue ink, single-line correction with date / initials, unused fields "N/A".
- Appendix A (Quality Records Matrix): master = electronic record in GG for DHF, Risk Management File, DMR, DHR, regulatory submissions, technical files, complaints, adverse events, recall records. Retention examples: DHF / RMF / DMR "Life of Product (EU: 10 years after last device placed on market)"; purchase orders 7 years; sales orders 10 years; supplier evaluations 10 years; Change Orders and CAPAs "Life of Company"; job descriptions and completed training records 10 years.

## 5. Release and versioning rules (SOP-03-02, WI-04, WI-05)

| Item | Rule | Ref |
|---|---|---|
| Version format | `X.Y.Z`: X = significant changes (e.g. new intended purpose functionality); Y = non-significant Major changes (e.g. substantial UI update); Z = all other (updates, admin, bug fixes) | SOP-03-02 §Initiation |
| Major change | substantial / multi-part change, or small change needed for continued safe use → Change Order in GG; new product vs change needs regulatory consultation | SOP-03-02 |
| Release steps (WI-05) | Analysis / definition / design → Task creation → Software development → Documentation updates → Verification testing (V&V) → Change management → Design review → Deployment (agile, not strictly sequential) | WI-05 §Overview |
| Approval before development | CEO / CSO / CTO and the Regulatory Manager (roles) | WI-05 §1 |
| Jira ticket types | Epic, Story, Dev Task, Gen Task (no-code), Bug, Suggestion, Test (Zephyr). Story statuses: New → Functional Requirements → Ready for Development → Development → BA Verification → Demo → QA → Complete (Fix Version = release number) | WI-05 §2 |
| V&V | Smoke tests first (simplified positive path), then comprehensive tests per role; statuses WIP / PASS / FAIL / BLOCKED; new release restarts a cycle; unfixed bugs judged by Risk Acceptability Matrix and listed in a Known Bugs document referenced in PDPROJ-X-RH; AI module V&V handled by manual work instructions | WI-05 §3 |
| Test cycle complete | all cases executed, none blocked, unfixed failures justified; Final Report exported (HTML → PDF) into Release Design Review | WI-05 |
| Change management | distributor notified at least 30 days before release (contract); release notes approved by executive team, sent at least 1 week before production deployment | WI-05 §Change Management |
| Design review for release | Change Order "Documents for Life Whisperer Software Release <no>", Risk Review (RR) with residual risks, Design Review "Software Release <no>" with an independent reviewer; DHF printed as PDF into the Change Order | WI-05 §Design Review |
| Deployment timing | outside working hours over the weekend | WI-05 §Release Deployment |
| Documents updated per release | design controls, risk matrix, Zephyr tests, TD-01 / TD-02 / TD-03, SR, TS, RH, CBOM, DMR index, DHF, release log, user guides (client guide version listed as "user guide version (software version)") | WI-05 §5 |

Code / branch rules (WI-04, SOP-03-01): `master` = development branch; no direct commits to `master` or `release` (central rule + local pre-commit hook); branches named after Jira tasks; feature branch with task sub-branches when spanning tasks; pull request + code review; rebase on master before PR. Release: create `release-<version>` branch, merge master, check Jira tickets are "Ready for Release", run version script from branch name, build and test in a container, tag with version, pull request into `release`, set next snapshot version, rename Jira "LATEST" release and mark released, clone Zephyr cycle. On merge into `release` Jenkins builds, stores the artifact in AWS S3 and deploys to staging; production deployment by a Jenkins job with version selection, with a production database backup first. Emergency release: temporary branch from the release tag (strongly discouraged), fix patched into master. Single version stream; each region has a separate deployment kept at the same version. Rollback section exists (not summarised). Data anonymisation: Jenkins job + AWS Lambda function per production environment (structure only).

## 6. Tools named (products only)

| Area | Tools |
|---|---|
| QMS / document, change, risk, training, DHF | Greenlight Guru (GG) |
| Task / helpdesk / test | Jira (projects, per-product helpdesk), Zephyr plugin (tests), Confluence (older QMS space; deprecated by migration to GG) |
| Code | Bitbucket (git), repositories: main AI repo "ember"; client / management apps "PresagenMedicalDeliveryApp"; a Devops repository for deployment scripts; local git hooks |
| CI / CD | Jenkins (with Maven, Groovy, S3 / Elastic Beanstalk / Google login plugins, Nginx reverse proxy with Let's Encrypt), Docker, AWS (EC2, ECS, ECR, S3, RDS, Lambda, VPC) |
| Storage / backup | AWS encrypted buckets; Dropbox (records, backups) |
| Comms / access | Gmail (G Suite) accounts, Slack, Authy (2FA), KeePass (password files, kept on Dropbox) |
| Analysis / design | PlantUML, Visio, Balsamiq Wireframes, Paint.net; deprecated: Diagrams.net, Web Sequence Diagrams |
| Developer machines (WI-02) | Veracrypt, Notepad++, Node 8.10.0, 7Zip, KeePass, Putty tools, FileZilla, Git / Tortoise Git, Postgres, Anaconda Python, Django, VSCode, Java JDK 19, Maven 3.8.1, Eclipse JEE, Project Lombok, P4Merge, Intel PyTorch (Python 3.6) |

## 7. WI-02 Software Installation Guide (outline only)
Sections in order: Purpose (general list; product-specific list is in the Technical Summary) → General Software → General Software Development → Python-specific → Java-specific → Intel PyTorch on a new AWS Ubuntu server (machine image, build libraries, separate Anaconda, Python 3.6 virtual env, remaining packages) → Model Monitor setup (Postgres, Anaconda, Visual C++ build tools, Redis for production only, local database restored from a shared backup, Django install and upgrade to Python 3.8 / Django 3.1.7, connection pooling, dev-mode variables, development server) → Passwords (KeePass, group and personal `.kdbx` files on Dropbox, access password asked from a team member). Hosts, accounts and secrets are not copied: `[MASKED host]`, `[MASKED]`.

## 8. Risk management (SOP-04, FRM-04-01, FRM-04-02)
- Process: Risk Management Plan → risk analysis (hazard → foreseeable event → hazardous situation → harm) → risk evaluation → risk control (priority: inherently safe design, protective measures, information for safety / training) → control verification → residual risk → overall residual risk → Risk Management Report → production / post-production review; all kept in the living Risk Management File (RMF) in GG. Risk controls feed back into User Needs, Design Inputs / Outputs, Verification, Validation.
- Risk Acceptability Matrix in GG: grid 3x3, 4x4 or 5x5 chosen by the Risk Manager; overall risk = severity x frequency; "Low" = at or below a threshold set in the project plan (PDPROJ-#-RM-PLAN), "Medium" / "High" need mitigation or Benefit / Risk Analysis (BRA); EU MDR / IVDR: all risks reduced as far as possible, BRA for all risk levels for EU-compliant devices.
- Severity ratings: 5 Critical, 4 Major, 3 Serious, 2 Minor, 1 Negligible. Frequency ratings: 5 Frequent, 4 Probable, 3 Occasional, 2 Remote, 1 Improbable. Probability scale (SOP-04 and FRM-04-01): Frequent 1 in 100, Probable 1 in 1,000, Occasional 1 in 10,000, Remote 1 in 100,000, Improbable 1 in 1,000,000.
- Software safety class (FRM-04-01, IEC 62304): Class A = no injury possible; Class B = non-serious injury possible; Class C = death or serious injury possible; class per product stated in the plan.
- FRM-04-01 deliverables by phase: Planning (Risk Management Plan); User Needs and Design Input (system risk analysis); Design Output (risk evaluation / assessment); Design Verification and Validation (risk control, residual risk acceptance; report at validation); Market Release (production / post-production management, revised report).
- FRM-04-02 sections: Overview, Risk Management Plan review, Overall Residual Risk, Benefit / Risk Analysis, Production and Post-Production Risk (sources: non-conformances, CAPAs, internal audits, complaints, customer feedback, change orders, competitor review via FDA MAUDE / EUDAMED). Post-market plans: PDPROJ-#-PMS, PDPROJ-#-PMCF.
- Related items named: WI-03 Risk Management Work Instruction (not in this set).

## 9. Training (SOP-21, WI-21, FRM-21-01)
- SOP-21: job descriptions on FRM-21-01; training matrix FRM-21-02; record FRM-21-03; quiz FRM-21-04; schedule FRM-21-05; effectiveness check proportional to risk (read and understand, quiz, observation, classroom, survey); events at least annually; retraining on major material updates and on major software releases (UI / user-facing functions).
- WI-21: Training Requirement → Training Event in GG (title, description, method, trainer, completion method "Train in Greenlight Guru" or "Upload Evidence", optional attachment and trainer approval; quiz passing score usually 75%); documents must be Published or Scheduled to activate; statuses include Plan → Activate → Complete.
- FRM-21-01 layout: position header fields, summary, responsibilities (3–8 duties), relationships, authority levels, qualifications, working conditions, physical requirements, special conditions, acknowledgement.

## Open points
- Documents referenced but not in this set: SOP-02, SOP-09, SOP-11, SOP-13, SOP-20, SOP-22, SOP-23, SOP-27, WI-03, FRM-03-01..05, FRM-21-02..05, FRM-28-01, POL-xx, QSD-003 (SOP-03-01 §Related items; SOP-03-02; WI-01 App. A)
- Branch / repository names and deployment names in WI-04 / SOP-03-01 may be outdated; WI-04 describes Confluence and Jenkins setup that other text calls deprecated or replaced (Confluence content "migrated to GG"). Not checked against the current software (WI-05 §1, WI-04)
- Terminology differs between documents: SOP-04 lists FRM-04-02 as "Risk Management Report Template", file title is "Risk Management Report Form"; WI-05 cites SOP-03-01 section numbers (6.3, 6.7–6.10, 6.19, 6.23) that were not checked against Rev.4 numbering (SOP-04 §Related items; WI-05)
- Risk threshold value for "Low" is not stated in SOP-04 (defined per project plan); risk class actually used by the LW product is not in this set. Inference (medium): see project RM-PLAN files in the same zip (SOP-04 §Creating the Risk Acceptability Matrix)
- FRM-04-01 file name carries "Aug2021" and no Rev number (FRM-04-01)
