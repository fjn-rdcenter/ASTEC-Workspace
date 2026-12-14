---
type: explanation
owner: AIIC
updated: 2026-12-10
sources: [doc:AI-model-explain-VN_20260707]
---
# How the AI models are explained to the customer

Source: EXP-S, the deck 「AIモデルの動作説明(Phase 4)」 (`AI-model-explain-VN_20260707.pptx`, 56 slides, AIIC). Mostly diagrams; the text holds titles, labels and, for AI05, speaker notes in Vietnamese and Japanese. A customer facility is masked as [CƠ SỞ]. This page covers how the models are explained (inputs, outputs, logic in plain words, limits); metrics are on the [model pages](models/README.md) and in the [timeline](timeline/README.md). Originals: [external documents register](../../shared/registers/external-documents.md).
## Structure of the explanation
- Slide 2 lists five models: AI01 PN detection, AI02 microPN detection, AI03 Direct Cleavage (DC) detection, AI04 Reverse Cleavage (RC) detection, AI05 cell-count detection (EXP-S - slide 2).
- Grouping stated to the customer: AI01, AI02, AI05 analyse the image with an AI model to detect PN, microPN and cell number; AI03 and AI04 use the AI05 result and decide DC and RC by logic processing (EXP-S - slide 2).
- Order of presentation: AI01, AI02, AI05, AI03, AI04 (EXP-S - slide 3).
- Slide 2 states "Ver3.0" for the set of AI in use (EXP-S - slide 2).

## AI01 — PN detection (slides 4-15)
- Input: a sequence of 3-32 frames, each frame with 11 slices (EXP-S - slide 5).
- Output: as many masks as the number of PN predicted (EXP-S - slide 5).
- Flow in the deck: pre-process the image (embryo-detection model extracts the embryo region; each slice becomes a 1 x 400 x 400 matrix) → encoder (backbone) → transformer decoder → masks matched with labelled masks (EXP-S - slides 5, 7-8, 13-15).
- Encoder explained with two building blocks "applied in AI01, AI02, AI03 with different parameters": CNN (a kernel slides over the matrix to extract information) and MambaMixer (Mamba: flatten the w x h map to a w*h sequence, complexity O(n); plus self-attention) (EXP-S - slides 9-12).
- Decoder: rebuilds and decides, outputs mask and class; the transformer decoder uses the information over time of the frame sequence (EXP-S - slides 13-14).
- Training in plain words: the predicted mask is matched with the mask labelled by the doctor; the process repeats many times so the result improves (EXP-S - slide 15).
- Limit stated: none on these slides. Some labels on slides 7-15 say "cell" where the title says PN (see Open points).

## AI02 — microPN detection (slides 16-20)
- Plain-word framing in the notes: microPN are very small pronuclei that are hard to see by eye (EXP-S - slide 16).
- Input: 1 frame of 11 slices; output: the mask of the predicted microPN (EXP-S - slide 17).
- Flow: image pre-processing as AI01 → DINOv2 encoder takes features from layers 4, 11, 17, 23 (each slice: 37 x 37 = 1369 positions x 1024 = 256 x 4 channels) → Conv2d extraction to 256 channels → segment head (Conv2d, kernel 1, one weight vector of 1024 values) gives a mask logit per slice (37 x 37) → pooling "LME" merges the 11 slice masks into one mask for the frame (EXP-S - slides 17-20). Numeric feature tables are shown on the slides, see original, slides 18-20.
- Training in plain words: the mask is matched with the label from [CƠ SỞ] and the model weights are updated (EXP-S - slide 20).
- Limit stated: none on these slides.

## AI05 — cell detection and counting (slides 21-28)
- Input: slices 2, 8, 5 of one frame; the notes say slices 2, 5 and 8, with slice 5 put last because the last slice contributes the aggregated information and slice 5 is the clearest (EXP-S - slide 22).
- Output: number of masks = number of cells predicted, range 0-12 (EXP-S - slide 22).
- Steps explained: (1) backbone extracts general features — shape, size, position, relations between cells; ViT-Adapter (uses CNN) adds texture and edge features (EXP-S - slide 23). (2) Pixel decoder enlarges the feature map so cell boundaries become clearer, "similar to AI01 AI02" (EXP-S - slide 24). (3) Transformer decoder: FJS adjusted the attention block to focus on the features to extract; the adjusted block can learn cell features and reproduce them as "Pixels Embeddings" (EXP-S - slides 25-26). (4) Each query stands for one cell (12 queries for 12 cells) and uses attention with the feature map to find position and shape of the cell (EXP-S - slide 27).
- Training in plain words: build a cost matrix of differences between each predicted mask and each labelled mask, match them so the total difference is minimal, compute the loss and update weights; repeated many times (EXP-S - slide 28). The labels come from [CƠ SỞ] (EXP-S - slide 28).
- Limit stated: none on these slides (limits of AI05 are in [timeline](timeline/README.md), Phase 4).

## AI03 — Direct Cleavage detection (slides 29-41)
- Input: 1 timelapse (many frames); output: Normal, DC1 or DC2 ("None = Normal") (EXP-S - slide 30).
- Three parts shown: AI05 (cell count per frame), DC Smooth Module, DC Logic Module (EXP-S - slides 30-33).
- AI05 step: input 1 timelapse, output a JSON file with the time and cell count of each frame (EXP-S - slides 34-35).
- Why a Smooth Module: the AI05 result against the true label (from ASTEC - [CƠ SỞ]) shows noisy places that disturb the logic module (EXP-S - slides 36-37).
- Smooth Module in plain words: it removes noise spikes from the cell-count sequence. Worked example: a pattern 5 → 4 → 5 is rare, so it is a spike; if the probability of 4 cells at that frame is low (0,55) it is smoothed to 5 → 5 → 5; if high (0,92) it is kept (EXP-S - slides 38-39).
- Comparison shown: with and without the Smooth Module, against the doctor's judgement; one case Normal and one DC2 (EXP-S - slide 40).
- Logic Module: applies rules to the smoothed series and decides Normal / DC1 / DC2; data labelled by [CƠ SỞ] are run through the logic module (EXP-S - slide 33). Formula and rule details are not in the text, see original, slides 31-33.
- Result shown to the customer: full pipeline, F-DC v4.1 (Phase 4): 128 timelapses (Normal 63, DC1 40, DC2 25), correct 63 / 40 / 23 = 126, accuracy 100% / 100% / 92%, total 98.43% (EXP-S - slide 41). Same figures as P4-R - slide 57 (see [timeline](timeline/README.md)).

## AI04 — Reverse Cleavage detection (slides 42-55)
- Input: 1 timelapse; output: Normal, RC1 or RC2 (EXP-S - slide 43). Same three parts as AI03: AI05, RC Smooth Module, RC Logic Module (EXP-S - slides 43-51).
- Logic is explained by version: version 3.0 as a mathematical expression (see original, slide 44) with worked examples of cell-count sequences (slides 45-46); version 4.0 changes the rule that defines RC (EXP-S - slides 44-47).
- Version 4.0 is shown in two parts: "solving RC2 → RC1" (slides 48-49) and "solving RC1 → RC2" (slide 50). The rule contents are drawings, see original, slides 47-50. The cause behind each fix is given in P4-R - slide 66 (see [timeline](timeline/README.md)).
- Smooth Module "similar to DC" removes spikes from the cell series (EXP-S - slide 53). Comparison with and without it against the doctor's judgement: one RC2 case that becomes RC1 without smoothing, and one Normal case that becomes RC1 without smoothing (EXP-S - slides 54-55). Inference (medium): the labels on slides 54-55 pair "without Smooth Module" with the wrong class, from the layout of the extract; confirm in the original.
- No metrics are given for AI04 in this deck.

## How the deck explains common ideas (for reuse)
- A model = backbone (encoder: extracts features) + decoder (turns features into masks and classes) + matching with labelled masks for training (EXP-S - slides 5, 13-15, 22-28).
- Detection (AI01, AI02, AI05) works on images; judgement of cleavage (AI03, AI04) works on the sequence of cell counts over time, with smoothing then logic rules (EXP-S - slides 2, 30, 43).
- Labels come from ASTEC - [CƠ SỞ] (doctor-labelled masks / true cell-count series) and are used in training and in the comparison slides (EXP-S - slides 15, 20, 28, 33, 36, 52).

## Open points

- Slide 2 says "Ver3.0" for the AI in use, while P4-R reports v5.0 / [IS-SEG-MultiState] / v7.0 / v4.1 / v4.0 delivered on 2026/06/30. Inference (medium): "Ver3.0" is the name of the application AI set (as in the March deck) and was not updated; confirm with the FJS AI team (EXP-S - slide 2).
- AI01 slides 5-15 mix labels "PN" and "cell" in the diagrams ("Mask tương ứng PN" on slide 5; "Mask tương ứng cell" on slides 7-15). Wording seems copied from AI05; check the original (EXP-S - slides 5, 7-15).
- The deck has 56 slides; the earlier 48-slide edition of the March 2026 deck is not compared here (batch scope).
- Formulas, rule drawings and the logic parameters of F-DC and F-RC are images: see original, slides 31-33 and 44-50.
