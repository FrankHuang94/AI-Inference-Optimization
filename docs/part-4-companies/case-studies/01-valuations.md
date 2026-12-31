# How inference clouds reached very high valuations

**Type:** business case 4.6.1 · **Checked:** 2026-12-31 · **Question:** why are firms that sold a commodity in 2023 worth $88 billion together at the end of 2026, and what must come true? · **Reading time:** 7 minutes

## The short version

- **Five hosts went from $15 billion to $88 billion in one year:** Baseten, Fireworks, fal, Modal and Together, by their last funding rounds.
- **Most of the rise is sales.** Only at fal and Fireworks did investors also pay more for the same dollar of sales.
- **Investors price them like software firms.** At the rounds for which we know the sales they paid 15 dollars for one dollar a year. Listed firms that rent out chips get 5 to 8.
- **The price needs a lot of growth.** For a return of 25% a year these five values take twelve times today's sales within five years, by our simple model.
- **None of the five publishes a margin.** That is the one number on which the whole argument rests.

(Conflict note: Anthropic made the author of this page. Several investors in these hosts have also invested in Anthropic: among others Altimeter, Accel, Lightspeed, Sequoia, General Catalyst and NVIDIA. The [company pages](../deep-dives/baseten.md) name them one by one.)

## What happened

**In 2023 the goods were worth little.** Within seventeen days of August the price of a large open model fell from $3.00 to $1.00 for a million tokens ([page 4.0](../4.00-history.md)). Anybody could rent chips and download a free engine.

**Then four things changed.**

1. **Open models became good enough for paid work.** On Vercel's gateway their share of all tokens rose from [7% in December 2025 to 62% in November 2026](https://vercel.com/blog/the-state-of-production-ai-in-2026) (grade C).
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

Three cautions. Baseten's sales are from March and its value from June, so its true price was lower. Its newest value, $30 billion of December 2026, came without a sales figure. And where both halves come from the company itself, at Fireworks and Modal, the range is narrower: 14 to 18. Together's low price has a likely reason, and it is our reading: much of its business is renting out whole clusters. Its run rate comes from the press; the company itself speaks of orders.

## Checking the arithmetic

**First sum: where does the rise come from?** Value is sales times the price of a dollar of sales. So a rise can be split in two.

![Bars for five hosts. fal: value 48.3 times, sales 20 times, price of a dollar 2.41 times. Modal 14.3, 16.7, 0.86. Together 6.6, 40, 0.17. Fireworks 4.4, 3.6, 1.22. Baseten 2.6, 3, 0.87.](../../assets/charts/value-growth.svg)

**Figure 3. At three of five hosts a dollar of sales became cheaper.** Source: `data/calc/valuation_growth.csv`, 2024 to 2026. fal: 20 × 2.41 = 48.3. The periods differ.

**Second sum: is that much?** Together the five were worth $70.6 billion at those rounds, with run rates of $4.6 billion. That is 15.3 dollars for one.

![Bar chart of dollars paid for one dollar of yearly sales. Cloudflare 47.5, Cerebras 25.2, Snowflake 15.6, the five hosts 15.3, Datadog 14.4, Nebius 8.3, DigitalOcean 7.7, CoreWeave 5.0.](../../assets/charts/value-listed.svg)

**Figure 4. The same price as Snowflake and Datadog, twice to three times that of chip rental.** Source: company reports and share prices of 30 December 2026, `data/calc/valuation_listed.csv`.

The stock market has cooled. From 1 July to 30 December 2026 CoreWeave lost 37%, DigitalOcean 45%, Cerebras 48% and Nebius 62%. In the same half-year the values of Baseten, fal and Modal at least doubled in private rounds. Growth explains part of the gap. The five multiplied their sales, while Snowflake and Datadog grew by about a third.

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
- **What the largest customers bring.** At Fireworks one large customer [left within months](../deep-dives/fireworks-ai.md).
- **The special rights of the newest shares.** Such rights can make a headline value higher than what the old shares would fetch.
- **The basis of the forecasts.** One investor expects spending on running models to reach [over $3 trillion by 2030](https://www.blackbird.vc/blog/baseten-the-whole-game) and names no source. Another says it will be ["the largest market in the world"](https://apoorv03.com/p/why-we-are-doubling-down-on-baseten).

## The lesson

The hosts did not become valuable because running a model stopped being a commodity. The [price war](05-price-war.md) goes on. They became valuable because demand grew faster than prices fell, and because they sold more than tokens.

The price assumes that two things last: growth, and a margin like that of software. The first has been shown for one or two years. The second has been claimed by nobody in public and shown by nobody. The audited books of [SiliconFlow](../deep-dives/siliconflow.md), a Chinese seller of tokens, show the opposite for 2025.

The nearest semiconductor comparison is a design house without a factory. It is worth more for each dollar of sales than the factory, because its margin is higher and it owns no machines. The comparison breaks on the product. A chip design belongs to its owner for years. An open model belongs to everybody.

## Related pages

- [Baseten](../deep-dives/baseten.md), [Fireworks AI](../deep-dives/fireworks-ai.md), [Together AI](../deep-dives/together-ai.md), [Modal](../deep-dives/modal.md), [fal](../deep-dives/fal.md)
- [Three hosts side by side](../comparisons/01-baseten-fireworks-together.md), [a price war](05-price-war.md), [how the industry formed](../4.00-history.md)

## Sources

- [A] SiliconFlow, draft prospectus (2026-06-30). <https://www1.hkexnews.hk/app/sehk/2026/108701/documents/sehk26063002928.pdf>
- [C] Accel (2026-10-14). Investment in Modal. <https://www.accel.com/news/our-investment-in-modal>
- [C] Blackbird (2026-06-23). Investment in Baseten. <https://www.blackbird.vc/blog/baseten-the-whole-game>
- [C] Vercel (2026-12-09). AI in use, 2026. <https://vercel.com/blog/the-state-of-production-ai-in-2026>
- [D] CoreWeave, third quarter of 2026, copy of the release. <https://investingnews.com/coreweave-reports-strong-third-quarter-2026-results/>
- Rounds and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
