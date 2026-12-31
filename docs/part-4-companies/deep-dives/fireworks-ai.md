# 4.3.2 Fireworks AI

**Type:** company deep dive 4.3.2 · **Checked:** 2026-12-31 · **Group:** inference cloud · **Sources:** company posts and documentation, customers' own posts, SEC filings of suppliers, a court file, five outside tests · **Reading time:** 16 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs open AI models for companies on rented chips, and trains them on a customer's own data |
| Founded | September 2022, by seven people from Meta and Google |
| Latest round | Series D, $1.505B at $17.5B after the new money, [closed in July 2026](https://www.orrick.com/News/2026/07/Fireworks-AI-Closes-Over-1-5-Billion-in-Series-D-Funding) (grade D) |
| Revenue | Above $1B a year, run rate, July 2026, by its own word. Nothing newer. See [Revenue](#revenue) |
| Chips | Rented at the end of 2026; plans to own some from January 2027 |
| Verdict | **Temporary advantage.** A fast engine and a rare team. Two break-ins were found within a month, and two well-known customers left |

(Conflict note: Anthropic made the author of this page. Fireworks sells open models as a cheaper choice than Anthropic's Claude, and passes some work on to Claude. Lightspeed, Sequoia, Insight, Menlo, Bessemer and NVIDIA have invested [in both](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), and so have [T. Rowe Price](https://www.anthropic.com/news/series-h), the [Ontario Teachers' Pension Plan](https://www.anthropic.com/news/anthropic-raises-series-f-at-usd183b-post-money-valuation) and [AMD](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm). A false copy of Anthropic's Claude Code plug-in was part of the break-in that Figure 8 tells.)

## Founding story

Lin Qiao led [more than 300 engineers](https://twimlai.com/network/lin-qiao) at Meta who worked on PyTorch, the free toolkit in which most AI models are written. Three co-founders, Dmytro Dzhulgakov, James Reed and Dmytro Ivchenko, are on [its list of maintainers](https://raw.githubusercontent.com/pytorch/pytorch/v2.0.0/docs/source/community/persons_of_interest.rst). Reed is the first author of [torch.fx](https://arxiv.org/abs/2112.08429), the part that turns a model into a graph that tools can change. The company likes the phrase "the team behind PyTorch". They ran and maintained it. None of the seven is an author of [the paper](https://arxiv.org/abs/1912.01703) that introduced it.

The [first plan](https://www.latent.space/p/fireworks), by Qiao's account, was "a PyTorch cloud" for every kind of model. ChatGPT came out two months after the start. Customers asked for language models, and the founders began with those. All seven are still there.

## Timeline

![Timeline from 2022 to December 2026: product steps in blue, three funding rounds in orange, and from October 2026 four red dots for two break-ins and two customers who left.](../../assets/svg/fireworks-timeline.svg)

**Figure 1. Four years up, and one bad autumn.** Source: company posts, its law firm and customers' posts, 2022 to 2026, in `data/milestones.csv`.

![Bar chart of value by round: $552M in July 2024, $4B in October 2025, $17.5B in July 2026.](../../assets/charts/fireworks-value.svg)

**Figure 2. The value rose 32-fold between two summers.** Source: `data/funding.csv`, 2024 to 2026. Talks at about $32B were [reported in December 2026](https://augment.market/pulse/fireworks-tender-175b-talks-32b), after the break-ins (grade E). We found no closing.

## What customers buy

![Four options: serverless by the token, dedicated chips by the second, training by the token or hour, and the Nexus router by the month, each with a price.](../../assets/svg/fireworks-doors.svg)

**Figure 3. The shop has grown from an engine to a router.** Source: Fireworks price page and documentation, December 2026.

Fireworks sorts customers by patience, as airlines do:

![Bar chart of five prices for a million output tokens of one model: $4.80, $1.50, $1.20, $0.60 and $0.30.](../../assets/charts/fireworks-tiers.svg)

**Figure 4. The same answer costs $4.80 now or $0.30 later.** Source: Fireworks documentation, 30 December 2026.

One product is missing, the cheap [batch service](https://docs.fireworks.ai/guides/batch-inference). Fireworks calls it paused. It takes no new jobs, and the documentation sends users to another product.

## Software stack

![Three layers. Private: FireAttention engine, optimizer, AI agents that tune it, router. Open source: PyTorch, FlashAttention-4, its own cookbook. Rented: chips from more than 20 suppliers.](../../assets/svg/fireworks-stack.svg)

**Figure 5. Unlike Baseten, Fireworks wrote its engine itself.** Source: Fireworks posts, 2024 to 2026; IREN filings; CNBC, July 2026.

Its home page sets the engine against "providers wrapping vLLM". We found no statement that its shared service runs on an open engine.

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Writes its own attention kernels, the small programs that do the arithmetic on the chip | [4 times vLLM](https://fireworks.ai/research/fireattention-fp8-llm-quantization) in January 2024. Half of that came from smaller numbers | D |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Reuses text that it has read before | [95% of prompt tokens](https://fireworks.ai/blog/ultra-fast-now-generally-available), December 2026 | D |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Mixes 4, 8 and 16 bits for each model | [A test for changed answers](https://docs.fireworks.ai/models/model-quality.md); the format of each model is not printed | B |
| [2.7 Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Trains the guesser, a small model that drafts the next words, on the customer's text | One customer: [2 times faster](https://fireworks.ai/blog/fireoptimizer-adaptive-speculative-decoding) with 76% right guesses, 1.5 times *slower* with 29% | D |
| [2.16 AI-written software](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents propose, test and ship engine changes | None given | D |

The best-described result is the Ultra-fast mode: about 1,200 tokens a second against 250, for four times the price. In an agent's loop the gain shrank. The time spent waiting for the model fell from 14.8 to 6.0 minutes, 2.5 times. An agent gets many short answers, and the wait before the first word of each became only 1.4 times shorter (company test, grade D).

## The insight behind the company

**One size fits one.** The best mix of number format, chip layout and guesser differs for each customer. Fireworks sells the search for it. The commercial half is newer. A company should own a small model trained on its data, not rent a general one. Qiao says that a startup whose bill for AI outgrows its income can ["scale into bankruptcy"](https://fortune.com/2026/12/09/fireworks-ai-lin-qiao-scale-into-bankruptcy-hacked-twice-notion-cursor/).

## Contributions to open source

The engine is closed. In 2026 its addresses made five commits to vLLM, SGLang, TensorRT-LLM and Dynamo together (`data/calc/company_commits.csv`). Its public work is a cookbook, a test library and, since July 2026, [one kernel](https://github.com/fw-ai/minimax-kernels) for one model. The post thanks Claude Code and Cursor for help.

## Independent performance evidence

![Dot chart of seven Fireworks offers, each with a speed rank and a cost rank. Three fast tiers rank 2nd or 3rd for speed and 19th to 22nd for cost. Standard tiers rank 9th to 19th for speed and 4th to 15th for cost.](../../assets/charts/fireworks-ranks.svg)

**Figure 6. The fast tiers are second or third for speed. Two of the three are the dearest offer of all.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/fireworks), 30 December 2026; ranks are our count, grade B.

Four more outside tests, printed alike on the pages of all five hosts (`data/calc/outside_tests.csv`):

| Test | Fireworks | Our other four hosts, where tested |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference), September 2026: 600 easy questions to ten sellers of GLM-5.3-Flash (B; the site also sells its tests to vendors) | 1.95 seconds for the typical answer, last of ten, and 10.5 for the slowest 1%, sixth; 99.5% right, none failed | 0.33 to 1.83 and 3.2 to 17 seconds; 95.5% to 99.3% right, up to 4% failed |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), December 2025: hard questions, six tests on four models (B) | Own service: 0.4 to 3.5 points behind the best seller. Through a marketplace 1.8 to 5.4 in three tests, and **11, 21 and 72** in three others, mostly because answers never came | 0 to 6.8 points; Modal not in it. Differences below about 4 [mean little](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md), November 2025: orders to tools in the right form, two Kimi models (C; the free engines SGLang and vLLM as downloaded: 73% and 76% on the older model, 96% and 87% on the newer) | 100% and 100% | 72% to 100%; Modal not in it |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md), late 2026, Kimi K3.1 Pro: tools, and 113 coding tasks (C; the maker itself: 97.2% and 75.5%) | 98.6%, and 75.4% | 98.0% to 100%, and 73.5% to 76.4%; DeepInfra not in it |

Moonshot makes these models. It gave [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/) the weights of Kimi K3 early, and [Fireworks](https://fireworks.ai/models/kimi.md), [Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) and [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) call themselves its partners. In its coding test all eleven results lie within about three tasks, so their order means little.

**Reliability.** The [status page](https://status.fireworks.ai/history) shows 189 notices of trouble from October to 30 December 2026, most of them one slow model for about 14 minutes. Rivals post by other rules, so the number cannot be compared (`data/calc/status_pages.csv`).

## Customer case study

**Faros AI, July 2026.** Faros sells tools that measure software teams. For five days it sent its engineers' Claude Code requests to an open model, GLM 5.2, on Fireworks. It [published](https://www.faros.ai/blog/glm-5-2-claude-code-routing-pilot) the sums and the counts, not the tokens, and set its rule in advance: at least 40% cheaper.

![Two charts. Left: 14.6 cents a request on Claude Opus 4.8, 3.2 on GLM 5.2, about 4.7 with fallback requests counted. Right: Opus is 3.6 times dearer for input, 5.7 for output, and 4.6 times as measured.](../../assets/charts/fireworks-faros.svg)

**Figure 7. The gap between the two price lists alone would give such a saving.** Source: Faros AI, 11 August 2026, grade C; `data/prices.csv`.

**Checking the arithmetic.** $225.04 ÷ 7,015 requests is $0.032. $1,572.52 ÷ 10,756 is $0.146. That is 78% less. List prices alone predict 3.6 to 5.7 times. The measured 4.6 lies between. But the two weeks are not the same. Opus was measured three weeks earlier, with other people and tasks, and Faros itself calls the comparison directional.

**The other lesson.** GLM 5.2 cannot read pictures. So 13% of the answers still came from Opus, and 4% of the sessions broke at the seam. Sixteen of 28 people answered a survey, and twelve of them had surely used GLM. Their middle score for quality was 4 out of 7, neither better nor worse than usual. Faros paused the rollout all the same. Eight weeks later Fireworks took GLM 5.2 off its shared service. Its successor costs the same, except for cached text, which costs 86% more.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [GitHub](https://docs.github.com/en/copilot/reference/ai-models/model-hosting), [GitLab](https://runbooks.gitlab.com/ai-gateway/code-suggestions/), [Harvey](https://www.harvey.ai/blog/post-training-update-harvey-tenet), [Vercel](https://vercel.com/blog/v0-composite-model-family) |
| Named in the customer's legal list of suppliers | 85 companies in [one index](https://thirdpartyindex.com/vendors/fireworks), on 30 December 2026, among them GitHub, GitLab, Harvey and Shopify |
| Own words, and gone or in doubt | [Cursor](https://cursor.com/blog/security-incident-update), [Notion](https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor); [Ramp](https://trust.ramp.com) paused a part. Uber [cut Fireworks off from its data](https://www.theregister.com/security/2026/11/17/hackers-smash-n-grab-ai-vendor-take-off-with-license-data-of-uber-drivers/5310464); whether it stays a customer is not known |
| Joint case with numbers | [Juicebox, Genspark, Heidi](https://fireworks.ai/customers) and others |
| Logo on its site only | [Samsung, DoorDash](https://fireworks.ai/) |

**What happened in autumn 2026:**

![Table of seven events: a break-in from August to October, a first bulletin on 9 October, a second break-in from 23 to 30 October, stolen data used against Cursor until 29 October, Notion leaving on 3 November, Cursor saying on 13 November that it has left, and a lawsuit against Uber and Fireworks on 17 November.](../../assets/svg/fireworks-breakins.svg)

**Figure 8. Two well-known customers left within about two weeks.** Source: [Fireworks bulletins](https://fireworks.ai/security/bulletins), Cursor, Notion, The Register and a [court file](https://www.classaction.org/media/uber-complaint.pdf), October and November 2026.

In the second break-in the account and billing data of all customers were taken, and data sets, models or secrets of a small number, by its own [bulletin](https://fireworks.ai/security/bulletins). Uber, a customer, reported that data of 149,346 people had been taken, among them images of driver's licenses. Fireworks calls both incidents contained. It wrote on 9 November that it had found no effect on inference itself so far. Its first bulletin saw no sign of access to models or data sets. The two later ones had to correct that.

Notion cut the connection overnight. Cursor had moved everything by 13 November; the day is not given. It called the move a precaution. The break-in may not be the only reason (our reading): since August Cursor has belonged to SpaceX, and it [wrote](https://thenextweb.com/news/spacex-cursor-acquisition-completed-gpu-fleet) of access to "the largest fleet of GPUs in the world". CNBC wrote in July that [about half](https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html) of Fireworks' revenue had come from Cursor as of 2025 (grade E). Qiao said there that the company was by then much more diversified. Asked in December about lost customers, Qiao [gave no number](https://fortune.com/2026/12/09/fireworks-ai-lin-qiao-scale-into-bankruptcy-hacked-twice-notion-cursor/) and said that some had grown with it since.

## Pricing

Dedicated chips are the dearest of the four sellers that we compared, level with Baseten on the B300. An H100 costs $8.00 an hour, against $6.50 at Baseten, $5.49 at Together and $4.29 at Modal, which bills processor and memory on top. On 1 September 2026 Fireworks [raised its GPU prices](https://www.usagepricing.com/blueprint/activity/fireworks-ai-2026-08-12-gpu-price-increase) by 11% to 30% (grade E). An H100 hour now costs more than it did in June 2024.

Token prices mostly equal the model maker's. For agents one column decides, because nine tenths of their input is cached:

| GLM-5.3, per million tokens | Input | Cached input | Output |
|---|---|---|---|
| Fireworks | $1.40 | $0.26 | $4.40 |
| Baseten | $1.40 | $0.14 | $4.40 |

| DeepSeek V4.1 Flash 1214 (of 14 December), per million tokens | Input | Cached input | Output |
|---|---|---|---|
| Fireworks | $0.15 | $0.003 | $0.60 |
| Baseten | $0.25 | $0.005 | $1.00 |

So it depends on the model. With 90% cached, a million input tokens of GLM-5.3 cost $0.37 at Fireworks and $0.27 at Baseten. Of DeepSeek they cost 1.8 and 3.0 cents (`data/prices.csv`, 30 December 2026).

## Revenue

![Dots by date: about $37M at the end of 2024, above $280M in October 2025, above $1B in July 2026, an estimate of $1.5B in September. A red band marks October and November 2026. No dot follows it.](../../assets/charts/fireworks-revenue.svg)

**Figure 9. The last figure is older than the news of the break-ins.** Source: `data/revenue.csv`, 2024 to 2026.

Every figure is a run rate, that is, a recent month multiplied up. None is audited. The July release says "up 5x" since the last round. From that round's $280M to $1B is 3.6 times; five times fits a [press figure](https://latent.space/wiki/companies/fireworks/) of July 2025. Margin and profit are not disclosed.

## Compute

Fireworks rents from [more than 20 suppliers](https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html). [IREN](https://www.sec.gov/Archives/edgar/data/1878848/000187884825000079/q1fy26resultspressreleas.htm) names it in filings (grade A), without amounts. AMD chips run in 4 of its 27 regions.

**One contract shows how tight the market was.** In October 2026 a supplier in Dallas [announced](https://www.sec.gov/Archives/edgar/data/1690080/000121390026112303/ea030957801ex99-1.htm) 96 servers for 36 months, worth about $94.4M. With eight chips in each server that is $4.68 for a B300 hour, close to Baseten's $4.52. Sixteen days later the deal was off, by mutual agreement. The supplier [wrote](https://ir.forum-markets.com/financials/sec-filings/content/0001213900-26-119911/ea0311819-10q_forum.htm) that the returns were no longer adequate (grade A). It does not name Fireworks there; we match the two papers by sum and dates.

**Next step: owning.** A [job post](https://jobs.ashbyhq.com/fireworks/b04aeb44-a1f4-4851-8637-f84c95f3b744) of 24 December says that from January 2027 "We will own GPUs". Lenders accept chips as security, and Fireworks now prepays about 30% of each contract from its own capital.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Fireworks |
|---|---|---|
| [Baseten](baseten.md) | Cheaper cached text on GLM models; cheaper H100 and B200; hands-on engineers | Its own engine; training and routing in one place |
| [Together AI](together-ai.md) | Cheaper chips; its own research | Faster tiers on several models |
| [DeepInfra](deepinfra.md) | Output tokens up to 75% cheaper, by model | Speed classes; help with training |
| Large clouds | Existing contracts and data | More open models. It is also sold [inside Microsoft Foundry](https://fireworks.ai/blog/fireworks-microsoft-foundry) |

**Leaving is easy.** Fireworks advertises that joining takes a new address and a new key. The same is true of leaving. GitLab already splits its code completions 75 to 25 between Fireworks and Google.

## Advantage test

![Bar chart of nine scores from 0 to 5. Talent and neutrality score 4. Capital, customer relationships and access to chips score 3. The other four score 2.](../../assets/charts/fireworks-advantage.svg)

**Figure 10. Strong people and more than one chip maker, but no lock.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Fast tiers near the front, standard tiers behind |
| Workflow lock-in | 2 | Its main product has a standard interface. Notion left overnight, Cursor within weeks |
| Influence over open source | 2 | Small tools of its own; no main engine |
| Access to chips | 3 | Many suppliers, long contracts, all rented |
| Customer relationships | 3 | Harvey and Vercel describe joint work, GitHub and GitLab name it as a host. One point less, because Cursor and Notion left after the break-ins |
| Proprietary workload data | 2 | Learns from customers' text, stores none by default |
| Talent | 4 | Three maintainers of PyTorch, one of them first author of torch.fx; no founder has left |
| Neutrality | 4 | AMD in production since 2024 |
| Access to capital | 3 | $1.5B closed; rivals raise as much |

**Could a well-funded rival copy this in 12 months?** The engine, largely. Open engines are near, and AI systems write kernels, also at Fireworks. The team and 20 supply contracts would take longer.

**Verdict: temporary.** What Fireworks does well, others do nearly as well. When trust breaks, a customer has somewhere to go.

## Bull case, bear case

**Bull.** Companies swap general closed models for small ones of their own. Fireworks trains, serves and routes them, and earns at each step. GitHub, GitLab and Harvey still name it.

**Bear.** Customers hand over data and models, so trust is part of the product. It broke twice. Token prices fall while Fireworks begins to buy chips on credit at high prices.

**The fact that would settle it:** the next revenue figure, stated without Cursor.

The nearest semiconductor comparison is a foundry that also designs for its customers. Trust with other people's designs is its license to operate. The comparison breaks on time. Moving a chip to a new foundry takes a year or more, and moving a model takes days.

## Related pages

- [Baseten](baseten.md), [Together AI](together-ai.md), [DeepInfra](deepinfra.md)
- [Cursor and Fireworks: when the old file is the guess](../../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md)
- [Same model, different answers](../../part-2-techniques/case-studies/10-same-model-different-answers.md), a test of sellers

## Sources

- [C] Fireworks AI. Security bulletins of October and of 9 and 17 November 2026. <https://fireworks.ai/security/bulletins>
- [C] Cursor (2026-11-13). <https://cursor.com/blog/security-incident-update>
- [C] Notion (November 2026). <https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor>
- [D] Fireworks AI (2026-07-16). Series D. <https://fireworks.ai/news/fireworks-raises-1-5-billion-series-d>
- [D] Orrick (2026-07-23). Closing of the Series D. <https://www.orrick.com/News/2026/07/Fireworks-AI-Closes-Over-1-5-Billion-in-Series-D-Funding>
- [A] Forum Markets, exhibit of October and 10-Q of 13 November 2026. <https://ir.forum-markets.com/financials/sec-filings/content/0001213900-26-119911/ea0311819-10q_forum.htm>
- [C] Faros AI (2026-08-11). <https://www.faros.ai/blog/glm-5-2-claude-code-routing-pilot>
- [B] Artificial Analysis and Openbenchmarks, opened 2026-12-30. <https://artificialanalysis.ai/providers/fireworks>
- [B] Fireworks AI documentation and price tables, opened 2026-12-30. <https://docs.fireworks.ai/serverless/pricing.md>
- [E] CNBC (2026-07-16). <https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html>
- [A] Court file 3:26-cv-13917, Northern District of California (2026-11-17), a complaint and not a finding. <https://www.classaction.org/media/uber-complaint.pdf>
- [E] The Register (2026-11-17). <https://www.theregister.com/security/2026/11/17/hackers-smash-n-grab-ai-vendor-take-off-with-license-data-of-uber-drivers/5310464>
