# 4.5.1 Baseten, Fireworks and Together

**Type:** comparison 4.5.1 · **Checked:** 2026-12-31 · **Question:** three companies sell answers of the same open models. What is the difference? · **Reading time:** 8 minutes

## The short version

- **For the standard service there is little to choose.** Of eight models that all three sell, four cost exactly the same everywhere. No host is ahead for speed on every model.
- **The differences lie around the tokens.** Baseten sells engineers, Fireworks speed classes. Together stresses research and rents out bare clusters as well.
- **Buyers know it.** 43 of 156 companies that name one of the three in their public lists of suppliers name at least two.
- **All three had a security problem in 2026.** They differ in what was taken, and in who told the customers: at Baseten the finder did, not the host.

(Conflict note: Anthropic made the author of this page. All three hosts share investors with Anthropic; the page of each company names them. All three sell open models as a cheaper choice than Anthropic's Claude.)

## Side by side

| | [Baseten](../deep-dives/baseten.md) | [Fireworks](../deep-dives/fireworks-ai.md) | [Together](../deep-dives/together-ai.md) |
|---|---|---|---|
| Engine | Tuned versions of vLLM, SGLang and TensorRT-LLM | Its own, closed | Its own, closed; open ones for some customers |
| What it stresses | Engineers who work with the customer's team | Five prices for one model, by patience | Research. The only one of the three that also rents out bare clusters |
| Chips by the hour | Middle | Dearest or level | Cheapest |
| Makers of chips in production | NVIDIA | NVIDIA, AMD | NVIDIA |
| Training of a customer's model | Yes | Yes | Yes |
| In the customer's own cloud account | Yes | Yes | Yes |
| Last value | $26B and $30B, December 2026 | $17.5B, July 2026 | $8.3B, July 2026 |
| Its own word on revenue | No dollar figure | Above $1B, run rate, July 2026 | Above $1.15B, *bookings*, July 2026 |

A *run rate* is one month times twelve. *Bookings* are orders signed. The two cannot be compared, and Baseten names neither. So nobody outside can say which of the three is the largest. Fireworks' two figures are also older than its break-ins. One customer that left since, Cursor, had brought [about half](https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html) of its revenue as of 2025 (CNBC, grade E). Its chief executive said in the same report that it was much more diversified by then.

![Table of eight models at three hosts. Four cost the same everywhere. Two DeepSeek versions differ by 2%. For one call of an agent GLM-5.3 is cheapest at Baseten, and DeepSeek V4.1 Flash 1214 at Fireworks. The dearest of the three asks 36% and 67% more.](../../assets/svg/hosts-bill.svg)

**Figure 1. For an agent, two models out of eight are worth a look at the price list.** One call: 94,000 tokens in, nine tenths of them read before. For a short chat GLM-5.3 is cheapest at Together, by 10%. *1214* is DeepSeek's version of 14 December, *1017* the one before it. Source: price pages, 29 and 30 December 2026, `data/calc/host_bill.csv`.

**Why the same price?** Each of the three mostly copies the list of the model's maker. The gaps come from *cached* text, text that the host has read before. An agent sends nine tenths of its text again. For GLM-5.3 a million cached tokens cost 14 cents at Baseten, 23 at Together and 26 at Fireworks.

Even *training* follows one list. Baseten and Fireworks sell it for three models in common. For two of them Baseten asks exactly Fireworks' price less a discount of 20%. For the third, GLM-5.3-Flash, Baseten's list asks less than a quarter of Fireworks' price for text and half for the learning step. Until 7 January 2027 Fireworks trains it for nothing (`data/calc/training_prices.csv`).

![Dot chart of four chips. H100: Together $5.49, Baseten $6.50, Fireworks $8.00. B200: $9.29, $9.98, $13.00. B300: $11.49, $15.00, $15.00. GB300: $15.79, $19.00, $20.00.](../../assets/charts/hosts-chips.svg)

**Figure 2. The hourly price of a chip is where they really differ.** Source: price pages, 29 December 2026, `data/gpu_prices.csv`.

## What the tests say

![Dot chart of speed ranks on five models. DeepSeek V4.1 Flash, 29 offers: Together 14th, Fireworks 19th, Baseten 20th; fast tiers Fireworks 3rd, Baseten 4th, Together 5th. GLM-5.3-Flash, 22 offers: Together 6th, Baseten 10th, Fireworks 17th; fast tier of Fireworks 3rd. Kimi K3.1 Pro, 22 offers: Baseten 14th, Fireworks 16th, Together 19th; fast tier of Fireworks 2nd. GLM-5.4, 21 offers: Fireworks 9th, Baseten 16th. Nemotron 3.5 Super VL, 9 offers: Baseten 2nd, Together 4th.](../../assets/charts/hosts-ranks.svg)

**Figure 3. The order changes with the model. A place near the front costs extra.** Source: [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers), 30 December 2026; ranks are our count, grade B.

| Test | Baseten | Fireworks | Together | Grade |
|---|---|---|---|---|
| [600 easy questions](https://openbenchmarks.com/inference), typical wait, September 2026 | **0.33 s**, 1st of 10 | 1.95 s, 10th | 0.61 s, 3rd | B |
| The same test, slowest 1% | **3.2 s** | 10.5 s | 12.4 s | B |
| The same test, answers right | 95.8% | **99.5%** | 98.5% | B |
| [Hard questions](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), one model that all three sold, points behind the best seller, December 2025 | 4.7, through a marketplace | 1.1, own service | **0.1**, own service | B |
| [Orders to tools](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md) in the right form, Kimi K3.1 Pro, late 2026, test by the model's maker | 98.0% | 98.6% | **99.8%** | C |
| [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214), half an hour on 31 December 2026, one model, 71 offers | Best tier 12th by speed, cheapest 58th by price | **3rd** by speed, **3rd** by price, with two different tiers | 13th by speed, 10th by price (level with three others), with two different tiers | B, the price A |

In the first test Baseten was quickest and had the fewest right answers of the three. Together leads with hard questions and orders to tools, by little. On hard questions a gap below about four points [means nothing certain](../../part-2-techniques/case-studies/10-same-model-different-answers.md). With orders to tools all three are above the maker's own 97.2%. The one large gap is in the first test: Fireworks took about six times as long as Baseten for a typical short answer. That is one model in one test.

**Trust.** A customer hands over prompts, data and sometimes a model. (Rows: `data/calc/hosts_trust.csv`.)

| Host | What happened in 2026 | Was customer data taken? |
|---|---|---|
| Baseten | A weakness, no known break-in. In July a security firm that wanted to become a customer [found a key](https://www.strix.ai/blog/baseten-harbor-github-pat-takeover) of March 2023 in a public program file. It gave full rights to Baseten's main code and to private code made for single customers. The hole was closed within a day. The finder told the public, seven weeks later | None that is known. We found no public word on whether others had used the key |
| Fireworks | [Two break-ins](https://fireworks.ai/security/bulletins), from August to October. Fireworks told it itself and had to correct its first bulletin | Yes, from some customers, and billing data of all |
| Together | Stored prompts of June and July [stolen](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026), after an AI coding agent had put a key into public code. Together told it itself, after a security firm's bait had been used | Yes. How many customers is not stated |

## Which one for which job

Our reading, from public facts of December 2026. Large customers negotiate, and we do not see their prices.

| The job | Look first at | Because |
|---|---|---|
| Agents on GLM-5.3 | Baseten | Cached text costs about half as much as at Fireworks |
| Agents on the newest DeepSeek Flash | Fireworks | Cheapest of the three by more than a third |
| Answers must come fast, whatever they cost | Fireworks | 2nd or 3rd on three models, two of them still a preview and the dearest of 22 offers. The others have one fast tier each in the test, 4th and 5th |
| A model of your own, and nobody to run it | Baseten | Engineers who move in are its main offer. Zed and Harvey describe the work in their own words. Harvey does so for Fireworks, too |
| Chips by the hour, or a whole cluster | Together | Lowest list prices. But a tester [rated its clusters down](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard) twice, mainly for reliability, and says that they are not its main business |
| Not only NVIDIA chips | Fireworks | AMD in production since 2024 |
| No special wish | Any, and a second one beside it | Same model, same price, same interface |

![Stacked bars. Of 94 companies that name Baseten 54 name only it, 32 one other, 8 both. Fireworks: 49, 28 and 8 of 85. Together: 10, 10 and 8 of 28.](../../assets/charts/hosts-customers.svg)

**Figure 4. Together shares two thirds of its named customers with the other two.** Source: [Third Party Index](https://thirdpartyindex.com/vendors/baseten), 31 December 2026, our count, `data/calc/host_customers.csv`.

## What would change this answer

- **A margin.** None of the three has published one. If one host earned money at these prices and another did not, the equal price list would not last.
- **Chips of their own.** In December 2026 Fireworks said that it wants to own some from January 2027. Then its cost no longer follows the rental market, for better or worse.
- **A price below the maker's.** As long as all copy the same list, the sellers compete with speed classes, discounts and people. [DeepInfra](../deep-dives/deepinfra.md) already asks less for several models.
- **Another break-in.** Two well-known customers [left Fireworks](../deep-dives/fireworks-ai.md#customers) within about two weeks. At a host with a standard interface that is all the time it takes.

The nearest semiconductor comparison is three assembly houses that package the same chip. The buyer keeps two of them qualified and splits the orders. The comparison breaks on the test. A packaged chip is measured before it is paid for. A buyer of tokens seldom checks whether two hosts give the same answers.

## Related pages

- [Baseten](../deep-dives/baseten.md), [Fireworks AI](../deep-dives/fireworks-ai.md), [Together AI](../deep-dives/together-ai.md), [DeepInfra](../deep-dives/deepinfra.md)
- [Same model, different answers](../../part-2-techniques/case-studies/10-same-model-different-answers.md)
- [Private engines against open ones](04-private-vs-open-engines.md)
- [5.4 Business models](../../part-5-economics/5.4-business-models.md)

## Sources

- [B] Price pages of the three hosts, 29 to 31 December 2026: [Baseten](https://www.baseten.co/pricing/), [Fireworks](https://fireworks.ai/pricing), [Together](https://www.together.ai/pricing). Rows in `data/prices.csv` and `data/gpu_prices.csv`.
- [C] Strix (2026-09-01). The key at Baseten. <https://www.strix.ai/blog/baseten-harbor-github-pat-takeover>
- [C] Fireworks, security bulletins, October and November 2026. <https://fireworks.ai/security/bulletins>
- [C] Together AI (2026-11-21). Stolen prompts. <https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026>
- [B] Third Party Index, suppliers named by companies, 31 December 2026. <https://thirdpartyindex.com/vendors/baseten>
- Scores and evidence for each host: `data/calc/advantage_scores.csv`; the outside tests: `data/calc/outside_tests.csv`.
