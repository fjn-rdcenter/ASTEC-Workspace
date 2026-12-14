---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PDPROJ-1-UG-EN, doc:PDPROJ-1-CC-LWG, doc:PDPROJ-1-PMCF, doc:PDPROJ-1-REG-5, doc:PDPROJ-1-REG-6, doc:PDPROJ-1-REG-15, user:quan-nm2@2026-11-18]
authority: vendor
---
# LW-REG — Life Whisperer user guides, claims and regulatory documents

Old design of the third-party Life Whisperer product (TechTransfer documents of Life Whisperer Diagnostics), reference only: the PL-BrSE classed the set as "old LW design, for reference" on 2026-11-18. Where it differs from the software ASTEC uses, the delivered software wins. How ASTEC runs LifeWhisperer: [image-intelligence system overview](../../../image-intelligence/knowledge/system-overview.md). Credentials, hosts, cloud account and bucket names, clinic names, people and addresses are not copied.
## 1. Document table
| Doc code | Title | Rev | Purpose (one line) |
|---|---|---|---|
| PDPROJ-1-UG-EN | Life Whisperer User Guide (EN) | rev.10 - V3.0 (22 Aug 2024; software version 3.0.1) | Main user guide: intended purpose, warnings, screens, score meaning, clinical performance |
| PDPROJ-1-UG-ID | User guide, Indonesian | rev.2 | Language edition (embryo apps only) |
| PDPROJ-1-UG-NO | User guide, Norwegian | rev.2 | Language edition (embryo apps only) |
| PDPROJ-1-CFU-LWG | Consent for Use - Life Whisperer Genetics | rev.0 | Patient consent text for LWG use |
| PDPROJ-1-CC-LWG | Controlled claims list for Life Whisperer Genetics | rev.0 | Allowed claims, evidence, alternative wording, footnotes |
| PDPROJ-1-PMCF | Post-Market Clinical Follow-Up Plan | rev.7 | Plan for collecting / evaluating post-market clinical data (MDR) |
| PDPROJ-1-REG-5 | AI Terminology Justification (note to file) | rev.0 | Why "AI-based" wording is replaced by "AI software" / "AI" |
| PDPROJ-1-REG-6 | VN Regulatory Evaluation | rev.0 | Vietnam medical equipment + data protection status |
| PDPROJ-1-REG-8 | Regulatory Assessment Memo, Release 2.0.23 | no rev stated | Impact assessment of release 2.0.23 |
| PDPROJ-1-REG-9 | Regulatory Assessment Memo, Release 2.0.24 | no rev stated | Impact assessment of release 2.0.24 (Japan) |
| PDPROJ-1-REG-15 | JP Regulatory Evaluation | rev.0 | Japan medical-device classification status |

Product family named in these documents: Life Whisperer Oocytes (LWO), Life Whisperer Genetics (LWG), Life Whisperer Viability (LWV); one cloud web platform with 1 oocyte app + 2 embryo apps.

## 2. PDPROJ-1-UG-EN rev.10 — user guide
Section list (11 chapters): 1 Intended purpose · 2 Contraindications · 3 General description · 4 Warnings and precautions (4.1 warnings, 4.2 precautions per oocyte / embryo, 4.3 adverse reactions) · 5 Software requirements · 6 Instructions for use · 7 Interpretation of results · 8 Troubleshooting (error-message table) · 9 Cybersecurity · 10 Clinical performance evaluation · 11 Additional information (manufacturer / importer, distributors, local representatives, trademarks, copyright, document version).

### 2.1 Intended use (UG-EN §1, §3)
| App | Intended purpose |
|---|---|
| LWO | Assess oocyte images; information for evaluating likely IVF outcomes and planning additional IVF cycles |
| LWG / LWV | Assess embryo images; clinical decision support to aid embryo selection during IVF |
- Clinical decision support only; decisions combine other clinical information, other evaluation methods and the user's expert opinion (§3).
- Contraindications: "no contraindications" (§2).
- Region-specific: users choose assessment type(s) per commercial availability and regional regulatory approval status (§3, §6.1.1).
- AI algorithms are locked and do not learn continuously through clinical use (§3).
- Pipeline: computer-vision preparation (identify / crop each oocyte or embryo) → validated AI (ensemble of deep learning methods) → score (§3).

### 2.2 Scores (UG-EN §3, §7)
| Score | Range | Meaning | Defined outcome |
|---|---|---|---|
| Oocytes Score (LWO) | 0.0–10.0 per oocyte | Likelihood of forming a usable blastocyst (0.0 least, 10.0 most likely) | Usable blastocyst = expansion grade 3 or above by Day 5 / Day 6 after ICSI |
| Genetics Score (LWG) | 0.0–10.0 per embryo | Confidence in likelihood of euploidy | Euploid per conventional PGT-A (≤30% aneuploid load, §7); 46 chromosomes (§3) |
| Viability Score (LWV) | 0.0–10.0 per embryo | Confidence in likelihood of clinical pregnancy | At least one foetal heartbeat at first ultrasound ~6 weeks post-transfer |
- Scores near 10 = more confident positive; near 0 = more confident negative; around 5 = low confidence (§7).
- LWO also gives, per image and per cycle: oocytes detected, average score, estimated number of usable blastocysts (§6.3.2).
- Embryo results show colour bands matching "score categories defined in the Patient Report" (§6.3.3); the category names / thresholds are not in the extract read. Clinical-performance score brackets: LWO 0.0–2.4 … 9.5–10.0; LWG 0.0–2.4 … 9.0–10.0 (§10).

### 2.3 Warnings and precautions (UG-EN §4)
- General: use only as directed; no user modification of software; read the whole guide first; only qualified IVF-trained healthcare professionals; verify oocyte / embryo identity by lab SOP, not only by on-screen patient info.
- Images: original images only, no rotate / crop / enlarge / third-party edit; images below minimum size are not processed.
- LWO: only denuded metaphase II oocytes, before freezing / insemination; not for metaphase I or cumulus-oocyte complexes; max 15 oocytes per group-culture image; score does not predict pregnancy / live birth; not a substitute for standard evaluation; inseminate or cryopreserve all oocytes after evaluation.
- LWG / LWV: only single Day 5 blastocyst images before freezing / biopsy; thawed or biopsied embryos not validated; collapsed embryos not evaluated; one embryo per image; not a substitute for morphological evaluation or PGT-A; LWG is not a substitute for prenatal testing and gives no PGT-M / PGT-SR or chromosome-specific information; LWV score is not live-birth likelihood and ignores patient-specific medical factors; not sole basis for selection; cryopreserve unused embryos.
- Adverse reactions: none directly related to use; main clinical risk = false positives / false negatives (mitigated by "not sole decision basis"); serious incidents reported to manufacturer (and, in EU, to the competent authority) (§4.3).

### 2.4 Input and technical requirements (UG-EN §5)
| Item | LWO | LWG / LWV |
|---|---|---|
| Format | uncompressed or JPEG | same |
| Min image size | 620 x 620 px | 480 x 480 px |
| Min object size | oocyte 180 x 180 px, whole oocyte incl. zona visible | embryo 84 x 84 px, whole embryo visible, focus on inner cell mass |
| Image type | still 2D, optical light microscopy, free-floating oocytes | still 2D, Day 5 |
- Cloud web software, no installation; browsers equivalent to Chrome 64 / Firefox 58 / Edge 42 or above (§5.1); technical-spec table lists Chrome 87 / Firefox 83 / Edge 87+, Windows 8 & 10, Mac OSX 10.12+, 1366 x 768, 4 GB RAM, 1 Mbps, 2048-bit SSL, English UI (§5.3). Both browser versions appear in the guide.
- Region-specific access URLs are listed in §6.1.2 (not copied; `[MASKED host]`); several regions share one server URL.

### 2.5 User workflow (UG-EN §6)
| Step | Screen / action |
|---|---|
| 1 | Login (email + password; first login forces password change, min 8 chars; user policies accepted on first login; after 5 failed attempts a reset link is sent) |
| 2 | Patient List → select / add patient (required: clinic, patient ID, date of birth; confirmation that signed Patient Informed Consent + Privacy Notice are stored) |
| 3 | Patient Cycles → select or create a cycle |
| 4 | Assessment page: tab Oocyte or Embryo; for embryos tick Genetics and / or Viability; drag-and-drop images; assessment runs automatically on upload |
| 5 | Results panels per image / embryo; embryo expanded panel to record embryo info and decision (transferred / frozen / discarded); delete entries; Cycle Summary |
| 6 | Reports: Patient Report (PDF) and Clinic Excel Report, per cycle or all cycles |
- User roles (any combination): Embryologist (patient + image access), Admin (user management, clinic access), Invoicing (invoices and usage reports only, no patient data) (§6.1.3).
- Extra images may be added to a cycle for 3 days after the first analysis; running a second embryo assessment type re-analyses all existing embryo images (§6.3.1).
- Other menus: Users (Admin), Invoices, Usage Reports, Support Materials, Help, About, Profile, language selection, email update / password reset (§6.5).

### 2.6 Clinical performance summary (UG-EN §10, aggregate only)
| App | Dataset (aggregate) | Headline figures stated |
|---|---|---|
| LWO | 10,677 images of 10,910 MII oocytes, 8 clinics / 6 countries; blind test 3,842 images / 4,075 oocytes | AUC up to 0.65; sensitivity 83–88%, specificity 26–36%; usable blastocysts 22% (lowest bracket) to 66% (highest) |
| LWG | 5,050 images, 5 US clinics; blind test 1,001 images (64.5% euploid) | sensitivity 74.6%, accuracy 65.3%; euploid 38% → 76% across brackets; top-ranked embryo euploid in 82.4% of simulated cohorts |
| LWV | 3,900 images, 16 clinics / 5 countries; blind test 1,161 images | figures not read here |
- §10.4 covers combined LWG + LWV use (not read).

## 3. UG-ID rev.2 and UG-NO rev.2 (structure only)
| Doc | Language | Rev | Structure vs UG-EN rev.10 |
|---|---|---|---|
| UG-ID | Indonesian | rev.2 | Same 11-chapter skeleton, but embryo assessment only: no oocyte sub-sections; §10 lists Viability, Genetics, combined use; chapters shorter (about 33 pages vs 36); TOC lines for 6.3 "Penilaian Embrio" only |
| UG-NO | Norwegian | rev.2 | Same as UG-ID: 11 chapters, embryo only, same §10 sub-sections |
- Both lack the LWO content of UG-EN, so they do not match UG-EN fully (older generation of the guide). Content not summarised.

## 4. PDPROJ-1-CFU-LWG rev.0 — consent for use (LWG)
- Patient-facing consent for the clinic to use LWG on embryo images; structure: what LWG is · benefits · risks · other information · contact · signature page (fields only, blank).
- Key stated points: LWG is not a diagnostic test and "not classified as a medical device" (stated in the text); non-invasive alternative to PGT-A, results immediate; gives a 0–10 score correlating with euploidy likelihood, not sequencing.
- Stated limits: not sole basis for embryo selection; not for deciding which embryos to freeze or discard; not for specific diseases or mutations; not a replacement for prenatal tests.
- Liability: consent includes release of liability of the manufacturer, affiliates and distributors for unsuccessful outcomes.
- Figures quoted in the text: 76% vs 38% euploid (high vs low score); 82% euploid selection per cycle; ~10% shorter time to pregnancy; marked as simulated-cohort analyses, not a clinical trial.

## 5. PDPROJ-1-CC-LWG rev.0 — controlled claims (LWG)
Table columns: Claim · Evidence · Alternative wording · Notes. Two groups: clinical claims, general claims. Evidence = published papers (Diakiw 2022a / 2022b, Storr 2017, VerMilyea 2020), "LWG supplementary study report", PDPROJ-1-UR / UG / TS, SR-002, FRM-30-25 (LWG patient report).

| Claim topic (allowed with rules) | Rule / footnote |
|---|---|
| Selects a euploid embryo in over 80% of cohorts | Footnote: simulated cohort ranking, base euploidy ~55–65% |
| ~25% better than random; up to 20% better than conventional morphological grading (euploid selection) | same footnote |
| Very high score twice as likely euploid (76% vs 38%) | "genetically normal" must not stand alone; define as "having the correct number of chromosomes" |
| Time to pregnancy ~15% less vs random, up to 12% vs grading; pregnancy rate up to +10% | footnote: simulated cohort, base pregnancy rate ~45–55% |
| Time to live birth ~20% less vs random, up to 14% vs grading; live birth rate up to +10% | footnote: simulated cohort, base birth rate ~35–45% |
| Very high score ~1.5x clinical pregnancy (58% vs 36%) and ~2x live birth (40% vs 22%) | quoted likelihoods are the alternative wording |
| Correlates with mosaicism; standardises evaluation; Morphology Category results correlate with recognised grading systems (SART, ASEBIR) | wording as listed |
| General: evaluates likelihood of euploidy; helps select embryo for transfer; pre-screen for PGT-A; non-invasive; instant; single 2D image; blastocyst stage; works on microscope and time-lapse images; accessible; easy to use; built on >15,000 images; AI technologies | do not use the term "agnostic"; "low cost" note cites ~$200–300 per use; feature-detection claim notes unpublished work |
- Not allowed (as stated or implied by notes): "genetically normal" in isolation; "agnostic"; claims without the listed footnote. No explicit "prohibited claims" list exists; Inference (high): disallowed = anything outside this table.

## 6. PDPROJ-1-PMCF rev.7 — post-market clinical follow-up plan (method only)
- Sections: Purpose · Scope (standards: EN ISO 13485, 14971, 62304; guidance MEDDEV 2.12/2 rev.2, MDCG 2020-7 / 2020-8) · Responsibility · Plan: product description, activities (user surveys; published clinical data via PubMed search "Life Whisperer"; post-market clinical data: sales summary, LWO / LWG / LWV performance analyses, other analyses) · equivalent / similar devices · impact on technical documentation.
- Timing: conducted and CER updated at least every 3 years, or when reportable events / significant risks arise; schedule table totals 14 weeks (surveys 3, literature 1, post-market data 3, equivalent devices 1, PMS report 4, CER update 2).
- Method: performance via ROC-AUC, binary metrics, score brackets, simulated cohort ranking (LWG euploid ranking; LWV time to pregnancy); datasets evaluable at ≥100 images, balanced ~1:1 for LWO, with class balancing rule; datasets must keep failed-insemination / non-blastocyst cases (~20%).
- Product data: EU MDR Class I, Rule 11 (Annex VIII); CND code Z12080282; not a novel product.
- Outputs: PMCF report (FRM-23-05-XX) → CER (PDPROJ-1-CER); emergent risks go to PMS report (FRM-23-02-XX), compared with RISKPROJ-2 / SOP-04.

## 7. Regulatory notes
### 7.1 REG-5 AI terminology (rev.0)
- Issue: documents said "AI-based analysis" / "AI-based algorithms". Company legal team defined "AI-based" as rule-based; LW AI team said terms are used interchangeably.
- Conclusion: product is machine learning (computer vision + CNN deep learning), not rule-based, so "AI-based" does not fit. Proposal: drop the "AI-based" requirement, use "AI software" (or "AI" for the model). Declared a non-significant change, no impact on use.

### 7.2 REG-15 Japan (rev.0) and REG-6 Vietnam (rev.0)
| Country | Conclusion | Basis stated |
|---|---|---|
| JP | Entire LW software program **not regulated as a medical device** | MHLW classification requests: Viability Apr 2022, Genetics (modification) Jul 2023 both answered "not a medical device" (software "simply provides information on the state of the embryo"); LWO "most likely" the same (not yet confirmed in text); ref. CL-017 |
| VN | LW software **exempt** from medical-equipment registration | 2020 under Decree 36/2016/ND-CP (amended 169/2018/ND-CP) Art. 68(13); re-confirmed 21 Dec 2022 under Decree 98/2021/ND-CP (in force 1 Jan 2022) Art. 3(8), with local consultant |
- VN data protection: Decree 13/2023/ND (PDPD) applies to LW (issued 17 Apr 2023, enforced 1 Jul 2023); start-up exemption possible until 1 Jul 2025; company states it already follows the data-subject rights (know, consent, withdraw, access, delete, restrict, complain). Cross-border transfer: Vietnamese data processed in Singapore; plan before 1 Jul 2025 to apply for approval and / or process in Vietnam.
- REG-15 also repeats the LWO / LWG / LWV product descriptions (same as UG-EN §3).

### 7.3 Release memos
| Release | Date | Change | Conclusion |
|---|---|---|---|
| 2.0.23 (REG-8) | 10 Oct 2023 (retrospective) | Management application only: optional co-branding (clinic logo on patient PDF), clinics list per user, EU / UK data-transfer agreements on client side, non-client-facing security fixes | No impact on classification, safety or performance (MDCG 2020-3, Art. 120-3); proceed to all environments supported as of 23 Jul 2022 |
| 2.0.24 (REG-9) | 3 Nov 2022 (updated 10 Oct 2023) | Management application: hide Patient / Cycle IDs from distributors after a Japanese clinic's request (APPI amendment Apr 2022 may treat IDs as personal information); released as "emergency release" for expediency only (not a security fix, SOP-03-01) | No APPI violation (distributor / clinic not yet onboarded, no IDs viewable); no impact on device classification, safety, performance; deploy to the Japan environment only |

## Open points
- UG-EN §3 contains duplicated / inconsistent sentences (e.g. a stray "b) the likelihood of embryo euploidy" line, repeated definitions) — draft editing artefacts; content treated as one statement (UG-EN §3, §7)
- UG-EN §5.1 (Chrome 64 / Firefox 58 / Edge 42) and §5.3 (Chrome 87 / Firefox 83 / Edge 87) give different minimum browsers (UG-EN §5.1, §5.3)
- Patient Report score category names and thresholds not captured (shown as figures in the guide) (UG-EN §6.3.3, §7)
- UG-EN rev.10 for software 3.0.1 vs REG-8 / REG-9 for releases 2.0.23 / 2.0.24: relation of version numbering not stated (UG-EN §11.6, REG-8, REG-9)
- REG-9 gives 3 Nov 2022 while REG-8 (release 2.0.23, later number) is dated 10 Oct 2023 "retrospectively" (REG-8, REG-9)
- Controlled-claims "claims not allowed" are only implied (notes) — no explicit prohibited list; LWV / LWO have no claims list in this folder (CC-LWG)
- Inference (medium): UG-ID / UG-NO rev.2 predate LWO support (embryo only); rev dates not read (UG-ID §11.6, UG-NO §11.6)
- LWV blind-test results and §10.4 combined-use text not read (summary level) (UG-EN §10.3–10.4)
