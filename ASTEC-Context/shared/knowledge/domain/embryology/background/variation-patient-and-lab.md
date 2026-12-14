---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Variation by patient and by laboratory

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

- The order of biological stages is the same in every person. What changes is the speed (timing), the share of embryos reaching each stage, the abnormality rate, and how a clinic scores and handles embryos. All effect sizes below are ⚠ and need checking against specific studies. (`doc:EE-docs/embryo-development/07-bien-thien`)
- No meta-analysis exists (2020–2026) on BMI, PCOS, sperm DNA fragmentation or culture environment against morphokinetics; the numbers come from single studies (research note R2-05-b). (`doc:EE-docs/embryo-development/07-bien-thien#nguoi-benh`)
- Main consequence: a model trained on data from one clinic may be biased when used in another clinic, so multi-centre data and external validation are needed. (`doc:EE-docs/embryo-development/07-bien-thien#phong-lab`)

Patient factors (expected effect and what it touches)

| Factor | Expected effect | Stage or landmark affected |
|---|---|---|
| Maternal age (strongest factor) | Aneuploidy rises sharply after about 35 years; fewer oocytes; lower blastocyst rate | Blastocyst rate, DC/CC, implantation outcome |
| Paternal age | Milder effect; new mutations, DNA fragmentation | Stages after embryonic genome activation (after D3) |
| High BMI | Lower oocyte and endometrial quality; for timing see Figures | See Figures |
| PCOS | Many oocytes, OHSS risk, so freeze-all | See Figures |
| Low ovarian reserve (low AMH) | Fewer oocytes, fewer choices | — |
| Sperm quality / DNA fragmentation | Fertilisation and D3→D5 development | See Figures |
| Smoking, alcohol, environment | Lower gamete quality | — |
| Parental genetic abnormality (translocation …) | High rate of aneuploid embryos | — |
| Embryo sex | Some reports: male embryos develop faster | Blastocyst landmark |
| Race / ethnicity | Reported differences in IVF outcome between groups; little evidence on kinetics | — |

(`doc:EE-docs/embryo-development/07-bien-thien#nguoi-benh`, `doc:EE-docs/embryo-development/07-bien-thien#tuoi-me`)

## Recognition features

What the variation changes on time-lapse (timing shifts and visibility):
- IVF against ICSI: t0 differs by about 1 h ✔ [EU-001]; landmarks are normalised to tPNf (see the document 03 §4). (`doc:EE-docs/embryo-development/07-bien-thien#ivf-icsi`)
- BMI: a very small shift to earlier landmarks (see Figures), not "later" as an older version stated. (`doc:EE-docs/embryo-development/07-bien-thien#bmi`)
- PCOS: absolute landmark times do not differ; only cleavage synchrony is weaker (s2, s3 and ECC3 longer) 🔶 [EU-808]. (`doc:EE-docs/embryo-development/07-bien-thien#pcos`)
- Poor sperm: delay appears in late stages, not in early cleavage ✔ abstract [INT-805]. (`doc:EE-docs/embryo-development/07-bien-thien#tinh-trung`)
- Culture medium: one-step against sequential medium may shift landmarks by hours (see Figures). (`doc:EE-docs/embryo-development/07-bien-thien#moi-truong`)
- Oxygen 20% delays the third cleavage cycle; blastocyst timing is the same [EU-807]. (`doc:EE-docs/embryo-development/07-bien-thien#oxy`)
- Imaging interval and number of focal planes change the accuracy of landmark times and whether DC, RC and MNB can be seen. (`doc:EE-docs/embryo-development/07-bien-thien#phong-lab`)
- The person who scores: inter- and intra-observer variation, especially for fragmentation and ICM/TE. (`doc:EE-docs/embryo-development/07-bien-thien#phong-lab`)
- Time-lapse incubators are not opened, so the culture environment is more stable than in a standard incubator; temperature, pH and air quality affect cleavage speed. (`doc:EE-docs/embryo-development/07-bien-thien#phong-lab`)
- Clinic policy changes what is seen at all: transfer day (D3 or D5), whether culture goes to D7, whether PGT-A and freeze-all are used. Scoring systems differ: Gardner, ASEBIR, in-house scales, AI scores. (`doc:EE-docs/embryo-development/07-bien-thien#phong-lab`)

## Figures (numbers)

Patient factors
- BMI: for each +1 BMI, tPNa −0.07 h, tPNf −0.09 h, t2 −0.11 h (938 embryos) ✔ abstract [EU-803]; another study found no significant effect of continuous BMI [US-791]. Docs v0.3 corrected the older "slower" to "slightly earlier" 🔶. (`doc:EE-docs/embryo-development/07-bien-thien#bmi`)
- PCOS: absolute landmarks not different; weaker cleavage synchrony (s2, s3 and ECC3 longer) in one small German centre study, 2026 [EU-808]. A Vietnamese study (2019): t2 within the optimal range in 37.8% against 48.1%; DC, RC and MNB did not differ [VN-707]. (`doc:EE-docs/embryo-development/07-bien-thien#pcos`)
- Sperm: poor sperm slow the late stages and do not affect early cleavage (meta-regression, 9 studies, 26,111 embryos) ✔ abstract [INT-805]; no separate data for DNA fragmentation ⚠. (`doc:EE-docs/embryo-development/07-bien-thien#tinh-trung`)

Laboratory factors
- IVF against ICSI: t0 offset about 1 h ✔ [EU-001]. (`doc:EE-docs/embryo-development/07-bien-thien#ivf-icsi`)
- Culture medium: SAGE 1-Step against G-1 PLUS: 2–5 h earlier up to t8 (ICSI: t7 up to about 9 h earlier), outcome not different 🔶 [EU-804]; a sibling-oocyte study found no difference [EU-805]. (`doc:EE-docs/embryo-development/07-bien-thien#moi-truong`)
- Oxygen 5% against 20%: 5% gives better results and is standard practice (ESHRE IVF-laboratory guideline 2026: about 5%) [EU-008]. 20% slows the third cleavage cycle, blastocyst timing not different [EU-807]; 2% against 5% from D3: no difference ✔ abstract [EU-806]. (`doc:EE-docs/embryo-development/07-bien-thien#oxy`)

Quality framework
- Vienna Consensus 2017 (ESHRE/ALPHA): a set of laboratory KPIs (fertilisation rate, cleavage, blastocyst rate, post-warming survival …) for comparing clinics ⚠. Blastocyst post-warming survival KPI ≥ 90% / ≥ 99% (Istanbul 2025) ✔ [EU-001]. (`doc:EE-docs/embryo-development/07-bien-thien#khung-chat-luong`)

Open questions for the formal research (`doc:EE-docs/embryo-development/07-bien-thien#cau-hoi`)
1. How many hours do landmark times differ between clinics that all use ICSI?
2. Which factor explains most: age, culture medium or equipment?
3. Which landmark is the most stable between centres (a candidate standard feature for TL4)?

## Differentiate from

- Normal reference timing (ICSI cohort): [Quick reference](../quick-reference.md) and [Timeline — derived intervals](../timeline-indices.md). This page covers shifts from patient and laboratory, not the reference ranges.
- Delayed blastocyst and developmental arrest are developmental phenomena, not laboratory shifts; see [Gardner grading](../gardner.md) for scoring.

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](../scenarios/sc-normal-icsi.md) · [Normal (conventional IVF)](../scenarios/sc-normal-ivf.md)

## Search keywords (VI / JA / EN)

- VI: biến thiên · tuổi mẹ · BMI · PCOS · tinh trùng · môi trường nuôi cấy · nồng độ oxy · IVF so với ICSI · Vienna consensus · khác biệt giữa phòng lab
- JA: 体外受精 · 顕微授精 · タイムラプス
- EN: variability · maternal age · BMI · PCOS · sperm quality · culture medium · oxygen · IVF vs ICSI · inter-observer · Vienna consensus · KPI

## Sources

- Source documents: `doc:EE-docs/embryo-development/07-bien-thien`
- Source IDs used: `EU-001` · `EU-008` · `EU-803` · `EU-804` · `EU-805` · `EU-806` · `EU-807` · `EU-808` · `INT-805` · `US-791` · `VN-707`
