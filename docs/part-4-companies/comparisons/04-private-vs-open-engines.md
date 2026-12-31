# Private engines against open-source engines

**Type:** comparison 4.5.4 · **Checked:** 2026-12-31 · **Question:** sellers say that their own engine beats the free ones. By how much, for how long, and who measured it? · **Reading time:** 8 minutes

## The short version

- **The private side wins nearly every published test, because it nearly always runs the test.** Of 40 comparisons since 2023 the seller or maker ran 31 alone. Five more set such a run beside public ones.
- **By how much:** on the same chips the middle of the highest claims was 4 times in 2023 and 2024, and 1.9 times since.
- **Under a judge the gap is small.** Two audited rounds: level within 3%. The one neutral pair on a rack: 1% to 16% at normal speeds, up to 2.3 times at the highest speed for one user.
- **For how long:** 18 days to one year, where we can date both ends.
- **Most comparisons cannot be checked.** Only 11 of 40 name the version of the open engine.

*Private* means: outsiders cannot run the engine from public code. *Open* means vLLM, SGLang or TensorRT-LLM.

(Conflict note: Anthropic made the author of this page. Anthropic runs a private engine and has published no comparison. One study below let Claude Code with Claude Opus 5.5 write all its engines.)

## Side by side

| | Private engine | Open engine |
|---|---|---|
| Who has one | Fireworks, Together, FriendliAI, OpenAI, Google, Anthropic, Amazon and others | Everybody |
| Speed for one user | Often ahead for months | Catches up |
| Work of a full machine | Little or nothing ahead in audited tests | Level |
| A new model | When the owner's team is ready | Often on the first day ([case 3.19.5](../../part-3-frameworks/case-studies/05-day-zero-support.md)) |
| Upkeep | The owner pays for everything | Shared with rivals and chip makers |
| Can outsiders check it? | No | Yes |

![Forty comparisons as lines from the lowest to the highest claimed gain, 2023 to 2026, on a scale where each step multiplies. Orange: run by the seller or maker. Gray: seller's run beside public ones. Blue: audited contest. Green: neutral site. The audited ones lie at 1.](../../assets/charts/eng-forty.svg)

**Figure 1. Only four of forty comparisons had a judge, and the audited ones ended level.** Source: 40 published comparisons, October 2023 to December 2026, collected by one rule, `data/calc/engine_comparisons.csv` with a link for each, grades A to D. Two pages that are gone are left out.

**How we chose them.** One side is an engine that a firm keeps closed, the other an open one. There is a number, and we could open the page. The gains are of different kinds: speed for one user, work of a machine, or time to an answer. Modular's engine counts as private, because its core was closed until October 2026.

## What the tests say

**The nearest thing to a neutral test is little more than a week old.** TileRT is a closed engine of the team Tile-AI. In December 2026 InferenceX ran it on a rack of NVIDIA GB300, one day before SGLang on the same kind of rack, with the same model and the same guesser.

![Line of TileRT's work divided by SGLang's at equal speed for each user: 1.01 at 230 tokens a second, 1.04 at 250, 1.12 at 300, 1.16 at 350, 1.71 at 400, 2.34 at 442.](../../assets/charts/eng-tilert.svg)

**Figure 2. For many users nothing, for the fastest user twice the work.** Source: InferenceX, 22 and 23 December 2026, DeepSeek V4.1 Flash, 4 bits, recorded coding sessions, 32 writing chips on each side, our reading of both curves at equal speed, `data/calc/tilert_vs_open.csv`, grade B. The number of reading chips differs.

| Test | Private against open | Who ran it | Grade |
|---|---|---|---|
| MLPerf 5.1 and 6.1, MangoBoost's paid engine and vLLM on eight AMD chips | 0.97 to 1.05 | Each side its own, rivals check | A |
| TileRT and SGLang on one rack | 1.01 to 2.34 | Neutral site | B |
| OpenAI's machine-written kernels and the best public run | 1.39 to 6.18 | Neutral site, but no code and no record of the run | B |
| µSmith, engines written by Claude | 1.09 to 16; with the same layout on both sides 1.09 to 3.4 | [The authors](https://arxiv.org/abs/2612.02898), NVIDIA and Toronto | C |
| Friendli against vLLM, October 2026 | 2.1 to 3.1 | The seller | D |

**Tests of services are not tests of engines.** Fireworks has one engine. Its fastest tier is 2nd or 3rd by speed at Artificial Analysis, its standard tier 9th to 19th. How many users share a machine moves the place more than the engine (our reading).

![Bars for how long a lead lasted. µSmith 18 days, DeepSeek's private system 65, TileRT on AMD 73, Fireworks' 8-bit engine 107, Moonshot's split 177, Orca 340, TileRT's whole step as one program 347 days.](../../assets/charts/eng-leads.svg)

**Figure 3. One lead was gone four weeks before its paper came out.** Source: papers, posts, release dates and InferenceX, 2022 to 2026, `data/calc/engine_leads.csv`, grades A to C. We chose leads for which both ends have a date, so quick catches may be overrepresented.

An open engine alone does 1.46 times more work after 7 to 14 months on the same chip and model (middle of 18 pairs, InferenceX). So a lead of 1.5 is worth about a year of the open side's normal progress (our reading).

**Speed is not all.** LithosAI promises "full model quality". A [neutral test](../../part-2-techniques/case-studies/10-same-model-different-answers.md) gave its fastest tier 73.3% of the reference in October 2026. The open side has its own faults. In Moonshot's test of November 2025 the free engines got the form of a tool call right in only 73% and 76% of cases.

## Which one for which job

| Job | Our reading |
|---|---|
| Many users, up to about 350 tokens a second for each | Open. The neutral gap is 1% to 16% |
| One user at the highest speed | Private or specialized. 1.7 to 2.3 times in the neutral pair |
| Very short requests, such as search | Test it. [Perplexity's](https://www.perplexity.ai/hub/blog/fast-embeddings-on-gpus) own engine leads there, and not with long or full loads |
| A model that is a week old | Open |
| Buying tokens | The engine does not matter. Compare the tier, the price and the quality |

**What a private engine costs in 2026.** The authors of µSmith let agents build one engine for one model on one chip.

![Four steps. Agents write the engine, chips test it for 655 to 7,971 hours for each of six models, that takes 4 to 22 days, and the chips cost 40,000 to 64,000 dollars at most, at 5 to 8 dollars an hour.](../../assets/svg/eng-cost.svg)

**Figure 4. Once the work of a team for a year, now perhaps of days.** Source: [µSmith](https://arxiv.org/abs/2612.02898), December 2026, grade C; prices are our assumption, the cost of the agents is not given. No code is public.

This cuts both ways. Labs can stay private with small teams. And the open engines can copy faster. Many "private" engines are changed copies of open ones: MangoBoost's names a vLLM build inside, and OpenAI's preview used a copy of vLLM.

## What would change this answer

- A public record of a run with OpenAI's kernels.
- TileRT and a released version of SGLang on the same day.
- A seller that enters InferenceX or MLPerf under its own name. Fireworks, Together and Baseten have not, that we found.

## Related pages

- [In-house teams](../4.07-in-house-teams.md) · [Fireworks AI](../deep-dives/fireworks-ai.md) · [Together AI](../deep-dives/together-ai.md)
- [Inference software written by AI](../../part-2-techniques/cards/2.16-ai-written-inference.md) · [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md)
- [vLLM with Inferact, and SGLang with RadixArk](03-inferact-radixark.md)

## Sources

- [A] MLCommons, MLPerf Inference 5.1 and 6.1. <https://github.com/mlcommons/inference_results_v6.1>
- [B] InferenceX, runs with DeepSeek V4.1 Flash, December 2026. <https://inferencex.semianalysis.com/api/v1/benchmarks?model=DeepSeek-V4.1-Flash>
- [C] NVIDIA and University of Toronto (2026-12-01). µSmith. <https://arxiv.org/abs/2612.02898>
- [D] FriendliAI (2023-10-30). The oldest comparison in the list. <https://friendli.ai/blog/comparing-friendli-engine-vllm>
- All forty links: `data/calc/engine_comparisons.csv`
