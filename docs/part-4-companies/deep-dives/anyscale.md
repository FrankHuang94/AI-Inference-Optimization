# 4.3.12 Anyscale

**Type:** company deep dive 4.3.12 · **Checked:** 2026-12-31 · **Group:** software that spreads AI work over many machines · **Sources:** Ray's code and rules at a fixed state, price lists, a prospectus, company posts, one outside study, press on the failed sale · **Reading time:** 14 minutes

## Snapshot

| | |
|---|---|
| What it does | Sells a managed version of Ray, the free program that spreads AI work over many machines. Since December 2026 it sells tokens again, on machines of Nscale by that firm's word. It has announced that it will rent out chips |
| Founded | 2019, San Francisco, by the makers of Ray at Berkeley |
| Latest round | 2022, at $1.38 billion (press, grade E). A [sale to Nscale](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement) failed in December 2026 |
| Revenue | Never given as an amount. 70% more in one quarter of 2026 than in the quarter before, as [TechCrunch](https://techcrunch.com/2026/07/30/nscale-buys-anyscale-as-it-seeks-to-own-more-of-the-ai-compute-stack/) reports the firm's words (grade E) |
| Chips | The customer's, or machines in its accounts at the large clouds. Its first own rentals were signed in December 2026, size not public |
| Verdict | **Temporary advantage.** A copyable product around a program that it leads. Ray is used widely. How many pay is not public |

(Conflict note: Anthropic made the author of this page. Addition has invested in Anyscale and in [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation). Nscale is a supplier of Anthropic. Anyscale's staff write much of Ray with Claude, and the case below is about replacing Claude. Claude models were the judges in it.)

## Founding story

Robert Nishihara and Philipp Moritz were doctoral students at Berkeley. They wanted to study machine learning. Instead they spent ["most of our time building infrastructure"](https://www.anyscale.com/blog/ray-by-anyscale-joins-pytorch-foundation). The first code is of 7 February 2016. It was called "orchestra", for one week in June "halo", and since then Ray.

The [paper](https://arxiv.org/abs/1712.05889) came in 2017, the company in 2019. Ion Stoica, a founder of Databricks, and Michael I. Jordan joined them. In 2019 Simon Mo wrote Ray's first code for serving models. He later led vLLM and founded [Inferact](inferact.md).

## Timeline

![Timeline from February 2016 to December 2026: first commit, paper, company, 1 billion dollar value, a token service opened and closed, a new chief executive, Ray given to a foundation, a hole in Ray on the American list, the sale to Nscale signed and ended, tokens again, a seat for Google.](../../assets/svg/anyscale-timeline.svg)

**Figure 1. Twice a seller of tokens, once nearly sold.** Source: `data/milestones.csv`, `data/funding.csv` and `data/deals.csv`, 2016 to 2026.

**The failed sale.** Nscale, a British builder of data centers, signed on 28 July 2026. Bloomberg gave $1.65 billion in shares as the price (grade E). The purchase hung on [Nscale's stock-market listing](https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm). That slipped to 2027. On 9 December both sides ended it, 134 days after signing. Bloomberg [writes](https://news.bgov.com/mergers-and-acquisitions/nscale-axes-1-65-billion-anyscale-deal-in-deepening-cash-crunch) that Nscale dropped the purchase to ease a cash crunch (grade E). Nscale speaks of a [mutual decision](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement). Anyscale writes: ["We've decided to walk away"](https://www.anyscale.com/blog/building-a-multi-cloud-full-stack-ai-platform).

## What customers buy

![Three offers: the platform in the customer's own cloud for a quarter of the machine's list price, the platform with machines for one and a quarter times the list price, and tokens of two DeepSeek models.](../../assets/svg/anyscale-doors.svg)

**Figure 2. The fee follows the price of the machine, not the work.** Source: [price list](https://www.anyscale.com/pricing-detail) and AWS price feed, December 2026, our division, `data/calc/anyscale_fee.csv`. Of 618 machine types 551 lie within one percent of a quarter, among them all 40 with GPUs. The list counts in credits; we took $0.185 for one from the [main price page](https://www.anyscale.com/pricing).

A customer with 40% off at AWS pays the fee on the full price. So 25% becomes 42% of the real bill, unless the contract says otherwise (our arithmetic). For the same machine with one H100 in the customer's own cloud the fee is $1.72 an hour at Anyscale, $0.44 at Northflank and $2.61 at Beam (`data/calc/byoc_fees.csv`).

## Software stack

![Four layers. Own and closed: Anyscale Runtime, control, tools for teams. Own and open: Ray and Ray Serve. Open, by others: vLLM and SGLang, HAProxy, and the index of NVIDIA's Dynamo. Suppliers: the customer's cloud, AWS, Google and Microsoft, and first rentals of its own.](../../assets/svg/anyscale-stack.svg)

**Figure 3. A closed version of its own free program, on engines of others.** Source: Anyscale [documentation](https://docs.anyscale.com/runtime) and Ray at commit de9edcc, December 2026.

**Ray is no engine.** vLLM computes the answers. Ray Serve starts copies of vLLM, places them on machines, sends them the requests and changes their number. So it does the same work as [llm-d](../../part-3-frameworks/deep-dives/3.05-llm-d.md) and [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md). The difference: Ray also runs the data and the training, in one Python program.

## Technical approach

| Technique | What it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.11 Scheduling](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Passes requests on to the copies | With random texts and a tiny model [4.4 and 24.8 times](https://www.anyscale.com/blog/high-performance-distributed-inference-ray-serve-llm-vllm-google-kubernetes-gke) the work of its own older version. A remedy that the older one had was switched off on both sides. Level with vLLM's free router: 355 against 389 thousandths of a second to the first word. Number format missing | D |
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Separate chips for reading and writing | [1.3 to 2.3 times](https://www.anyscale.com/blog/ray-vllm-prefill-decode-disaggregation-amd-mi325x-67-percent-savings) more requests on equal chips, AMD MI325X. If only the first word counts, it loses. Number format missing | D |
| [2.5 Moving the cache](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | Stores what was read in the server's memory | [3.8 times](https://www.anyscale.com/blog/run-coding-agents-on-your-own-gpus) more requests with 58 real prompts from Claude sessions, one machine, one copy of the model. Engine version missing | D |

**Its best lesson is a mistake.** In a test of December 2026 its new router first threw away every message about stored text, because two settings did not match. Still "every routing decision" was reported as cache-aware. Only a measurement showed it. After the repair 26% more requests fitted.

## The insight behind the company

One program should prepare the data, train the model and serve it. The first paper asked for this in 2017. The business half came later.

In December 2026 a new sentence came. Customers want software **and** chips from one seller. Before, the firm had been proud that customers brought their own.

## Contributions to open source

![Bars for the share of Ray that Anyscale holds: 5 of 7 seats on the steering committee, all 3 lead maintainers, 43% of the changes in the second half of 2026 by address and 59% by person.](../../assets/charts/anyscale-control.svg)

**Figure 4. Ray belongs to a foundation. Its makers still steer it.** Source: Ray's [rules and history](https://github.com/ray-project/ray/blob/de9edcc0d6f3c7c83b96275e75bf95c51c827bfb/doc/source/ray-governance/index.md), July to December 2026, 2,238 changes, our count, grade A.

The name went to the PyTorch Foundation in October 2025. More than 67% of the committee can change its members, and Anyscale's people hold 71%. On 28 December 2026 Google got the first seat of another company.

**The paid lead flows into the free version.** One switch, [advertised](https://docs.anyscale.com/runtime/serve) for the paid version with "up to 54%" more requests, already lies in the free code. It is off, and anybody can turn it on.

In the second half of 2026 45% of the changes to Ray name an AI tool, nearly always Claude. In December it was 57% (`data/calc/anyscale_ai_share.csv`). Anyscale itself [speaks of 90%](https://www.anyscale.com/blog/migrating-claude-code-traffic) with Claude or Codex. Not every change names its helper.

## Independent performance evidence

**Of the paid platform we found none.** Its tokens on OpenRouter are measured by outsiders:

| Test, the same as for its rivals | DeepSeek V4.1 Flash at Anyscale | Grade |
|---|---|---|
| [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214), half an hour on 31 December 2026, our count | 31st of 71 by price after a discount of 50%, 28th by speed, 30th by the wait for the first word | B, the price A |
| Broken orders to tools, [.txt](https://providers.dottxt.ai/providers/anyscale.json), 24 to 31 December 2026 | 23rd of 56 and 18th of 41, two versions of the model | B |
| Artificial Analysis, Openbenchmarks, Epoch AI, InferenceX, MLPerf | We found no result | |

The free Ray has been tested, too. One outside [study](https://arxiv.org/abs/2609.10812) by the University of Chicago and Argonne ran it on Intel chips.

![Bars from an outside test of free Ray: the time until all copies serve grows from 154 seconds with 64 machines to 456 with 128 and 1,767 with 256. With 512 machines the start failed.](../../assets/charts/anyscale-scale.svg)

**Figure 5. It grows well and starts slowly.** Source: ExaServe, September 2026, changed Ray 2.53.0, Llama 3 8B, 12 copies on each machine, grade C.

With answers sent in one piece 256 machines answered 27,100 requests a second. That grew almost in step with their number. With answers sent word by word, as in a chat, every common front door gave way. HAProxy, which Ray has offered since version 2.55, stopped at about 4,700 requests a second. Ray's own door finished 3%.

## Customer case study

**We found no customer case that can be recalculated. So we take Anyscale's own use.** Its staff used Claude Opus 5.5 to write code. In 2026 it moved a large part of that work to the open model GLM-5.3 on its own platform and [published the sums](https://www.anyscale.com/blog/migrating-claude-code-traffic) (grade C). Many of its engineers still use Opus as the main agent.

- The sum assumes that agents read 142 tokens for each one they write, and that 95% comes from the cache. Public traces show 117 to 269.
- Claude Opus 5.5 then costs $0.58 for a million tokens, GLM-5.3 at its maker's list price $0.35.
- One B200 chip writes 64.3 tokens a second. At $5.50 an hour and always busy, that is **$0.17**, or 3.5 times less than Opus (the post says 3.4).

All three sums are right (`scripts/calc/anyscale_case.py`). The post names one catch: people keep such machines busy for perhaps 15% to 30% of the week, and below 29% Opus is cheaper.

![Bars of dollars for a million tokens. Bought: Claude Opus 5.5 0.58, GLM-5.3 at the list price of its maker 0.35, at DeepInfra 0.16, at Modular on OpenRouter 0.14. Own chips that never rest: at 5.50 dollars an hour 0.17, with Anyscale's listed fee 0.27, at Anyscale's hourly list price 0.54.](../../assets/charts/anyscale-case.svg)

**Figure 6. Cheap sellers of the same model ask no more than the bare chips would cost.** Source: Anyscale, December 2026; prices of DeepInfra and OpenRouter, December 2026; our arithmetic. Own chips are counted as always busy.

**What the post does not name.** The maker's list price is not the market price. DeepInfra and Modular sell the same model for $0.14 to $0.16 by the same sum, if as much comes from their caches. That is no more than own chips cost when they never rest. And $5.50 is a price for a year reserved. With Anyscale's listed fee on top it is $0.27, and at its list price by the hour, $17.80, it is $0.54.

**Quality fell, too.** Three Claude models as judges gave 6.3 of 10 against 8.5 on 50 real tasks. Anyscale warns that they "may favor Opus". An outside index that the post quotes also puts Opus ahead, 59 against 32.

**An older case** has no date. Handshake, a job site, [paid $2.00](https://www.anyscale.com/resources/case-study/how-handshake-saves-50-on-llm-gpu-costs-with-anyscale) for 35 million tokens an hour with a small tuned model, Llama 2 7B. That is $0.057 a million (grade D). The kind of chip and the waiting times are missing.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Notion](https://www.notion.com/blog/two-years-of-vector-search-at-notion): "we don't have a dedicated ML infra team". It expects the cost of one step to fall by more than 90% |
| Joint case with numbers | Handshake, Attentive, Geotab, Coinbase, Canva, Runway |
| Named only | BMW, TripAdvisor, Physical Intelligence |
| Large users of the free Ray | Amazon's data team, Samsara, Uber, Tencent. Whether they pay is not public |

## Pricing

Tokens came back on 15 December 2026, after more than two years. Its volume on OpenRouter is small, 41st of the 100 sellers with any traffic in the week to 29 December (`data/calc/openrouter_sellers.csv`; its own days in `anyscale_openrouter_daily.csv`). The first service had started in September 2023 at $1 for a million tokens. It closed in August 2024 `[VERIFY]`: a [note of June 2024](https://www.anyscale.com/press/anyscale-launches-new-service-anyscale-endpoints-10x-more-cost-effective-for-most-popular-open-source-llms) folds it into the platform, and the day, 1 August, we saw in search results only. We found no published reason. An analyst had written in December 2023 that all such offers lost money (grade E, [page 4.0](../4.00-history.md)). Anyscale itself did not name the price.

## Revenue

No amount, ever. A sober mark comes from a fund. Fundrise bought shares at $4.88 in 2023. It still [carried them at that price](https://www.sec.gov/Archives/edgar/data/1867090/000186709026000135/primary_doc.xml) in November 2026, also after the offer of $1.65 billion (grade A).

## Compute

The customer's cloud, or machines in Anyscale's own accounts at the large clouds. In December 2026 it signed its ["first GPU deals"](https://www.anyscale.com/blog/building-a-multi-cloud-full-stack-ai-platform) and promised chips and software from one hand. That offer is not open yet. By [Nscale's announcement](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement) of 9 December the token service runs on machines of that firm, which had wanted to buy it. Other sellers and sizes are not named.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Anyscale |
|---|---|---|
| Free Ray | The same program without a fee | No team to run it |
| [Modal](modal.md), Runpod | Pay by the second, start at once | Data, training and serving in one program |
| llm-d, Dynamo | Made for Kubernetes and for NVIDIA's racks | Python instead of the machinery of a cloud |

**Trouble.** Ray had no lock for years, and its makers held that it belongs in a closed network. Attackers used that. In November 2025 a security firm [described](https://www.oligo.security/blog/shadowray-2-0-attackers-turn-ai-against-itself-in-global-campaign-that-hijacks-ai-into-self-propagating-botnet) a second campaign that took over open Ray machines to dig for digital coins. In August 2026 [another hole](https://www.anyscale.com/blog/ray-cve-2025-62593-kev-what-you-need-to-know) went on the American list of holes in active use. It had been repaired nine months earlier. Ray has [asked for a key by default](https://github.com/ray-project/ray/blob/de9edcc0d6f3c7c83b96275e75bf95c51c827bfb/doc/source/ray-security/token-auth.md) since October 2026 on a single machine and since December 2026 in every cluster.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality scores 4. Influence over open source, customers and talent score 3. Lock-in, capital and chips score 2. Speed and data score 1.](../../assets/charts/anyscale-advantage.svg)

**Figure 7. It steers a widely used program and has little else that others lack.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | Its tokens stand in the middle, 31st by price and 28th by speed of 71. The platform has no outside test |
| Workflow lock-in | 2 | Programs written with Ray run on the free Ray, too |
| Influence over open source | 3 | It steers Ray, a widely used program, but no engine |
| Access to chips | 2 | Rents from the large clouds and Nscale, size unknown |
| Customer relationships | 3 | Notion speaks for itself and gives a forecast; six joint cases |
| Proprietary workload data | 1 | None shown |
| Talent | 3 | The makers of Ray lead it |
| Neutrality | 4 | Four makers of chips, three clouds |
| Access to capital | 2 | $259M raised, the last of it in 2022; a failed sale |

**Could a well-funded rival copy this in 12 months?** The product, yes: any cloud may sell a managed Ray, and Google and Amazon do. The seats on the committee, no.

**Verdict: temporary advantage.** A copyable product around a program that it leads. The lead is real. In four years its value has hardly grown: $1.38 billion in 2022, and in 2026 an offer of $1.65 billion in shares that was not paid.

## Bull case, bear case

**Bull.** Agents and training need many different programs on many machines. Ray was made for that. Independent again, it keeps every cloud as a partner.

**Bear.** The free version gets the paid lead within months. Serving on Kubernetes goes to llm-d and Dynamo. And a business with chips needs money that the firm does not have.

**The fact that would settle it:** a new round or a first amount of revenue in 2027.

The nearest semiconductor comparison is a maker of design tools that gives away its base tool and sells the version for large projects. The comparison breaks because the customer can go back to the free tool without changing a line.

## Related pages

- [Serverless platforms compared](../comparisons/02-serverless-platforms.md) · [Inferact](inferact.md) · [Modal](modal.md)
- [Orchestration](../../part-3-frameworks/layers/3.11-orchestration-routing.md) · [turning an open engine into a company](../case-studies/02-open-source-to-company.md)
- [Deals](../4.08-deals.md)

## Sources

- [A] Ray, rules and code at commit de9edcc, 30 December 2026. <https://github.com/ray-project/ray>
- [A] Nscale (2026-11-12). Prospectus, amended. <https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm>
- [B] Moritz and others (2017). Ray. <https://arxiv.org/abs/1712.05889>
- [B] Anyscale, prices in detail, 31 December 2026. <https://www.anyscale.com/pricing-detail>
- [E] Bloomberg (2026-12-09). Why the sale ended. <https://news.bgov.com/mergers-and-acquisitions/nscale-axes-1-65-billion-anyscale-deal-in-deepening-cash-crunch>
- [C] University of Chicago, Argonne (2026-09-09). ExaServe. <https://arxiv.org/abs/2609.10812>
- [C] Anyscale (2026-12-10). Moving Claude Code traffic. <https://www.anyscale.com/blog/migrating-claude-code-traffic>
