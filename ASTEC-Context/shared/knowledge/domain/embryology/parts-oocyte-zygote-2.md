---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Structures of the oocyte and zygote (parts shown in the figures) (part 2)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.

Parts: [part 1](parts-oocyte-zygote.md) · part 2 · [part 3](parts-oocyte-zygote-3.md)


## Recognition features

One block per structure: how it looks, tooltip text of the app, where it occurs.

### zona — Zona pellucida

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Zona pellucida | Màng trong suốt | 透明帯 | `zona` |

How it looks: A thick bright outer ring with distinct inner and outer borders.

Short description: Zona pellucida: the coat surrounding the oocyte and embryo until hatching.

Long description: A glycoprotein coat approximately 15 µm thick maintains embryo shape from D0 to morula; stretches and thins at expanded blastocyst, then the embryo emerges.

Plain explanation: The transparent coat surrounding the oocyte and embryo until blastocyst hatching.

TL4 relevance: The outermost ring, nearly unchanged from D0 to morula; used as a size and embryo-center reference.

| Field | Value |
|---|---|
| Term key | `zona` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) · [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) · [Zygote](stages/zygote.md) · [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) · [Morula](stages/morula.md) · [Blastocyst](stages/blastocyst.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Màng trong suốt / 透明帯 / Zona pellucida · ZP

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#zona`

### pvs — Perivitelline space

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Perivitelline space | Khoang quanh noãn | 囲卵腔 | `pvs` |

How it looks: A narrow clear space between the zona pellucida and cytoplasm.

Short description: Perivitelline space: the space between the zona pellucida and oocyte.

Long description: A space a few µm wide containing polar bodies. An unusually wide space in an oocyte warrants attention (no µm cutoff).

Plain explanation: The narrow space between the outer coat and oocyte; contains polar bodies.

TL4 relevance: Small objects here are usually polar bodies, not embryo fragments.

| Field | Value |
|---|---|
| Term key | `pvs` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) · [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) · [Zygote](stages/zygote.md) · [Cleavage – 2 cells](stages/cleavage-2.md) · [Cleavage – 4 cells](stages/cleavage-4.md) · [Cleavage – 8 cells](stages/cleavage-8.md) · [Morula](stages/morula.md) · [Blastocyst](stages/blastocyst.md) |
| Evidence | ✔ verified |
| Record cites | EU-001 [R] |

Keywords: Khoang quanh noãn / 囲卵腔 / Perivitelline space · PVS

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#pvs`

### ooplasm — Ooplasm (oocyte cytoplasm)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Ooplasm (oocyte cytoplasm) | Bào tương noãn | 卵細胞質 | `ooplasm` |

How it looks: A finely granular circular disc with uniform coloration.

Short description: Ooplasm: the cytoplasm of an oocyte/zygote.

Long description: Cytoplasm is usually uniform; coarse granularity, SER, vacuoles or refractile body are dysmorphisms. The app draws a cytoplasmic diameter of 110 µm.

Plain explanation: The oocyte interior containing reserves for early embryo development.

TL4 relevance: Oocyte size in the app is cytoplasmic diameter (assumption documented in docs 04 N).

| Field | Value |
|---|---|
| Term key | `ooplasm` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) · [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) · [Zygote](stages/zygote.md) |
| Evidence | ⚠ needs-check |
| Record cites | EU-001 section 2 [R] |

Keywords: Bào tương noãn / 卵細胞質 / Ooplasm (oocyte cytoplasm)

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#noan-kich-thuoc`

### germinal-vesicle — Germinal vesicle / Metaphase I / II

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Germinal vesicle / Metaphase I / II | Túi mầm / Kỳ giữa I / II | 卵核胞期 / 第一減数分裂中期 / 第二減数分裂中期 | `germinal-vesicle` |

How it looks: A large eccentric round nucleus, often with a visible nucleolus.

Short description: Germinal vesicle: the large nucleus of an immature oocyte (GV).

Long description: A visible germinal vesicle means meiosis has not resumed and the oocyte cannot yet be fertilized.

Plain explanation: The large nucleus of an immature oocyte.

TL4 relevance: Germinal vesicle present → GV label.

| Field | Value |
|---|---|
| Term key | `germinal-vesicle` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Túi mầm / Kỳ giữa I / II / 卵核胞期 / 第一減数分裂中期 / 第二減数分裂中期 / Germinal vesicle / Metaphase I / II · GV

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#germinal-vesicle`

### polar-body-1 — Polar body

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Polar body | Thể cực (PB1 trước thụ tinh; PB2 sau thụ tinh) | 極体 (第一極体 / 第二極体) | `polar-body-1` |

How it looks: A small ~10–15 µm sphere in the perivitelline space.

Short description: Polar body 1: a marker of oocyte maturity (MII).

Long description: Extruded at completion of meiosis I. An unusually large PB1 is a dysmorphism warranting attention.

Plain explanation: A marker of oocyte maturity.

TL4 relevance: PB1 present → MII; absent → GV or MI.

| Field | Value |
|---|---|
| Term key | `polar-body-1` |
| Layer | visible |
| Visibility | hmc |
| Stages | [MII oocyte (mature)](stages/oocyte-mii.md) · [Zygote](stages/zygote.md) · [Cleavage – 2 cells](stages/cleavage-2.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Thể cực (PB1 trước thụ tinh; PB2 sau thụ tinh) / 極体 (第一極体 / 第二極体) / Polar body · PB1

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#polar-body-1`

### polar-body-2 — Polar body

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Polar body | Thể cực (PB1 trước thụ tinh; PB2 sau thụ tinh) | 極体 (第一極体 / 第二極体) | `polar-body-2` |

How it looks: A sphere smaller than PB1, adjacent to PB1.

Short description: Polar body 2: appears after fertilization (tPB2 ≈ 3.5 hpi).

Long description: Normal fertilization = 2 pronuclei + PB2. tPB2 is the first frame showing complete PB2 separation.

Plain explanation: A sign of oocyte activation after fertilization.

TL4 relevance: PB2 is required when assessing 2PN; label tPB2.

| Field | Value |
|---|---|
| Term key | `polar-body-2` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Zygote](stages/zygote.md) · [Cleavage – 2 cells](stages/cleavage-2.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Thể cực (PB1 trước thụ tinh; PB2 sau thụ tinh) / 極体 (第一極体 / 第二極体) / Polar body · PB2

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#polar-body-2`

### pronucleus — Pronucleus

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Pronucleus | Tiền nhân | 前核 | `pronucleus` |

How it looks: Two bright ~22 µm circles near the center, containing dark bodies.

Short description: Pronuclei: the egg and sperm nuclei before division.

Long description: Normally 2 closely apposed central pronuclei. PN count (0/1/2/3, 2.1PN) is an important fertilization feature; human pronuclei do not fuse into one nucleus.

Plain explanation: Two 'bubbles' containing maternal and paternal genomes.

TL4 relevance: Pronuclear counting requires multiple planes; the second pronucleus may appear late.

| Field | Value |
|---|---|
| Term key | `pronucleus` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Zygote](stages/zygote.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Differentiate from:

Phenomena that must be told apart from this structure: [Smooth endoplasmic reticulum aggregate (SER-a)](phenomena/oocyte.md#ser-a--smooth-endoplasmic-reticulum-aggregate-ser-a) · [PN not observed (formerly 0PN)](phenomena/zygote.md#pn-khong-thay--pn-not-observed-formerly-0pn)

Keywords: Tiền nhân / 前核 / Pronucleus · PN

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#pronucleus`

### npb — Nucleolar precursor bodies

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Nucleolar precursor bodies | Tiểu thể tiền hạch nhân | 核小体前駆体（NPB） | `npb` |

How it looks: Dark 1–3 µm bodies within pronuclei.

Short description: Nucleolar precursor bodies (NPB).

Long description: Clustered toward the interface of the two pronuclei. NPB-position scoring is not recommended for static observation.

Plain explanation: Small bodies inside a pronucleus.

TL4 relevance: Small region: the app enlarges the touch target for easier tapping.

| Field | Value |
|---|---|
| Term key | `npb` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Zygote](stages/zygote.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Differentiate from:

Phenomena that must be told apart from this structure: [2.1PN (very small extra pronucleus)](phenomena/zygote.md#pn-2-1--21pn-very-small-extra-pronucleus)

Keywords: Tiểu thể tiền hạch nhân / 核小体前駆体（NPB） / Nucleolar precursor bodies · NPB

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#npb`

### halo — Cytoplasmic halo

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Cytoplasmic halo | Quầng bào tương | cytoplasmic halo | `halo` |

How it looks: A faint bright rim around the cytoplasm.

Short description: Cytoplasmic halo: a clear peripheral region of zygote cytoplasm.

Long description: Present in most zygotes; use for ranking only, not as an abnormality.

Plain explanation: A common bright peripheral region in the zygote.

TL4 relevance: Do not label as abnormal.

| Field | Value |
|---|---|
| Term key | `halo` |
| Layer | visible |
| Visibility | hmc |
| Stages | [Zygote](stages/zygote.md) |
| Evidence | ⚠ needs-check |
| Record cites | JP-756 [P] |

Keywords: Quầng bào tương / cytoplasmic halo · ハロー / Cytoplasmic halo

Sources:
- Sources (year, kind, licence class, read level): `JP-756` (2025, other, private, fulltext)
- Source documents: `doc:EE-docs/embryo-development/10-thuat-ngu#halo`

### vacuole — Vacuole

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Vacuole | Không bào | 空胞 | `vacuole` |

How it looks: A round hollow structure with a sharp rim and clear lumen.

Short description: Vacuole: a fluid-filled sac in the cytoplasm.

Long description: Vacuoles > 25 µm are noteworthy dysmorphisms.

Plain explanation: A small fluid-filled sac inside the oocyte.

TL4 relevance: Distinguish from SER (flat, soft margins) and lipid droplets (dark, no clear lumen).

| Field | Value |
|---|---|
| Term key | `vacuole` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) · [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) |
| Evidence | ✔ verified |
| Record cites | EU-001 section 2 [R] |

Figures (numbers):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Size | | min 25 µm; > 25 µm | Threshold warranting attention | record: EU-001 section 2 [R] | ✔ verified |

Keywords: Không bào / 空胞 / Vacuole

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#khong-bao`

### ser-cluster — Smooth endoplasmic reticulum cluster / aggregate

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Smooth endoplasmic reticulum cluster / aggregate | Cụm (đám) lưới nội chất trơn | 滑面小胞体凝集 (SERC) | `ser-cluster` |

How it looks: A flat disc with soft margins in the cytoplasm.

Short description: Smooth endoplasmic reticulum aggregate (SER-a).

Long description: Fertilization of SER-a oocytes is decided case by case, with follow-up of offspring.

Plain explanation: An intracellular membrane aggregate resembling a flat disc.

TL4 relevance: Easily confused with a vacuole or pronucleus.

| Field | Value |
|---|---|
| Term key | `ser-cluster` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) · [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) |
| Evidence | ✔ verified |
| Record cites | EU-001 section 2 [R] |

Keywords: Cụm (đám) lưới nội chất trơn / 滑面小胞体凝集 (SERC) / Smooth endoplasmic reticulum cluster / aggregate · SER-a, SERC

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#ser-a`

### refractile-body — Refractile body (lipofuscin inclusion)

| English | Vietnamese | Japanese | ID |
|---|---|---|---|
| Refractile body (lipofuscin inclusion) | Thể khúc xạ | 屈折体 | `refractile-body` |

How it looks: A bright glistening dot when changing planes.

Short description: Refractile body: a refractile cytoplasmic inclusion.

Long description: Refractile body > 5 µm is a noteworthy dysmorphism; inside the oocyte membrane, not in the perivitelline space.

Plain explanation: A bright inclusion in the oocyte.

TL4 relevance: Distinguish from polar body fragments (outside, in the perivitelline space).

| Field | Value |
|---|---|
| Term key | `refractile-body` |
| Layer | visible |
| Visibility | hmc |
| Stages | [GV oocyte (germinal vesicle)](stages/oocyte-gv.md) · [MI oocyte](stages/oocyte-mi.md) · [MII oocyte (mature)](stages/oocyte-mii.md) |
| Evidence | ✔ verified |
| Record cites | EU-001 section 2 [R] |

Figures (numbers):

| Item | Label | Value | Population | Source | Evidence |
|---|---|---|---|---|---|
| Size | | min 5 µm; > 5 µm | Threshold warranting attention | record: EU-001 section 2 [R] | ✔ verified |

Keywords: Thể khúc xạ / 屈折体 / Refractile body (lipofuscin inclusion)

Sources:
- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#the-khuc-xa`
