# AI models

One page per model: task, pipeline, architecture, versions, data, results, conflicts between sources and open points. Written from the AIIC technical reports of mid-2026. The models are described, never their weights or internal values.

| File | Model | Read when |
|---|---|---|
| `ai01-pn.md` | AI01: PN type (0 / 1 / 2 / MultiPN) by per-frame instance segmentation and a decision logic over 0–24 h | The task touches PN detection or its accuracy |
| `ai02-micropn.md` | AI02: MicroPN segmentation per frame and a 12–19 h decision rule | The task touches MicroPN |
| `ai03-direct-cleavage.md` | AI03: Normal / DC1 / DC2 from the AI05 cell counts, CRF smoothing and F-DC rules | The task touches direct cleavage |
| `ai04-reverse-cleavage.md` | AI04: Normal / RC1 / RC2 from the AI05 cell counts, CRF smoothing and F-RC rules | The task touches reverse cleavage |
| `ai05-cell-count.md` | AI05: blastomere count per frame by instance segmentation | The task touches cell counting, or the input of AI03 / AI04 |
