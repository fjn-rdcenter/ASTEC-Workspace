---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Fertilisation: conventional IVF and ICSI

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

Fertilization is done in the laboratory by one of two methods, which differ in how t0 is defined:

- **Conventional IVF (cIVF)**: the oocyte, still surrounded by cumulus cells, is incubated with washed sperm. t0 is the time the sperm are added; the time a sperm really enters the oocyte is **not known**.
- **ICSI**: one sperm is injected into the cytoplasm of an MII oocyte with a micromanipulation needle. t0 is the time of injection, known exactly; this is the reference.

Late milestones of conventional IVF come about 1 h after those of ICSI (PN about 1 h later; tSB and tB 1.2 and 1.5 h later) ✔ [EU-001]. The fertilization check is at 16–17 hpi for both. Because t0 of IVF is imprecise, data of both methods are compared with tPNf as time 0.

Meaning for TL4: **fertilization method** and **t0** are mandatory data fields. Zygote images from conventional IVF may still show cumulus cells or sperm around the zona, which is noise for a detection model (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#ivf-vs-icsi`, `doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#tl4`).

## Recognition features

**Mechanism of fertilization** (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#co-che`):

1. Capacitated sperm cross the cumulus, undergo the acrosome reaction and cross the zona pellucida.
2. The sperm and oocyte membranes fuse (protein pair IZUMO1 and JUNO).
3. The sperm brings PLCζ into the oocyte, which triggers **Ca²⁺ oscillations** and activates the oocyte. The cortical reaction blocks polyspermy; the oocyte finishes meiosis II and **extrudes PB2**.
4. A male and a female pronucleus form (**2PN**), move close together and replicate DNA.
5. The pronuclei disappear (tPNf) and the first cleavage follows. The parental genomes gather where the two PN touch and are united **only on the first mitotic spindle**. In humans the two PN do not merge into one nucleus; Istanbul 2025 dropped the word "syngamy" ✔ [EU-001][EU-004][EU-206]. Errors at this step lead to micronuclei and aneuploidy ✔ [EU-206].

**Conventional IVF compared with ICSI** (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#ivf-vs-icsi`):

| Item | Conventional IVF | ICSI |
|---|---|---|
| Method | Oocyte with cumulus incubated with prepared sperm; often about 50,000–100,000 motile sperm per oocyte ⚠ | One sperm injected into an MII oocyte |
| t0 | Time sperm added; true entry time unknown | Time of injection, exact |
| Late milestones | About 1 h later than ICSI | Reference |
| Fertilization check | 16–17 hpi ✔ | 16–17 hpi ✔ |
| Early cleavage | Defined as a first division before 25–27 hpi; 2-cell stage best seen at 32 hpi (2011: 28 ± 1) ✔ [EU-001] | Same definition; best seen at 31 hpi (2011: 26 ± 1) ✔ [EU-001] |
| Main indications | Normal sperm, tubal factor, unexplained infertility | Severe male factor, surgical sperm, earlier fertilization failure, PGT-M (avoids contamination by extra sperm DNA), frozen oocytes, IVM oocytes |
| Specific risks | Total fertilization failure; more polyspermy (3PN) | Oocyte degeneration after injection; invasive |

**Steps of ICSI** (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#buoc-icsi`):

1. Immobilise the sperm (cut or stroke the tail) and draw it into the needle.
2. Hold the oocyte with the holding pipette, with **PB1 at the 6 or 12 o'clock position** (away from the spindle).
3. Insert the needle at the 3 o'clock position, aspirate a little cytoplasm to break the oocyte membrane, and inject the sperm.
4. Withdraw the needle, move the oocyte to culture medium or the time-lapse incubator, and **record the injection time as t0**.

**Variants** (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#bien-the`):

- IMSI: sperm selected at very high magnification (about 6000x); benefit not consistent ⚠.
- PICSI: sperm selected by hyaluronan binding (more mature sperm); no clear gain in live birth ⚠.
- Piezo-ICSI: piezo pulses penetrate the membrane with less damage; widely used in Japan ⚠.
- AOA: artificial oocyte activation (calcium ionophore); for repeated fertilization failure.
- Rescue ICSI: ICSI again on oocytes that were not fertilized after IVF; kinetics are shifted and the risk of abnormality is higher ⚠.
- Split IVF/ICSI: the oocytes of one patient are divided between the two methods; used when the indication is unclear.

**Fertilization assessment at 16–17 hpi** (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#danh-gia-thu-tinh`; handling follows the ESHRE IVF-lab 2026 table for abnormal zygotes ✔ [EU-008] and Istanbul 2025 section 3 ✔ [EU-001]):

- **2PN** (`pn-2`): two pronuclei **with PB2** (2PN must come with PB2): normal, preferred ✔ [EU-001].
- **PN not observed** (`pn-khong-thay`; old name "0PN"): no PN seen at the static check. If PB2 is present, culture to blastocyst; the embryo **can be used** ✔ [EU-008]. Time-lapse can show a PN that appeared and disappeared outside the check time ✔ [EU-001].
- **1PN** (`pn-1`): culture to blastocyst, with or without PGT-A, use **with caution** under the laboratory policy ✔ [EU-008]; 40–50% of the blastocysts are diploid; a PN of 31 µm or more resembles 2PN ✔ [EU-001].
- **2.1PN** (`pn-2-1`): two PN plus one very small PN (about 10 µm): culture to blastocyst and **PGT-A is mandatory**; use with caution ✔ [EU-008].
- **3 or more PN** (`pn-3`): polyspermy or no PB2 extrusion: **not for routine use**, pilot research only ✔ [EU-008]; 33% have a normal chromosome complement [EU-001].

Pages for these phenomena: [Zygote phenomena](../phenomena/zygote.md).

**Timing shift of conventional IVF**, hours after fertilization, means ✔ [IMG-261, 2024] (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#dong-thoi-gian-civf`): sperm entry 1.5; PB2 2.5; fertilization cone 2.8 to 4.7; flare 4.8 to 6.9; maternal PN 6.1 and paternal PN 6.2; PN apposed 8.3; halo 8.4 to 22.9; PN disappear 24.4; first cleavage 26.8; second cleavage 37.1. The source is CC BY-NC-ND: only the numbers are used.

## Figures (numbers)

- Fertilization check at 16–17 hpi ✔ (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#ivf-vs-icsi`).
- Early cleavage: first division before 25–27 hpi; best observation time 31 hpi (ICSI) and 32 hpi (IVF) (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#ivf-vs-icsi`).
- IVF delay: about 1 h for PN; tSB 1.2 h and tB 1.5 h ✔ [EU-001]. Another section of the document says 1–2 h (`doc:EE-docs/embryo-development/03-moc-thoi-gian-D0-D6#gio-quan-sat`).
- Sperm per oocyte in conventional IVF: often about 50,000–100,000 motile sperm ⚠.
- Micro-PN of 2.1PN: about 10 µm ✔ [EU-008]; 3PN with normal chromosomes: 33% [EU-001].
- Laboratory indicators, Vienna Consensus 2017 ⚠ (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#kpi-vienna`): 2PN rate after ICSI, competence limit at least 65% and benchmark at least 80%; after conventional IVF at least 60% and at least 75%; oocyte degeneration after ICSI at most 10% and at most 5%.
- Conventional IVF time course: see the paragraph above ✔ [IMG-261, 2024].

## Differentiate from

- **"PN not observed" versus 0PN**: the old name "0PN" is replaced because time-lapse shows that the PN often appeared and faded outside the check time.
- **2.1PN versus 3PN**: in 2.1PN the extra PN is very small (about 10 µm) next to two normal PN, and PGT-A is mandatory; 3 or more PN come from polyspermy or failed PB2 extrusion, and are not used routinely ✔ [EU-008].
- **IVF versus ICSI** on a time-lapse: compare times with tPNf as time 0, not t0 ✔ [INT-004][INT-007] (`doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI#tl4`).
- Look-alikes of the zygote: [What do I see?](../what-do-i-see.md) and [Zygote](../stages/zygote.md).

## Related scenarios

- [Normal development with ICSI](../scenarios/sc-normal-icsi.md)
- [Normal development with conventional IVF](../scenarios/sc-normal-ivf.md)

## Search keywords (VI / JA / EN)

- VI: thụ tinh; IVF thường; ICSI; bước ICSI; thể cực 1 ở vị trí 6 hoặc 12 giờ; IMSI PICSI piezo AOA rescue ICSI; split IVF/ICSI; không thấy PN; 1PN; 2.1PN; 3PN; 2PN + PB2; dòng thời gian cIVF; KPI Vienna; tPNf làm mốc 0
- JA: 体外受精 · 顕微授精 · 前核 · 前核なし（旧0PN） · 1前核（1PN） · 2.1PN（非常に小さい追加前核） · 3前核以上（≥ 3PN） · 多前核胚 · 異常受精胚 · 極体 · 透明帯 · 受精卵 / 接合子 · Split (IVF+ICSI) · 紡錘体 · 媒精後時間 · 前核出現 · 前核消失
- EN: fertilization mechanism; conventional IVF versus ICSI; ICSI steps; IMSI; PICSI; piezo-ICSI; artificial oocyte activation; rescue ICSI; split insemination; abnormal fertilization; 2PN; PN not observed; 2.1PN; 3PN; Vienna Consensus
- IDs / labels: `02-thu-tinh-IVF-ICSI` · `co-che` · `ivf-vs-icsi` · `buoc-icsi` · `bien-the` · `danh-gia-thu-tinh` · `pn-2-1` · `dong-thoi-gian-civf` · `kpi-vienna` · `tl4`

## Sources

- `doc:EE-docs/embryo-development/02-thu-tinh-IVF-ICSI` (anchors `co-che`, `ivf-vs-icsi`, `buoc-icsi`, `bien-the`, `danh-gia-thu-tinh`, `pn-2`, `pn-khong-thay`, `pn-1`, `pn-2-1`, `pn-3`, `dong-thoi-gian-civf`, `kpi-vienna`, `tl4`)
- Source IDs used: `EU-001` (2025, consensus guideline, restricted) · `EU-004` · `EU-206` · `EU-008` (2026, consensus guideline, restricted) · `IMG-261` (2024, review, restricted) · `INT-004` · `INT-007`
