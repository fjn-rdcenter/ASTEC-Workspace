---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:astec-kb-engine-ai-models, doc:astec-kb-ai-adapter-pipelines, doc:astec-kb-viewer-engine-interface, user:quan-nm2@2026-11-12]
---
# Interface: Image Intelligence Engine → Astec AI pipelines

Read from the delivered software of the Engine (1.0.82) and the AI adapter package (December 2026) by FJS. Not a contract that ASTEC has written down.

## Sides and roles

| Side | Role |
|---|---|
| Engine (`image-intelligence`) | Finds the dishes and wells to analyse, calls the AI pipeline of the configured analysis version, writes the result files |
| AI pipelines (`astec-ai`, Python package of the AI adapter repository) | Load the AI models once, then detect the embryo, analyse PN, micro-PN, cells and cleavage, and return the results |

- Analysis version 1.0 runs inside the Engine with 11 older models of its own. Versions 2.0, 3, 4, 4.1 and **4.2 (the default)** run on the Python pipelines and do not use the Engine's own model files.
- The models of versions 2.0 to 4.2 belong to the AI adapter repository. The LifeWhisperer models belong to the LifeWhisperer module (third party).
- Model files are only listed, never opened: no weights or other numeric model content in this context (PL-BrSE, 2026-11-12).

## Data exchanged

### Input per well

- The image folder of the well, the well index, and whether the incubator is a TL4.
- Each frame must have exactly **11 focal-plane slices**. Otherwise the pipeline raises an error.
  - TL4: `NN_00.jpg` (composite), and only if none exists, `NN_01.jpg`.
  - TL3 (iBIS): `%05d.jpg` files by index.
- The frame list of the sequence, each frame with its image folder, elapsed time and shot time. Frame names are 7-digit `DHHmmss` strings.

### Processing steps

From version 3 on, the steps are:

1. Detect the embryo and crop each slice to 400 × 400 around its center.
2. Analyse PN and micro-PN for the whole sequence in one call.
3. Aggregate the PN results.
4. Analyse the cells.
5. Analyse cleavage (direct and reverse). Version 4.2 also counts cells.

Version 2.0 analyses PN and micro-PN frame by frame instead. The order in which the Engine calls the steps is not in the AI package (inference from the data dependencies: detect → PN → aggregate; cells → cleavage).

### Output: result files

Written in the result folder of the dish, `<result root>/<dish>/`. `NN` = well index + 1, two digits.

| File | Content |
|---|---|
| `NN-ai01.json` | PN result (module AI01) |
| `NN-ai02.json` | Micro-PN flag (AI02) |
| `NN-ai03.json` | Cell count per frame, direct or reverse cleavage pattern (AI03). Version 4.2 adds the cell-counting result |
| `NN-annotation.json` | Event times t2 to t12, DC time, RC time, micro-PN (in seconds) |
| `NN-result.json` | Labels for the overlay: key points and polygons of PN, micro-PN and cells, per shot time and slice |
| `NN-v3.txt`, `NN-v2.txt`, `NN.txt` | Older formats, still read when no JSON result exists |

- Incubator types in the results: `CCM_iBIS_EG` 0, `CCM_iBIS_GPS` 1, `CCM_iBIS_birr` 2, `CCM_CHRONOS` 3.
- ⚠️ The Viewer and the AI package number the incubator types differently (the Viewer uses 1 for CCM Chronos).
- The Viewer reads JSON first, then `v3`, `v2`, `v1`. The EMR API reads only `v3` (else `v2`) plus `NN-annotation.json` and `NN-result.json`, not `NN-ai01/02/03.json`.

### Runtime

- GPU (CUDA) when available, otherwise CPU.
- Version 1.0 uses GPU 0, or CPU when the test environment variable says so.

## Timing and order

- The pipeline module builds its models once when it is loaded, then serves every well.
- A frame that fails inside the sequence analysis is skipped silently.

## Errors and edge cases

| Case | Effect |
|---|---|
| A frame folder does not hold exactly 11 images | The pipeline raises an error for that well |
| A frame fails during the sequence analysis | That frame is skipped without a message |
| The Engine writes only JSON for a well | The Viewer shows the JSON result. The EMR report, which reads only `v3` / `v2`, may differ (inference, not checked on real data) |

## Contract changes

- A new analysis version adds a pipeline module and new model files in the AI adapter repository. The Engine selects it by its analysis version setting.
- Changes to the result file names or their JSON fields affect the Viewer and the EMR API.
- Changes to the TL4 images (slice count, focus stacking) change the AI input ([tl4-to-image-intelligence.md](tl4-to-image-intelligence.md)).

## Open questions

1. The Engine's GPU settings file (temperature, normal, high load), written by the Viewer: no reader was found in the Engine. Probably the Python side reads it (inference).
2. Two copies of the version 1.0 models exist. The ICM and State files differ between them. Which one is released, and why? Only ASTEC can answer.
3. Input sizes, channel layout and training data of the models: not in the software, and out of scope by the rule above.
4. In what order and how the Engine calls the pipeline steps: see the Engine pages of the `image-intelligence` scope.
