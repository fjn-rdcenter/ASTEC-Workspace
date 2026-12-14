---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Sources registry

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Scheme

- 558 records in `content.sources`; the same register is embedded as the document `doc:EE-docs/research/SOURCES` (558 anchors).
- ID = `<region>-<number>`; regions: `EU` 168, `INT` 122, `IMG` 92, `JP` 88, `US` 60, `VN` 15, `DS` 13 (`DS` = datasets, `IMG` = image sources, `INT` = international).
- 538 canonical records + 20 alias records (`canonical` ≠ `id`; `canonicalReason`: single / best-read / first / override). The app resolves an alias to its canonical record.
- Fields: `title`, `org`, `year`, `type` (free text, Vietnamese), `evidenceKind`, `url` / `urls[]`, `doi` (+ `doiUnverified`), `access` (open 514 / paywall 29 / unavailable 15), `readLevel`, `license {text, class, verified}`, `region`, `files[]` (research file codes R01–R07a, R2-…), `usedIn[]` (back-links `<type>:<id>`, generated at build).
- `readLevel` (how far the source was read): excerpt 201, abstract 175, fulltext 101, title 68, secondary 13.
- `evidenceKind`: other 194, observational 175, consensus-guideline 37, review 33, legal 32, rct-meta 23, registry 18, abstract-only 16, vendor 13, image 12, dataset 5.
- Licence class: `private` 188, `open` 178, `unknown` 153, `restricted` 39; `verified` true for 23 records. App rule per class: `open` = may be used with credit; `restricted` = paraphrase and cite only, no tables / figures copied; `private` = read for reference only, no verbatim quote; `unknown` = paraphrase only.

## Sources the app content actually cites (41 of 558)

Uses = number of content entities that cite the source (`usedIn`).

| ID | Title | Org / journal | Year | Licence text | Class | Read | Uses |
|---|---|---|---|---|---|---|---|
| EU-001 | The Istanbul consensus update (ESHRE/ALPHA) | Hum Reprod 40(6):989–1035 | 2025 | CC BY-NC 4.0 ✔ | restricted | fulltext | 97 |
| US-205 | O'Rahilly & Müller – Developmental Stages in Human Embryos (Carnegie Publ. 637) | Carnegie Institution of Washington (qua UNSW) | 1987 | ⚠ | unknown | excerpt | 35 |
| INT-001 | Bayram et al. Steady morphokinetic progression… reference for euploid embryos | Hum Reprod Open hoae059 (UAE) | 2024 | CC BY 4.0 ✔ | open | fulltext | 24 |
| IMG-260 | Ezoe et al. – developmental perturbation on time-lapse | Reprod Med Biol 23:e12593 | 2024 | CC BY 4.0 | open | fulltext | 21 |
| JP-756 | 第43回JSFI 一般演題プログラム | JSFI | 2025 | none | private | fulltext | 20 |
| EU-007 | Good practice recommendations for the use of time-lapse technology (Apter và cs.) | ESHRE – Hum Reprod Open hoaa008 | 2020 | CC BY-NC 4.0 ✔ | restricted | fulltext | 19 |
| EU-741 | Minasi et al. Correlation between aneuploidy, standard morphology evaluation and morphokinetic development in 1730 biopsied blastocysts | Hum Reprod 31(10):2245 (Ý) | 2016 | © OUP, all rights reserved | private | fulltext | 9 |
| US-782 | Bergh & Navot – The impact of embryonic development and endometrial maturity on the timing of implantation. Fertil Steril 58(3):537–542 | Fertil Steril (qua LVHN Scholarly Works) | 1992 | © | private | abstract | 6 |
| EU-314 | Coticchio – perturbations of morphogenesis at compaction | Hum Reprod 36(4):918–928 | 2021 | paywall | private | title | 5 |
| EU-008 | ESHRE recommendations on Good Practice in the IVF laboratory | Hum Reprod 41(8):1245–1269 | 2026 | CC BY-NC 4.0 ✔ | restricted | fulltext | 4 |
| EU-308 | 5 abnormal phenotypes TL (MMU manuscript) | RBMO (repository) | ~2020 | repository | unknown | excerpt | 4 |
| IMG-261 | Mio et al. – high-resolution time-lapse cinematography | Reprod Med Biol 23:e12578 | 2024 | CC BY-NC-ND 4.0 | restricted | fulltext | 4 |
| JP-513 | Cryotop/Cryotip – Kuwayama et al. (trích qua tổng quan; MVC Kuwayama & Kato 2000) | RBMO / Reprod Fertil Dev | 2005 / 20… | © | private | abstract | 3 |
| EU-318 | Bamford – morphological/morphokinetic associations with aneuploidy SR/MA | Hum Reprod Update 28(5):656 | 2022 | repository | unknown | excerpt | 3 |
| EU-744 | Sciorio, Thong, Pickering. Spontaneous blastocyst collapse – TL study | JBRA Assist Reprod 24(1):34–40 (UK) | 2020 | không ghi | unknown | fulltext | 3 |
| INT-200 | Carnegie stage table | UNSW Embryology (Hill MA) | 2024 ⚠ | CC BY-NC-SA ⚠ | restricted | excerpt | 3 |
| INT-720 | Nemerovsky, Ghetler, Wiser, Levi. Two types of cleavage zygote → 3 cells | Front Cell Dev Biol 12:1398684 (Israel) | 2024 | CC BY 4.0 | open | fulltext | 3 |
| EU-307 | Rubio – limited implantation of DC zygotes | Fertil Steril 98:1458 | 2012 | paywall | private | excerpt | 2 |
| INT-313 | Multiple collapses risk factor for aneuploidy (AI + manual) | Reprod Biol Endocrinol | 2024 | CC BY | open | abstract | 2 |
| INT-702 | Prediction of human embryo ploidy based on morphokinetic parameters – Bảng 1 | JBRA Assist Reprod | | ⚠ | unknown | fulltext | 2 |
| JP-777 | Hattori H et al. The utility of human 2.1PN zygotes based on clinical outcomes and focused ploidy analysis | J Assist Reprod Genet 41(6):1589–1596 (Kyono ART Clinic Sendai, Nhật) | 2024 | CC BY 4.0 | open | fulltext | 1 |
| EU-206 | Cavazza et al. Parental genome unification is highly error-prone | Cell 184:2860 | 2021 | CC BY | open | abstract | 1 |
| EU-210 | Zhu et al. – Human embryo polarization requires PLC | eLife 10:e65068 | 2021 | CC BY | open | abstract | 1 |
| EU-214 | Tyser et al. – gastrulating human embryo | Nature 600:285 | 2021 | CC BY | open | abstract | 1 |
| EU-215 | Asami et al. – EGA initiates at one-cell | Cell Stem Cell | 2022 | CC BY | open | abstract | 1 |
| EU-309 | Desch – 2-cell multinucleation predictor | Fertil Steril | 2017 | paywall | private | abstract | 1 |
| EU-510 | Boyard et al. Artificial blastocoel collapse before vitrification: meta-analysis | Univ. Montpellier (HAL) | ~2020 | ⚠ | unknown | excerpt | 1 |
| EU-701 | The language of embryology is evolving – a guide to time-lapse nomenclature (T. Q. Kajhøj) | Vitrolife blog | 2016 | © | private | fulltext | 1 |
| EU-740 | Boiso, Veiga, Edwards. Fundamentals of human embryonic growth in vitro… | RBMO 5(3):328–350 (ES/UK) | 2002 | không ghi | unknown | fulltext | 1 |
| US-792 | 510(k) K160864 – Cryotop Vitrification Kit & Thawing Kit (Kitazato) | FDA (qua innolitics) | 2016 | public domain | open | fulltext | 1 |
| INT-005 | Impact of male factors on morphokinetic parameters: prospective analysis using time-lapse | PMC12602791 | 2025 ⚠ | ⚠ | unknown | abstract | 1 |
| INT-209 | Cockburn & Rossant – Making the blastocyst | J Clin Invest 120:995 | 2010 | – | unknown | excerpt | 1 |
| INT-308 | 2-cell nucleation errors reversibility | J Assist Reprod Genet | 2024 | CC BY ⚠ | open | excerpt | 1 |
| INT-312 | Bickendorf – spontaneous collapse SR/MA | (Úc) | 2023 | CC BY ⚠ | open | excerpt | 1 |
| INT-315 | Ma – CS ICM–mTE positive predictor (1.267 FET) | Front Med | 2022 | CC BY | open | abstract | 1 |
| INT-504 | One-step warming of vitrified blastocysts – efficacy & safety | medRxiv → PMC13282527 | 2025–26 | CC BY ⚠ | open | excerpt | 1 |
| INT-701 | Are we on the same page? A guide to time-lapse nomenclature and annotation | Esco Lifesciences (Singapore) | 2017 | © | private | fulltext | 1 |
| VN-708 | NCT07088640 – Single-step vs multi-step warming for blastocyst FET (live birth) | BV Mỹ Đức (qua Tundra Space/ClinicalTrials) | 2025– | public | open | fulltext | 1 |
| IMG-015 | Jin L et al. 2022, *J Ovarian Res* 15:91 – PMC9356443 | J Ovarian Res 15:91 | 2022 | CC BY 4.0 (BMC) | open | excerpt | 1 |
| IMG-252 | Joo et al. – cytoplasmic strings (Hình 1, 3) | Front Cell Dev Biol 11:1177279 | 2023 | CC BY | open | fulltext | 1 |
| IMG-258 | Takahashi et al. – 2.1PN embryos | Reprod Med Biol 21:e12462 | 2022 | CC BY 4.0 | open | fulltext | 1 |


## Non-commercial (NC) licences — paraphrase only

28 records carry an NC licence text: EU-001, EU-007, EU-008, EU-017, EU-109, EU-111, EU-200, EU-300, EU-302, EU-400, EU-411, EU-507, EU-600, US-309, INT-200, INT-201, INT-318, INT-800, DS-001, DS-003, DS-120, IMG-030, IMG-036, IMG-037, IMG-041, IMG-246, IMG-247, IMG-261. Of these the content cites: EU-001, EU-007, EU-008, INT-200, IMG-261.

Rule stated by the app (About page and attribution file of the app): CC BY-NC sources are only paraphrased and cited; their tables and figures are not copied. Keep the same rule in any KB note or deliverable.


## Images

`content.images` is empty and the image glob is empty: this build embeds no real photo. The 92 `IMG-…` records are candidate image sources only (licence class: open 51, unknown 29, restricted 11, private 1).
