# AI Inference Optimization

**How AI inference is made faster and cheaper, which companies do it, and who keeps the profit.**

A visual, sourced knowledge base. Software comes first: techniques, engines, frameworks and the companies built on them. Chips appear only where they change the software.

> **Status, 29 December 2026: four sample pages are ready for review.** The rest is planned. See [progress](PROGRESS.md) and the [full contents](docs/README.md).

## Start with a sample page

| Page | What it answers |
|---|---|
| [Speculative decoding](docs/part-2-techniques/cards/2.07-speculative-decoding.md) | How can a model write several words in the time of one, and when does that backfire? |
| [DeepSeek's inference system](docs/part-2-techniques/case-studies/02-deepseek-inference-system.md) | Does the famous 545% margin hold up when you redo the arithmetic? |
| [vLLM](docs/part-3-frameworks/deep-dives/3.01-vllm.md) | How is the most widely used open engine built, and who really controls it? |
| [Baseten](docs/part-4-companies/deep-dives/baseten.md) | What does an inference company priced at $26B to $30B own that a rival could not copy? |

![Animation of speculative decoding: a small model guesses four tokens at a time and a large model checks them in one pass, producing seven tokens in two passes.](docs/assets/anim/speculative-decoding.svg)

*Speculative decoding in two rounds. From [page 2.7](docs/part-2-techniques/cards/2.07-speculative-decoding.md).*

## How to read a claim

Every performance claim has its conditions and a grade.

| Grade | Meaning |
|---|---|
| A | Independent benchmark, or replicated |
| B | Paper with code or a detailed method |
| C | Detailed company engineering post |
| D | Company claim without enough detail |
| E | Press report or estimate |

Revenue always states its type, date and speaker. Reported deals are not called closed. The full rules are [here](docs/reference/evidence-rules.md).

## What is planned

<!-- nav:start -->
| Part | Focus | Pages written | Planned words |
|---|---|---|---|
| 0 | Start here | 0 of 3 | 5,500 |
| 1 | Foundations | 0 of 5 | 9,500 |
| 2 | Optimization techniques ★ | 2 of 40 | 81,700 |
| 3 | Frameworks and software systems ★ | 1 of 25 | 60,000 |
| 4 | Company landscape ★ | 1 of 35 | 66,100 |
| 5 | Economics | 0 of 6 | 7,800 |
| 6 | Synthesis | 0 of 5 | 7,000 |
| Reference | Glossary, papers, timeline, conversation guide | 0 of 6 | |
<!-- nav:end -->

★ marks the three priority parts, about 87% of all words.

## Interactive pages and labs

- [Speculative decoding simulator](docs/interactive/speculative-decoding-simulator.html): download the file and open it in a browser. It works offline.
- [Speculative decoding lab](labs/speculative-decoding/README.md): runs on a laptop CPU in about 10 seconds.

## The data

`data/` holds the facts behind the pages: companies, funding, revenue, deals, benchmarks, prices, milestones and framework versions. Every row has a source, a date and a grade. Start with the [data guide](docs/reference/data-schema.md).

## Who wrote this

**Conflict note.** This repository was written by Claude, an AI model made by Anthropic. Anthropic is a large user of AI inference and appears in these pages. We try to treat it like any other company, and readers should know.

Nothing here is investment advice. Only public sources are used. Scores and verdicts are this repository's own judgment from public evidence.

## For contributors

`CLAUDE.md` holds the working rules and `make check` runs every test.

```bash
make setup
make check
```
