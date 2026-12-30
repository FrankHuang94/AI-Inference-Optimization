# DeepInfra

**Type:** company deep dive 4.3.6 · **Checked:** 2026-12-30 · **Group:** inference cloud · **Sources:** company posts, two interviews with the chief executive, its public code and status feed, a marketplace's public prices, four outside tests · **Reading time:** 9 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs open AI models on machines of its own and sells the output by the token at low prices |
| Founded | September 2022, Palo Alto, California |
| Latest round | Series B, $107M, [May 2026](https://deepinfra.com/blog/deepinfra-series-b) (grade D). No value was given |
| Revenue | Above $105M a year, run rate, September 2026, by its own word (grade D) |
| Chips | **Owned,** in rented halls |
| Verdict | **Temporary advantage.** Low costs from its own machines, with about 30 people. Nothing holds a customer except price and habit |

(Conflict note: Anthropic made the author of this page. DeepInfra resells nine Claude models and passes those prompts to Anthropic. NVIDIA has invested in both companies.)

## Founding story

Nikola Borisov, Georgios Papoutsis and Yessenzhar Kanapin had built the servers behind [the messenger imo](https://deepinfra.com/about), which had 200 million users a month. Borisov joined it at about 100 machines and took it to more than 2,000. The lesson, as [told in a podcast](https://palebluenexus.com/transcripts/nikola-borisov.txt): own your machines, and keep them for five to seven years, not three. Old ones move on to easier work.

In 2022 nearly all money in AI went into training. The three bet that running models would become the larger job. The bet has not changed since. That makes DeepInfra unusual here, for most of its rivals began as something else.

## Timeline

![Timeline from September 2022 to December 2026: three funding rounds, partnerships with NVIDIA and Hugging Face, a site in Toronto, and a growing number of tokens.](../../assets/svg/deepinfra-timeline.svg)

**Figure 1. Three rounds, one idea.** Source: `data/milestones.csv` and `data/funding.csv`, 2022 to 2026.

## What customers buy

![Four offers: a shared service by the token, private endpoints and chips by the hour, a cluster that the customer owns, and rooms for agents.](../../assets/svg/deepinfra-doors.svg)

**Figure 2. It also builds machines for others to own.** Source: DeepInfra price pages, December 2026.

It offers no tuning of models. Of its 94 text models 21 are resold, among them Claude and Gemini.

## Software stack

![Three layers. Private: about 1,800 changes to copies of open engines. Open source: vLLM, TensorRT-LLM, SGLang, Dynamo, ModelOpt. Owned: NVIDIA chips in nine rented halls.](../../assets/svg/deepinfra-stack.svg)

**Figure 3. The opposite of Baseten: borrowed engines, owned chips.** Source: DeepInfra posts and public code, December 2026.

Which engine carries most of the work is not clear. On 29 June 2026 the company wrote that vLLM ["covers the bulk"](https://deepinfra.com/blog/priority-service-tier) of its text models. One day later it wrote, together with NVIDIA, that its software is [built on TensorRT-LLM](https://deepinfra.com/blog/deepinfra-nvidia-inference-stack).

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Prints the number format of nearly every model. Aims to stay within 1% of the original | 4 bits "can sometimes" double the output | D |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Keeps text that it has read before | Above 90% cached on DeepSeek V4.1 Flash. A rival's test found 95% | D |
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md), [2.11 Routing](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Both through NVIDIA Dynamo | None given | D |

## The insight behind the company

**In a commodity, the lowest cost wins.** The company says it in one line: ["owning your infrastructure"](https://deepinfra.com/about) gives control over cost.

![Bar chart for one hour of a B300: $2.80 for the owner of a cluster, all costs over five years, $5.89 DeepInfra's price, $9.50 at Nebius, $11.49 at Together, $15.00 at Baseten and Fireworks.](../../assets/charts/deepinfra-own.svg)

**Figure 4. The gap is real, and part of it is software and service.** Source: [DeepInfra](https://deepinfra.com/blog/own-vs-rent-b300-gpu-cluster-cost), 28 December 2026, grade C; `data/gpu_prices.csv`.

The first figure is the price of a cluster that the customer owns and DeepInfra runs. It holds only if the chip stays useful and busy for five years. Whoever owns gains when rents rise, as in 2026, and loses when they fall.

## Contributions to open source

DeepInfra changes the open engines a lot and sends almost nothing back. Its public copies of TensorRT-LLM, Dynamo and vLLM hold about 1,800 changes of its own. Three were accepted by the main projects in 2026 (`data/calc/company_commits.csv`). A line in 337 of its 436 Dynamo changes names Claude as a co-author.

## Independent performance evidence

![Dot chart of five models. DeepInfra ranks 2nd of 29 for cost and 23rd for speed on DeepSeek V4.1 Flash, and 19th of 22 for cost on Kimi K3.1 Pro.](../../assets/charts/deepinfra-ranks.svg)

**Figure 5. Cheap on one family of models, average on others, rarely quick.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/deepinfra), 30 December 2026; ranks are our count, grade B.

- **Price and quality.** [Four universities](https://arxiv.org/html/2609.37902v1) compared sellers in September 2026. DeepInfra was the cheapest in 12 of 17 cases. Its answers were at the top for one Llama model and at the bottom for a small one. Their finding for the whole market: a higher price buys speed, not better answers.
- **Tool calls.** In Moonshot's [test of autumn 2025](https://github.com/MoonshotAI/K2-Vendor-Verifier) 26% of DeepInfra's tool calls were broken on 10 October. Two weeks later none were (grade C).
- **A trap for agents.** On two GLM models it [loses the whole saved prompt](https://raw.githubusercontent.com/sst/models.dev/26e745ff8de22d2cc5ee9e5ee2847da82b8e6a27/providers/deepinfra/models/zai-org/GLM-5.3.toml) when a system message arrives in the middle of a chat. Baseten and Fireworks keep it (grade B).

**Reliability.** Its status page is written by its own probes, not by hand. It shows 41 major outages of single models from October to December 2026, half of them shorter than 53 minutes. The middle of 114 models was up 99.998% of the time (`data/calc/status_pages.csv`).

## Customer case study

**Latitude, maker of the game AI Dungeon, February 2026.** DeepInfra and [NVIDIA](https://blogs.nvidia.com/blog/inference-open-source-models-blackwell-reduce-cost-per-token/) tell the story together. The cost of a million tokens fell from 20 cents to 5.

![Four bars: 100 cents for a dense model on H200, 20 for a model of experts, 10 on B200, 5 in 4 bits.](../../assets/charts/deepinfra-latitude.svg)

**Figure 6. "Up to 20 times" mixes a new model, a new chip and a new number format.** Source: DeepInfra and NVIDIA, February 2026, grade D.

**Checking the arithmetic.** For Latitude, 20 ÷ 5 is 4, half of it from the chip and half from the format. That works out. DeepInfra also advertises [20 times](https://deepinfra.com/blog/deepinfra-series-b). It starts from a different kind of model, and that step alone is 5 times. The load, the text lengths, the speed and what "cost" contains are missing. So is what Latitude pays.

**A better sum comes from a rival.** The seller Keln [replayed 1,440 turns](https://keln.ai/blog/ai-inference-provider-benchmark-2026) of a coding agent. DeepInfra answered all of them at the lowest price of five, and wrote the slowest.

![Two bars. Of the prompt text 95% was cached and 5% new. Of the bill of $1.57, $0.33 paid for cached text, $0.59 for new text, $0.41 for thinking and $0.24 is not explained.](../../assets/charts/deepinfra-bill.svg)

**Figure 7. 59 million tokens of prompt, and a bill of $1.57.** Source: Keln, November 2026, grade D; the split is our calculation.

That is less than 3 cents for a million tokens. **A seller can double its tokens and hardly move its revenue.**

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [LiveKit](https://livekit.com/legal/sub-processors) lists it as a supplier, beside Baseten, Groq, Modal and others |
| Joint case with numbers | Latitude |
| Quoted by DeepInfra | Venice AI, humans&. The second shares an investor with DeepInfra |
| Through marketplaces | About 39% of its tokens come through OpenRouter (our division of two public counts) |

Over the last 30 days it sold more tokens on [OpenRouter](https://openrouter.ai/provider/deepinfra) than any other seller of models that it did not make: 71 trillion, or 10%. In the last week of the year it was fourth.

## Pricing

Many people think of DeepInfra as the cheapest. It is cheap. It is seldom the cheapest:

![Dot chart of twelve models. DeepInfra's place by price: 1st of 7 on Llama 3.3, 3rd of 16 on gpt-oss-120b, 14th of 46 on DeepSeek V4.1 Flash 1214, 25th of 36 on GLM-5.3-Flash.](../../assets/charts/deepinfra-place.svg)

**Figure 8. For an agent's work, others ask less on every new model.** Source: OpenRouter's public prices, 30 December 2026, our calculation.

**Why does it still sell the most?** Our reading: it lists more models on the marketplace than any other seller (81), its answers arrive reliably, and it keeps no prompts. Many buyers let the marketplace choose, and that choice weighs more than the price.

![Line chart of output prices since the first listing. GLM-5.3 fell by 43% and DeepSeek V4.1 Flash by 65% within months; GLM-4.6 rose by 15% and Kimi K3 by 6%.](../../assets/charts/deepinfra-history.svg)

**Figure 9. A price list is a snapshot.** Source: dated entries of the catalog models.dev, February to December 2026.

Chips went the other way. In May 2026 Borisov named $2.75 as the price for an hour of a B200. In December the list says $4.89, or 78% more.

## Revenue

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| Above $105M | Run rate | September 2026 | [Company release](https://finance.yahoo.com/technology/ai/articles/deepinfra-surpasses-100m-arr-triples-130000123.html) | D |
| Above $100M | Run rate | December 2026 | Chief executive, [interview](https://tfir.io/cut-ai-inference-costs-deepinfra/) | E |

Between the two dates its tokens nearly doubled, from 22 to more than 40 trillion a week. The revenue figure did not move. It may simply be an old number. Or tokens and money have come apart, as Figure 7 suggests. Margin and profit are not disclosed.

## Compute

DeepInfra owns servers at eight sites in the United States. The buildings belong to operators. A ninth site, in Toronto, was announced in July 2026 for inference. In December Borisov said that all inference runs in the United States. So we do not know what Toronto does.

It pays with shares and loans. Borisov calls [debt](https://palebluenexus.com/transcripts/nikola-borisov.txt) "an important vehicle". No lender, sum or rate is public.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose DeepInfra |
|---|---|---|
| Parasail, Novita and dozens of young sellers | Lower prices on new models | A longer list, and a record of years |
| [Fireworks](fireworks-ai.md), [Baseten](baseten.md) | Speed, tuning, engineers | About half the price on some models |
| [Together AI](together-ai.md) | Training, clusters | Cheaper tokens and chips |
| The model's maker | First with new versions | Many makers behind one address |

No customer who has left and says so was found. On a marketplace leaving takes no announcement.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality and access to chips score 3. Capital, talent, customers and cost score 2. Data, open source and lock-in score 1.](../../assets/charts/deepinfra-advantage.svg)

**Figure 10. A low-cost producer, with the weaknesses of one.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Cheap on some models, mid-table on others |
| Workflow lock-in | 1 | A standard interface, no tuning |
| Influence over open source | 1 | Takes much, gives little |
| Access to chips | 3 | Owns them; size unknown |
| Customer relationships | 2 | One joint case; customers come by themselves |
| Proprietary workload data | 1 | Keeps no prompts |
| Talent | 2 | Skilled in running machines cheaply |
| Neutrality | 3 | Any open model, NVIDIA chips only |
| Access to capital | 2 | $133M in all |

**Could a well-funded rival copy this in 12 months?** The software, yes. A park of paid-off machines and the habit of running it with 30 people, less quickly.

**Verdict: temporary.** Low cost is a real advantage and the easiest one to compete away. Dozens of new sellers ask less already.

## Bull case, bear case

**Bull.** Tokens of open models become a commodity like memory chips. Then the producer with the lowest cost survives. DeepInfra owns its plant, keeps old machines busy and needs few people.

**Bear.** Prices fall faster than costs. In five months it cut the price of GLM-5.2 by 40%. Loans do not shrink when prices do.

**The fact that would settle it:** revenue for each chip-hour, against the $5.89 for which DeepInfra rents out the same chip.

The nearest semiconductor comparison is a maker of standard memory chips. The product is the same everywhere, buyers switch for a cent, and the winner is whoever runs a paid-off factory at full load. The comparison breaks on entry. A memory factory costs billions. A new token seller can start with rented chips and a free engine.

## Related pages

- [Fireworks AI](fireworks-ai.md), [Together AI](together-ai.md), [Baseten](baseten.md)
- [Same model, different answers](../../part-2-techniques/case-studies/10-same-model-different-answers.md), a test of sellers
- [Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md), which decides an agent's bill

## Sources

- [D] DeepInfra (2026-05-04). Series B. <https://deepinfra.com/blog/deepinfra-series-b>
- [C] Nikola Borisov, podcast (May 2026), automatic transcript. <https://palebluenexus.com/transcripts/nikola-borisov.txt>
- [E] TFiR (2026-12-16). Interview. <https://tfir.io/cut-ai-inference-costs-deepinfra/>
- [C] DeepInfra (2026-12-28). Owning or renting a B300 cluster. <https://deepinfra.com/blog/own-vs-rent-b300-gpu-cluster-cost>
- [D] DeepInfra and NVIDIA (2026-02-12). <https://deepinfra.com/blog/nvidia-blackwell-efficient-ai-inference>
- [B] Universities of Sydney, Johns Hopkins, Stanford and City University of Hong Kong (2026-09-29). <https://arxiv.org/html/2609.37902v1>
- [D] Keln (November 2026). <https://keln.ai/blog/ai-inference-provider-benchmark-2026>
- [A] OpenRouter, public prices and counts, 2026-12-30. <https://openrouter.ai/provider/deepinfra>
- [B] Artificial Analysis, opened 2026-12-30. <https://artificialanalysis.ai/providers/deepinfra>
- [A] DeepInfra, status feed, opened 2026-12-30. <https://status.deepinfra.com/status.atom>
