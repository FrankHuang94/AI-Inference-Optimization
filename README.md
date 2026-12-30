# AI Inference Optimization

**How AI inference is made faster and cheaper, which companies do it, and who keeps the profit.**

A visual, sourced knowledge base. Software comes first: techniques, engines, frameworks and the companies built on them. Chips appear only where they change the software.

> **Status, 30 December 2026: Parts 0 and 1, the history, all sixteen technique cards, the page on combining them, and three sample pages are written.** The rest is planned. See [progress](PROGRESS.md) and the [full contents](docs/README.md).

## Start here

| Page | What it answers |
|---|---|
| [The one-page map](docs/part-0-start-here/0.1-one-page-map.md) | What are the parts, and who sits where? |
| [The life of one request](docs/part-0-start-here/0.2-life-of-one-request.md) | Where do the seconds and the cents go? |
| [How to read a performance claim](docs/part-0-start-here/0.3-reading-performance-claims.md) | How can the same data show one rack to be 3 times and 81 times faster than another? |

![Animation of static and continuous batching: the same eight requests finish in 16 steps or 12, because continuous batching refills a free seat at once.](docs/assets/anim/batching-seats.svg)

*Why refilling seats matters. From [page 1.4](docs/part-1-foundations/1.4-batching-speed-cost.md).*

## Then go deeper

| Page | What it answers |
|---|---|
| [How inference got fast](docs/part-2-techniques/2.00-history.md) | Which breakthroughs changed the field, and who earned the money? |
| [Kernels and compilers](docs/part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Why does the same chip run the same model several times faster with other software? |
| [Efficient attention](docs/part-2-techniques/cards/2.02-efficient-attention.md) | How did the notes a model keeps shrink a hundredfold in two years? |
| [Prefix caching](docs/part-2-techniques/cards/2.03-prefix-caching.md) | Why does one agent task cost 27 cents to read, and the same task $2.76? |
| [KV cache compression](docs/part-2-techniques/cards/2.04-kv-cache-compression.md) | Which way of shrinking the notes do servers really use? |
| [KV cache offloading](docs/part-2-techniques/cards/2.05-kv-cache-offloading.md) | When is it faster to fetch old notes than to read the text again? |
| [Quantization](docs/part-2-techniques/cards/2.06-quantization.md) | What do fewer bits save, and what do short tests hide? |
| [Speculative decoding](docs/part-2-techniques/cards/2.07-speculative-decoding.md) | How can a model write several words in the time of one, and when does that backfire? |
| [Splitting prefill from decode](docs/part-2-techniques/cards/2.08-prefill-decode-split.md) | Should reading and writing run on different machines? |
| [Serving expert models](docs/part-2-techniques/cards/2.09-moe-serving.md) | Why do 32 chips sometimes make more, chip for chip, than four? |
| [Parallelism and racks](docs/part-2-techniques/cards/2.10-parallelism-rack-scale.md) | What does a 72-chip rack buy, and when is it wasted? |
| [Scheduling and routing](docs/part-2-techniques/cards/2.11-scheduling-routing.md) | How can the same servers do twice the work behind a smarter door? |
| [Model routing and cascades](docs/part-2-techniques/cards/2.12-model-routing-cascades.md) | Does a small model with a large one behind it really save money? |
| [Pruning and distillation](docs/part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | Which parts of a model can be cut, and who repairs it? |
| [Pictures and video](docs/part-2-techniques/cards/2.14-multimodal-media.md) | Why does one open model take 4 seconds at one seller and 3 minutes at another? |
| [Structured output and agents](docs/part-2-techniques/cards/2.15-structured-output-agents.md) | Why do the same weights break one tool call in four at some sellers? |
| [AI-written software](docs/part-2-techniques/cards/2.16-ai-written-inference.md) | Can a model write the code that makes models fast? |
| [How techniques combine](docs/part-2-techniques/2.17-how-techniques-combine.md) | If one trick gives 2 times and another 3, is that 6? |
| [DeepSeek's inference system](docs/part-2-techniques/case-studies/02-deepseek-inference-system.md) | Does the famous 545% margin hold up when you redo the arithmetic? |
| [vLLM](docs/part-3-frameworks/deep-dives/3.01-vllm.md) | How is the most widely used open engine built, and who really controls it? |
| [Baseten](docs/part-4-companies/deep-dives/baseten.md) | What does an inference company priced at $26B to $30B own that a rival could not copy? |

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
| 0 | Start here | 3 of 3 | 5,500 |
| 1 | Foundations | 5 of 5 | 9,500 |
| 2 | Optimization techniques ★ | 35 of 40 | 81,700 |
| 3 | Frameworks and software systems ★ | 1 of 25 | 60,000 |
| 4 | Company landscape ★ | 1 of 35 | 66,100 |
| 5 | Economics | 0 of 6 | 7,800 |
| 6 | Synthesis | 0 of 5 | 7,000 |
| Reference | Glossary, papers, timeline, conversation guide | 0 of 6 | |
<!-- nav:end -->

★ marks the three priority parts, about 87% of all words.

## Interactive pages and labs

Download a page and open it in a browser. All of them work offline.

- [request lifecycle explorer](docs/interactive/request-lifecycle-explorer.html)
- [roofline explorer](docs/interactive/roofline-explorer.html)
- [KV cache calculator](docs/interactive/kv-cache-calculator.html)
- [batching simulator](docs/interactive/batching-simulator.html)
- [prefix-cache simulator](docs/interactive/prefix-cache-simulator.html)
- [speculative decoding simulator](docs/interactive/speculative-decoding-simulator.html)
- [prefill and decode split simulator](docs/interactive/prefill-decode-split-simulator.html)
- [technique-stacking calculator](docs/interactive/technique-stacking-calculator.html)
- [breakthrough timeline](docs/interactive/breakthrough-timeline.html)

Seven small [labs](labs) in Python run on a laptop CPU in seconds and check the same formulas: [roofline](labs/roofline/README.md), [KV cache](labs/kv-cache/README.md), [batching](labs/batching/README.md), [prefix cache](labs/prefix-cache/README.md), [speculative decoding](labs/speculative-decoding/README.md), [prefill and decode split](labs/prefill-decode-split/README.md) and [technique stacking](labs/technique-stacking/README.md).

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
