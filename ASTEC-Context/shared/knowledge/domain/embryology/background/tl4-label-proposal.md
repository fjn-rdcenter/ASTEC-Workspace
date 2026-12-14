---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
---
# Label proposal for TL4 annotation (draft of the Embryo project)

> Embryo Explorer content (app 1.1.1, docs v0.4), an internal FJS teaching app. English and Japanese wording is the app's AI translation, not reviewed by an expert. Evidence: ✔ verified · ⚠ needs-check · 🔶 conflict. Licence class: [O] open · [R] restricted (paraphrased and cited only) · [P] private · [U] unknown. Source IDs: [sources registry](../sources-registry.md). Figures are drawings, not real embryo images. Teaching material, not medical advice.


## Summary

Proposal of the Embryo project (draft); not an agreed TL4 annotation scheme — confirm before using in TL4 documents.

The Embryo project proposes six groups of labels for annotating time-lapse embryo videos in TL4: fertilisation, time landmarks, abnormal events, fragmentation, blastocyst grading and metadata. Each group has a kind (one value per embryo, a frame index with time, an event with a start and end frame, or a classification at a given time). The table below reproduces the draft from the source document (`doc:EE-docs/embryo-development/04-dac-diem-dac-trung#nhan-tl4`).

## Recognition features

Draft label table (as in the source document; the label-group names are the document's Vietnamese names):

| Label group (VI) | Meaning in English | Values | Kind / note |
|---|---|---|---|
| Thụ tinh | Fertilisation (pronuclear status) | PN not observed · 1PN · 2PN · 2.1PN · ≥ 3PN | Classification, once per embryo |
| Mốc thời gian | Time landmarks | tPB2, tPNa, tPNf, t2 … t9+, tSC, tM, tSB, tB, tEB, tHN, tHB | Frame (frame index and time) |
| Sự kiện bất thường | Abnormal events | DC, rapid cleavage, RC, AC, CC, CL, MNB (state the definition used: ≥ 2 or ≥ 3 nuclei), exclusion, extrusion, collapse | Event with a start frame and an end frame |
| Mảnh vỡ | Fragmentation | < 10 % / 10–25 % / > 25 % (plus the version of the scale) | Classification per day |
| Phôi nang | Blastocyst | Expansion 1–6, ICM A–D, TE A–D | Classification at the time of assessment |
| Metadata | Metadata | IVF/ICSI, t0, imaging interval, number of focal planes, fresh / warmed | Attribute |

Notes from the table:
- The multinucleation (MNB) label must state which definition is used (≥ 2 or ≥ 3 nuclei).
- The fragmentation label must carry the version of the scale (the level names differ between versions of the consensus).
- Grades for ICM and TE apply only from expansion 3 upward; see [Gardner grading](../gardner.md).

## Figures (numbers)

— (not applicable: the proposal is a label list and contains no figures)

## Differentiate from

— (not applicable: the proposal is not a phenomenon; for look-alikes of the labelled events see [Look-alikes](../look-alikes.md))

## Related scenarios

- Labelled events are played in these app scenarios: [Direct cleavage 1→3 (DC)](../scenarios/sc-dc.md) · [Rapid cleavage](../scenarios/sc-rapid.md) · [Reverse cleavage 4→3 (RC)](../scenarios/sc-rc.md) · [Absent cleavage (AC)](../scenarios/sc-ac.md) · [Cell lysis 4→3 (CL)](../scenarios/sc-cl.md) · [Multinucleation at 2 cells (MNB)](../scenarios/sc-mnb.md) · [Partial compaction – exclusion](../scenarios/sc-exclusion.md) · [Partial compaction – extrusion](../scenarios/sc-extrusion.md) · [Collapse and re-expansion](../scenarios/sc-collapse.md)
- Phenomenon pages: [Cleavage division patterns](../phenomena/cleavage-division-patterns.md) · [Cleavage morphology](../phenomena/cleavage-morphology.md) · [Morula phenomena](../phenomena/morula.md) · [Blastocyst phenomena](../phenomena/blastocyst-dynamics.md) · [Zygote phenomena](../phenomena/zygote.md)
- Time landmarks: [Timeline D0–D3](../timeline-events-d0-d3.md) · [Timeline D4–D7](../timeline-events-d4-d7.md)

## Search keywords (VI / JA / EN)

- VI: bảng nhãn đề xuất cho TL4 · nhãn gán · mốc thời gian · sự kiện bất thường · metadata
- JA: 前核 · 多核（MNB）· フラグメンテーション · 逆分割（RC）· Gardner分類
- EN: TL4 label proposal · annotation labels · time landmarks · abnormal events · fragmentation scale · Gardner grade · metadata

## Sources

- Source documents: `doc:EE-docs/embryo-development/04-dac-diem-dac-trung#nhan-tl4`
- Status: proposal of the Embryo project, draft v0.4 of the documents; not an agreed TL4 scheme.
