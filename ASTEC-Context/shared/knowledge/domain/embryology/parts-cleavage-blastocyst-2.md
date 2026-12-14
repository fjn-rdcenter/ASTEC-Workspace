---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Structures of the cleavage embryo, morula and blastocyst (parts shown in the figures) (part 2)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: [part 1](parts-cleavage-blastocyst.md) · part 2 · [part 3](parts-cleavage-blastocyst-3.md)


## Recognition features

One block per structure: how it looks, tooltip text of the app, where it occurs.

### polar-body — Polar body

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Polar body | Thể cực (PB1 trước thụ tinh; PB2 sau thụ tinh) | 極体 (第一極体 / 第二極体) | `polar-body` |

How it looks: A small sphere within the perivitelline space.

Short description: Polar body: a small cell extruded during meiosis, not the embryo.

Long description: PB1 is present in MII oocytes; PB2 appears after fertilization. They persist for days, then degenerate; exclude them from embryo cell counts.

Plain explanation: A small cell extruded during oocyte meiosis; not part of the embryo.

TL4 relevance: Do not count polar bodies as cells or fragments.

| Field | Value |
|---|---|
| Term key | `polar-body` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) · [Morula](stages/morula.md) · [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Thể cực (PB1 trước thụ tinh; PB2 sau thụ tinh) / 極体 (第一極体 / 第二極体) / Polar body

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#polar-body`

### blastomere — Blastomere

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Blastomere | Phôi bào (tế bào phôi) | 割球 | `blastomere` |

How it looks: Finely granular spherical masses, each with one nucleus.

Short description: Blastomere: one cell of a cleavage-stage embryo.

Long description: The embryo does not grow during cleavage: daughter cells get smaller (2 cells ~87 µm, 4 cells ~69 µm, 8 cells ~55 µm – inferred from volume conservation ⚠).

Plain explanation: A single cell of a cleaving embryo.

TL4 relevance: Count blastomeres in the clearest plane; overlapping cells require multiple planes.

| Field | Value |
|---|---|
| Term key | `blastomere` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Phôi bào (tế bào phôi) / 割球 / Blastomere

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#blastomere`

### cleavage-furrow — Cleavage furrow

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cleavage furrow | Rãnh phân cắt | 分割溝 | `cleavage-furrow` |

How it looks: The constriction between two separating cells.

Short description: Cleavage furrow: the constriction during cell division.

Long description: t2, t3… are the first frames with complete furrow separation. A disappearing furrow may indicate reverse cleavage or merely occlusion.

Plain explanation: The constriction formed when a cell divides in two.

TL4 relevance: Used to determine the t_n landmark frame.

| Field | Value |
|---|---|
| Term key | `cleavage-furrow` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) |
| Evidence | ✔ verified |
| Record cites | EU-007 [R] |

Keywords: Rãnh phân cắt / 分割溝 / Cleavage furrow

Sources:
- Sources (year, kind, licence class, read level): `EU-007` (2020, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#cleavage-furrow`

### fragment — Fragmentation / fragment

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Fragmentation / fragment | Mảnh vỡ bào tương | フラグメンテーション | `fragment` |

How it looks: Small anucleate cytoplasmic fragments between cells.

Short description: Fragment: membrane-bound anucleate cytoplasm detached from a cell.

Long description: Assess as % embryo volume: < 10 %, 10–25 %, > 25 %. Blastomeres < 45 µm (D2) / < 40 µm (D3) are mostly anucleate.

Plain explanation: A detached anucleate piece of cytoplasm.

TL4 relevance: Distinguish from polar bodies (peripheral, present from D0) and small nucleated cells.

| Field | Value |
|---|---|
| Term key | `fragment` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Figures (numbers):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Size | | max 45 µm; < 45 µm (D2) / < 40 µm (D3) | Most blastomeres are anucleate | record: EU-001 [R] | ✔ verified |

Keywords: Mảnh vỡ bào tương / フラグメンテーション / Fragmentation / fragment

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#manh-vo`

### compaction — Compaction

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Compaction | Nén chặt | コンパクション | `compaction` |

How it looks: Cell boundaries gradually fade.

Short description: Compaction: cells adhere into a mass.

Long description: Begins at tSC and completes at tM. Partial compaction leaves excluded cell or extruded cells.

Plain explanation: Cells press together and lose their boundaries.

TL4 relevance: tSC/tM are difficult to pinpoint because boundaries fade gradually.

| Field | Value |
|---|---|
| Term key | `compaction` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Morula](stages/morula.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Nén chặt / コンパクション / Compaction

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#compaction`

### morula — Morula

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Morula | Phôi dâu | 桑実胚 | `morula` |

How it looks: A finely granular round mass with almost invisible cell boundaries.

Short description: Morula: a compacted cell mass (D4).

Long description: The mass shrinks during compaction, making the perivitelline space appear wider.

Plain explanation: A D4 embryo resembling a mulberry.

TL4 relevance: Record complete or partial compaction.

| Field | Value |
|---|---|
| Term key | `morula` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Morula](stages/morula.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Phôi dâu / 桑実胚 / Morula

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#morula`

### early-blastocyst-cells — Early blastocyst (cavitating) cells

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Early blastocyst (cavitating) cells | Tế bào phôi nang sớm (đang tạo khoang) | 初期胚盤胞 | `early-blastocyst-cells` |

How it looks: An undifferentiated cell mass around a small cavity.

Short description: Early blastocyst cells (stages 1–2), ICM/TE not yet gradable.

Long description: ICM and TE are not graded at expansion stages 1–2.

Plain explanation: Newly cavitating blastocyst cells, not yet clearly separated into two types.

TL4 relevance: Do not assign ICM/TE grades at expansion < 3.

| Field | Value |
|---|---|
| Term key | `early-blastocyst-cells` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Tế bào phôi nang sớm (đang tạo khoang) / 初期胚盤胞 / Early blastocyst (cavitating) cells

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#early-blastocyst-cells`

### blastocoel — Blastocoel (blastocyst cavity)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Blastocoel (blastocyst cavity) | Khoang phôi nang | 胞胚腔 | `blastocoel` |

How it looks: The clear central region of the blastocyst.

Short description: Blastocoel: fluid-filled cavity.

Long description: Expansion stages 1–6 reflect cavity size: stage 1 < ½, stage 2 ≥ ½, stage 3 full.

Plain explanation: The fluid-filled cavity inside the blastocyst.

TL4 relevance: tSB = first frame showing a cavity.

| Field | Value |
|---|---|
| Term key | `blastocoel` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Khoang phôi nang / 胞胚腔 · 胚盤胞腔 / Blastocoel (blastocyst cavity)

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#blastocoel`

### te — Trophectoderm

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Trophectoderm | Lá nuôi phôi | 栄養外胚葉（TE） | `te` |

How it looks: A thin ring of flattened cells surrounding the cavity.

Short description: TE: the outer cell layer, which forms the placenta.

Long description: Grade A–D. TE is the strongest live-birth predictor in the Gardner code.

Plain explanation: The outermost cell layer of the blastocyst.

TL4 relevance: TE grade is the most important Gardner component.

| Field | Value |
|---|---|
| Term key | `te` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Lá nuôi phôi / 栄養外胚葉（TE） / Trophectoderm · TE

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#te`

### icm — Inner cell mass

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Inner cell mass | Khối tế bào bên trong | 内部細胞塊 | `icm` |

How it looks: A dark cell cluster at one pole, attached to TE.

Short description: Inner cell mass (ICM): forms the fetus.

Long description: Grade A–D. ICM may lie outside the focal plane, falsely suggesting absence; scan multiple planes.

Plain explanation: The cell cluster that will develop into the fetus.

TL4 relevance: Scan ≥ 5 planes before assigning ICM grade D.

| Field | Value |
|---|---|
| Term key | `icm` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Khối tế bào bên trong / 内部細胞塊 / Inner cell mass · ICM

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#icm`

### herniating-te — Herniating trophectoderm

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Herniating trophectoderm | TE thoát vị qua lỗ zona | 透明帯から脱出する栄養外胚葉 | `herniating-te` |

How it looks: A cell bulge protruding through the coat opening.

Short description: TE emerging from the zona pellucida.

Long description: Expansion stage 5. The schematic uses a neutral hatching location because no human source establishes its position 🔶.

Plain explanation: The part of the embryo emerging from the coat.

TL4 relevance: tHN = onset of emergence.

| Field | Value |
|---|---|
| Term key | `herniating-te` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: TE thoát vị qua lỗ zona / 透明帯から脱出する栄養外胚葉 / Herniating trophectoderm

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#herniating-te`

### zona-opening — Zona opening (hatching site / laser hole)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Zona opening (hatching site / laser hole) | Lỗ mở zona (vị trí thoát màng / lỗ laser) | 透明帯開口部 | `zona-opening` |

How it looks: An opening in the zona pellucida ring.

Short description: An opening in the zona pellucida during hatching.

Long description: A natural hatching opening or procedural opening (laser, ICSI, biopsy); manipulation history distinguishes them.

Plain explanation: An opening in the outer coat allowing embryo emergence.

TL4 relevance: Record procedure metadata to avoid confusion with spontaneous hatching.

| Field | Value |
|---|---|
| Term key | `zona-opening` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Lỗ mở zona (vị trí thoát màng / lỗ laser) / 透明帯開口部 / Zona opening (hatching site / laser hole)

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#zona-opening`

### cytoplasmic-strings — Cytoplasmic strings

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cytoplasmic strings | Sợi bào tương | 細胞質ストリングス | `cytoplasmic-strings` |

How it looks: Fine strands span the cavity, connecting two cells at their ends.

Short description: Cytoplasmic strings connect cells across the cavity.

Long description: Seen in most time-lapse blastocysts; a favorable sign, not an abnormality.

Plain explanation: Fine strands connecting cells across the blastocoel.

TL4 relevance: Small region: the app enlarges the touch target.

| Field | Value |
|---|---|
| Term key | `cytoplasmic-strings` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Sợi bào tương / 細胞質ストリングス / Cytoplasmic strings

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#cytoplasmic-strings`

### nucleus — Nucleus (blastomere nuclear status)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Nucleus (blastomere nuclear status) | Nhân (tình trạng nhân của phôi bào) | 核 | `nucleus` |

How it looks: A small bright circle within a blastomere, sometimes with a nucleolus.

Short description: Blastomere nucleus: normally one nucleus per cell.

Long description: Nuclei are visible only briefly between divisions and in 1–2 focal planes; multiple nuclei in one cell indicate multinucleation (MNB).

Plain explanation: The structure containing each cell's genome.

TL4 relevance: Nuclear counting requires appropriate timing and multiple planes; MNB labels specify ≥ 2 or ≥ 3.

| Field | Value |
|---|---|
| Term key | `nucleus` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Differentiate from:

Phenomena that must be told apart from this structure: [Oocyte vacuole > 25 µm](phenomena/oocyte.md#khong-bao--oocyte-vacuole--25-μm)

Keywords: Nhân (tình trạng nhân của phôi bào) / 核 / Nucleus (blastomere nuclear status)

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#nucleus`

### excluded-cell — Excluded cell

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Excluded cell | Tế bào bị loại (nằm ngoài khối nén) | 排除細胞 | `excluded-cell` |

How it looks: A round cell outside the compacted mass, within the perivitelline space.

Short description: Excluded cell: does not participate in compaction.

Long description: Excluded cell previously had a nucleus and underwent cleavage, unlike fragments and polar bodies. Partial compaction includes exclusion and extrusion.

Plain explanation: A cell left outside the morula mass.

TL4 relevance: Review D2–D4 backward to distinguish it from a fragment.

| Field | Value |
|---|---|
| Term key | `excluded-cell` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Morula](stages/morula.md) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 [R]; EU-314 [P] |

Keywords: Tế bào bị loại (nằm ngoài khối nén) / 排除細胞 / Excluded cell

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext) · `EU-314` (2021, observational, private, title)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#excluded-cell`

### endometrium — endometrium

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| | | | `endometrium` |

How it looks: Schematic – not to microscopic scale.

Short description: Endometrium: the uterine lining where implantation occurs.

Long description: The endometrial epithelium receives the embryo during the "implantation window"; the embryo attaches, embeds in the stroma, and the epithelium closes above it (~D10–12).

Plain explanation: The uterine lining to which the embryo attaches and into which it embeds.

TL4 relevance: Outside time-lapse scope; background only.

| Field | Value |
|---|---|
| Term key | `endometrium` |
| Layer | visible |
| Visibility | hmc |
| Stages | [After D7 – implantation and embryonic development](stages/post-d7.md) |
| Evidence | ⚠ needs-check |
| Record cites | US-205 [U] |

Keywords:  /  /

Sources:
- Sources (year, kind, licence class, read level): `US-205` (1987, other, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/05-sau-D7#lam-to`

### syncytiotrophoblast — syncytiotrophoblast

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| | | | `syncytiotrophoblast` |

How it looks: Schematic – not to microscopic scale.

Short description: Syncytiotrophoblast: the outer trophoblast layer that invades the endometrium and secretes hCG.

Long description: TE differentiates into syncytiotrophoblast (multinucleated, without cell boundaries) and cytotrophoblast; the former invades the endometrium and secretes hCG, the earliest pregnancy signal.

Plain explanation: A fused cell layer invading the endometrium and secreting the pregnancy hormone hCG.

TL4 relevance: Explains why hCG testing becomes positive about 1 week after implantation.

| Field | Value |
|---|---|
| Term key | `syncytiotrophoblast` |
| Layer | visible |
| Visibility | hmc |
| Stages | [After D7 – implantation and embryonic development](stages/post-d7.md) |
| Evidence | ⚠ needs-check |
| Record cites | US-205 [U] |

Keywords:  /  /

Sources:
- Sources (year, kind, licence class, read level): `US-205` (1987, other, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/05-sau-D7#lam-to`

### cytotrophoblast — cytotrophoblast

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| | | | `cytotrophoblast` |

How it looks: Schematic – not to microscopic scale.

Short description: Cytotrophoblast: the inner trophoblast layer with distinct cell boundaries.

Long description: The trophoblast cell layer beneath the syncytiotrophoblast; continues dividing to supply cells to it.

Plain explanation: The inner cellular layer of the future placenta.

TL4 relevance: Background, not observable in IVF.

| Field | Value |
|---|---|
| Term key | `cytotrophoblast` |
| Layer | visible |
| Visibility | hmc |
| Stages | [After D7 – implantation and embryonic development](stages/post-d7.md) |
| Evidence | ⚠ needs-check |
| Record cites | US-205 [U] |

Keywords:  /  /

Sources:
- Sources (year, kind, licence class, read level): `US-205` (1987, other, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/05-sau-D7#lam-to`

### embryonic-disc — embryonic-disc

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| | | | `embryonic-disc` |

How it looks: Schematic – not to microscopic scale.

Short description: Bilaminar embryonic disc (epiblast / hypoblast) – the origin of the fetus.

Long description: ICM separates into epiblast and hypoblast, forming a bilaminar disc between the amniotic cavity and yolk sac (week 2).

Plain explanation: A bilaminar cell sheet that develops into the fetal body.

TL4 relevance: The blastocyst ICM is the precursor of the embryonic disc.

| Field | Value |
|---|---|
| Term key | `embryonic-disc` |
| Layer | visible |
| Visibility | hmc |
| Stages | [After D7 – implantation and embryonic development](stages/post-d7.md) |
| Evidence | ⚠ needs-check |
| Record cites | US-205 [U] |

Keywords:  /  /

Sources:
- Sources (year, kind, licence class, read level): `US-205` (1987, other, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/05-sau-D7#tuan-2-8`

### amniotic-cavity — amniotic-cavity

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| | | | `amniotic-cavity` |

How it looks: Schematic – not to microscopic scale.

Short description: Amniotic cavity: the cavity forming above the embryonic disc.

Long description: The amniotic cavity appears within the epiblast in week 2 and later surrounds the fetus.

Plain explanation: A fluid-filled cavity above the embryonic disc that later forms the amniotic sac.

TL4 relevance: Week 2 background.

| Field | Value |
|---|---|
| Term key | `amniotic-cavity` |
| Layer | visible |
| Visibility | hmc |
| Stages | [After D7 – implantation and embryonic development](stages/post-d7.md) |
| Evidence | ⚠ needs-check |
| Record cites | US-205 [U] |

Keywords:  /  /

Sources:
- Sources (year, kind, licence class, read level): `US-205` (1987, other, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/05-sau-D7#tuan-2-8`

### yolk-sac — yolk-sac

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| | | | `yolk-sac` |

How it looks: Schematic – not to microscopic scale.

Short description: Yolk sac: the cavity below the embryonic disc.

Long description: The primary then secondary yolk sac (CS6a) lies below the hypoblast; the first structure seen inside the gestational sac on early ultrasound.

Plain explanation: A small sac below the embryonic disc; appears as a small circle on early ultrasound.

TL4 relevance: Week 2 background – links to clinical outcomes.

| Field | Value |
|---|---|
| Term key | `yolk-sac` |
| Layer | visible |
| Visibility | hmc |
| Stages | [After D7 – implantation and embryonic development](stages/post-d7.md) |
| Evidence | ⚠ needs-check |
| Record cites | US-205 [U] |

Keywords:  /  /

Sources:
- Sources (year, kind, licence class, read level): `US-205` (1987, other, unknown, excerpt)
- Source documents: `doc:EE-docs/embryo-development/05-sau-D7#tuan-2-8`
