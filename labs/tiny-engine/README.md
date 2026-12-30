# Lab: a tiny inference engine

An engine for language models in one file of about 500 lines. It needs numpy for the arithmetic and `tokenizers` to turn text into tokens. It runs a real open model on one processor core. Each idea of a modern engine is a switch, so you can turn it on and measure what it does.

```bash
pip install numpy tokenizers
python labs/tiny-engine/tiny_engine.py --prompt "Why is the sky blue?"
python labs/tiny-engine/measure.py            # all experiments, some minutes
python labs/tiny-engine/measure.py batching   # one experiment
python labs/tiny-engine/measure.py once       # one run of each, nothing written
```

The first start downloads the model, SmolLM2 with 135 million weights (Hugging Face, Apache 2.0, 0.27 GB), into `~/.cache/tiny-engine`. The download is pinned to one commit.

Supports page [3.17](../../docs/part-3-frameworks/3.17-tiny-engine.md), which explains the steps and compares them with vLLM and SGLang.

## What it shows

| Switch | Idea | Card or page |
|---|---|---|
| `cache` | Keep notes instead of reading everything again | [1.3](../../docs/part-1-foundations/1.3-kv-cache.md) |
| `batching`, `seats` | One at a time, in groups, or seats refilled at once | [1.4](../../docs/part-1-foundations/1.4-batching-speed-cost.md) |
| `reserve` | One unbroken stretch for each request, or pages | [PagedAttention](../../docs/part-2-techniques/breakthroughs/04-pagedattention.md) |
| `reuse` | Find the notes of a known opening | [2.3](../../docs/part-2-techniques/cards/2.03-prefix-caching.md) |
| `budget` | Read long prompts in pieces | [1.4](../../docs/part-1-foundations/1.4-batching-speed-cost.md) |
| `guesser` | Guess ahead, by copying or with a smaller model | [2.7](../../docs/part-2-techniques/cards/2.07-speculative-decoding.md) |
| `Template` | Allow only tokens that fit a form | [2.15](../../docs/part-2-techniques/cards/2.15-structured-output-agents.md) |

## Checked against

- **A standard library.** The scores of this model code were compared with those of Hugging Face's `transformers` for both model sizes. The largest difference was 0.0001, and 60 tokens of greedy text were identical. That check needs PyTorch and is not part of the repo's tests.
- **Itself.** `tests/test_tiny_engine.py` runs without a download, on a model with random weights. Every switch must leave the answers unchanged, and pages, seats and guesses must add up.

## What it simplifies

| Here | In a real server |
|---|---|
| Always the likeliest token | Tokens are drawn by chance |
| One processor core | Thousands of units in a chip, with kernels made for them |
| A step with four users costs 2.7 times as much as one with a single user | On a chip, a step with 32 users costs little more than one with a single user |
| Requests are known from the start | They arrive at any moment, and answers are streamed |
| One machine | Models cut over chips, reading split from writing, routers |
| Greedy text for a small model | The small model writes simple text and makes mistakes |

Counts in `results.json` (steps, tokens, empty seats) are the same on every run. Seconds depend on the machine; each is the middle of three runs.
