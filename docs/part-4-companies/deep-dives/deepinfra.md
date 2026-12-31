# 4.3.6 DeepInfra

**Type:** company deep dive 4.3.6 · **Checked:** 2026-12-31 · **Group:** inference cloud · **Sources:** company posts, two interviews with the chief executive, its public code and status feed, a marketplace's public prices, seven outside tests · **Reading time:** 16 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs open AI models on machines of its own and sells the output by the token at low prices |
| Founded | September 2022, Palo Alto, California |
| Latest round | Series B, $107M, [May 2026](https://deepinfra.com/blog/deepinfra-series-b) (grade D). No value was given. Two databases list $263M and $428M, and one of them only $71.5M of shares (grade E, row in `data/funding.csv`). The rest may be credit or came later; nobody says |
| Revenue | Above $105M a year, run rate (a short period scaled to a year; which one is not stated), September 2026, by its own word (grade D) |
| Chips | **Owned,** in rented halls |
| Verdict | **Temporary advantage.** Low costs from its own machines, with about 30 people. Little holds a customer of the shared service except price and habit |

(Conflict note: Anthropic made the author of this page. DeepInfra resells nine Claude models and passes those prompts to Anthropic. [NVIDIA](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) and [Samsung](https://www.anthropic.com/news/series-h) have invested in both companies.)

## Founding story

Nikola Borisov, Georgios Papoutsis and Yessenzhar Kanapin had built the servers behind [the messenger imo](https://deepinfra.com/about), which had 200 million users a month. Borisov joined it at about 100 machines and took it to more than 2,000. The lesson, as [told in a podcast](https://palebluenexus.com/transcripts/nikola-borisov.txt): own your machines, and keep them for five to seven years, not three. Old ones move on to easier work.

In 2022 nearly all money in AI went into training. The three bet that running models would become the larger job. The bet has not changed since. That makes DeepInfra unusual here, for most of its rivals began as something else.

## Timeline

![Timeline from September 2022 to December 2026: three funding rounds, partnerships with NVIDIA and Hugging Face, a site in Toronto, and a growing number of tokens.](../../assets/svg/deepinfra-timeline.svg)

**Figure 1. Three rounds, one idea.** Source: `data/milestones.csv` and `data/funding.csv`, 2022 to 2026.

## What customers buy

![Four offers: a shared service by the token, private endpoints and chips by the hour, a cluster that the customer owns, and sandboxes, closed rooms in which agents run code.](../../assets/svg/deepinfra-doors.svg)

**Figure 2. It also builds machines for others to own.** Source: DeepInfra price pages, December 2026.

It offers no tuning of models. Of its 94 text models 21 are resold, among them Claude and Gemini.

## Software stack

![Three layers. Private: about 900 different changes to copies of open engines. Open source: vLLM, TensorRT-LLM, SGLang, Dynamo, ModelOpt. Owned: NVIDIA chips in eight rented halls in the United States; a ninth, in Canada, is announced.](../../assets/svg/deepinfra-stack.svg)

**Figure 3. The opposite of Baseten: borrowed engines, owned chips.** Source: DeepInfra posts and public code, December 2026.

Which engine carries most of the work is not clear. On 29 June 2026 the company wrote that vLLM ["covers the bulk"](https://deepinfra.com/blog/priority-service-tier) of its text models. One day later it wrote, together with NVIDIA, that its software is [built on TensorRT-LLM](https://deepinfra.com/blog/deepinfra-nvidia-inference-stack).

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Prints the number format of nearly every model. Aims to stay within 1% of the original | 4 bits "can sometimes" double the output | D |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Keeps text that it has read before | Above 90% cached on DeepSeek V4.1 Flash. A rival's test found 95% | D |
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md), [2.11 Routing](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Both through NVIDIA Dynamo | None given | D |

The company also [documents](https://deepinfra.com/blog/nvidia-blackwell-efficient-ai-inference) speculative decoding and parking a model's notes outside the chip, without numbers of its own.

## The insight behind the company

**In a commodity, the lowest cost wins.** The company says it in one line: ["owning your infrastructure"](https://deepinfra.com/about) gives control over cost.

![Bar chart for one hour of a B300. Owner, all costs: $2.80 over five years, $4.14 over three. Tenant: $5.07 with a three-year contract, $5.62 to $18.80 without a contract at 28 sellers, middle $9.25, DeepInfra $5.89.](../../assets/charts/deepinfra-own.svg)

**Figure 4. Spread over three years: $4.14 for the owner, $5.07 for the tenant.** Source: [DeepInfra](https://deepinfra.com/blog/own-vs-rent-b300-gpu-cluster-cost), 28 December 2026, grade C; `data/calc/b300_own_or_rent.csv`.

The first figures are for a cluster that the customer owns and DeepInfra runs. Spread over three years it costs 18% less than a rental for three years, and staff is included. But the owner must sign for five years; DeepInfra offers no shorter contract. The advertised $2.80 needs all five, with a chip that stays useful and busy. Whoever owns gains when rents rise, as in 2026, and loses when they fall.

## Contributions to open source

DeepInfra changes the open engines a lot and sends almost nothing back. Its public copies of TensorRT-LLM, Dynamo and vLLM hold about 900 different changes of its own, or 1,800 if each version branch counts again. Three from its addresses were accepted by TensorRT-LLM and LMCache in 2026 (`data/calc/company_commits.csv`), at least five with the private addresses of its staff. Three of four of its changes to Dynamo name Claude as a co-author.

## Independent performance evidence

![Dot chart of five models. DeepInfra ranks 2nd of 29 for cost and 23rd for speed on DeepSeek V4.1 Flash, and 19th of 22 for cost on Kimi K3.1 Pro.](../../assets/charts/deepinfra-ranks.svg)

**Figure 5. Cheap on DeepSeek and GLM-5.4, dear on Kimi, rarely quick.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/deepinfra), 30 December 2026; ranks are our count, grade B.

Four more outside tests, printed alike on the pages of all five hosts (`data/calc/outside_tests.csv`):

| Test | DeepInfra | Our other four hosts, where tested |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference), September 2026: 600 easy questions to ten sellers of GLM-5.3-Flash (B; the site also sells its tests to vendors) | 1.83 seconds for the typical answer, ninth of ten, and 17 for the slowest 1%, last; 95.5% of all 600 right, **4% never came**, above the site's limit of 1% | 0.33 to 1.95 and 3.2 to 12 seconds; 95.8% to 99.5% right, up to 1% failed |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), December 2025: hard questions, seven tests on five models (B) | 0.6 to 6.7 points behind the best seller, through a marketplace | 0 to 6.8 points; Fireworks through a marketplace also 11, 21 and 72, mostly because answers never came. Modal not in it. Differences below about 4 [mean little](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md), November 2025: orders to tools in the right form, two Kimi models (C; the free engines SGLang and vLLM as downloaded: 73% and 76% on the older model, 96% and 87% on the newer) | 100% and 87% | 72% to 100%; Modal not in it |
| Moonshot, late 2026, Kimi K3.1 Pro | Not in it | See the other pages |

Moonshot makes these models. It gave [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/) the weights of Kimi K3 early, and [Fireworks](https://fireworks.ai/models/kimi.md), [Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) and [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) call themselves its partners.

- **Price and quality.** [Four universities](https://arxiv.org/html/2609.37902v1) compared sellers in a paper of September 2026. DeepInfra was the cheapest in 12 of 17 cases. Its answers were at the top for one Llama model and at the bottom for a small one, a gap that the authors do not count as proven. Their finding for the whole market: a higher price buys speed, not better answers.
- **Broken orders to tools.** An agent starts a program by writing an order in a fixed form. On 10 October 2025 26% of the orders written at DeepInfra with one Kimi model were broken, about as many as at Baseten, Fireworks and Together. Two weeks later none were. On the next model, in November, 13% were broken again. In December 2026, on models with 20 or more offers, its places run from 5th of 20 to 34th of 36 ([.txt](https://providers.dottxt.ai/providers/deepinfra.json), grade B; .txt sells a cure for broken calls).
- **A trap for agents.** On two GLM models it [loses the whole saved prompt](https://raw.githubusercontent.com/sst/models.dev/26e745ff8de22d2cc5ee9e5ee2847da82b8e6a27/providers/deepinfra/models/zai-org/GLM-5.3.toml) when a system message, a hidden instruction to the model, arrives in the middle of a chat. Baseten and Fireworks keep it (grade B).

**Reliability.** Its status page is written by its own probes, not by hand. It shows 41 major outages of single models from October to December 2026, half of them shorter than 53 minutes. The longest lasted ten and a half days: [Hy4-flash](https://status.deepinfra.com/models/hy4-flash), from 23 November to 4 December. Of the 114 models that were measured for more than 60 days, the middle one was up 99.998% of the time. Hy4-flash was newer and is not among them (`data/calc/status_pages.csv`).

## Customer case study

**Latitude, maker of the game AI Dungeon, February 2026.** DeepInfra and [NVIDIA](https://blogs.nvidia.com/blog/inference-open-source-models-blackwell-reduce-cost-per-token/) tell the story together. The cost of a million tokens fell from 20 cents to 5.

![Four bars: 100 cents for a dense model on H200 with an unstated number format, 20 for a model of experts in 8 bits, 10 on B200, 5 in 4 bits.](../../assets/charts/deepinfra-latitude.svg)

**Figure 6. "Up to 20 times" mixes a new model, a new chip and a new number format.** Source: DeepInfra and NVIDIA, February 2026, grade D.

**Checking the arithmetic.** For Latitude, 20 ÷ 5 is 4, half of it from the chip and half from the format. That works out. DeepInfra also advertises ["up to 20x"](https://deepinfra.com/blog/deepinfra-series-b) and credits new chips and software. Its own table of February shows that one step of 5 comes with a change of the model, from one that uses all its weights for each word to a [mixture of experts](../../part-2-techniques/cards/2.09-moe-serving.md) that uses a small part. The load, the text lengths, the speed and what "cost" contains are missing. So is what Latitude pays.

**A better sum comes from a rival.** The seller Keln [replayed 1,440 turns](https://keln.ai/blog/ai-inference-provider-benchmark-2026) of a coding agent, recorded with Claude Code, a tool of Anthropic. DeepInfra answered all of them at the lowest price of five, and wrote the slowest.

![Two bars. Of the prompt text 95% was cached and 5% new. Of the bill of $1.57, $0.33 paid for cached text, $0.59 for new text, $0.41 for thinking and $0.24 is not explained.](../../assets/charts/deepinfra-bill.svg)

**Figure 7. About 59 million tokens of prompt, and a bill of $1.57.** Source: Keln, November 2026, grade D; DeepSeek V4.1 Flash 1017 at prices of that week; the split is our calculation.

Keln does not print the total. The 59 million are 1,440 turns of the middle length, 40,665 tokens. So a million cost about 3 cents. **A seller can double its tokens and hardly move its revenue.**

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [LiveKit](https://livekit.com/legal/sub-processors) lists it as a supplier, beside Baseten, Groq, Modal and others |
| Named in the customer's legal list of suppliers | 10 companies in [one index](https://thirdpartyindex.com/vendors/deepinfra), among them LiveKit, Telnyx and Requesty |
| Joint case, numbers by the sellers | Latitude |
| Quoted or named by DeepInfra | Venice AI, OpenCode. LiveKit speaks of ["many billions of tokens per day"](https://www.financialcontent.com/article/gnwcq-2026-9-29-deepinfra-surpasses-100m-arr-triples-token-volume). humans& [ordered](https://finance.yahoo.com/technology/ai/articles/deepinfra-humans-partner-power-next-130000366.html) a cluster of more than 1,000 B300; its co-founder Georges Harik was a lead investor in DeepInfra's last round and had co-founded imo |
| Through marketplaces | About 39% of its tokens come through OpenRouter, if its 40 trillion a week of December hold (our division) |

Over the last 30 days it sold more tokens of other makers' models on [OpenRouter](https://openrouter.ai/provider/deepinfra) than anyone else: 71 trillion, or 10% of all such tokens (`data/calc/openrouter_sellers.csv`). In the last week Morph passed it, 18 trillion against 16.

## Pricing

Many people think of DeepInfra as the cheapest. It is cheap. It is seldom the cheapest:

![Dot chart of twelve models. DeepInfra's place by price: 1st of 7 on Llama 3.3, 3rd of 16 on gpt-oss-120b, 14th of 46 on DeepSeek V4.1 Flash 1214, 25th of 36 on GLM-5.3-Flash.](../../assets/charts/deepinfra-place.svg)

**Figure 8. For an agent's work, others ask less on every new model.** Source: OpenRouter's public prices, 30 December 2026, our calculation.

**Why does it sell so much?** Our reading: it lists more models on the marketplace than any other seller (81), and it keeps no prompts. Many buyers let the marketplace choose, and that choice weighs more than the price.

![Line chart of output prices since the first listing. GLM-5.3 fell by 43% and DeepSeek V4.1 Flash by 65% within months; GLM-4.6 rose by 15% and Kimi K3 by 6%.](../../assets/charts/deepinfra-history.svg)

**Figure 9. A price list is a snapshot.** Source: dated entries of the catalog models.dev, February to December 2026.

Chips went the other way. In May 2026 Borisov named $2.75 as the price for an hour of a B200. In December the list says $4.89, or 78% more.

## Revenue

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| Above $105M | Run rate | September 2026 | [Company release](https://finance.yahoo.com/technology/ai/articles/deepinfra-surpasses-100m-arr-triples-130000123.html) | D |
| Above $100M | Run rate | December 2026 | Chief executive, [interview](https://tfir.io/cut-ai-inference-costs-deepinfra/) | E |

Between the two dates its tokens nearly doubled, from 22 to more than 40 trillion a week. (A post of 28 December still says 22.) The revenue figure did not move. It may simply be an old number. Or tokens and money have come apart, as Figure 7 suggests. Margin and profit are not disclosed.

## Compute

DeepInfra owns servers at eight sites in the United States. The buildings belong to operators. A ninth site, in Toronto, was announced in July 2026 for inference. In December Borisov said that all inference runs in the United States. So we do not know what Toronto does.

It pays with shares and loans. Borisov calls [debt](https://palebluenexus.com/transcripts/nikola-borisov.txt) "an important vehicle". No lender, sum or rate is public.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose DeepInfra |
|---|---|---|
| Parasail, ModelRun ([Modular](modular.md)) and dozens of young sellers | Lower prices on new models | A longer list, and a record of years |
| [Fireworks](fireworks-ai.md), [Baseten](baseten.md) | Speed, tuning, engineers | About half the price on some models |
| [Together AI](together-ai.md) | Training, clusters | Cheaper tokens and chips |
| The model's maker | First with new versions | Many makers behind one address |

No customer who has left and says so was found. On a marketplace leaving takes no announcement.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality, customer relationships and access to chips score 3. Capital, talent, lock-in and cost score 2. Data and open source score 1.](../../assets/charts/deepinfra-advantage.svg)

**Figure 10. A low-cost producer, with the weaknesses of one.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Cheap on some models, mid-table on others |
| Workflow lock-in | 2 | Several offers, all behind a standard interface; no tuning |
| Influence over open source | 1 | Takes much, gives little |
| Access to chips | 3 | Owns them; size unknown |
| Customer relationships | 3 | LiveKit gives its own demands and volume. Most customers come by themselves |
| Proprietary workload data | 1 | Keeps no prompts |
| Talent | 2 | Skilled in running machines cheaply |
| Neutrality | 3 | Any open model, NVIDIA chips only |
| Access to capital | 2 | $133M in all |

**Could a well-funded rival copy this in 12 months?** The software, yes. Its own machines, bought early and in part on credit, and the habit of running them with 30 people, less quickly.

**Verdict: temporary.** Low cost is a real advantage and the easiest one to compete away. Dozens of new sellers ask less already.

## Bull case, bear case

**Bull.** Tokens of open models become a commodity like memory chips. Then the producer with the lowest cost survives. DeepInfra owns its plant, keeps old machines busy and needs few people.

**Bear.** Prices fall faster than costs. In five months it cut the price of GLM-5.2 by 40%. Loans do not shrink when prices do.

**The fact that would settle it:** revenue for each chip-hour, against the $5.89 for which DeepInfra rents out the same chip.

The nearest semiconductor comparison is a maker of standard memory chips. The product is the same everywhere, buyers switch for a cent, and the lowest cost for each bit wins. There the lowest cost comes from the newest machines, so a memory maker must keep buying. DeepInfra's founder bets on the opposite, on old machines that stay busy. The comparison breaks on entry. A memory factory costs billions. A new token seller can start with rented chips and a free engine.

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
