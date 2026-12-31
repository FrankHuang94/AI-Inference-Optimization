# Anyscale

**Type:** company deep dive 4.3.12 · **Checked:** 2026-12-31 · **Group:** software that spreads AI work over many machines · **Sources:** Ray's code and rules at a fixed state, price lists, a prospectus, company posts, one outside study, press on the failed sale · **Reading time:** 10 minutes

## Snapshot

| | |
|---|---|
| What it does | Sells a managed version of Ray, the free program that spreads AI work over many machines. Since December 2026 it sells tokens again and rents out chips |
| Founded | 2019, San Francisco, by the makers of Ray at Berkeley |
| Latest round | 2022, at $1.38 billion. A [sale to Nscale](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement) failed in December 2026 |
| Revenue | Never given as an amount. "Over 70%" more in one quarter of 2026 (company, grade D) |
| Chips | The customer's. Its first own rentals were signed in December 2026, size not public |
| Verdict | **A copyable product around a program that it leads.** Ray is used widely. How many pay is not public |

(Conflict note: Anthropic made the author of this page. Addition has invested in Anyscale and in [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation). Nscale is a supplier of Anthropic. Anyscale's staff write much of Ray with Claude, and the case below is about replacing Claude. A Claude model was the judge in it.)

## Founding story

Robert Nishihara and Philipp Moritz were doctoral students at Berkeley. They wanted to study machine learning. Instead they spent ["most of our time building infrastructure"](https://www.anyscale.com/blog/ray-by-anyscale-joins-pytorch-foundation). The first line of code is of 7 February 2016. The project was called "halo" for a week, then Ray.

The [paper](https://arxiv.org/abs/1712.05889) came in 2017, the company in 2019. Ion Stoica, a founder of Databricks, and Michael I. Jordan joined them. In 2019 Simon Mo wrote Ray's first code for serving models. He later led vLLM and founded [Inferact](inferact.md).

## Timeline

![Timeline from February 2016 to December 2026: first commit, paper, company, 1 billion dollar value, a token service opened and closed, a new chief executive, Ray given to a foundation, the sale to Nscale signed and ended, tokens again, a seat for Google.](../../assets/svg/anyscale-timeline.svg)

**Figure 1. Twice a seller of tokens, once nearly sold.** Source: `data/milestones.csv`, `data/funding.csv` and `data/deals.csv`, 2016 to 2026.

**The failed sale.** Nscale, a British builder of data centers, signed on 28 July 2026. Bloomberg gave $1.65 billion in shares as the price (grade E). The purchase hung on [Nscale's stock-market listing](https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm). That slipped to 2027. On 9 December both sides ended it, 134 days after signing. Nscale speaks of a [mutual decision](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement). Anyscale writes: ["We've decided to walk away"](https://www.anyscale.com/blog/building-a-multi-cloud-full-stack-ai-platform).

## What customers buy

![Three offers: the platform in the customer's own cloud for a quarter of the machine's list price, the platform with machines for one and a quarter times the list price, and tokens of two DeepSeek models.](../../assets/svg/anyscale-doors.svg)

**Figure 2. The fee follows the price of the machine, not the work.** Source: [price list](https://www.anyscale.com/pricing-detail) and AWS price feed, December 2026, 618 machine types, our division, `data/calc/anyscale_fee.csv`.

A customer with 40% off at AWS pays the fee on the full price. So 25% becomes 42% of the real bill, unless the contract says otherwise (our arithmetic). For the same machine with one H100 in the customer's own cloud the fee is $1.72 an hour at Anyscale, $0.44 at Northflank and $2.61 at Beam (`data/calc/byoc_fees.csv`).

## Software stack

![Three layers. Own and closed: Anyscale Runtime, control, scheduling. Open: Ray and Ray Serve, vLLM and SGLang, HAProxy, the index of NVIDIA's Dynamo. Suppliers: the customer's cloud, AWS, Google and Microsoft.](../../assets/svg/anyscale-stack.svg)

**Figure 3. A closed version of its own free program, on engines of others.** Source: Anyscale [documentation](https://docs.anyscale.com/runtime) and Ray at commit de9edcc, December 2026.

**Ray is no engine.** vLLM computes the answers. Ray Serve starts copies of vLLM, places them on machines, sends them the requests and changes their number. So it does the same work as [llm-d](../../part-3-frameworks/deep-dives/3.05-llm-d.md) and [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md). The difference: Ray also runs the data and the training, in one Python program.

## Technical approach

| Technique | What it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.11 Scheduling](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Sends a request to the copy that already knows the text | 24.8 times faster than its own older version, and [level with vLLM's free router](https://www.anyscale.com/blog/high-performance-distributed-inference-ray-serve-llm-vllm-google-kubernetes-gke): 355 against 389 thousandths of a second to the first word | C |
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Separate chips for reading and writing | [1.3 to 2.3 times](https://www.anyscale.com/blog/ray-vllm-prefill-decode-disaggregation-amd-mi325x-67-percent-savings) more requests on equal chips, AMD MI325X. If only the first word counts, it loses | C |
| [2.5 Moving the cache](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | Stores what was read in the server's memory | [3.8 times](https://www.anyscale.com/blog/run-coding-agents-on-your-own-gpus) more requests with 58 real prompts from Claude sessions, one machine, one copy of the model | C |

**Its best lesson is a mistake.** In a test of December 2026 its new router first threw away every message about stored text, because two settings did not match. Still "every routing decision" was reported as cache-aware. Only a measurement showed it. After the repair 26% more requests fitted.

## The insight behind the company

One program should prepare the data, train the model and serve it. The first paper asked for this in 2017. The business half came later: "can't just be managing the open-source project", said Nishihara in 2024.

In December 2026 a new sentence came. Customers want software **and** chips from one seller. Before, the firm had been proud that customers brought their own.

## Contributions to open source

![Bars for the share of Ray that Anyscale holds: 5 of 7 seats on the steering committee, all 3 lead maintainers, 43% of the changes in the second half of 2026 by address and 59% by person.](../../assets/charts/anyscale-control.svg)

**Figure 4. Ray belongs to a foundation. Its makers still steer it.** Source: Ray's [rules and history](https://github.com/ray-project/ray/blob/de9edcc0d6f3c7c83b96275e75bf95c51c827bfb/doc/source/ray-governance/index.md), July to December 2026, 2,238 changes, our count, grade A.

The name went to the PyTorch Foundation in October 2025. More than 67% of the committee can change its members, and Anyscale's people hold 71%. On 28 December 2026 Google got the first seat of another company.

**The paid lead flows into the free version.** One switch, advertised for the paid version with "up to 54%" more requests, already lies in the free code. It is off, and anybody can turn it on.

In the second half of 2026 45% of the changes to Ray name an AI tool, nearly always Claude. In December it was 57% (`data/calc/anyscale_ai_share.csv`).

## Independent performance evidence

**Of the paid platform we found none.** One outside [study](https://arxiv.org/abs/2609.10812) by the University of Chicago and Argonne tested the free Ray on Intel chips.

![Bars from an outside test of free Ray: the time until all copies serve grows from 154 seconds with 64 machines to 456 with 128 and 1,767 with 256. With 512 machines the start failed.](../../assets/charts/anyscale-scale.svg)

**Figure 5. It grows well and starts slowly.** Source: ExaServe, September 2026, changed Ray 2.53.0, Llama 3 8B, 12 copies on each machine, grade C.

Once started, 256 machines answered 27,100 requests a second. The number grew almost in step with the machines. The front door of Ray collapsed under load. Another front door, HAProxy, did not. Ray has offered it since version 2.55.

## Customer case study

**The best documented customer is Anyscale itself.** Its staff used Claude Opus 5.5 to write code. In 2026 it moved that work to the open model GLM-5.3 on its own platform and [published the sums](https://www.anyscale.com/blog/migrating-claude-code-traffic) (grade C).

- Agents read 142 tokens for each one they write. 95% comes from the cache.
- Claude Opus 5.5 then costs $0.58 for a million tokens, GLM-5.3 from a seller $0.35.
- One B200 chip writes 64.3 tokens a second. At $5.50 an hour and always busy, that is **$0.17**, or 3.5 times less than Opus.

All three sums are right (`scripts/calc/anyscale_case.py`). The post names one catch: people work a quarter of the week, and below 29% use Opus is cheaper.

![Bars of dollars for a million tokens: Claude Opus 5.5 0.58, GLM-5.3 from a seller 0.35, own chips at 5.50 dollars an hour 0.17, own chips at Anyscale's own list price 0.54.](../../assets/charts/anyscale-case.svg)

**Figure 6. At Anyscale's own list price for the machine the saving nearly vanishes.** Source: Anyscale, December 2026, and our arithmetic with its price list. All own chips are counted as always busy.

**The second catch it does not name.** $5.50 is a low price for a B200. At its own list price, $17.80, the same sum gives $0.54. Quality fell, too. A Claude model as judge gave 6.3 of 10 against 8.5.

**Another customer:** Handshake, a job site, pays $2.00 for 35 million tokens an hour, so $0.057 a million (grade D). The sum is right. The kind of chip and the waiting times are missing.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Notion](https://www.notion.com/blog/two-years-of-vector-search-at-notion): "we don't have a dedicated ML infra team" |
| Joint case with numbers | Handshake, Attentive, Geotab, Coinbase, Canva, Runway |
| Named only | BMW, TripAdvisor, Physical Intelligence |
| Large users of the free Ray | Amazon's data team, Samsara, Uber, Tencent. Whether they pay is not public |

## Pricing

Tokens came back on 15 December 2026, after more than two years. On the marketplace OpenRouter its DeepSeek V4.1 Flash is the 24th cheapest of 72 offers. Its volume there is small, 41st of 122 sellers (`data/calc/anyscale_openrouter_daily.csv`). The first service had started in September 2023 at $1 for a million tokens and closed in August 2024. We found no published reason. Prices had fallen below cost by then ([page 4.0](../4.00-history.md)).

## Revenue

No amount, ever. A sober mark comes from a fund. Fundrise bought shares at $4.88 in 2023. It still [carried them at that price](https://www.sec.gov/Archives/edgar/data/1867090/000186709026000135/primary_doc.xml) in November 2026, also after the offer of $1.65 billion (grade A).

## Compute

The customer's cloud, until now. In December 2026 it signed its ["first GPU deals"](https://www.anyscale.com/blog/building-a-multi-cloud-full-stack-ai-platform). Sellers and size are not named.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Anyscale |
|---|---|---|
| Free Ray | The same program without a fee | No team to run it |
| [Modal](modal.md), Runpod | Pay by the second, start at once | Data, training and serving in one program |
| llm-d, Dynamo | Made for Kubernetes and for NVIDIA's racks | Python instead of the machinery of a cloud |

**Trouble.** Ray had no lock for years. Its makers held that it belongs in a closed network. In August 2026 a [hole in Ray](https://www.anyscale.com/blog/ray-cve-2025-62593-kev-what-you-need-to-know) went on the American list of holes in active use. Since November 2026 Ray asks for a key by default.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality and influence over open source score 4. Lock-in and talent score 3. Customers score 2. Speed, chips, data and capital score 1.](../../assets/charts/anyscale-advantage.svg)

**Figure 7. It steers a widely used program and has little else that others lack.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | Level with a free rival in its own test |
| Workflow lock-in | 3 | Programs written with Ray, and an open way back |
| Influence over open source | 4 | It steers Ray, under a foundation |
| Access to chips | 1 | First rentals, size unknown |
| Customer relationships | 2 | One voice, six joint cases |
| Proprietary workload data | 1 | None shown |
| Talent | 3 | The makers of Ray lead it |
| Neutrality | 4 | Four makers of chips, three clouds |
| Access to capital | 1 | Last round in 2022, a failed sale |

**Could a well-funded rival copy this in 12 months?** The product, yes: any cloud may sell a managed Ray, and Google and Amazon do. The seats on the committee, no.

**Verdict: copyable product around a program that it leads.** The lead is real. It has not yet become a business that investors value more than in 2022.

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
- [C] University of Chicago, Argonne (2026-09-09). ExaServe. <https://arxiv.org/abs/2609.10812>
- [C] Anyscale (2026-12-10). Moving Claude Code traffic. <https://www.anyscale.com/blog/migrating-claude-code-traffic>
