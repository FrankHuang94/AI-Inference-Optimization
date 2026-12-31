# 4.3.9 Tensormesh (LMCache)

**Type:** company deep dive 4.3.9 · **Checked:** 2026-12-31 · **Group:** cache and memory software · **Sources:** company posts, manual and price list, a podcast with the chief executive, raw records of one test that we counted again, three university tests · **Reading time:** 13 minutes

## Snapshot

| | |
|---|---|
| What it does | Sells software that keeps the notes a model takes while reading (its *KV cache*), so that chips do not read the same text twice |
| Founded | 2025, by researchers from the University of Chicago. Head office in California |
| Latest round | Money from Samsung, [December 2026](https://www.01net.it/tensormesh-expands-its-platform-with-enhanced-kv-cache-features-integrations-with-red-hat-openshift-suse-rancher-prime-and-datadog/), amount not given. $28.5M in all (grade D) |
| Revenue | We found no figure |
| Chips | None. The customer brings them |
| Verdict | **Unproven.** Strong authors, and one cloud that says it uses the software. Engines, chip makers and storage makers all want the same place |

(Conflict note: Anthropic made the author of this page. [NVIDIA and AMD](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) and [Samsung](https://www.anthropic.com/news/series-h) have invested in both companies. Tensormesh [showed](https://tensormesh.ai/blog/run-open-weight-llms-claude-code/) how to run open models inside Anthropic's Claude Code with its token service.)

The free project has [its own page](../../part-3-frameworks/deep-dives/3.06-cache-layer.md). This page is about the company around it.

## Founding story

Junchen Jiang's research group in Chicago worked on sending video over the internet. The students pulled it toward language models. Their question was a familiar one: how do you move large data, and what can you leave out?

Two papers came of it. [CacheGen](../../part-2-techniques/cards/2.04-kv-cache-compression.md) (2023) shrinks a model's notes and sends them. CacheBlend (2024) uses notes again that were taken in the middle of another text. Companies could use neither, for their engines kept all notes on the chip. So in May 2024 Yihua Cheng began LMCache, the free program that carries notes in and out.

At first ["the reaction was lukewarm"](https://tensormesh.ai/blog/building-tensormesh-ceo-interview/), Jiang says. In 2025 Jiang, Cheng and Kuntai Du, who had written vLLM's plug for outside stores, founded the company. Ion Stoica of Databricks and Anyscale is an adviser.

## Timeline

![Timeline from October 2023 to December 2026: two papers, LMCache, the company, three products, a security hole, a test with coding agents and partners.](../../assets/svg/tensormesh-timeline.svg)

**Figure 1. The research is steady. The product keeps changing.** Source: `data/milestones.csv`, 2023 to 2026.

## What customers buy

![Four offers: the platform by quote, LMCache for free, a part of GMI Cloud's service, and a demonstrator that sells tokens.](../../assets/svg/tensormesh-doors.svg)

**Figure 2. The third main product in eleven months.** Source: tensormesh.ai, December 2026.

We found no post that explains the turn from tokens to software. Our reading: a token service needs many rented chips, and $28.5M rents few. And the cloud that would be a rival of a token service can be a customer of software.

## Software stack

![Four layers. Private: operator, console, CacheBlend, a routing add-on. Open and led by Tensormesh: LMCache. Open by others: vLLM, SGLang, Dynamo, llm-d. The customer's: chips, memory, drives, network.](../../assets/svg/tensormesh-stack.svg)

**Figure 3. What costs money: installing, watching, limits, support, and the method CacheBlend.** Source: [manual](https://docs.tensormesh.ai/llms.txt), version 1.1, December 2026.

"Any accelerator", says the home page. The manual is more careful. For [AMD chips](https://docs.tensormesh.ai/v1.1.0/installation/amd-gpu.md) the customer builds the package and should test it, because the automatic tests do not run on AMD hardware.

## Technical approach

| Technique | What it says it does | Its own number and what is missing | Grade |
|---|---|---|---|
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) between servers | A server fetches notes from its neighbor | [First word 2.5 to 6.7 times sooner](https://tensormesh.ai/blog/p2p-kv-cache-sharing/), three models. One request at a time, every text already read | D |
| CacheBlend | Finds a text again anywhere in a prompt and repairs a part of it: 15% of the tokens with looked-up documents, about 60% with search agents (one model) | [By kind of work](https://tensormesh.ai/blog/cacheblend-measured-how-much-non-prefix-caching-speeds-up-agentic-workloads/) 0.9 to 3.4 times sooner. "Up to 3.65" is one data set | D |
| [2.5 Offloading](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | Puts notes on drives instead of in expensive memory | [IBM](https://community.ibm.com/community/user/blogs/vincent-hsu/2026/10/15/to-cut-infrastructure-costs-put-ai-context-on-storage): 94% of the work with a sixth of the memory. Prices missing | D |

**What the repair costs.** CacheBlend's answers were right in 66.0% of cases against 67.3% without it, by the company's own test. Without the repair the loss on one test was 17 points. A [paper](https://arxiv.org/abs/2610.18014) of October 2026 looked at a hard case: two agents share a text, but their tasks conflict. On the worst of three public tasks a full reading was right in 86% of the cases, a copy of the published CacheBlend method in 7%. With time to think first it was 90% against 72%, and on the other two tasks 100% against 93% and 93% against 88%. (Grade C: small models; the copy comes from a rival's code, not from Tensormesh.)

**A silent fault, told by the company itself.** With one setting at its default, a share of the answers of gpt-oss came back wrong, and no log showed it. 27 of 96 questions failed, against 4 with the right setting ([release notes](https://docs.tensormesh.ai/v1.1.0/release-notes.md), October 2026). The default has been changed since.

## The insight behind the company

**Notes deserve a shelf of their own.** The store must be ["a layer, independent layer by itself"](https://www.heavybit.com/library/podcasts/lab-notes/ep-4-the-new-big-data-of-inference-with-junchen-jiang), Jiang says. It should belong to no engine, chip or cloud, as a database belongs to no program.

In the same interview Jiang explains why the project is free. "The pipe itself is not where the value is", for every good engineer will build one in the end. The pipe is LMCache. The goal, Jiang says, is an ecosystem around such notes. What a customer pays for in it is left open.

## Contributions to open source

Tensormesh leads LMCache. Seven of its [18 maintainers](https://github.com/LMCache/LMCache/blob/c6a810d74f9aac7ba56dbb90516e5e32f5b61c73/MAINTAINERS.md) and at least 36% of the changes in six months come from there, counted by the names of its people. By address it is 8% of the year's changes. The others work at Intel, IBM, Samsung, AMD, NVIDIA, ByteDance and RadixArk, among others.

![Bar chart of 658 public benchmark results that keep notes outside the chip: 457 use the engine's own store, 128 Mooncake, 60 others, 13 LMCache.](../../assets/charts/tensormesh-runs.svg)

**Figure 4. Well known, and rarely used in public benchmarks.** Source: InferenceX, 30 December 2026, our count; details on [page 3.6](../../part-3-frameworks/deep-dives/3.06-cache-layer.md).

## Independent performance evidence

![Two panels with the seconds for six turns. A user who switches server at every turn needs 73.2 seconds without a shared store and 40.6 with it. A user who stays needs 40.5 without and 40.6 with it.](../../assets/charts/tensormesh-move.svg)

**Figure 5. Send a user back to the same server, and the shared shelf has nothing to do.** Source: [Frank Li, UNSW Sydney](https://arxiv.org/abs/2609.15021), September 2026, grade B. After a move the first word came after 0.6 seconds and not 31.7.

- **First it was wrong.** In the same study LMCache at first reported success and returned damaged text. It needed two repairs.
- **Small pieces are slow.** A [North Texas study](https://arxiv.org/abs/2610.21241) of December 2026 found that LMCache 0.5.9 needs twice as much work for each stored piece as the design it replaced (grade B).
- **Earlier tests** from Amsterdam and Argonne are on page 3.6. They range from 33 times sooner to slower than no store.

We found no outside test of the paid software.

## Customer case study

**We found no customer case.** The nearest thing is a test of November 2026 by Tensormesh and Momento, which sells the fast store under it. They replayed 900 recorded requests of 300 coding agents on one shared code base, at ten times the real speed, so that four chips were overloaded. They published the [raw records](https://github.com/Tensormesh-Collaboration/momento-cacheblend), and we could count again.

![Bar chart of the gain over a fast network by allowed waiting time: 4.5 times for half a second, 3.7 for 2 seconds, at least 2.2 for 5, at least 1.4 for 10, and at least 1.10 if waiting does not matter.](../../assets/charts/tensormesh-limits.svg)

**Figure 6. The gain depends on how long a user may wait, and it holds only over a fast network.** Source: records of Momento and Tensormesh, November 2026, our count, grade C.

**Checking the arithmetic.** The [post](https://tensormesh.ai/blog/cacheblend-valkey-agent-swarms/) says 3.4 times. That is one round of five, and it is right. Over all rounds (`data/calc/tensormesh_swarm_rounds.csv`) the middle is 3.7. Both hold for answers that start within 2 seconds. For patient users the gain is at least 1.10. The test cannot show more: the requests came by a fixed schedule, and the new method had none left to answer.

| Shared store over a fast network | Plain prefix caching | CacheBlend |
|---|---|---|
| Text found again | 70% | 82% |
| First word, middle | 5.0 s | 0.8 s |
| 1,000 answers within 2 seconds, at $4 a chip-hour | $4.47 | $1.20 |

The post speaks of "roughly 70% less spend" for each request that is served within two seconds, and that is right.

**The post names one condition itself: the store pays off only over a fast network.** Over an ordinary one the first word came *later* than with each server's own memory alone: after 61 seconds against 33, and with CacheBlend after 48 against 20. There the store also ran out of memory and dropped texts.

**Three more stand in the [records](https://raw.githubusercontent.com/Tensormesh-Collaboration/momento-cacheblend/8005d2c0d52b9d8af4703379c49f9577cc5bcb8c/README.md) but not in the post.** The chip's own cache was switched off in all runs. The comparison ran with settings that CacheBlend needs. Nobody checked whether the answers were as good.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [GMI Cloud](https://www.gmicloud.ai/en/blog/dedicated-inference-replies-that-start-at-once-and-stay-fast-a-look-inside-the-engine): "a dedicated KV cache layer from Tensormesh". No number there. (GMI Cloud reported a break-in in November 2026 and [vanished from OpenRouter](../4.01-market-map.md#1-inference-clouds).) A [joint test](https://www.gmicloud.ai/en/blog/gmi-cloud-achieves-4x-llm-performance-boost-with-tensormesh) of December 2025 with artificial chats gives a first word 4 times sooner with drives and 1.4 times with memory only (grade D) |
| Joint tests, partners | IBM, Momento, AMD, Red Hat, SUSE, Datadog |
| Users of the free LMCache in their own words | Cohere, Amazon, Google, VAST Data |

The site shows partners and investors. It names no customer.

## Pricing

The platform is sold by quote. The token service made its name with one line: cached text costs nothing.

![Bar chart of the cost of one call. Free cached text: 1. At 2% of the price of new text: 1.13. At 10%: 1.64. At 20%: 2.29. At the full price: 7.43.](../../assets/charts/tensormesh-gift.svg)

**Figure 7. DeepSeek nearly gave the same gift. Others did not.** Source: our calculation from `data/prices.csv` and `data/calc/fixed_model_gpt_oss_120b.csv`, April and December 2026.

Tensormesh made cached text free on 15 April 2026. DeepSeek asked a fifth of the normal price for it when V4 Flash appeared on 24 April, and a [tenth of that](https://thenextweb.com/news/deepseek-v4-pro-price-cut-75-percent) three days later: a fiftieth, as it does today. In our whole price table of December the middle is a tenth. For gpt-oss-120b, the model of this calculation, 12 of 17 sellers list no discount at all.

## Revenue

We found no figure, no growth rate and no number of customers.

## Compute

Tensormesh owns no chips that we know of. Who supplied the token service was never named. CoreWeave is an investor.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Tensormesh |
|---|---|---|
| The stores inside vLLM and SGLang | Free, nothing to add | Sharing between servers |
| Mooncake | Free, used by Moonshot and Alibaba | A company that answers the phone |
| NVIDIA | Comes with the chips. It is an investor as well | Not bound to one maker |
| WEKA, VAST, DDN, MinIO | Shelf and software from one hand | Works with many shelves |

**Security.** In October 2026 a [hole](https://osv.dev/vulnerability/CVE-2026-105192) became public through which one message could run any program on the cache server. LMCache closed it after about a week (14 or 15 October, by the source), the paid platform after 11 days.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality, talent and influence over open source score 3. Customers and lock-in score 2. Speed, capital, data and chips score 1.](../../assets/charts/tensormesh-advantage.svg)

**Figure 8. The company with the least money of the sixteen, in a crowded place.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | No outside test of the paid software. Good results of the free LMCache are open to every rival |
| Workflow lock-in | 2 | Sits in the cluster; notes themselves do not last |
| Influence over open source | 3 | Leads a well-known tool that is not an engine |
| Access to chips | 1 | The customer brings them |
| Customer relationships | 2 | One cloud in its own words; numbers only from tests with artificial chats |
| Proprietary workload data | 1 | Sees none |
| Talent | 3 | Known authors, a small team |
| Neutrality | 3 | Many engines and shelves, in practice NVIDIA |
| Access to capital | 1 | $28.5M |

**Could a well-funded rival copy this in 12 months?** The easy half has been copied: engines carry notes to ordinary memory by themselves. The hard half, one shelf for many machines that never returns a wrong text, is open to everybody who can pay for the work.

**Verdict: unproven.** It is too early to say more. The paid software is less than four months old.

## Bull case, bear case

**Bull.** Agents send the same long texts again and again. The shelf between machines becomes a product of its own, and buyers want one that belongs to nobody. Wrong answers from a shared store make them pay for someone who takes care of it.

**Bear.** The engines take the easy half, NVIDIA and the storage makers the hard one. New models take smaller notes, so that there is less to store.

**The fact that would settle it:** one large user who names Tensormesh as a paid product in production by September 2027.

The nearest semiconductor comparison is a firm that writes the controller software for other people's memory chips. It lives as long as no chip maker does it alone. The comparison breaks on loss. A flash controller that loses data is out of business. A cache may lose everything, and the model simply reads again. Only wrong data is as fatal here as there.

## Related pages

- [The cache layer: LMCache and Mooncake](../../part-3-frameworks/deep-dives/3.06-cache-layer.md)
- [KV cache offloading](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) and [prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md)
- [Mooncake](../../part-2-techniques/breakthroughs/09-mooncake.md), the free rival

## Sources

- [D] Tensormesh (2026-05-27). $20M. <https://tensormesh.ai/newsroom/tensormesh-raises-20m/>
- [C] Junchen Jiang, podcast (2026-08-20). <https://www.heavybit.com/library/podcasts/lab-notes/ep-4-the-new-big-data-of-inference-with-junchen-jiang>
- [B] Tensormesh, manual and release notes, version 1.1.0, December 2026. <https://docs.tensormesh.ai/v1.1.0/release-notes.md>
- [C] Momento and Tensormesh (2026-11-23), post and records. <https://tensormesh.ai/blog/cacheblend-valkey-agent-swarms/>
- [B] Frank Li, UNSW Sydney (2026-09-14). <https://arxiv.org/abs/2609.15021>
- [C] Hong Kong University of Science and Technology (Guangzhou) and others (2026-10-13). LatentRemedy. <https://arxiv.org/abs/2610.18014>
- [B] University of North Texas and SageShield (2026-12-21). <https://arxiv.org/abs/2610.21241>
- [D] IBM (2026-10-15). <https://community.ibm.com/community/user/blogs/vincent-hsu/2026/10/15/to-cut-infrastructure-costs-put-ai-context-on-storage>
- [C] GMI Cloud (2026-12-10). <https://www.gmicloud.ai/en/blog/dedicated-inference-replies-that-start-at-once-and-stay-fast-a-look-inside-the-engine>
- [A] Tensormesh, public price list, 2026-12-30. <https://serverless.tensormesh.ai/v1/models/openrouter>
