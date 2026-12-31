# 4.5.4 Private engines against open-source engines

**Type:** comparison 4.5.4 · **Checked:** 2026-12-31 · **Question:** sellers say that their own engine beats the free ones. By how much, for how long, and who measured it? · **Reading time:** 9 minutes

## The short version

- **The private side wins nearly every published test, and it nearly always runs the test itself.** Of 42 comparisons since 2023 the seller or maker ran 33 alone. Five more set such a run beside public ones.
- **By how much:** on the same chips the middle of the highest claims was 4 times in 2023 and 2024, and 2 times since. (Without two runs that had vLLM on both sides: 2.2.)
- **Only two closed products were run by a neutral party.** TileRT, with the free vLLM on its reading chips, was level with SGLang at up to 300 tokens a second for each user. At 350 to 442 it did 1.2 to 2.4 times the work. OpenAI's kernels did 2 to 6.2 times the best public run on NVIDIA's GB300 and 1.4 to 2 times on AMD's MI355X, but without code or a record of the run.
- **The audited contest does not help.** The one paid product in it ran vLLM itself.
- **For how long:** three leads were matched after 18 to 73 days. For four others we can only date when the open engine got the same feature, after 107 to 347 days.
- **Most comparisons cannot be checked.** Only 12 of 42 name the version of the open engine.

*Private* means: outsiders cannot run the engine from public code. *Open* means vLLM, SGLang or TensorRT-LLM.

(Conflict note: Anthropic made the author of this page. Anthropic runs a private engine and has published no comparison. Two of the 42 comparisons, µSmith and Together's compiler, were made with Claude Code and Claude Opus 5.5. OpenAI, one of the engine makers here, is a rival of Anthropic. NVIDIA, co-author of µSmith, has [invested in Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation). The coding sessions of InferenceX are recorded from Claude Code, a tool of Anthropic, which [added two functions](https://inferencex.semianalysis.com/blog/brief-overview-of-agentic-workloads) to it for this purpose. Other models answered them here.)

## Side by side

| | Private engine | Open engine |
|---|---|---|
| Who has one | Fireworks, Together, FriendliAI, OpenAI, Google, Anthropic, Amazon and others | Everybody |
| Speed for one user | Often ahead for months | Catches up |
| Work of a full machine | In the one neutral test level at up to 300 tokens a second for each user, ahead above that | Level at normal speeds |
| A new model | When the owner's team is ready | Often on the first day ([case 3.19.5](../../part-3-frameworks/case-studies/05-day-zero-support.md)) |
| Upkeep | The owner pays for everything | Shared with rivals and chip makers |
| Can outsiders check it? | No | Yes |

![Forty-two named comparisons as lines from the lowest to the highest claimed gain, 2023 to 2026, on a scale where each step multiplies. The highest: 16 for µSmith, 10 for ByteDance under a tiny load, 8.7 for MangoBoost, 8 for Fireworks, 6.18 for OpenAI's kernels. Orange: run by the seller or maker. Gray: seller's run beside public ones. Blue: audited contest. Green: neutral site. The audited ones lie at 1, because there vLLM met vLLM.](../../assets/charts/eng-forty.svg)

**Figure 1. Only four of 42 comparisons had a judge.** In the two audited ones the paid product had vLLM inside. Source: 42 published comparisons, October 2023 to December 2026, collected by one rule, `data/calc/engine_comparisons.csv` with a link for each, grades A to D. Two pages that are gone are left out.

**How we chose them.** One side is an engine that a firm keeps closed, the other an open one. There is a number, and we could open the page. The gains differ in kind: speed for one user, work of a machine, or time to an answer. Modular's engine counts as private, because its core was closed until October 2026. So does MangoBoost's paid product, although its core is vLLM.

## What the tests say

**The nearest thing to a neutral test ran on 22 and 23 December 2026.** TileRT is a closed engine of the team Tile-AI. InferenceX ran it on a rack of NVIDIA GB300, one day before SGLang on the same kind of rack, with the same model and the same guesser, a small model that proposes the next words. Some of the chips only read the question, the others only write the answer. **On TileRT's side only the writing chips ran TileRT.** The reading chips ran the [free vLLM](https://raw.githubusercontent.com/SemiAnalysisAI/InferenceX/5b04a069bbdee96527a388b86caf3372f106d28b/inferencex-e2e/benchmarks/multi_node/srt-slurm-recipes/dsv41flash/tilert/gb300-fp4/agentx/disagg-dyn-variants.yaml). So this is a test of a closed half.

![Line of TileRT's work divided by SGLang's at equal speed for each user: 0.97 at 230 and 250 tokens a second, 1.02 at 300, 1.16 at 350, 1.64 at 400, 2.40 at 442.](../../assets/charts/eng-tilert.svg)

**Figure 2. At normal speeds level, at high ones up to 2.4 times the work.** Source: InferenceX, 22 and 23 December 2026, DeepSeek V4.1 Flash, 4 bits, recorded coding sessions, both sides at equal speed by the calculator of InferenceX, `data/calc/tilert_vs_open.csv`, grade B. At none of the six speeds did both sides have a run of their own, so the values lie on curves between runs. Both sides had 32 writing chips; the number of reading chips differs, and on TileRT's side they ran vLLM.

**What the picture does not show.** Between 442 and 654 tokens a second SGLang's December build was not tested. Two runs of its older build of November, on four chips without the split, did far less work there. Against vLLM's runs there, of November and December and also without the split, TileRT did 5 to 8 times the work. Below 229 tokens a second TileRT was not tested. There SGLang has four runs of December, each with more work for each chip than any of TileRT. With a single user TileRT wrote 1,724 tokens a second on 28 chips and SGLang 1,370 on 8, so 1.26 times. On 12 chips it was 1.11.

| Test | Private against open | Who ran it | Grade |
|---|---|---|---|
| MLPerf [5.1](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json) and [6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv), MangoBoost's paid product with vLLM inside, against vLLM, on eight AMD chips | 0.97 to 1.05. It says nothing about closed engines | Each side its own, rivals check | A |
| MLPerf 6.1, AMD's own entry, against the best vLLM entry on the same chips. Not one of the 42: whether its engine is closed is not known | 1.03 | The same | A |
| TileRT on the writing chips and vLLM on the reading ones, against SGLang on one rack | 0.97 to 2.40 | Neutral site | B |
| OpenAI's kernels and the best public run, GB300 / MI355X | 1.98 to 6.18 / 1.39 to 1.99 | Neutral site, but no code and no record of the run | B |
| µSmith, engines written by Claude | 1.09 to 16; with the same layout on both sides 1.09 to 5.2 | [The authors](https://arxiv.org/abs/2612.02898), NVIDIA and Toronto | C |
| Friendli against vLLM, October 2026 | 2.1 to 3.1 | The seller | D |

**Tests of services are not tests of engines.** Fireworks has one engine. Its fastest tier is 2nd or 3rd by speed at Artificial Analysis, its standard tier 9th to 19th. How many users share a machine moves the place more than the engine (our reading).

![Bars for how long a lead lasted. About the same result: µSmith 18 days, DeepSeek's private system 65, TileRT on AMD 73. The same feature: Fireworks' 8-bit engine 107, Moonshot's split 177, Orca 340, TileRT's whole step as one program 347 days.](../../assets/charts/eng-leads.svg)

**Figure 3. One lead was gone four weeks before its paper came out.** Blue: an open engine reached about the same result, once with 4 instead of 8 bits. Gray: it got the same feature; whether it was as fast, nobody showed. Source: papers, posts, release dates and InferenceX, 2022 to 2026, `data/calc/engine_leads.csv`, grades A to C. We chose leads for which both ends have a date, so quick catches may be overrepresented.

An open engine alone does 1.46 times the work after 7 to 14 months on the same chip and model. That is the middle of [18 pairs](../../part-3-frameworks/3.15-comparison-guide.md) at InferenceX, all with two older models. They run from 0.35 to 2.06, and three did less. So a lead of 1.5 is worth about a year of the open side's normal progress (our reading).

**Speed is not all.** A [neutral test](../../part-2-techniques/case-studies/10-same-model-different-answers.md) of October 2026 gave the fastest tier of LithosAI 73.3% of the reference for GLM-5.3, which it sells openly with 4 bits. Its normal tier got 98.1%. In [Moonshot's test](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md) of November 2025 vLLM and SGLang got the form of a tool call right in 76% and 73% of cases with Kimi K2 0905, and in 87% and 96% with the newer Kimi K2 Thinking.

## Which one for which job

| Job | Our reading |
|---|---|
| Many users, up to about 300 tokens a second for each | Open. In the neutral pair both are level |
| More than 400 tokens a second for each of many users | Private or specialized. 1.6 to 2.4 times in the neutral pair |
| One user alone at the highest speed | Test it. 1.1 to 1.3 times in the neutral pair, on more chips |
| Very short requests, such as search | Test it. [Perplexity's](https://www.perplexity.ai/hub/blog/fast-embeddings-on-gpus) own engine leads there, and not with long or full loads |
| A model that is a week old | Open |
| Buying tokens | The engine does not matter. Compare the tier, the price and the quality |

**What a private engine costs in 2026.** The authors of µSmith let agents build one engine for one model on one chip.

![Four steps. Agents write the engine, chips test it for 655 to 7,971 hours for each of six models, that takes 4 to 22 days, and the chips cost 40,000 to 64,000 dollars at most, at 5 to 8 dollars an hour.](../../assets/svg/eng-cost.svg)

**Figure 4. Once the work of a team for a year, now perhaps of days.** Source: [µSmith](https://arxiv.org/abs/2612.02898), December 2026, grade C; prices are our assumption, the cost of the agents is not given. No code is public.

This cuts both ways. Labs can stay private with small teams. And the open engines can copy faster. Many "private" engines are changed copies of open ones: MangoBoost's has vLLM inside, and OpenAI's preview used a copy of vLLM.

## What would change this answer

- A public record of a run with OpenAI's kernels.
- TileRT and a released version of SGLang on the same day.
- A seller that enters InferenceX or MLPerf under its own name. Fireworks, Together and Baseten have not, that we found.

## Related pages

- [In-house teams](../4.07-in-house-teams.md) · [Fireworks AI](../deep-dives/fireworks-ai.md) · [Together AI](../deep-dives/together-ai.md)
- [Card 2.16](../../part-2-techniques/cards/2.16-ai-written-inference.md) · [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md)
- [vLLM with Inferact, and SGLang with RadixArk](03-inferact-radixark.md)
- [6.2 What AI-written optimization changes](../../part-6-synthesis/6.2-ai-written-optimization.md)

## Sources

- [A] MLCommons, MLPerf Inference 5.1 and 6.1. <https://github.com/mlcommons/inference_results_v6.1>
- [B] InferenceX, runs with DeepSeek V4.1 Flash, December 2026. <https://inferencex.semianalysis.com/api/v1/benchmarks?model=DeepSeek-V4.1-Flash>
- [C] NVIDIA and University of Toronto (2026-12-01). µSmith. <https://arxiv.org/abs/2612.02898>
- [D] FriendliAI (2023-10-30). The oldest comparison in the list. <https://friendli.ai/blog/comparing-friendli-engine-vllm>
- All 42 links: `data/calc/engine_comparisons.csv`
