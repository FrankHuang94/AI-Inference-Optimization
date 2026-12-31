# AI Inference Optimization

**How AI inference is made faster and cheaper, which companies do it, and who keeps the profit.**

*Inference* is running a finished AI model to get an answer. It happens every time somebody asks. This is a visual, sourced book about it: 131 pages, 873 pictures, 14 pages to play with, a searchable database of companies, and the tables behind it all. Software comes first. Chips appear where they change the software.

**For whom:** you know business, finance or chips, and you do not write software. Code is explained in plain English first and shown second. 简体中文: a [Chinese translation of all pages](zh-CN/README.md), for reference only.

> **Status: complete on 31 December 2026.** Prices, versions and deals age within weeks. Each page names the day on which it was checked, and [this list](PROGRESS.md#what-ages-first) says what will be wrong first.

![Grid of nine questions with a short answer each, the confidence and the weakest spot. High confidence for time and money, techniques, history and frameworks. Medium for combinations, layers, companies, prices and AI-written code.](docs/assets/svg/na-dials.svg)

*The whole repo on one page: [the nine answers](docs/part-6-synthesis/6.5-nine-answers.md).*

## Where to start

| You have | Read |
|---|---|
| A quarter of an hour | [The nine answers on one page](docs/part-6-synthesis/6.5-nine-answers.md) |
| Half an hour, an evening or a weekend | [The fast path](docs/reference/fast-path.md): three routes that build on each other |
| One question | [All pages by question](docs/README.md), with reading times |
| A meeting tomorrow | [The conversation guide](docs/reference/conversation-guide.md) and [one hundred questions](docs/part-6-synthesis/6.4-diligence-questions.md) to ask a company |
| A word you do not know | [The glossary](docs/reference/glossary.md) |

New to the subject? Start with [the one-page map](docs/part-0-start-here/0.1-one-page-map.md) and [the life of one request](docs/part-0-start-here/0.2-life-of-one-request.md), then read the nine answers.

![Eight stacked layers from application to chip: application, gateway, inference service, cluster control, engine, cache, compilers and kernels, chips and links. Each lists its job, the technique cards that live there and example products.](docs/assets/svg/map-layers.svg)

*Where the pieces sit, from the app at the top to the chip at the bottom. From [the one-page map](docs/part-0-start-here/0.1-one-page-map.md).*

## How far can you trust it?

**Claims about performance or money carry a grade on the page that holds the evidence.** Short lists such as the flashcards link to it. Most company claims get a D.

| Grade | Meaning |
|---|---|
| A | Independent benchmark, public record, or replicated |
| B | Paper with code or a detailed method; official page |
| C | Detailed company engineering post |
| D | Company claim without enough detail |
| E | Press report or estimate |

- **An AI wrote it.** This repository was written by Claude, a model made by Anthropic, and checked by further instances of the same AI that had not seen the drafts. No human expert has reviewed it as a whole.
- **Conflict note.** Anthropic is a large user of AI inference and appears in these pages. It is treated by the same rules as any other company, and pages on which it plays a part say so. Fifteen of the sixteen companies with a page of their own have a tie to it, mostly a shared investor. Their pages name it.
- **What is weak** stands at the end of the [progress file](PROGRESS.md#weak-areas-and-open-checks). What could not be confirmed stands in the [verification log](docs/reference/verify-log.md).
- Only public sources. No investment advice, and no advice for a particular buyer. Scores and verdicts are this repository's own judgment.

The full rules are [here](docs/reference/evidence-rules.md).

## What is in it

<!-- nav:start -->
| Part | Focus | Pages | Words |
|---|---|---|---|
| 0 | Start here | 3 | 5,000 |
| 1 | Foundations | 5 | 8,000 |
| 2 | Optimization techniques ★ | 40 | 78,000 |
| 3 | Frameworks and software systems ★ | 25 | 56,000 |
| 4 | Company landscape ★ | 41 | 76,000 |
| 5 | Economics | 6 | 12,000 |
| 6 | Synthesis | 5 | 12,000 |
| Reference | Glossary, papers, timeline, conversation guide, flashcards | 6 | 19,000 |
<!-- nav:end -->

★ marks the three main parts. [All pages by question](docs/README.md).

## Pages to play with

Download a page and open it in a browser. All of them work offline.

| To understand | Open |
|---|---|
| One request | [request lifecycle explorer](docs/interactive/request-lifecycle-explorer.html) · [roofline explorer](docs/interactive/roofline-explorer.html) · [KV cache calculator](docs/interactive/kv-cache-calculator.html) |
| Many users | [batching simulator](docs/interactive/batching-simulator.html) · [prefix-cache simulator](docs/interactive/prefix-cache-simulator.html) · [prefill and decode split simulator](docs/interactive/prefill-decode-split-simulator.html) |
| Tricks and their sum | [speculative decoding simulator](docs/interactive/speculative-decoding-simulator.html) · [technique-stacking calculator](docs/interactive/technique-stacking-calculator.html) · [framework comparison explorer](docs/interactive/framework-comparison-explorer.html) |
| Money | [cost-per-token model](docs/interactive/cost-per-token-model.html) · [price-history explorer](docs/interactive/price-history-explorer.html) · [build-against-buy calculator](docs/interactive/build-against-buy-calculator.html) |
| Who and when | [company database](docs/database.html) · [company market map](docs/interactive/company-market-map.html) · [breakthrough timeline](docs/interactive/breakthrough-timeline.html) |

Ten small [labs](labs) in Python run on a laptop processor. The [tiny engine](labs/tiny-engine/README.md) runs a real open model in about 500 lines.

## The data

`data/` holds the facts behind the pages: 278 companies, 381 funding rounds, 204 revenue figures, 186 deals, 1,981 measurements, 454 token prices, 1,478 dated events and 113 programs with their versions. Every row has a source, a date and a grade. Start with the [data guide](docs/reference/data-schema.md).

## For contributors

`CLAUDE.md` holds the working rules, [PROGRESS.md](PROGRESS.md) the state of the work and the monthly refresh. `make check` runs every test.

```bash
make setup
make check
```
