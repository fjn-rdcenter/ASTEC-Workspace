---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Cryopreservation — vitrification and warming steps

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

8 steps of vitrification and warming as shown in the app, with what each step does to the look of the embryo. Post-warming appearance on time-lapse: [Post-warming blastocyst](phenomena/post-warm.md#post-warm--post-warming-blastocyst) and [Post-warming blastocyst](scenarios/sc-post-warm.md).

## Recognition features

### cr-thu-nho — Artificial shrinkage

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Artificial shrinkage | Thu nhỏ nhân tạo | 人工収縮（artificial shrinkage） | `cr-thu-nho` |

What happens: Create an opening in TE with a laser or needle to collapse the blastocoel before vitrification – reducing embryo water content and increasing survival ⚠.

Plain explanation: Water-rich blastocysts are susceptible to ice formation during freezing, so the laboratory deliberately collapses the cavity before cryopreservation.

TL4 relevance: Record "artificial shrinkage performed" in metadata; this cavity reduction is not spontaneous collapse.

| Field | Value |
|---|---|
| Order | 1 |
| Evidence | ⚠ needs-check |
| Record cites | EU-510 [U] |

Keywords: Thu nhỏ nhân tạo / 人工収縮（artificial shrinkage） / Artificial shrinkage

Sources:
- Sources (year, kind, licence class, read level): `EU-510` (~2020, rct-meta, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#thu-nho`

Further detail (source documents):

- Blastocysts of D5, D6 and D7 are the most frequently frozen stage and are usually shrunk before freezing. (`doc:EE-docs/embryo-development/06-tru-dong#giai-doan-tru`)

### cr-es — Equilibration solution (ES)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Equilibration solution (ES) | Dung dịch cân bằng (ES) | 平衡液（ES） | `cr-es` |

What happens: Immerse the embryo in equilibration solution containing moderate cryoprotectant (CPA) concentrations: ~7.5 % ethylene glycol + 7.5 % DMSO, for a few–15 minutes ([JP-513]/Cryotop-type protocol; figures are general background knowledge ⚠).

Plain explanation: Gradual equilibration – intracellular water is partly replaced by cryoprotectants.

TL4 relevance: This step is not shown in time-lapse videos; it only provides context for post-warming embryo morphology.

| Field | Value |
|---|---|
| Order | 2 |
| Evidence | ⚠ needs-check |
| Record cites | JP-513 [P] |

Keywords: Dung dịch cân bằng (ES) / 平衡液（ES） / Equilibration solution (ES)

Sources:
- Sources (year, kind, licence class, read level): `JP-513` (2005 / 20…, review, private, abstract)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#vitrification`

### cr-vs — Vitrification solution (VS)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Vitrification solution (VS) | Dung dịch thủy tinh hóa (VS) | ガラス化法液（VS） | `cr-vs` |

What happens: High CPA concentrations: ~15 % EG + 15 % DMSO + ~0.5 M sucrose, for under 1 minute ⚠. [JP-513]'s abstract on bovine/ovine embryos used ES for 3 minutes and VS with 16.5 % EG + 16.5 % DMSO for 30 seconds 🔶 – not directly applicable to humans.

Plain explanation: Very brief exposure to a concentrated solution allows water to become glass-like during rapid cooling rather than form ice crystals.

| Field | Value |
|---|---|
| Order | 3 |
| Evidence | ⚠ needs-check |
| Record cites | JP-513 [P] |

Keywords: Dung dịch thủy tinh hóa (VS) / ガラス化法液（VS） / Vitrification solution (VS)

Sources:
- Sources (year, kind, licence class, read level): `JP-513` (2005 / 20…, review, private, abstract)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#vitrification`

### cr-nap-que — Carrier loading and liquid nitrogen immersion

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Carrier loading and liquid nitrogen immersion | Nạp que và nhúng nitơ lỏng | キャリアへの搭載と液体窒素への浸漬 | `cr-nap-que` |

What happens: Load the embryo in a very small volume onto a carrier (Cryotop…) and plunge directly into liquid nitrogen at −196 °C. Open systems contact nitrogen directly and cool faster; closed systems offer greater aseptic safety.

Plain explanation: The smaller the droplet, the faster the embryo cools – a condition for successful vitrification.

| Field | Value |
|---|---|
| Order | 4 |
| Evidence | ⚠ needs-check |
| Record cites | JP-513 [P] |

Keywords: Nạp que và nhúng nitơ lỏng / キャリアへの搭載と液体窒素への浸漬 / Carrier loading and liquid nitrogen immersion

Sources:
- Sources (year, kind, licence class, read level): `JP-513` (2005 / 20…, review, private, abstract)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#vitrification`

### cr-ra-dong — Multistep warming

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Multistep warming | Rã đông nhiều bước | 多段階融解 | `cr-ra-dong` |

What happens: Rapid warming followed by stepwise dilution, typically: sucrose 1 M for 1 minute → 0.5 M for 3 minutes → wash (37 °C). Some newer kits replace sucrose with trehalose.

Plain explanation: Warm very rapidly, then remove cryoprotectants gradually to prevent osmotic swelling and lysis.

TL4 relevance: t0 for a warmed-embryo video = time of warming; do not use the fresh-embryo time origin.

| Field | Value |
|---|---|
| Order | 5 |
| Evidence | ⚠ needs-check |
| Record cites | INT-504 [O] |

Keywords: Rã đông nhiều bước / 多段階融解 / Multistep warming

Sources:
- Sources (year, kind, licence class, read level): `INT-504` (2025–26, observational, open, excerpt)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#ra-dong`

### cr-ra-dong-1-buoc — 1-step warming

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| 1-step warming | Rã đông 1 bước | 1段階融解 | `cr-ra-dong-1-buoc` |

What happens: No published RCT yet; 2 registered RCTs compare it with multistep warming, including 1 at one hospital (Vietnam).

Plain explanation: A shortened warming method is under investigation – no formal comparative results yet.

| Field | Value |
|---|---|
| Order | 6 |
| Evidence | ✔ verified |
| Record cites | US-792 [O]; VN-708 [O] |

Keywords: Rã đông 1 bước / 1段階融解 / 1-step warming

Sources:
- Sources (year, kind, licence class, read level): `US-792` (2016, legal, open, fulltext) · `VN-708` (2025–, rct-meta, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#ra-dong-1-buoc`

### cr-song-sau-ra — Reculture – survival rate

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Reculture – survival rate | Nuôi lại – tỷ lệ sống | 再培養・生存率 | `cr-song-sau-ra` |

What happens: Reculture for a few hours before transfer; re-expansion indicates viability. Blastocyst post-warming survival KPI: ≥ 90 % (competency threshold) and ≥ 99 % (benchmark).

Plain explanation: A good laboratory should achieve at least 90 % blastocyst survival after warming; excellent performance is 99 %.

TL4 relevance: A laboratory KPI, not an individual embryo prognosis.

| Field | Value |
|---|---|
| Order | 7 |
| Post-warming flag | yes |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Figures (numbers):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| KPI ★ | Competency threshold | min 90 %; ≥ 90 % | Blastocysts surviving warming | EU-001 [R] | ✔ verified |
| KPI | Benchmark | min 99 %; ≥ 99 % | Blastocysts surviving warming | EU-001 [R] | ✔ verified |

Keywords: Nuôi lại – tỷ lệ sống / 再培養・生存率 / Reculture – survival rate

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#kpi-song`

Further detail (source documents):

- The two thresholds come from the Istanbul 2025 consensus ✔ [EU-001]; the Vienna Consensus 2017 (ESHRE/ALPHA) is the earlier laboratory KPI set used to compare clinics ⚠. (`doc:EE-docs/embryo-development/07-bien-thien#khung-chat-luong`)

### cr-sau-ra-dong-tl — Post-warming embryo on time-lapse

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Post-warming embryo on time-lapse | Phôi sau rã đông trên time-lapse | タイムラプス上の融解後胚 | `cr-sau-ra-dong-tl` |

What happens: Immediately after warming, the embryo shrinks and the cavity collapses – flag as post-warm, not collapse. Re-expansion usually occurs within a few hours ⚠; ESHRE 2020 defines tRE (onset) and tCRE (cavity fills the perivitelline space) without specifying times. Degenerating cells or early hatching through a laser opening may be visible.

Plain explanation: A newly warmed embryo appears collapsed because of the procedure, not poor quality. If viable, it will re-expand within a few hours.

TL4 relevance: Fresh/warmed metadata are required; new t0 = warming time. Validate the model separately on warmed embryos.

| Field | Value |
|---|---|
| Order | 8 |
| Post-warming flag | yes |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R] |

Keywords: Phôi sau rã đông trên time-lapse / タイムラプス上の融解後胚 / Post-warming embryo on time-lapse

Sources:
- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`

Further detail (source documents):

- Re-expansion within 1–4 h is given in the source as ⚠; re-expansion speed may predict outcome ⚠. The source checked ESHRE 2020 Table II in full text [EU-007]: it only defines tRE and tCRE (tCRE = cavity fills the perivitelline space) and gives no hour values, so "1–4 h" remains general knowledge ⚠, and the app draws the post-warm scene with a ⚠ badge. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)
- Degenerating cells (dark, lost borders) are used to judge the share of live cells in a D3 embryo. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)
- A laser hole in the zona lets the embryo hatch early through it. (`doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`)

## Figures (numbers)

KPI values are in the step blocks above (steps with a `kpi` value: [Reculture – survival rate](cryo.md#cr-song-sau-ra--reculture--survival-rate)).

## Differentiate from

- [Artificial shrinkage](look-alikes.md#thu-nho-nhan-tao--artificial-shrinkage) · [Collapse](phenomena/blastocyst-dynamics.md#co-sup--collapse) · [Post-warming blastocyst](phenomena/post-warm.md#post-warm--post-warming-blastocyst) — shrinkage made on purpose before vitrification and the shrunken look after warming are not spontaneous collapse.

## Related scenarios

- [Post-warming blastocyst](scenarios/sc-post-warm.md) · [Collapse and re-expansion](scenarios/sc-collapse.md)

## Further detail (source documents)

When embryos and other material are frozen (cases)
- Freeze-all (no fresh transfer), mostly blastocysts. Reasons: risk of ovarian hyperstimulation (OHSS), GnRHa trigger, early rise of progesterone, unsuitable endometrium, waiting for PGT results. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Surplus embryos (blastocysts or D3 embryos): good embryos left after a fresh transfer. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Waiting for PGT: blastocysts after TE biopsy, because the genetic result takes days to weeks. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Medical fertility preservation: oocytes, embryos, ovarian tissue, sperm and testicular tissue, before chemotherapy, radiotherapy or surgery. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Elective oocyte freezing (social freezing): MII oocytes, to delay childbearing. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Donor oocyte banks: MII oocytes for oocyte donation programmes. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Sperm freezing: sperm or testicular tissue before treatment, surgically retrieved sperm, donors. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)
- Cancelled cycle or acute illness (patient ill, bleeding): embryos or oocytes. (`doc:EE-docs/embryo-development/06-tru-dong#truong-hop`)

Which stages can be frozen
- MII oocyte: common (preservation, banks); more sensitive than an embryo because of the spindle. (`doc:EE-docs/embryo-development/06-tru-dong#giai-doan-tru`)
- 2PN zygote: rare; used in some countries whose law restricts embryo selection (for example Germany ⚠), freezing before the material counts as an "embryo" in law. (`doc:EE-docs/embryo-development/06-tru-dong#giai-doan-tru`)
- D2–D3 embryo: moderate. (`doc:EE-docs/embryo-development/06-tru-dong#giai-doan-tru`)
- Blastocyst D5/D6/D7: the most common today, usually after artificial shrinkage. (`doc:EE-docs/embryo-development/06-tru-dong#giai-doan-tru`)

Techniques
- Vitrification is the current standard: high cryoprotectant (CPA) concentration plus ultra-fast cooling turns water into a glass-like state without ice crystals. The procedure follows the Cryotop style from Japan ⚠; the original 2005 paper could not be read, so the figures are general knowledge (v0.3). (`doc:EE-docs/embryo-development/06-tru-dong#ky-thuat`)
- Slow freezing: low CPA concentration and machine-controlled cooling. It is now little used for oocytes and blastocysts because survival is lower ⚠; it is still used for ovarian tissue and sperm. (`doc:EE-docs/embryo-development/06-tru-dong#dong-cham`)
- Re-freezing (re-vitrification): a warmed embryo is frozen again (for example after biopsy); results may be lower ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#tru-lai`)

Frozen embryo transfer (FET)
- Natural cycle (with or without hCG trigger): ovulation is followed and transfer timed by embryo age; the presence of a corpus luteum is linked to a lower risk of pre-eclampsia ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#fet`)
- Hormone replacement (HRT): estradiol then progesterone, no ovulation; easy to schedule; no corpus luteum. (`doc:EE-docs/embryo-development/06-tru-dong#fet`)
- Mild stimulation: low-dose letrozole or FSH, for irregular cycles. (`doc:EE-docs/embryo-development/06-tru-dong#fet`)
- Freeze-all against fresh transfer: the benefit is clear in high responders and PCOS, not uniform across patients ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#fet`)
- FET is linked to a higher risk of babies large for gestational age (LGA) ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#fet`)

Storage rules in brief (details in [International comparison](background/international-comparison.md))
- UK (HFEA): maximum 55 years, consent renewed every 10 years ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#quy-dinh`)
- Japan, USA, other EU countries: professional-society guidance, national law or clinic contract ⚠. (`doc:EE-docs/embryo-development/06-tru-dong#quy-dinh`)
- Japan, share of births from frozen transfer: 2023, 80,774 of 85,048 babies (95.0%) [JP-500]; 2024, 83,088 of 86,473 (96.1%) ✔ [JP-740]. (`doc:EE-docs/embryo-development/06-tru-dong#quy-dinh`)
- Japan, FET 2023: live birth per FET 28.8%, pregnancy 40.5%, miscarriage 26.1% ✔ [JP-500]. (`doc:EE-docs/embryo-development/06-tru-dong#quy-dinh`)

Meaning for TL4
- Metadata fields needed: fresh or warmed, stage at freezing, freezing method, whether artificial shrinkage was done, warming time. (`doc:EE-docs/embryo-development/06-tru-dong#tl4`)
- The blastocyst detection model should be tested separately on warmed embryos (collapsed shape, zona opening). (`doc:EE-docs/embryo-development/06-tru-dong#tl4`)

## Search keywords (VI / JA / EN)

- VI: trữ đông · thủy tinh hóa · rã đông · thu nhỏ nhân tạo · tỷ lệ sống sau rã
- JA: 凍結保存 · ガラス化 · 融解 · 人為的収縮 · 生存率
- EN: cryopreservation · vitrification · warming · artificial shrinkage · ES · VS · survival rate · FET

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-007` (2020, consensus-guideline, restricted, fulltext) · `EU-510` (~2020, rct-meta, unknown, excerpt) · `INT-504` (2025–26, observational, open, excerpt) · `JP-513` (2005 / 20…, review, private, abstract) · `US-792` (2016, legal, open, fulltext) · `VN-708` (2025–, rct-meta, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#kpi-song`, `doc:EE-docs/embryo-development/06-tru-dong#ra-dong`, `doc:EE-docs/embryo-development/06-tru-dong#ra-dong-1-buoc`, `doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`, `doc:EE-docs/embryo-development/06-tru-dong#thu-nho`, `doc:EE-docs/embryo-development/06-tru-dong#vitrification`
- Content files:

## Linked from

Pages that refer to this page (reverse links):

- [After D7 — implantation steps and Carnegie stages](after-d7.md)
- [Process overview: from stimulation to implantation (one page)](background/process-overview.md)
- [Timing conventions: observation hours, time-lapse nomenclature and time normalisation](background/timing-conventions.md)
