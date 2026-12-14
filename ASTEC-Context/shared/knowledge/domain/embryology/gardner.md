---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Gardner grading of the blastocyst (expansion, ICM, TE, ranking rules)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

Blastocyst grade = expansion grade (1–6) + ICM grade (A–D) + TE grade (A–D), for example 4AB. The app records 6 expansion, 4 icm, 4 te, 7 rule items. Related phenomena: [ICM / TE grade C–D](phenomena/blastocyst-icm-te.md#icm-te-thap--icm--te-grade-cd) · ['Absent' ICM](phenomena/blastocyst-icm-te.md#icm-vang--absent-icm) · [Two ICM clusters](phenomena/blastocyst-icm-te.md#hai-icm--two-icm-clusters) · [Delayed blastocyst (D6/D7)](phenomena/blastocyst-dynamics.md#phoi-nang-cham--delayed-blastocyst-d6d7).

## Recognition features

### Expansion grade (1–6)

| Grade | Description | Vietnamese | Japanese | Plain explanation | TL4 relevance | Figure | Evidence | Source | ID |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Early blastocyst – cavity < 1/2 of embryo volume | Phôi nang sớm – khoang < 1/2 thể tích phôi | 初期胚盤胞：腔が胚体積の< 1/2 | A newly formed fluid-filled cavity occupies less than half the embryo volume. ICM and TE are not graded at this stage. | Stages 1–2 disable ICM/TE fields; tSB (onset of cavitation) falls here. | `bl-exp-1` | ✔ verified | EU-001 table 9 [R] | `exp-1` |
| 2 | Cavity ≥ 1/2 of volume | Khoang ≥ 1/2 thể tích | 腔が体積の≥ 1/2 | The cavity occupies at least half the embryo volume but does not fill it. | ICM/TE are still not graded; distinguish from stage 3 by whether the cavity fills the embryo throughout. | `bl-exp-2` | ✔ verified | EU-001 table 9 [R] | `exp-2` |
| 3 | Full blastocyst – cavity fills the embryo | Phôi nang đầy – khoang chiếm toàn bộ | 完全胚盤胞：腔が胚全体を満たす | The cavity fills the embryo (full blastocyst). ICM and TE grading begins at this stage. | Corresponds to tB; embryo size has barely increased. | `bl-exp-3` | ✔ verified | EU-001 table 9 [R] | `exp-3` |
| 4 | Expanded – increased volume, clearly thinner zona | Giãn nở – thể tích tăng, zona mỏng đi rõ | 拡張：体積増加、透明帯の明らかな菲薄化 | The blastocyst expands, with a clear increase in volume and zona thinning. | Corresponds to tEB; measure embryo diameter, not just cavity diameter. | `bl-exp-4` | ✔ verified | EU-001 table 9 [R] | `exp-4` |
| 5 | Hatching – TE emerges through the zona | Đang thoát màng – TE chui qua zona | 孵化中：TEが透明帯から脱出中 | TE begins to emerge from the zona – hatching in progress. | Corresponds to tHN; check zona-opening metadata (ICSI, laser) to distinguish procedure-related early hatching. | `bl-exp-5` | ✔ verified | EU-001 table 9 [R] | `exp-5` |
| 6 | Completely hatched | Đã thoát màng hoàn toàn | 孵化完了 | The blastocyst has completely left the zona, leaving an empty shell. | Corresponds to tHB. | `bl-exp-6` | ✔ verified | EU-001 table 9 [R] | `exp-6` |

### Inner cell mass (ICM) grade

| Grade | Description | Vietnamese | Japanese | Plain explanation | TL4 relevance | Figure | Evidence | Source | ID |
|---|---|---|---|---|---|---|---|---|---|
| A | Many tightly packed cells | Nhiều tế bào, xếp chặt | 多数の細胞が密集 | The inner cell mass (ICM) has many tightly packed cells – the best grade. | ICM predicts live birth less clearly than TE and expansion (Istanbul 2025). | `icm-A` | ✔ verified | EU-001 table 9 [R] | `grade-a-icm` |
| B | A few loosely grouped cells | Vài tế bào, xếp lỏng | 少数の細胞が疎に集まる | The ICM has a few loosely grouped cells. | Ranking rule – ICM A above ICM B. | `icm-B` | ✔ verified | EU-001 table 9 [R] | `grade-b-icm` |
| C | Very few cells | Rất ít tế bào | 非常に少数の細胞 | The ICM has very few cells. Grade C embryos may still have clinical value. | Scan enough focal planes before assigning C. | `icm-C` | ✔ verified | EU-001 table 9 [R] | `grade-c-icm` |
| D | No cells seen / degenerated cells | Không thấy tế bào / tế bào thoái hóa | 細胞が見えない／変性細胞 | No ICM cells are seen or the cells have degenerated – grade D denotes nonviable blastocysts, included in Table 9 of Istanbul 2025. | Do not assign D if the ICM may simply be outside the current focal plane. | `icm-D` | ✔ verified | EU-001 table 9 [R] | `grade-d-icm` |

### Trophectoderm (TE) grade

| Grade | Description | Vietnamese | Japanese | Plain explanation | TL4 relevance | Figure | Evidence | Source | ID |
|---|---|---|---|---|---|---|---|---|---|
| A | Many cells, cohesive epithelium | Nhiều tế bào, biểu mô liên kết chặt | 多数の細胞、密に結合した上皮 | The outer layer (TE) has many cohesive cells forming a uniform epithelium. | TE is the strongest predictor of live birth among the three Gardner components. | `te-A` | ✔ verified | EU-001 table 9 [R] | `grade-a-te` |
| B | Few cells, loose epithelium | Ít tế bào, biểu mô lỏng | 少数の細胞、疎な上皮 | TE has fewer cells and a loose epithelium. | Ranking rule – TE A above TE B. | `te-B` | ✔ verified | EU-001 table 9 [R] | `grade-b-te` |
| C | Very few, large cells | Rất ít tế bào, to | 非常に少数の大型細胞 | TE has very few, large cells. | TE C embryos rank below ICM C embryos. | `te-C` | ✔ verified | EU-001 table 9 [R] | `grade-c-te` |
| D | Sparse, degenerated cells around the ICM | Tế bào thưa, thoái hóa quanh ICM | ICM周囲の疎な変性細胞 | Sparse, degenerated TE cells around the ICM – grade D is included in Table 9 of Istanbul 2025. | Detached dark intracavitary debris is not ICM – see "Intracavitary debris / degenerated TE". | `te-D` | ✔ verified | EU-001 table 9 [R] | `grade-d-te` |

## Figures (numbers)

Ranking rules (which embryo is preferred), in the app order:

| Order | Rule | Vietnamese | Japanese | Plain explanation | TL4 relevance | Context | Evidence | Source | ID |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ICM/TE grades A or B rank above C. | ICM/TE bậc A hoặc B xếp trên bậc C. | ICM/TEのAまたはBをCより上位とする。 | Embryos with both ICM and TE graded A/B are always preferred to those with either component graded C. | An ordering rule, not a score; the authors describe it as general guidance only. | both | ✔ verified | EU-001 appendix SIV [R] | `rule-1` |
| 2 | Stage 1/2 expanded blastocyst ranks above embryos with ICM or TE grade C. | Phôi nang giãn nở bậc 1/2 xếp trên phôi có ICM hoặc TE bậc C. | 段階1/2の拡張胚盤胞を、ICMまたはTEがCの胚より上位とする。 | Early blastocysts (ICM/TE not yet gradable) still rank above embryos with clearly poor ICM or TE. | Stages 1–2 have no ICM/TE grades – the ranking model must handle these blank fields. | both | ✔ verified | EU-001 appendix SIV [R] | `rule-2` |
| 3 | ICM C ranks above TE C. | ICM bậc C xếp trên TE bậc C. | ICM CをTE Cより上位とする。 | When choosing between poor ICM and poor TE, prefer the embryo with poor ICM, because TE predicts live birth more strongly. | TE weight > ICM when embryos differ only in which component is grade C. | both | ✔ verified | EU-001 appendix SIV [R] | `rule-3` |
| 4 | D5 blastocysts rank above D6. | Phôi nang D5 xếp trên D6. | D5胚盤胞をD6より上位とする。 | At equal quality, blastocysts formed on day 5 are preferred to day 6. | Applies only to the frozen table (ranks 1–40); the fresh table contains only D5 (ranks 1–20). | frozen-d5-d6 | ✔ verified | EU-001 appendix SIV [R] | `rule-4` |
| 5 | Expansion 4–6 > 3 > 2 > 1. | Giãn nở 4–6 > 3 > 2 > 1. | 拡張度4–6 > 3 > 2 > 1。 | More expanded blastocysts (including hatching or hatched) rank higher. | Stages 4, 5 and 6 are equivalent under this rule. | both | ✔ verified | EU-001 appendix SIV [R] | `rule-5` |
| 6 | TE A ranks above TE B. | TE bậc A xếp trên TE bậc B. | TE AをTE Bより上位とする。 | Between otherwise equivalent embryos, prefer the one with better TE. | Apply before the ICM A > B rule. | both | ✔ verified | EU-001 appendix SIV [R] | `rule-6` |
| 7 | ICM A ranks above ICM B. | ICM bậc A xếp trên ICM bậc B. | ICM AをICM Bより上位とする。 | Compare inner cell mass last. | Rule order reflects TE > ICM weighting; the literature lacks consensus. | both | ✔ verified | EU-001 appendix SIV [R] | `rule-7` |

`context`: `both` = fresh and frozen transfer; `frozen-d5-d6` = applies to frozen D5 / D6 blastocysts.

## Differentiate from

- [ICM / TE grade C–D](phenomena/blastocyst-icm-te.md#icm-te-thap--icm--te-grade-cd) · ['Absent' ICM](phenomena/blastocyst-icm-te.md#icm-vang--absent-icm) · [Two ICM clusters](phenomena/blastocyst-icm-te.md#hai-icm--two-icm-clusters) · [Intracavitary debris / degenerated TE](phenomena/blastocyst-icm-te.md#manh-trong-khoang--intracavitary-debris--degenerated-te)
- [ICM outside the focal plane](look-alikes.md#icm-ngoai-fp--icm-outside-the-focal-plane) — an ICM outside the focal plane is not a grade D ICM.

## Related scenarios

- [Normal (ICSI, [INT-001, 2024])](scenarios/sc-normal-icsi.md) · [Collapse and re-expansion](scenarios/sc-collapse.md) · [Hatching](scenarios/sc-hatching.md)
- Stage page: [Blastocyst](stages/blastocyst.md)

## Further detail (source documents)

- Example codes: 4AA, 5AB, 3BC (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#gardner-icm-te`).
- Weighting: TE predicts live birth most strongly, then expansion; ICM is less clear ✔ [EU-001]. Blastocysts with ICM or TE grade C and D7 blastocysts can still have clinical value ✔; 44 % of respondents in the consensus survey regarded grade C as not usable [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#gardner-icm-te`).
- Fresh and frozen embryos have two separate ranking tables, not one shared table ✖ (corrected in the document version of 27/10/2026) ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#xep-hang-tuoi-tru`):
  - fresh transfer on D5: ranks 1–20;
  - frozen transfer on D5 and D6: ranks 1–40.
- The authors state the 7 priority rules are general guidance only; the literature has not reached consensus ✔ [EU-001] (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#xep-hang-tuoi-tru`).
- Day effect behind rule 4: implantation D5 > D6 > D7; D5 versus D6 RR 1.74 (fresh) and 1.38 (FET) ✔ [EU-001]. D7: 5–10 % usable, more aneuploidy, lower implantation (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#thoi-diem-phoi-nang`).
- Other scales exist: ASEBIR (Spain) and the own scales of individual Japanese clinics ⚠ (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#gardner-icm-te`).

## Search keywords (VI / JA / EN)

- VI: phân loại Gardner · độ giãn nở · khối tế bào trong (ICM) · lá nuôi (TE) · xếp hạng phôi nang
- JA: ガードナー分類 · 拡張度 · 内細胞塊 (ICM) · 栄養外胚葉 (TE) · 胚盤胞グレード
- EN: Gardner grading · expansion · inner cell mass · trophectoderm · blastocyst grade · 4AA

## Sources

- Sources (year, kind, licence class, read level): `EU-001` (2025, consensus-guideline, restricted, fulltext)
- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exp-1`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exp-2`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exp-3`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exp-4`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exp-5`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#exp-6`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#grade-a`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#grade-b`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#grade-c`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#grade-d`, `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#xep-hang-tuoi-tru`
- Content files:

## Linked from

Pages that refer to this page (reverse links):

- [Label proposal for TL4 annotation (draft of the Embryo project)](background/tl4-label-proposal.md)
- [Variation by patient and by laboratory](background/variation-patient-and-lab.md)
