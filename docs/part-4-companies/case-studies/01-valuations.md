# 4.6.1 How inference clouds reached very high valuations

**Type:** business case 4.6.1 · **Checked:** 2026-12-31 · **Question:** why are firms that few had heard of in 2023 worth $88 billion together at the end of 2026, and what must come true? · **Reading time:** 9 minutes

## The short version

- **Five hosts went from $15 billion to $88 billion in one year:** Baseten, Fireworks, fal, Modal and Together, by the highest price of their last funding rounds.
- **Most of the rise is sales.** In the last year only Fireworks' investors paid more for the same dollar of sales.
- **Investors price them like software firms.** At the rounds for which we know the sales they paid 15 dollars for one dollar a year, 18 without Together. Listed firms that rent out chips get 5 to 8.
- **The price needs a lot of growth.** At the rounds for which we know the sales, $71 billion together, the price takes twelve times those sales within five years, by our simple model. At $88 billion it takes $67 billion a year.
- **None of the five publishes a margin.** Outside estimates give 45% for Together and 50% for Fireworks (grade E). Snowflake and Datadog keep 66% and 80%.

(Conflict note: Anthropic made the author of this page. Several investors in these hosts have also invested in Anthropic: among others Altimeter, Accel, Lightspeed, Sequoia, General Catalyst and NVIDIA. Users of two Anthropic products can run their work in the rooms of Modal, and pay Modal for it. The [company pages](../deep-dives/baseten.md) name them one by one.)

## What happened

**In 2023 the goods were worth little.** On 11 August one seller asked $3.00 for a million tokens of a large open model. Seventeen days later another asked $1.00 ([page 4.0](../4.00-history.md)). Anybody could rent chips and download a free engine.

**Then four things changed.**

1. **Open models became good enough for paid work.** On Vercel's gateway their share of all tokens rose from [7% in December 2025](https://vercel.com/blog/the-state-of-production-ai-in-2026) to over 75% in September 2026 and stood at 62% in November (grade C).
2. **Agents came.** They work in many steps and send far more text. On OpenRouter they have sent [more tokens than people](https://openrouter.ai/state-of-ai/2026) since February 2026.
3. **The goods changed.** Hosts now sell private machines, training and closed rooms for agents. At Modal the rooms alone bring [$300 million](https://www.accel.com/news/our-investment-in-modal) of a yearly run rate of $1 billion (its investor, grade C). A run rate is one month times twelve.
4. **Sales multiplied within months**, and the next round followed each time.

![Line chart of the value of five hosts after each round. Baseten rises from $200 million in March 2024 to $30 billion in December 2026, Fireworks to $17.5 billion, fal to $16 billion, Modal to $15.8 billion, Together to $8.3 billion.](../../assets/charts/value-rounds.svg)

**Figure 1. Together led until autumn 2025 and is last now.** Source: `data/funding.csv`, 2024 to 2026, grades C to E.

## The numbers

![Line chart of value divided by yearly run rate. Together falls from 42 to 6.9. Since autumn 2025 the other four lie between 14 and 25: Baseten 21.7, fal 20, Fireworks 17.5, Modal 15.8 at the last round with known sales.](../../assets/charts/value-multiples.svg)

**Figure 2. The price of a dollar of sales has been fairly stable for a year.** Source: `data/calc/valuation_multiples.csv`, rounds of March 2024 to November 2026, grades D and E.

| Host, last round with known sales | Value | Run rate near that date | Dollars for one dollar | Grade |
|---|---|---|---|---|
| Fireworks, July 2026 | $17.5B | Above $1.0B | 17.5 | D |
| Modal, October 2026 | $15.75B | Above $1.0B | 15.8 | D |
| fal, November 2026 | $16B | Above $0.8B | 20 | E |
| Baseten, June 2026 | $13B | $0.6B, in March | 21.7 | E |
| Together, July 2026 | $8.3B | $1.2B | 6.9 | E |

Four cautions. Baseten's sales are from March and its value from June, so its true price was lower. The same holds for fal: its sales figure has no month, only "earlier this year". Baseten's newest value, $30 billion of December 2026, came without a sales figure. The firm says that its sales tripled since June, while the value rose 2.3 times. And where both halves come from the company itself, at Fireworks and Modal, the range is narrower: 14 to 18. Together's low price has a likely reason, and it is our reading: much of its business is renting out whole clusters. Its run rate comes from the press; the company itself speaks of orders.

**The headline is the higher of two prices.** Baseten sold a part of its new shares at [$26 billion and a part at $30 billion](https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/), and in June at $11 and $13 billion. How much at which price is not public. fal and Modal did the same this year (`data/funding.csv`, grades A and E).

## Checking the arithmetic

**First sum: where does the rise come from?** Value is sales times the price of a dollar of sales. So a rise can be split in two.

![Bars for five hosts. Modal: value 14.3 times, sales 16.7 times, price of a dollar 0.86 times. Fireworks 4.4, 3.6, 1.22. fal 3.6, 4, 0.89. Baseten 2.6, 3, 0.87. Together 2.5, 12, 0.21.](../../assets/charts/value-growth.svg)

**Figure 3. At four of five hosts a dollar of sales became cheaper within about a year.** Source: `data/calc/valuation_growth.csv`, 2025 and 2026. fal: 4 × 0.89 = 3.6. The periods run from five months at Baseten to seventeen at Together. At fal the price of a dollar had more than doubled in the year before, from 8 to 22.

**Second sum: is that much?** Together the five were worth $70.6 billion at those rounds, with run rates of $4.6 billion. That is 15.3 dollars for one.

![Bar chart of dollars paid for one dollar of yearly sales. Cloudflare 47.5, Cerebras 25.2, Snowflake 15.6, the five hosts 15.3, Datadog 14.4, Nebius 8.3, DigitalOcean 7.7, CoreWeave 5.0.](../../assets/charts/value-listed.svg)

**Figure 4. The same price as Snowflake and Datadog, twice to three times that of chip rental.** Source: company reports and share prices of 30 December 2026, `data/calc/valuation_listed.csv`. The two sides are not measured alike. For the listed firms debt is added, cash taken off, and the last quarter counted four times. For the hosts it is the plain value and one month times twelve.

**In our table of seven the prices turned from chips to software.** From 1 July to 30 December 2026 the shares of the four firms with chips and clouds fell: CoreWeave 37%, DigitalOcean 45%, Cerebras 48%, Nebius 62%. Two of them had more than doubled their sales. Of the three software firms Cloudflare rose 69% and Snowflake 17%, Datadog fell 23%. In the same half-year the values of Baseten, fal and Modal at least doubled in private rounds.

**Third sum: why does it matter which of the two they are?** A cloud shows what chips do to a dollar of sales.

![One dollar of sales at CoreWeave in the third quarter of 2026: 52 cents for wear of chips and machines, 43 for everything else, 6 left before interest.](../../assets/charts/value-dollar.svg)

**Figure 5. Interest takes 23 cents more, so CoreWeave loses 19 cents on each dollar.** Source: [CoreWeave](https://investingnews.com/coreweave-reports-strong-third-quarter-2026-results/), November 2026, grade D. Figures are rounded; taxes and other lines make up the rest.

The hosts rent most of their chips, so this bill reaches them inside the rent. They can earn more than a cloud only if their software gets more work out of a chip than the customer could, or if customers pay for not having to care.

**Fourth sum: what must come true?** An investor who wants 25% a year for five years needs 3.05 times the money. We assume that a grown-up firm is worth 20 times its operating profit and keeps 20 cents of each dollar. For Modal: $15.75B × 3.05 = $48B; divided by 20 that is a profit of $2.4B; divided by 0.2 it takes sales of $12.0B a year. That is twelve times today's.

![Dot chart of sales needed in five years at a margin of 20%: Baseten 22.9 billion dollars, Fireworks 13.4, fal 12.2, Modal 12.0, Together 6.3. Last known run rates: 0.6, 1, 0.8, 1 and 1.2.](../../assets/charts/value-needs.svg)

**Figure 6. With half the margin it takes twice the sales.** Source: our model, `scripts/calc/valuations.py`, December 2026. No forecast.

At the values of the table all five together need $54 billion a year by about 2031, or 64% more each year. For scale: Anthropic alone reported [$17.0 billion](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm) for the third quarter of 2026, with sales through clouds counted in full. Four such quarters are $68 billion. So the sum is large but not absurd. It asks that five hosts of open models together become four fifths as large as one leading AI lab is today.

## What was not disclosed

- **Margin, profit and loss** of all five.
- **What the largest customers bring.** At Fireworks two well-known customers [left within about two weeks](../deep-dives/fireworks-ai.md). One of them had brought about half of the revenue of 2025 (press, grade E).
- **The special rights of the newest shares.** Such rights can make a headline value higher than what the old shares would fetch.
- **The basis of the forecasts.** One investor expects spending on running models to reach [over $3 trillion by 2030](https://www.blackbird.vc/blog/baseten-the-whole-game) and names no source. Another says it will be ["the largest market in the world"](https://apoorv03.com/p/why-we-are-doubling-down-on-baseten).

## The lesson

The hosts did not become valuable because running a model stopped being a commodity. The [price war](05-price-war.md) goes on. By our reading they became valuable because demand grew faster than prices fell, and because most of them sold more than tokens.

The price assumes that two things last: growth, and a margin like that of software. The first has been shown for one or two years. The second has been shown by nobody. Fireworks is said to [aim at 60%](https://sacra.com/c/fireworks-ai/), which would still be below Snowflake (grade E). People who know the books call the margins of the whole field [thin](https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/) (press, grade E). The audited books of [SiliconFlow](../deep-dives/siliconflow.md), a Chinese seller of tokens, show the opposite for 2025.

The nearest semiconductor comparison is a design house without a factory. It is worth more for each dollar of sales than the factory, because its margin is higher and it owns no machines. The comparison breaks on the product. A chip design belongs to its owner for years. An open model belongs to everybody.

## Related pages

- [Baseten](../deep-dives/baseten.md), [Fireworks AI](../deep-dives/fireworks-ai.md), [Together AI](../deep-dives/together-ai.md), [Modal](../deep-dives/modal.md), [fal](../deep-dives/fal.md)
- [Three hosts side by side](../comparisons/01-baseten-fireworks-together.md), [a price war](05-price-war.md), [how the industry formed](../4.00-history.md)
- [5.3 Where the margin goes](../../part-5-economics/5.3-margins.md)

## Sources

- [A] SiliconFlow, draft prospectus (2026-06-30). <https://www1.hkexnews.hk/app/sehk/2026/108701/documents/sehk26063002928.pdf>
- [C] Accel (2026-10-14). Investment in Modal. <https://www.accel.com/news/our-investment-in-modal>
- [C] Blackbird (2026-06-23). Investment in Baseten. <https://www.blackbird.vc/blog/baseten-the-whole-game>
- [E] SiliconANGLE (2026-11-03). fal's round, and margins. <https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/>
- [E] Sacra. Fireworks AI. <https://sacra.com/c/fireworks-ai/>
- [C] Vercel (2026-12-09). AI in use, 2026. <https://vercel.com/blog/the-state-of-production-ai-in-2026>
- [D] CoreWeave, third quarter of 2026, copy of the release. <https://investingnews.com/coreweave-reports-strong-third-quarter-2026-results/>
- Rounds and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
