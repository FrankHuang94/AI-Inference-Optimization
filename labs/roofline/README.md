# Lab: memory or arithmetic?

Measures, in about 15 seconds on a laptop CPU, why reading a prompt and writing an answer stress a chip in opposite ways.

```bash
pip install numpy
python labs/roofline/lab.py
```

Supports page [1.1](../../docs/part-1-foundations/1.1-prefill-and-decode.md) and page [1.2](../../docs/part-1-foundations/1.2-memory-bandwidth-roofline.md). The [browser explorer](../../docs/interactive/roofline-explorer.html) uses the same formulas; `tests/test_foundations.py` compares the two.

## What it shows

1. **A real measurement on your computer.** One large matrix times one vector, then 2, 4, and up to 256 vectors at once. The matrix is too big for the processor's cache, so sharing each read pays.
2. **The roofline formula** for Llama 3.1 8B on an H100: speed for 1 to 512 users, and the time to read prompts of three lengths.

## Expected output

On a four-processor cloud server the shared read did about 12 times more arithmetic per second than one vector at a time (`measured.json`, 29 December 2026). Your ratio will differ. `results.json` holds the formula part, which is the same everywhere. Headline: arithmetic catches up with memory at about 295 users.

## Checked against

- The ceiling for Qwen 2.5 7B on an L4, 19.7 tokens a second, against 16.0 measured in [arXiv 2605.30571](https://arxiv.org/abs/2605.30571).
- The H100 balance point, 295 operations per byte, from NVIDIA's data sheet.

## What it simplifies

| Here | In a real server |
|---|---|
| Peak speeds from data sheets | 20% to 81% of memory speed in published measurements |
| Reading and writing never overlap | Engines mix chunks of prompts with writing |
| One chip | Many chips that wait for each other |
| No launching, sampling or scheduling time | On fast chips these can take over half of a small step |
| Random picks for mixture-of-experts models | Some experts are far more popular than others |
