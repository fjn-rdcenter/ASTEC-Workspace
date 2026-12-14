---
type: explanation
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-tl4#7, doc:astec-tl4#12]
---
# Annotation methods and explaining IVF terms

## Annotation methods

When a task discusses annotation, keep these methods apart:

| Method | What it means |
|---|---|
| Classification | Select a label for an embryo, a frame or an object |
| Bounding box | Draw a rectangle around an object |
| Polygon | Draw the outline of the object |
| Segmentation | Label the exact image area that belongs to an object |
| Key point | Mark one anatomical or visual point |
| Frame-level annotation | Attach a label to one frame (time point) |
| Range annotation | Apply a label from a start frame to an end frame |

- Do not choose the annotation method for the AI team unless asked. Clarify what the model input and output require instead.
- ラベリング, ラベル付け, アノテーション and セグメンテーション are not always the same thing: the scope of the work differs from the type of label. Terms: [ai-and-annotation.md](../glossary/ai-and-annotation.md).
- Polygon feedback rules for the Viewer are still open ([meetings](../../registers/meetings/2026-astec-fjs-asdlc.md), section 8).

## Explaining IVF terms to non-specialists

- At the first use, write `English / 日本語 / Tiếng Việt`, as in [core.md](../glossary/core.md).
- After the formal definition, add a simple analogy. Example: `Well / ウェル / giếng chứa phôi`: một ô nhỏ trên dish dùng để nuôi và quan sát một phôi.
- Do not assume the focus algorithm or a model output from its name. Check the source document or the delivered software first.
- Embryo development in detail: [embryology](embryology/README.md).
