# 4.3.8 RadixArk (SGLang)

**Type:** company deep dive 4.3.8 · **Checked:** 2026-12-31 · **Group:** engine company · **Sources:** company posts and terms, a long interview with the chief executive, SGLang's list of maintainers and git history, tax data of a charity · **Reading time:** 13 minutes

## Snapshot

| | |
|---|---|
| What it does | Pays about half of the people who steer the free engine SGLang, and builds a paid platform for serving and training models on top of it |
| Founded | Announced in August 2025, Palo Alto (press, grade E) |
| Latest round | Seed, $100M at $400M after the new money, [May 2026](https://www.radixark.com/blog/radixark-launches-100m-seed) (grade D) |
| Revenue | We found no figure |
| Chips | Rented |
| Verdict | **Unproven.** Leads one of the two main engines. No public price, and no customer who says that it pays |

(Conflict note: Anthropic made the author of this page. Spark Capital led one of Anthropic's rounds, and [a partner joined its board](https://www.anthropic.com/news/anthropic-series-c). Spark, [Accel and NVIDIA](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) and [AMD](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) own parts of both companies. And 49% of the changes that came from RadixArk's addresses to SGLang since July 2026 name Claude as co-author, most often Claude Opus 5.5 or 5.)

This page is about the company. The engine has [its own page](../../part-3-frameworks/deep-dives/3.02-sglang.md) and [its own history](../../part-3-frameworks/case-studies/02-sglang-history.md).

## Founding story

Ying Sheng wrote the first line of SGLang in October 2023, with other students and researchers. At night and on weekends they kept it alive. By 2025 it ran on very large fleets, and spare time was no longer enough. Sheng told the story in a [long interview](https://eu.36kr.com/zh/p/3926152549029761): the project could only grow up if it became somebody's full-time job. From October 2024 Sheng led inference at xAI, together with a colleague, and left after ten months to start the company.

The co-founder, Banghua Zhu, had started Nexusflow, which NVIDIA bought in 2025. One name is missing here, too. Lianmin Zheng, first author of the [SGLang paper](../../part-2-techniques/breakthroughs/07-radixattention.md) and still a leader of the project, [works at Meta](https://lmzheng.net/).

## Timeline

![Timeline from October 2023 to December 2026: SGLang's first commit and launch, the charity LMSYS, the company's seed round in May 2026, a rival engine one day later, the consortium and a first model of its own.](../../assets/svg/radixark-timeline.svg)

**Figure 1. The company is younger than the engine by almost two years.** Source: `data/milestones.csv` and `data/funding.csv`, 2023 to 2026.

## What customers buy

![Three offers: a managed platform, help for owners of chips, and training of models. None has a public price.](../../assets/svg/radixark-doors.svg)

**Figure 2. Sixteen months after the start there is no price list.** Source: [RadixArk's home page](https://www.radixark.com/) and [terms](https://www.radixark.com/tos), December 2026.

One of its three open jobs asks for somebody to build billing, limits and the control layer. Our reading: the paid platform is still under construction.

## Software stack

![Three layers. Private: training software and a sandbox service. Open source: SGLang, Miles, guessers. Rented: DigitalOcean with AMD chips, ScitiX with NVIDIA chips.](../../assets/svg/radixark-stack.svg)

**Figure 3. RadixArk keeps its training software to itself, not its engine.** Source: RadixArk, DigitalOcean and ScitiX, 2026.

## Technical approach

The new work is about training, not serving. When a model learns from trial and error, it spends most of the time answering, so a fast engine helps there as well. Its open tool for this is [Miles](https://github.com/radixark/miles).

![Three pairs of bars, open against private training software: 16% against 37% of the chip's peak, 8,300 against 16,800 tokens a second, 100 against 49 in GPU time for the whole loop.](../../assets/charts/radixark-training.svg)

**Figure 4. Its own numbers say that the private training software halves the bill.** Source: [RadixArk](https://www.radixark.com/blog/daisyrose-27b), November 2026, grade D.

**Checking the arithmetic.** 16 ÷ 37 is 0.43, so the same work takes 57% less GPU time, as stated. That is the learning step, which ran on 16 of the 144 chips. For the whole loop, 8,300 ÷ 16,800 gives 51% less. 144 chips for 18 days are 62,208 GPU-hours; the post says 63,000. The runs were "comparable", not identical. The trained model solved 12% of a hard test, against 5.6% before.

| Technique | What it says it does | Evidence | Grade |
|---|---|---|---|
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | SGLang's founding idea, open to all | [Page 3.2](../../part-3-frameworks/deep-dives/3.02-sglang.md) has tests of the engine | B |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md), [2.7 Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Publishes 4-bit models and guessers, small models that write a draft for the large one to check | [37 models](https://huggingface.co/RadixArk) on Hugging Face; the most popular was downloaded about 500,000 times in a month | A |

## The insight behind the company

**Keep the engine free, and earn elsewhere.** Asked about rivals, the chief executive said that the company keeps no private copy of SGLang, and that its lifeline does not lie there. (The interview is in Chinese.) Inference is only a starting point. What the end point is, the chief executive would not say.

![Table of five questions. Inferact does not say how its installed engine differs from the free one, has a price list and 16 of 62 seats. RadixArk says that it has no private engine, has no price list and 9 of the 18 people who drive merges; it keeps its training software private.](../../assets/svg/radixark-opposite.svg)

**Figure 5. The makers of vLLM and of SGLang bet on different things.** Source: contracts, price pages and an interview, August to December 2026.

## Contributions to open source

![Diagram. The charity LMSYS owns SGLang. Of its eight officers two or three work at RadixArk and one at Meta. RadixArk raised $100 million; the charity had an income of $0.9 million in 2025.](../../assets/svg/radixark-owner.svg)

**Figure 6. SGLang does not belong to RadixArk.** Source: [LMSYS](https://www.lmsys.org/about), tax data for 2025 and the [consortium post](https://www.lmsys.org/blog/2026-11-12-sglang-consortium), November 2026.

![Bar chart of the 18 people who drive merges in SGLang: RadixArk 9, Meta 4, others 5.](../../assets/charts/radixark-seats.svg)

**Figure 7. Nine of the 18, and half of a double key.** Source: SGLang's [list of maintainers](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/.github/MAINTAINER.md), December 2026; `data/calc/maintainers_by_employer.csv`. These 18 may accept changes and skip the checks. Others with write access may accept them after the checks; how many is not public. The file names no votes. New people are chosen through two persons, one at Meta and the head of RadixArk.

**It has happened before.** LMSYS began in 2023 as a group from several universities. Its other famous project, Chatbot Arena, left to become a company. In January 2026 that company was [worth $1.7 billion](https://siliconangle.com/2026/01/06/ai-evaluation-startup-lmarena-raises-150m-1-7b-valuation/) (grade E). LMSYS calls such a project "graduated". SGLang has stayed with the charity, and the company grew beside it.

**How much of the code does it write?** The answer depends on the rule. From July to December 2026, 2% of SGLang's changes had an address of RadixArk as author, 275 of 11,923, those of robots included. Count every change by a person who has ever used such an address, and it is 24%. Add people whose job is known only from posts, and it is 34%. Four of these people alone wrote 22%.

vLLM's rules say that seats belong to people and not to companies. SGLang has no such text. Since November 2026 a consortium of nine companies, RadixArk among them, gives advice, with two meetings a year on the plan. By its own words the maintainers ["keep responsibility"](https://www.lmsys.org/blog/2026-11-12-sglang-consortium) for technical decisions.

## Independent performance evidence

We found no outside speed test of its service, because there is no public service to test. Moonshot, which checks everybody who serves its Kimi models, names RadixArk as the [reference for SGLang](https://github.com/MoonshotAI/Kimi-Vendor-Verifier) on Kimi K3. Its answers match the maker's (grade C). For the newer Kimi K3.1 Pro it is not on the list.

The one speed figure comes from a supplier. DigitalOcean prints [more than 3,500 tokens a second](https://www.digitalocean.com/customers/radixark) for each AMD chip with DeepSeek V4. The figure is from the public benchmark [InferenceX](https://inferencex.semianalysis.com/api/v1/benchmarks/history?model=DeepSeek-V4-Pro&isl=8192&osl=1024), June 2026, and counts text read and written together. On 11 June each chip read about 3,200 tokens a second and wrote about 400. Each user got 4 a second, slower than most people read, and waited 48 seconds for the first word. It measures SGLang on an AMD chip, not RadixArk's service (grade C).

## Customer case study

**Periodic Labs, August 2026.** The laboratory trains very large models for science on "thousands of GPUs" with Miles. RadixArk [writes](https://www.radixark.com/blog/announcing-miles-v0-1), in its own post, that the model's practice runs became 3 times faster, the copying of weights 10 times and their conversion 30 times. Periodic Labs itself gives praise and no number (grade D).

**Checking the arithmetic.** It cannot be done. The baseline, the chips, the model and the cost are missing. Three factors for three steps are no factor for the whole.

**The other lesson.** The person quoted for Periodic Labs also has the right to merge code into SGLang. And a co-founder of Periodic Labs is an [investor in RadixArk](https://theaiinsider.tech/2026/05/06/radixark-launches-with-100m-in-seed-funding-led-by-accel-to-grow-sglang-and-democratize-frontier-ai-infrastructure/). This is a story among friends about a free tool. It is the best case that we found, and it shows how early the company is.

## Customers

| Evidence level | Who |
|---|---|
| Says that it pays | Nobody that we found. The chief executive [says](https://eu.36kr.com/zh/p/3926152549029761) that AI companies which train or serve their own models are customers, without a name (grade C) |
| Quoted by name on its site | Cognition, Reflection AI, AWS Kiro, Modal, Nebius, Cerebras, Periodic Labs, Palo Alto Networks |
| Named by RadixArk as users of the free engine | Google, Microsoft, NVIDIA, AMD, LinkedIn and others |

Each quote praises SGLang, Miles or work done together. None mentions the paid platform. xAI, once the best-known user of SGLang, is reported to have [left it](../../part-3-frameworks/deep-dives/3.02-sglang.md) in November 2026 (grade E).

## Pricing

Not published. In January 2026 TechCrunch wrote, on the word of one unnamed person, that it had begun to charge for hosting (grade E).

Elsewhere support for an engine has a known price. NVIDIA asks [$4,500 a year](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md) for each chip, which is about $0.51 an hour if the chip never rests.

## Revenue

We found no figure. One database prints an estimate that it derives from similar companies. We do not use it.

## Compute

RadixArk rents. DigitalOcean [names it](https://www.digitalocean.com/customers/radixark) as a customer for AMD chips. The cloud ScitiX says that RadixArk ["runs its heaviest scenarios"](https://en.prnasia.com/releases/global/scitix-introduces-production-ready-inference-platform-bringing-enterprise-grade-control-to-multi-model-ai-deployments-544200.shtml) there, on NVIDIA chips. The size is not stated.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose RadixArk |
|---|---|---|
| The free engine and Miles | No price, no contract | The people who write them |
| [Inferact](inferact.md) | A price list and a service that runs today | Training and serving from one hand |
| NVIDIA | Support for a published fee, for both main engines | Not tied to one chip maker |
| Fireworks, Thinking Machines Lab | Training that can be bought now | Open tools without lock-in |

**A rival that its own shareholders helped to build.** One day after RadixArk's launch a rival engine appeared, [TokenSpeed](https://lightseek.org/blog/lightseek-tokenspeed). It calls itself neutral, because a charity owns it. Six of its twelve named creators work at NVIDIA and AMD, two shareholders of RadixArk. One of the twelve, Yineng Zhang, now at Together AI, had written more of SGLang than anybody except Zheng until August 2025. That TokenSpeed answers RadixArk is our reading.

**Security came late.** SGLang had [no policy](../../part-3-frameworks/deep-dives/3.02-sglang.md) for reporting weaknesses until 15 December 2026. RadixArk was still looking for its first security engineer two weeks later.

## Advantage test

![Bar chart of nine scores from 0 to 5. Talent and influence over open source score 4. Neutrality scores 3. Capital, customers and access to chips score 2. Data, lock-in and speed score 1.](../../assets/charts/radixark-advantage.svg)

**Figure 8. Everything strong is in the project, nothing yet in the business.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | No service that outsiders can test. Good results of the free engine are open to every rival |
| Workflow lock-in | 1 | Free tools; what the paid platform adds is not described in public |
| Influence over open source | 4 | Half of the people who drive merges in SGLang |
| Access to chips | 2 | Rents from two clouds that say so |
| Customer relationships | 2 | Praise by name, no payer; its one case has only its own numbers |
| Proprietary workload data | 1 | Little traffic of its own |
| Talent | 4 | Four of the most active authors of SGLang |
| Neutrality | 3 | The free engine runs on chips of five makers. On which chips its paid platform runs is not public |
| Access to capital | 2 | One round of $100M |

**Could a well-funded rival copy this in 12 months?** Not the position in SGLang. The paid part, probably: large labs write training software of their own.

**Verdict: unproven.** The company leads one of the two main open engines. It has not shown in public how it means to live from it.

## Bull case, bear case

**Bull.** Companies begin to train open models on their own work. RadixArk holds the whole chain for that and does not have to win the price war for tokens.

**Bear.** Most of its users pay nothing. Its engine belongs to a small charity. Two of its eight officers founded RadixArk. A third very likely works there, by an address in the code history. One works at Meta; for the other four we found no employer. Its investors sell the chips between which it should be neutral: NVIDIA, AMD and MediaTek, and the heads of Intel and Broadcom.

**The fact that would settle it:** a public price list, or a named customer who pays for the platform.

The nearest semiconductor comparison is a design house that gives away its best-known block to win contracts for whole chips. It breaks on proof. A design house can point to finished chips. RadixArk has one trained model to show so far.

## Related pages

- [SGLang](../../part-3-frameworks/deep-dives/3.02-sglang.md) and [its history](../../part-3-frameworks/case-studies/02-sglang-history.md)
- [RadixAttention](../../part-2-techniques/breakthroughs/07-radixattention.md), the idea in its name
- [Inferact](inferact.md), the same question for vLLM

## Sources

- [D] RadixArk (2026-05-05). Launch. <https://www.radixark.com/blog/radixark-launches-100m-seed>
- [C] Ying Sheng, interview (2026-08-05), in Chinese. <https://eu.36kr.com/zh/p/3926152549029761>
- [D] RadixArk (2026-11-18). DaisyRose-27B. <https://www.radixark.com/blog/daisyrose-27b>
- [D] RadixArk (2026-08-21). Miles 0.1. <https://www.radixark.com/blog/announcing-miles-v0-1>
- [A] SGLang, list of maintainers and git history, 2026-12-30. <https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/.github/MAINTAINER.md>
- [B] LMSYS (2026-11-12). SGLang Consortium. <https://www.lmsys.org/blog/2026-11-12-sglang-consortium>
- [A] LMSYS Corp., tax data for 2025. <https://projects.propublica.org/nonprofits/organizations/994817542>
- [E] TechCrunch (2026-01-21), copy. <https://finance.yahoo.com/news/sources-project-sglang-spins-radixark-232414161.html>
