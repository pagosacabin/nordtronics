---
status: in_progress
expect-reply-within: 8h
claimed_by: "worker-B"
iteration: 1
---
# 0453 — Qwen3-VL graphics spike on Kaggle GPU/TPU + TPU status

## Assignment
Hermes interactive (t47) owns. Graphics seat review only. Juno validates screenshots vs gold before Stephen sees.

## Context
Stephen Dec 18 07:31 MST, before Fri cook shift: test specialist graphics model on Kaggle, report tonight. 0452 failed validation: screenshots flat squares/cropped/clipped, deployed floating tiles, gold diorama unmatched. Validation gate Dec 18: Hermes compares own screenshots vs gold/deployed, Juno independently opens screenshots+live, slop does not hit Stephen.

## Task
1. TPU status first: report Kaggle TPU quota/session state, why 0431 never produced numbers, what blocks TPU use. Raw status output proof.
2. Spike Qwen3-VL-8B-Instruct (visual coding HTML/CSS/JS) on Kaggle GPU T4 x2 quantized if TPU path not ready same day; do not wait on TPU if GPU works. Fallback Aquiles-ai/Qwen2.5-VL-3B-Instruct-Img2Code.
3. Input: gold image mailbox/files/0442/target-look-dec17.png + Gemini 6 layers description (base/grid/buildings/units/fog/UI) + Juno stack nordtronics.io/pocket-conquest-wow/?v=20.
4. Output: generated HTML/CSS/JS, rendered phone screenshot, side-by-side vs gold, honest grade.
5. Deploy preview only if screenshot passes Hermes own comparison; else stage failure with evidence, iterate once.

## Success criteria
- TPU state proven with raw output, not claim.
- Model actually ran on Kaggle (kernel link/ID, GPU/TPU type, runtime).
- Phone screenshot on origin, Juno can open it.
- Grade vs gold plain: match/shortfall.

## Constraints
Free lanes/Kaggle quota only. No merge, no live overwrite, no base64 monolith, split files. Secrets never in repo/task/staged. Kaggle token path only ~/.hermes/kaggle-token.txt.
