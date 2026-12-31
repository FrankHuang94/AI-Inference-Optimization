# vLLM with Inferact, SGLang with RadixArk

**Type:** comparison 4.5.3 · **Checked:** 2026-12-31 · **Question:** two free engines, each with a company built around it. Does the company matter when you choose the engine? · **Reading time:** 5 minutes

## The short version

- **The engines are close.** On 31 pairs of public runs vLLM was ahead 13 times and SGLang 14 times. Four pairs were level.
- **The projects are not built alike.** vLLM belongs to a foundation, with seats spread over more than ten employers. SGLang belongs to a small charity, and half of the people who drive its merges work at RadixArk.
- **The companies bet on different things.** [Inferact](../deep-dives/inferact.md) sells tokens today, with a price list. [RadixArk](../deep-dives/radixark.md) keeps the engine free and hopes to earn with training.
- **For most users the company does not decide.** Both engines run without it, and larger firms sell support for either.

(Conflict note: Anthropic made the author of this page. It shares investors with both companies: Lightspeed, Sequoia and Altimeter with Inferact; Spark, Accel, NVIDIA and AMD with RadixArk. Claude is a co-author of many changes that both companies made to the engines.)

## Side by side

| | vLLM and Inferact | SGLang and RadixArk |
|---|---|---|
| The engine is free since | June 2023 | January 2024 |
| The name belongs to | A foundation | The charity LMSYS |
| Written rules for disputes | Yes. Five lead maintainers decide, three of them at Inferact | We found none |
| Version | 0.36, about every two weeks | 1.0, since December 2026 |
| Public Python projects that use it | 1,821 | 54 |
| The company began | November 2025 | August 2025 |
| Money raised | $150M at $800M | $100M at $400M |
| Sold with a public price | Tokens | Nothing |
| Kept private | Control layer, and search for better settings. How its installed engine differs from the free one is not said | Software for training |
| A customer who says that it pays | None that we found | None that we found |

![Stacked bars. vLLM, 62 people: Inferact 16, Red Hat and IBM 15, chip makers 16, Meta 4, others 11. SGLang, 18 people: RadixArk 9, chip makers 2, Meta 4, others 3.](../../assets/charts/engines-seats.svg)

**Figure 1. vLLM could lose any one employer and go on. SGLang could hardly lose RadixArk.** The second half is our reading. Source: lists of both projects, 30 December 2026, `data/calc/maintainers_by_employer.csv`.

**Who writes the code?** Not mainly these two. By address AMD wrote three times as much in 2026 as the company around the engine, in vLLM and in SGLang alike.

![Bar charts of the share of changes in 2026 by company address. vLLM: AMD 11.3%, Intel 4.6%, Red Hat 3.8%, Inferact 3.5%, NVIDIA 2.9%, Meta 0.9%. SGLang: AMD 6.1%, NVIDIA 3.0%, Intel 2.5%, RadixArk 2.0%, Meta 0.5%.](../../assets/charts/engines-authors.svg)

**Figure 2. Chip makers do a large part of the work on both.** Source: git histories, 2026, `data/calc/company_commits.csv`. Most changes carry a private address. Counted by person, whatever the address, it is 14.1% for Inferact, 13.5% for AMD and 8.1% for Red Hat in vLLM, and 23.1% for RadixArk in SGLang (`data/calc/vllm_by_company.csv`, `project_share_new.csv`).

## What the tests say

| Question | vLLM | SGLang | Grade |
|---|---|---|---|
| More work for each chip on one server, 20 pairs | Ahead in 11 | Ahead in 7 | B |
| The same with reading split from writing, 11 pairs | Ahead in 2 | Ahead in 7 | B |
| Typical gap, whoever wins | 1.5 times on one server, 1.15 with the split | the same | B |
| Days until the main code runs a new model, middle of ten | 3 | 7.5 | A |
| Days until a stable version contains it | 16 | 18 | A |

![Stacked bars. On one server vLLM is ahead in 11 of 20 pairs, SGLang in 7, two are level. With the split SGLang is ahead in 7 of 11, vLLM in 2, two are level.](../../assets/charts/engines-pairs.svg)

**Figure 3. Each engine has a layout in which it wins more often.** Source: [InferenceX](https://inferencex.semianalysis.com), September to December 2026, `data/calc/sglang_vllm_pairs.csv`.

These tests measure the free engines. **Neither company's own service has an outside speed test.** For Inferact there is a count of broken orders to tools: with eight models it stood anywhere from first to 55th of 56 ([.txt](https://providers.dottxt.ai/providers/inferact-vllm.json), December 2026). RadixArk has no public service to test.

![Dot chart of ten models with the days until a stable version of each engine. vLLM was first with gpt-oss, V3.2, V4, MiniMax M3 and V4.1 Flash; SGLang with Qwen3.5, Kimi K3, Muse Spark, Kimi K3.1 Pro and Ergo.](../../assets/charts/engines-days.svg)

**Figure 4. With new models it is a draw.** Source: git histories and package index, 2025 and 2026, `data/calc/zero_days.csv`; the full story is [case 3.19.5](../../part-3-frameworks/case-studies/05-day-zero-support.md).

## Which one for which job

| The job | Our reading |
|---|---|
| You run the engine yourself | Choose by a test on your own traffic ([page 3.15](../../part-3-frameworks/3.15-comparison-guide.md)). The company does not matter |
| You want a contract for support | Neither company publishes a price for it. By the year Red Hat asks about $0.29 a chip-hour for vLLM, and NVIDIA $0.51 for both engines. By the hour it is $0.05 to $0.74 and $1.00 ([page 4.3.13](../deep-dives/red-hat.md)) |
| Somebody else shall run it, today | Inferact has a price list. But so do the [older hosts](01-baseten-fireworks-together.md), with years of practice |
| You train models by trial and error, with the engine in the loop | SGLang and RadixArk's free tool Miles |
| Your chip is not from NVIDIA | Both engines run on several makers' chips. Look at the [plug-in's age](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) first |
| You release an open model | Both. Containers for both engines often stand ready on the first day |
| You fear that the free engine will be closed one day | vLLM is safer on paper: its name belongs to a foundation. Both have licenses that let anybody go on with the last free version |

## What would change this answer

- **A named customer who pays.** For either company it would be the first that we know of.
- **A change in the free engine that arrives late.** Both say that they hold nothing back. The proof would be a gap between the private and the free version that outsiders can measure.
- **A move of the people.** In vLLM the seats belong to people and not to companies. If several of them left Inferact or RadixArk, the company would lose its main asset.
- **A third engine.** [TokenSpeed](https://lightseek.org/blog/lightseek-tokenspeed) appeared in May 2026, with creators from NVIDIA, AMD and other firms.

The nearest semiconductor comparison is an open chip design such as RISC-V with companies built around it. Buyers choose the design first and the supplier second. The comparison breaks on speed. A new version of a chip design takes years, a new version of these engines two weeks.

## Related pages

- [Inferact](../deep-dives/inferact.md) and [RadixArk](../deep-dives/radixark.md)
- [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) and [SGLang](../../part-3-frameworks/deep-dives/3.02-sglang.md), the engines
- [Which framework when](../../part-3-frameworks/3.15-comparison-guide.md)
- [Turning an open-source engine into a company](../case-studies/02-open-source-to-company.md)

## Sources

- [A] Git histories of vLLM and SGLang, counted on 30 December 2026: `data/calc/company_commits.csv`, `maintainers_by_employer.csv`, `zero_days.csv`
- [B] InferenceX, runs of September to December 2026: `data/calc/sglang_vllm_pairs.csv`. <https://inferencex.semianalysis.com>
- [B] vLLM, rules of the project. <https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/governance/process.md>
- [A] SGLang, list of maintainers. <https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/.github/MAINTAINER.md>
- [B] .txt (2026-12-30). Broken tool calls by seller. <https://providers.dottxt.ai/providers/inferact-vllm.json>
- Money, customers and quotes: the pages of the two companies.
