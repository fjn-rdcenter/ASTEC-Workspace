---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Before fertilisation: oocyte maturation, stimulation, sperm and oocyte preparation

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

What happens before t0, in order:

1. **Stimulation**: FSH or hMG injections for 8–12 days, monitored by ultrasound and E2, until follicles reach 17–18 mm or more ⚠.
2. **Trigger**: hCG, GnRH agonist or both (dual trigger). It makes the oocytes resume meiosis.
3. **Oocyte retrieval (OPU)** 34–36 h after the trigger ⚠. This is D0.
4. **Oocyte preparation** for ICSI: cumulus removal, then ICSI about 38–41 h after the trigger ⚠.
5. **Sperm**: ejaculated sperm are prepared (gradient, swim-up or microfluidic); sperm absent from the ejaculate are retrieved surgically.

An oocyte rests in prophase of meiosis I from foetal life. The LH peak (natural cycle) or the trigger (IVF) restarts meiosis, so the oocyte goes GV, then MI, then MII; only MII is mature and fertilizable. The numbers given are the usual ones and differ between clinics ⚠ (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#noan-truong-thanh`, `doc:EE-docs/embryo-development/01-truoc-thu-tinh#kich-thich`).

Meaning for TL4: information from before fertilization (age, stimulation protocol, sperm source, oocyte maturity) is **metadata** that should be stored with the embryo video, because it affects embryo kinetics (see document 07). An MI oocyte that matures late in the laboratory and is then injected has a different t0 and usually slower kinetics ⚠ (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#tl4`).

## Recognition features

Maturation stages, seen after the cumulus is removed (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#noan-truong-thanh`):

- **GV** (germinal vesicle, prophase of meiosis I): one large nucleus (the germinal vesicle), usually with a nucleolus. Not usable for fertilization; it may be matured in vitro (IVM, rescue IVM). See [GV oocyte](../stages/oocyte-gv.md).
- **MI** (metaphase I): no germinal vesicle and **no** polar body 1 yet. Not usable yet; the laboratory may wait a few hours for MII. See [MI oocyte](../stages/oocyte-mi.md).
- **MII** (metaphase II): **polar body 1 (PB1)** in the perivitelline space. Mature; arrested at MII until fertilization. See [MII oocyte](../stages/oocyte-mii.md).
- With conventional IVF the cumulus is not removed before insemination, so maturity is known only at the fertilization check.

Oocyte dysmorphisms (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#dysmorphism`):

- **Outside the cytoplasm**: thick or irregular zona; wide or granular perivitelline space; fragmented or oversized PB1 (an unusually large PB1 may be linked to a meiotic error ⚠).
- **Inside the cytoplasm**: smooth endoplasmic reticulum cluster (SER), vacuole, refractile body, central granulation, dark cytoplasm.
- **Shape and size**: misshapen oocyte; giant oocyte (often diploid), which carries a risk of a triploid embryo ✔, the reason for excluding it.
- The 2011 consensus advised caution about SER; the 2025 update judges that the evidence is enough only to exclude **giant** oocytes ✔ [EU-001].
- Istanbul 2025 thresholds ✔ [EU-001]: giant above 180 µm; size outside the range, that is below 100 µm or 125 µm and above; vacuole above 25 µm; refractile body above 5 µm. How the diameter is measured is not stated ⚠; the app assumes the diameter of the cytoplasm.

Stimulation choices (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#kich-thich`):

- Protocols: antagonist (the most common today), long agonist, mild stimulation, natural cycle, PPOS (progestin-primed). Mild or natural cycles are fairly common in Japan ⚠.
- Trigger: hCG; GnRH agonist (lowers the risk of ovarian hyperstimulation syndrome, OHSS, so it almost always goes with freeze-all); dual trigger.
- If retrieval is too late, the oocytes are lost to ovulation.

Sperm (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#tinh-trung`):

- Sperm preparation: density gradient, swim-up, microfluidic selection. Aim: choose motile sperm, remove seminal fluid and allow capacitation.
- Sperm DNA fragmentation (SDF) is linked to the quality of late-stage embryos ⚠.
- Embryonic genome activation (EGA) takes place mainly at the 4–8 cell stage (D2–D3) ✔ [INT-209]; a minor wave (iEGA) may start at the 1-cell stage 🔶 [EU-215]. An earlier version said "after D3" and was corrected.
- No sperm in the ejaculate: sperm are taken by PESA or TESA (aspiration) or TESE or micro-TESE (testicular biopsy); ICSI is then mandatory.

Preparation of the oocyte before ICSI (`doc:EE-docs/embryo-development/01-truoc-thu-tinh#chuan-bi-noan`):

- Cumulus cells are removed with hyaluronidase and mechanical pipetting (denudation).
- ICSI is usually done about 38–41 h after the trigger (2–4 h after retrieval) ⚠, so that cytoplasmic maturation is complete.
- For every oocyte, record GV, MI or MII, morphology and the time of injection; this time is t0 for the time-lapse.

## Figures (numbers)

- Stimulation: 8–12 days of FSH or hMG; follicles 17–18 mm or more; retrieval 34–36 h after the trigger ⚠.
- Typical MII share after stimulation: about 75–85% of the oocytes retrieved ⚠.
- ICSI 38–41 h after the trigger (2–4 h after retrieval) ⚠.
- Spermatogenesis takes about 64–74 days ⚠, so a change of lifestyle needs about 3 months to show an effect.
- Lower reference limits, WHO 2021 (6th edition) ⚠: semen volume 1.4 mL; concentration 16 million/mL; total count 39 million; total motility 42%; progressive motility 30%; normal morphology 4%.
- Istanbul 2025 oocyte size thresholds: see above ✔ [EU-001].

## Differentiate from

- GV, MI and MII differ by the nucleus and PB1: GV shows a nucleus; MI has neither nucleus nor PB1; MII has PB1.
- Oocyte structures that look alike (SER cluster, vacuole, refractile body, large PB1): see [Oocyte phenomena](../phenomena/oocyte.md) and [Look-alikes](../look-alikes.md).
- PB1 (before fertilization) and PB2 (after fertilization) are different structures; see [Zygote](../stages/zygote.md).

## Related scenarios

- [Normal development with ICSI](../scenarios/sc-normal-icsi.md)
- [Normal development with conventional IVF](../scenarios/sc-normal-ivf.md)

## Search keywords (VI / JA / EN)

- VI: noãn GV MI MII; túi mầm; thể cực 1; kích thích buồng trứng; trigger; chọc hút noãn OPU; tinh trùng WHO 2021; chuẩn bị noãn trước ICSI; hyaluronidase; dị hình noãn; noãn khổng lồ
- JA: 卵子 / 卵母細胞 · 卵核胞期 / 第一減数分裂中期 / 第二減数分裂中期 · 極体 · 透明帯 · 卵丘細胞 · 巨大卵子 · 紡錘体 · 囲卵腔 · 空胞 · 屈折体 · 滑面小胞体凝集 · 胚性ゲノム活性化 · 卵巣過剰刺激症候群 · 全胚凍結 · 顕微授精
- EN: oocyte maturation; germinal vesicle; MI; MII; polar body; ovarian stimulation; trigger; oocyte retrieval; sperm reference limits; denudation; hyaluronidase; oocyte dysmorphism; giant oocyte; SER aggregate
- IDs / labels: `01-truoc-thu-tinh` · `noan-truong-thanh` · `dysmorphism` · `kich-thich` · `tinh-trung` · `chuan-bi-noan` · `tl4`

## Sources

- `doc:EE-docs/embryo-development/01-truoc-thu-tinh` (anchors `noan-truong-thanh`, `dysmorphism`, `kich-thich`, `tinh-trung`, `chuan-bi-noan`, `tl4`)
- Source IDs used: `EU-001` (2025, consensus guideline, restricted) · `INT-209` (2010, review, unknown) · `EU-215` (2022, observational, open)
