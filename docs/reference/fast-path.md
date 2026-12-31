# Fast path

**Type:** reference · **Checked:** 2026-12-31 · **Question:** what should I read first if I do not have time for everything? · **Reading time:** 4 minutes

## The short version

- **Half an hour:** three pages give the whole picture.
- **One evening:** eight more explain how it works and where the money goes.
- **A weekend:** fourteen more, and you can hold your own in a talk with an engineer or a founder.
- Each route stands on the one before it. If you have one single question, use the tables below instead.
- Reading times count 200 words a minute and half a minute for each picture.

## Three routes

![Three lines like a subway map. Half an hour: three stops. One evening: eight stops. A weekend: fourteen stops. Each line starts where the one before it ends.](../assets/svg/fast-path-map.svg)

**Figure 1. Stop where your time ends. Each line builds on the one before it.** Source: this repo, `data/fast_path.csv`, December 2026.

### Half an hour (32 minutes)

| Stop | Page | Minutes | Why |
|---|---|---|---|
| 1 | [0.1 The one-page map](../part-0-start-here/0.1-one-page-map.md) | 9 | The map: eight layers and who sits where |
| 2 | [0.2 The life of one request](../part-0-start-here/0.2-life-of-one-request.md) | 10 | One question followed from the keyboard to the chip |
| 3 | [6.5 The nine answers on one page](../part-6-synthesis/6.5-nine-answers.md) | 13 | The nine answers with their confidence. On the first pass read numbers 1, 6, 7 and 9. The words of the others come on the two longer routes |

### One evening (about 1.5 hours)

| Stop | Page | Minutes | Why |
|---|---|---|---|
| 1 | [0.3 How to read a performance claim](../part-0-start-here/0.3-reading-performance-claims.md) | 11 | Ten traps in speed claims. Read it before any number |
| 2 | [1.1 Prefill and decode](../part-1-foundations/1.1-prefill-and-decode.md) | 11 | Reading and writing are two different jobs |
| 3 | [1.3 The KV cache](../part-1-foundations/1.3-kv-cache.md) | 11 | The notes that a model keeps. Half of the field turns on them |
| 4 | [1.4 Batching and the speed-against-cost curve](../part-1-foundations/1.4-batching-speed-cost.md) | 10 | Why there is no single cost of a token |
| 5 | [2.3 Prefix caching and cache reuse](../part-2-techniques/cards/2.03-prefix-caching.md) | 18 | Reuse of known text: the first lever for agents |
| 6 | [5.3 Where the margin goes](../part-5-economics/5.3-margins.md) | 12 | Who keeps what of a dollar |
| 7 | [6.1 Which layer captures value?](../part-6-synthesis/6.1-value-capture.md) | 14 | Which layer captures value |
| 8 | [3.15 Framework comparison and selection guide](../part-3-frameworks/3.15-comparison-guide.md) | 13 | How the engines really differ |

### A weekend (about 4 hours)

| Stop | Page | Minutes | Why |
|---|---|---|---|
| 1 | [2.0 How inference got fast: a history](../part-2-techniques/2.00-history.md) | 26 | Six eras in ten years |
| 2 | [2.6 Quantization and number formats](../part-2-techniques/cards/2.06-quantization.md) | 19 | Smaller numbers |
| 3 | [2.7 Speculative decoding and multi-token prediction](../part-2-techniques/cards/2.07-speculative-decoding.md) | 20 | Guessing ahead |
| 4 | [2.8 Splitting prefill from decode](../part-2-techniques/cards/2.08-prefill-decode-split.md) | 20 | Reading and writing on separate machines |
| 5 | [2.17 How techniques combine](../part-2-techniques/2.17-how-techniques-combine.md) | 18 | Why two gains do not multiply |
| 6 | [2.16 AI-written inference software](../part-2-techniques/cards/2.16-ai-written-inference.md) | 21 | Programs written by AI |
| 7 | [2.18.2 Continuous batching (Orca)](../part-2-techniques/breakthroughs/02-continuous-batching.md) | 8 | The story of the batch that nobody has to wait for |
| 8 | [3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md) | 22 | The most used engine from the inside |
| 9 | [4.0 How the industry formed](../part-4-companies/4.00-history.md) | 27 | How the companies came and went |
| 10 | [4.5.4 Private engines against open-source engines](../part-4-companies/comparisons/04-private-vs-open-engines.md) | 8 | Private engines against free ones |
| 11 | [4.6.5 A price war](../part-4-companies/case-studies/05-price-war.md) | 10 | A price war with the books open |
| 12 | [5.1 Cost per token from first principles](../part-5-economics/5.1-cost-per-token.md) | 11 | The cost of a token from the chip upward |
| 13 | [5.2 Prices over time](../part-5-economics/5.2-prices.md) | 15 | Prices over time |
| 14 | [6.3 Scenarios to 2030](../part-6-synthesis/6.3-scenarios.md) | 15 | Four futures and how to notice them |

## By question

These are the nine questions that the repo was built to answer.

| Question | Read |
|---|---|
| Where do the time and the money go when a model answers? | [0.2](../part-0-start-here/0.2-life-of-one-request.md) · [1.1](../part-1-foundations/1.1-prefill-and-decode.md) · [1.4](../part-1-foundations/1.4-batching-speed-cost.md) · [5.1](../part-5-economics/5.1-cost-per-token.md) |
| Which techniques are there, and how much does each really save? | [2.0](../part-2-techniques/2.00-history.md) · [2.3](../part-2-techniques/cards/2.03-prefix-caching.md) · [2.6](../part-2-techniques/cards/2.06-quantization.md) · [2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| Which of them combine well, and which cancel out? | [2.17](../part-2-techniques/2.17-how-techniques-combine.md) · [2.19.2](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |
| Which layer matters most: model, kernel, engine, cluster or chip? | [2.0](../part-2-techniques/2.00-history.md) · [2.19.7](../part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) · [3.15](../part-3-frameworks/3.15-comparison-guide.md) · [5.1](../part-5-economics/5.1-cost-per-token.md) |
| Who are the companies, and what is their advantage? | [4.1](../part-4-companies/4.01-market-map.md) · [4.5.1](../part-4-companies/comparisons/01-baseten-fireworks-together.md) · [4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md) · [4.8](../part-4-companies/4.08-deals.md) |
| Why did token prices fall so fast, and who can still earn? | [5.2](../part-5-economics/5.2-prices.md) · [5.3](../part-5-economics/5.3-margins.md) · [4.6.5](../part-4-companies/case-studies/05-price-war.md) |
| How did it all begin, and who earned the money? | [2.0](../part-2-techniques/2.00-history.md) · [3.0](../part-3-frameworks/3.00-history.md) · [4.0](../part-4-companies/4.00-history.md) · [4.9](../part-4-companies/4.09-people-origins.md) |
| How are the engines built, and which one fits which job? | [3.15](../part-3-frameworks/3.15-comparison-guide.md) · [3.1](../part-3-frameworks/deep-dives/3.01-vllm.md) · [3.2](../part-3-frameworks/deep-dives/3.02-sglang.md) · [3.3](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) |
| What if AI writes fast code itself? | [2.16](../part-2-techniques/cards/2.16-ai-written-inference.md) · [4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md) · [4.7](../part-4-companies/4.07-in-house-teams.md) · [6.2](../part-6-synthesis/6.2-ai-written-optimization.md) |

## By what you want to do

| You want to | Read | Then try |
|---|---|---|
| Follow a talk between engineers | [0.2](../part-0-start-here/0.2-life-of-one-request.md) · [1.1](../part-1-foundations/1.1-prefill-and-decode.md) · [1.3](../part-1-foundations/1.3-kv-cache.md) · [2.11](../part-2-techniques/cards/2.11-scheduling-routing.md) | [conversation guide](conversation-guide.md) |
| Judge a speed claim | [0.3](../part-0-start-here/0.3-reading-performance-claims.md) · [1.4](../part-1-foundations/1.4-batching-speed-cost.md) · [3.16](../part-3-frameworks/3.16-measuring-performance.md) · [2.17](../part-2-techniques/2.17-how-techniques-combine.md) | [roofline explorer](../interactive/roofline-explorer.html) |
| Judge a company | [4.2](../part-4-companies/4.02-database.md) · [4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md) · [5.3](../part-5-economics/5.3-margins.md) · [6.4](../part-6-synthesis/6.4-diligence-questions.md) | [company database](../database.html) |
| Choose an engine | [3.15](../part-3-frameworks/3.15-comparison-guide.md) · [3.16](../part-3-frameworks/3.16-measuring-performance.md) · [2.19.8](../part-2-techniques/case-studies/08-engine-migration.md) | [framework comparison explorer](../interactive/framework-comparison-explorer.html) |
| Understand the money | [5.1](../part-5-economics/5.1-cost-per-token.md) · [5.2](../part-5-economics/5.2-prices.md) · [5.6](../part-5-economics/5.6-build-rent-buy.md) · [4.6.6](../part-4-companies/case-studies/06-in-house-and-out.md) | [cost-per-token model](../interactive/cost-per-token-model.html) |
| Judge NVIDIA's lead in software | [3.9](../part-3-frameworks/layers/3.09-kernels.md) · [6.2](../part-6-synthesis/6.2-ai-written-optimization.md) · [3.19.6](../part-3-frameworks/case-studies/06-rocm-amd.md) · [4.3.14](../part-4-companies/deep-dives/nvidia.md) | [framework comparison explorer](../interactive/framework-comparison-explorer.html) |
| See it run | [3.17](../part-3-frameworks/3.17-tiny-engine.md) · [1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md) · [2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) | [tiny engine](../../labs/tiny-engine/README.md) |

## What to skip at first

- The code excerpts. Each one is explained in the sentence before it.
- The tables of evidence. Come back when somebody quotes one of the numbers.
- The deep dives into single companies. Read the one whose name comes up.

A word you do not know? Look it up in the [glossary](glossary.md).

## Related pages

- [The one-page map](../part-0-start-here/0.1-one-page-map.md) · [Glossary](glossary.md) · [Conversation guide](conversation-guide.md) · [The nine answers on one page](../part-6-synthesis/6.5-nine-answers.md)
