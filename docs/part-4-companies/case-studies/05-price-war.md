# A price war

**Type:** business case 4.6.5 · **Checked:** 2026-12-31 · **Question:** what happens to companies when dozens of them sell the same open model? · **Reading time:** 7 minutes

## The short version

- **Of fourteen sellers of 2023, three have done the same thing on their own without a break:** Fireworks, Together and DeepInfra. Five were bought later or emptied by a license, a sixth belonged to Databricks already. Two left the trade and came back in 2026.
- **We found nobody who names the price as the reason.** The cheapest that took money lives, and so does the dearest.
- **Four Chinese sellers have opened their books, and they disagree.** Of 100 yuan of sales *through its interface* Zhipu kept 76 in 2022, lost 12 after the price cuts of 2024 and kept 25 in the first half of 2026. SiliconFlow's cloud spent 219 for every 100 that it took in during 2025. MiniMax's platform kept 69 in nine months of 2025.
- **The newest round is the largest:** 48 sellers of one model in December 2026, at prices that lie 44 times apart for one call of an agent.
- **The price list does not decide who earns. The chip does.** By our calculation one full hour of a newer chip brings $17 at the maker's price in its cheap hours and $34 in its dear ones. An older chip brings $1.40 and $2.81, at the same speed for the user.

(Conflict note: Anthropic made the author of this page. Its own models are closed and are not part of this price war. It shares investors with several of the sellers named here. Amazon, owner of one of the fourteen sellers, holds a part of Anthropic and resells Claude. DeepInfra [resells Claude](../deep-dives/deepinfra.md), too. The coding sessions of the benchmark InferenceX, used below, are recorded from Claude Code, a tool of Anthropic. Another model answered them.)

## What happened

**Round one, December 2023.** On 11 December the French firm Mistral presented its open model Mixtral. A week later eight sellers offered it, from $1.96 for a million written tokens down to nothing ([page 4.0](../4.00-history.md) has the chart). We looked up what became of them, and of everybody else who sold the largest Llama 2 model to the public by one of three lists: a [price comparison](https://arjunbansal.substack.com/p/which-llama-2-inference-api-should-i-use) of October 2023, a [speed test](https://raw.githubusercontent.com/ray-project/llmperf-leaderboard/main/README.md) of December, and a [price file](https://raw.githubusercontent.com/BerriAI/litellm/cc873ba9385c06c53b38492483e296e6895ba6f1/model_prices_and_context_window.json) of January 2024.

![Fourteen sellers by what became of them. Independent and still selling others' models: Fireworks, Together, DeepInfra. Maker that now also sells others' models: Mistral. Part of a cloud: Amazon Bedrock. Bought or emptied by a license: Groq, Lepton, OctoAI, Replicate, OpenRouter, and MosaicML before it began. Left from 2024 on and came back in 2026: Perplexity, Anyscale. No sign of life: neets.ai.](../../assets/svg/pricewar-sellers.svg)

**Figure 1. NVIDIA alone took three of the fourteen.** Source: `data/calc/price_war_sellers.csv`, from three lists of October 2023 to January 2024.

The three that remain raised $3.1 billion after that week. Fireworks added training, Together clusters of chips, DeepInfra machines of its own. Nobody sells the two models of 2023 on the marketplace OpenRouter any more.

**Round two, China, May 2024.** On 6 May the maker DeepSeek asked 1 yuan for a million tokens read, about 14 cents. Within sixteen days Zhipu cut a price by 80%, Alibaba Cloud one by 97%, and Baidu gave small models away ([press](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray), grade E). One firm refused at first: 01.AI stayed at 20 yuan in May. In October it asked [0.99](https://www.bjnews.com.cn/detail/1729084422168236.html) for its new top model (grade E).

![Bar chart of the gross margin of Zhipu's interface business: 76.1% in 2022, 31.0% in 2023, 28.6% in the first half of 2024, minus 11.7% in the second half, minus 0.4% in the first half of 2025, 22.4% in the second half and 24.6% in the first half of 2026.](../../assets/charts/pricewar-margin.svg)

**Figure 2. The margin came back above zero, not to where it was.** Source: [prospectus](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1230/2025123000017.pdf) and [annual results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101549.pdf) of Zhipu, today Z.ai, 2025 and 2026, grade A.

The company [names the reason itself](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1230/2025123000017.pdf): competition and its own price cuts. For the way back it names better software, larger scale, and higher prices.

**Three other sets of books tell other stories.** Gross margin is what is left of 100 of sales after the direct costs (`data/calc/market_margins.csv`):

| Seller | Whose models | Then | Later | Grade |
|---|---|---|---|---|
| Zhipu, interface | Its own | 31.0 in 2023 | 24.6 in the first half of 2026 | A |
| MiniMax, open platform (text, voice and video) | Its own | 62.3 in nine months of 2024 | 69.4 in nine months of 2025 | A |
| SiliconFlow, public cloud | Those of others | Minus 271.6 in 2024 | Minus 119.0 in 2025 | A |
| PPIO, cloud on idle chips | Those of others | Not given | Minus 10.7 in 2025 | E |

The two that sell models of others, as this page is about, paid more for computing than they took in. The two makers kept a part, before research and staff. MiniMax's newer report gives only the whole firm: 17.9 in the first half of 2026. As whole firms [Zhipu](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0831/2026083101539.pdf) and [MiniMax](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0826/2026082600680.pdf) lost 2.2 and 3.1 times their sales in the first half of 2026.

**Round three, December 2026.** On 14 December DeepSeek published a new version of its small model, V4.1 Flash 1214. Seventeen days later 48 sellers offered it. To compare them we price one call of a coding agent: 94,000 tokens read, 91% of them already stored, and 1,000 written.

![Dot chart of 71 offers of one model. Baidu is cheapest at 0.04 cents for an agent's call, Inferact's fast lane dearest at 1.85 cents and 791 tokens a second. The largest dots, Together's spare capacity and Morph, lie between 0.1 and 0.25 cents. The maker asks 0.43 cents in its dear hours.](../../assets/charts/pricewar-offers.svg)

**Figure 3. Most of the crowd undercuts the maker.** Source: [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214), 31 December 2026, `data/calc/price_round_offers.csv` and `price_round_summary.csv`. Two sellers ask less there than on their own list, Perplexity 0.35 and Cloudflare 0.4 times as much for one call of an agent (`price_two_doors.csv`).

## The numbers

| | December 2023, Mixtral | December 2026, V4.1 Flash 1214 |
|---|---|---|
| Sellers found | 8 after a week | 48 after 17 days |
| Dearest divided by cheapest | 7.3, for written tokens, free offer left out | 44 for an agent's call; 22 without the fast lanes |
| Who undercuts the maker | All seven others | 55 of 71 offers in its dear hours, 43 in its cheap ones |
| Discounts | One seller gave it away | 13 offers, 20% to 80% off |

Half of all requests go to offers at 0.14 cents a call or less. The dearest quarter gets 3.5%. For 30 of the 71 offers the seller does not say in which number format the model runs.

![Line chart of the middle price of four open models from October to December 2026, first week 100. V4.1 Flash 1214 stands at 99 after seventeen days, GLM-5.3-Flash falls to 86, V4.1 Flash to 73, V4.1 Flash 1017 to 51.](../../assets/charts/pricewar-weekly.svg)

**Figure 4. Three of four models got cheaper within weeks. The newest one began cheap.** Its middle offer started at 40% of the maker's price in the dear hours and stands where it began. Source: price histories on OpenRouter, October to December 2026, `data/calc/price_weekly.csv`.

## Checking the arithmetic

**Can anybody earn at these prices?** We put three public things together. The first is the list price of each of the 72 offers on the shelf that morning, with or without traffic. The second is the work of a chip in the benchmark [InferenceX](https://inferencex.semianalysis.com), with recorded coding sessions and the free engine vLLM. The third is the rent of the chip at one seller, [DeepInfra](../deep-dives/deepinfra.md).

![Two bar charts of the income of one full chip-hour at 72 offers. On a B200, rented at $4.89, 70 offers bring more than the rent, and the maker's price brings $17.25. On an H200, rented at $3.49, only 11 do, and the maker's price brings $1.40.](../../assets/charts/pricewar-income.svg)

**Figure 5. At the same price and the same speed of writing the newer chip earns twelve times as much.** Source: our calculation, `scripts/calc/price_war.py`, December 2026.

Six days later other free programs did a little more on the same B200 ([page 5.1](../../part-5-economics/5.1-cost-per-token.md)).

| One hour of one chip. Nine of ten users get about 150 tokens a second or more | B200 | H200 |
|---|---|---|
| Test | 8 chips, a test build of vLLM, 17 December | 8 chips, vLLM 0.35.0, 12 December |
| First word, middle user | 1.7 seconds | 0.14 seconds |
| Tokens handled in a second, cached ones included | 374,000 | 30,000 |
| Income at the maker's price in its cheap hours | $17.25 | $1.40 |
| The same in its dear hours, twice the price | $34.50 | $2.81 |
| Rent | $4.89 | $3.49 |
| Share of the hour in which the chip must be busy, cheap hours | 28% | More than 100% |

Both chips are priced with one text, the mix of the B200 test. (The older one was tested with a little more stored text. With that it would bring $1.07.) The newer chip costs 1.4 times as much to rent and does 12 times the work. It can calculate with 4-bit numbers, and the older one cannot. The gap depends on the speed. If a third less speed is enough, 104 tokens a second (on 4 chips), the older chip does nearly twice as much and brings $2.61 and $5.22. Then it covers its rent in the dear hours.

**What the sum leaves out:** idle hours, staff, network, failed requests, discounts and the fee of the marketplace. The test keeps the chip full and has more cached text than real traffic. And the older chip was probably tuned less. So $17 is no profit. But a seller with full new chips can earn at prices that ruin a seller with old or idle ones.

## What was not disclosed

- The cost of a token at any American seller. None has published one.
- Why Anyscale stopped in August 2024 and Perplexity between May 2024 and August 2025, and why both came back in 2026.
- How long the discounts run.

## The lesson

**Those who lasted had something beside the token.** (Our reading.) Fireworks trains models, Together rents out clusters, DeepInfra owns its machines. Groq had chips of its own and was emptied all the same.

The second lesson is about time (our reading). In 2023 price alone did not decide who lasted. A seller needs the newest chip, a good engine and a full house, and must win all three again with each new generation.

The nearest semiconductor comparison is memory chips. Many factories make the same good, prices fall below cost in bad years, and the maker with the newest plant survives. The comparison breaks on the way in. A memory plant costs billions and takes years. A seller of tokens can rent the newest chip tomorrow, and leave it again next month.

## Related pages

- [How the industry formed](../4.00-history.md), with the price chart of 2023
- [OpenRouter](../deep-dives/openrouter.md), the shop in which the third round takes place
- [DeepInfra](../deep-dives/deepinfra.md) and [Baseten, Fireworks and Together compared](../comparisons/01-baseten-fireworks-together.md)
- [SiliconFlow](../deep-dives/siliconflow.md), a token seller with public books
- [5.2 Prices over time](../../part-5-economics/5.2-prices.md)

## Sources

- [A] Zhipu, prospectus (2025-12-30), pages 254 to 266. <https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1230/2025123000017.pdf>
- [A] Zhipu, annual results (2026-03-31). <https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101549.pdf>
- [A] OpenRouter, page of the model (2026-12-31). <https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214>
- [A] InferenceX, runs of 12 and 17 December 2026; rows in `data/curves.csv`. <https://inferencex.semianalysis.com>
- [E] SemiAnalysis (2023-12-18). Prices of Mixtral. <https://newsletter.semianalysis.com/p/inference-race-to-the-bottom-make>
- [E] KrASIA (2024-05). The price cuts in China. <https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray>
- The fourteen sellers, with a link for each: `data/calc/price_war_sellers.csv`
