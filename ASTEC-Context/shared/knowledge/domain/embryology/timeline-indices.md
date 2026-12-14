---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Timeline — derived intervals (cell cycles, synchrony)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: part 1 · [part 2](timeline-indices-2.md)


On this page (primary values; all values and sources are in each block):

| Symbol | Name | Vietnamese | Stage | Formula | ICSI | IVF | Evidence |
|---|---|---|---|---|---|---|---|
| [VP](#vp--pronuclear-duration-vp) | Pronuclear duration | Thời gian tiền nhân | [Zygote](stages/zygote.md) | tPNf − tPNa | 15 h (derived: diff-of-medians, tPNf − tPNa) | | ⚠ needs-check |
| [cc1](#cc1--cell-cycle-1-cc1) | Cell cycle 1 | Chu kỳ tế bào 1 | [Cleavage – 2 cells](stages/cleavage-2.md) | ESHRE: ECC1 = t2 − tPB2 ✔ | | | ⚠ needs-check |
| [cc2](#cc2--cell-cycle-2-cc2) | Cell cycle 2 | Chu kỳ tế bào 2 | [Cleavage – 4 cells](stages/cleavage-4.md) | t3 − t2 | 11.1 h (derived: diff-of-medians, t3 − t2) | | ⚠ needs-check |
| [cc2b](#cc2b--cc2b--ecc2-cc2b) | cc2b / ECC2 | cc2b / ECC2 | [Cleavage – 4 cells](stages/cleavage-4.md) | t4 − t2 | | | ⚠ needs-check |
| [cc3](#cc3--cell-cycle-3-cc3) | Cell cycle 3 | Chu kỳ tế bào 3 | [Cleavage – 8 cells](stages/cleavage-8.md) | t5 − t3 ([EU-006]) | 13.1 h (derived: diff-of-medians, t5 − t3 (≈ 13,1 h)) | | 🔶 conflict |
| [ECC3](#ecc3--embryo-cell-cycle-3-ecc3) | Embryo cell cycle 3 | Chu kỳ phôi 3 | [Cleavage – 8 cells](stages/cleavage-8.md) | t8 − t4 | | | ⚠ needs-check |
| [s2](timeline-indices-2.md#s2--cleavage-2-synchrony-s2) | Cleavage 2 synchrony | Đồng bộ lần phân cắt 2 | [Cleavage – 4 cells](stages/cleavage-4.md) | t4 − t3 | 1.4 h (derived: diff-of-medians, t4 − t3) | | ⚠ needs-check |
| [s3](timeline-indices-2.md#s3--cleavage-3-synchrony-s3) | Cleavage 3 synchrony | Đồng bộ lần phân cắt 3 | [Cleavage – 8 cells](stages/cleavage-8.md) | t8 − t5 | 8.8 h (derived: diff-of-medians, t8 − t5) | | ⚠ needs-check |
| [t5−t2](timeline-indices-2.md#t5t2--t5--t2-t5-t2) | t5 − t2 | t5 − t2 | [Cleavage – 8 cells](stages/cleavage-8.md) | | | | ⚠ needs-check |
| [tB−tSB](timeline-indices-2.md#tbtsb--blastocyst-formation-rate-tb-tsb) | Blastocyst formation rate | Tốc độ tạo phôi nang | [Blastocyst](stages/blastocyst.md) | | 10.9 h (derived: diff-of-medians, ) | | ⚠ needs-check |

hpi = hours post insemination. See also [the quick reference](quick-reference.md).

## VP — Pronuclear duration [vp]

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Pronuclear duration | Thời gian tiền nhân | 前核持続時間 | `vp` |

### Summary

Pronuclear duration: appearance to disappearance, approximately 15 hours.

| Field | Value |
|---|---|
| Symbol | VP |
| Kind | index |
| Stage | [Zygote](stages/zygote.md) |
| Formula | tPNf − tPNa |
| Evidence | ⚠ needs-check |
| Record cites | INT-001 table 2 [O] |

TL4 relevance: Not included in the ESHRE 2020 table; the value is a difference of medians ⚠.

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| ICSI | | 15 h (derived: diff-of-medians, tPNf − tPNa) | Difference of [INT-001] medians | INT-001 table 2 [O] | ⚠ needs-check |
| ICSI | note | Difference of two medians, not the median of differences. | | | |

### Differentiate from

— (nothing recorded in the source for this item)

### Related scenarios

— (nothing recorded in the source for this item)

### Further detail (source documents)

- The original definition by [EU-006, 2014] has not been read ⚠; VP is absent from the ESHRE 2020 table (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#vp`).
- Like cc2, s2 and s3, the value is calculated from medians of [INT-001] Table 2 and shown in the app with ⚠ "derived" (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#chi-so`).

### Search keywords (VI / JA / EN)

- VI: Thời gian tiền nhân
- JA: 前核持続時間
- EN: Pronuclear duration · VP
- IDs / labels: `vp` · `VP`

### Sources

- Sources (year, kind, licence class, read level): `INT-001` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#vp`

## cc1 — Cell cycle 1 [cc1]

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cell cycle 1 | Chu kỳ tế bào 1 | 細胞周期1 | `cc1` |

### Summary

Duration of the first cell cycle (until the 2-cell stage).

| Field | Value |
|---|---|
| Symbol | cc1 |
| Kind | index |
| Stage | [Cleavage – 2 cells](stages/cleavage-2.md) |
| Formula | ESHRE: ECC1 = t2 − tPB2 ✔ |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R] |

TL4 relevance: ESHRE measures from tPB2; another convention starts at t0 ⚠.

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

— (nothing recorded in the source for this item)

### Related scenarios

— (nothing recorded in the source for this item)

### Search keywords (VI / JA / EN)

- VI: Chu kỳ tế bào 1
- JA: 細胞周期1
- EN: Cell cycle 1 · cc1
- IDs / labels: `cc1`

### Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#cc1`

## cc2 — Cell cycle 2 [cc2]

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cell cycle 2 | Chu kỳ tế bào 2 | 細胞周期2 | `cc2` |

### Summary

Time spent at 2 cells. A very short duration (under 5 hours) means the next division occurs too early.

| Field | Value |
|---|---|
| Symbol | cc2 |
| Kind | index |
| Stage | [Cleavage – 4 cells](stages/cleavage-4.md) |
| Formula | t3 − t2 |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R]; INT-702 [U]; INT-001 table 2 [O] |

TL4 relevance: The kinetics calculator flags cc2 < 5 h; long imaging intervals can make cc2 falsely short.

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| ICSI | | 11.1 h (derived: diff-of-medians, t3 − t2) | Difference of [INT-001] medians | INT-001 table 2 [O] | ⚠ needs-check |
| ICSI | note | Difference of two medians, not the median of differences. | | | |
| Threshold | | max 5 h; < 5 h | | EU-001 section 4 [R]; IMG-260 section 3.1.2 [O] | ✔ verified |

### Differentiate from

— (nothing recorded in the source for this item)

### Related scenarios

— (nothing recorded in the source for this item)

### Further detail (source documents)

- A cc2 median reported directly (not as a difference of medians) exists only in one 2010 study: 11.1 ± 2.2 h, quoted second-hand ⚠ [US-006, 2010] (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#chi-so`).
- Table 2 of [INT-001] gives percentiles for each single milestone only and has no cc2, s2 or s3 column, so these indices cannot be raised to ✔; the app shows them with ⚠ "derived" (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#chi-so`).
- cc2 < 5 h is a sign of direct or rapid cleavage ✔ (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#cc2`).

### Search keywords (VI / JA / EN)

- VI: Chu kỳ tế bào 2
- JA: 細胞周期2
- EN: Cell cycle 2 · cc2
- IDs / labels: `cc2`

### Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-007` (2020, consensus-guideline, restricted, fulltext) · `IMG-260` (2024, review, open, fulltext) · `INT-001` (2024, observational, open, fulltext) · `INT-702` (?, observational, unknown, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#cc2`

## cc2b — cc2b / ECC2 [cc2b]

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| cc2b / ECC2 | cc2b / ECC2 | cc2b / ECC2 | `cc2b` |

### Summary

Time from 2 to 4 cells (t4 − t2).

| Field | Value |
|---|---|
| Symbol | cc2b |
| Kind | index |
| Stage | [Cleavage – 4 cells](stages/cleavage-4.md) |
| Formula | t4 − t2 |
| Evidence | ⚠ needs-check |
| Record cites | INT-001 table 2 [O] |

TL4 relevance: Called ECC2 in ESHRE nomenclature.

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

— (nothing recorded in the source for this item)

### Related scenarios

— (nothing recorded in the source for this item)

### Search keywords (VI / JA / EN)

- VI: cc2b / ECC2 · chu kỳ phôi 2 (= cc2b: t4 − t2)
- JA: cc2b / ECC2
- EN: cc2b / ECC2 · cc2b · ECC2 · embryo cell cycle 2
- IDs / labels: `cc2b`

### Sources

- Sources (year, kind, licence class, read level): `INT-001` (2024, observational, open, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#cc2b`

## cc3 — Cell cycle 3 [cc3]

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cell cycle 3 | Chu kỳ tế bào 3 | 細胞周期3 | `cc3` |

### Summary

The third cell cycle. Two notation systems calculate it differently.

| Field | Value |
|---|---|
| Symbol | cc3 |
| Kind | index |
| Stage | [Cleavage – 8 cells](stages/cleavage-8.md) |
| Formula | t5 − t3 ([EU-006]) |
| Evidence | 🔶 conflict |
| Record cites | INT-702 [U]; EU-007 table II [R] |

TL4 relevance: Specify [EU-006] (t5 − t3) or ESHRE (cc3a–d).

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| ICSI ★ | [EU-006] (t5 − t3) | 13.1 h (derived: diff-of-medians, t5 − t3 (≈ 13,1 h)) | Difference of [INT-001] medians | INT-702 [U] | 🔶 conflict |
| ICSI | ESHRE cc3a–d | t5/t6/t7/t8 − t4 | | EU-007 table II [R] | 🔶 conflict |
| ICSI | app display text | ≈ 13.1 h ([EU-006]) · cc3a–d (ESHRE) | | | 🔶 conflict |
| ICSI | note | Two different notation systems; the ≈ value is a difference of medians. | | | |

### Differentiate from

— (nothing recorded in the source for this item)

### Related scenarios

— (nothing recorded in the source for this item)

### Search keywords (VI / JA / EN)

- VI: Chu kỳ tế bào 3 · chu kỳ tế bào 3 theo ESHRE, tính riêng từng tế bào (cc3a–d), khác hệ [EU-006] t5 − t3
- JA: 細胞周期3
- EN: Cell cycle 3 · cc3 · cc3a / cc3a–d · third cell cycle per blastomere (ESHRE)
- IDs / labels: `cc3`

### Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext) · `INT-702` (?, observational, unknown, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#cc3`

## ECC3 — Embryo cell cycle 3 [ecc3]

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Embryo cell cycle 3 | Chu kỳ phôi 3 | 胚周期3 | `ecc3` |

### Summary

Third embryo cell cycle: from 4 to 8 cells (t8 − t4).

| Field | Value |
|---|---|
| Symbol | ECC3 |
| Kind | index |
| Stage | [Cleavage – 8 cells](stages/cleavage-8.md) |
| Formula | t8 − t4 |
| Evidence | ⚠ needs-check |
| Record cites | EU-007 table II [R] |

TL4 relevance: According to the ESHRE 2020 table.

### Recognition features

— (nothing recorded in the source for this item)

### Figures (numbers)

— (nothing recorded in the source for this item)

### Differentiate from

— (nothing recorded in the source for this item)

### Related scenarios

— (nothing recorded in the source for this item)

### Search keywords (VI / JA / EN)

- VI: Chu kỳ phôi 3
- JA: 胚周期3
- EN: Embryo cell cycle 3 · ECC3
- IDs / labels: `ecc3` · `ECC3`

### Sources

- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#ecc3`
