---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:ASTEC_AI_TimeAxis_JP#tables-1-2]
authority: FJS
---
# Analysis time axis per AI model (TIMEAXIS)

Summary of `ASTEC_AI_TimeAxis_JP.docx` 「AIモデルごとの解析時間軸（Time Axis）に関する総合報告書」: about one page, Japanese, written by FJS (「FJS側の調査では…」), filed with the customer documents (folder date 2026-03-19, no ID or edition). Old design, information only: the delivered Engine wins.

## Embryo stages

| Stage | Hours after fertilisation | Features |
|---|---|---|
| 前核期 Pronuclear | 0–20 h (Day 1) | 1PN / 2PN / 3PN appear; normal fertilisation check |
| 割球期 Cleavage | 20–60 h (Day 2–3) | 2 → 4 → 8 cells; DC / RC abnormalities possible |
| 胚盤胞期 Blastocyst | 100–140 h (Day 5–6) | Blastocyst forms; ICM and TE clearly visible |

## AI models and their time axis

| ID | Model | Time axis | Judgement |
|---|---|---|---|
| AI01 | PN detection / 前核検出 | Pronuclear 0–20 h, concentrated 15–19 h | PN count per frame; accuracy highest at 15–19 h (PN maximum) |
| AI02 | MicroPN detection / マイクロ前核検出 | Pronuclear 0–20 h, concentrated 11–19 h | MicroPN appears and disappears quickly; judged MicroPN only if present continuously for a certain time |
| AI03 | DC detection / 直接分割検出 | Whole period, all frames | Detects 1→3 and 2→5 divisions; a new cell counts only if it persists for a certain time |
| AI04 | RC detection / 逆分割検出 | Whole period, all frames | Detects for example 4→3; judged from the cell presence time before and after the division |
| AI05 | 割卵数の特定 (cell count) | Whole period, all frames | Each frame judged independently, not time-dependent |

- Closing statement: the time element is very important for model accuracy; it partly reproduces the doctor's experience of watching change over time.
- "A certain time" has no number. No model is assigned to the blastocyst stage.

## Compared with the delivered Engine

Details in [engine settings](../../../image-intelligence/knowledge/engine-settings.md).

| Item | This document | Delivered Engine (analysis versions 2.0–4.2) |
|---|---|---|
| AI01 window | 0–20 h | 0–20 h in the installed settings (built-in default 24 h) |
| AI02 window | 0–20 h, concentrated 11–19 h, continuous presence | 0–20 h. The 11–19 h focus and the persistence rule are not Engine settings; the [AI02 page](../models/ai02-micropn.md) states a 12–19 h, ≥ 12-frame rule inside the model pipeline |
| AI03–AI05 window | All frames | Cleavage and cell count only in 0–88 h (installed) or 20–88 h (built-in default) |
| Result files | Five models | Three result files: `NN-ai01.json` (PN), `NN-ai02.json` (MicroPN), `NN-ai03.json` (cell count, DC and RC together) |

## Open points

- The time-axis values are descriptive. Whether they are design limits or observed distributions is not stated.
