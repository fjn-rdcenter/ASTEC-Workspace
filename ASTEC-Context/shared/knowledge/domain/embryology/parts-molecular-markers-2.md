---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Structures not visible with normal optics, and drawing markers (part 2)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: [part 1](parts-molecular-markers.md) · part 2 · [part 3](parts-molecular-markers-3.md)


## Recognition features

One block per structure: how it looks, tooltip text of the app, where it occurs.

### meiotic-spindle — Meiotic spindle (MII spindle)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Meiotic spindle (MII spindle) | Thoi giảm phân (II) | 紡錘体 | `meiotic-spindle` |

How it looks: Invisible by routine microscopy; PolScope shows a birefringent band near PB1.

Short description: Meiotic spindle: the chromosome-segregating apparatus (visible only with PolScope).

Long description: Molecular level. The spindle lies near PB1 but may be displaced; PB1 presence does not guarantee a ready MII spindle.

Plain explanation: The chromosome-segregating apparatus in the oocyte; not visible by ordinary viewing.

TL4 relevance: Not visible in HMC images – do not annotate.

| Field | Value |
|---|---|
| Term key | `meiotic-spindle` |
| Layer | molecular |
| Visibility | polscope-only |
| Stages | [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Thoi giảm phân (II) / 紡錘体 / Meiotic spindle (MII spindle)

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#meiotic-spindle`

### parental-genomes — Parental genomes (on the first mitotic spindle)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Parental genomes (on the first mitotic spindle) | Bộ gen cha / mẹ (trên thoi phân bào đầu tiên) | 両親由来ゲノム | `parental-genomes` |

How it looks: Not visible by routine microscopy.

Short description: Paternal/maternal genomes on the first mitotic spindle (molecular level).

Long description: The two genomes meet only on the first mitotic spindle – humans have no nuclear-fusion 'syngamy' step.

Plain explanation: Paternal and maternal genomes, brought together only at first cleavage.

TL4 relevance: A mechanistic illustration layer, not an image feature.

| Field | Value |
|---|---|
| Term key | `parental-genomes` |
| Layer | molecular |
| Visibility | stain-only |
| Stages | [Zygote](stages/zygote.md) |
| Evidence | ✔ verified |
| Record cites | EU-206 [O] |

Keywords: Bộ gen cha / mẹ (trên thoi phân bào đầu tiên) / 両親由来ゲノム / Parental genomes (on the first mitotic spindle)

Sources:
- Sources (year, kind, licence class, read level): `EU-206` (2021, observational, open, abstract)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#parental-genomes`

### embryonic-genome-activation — Embryonic genome activation

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Embryonic genome activation | Hoạt hóa bộ gen phôi | 胚性ゲノム活性化 | `embryonic-genome-activation` |

How it looks: Not visible by routine microscopy.

Short description: Embryonic genome activation (EGA) – molecular level.

Long description: In humans, major embryonic genome activation occurs at 4–8 cells (earlier in mice, at 2 cells).

Plain explanation: When the embryo starts using its own genes.

TL4 relevance: Explains why embryos often arrest at 4–8 cells.

| Field | Value |
|---|---|
| Term key | `embryonic-genome-activation` |
| Layer | molecular |
| Visibility | stain-only |
| Stages | [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) |
| Evidence | ⚠ needs-check |
| Record cites | INT-209 [U]; EU-215 [O] |

Keywords: Hoạt hóa bộ gen phôi / 胚性ゲノム活性化 · ZGA / Embryonic genome activation · EGA (ZGA)

Sources:
- Sources (year, kind, licence class, read level): `EU-215` (2022, observational, open, abstract) · `INT-209` (2010, review, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#embryonic-genome-activation`

### apical-polarity — Apical polarity (apical domain)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Apical polarity (apical domain) | Phân cực đỉnh (miền đỉnh phôi bào) | 頂端極性 | `apical-polarity` |

How it looks: Not visible by routine microscopy.

Short description: Apical polarity in outer cells (molecular level).

Long description: Outer cells become polarized and form TE; the mechanism is known mainly from mice ⚠.

Plain explanation: Signals determining which cells form the outer layer.

TL4 relevance: Not visible in the image.

| Field | Value |
|---|---|
| Term key | `apical-polarity` |
| Layer | molecular |
| Visibility | stain-only |
| Stages | [Morula](stages/morula.md) |
| Evidence | ✔ verified |
| Record cites | EU-210 [O] |

Keywords: Phân cực đỉnh (miền đỉnh phôi bào) / 頂端極性 · アピカルドメイン / Apical polarity (apical domain)

Sources:
- Sources (year, kind, licence class, read level): `EU-210` (2021, observational, open, abstract)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#apical-polarity`

### icm-lineage-nanog-gata6 — ICM lineage: epiblast / primitive endoderm (NANOG / GATA6)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| ICM lineage: epiblast / primitive endoderm (NANOG / GATA6) | Phân dòng ICM: nguyên bào phôi / nội bì nguyên thủy | エピブラスト／原始内胚葉 | `icm-lineage-nanog-gata6` |

How it looks: Not visible by routine microscopy.

Short description: Two ICM lineages (NANOG / GATA6) – molecular level.

Long description: ICM segregates into epiblast and primitive endoderm; NANOG/GATA6 marker evidence is mainly from mice ⚠.

Plain explanation: The ICM further separates into two distinct cell groups.

TL4 relevance: Not visible in the image.

| Field | Value |
|---|---|
| Term key | `icm-lineage-nanog-gata6` |
| Layer | molecular |
| Visibility | stain-only |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Phân dòng ICM: nguyên bào phôi / nội bì nguyên thủy / エピブラスト／原始内胚葉 / ICM lineage: epiblast / primitive endoderm (NANOG / GATA6) · EPI / PrE

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#icm-lineage-nanog-gata6`

### marker-warn — Warning marker

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Warning marker | Dấu cảnh báo | 注意マーク | `marker-warn` |

How it looks: Orange dashed ring: marks an atypical feature needing attention.

Short description: Orange dashed ring: marks an atypical feature needing attention.

Long description: An app symbol, not an embryo structure.

Plain explanation: Orange dashed ring: marks an atypical feature needing attention.

TL4 relevance: An app symbol, not an embryo structure.

| Field | Value |
|---|---|
| Term key | `marker-warn` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Dấu cảnh báo / 注意マーク / Warning marker

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-bat-thuong`

### marker-bad — Unfavorable marker

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Unfavorable marker | Dấu bất lợi | 不利な所見のマーク | `marker-bad` |

How it looks: Pink dashed ring: marks an unfavorable feature.

Short description: Pink dashed ring: marks an unfavorable feature.

Long description: An app symbol, not an embryo structure.

Plain explanation: Pink dashed ring: marks an unfavorable feature.

TL4 relevance: An app symbol, not an embryo structure.

| Field | Value |
|---|---|
| Term key | `marker-bad` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Dấu bất lợi / 不利な所見のマーク / Unfavorable marker

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#phan-cat-bat-thuong`

### interval-lt-5h — Interval < 5 hours

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Interval < 5 hours | Khoảng < 5 giờ | 間隔< 5時間 | `interval-lt-5h` |

How it looks: t2 → t3 interval under 5 hours (cc2 < 5 h).

Short description: t2 → t3 interval under 5 hours (cc2 < 5 h).

Long description: A sign of rapid/direct cleavage; long imaging intervals may mislead.

Plain explanation: t2 → t3 interval under 5 hours (cc2 < 5 h).

TL4 relevance: A sign of rapid/direct cleavage; long imaging intervals may mislead.

| Field | Value |
|---|---|
| Term key | `interval-lt-5h` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Khoảng < 5 giờ / 間隔< 5時間 / Interval < 5 hours

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#cc2`

### tripolar-spindle — Tripolar spindle

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Tripolar spindle | Thoi ba cực | 三極紡錘体 | `tripolar-spindle` |

How it looks: Tripolar spindle: one cell divides directly into three.

Short description: Tripolar spindle: one cell divides directly into three.

Long description: A common mechanism of 1 → 3 direct cleavage.

Plain explanation: Tripolar spindle: one cell divides directly into three.

TL4 relevance: A common mechanism of 1 → 3 direct cleavage.

| Field | Value |
|---|---|
| Term key | `tripolar-spindle` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Thoi ba cực / 三極紡錘体 / Tripolar spindle

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#dc`

### te-zona-gap — TE–zona gap

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| TE–zona gap | Khe TE – zona | TE–透明帯間隙 | `te-zona-gap` |

How it looks: The gap between TE and the zona during blastocyst collapse.

Short description: The gap between TE and the zona during blastocyst collapse.

Long description: Volume reduction ≥ 50 % with TE separation from the zona indicates collapse.

Plain explanation: The gap between TE and the zona during blastocyst collapse.

TL4 relevance: Volume reduction ≥ 50 % with TE separation from the zona indicates collapse.

| Field | Value |
|---|---|
| Term key | `te-zona-gap` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-744 methods [U] |

Keywords: Khe TE – zona / TE–透明帯間隙 / TE–zona gap

Sources:
- Sources (year, kind, licence class, read level): `EU-744` (2020, observational, unknown, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#co-sup`

### technical-hole — Procedural opening

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Procedural opening | Lỗ kỹ thuật | 操作孔 | `technical-hole` |

How it looks: A procedural zona opening (laser/ICSI/biopsy).

Short description: A procedural zona opening (laser/ICSI/biopsy).

Long description: Different from natural hatching openings – review manipulation history.

Plain explanation: A procedural zona opening (laser/ICSI/biopsy).

TL4 relevance: Different from natural hatching openings – review manipulation history.

| Field | Value |
|---|---|
| Term key | `technical-hole` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Lỗ kỹ thuật / 操作孔 / Procedural opening

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoat-mang`

### normal-size-reference — Reference size

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Reference size | Kích thước tham chiếu | 参照サイズ | `normal-size-reference` |

How it looks: Reference ring for normal oocyte size.

Short description: Reference ring for normal oocyte size.

Long description: Compare with giant oocytes > 180 µm.

Plain explanation: Reference ring for normal oocyte size.

TL4 relevance: Compare with giant oocytes > 180 µm.

| Field | Value |
|---|---|
| Term key | `normal-size-reference` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Kích thước tham chiếu / 参照サイズ / Reference size

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-khong-lo`

### post-warm — Post-warming

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Post-warming | Sau rã đông | 融解後 | `post-warm` |

How it looks: A warmed blastocyst undergoing re-expansion.

Short description: A warmed blastocyst undergoing re-expansion.

Long description: Timed from warming, not t0.

Plain explanation: A warmed blastocyst undergoing re-expansion.

TL4 relevance: Timed from warming, not t0.

| Field | Value |
|---|---|
| Term key | `post-warm` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-007 [R] |

Keywords: Sau rã đông / 融解後 / Post-warming

Sources:
- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/06-tru-dong#sau-ra-dong-tl`

### scale-20um — 20 µm scale bar

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| 20 µm scale bar | Thước 20 µm | 20 µmスケール | `scale-20um` |

How it looks: 20 µm scale bar.

Short description: 20 µm scale bar.

Long description: All drawings use the same scale: 1 unit = 1 µm.

Plain explanation: 20 µm scale bar.

TL4 relevance: All drawings use the same scale: 1 unit = 1 µm.

| Field | Value |
|---|---|
| Term key | `scale-20um` |
| Layer | marker |
| Visibility | hmc |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Thước 20 µm / 20 µmスケール / 20 µm scale bar

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-kich-thuoc`
