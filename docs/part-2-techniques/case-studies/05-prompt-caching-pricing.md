# 2.19.5 Prompt caching at API providers: how a systems trick became a price

**Type:** case study 2.19.5 · **Checked:** 2026-12-30 · **Main sources:** the sellers' price pages, grade A to B; the cost of serving is our estimate, grade E · **Reading time:** 9 minutes

> Anthropic is one of the sellers here. It also made the author of this page.

## The short version

- In 2024 five sellers began to charge less for text that their model had read before. At the end of 2026 a cached token costs **between 2% and about 50% of a new one**. One seller, Cerebras, gives no discount.
- The discount has turned into a storage product. Reading old text got cheaper. **Storing it costs extra** at Anthropic since 2024, at OpenAI since July 2026, and at Google from January 2027.
- Storing for a few minutes pays after one reuse. Storing for an hour or more needs two.
- **List prices no longer rank the sellers.** At 95% reuse, a model with a list price of $1.40 costs more for its input than one with $2.00.
- By our estimate, the cached line alone would pay for the chips at full load, for the open models where it can be checked.

[Card 2.3](../cards/2.03-prefix-caching.md) explains the mechanism, and [story 2.18.7](../breakthroughs/07-radixattention.md) tells who came first. This page is about money.

## The organization and its workload

The "organization" here is a market: some twenty companies that sell access to models by the token. The workload that made this price matter is the coding agent. It sends its whole history with every step, and nine tenths of it is old ([case 2.19.6](06-coding-agent-traffic.md)). On one marketplace the cached share of paid input grew from 28% to 85% in 2026.

## The constraint

Notes on old text must be kept somewhere, and memory is dear. If the seller keeps everything, it runs out of room. If it drops everything, it reads the same text again and again. And it cannot know which customer will come back.

A price can solve this. It tells customers what reuse is worth, and it makes them pay for room that they ask for.

## What they changed

**Step 1, 2024: a discount.** [Page 2.0](../2.00-history.md) has the sequence. Google, Moonshot, DeepSeek, Anthropic and OpenAI each found a different form within twenty weeks.

**Step 2, 2025: longer life.** Anthropic added an hour. OpenAI allowed up to 24.

**Step 3, 2026: a lower price for reading, and at more sellers a price for storing.**

![Three boxes for a million input tokens: new 2.00 dollars, new and stored 2.50, seen before 0.10.](../../assets/svg/price-three.svg)

**Figure 1. One input token, three prices.** Source: price pages of OpenAI and Anthropic, December 2026.

OpenAI shows all three steps on one page.

![Bar chart of OpenAI's cached price as a share of the new price: 50% in October 2024, 25% in April 2025, 10% in November 2025, 10% in July 2026, 5% in September 2026. From July 2026 storing costs 1.25 times.](../../assets/charts/price-steps.svg)

**Figure 2. At OpenAI the discount doubled, and the free ride ended.** Source: OpenAI, 2024 to 2026, in `data/prices.csv`.

What does the fee buy? A promise. With it OpenAI guaranteed the lower price for at least 30 minutes. Before, a hit was a matter of luck. Moonshot charges only for the longer hour. On older models Google rents out the store by the hour.

**The menu at the end of 2026**

| Seller, example | New | Cached | To store | Kept for |
|---|---|---|---|---|
| DeepSeek V4.1 Flash, peak | $0.30 | $0.006, **2%** | free | hours to days |
| Anthropic, Claude Sonnet 5.6 | $2.00 | $0.10, 5% | 1.25 or 2 times | 5 minutes or 1 hour |
| OpenAI, GPT-6.2 Sol | $2.00 | $0.10, 5% | 1.25 or 2.5 times | 30 minutes or 12 hours |
| Google, Gemini Neon | $3.00 | $0.15, 5% | free until 12 January 2027 | no promise |
| Moonshot, Kimi K3.1 Pro | $2.00 | $0.20, 10% | 1 or 2 times | 5 minutes or 1 hour |
| Z.ai, GLM-5.4 | $1.40 | $0.26, 19% | free for now | not stated |
| xAI, Grok 4.7 | $2.00 | $0.50, 25% | none listed | not promised |
| Groq, gpt-oss-120b | $0.33 | $0.17, **52%** | none | 2 hours without use |
| Cerebras | full price | **no discount** | none | 5 minutes to 1 hour |

## Techniques used

| Technique | Role here |
|---|---|
| [2.3 Prefix caching](../cards/2.03-prefix-caching.md) | What is being sold |
| [2.2 Efficient attention](../cards/2.02-efficient-attention.md) | Small notes make a very low price easier |
| [2.5 Offloading](../cards/2.05-kv-cache-offloading.md) | Cheap drives make long life possible |
| [2.11 Routing](../cards/2.11-scheduling-routing.md) | A promise of a hit needs the right server |

## Results

**The list price has stopped ranking the sellers.**

![Groups of bars in dollars for a million input tokens. Nothing found: 2.50, 1.40 and 2.00. Half: 1.30, 0.83, 1.25. At 84%: 0.48, 0.44, 0.74. At 95%: 0.22, 0.32, 0.58. The three are GPT-6.2 Sol and Claude Sonnet 5.6, GLM-5.4, and Grok 4.7.](../../assets/charts/price-effective.svg)

**Figure 3. The list price no longer tells who is cheaper.** Source: `scripts/calc/cache_prices.py`, list prices of December 2026.

| Result | Conditions | Grade |
|---|---|---|
| At 95% reuse OpenAI's input costs 11% of its list price; in 2024 it was 52% | GPT-6.2 Sol against gpt-4o | A for prices, our sum |
| Text that never comes back costs 125% of the list price | OpenAI and Anthropic, if it is stored | A |
| At 95% reuse GLM-5.4 costs $0.32, GPT-6.2 Sol $0.22 | A million input tokens, answers left out | A for prices, our sum |

## Checking the arithmetic

**When does storing pay?** The surcharge must be earned back by reuse. The sum is (price of storing − 1) ÷ (1 − price of reading).

![Bar chart of reuses that pay for storing: 0.26 for 5 or 30 minutes, 1.05 for Anthropic's hour, 1.11 for Moonshot's hour, 1.58 for OpenAI's 12 hours.](../../assets/charts/price-payback.svg)

**Figure 4. How often must the text come back?** Source: `scripts/calc/cache_prices.py`, December 2026.

In whole numbers that is one reuse for a few minutes, and two for an hour or more. Anthropic's launch table promised 90% off for a book of 100,000 tokens. That is the price of a hit. With one question, you pay 25% *more*. Two questions save 32%, twenty save 84%.

**What does it cost the seller?** Nobody publishes this, so here is an estimate with its weak point in plain sight. An outside benchmark replays coding agents on open models. We divided the price of a chip-hour by all tokens handled.

![Pairs of bars: cost of the whole machine for a million tokens of any kind, and the price asked for a cached million. DeepSeek V4.1 Flash 0.001 and 0.003 dollars, DeepSeek V4 Pro 0.009 and 0.022, GLM-5.4 0.052 and 0.260, Kimi K3.1 Pro 0.014 and 0.200.](../../assets/charts/price-host.svg)

**Figure 5. At full load, cached tokens alone would pay for the chips.** Source: our estimate, December 2026, grade E.

**The input that carries this is the chip, always busy, at $4.52 an hour.** That is a three-year contract price for NVIDIA's B300. Three of the four tests ran on GB300 racks, which cost more. At a managed GB300 price of $15.79 both DeepSeek models would lose money on the cached line at off-peak prices. Idle time, staff and research are left out.

**The price does not follow the size of the notes.** For each gigabyte of notes MiniMax asks $0.00022 with its M3.1 Flash, and Moonshot $0.0118 with Kimi K3.1 Pro. That is about 55 times apart, if every number takes one byte. They set a share of their input price, not a cost.

For *closed* models none of this can be checked. No maker says how large its notes are.

## What was not disclosed

- Hit rates by seller, and how many stored texts are never read again.
- The size of the notes of any closed model.
- Why storing costs exactly 1.25 times at Anthropic, at OpenAI and, from January, at Google.
- Any outside test of whether the promised lifetimes are kept.

## What others could and could not copy

**The discount was copied in weeks.** The rest was not. A price of 2% is easier with small notes, but nothing forces a seller to pass the saving on. A long life needs cheap storage. A promise needs a router that finds the right server.

**Costs can also change under the customer.** Four events of 2026:

- **March.** Claude Code moved many calls from the one-hour store to the five-minute one, without notice. A user found it in the logs and [reported](https://github.com/anthropics/claude-code/issues/46829) 26% higher costs in March. Anthropic answered that the change was meant to make the tool cheaper, because many calls are used only once. Both can be right. Against the five-minute store, the hour pays as soon as the text comes back once after a longer pause. For a call that is used only once it never pays.
- **March.** A Google customer with an empty list of stores was billed for storage. We checked the sum: 3.4 million token-hours at $4.50 are $15.38, exactly the bill. The cause was never explained (user report, grade E).
- **July.** OpenAI began to charge for storing. One team saw its reuse fall to almost nothing, until it moved the changing text out of its long instructions.
- **August.** A new Grok model kept the list price of the one before and asked $0.50 for cached text. The older model asks $0.30 today, though its price may have been cut later. For an agent with 95% reuse, that is 49% more for input.

## The lesson

A price list is a map of the system behind it. When reuse was a favor, it was a discount. When it had to be reserved, it got a price for space and time.

**Before you compare sellers,** ask for four numbers and not one: new, stored, cached, and how long. Then put in your own rate of reuse.

The nearest semiconductor comparison is a wafer bank. A customer pays the foundry to hold half-finished wafers, and gains only by coming back in time. It breaks on scale. Wafers keep for months, and each can be used once. Notes live for minutes, and one copy can serve a thousand requests.

## Related pages

- [2.3 Prefix caching](../cards/2.03-prefix-caching.md)
- [RadixAttention and the price of a cached token](../breakthroughs/07-radixattention.md)
- [Coding-agent traffic](06-coding-agent-traffic.md)
- [DeepSeek's inference system](02-deepseek-inference-system.md)
- [5.2 Prices over time](../../part-5-economics/5.2-prices.md)

## Sources

- [A] Price pages of the sellers, 29 and 30 December 2026: rows `w-pr-…` and `e05-pr-…` in `data/prices.csv`
- [B] Anthropic. Prompt caching. <https://claude.com/blog/prompt-caching>
- [B] OpenAI (2024-10-01). <https://openai.com/index/api-prompt-caching/>
- [C] Claude Code issue 46829 (2026-04-12). <https://github.com/anthropics/claude-code/issues/46829>
- [E] Google AI developer forum (2026-03). <https://discuss.ai.google.dev/t/urgent-huge-cost-cache-increase-issue/133912>
- [A] InferenceX, replays of coding agents: rows `e05-bm-ix-…` in `data/benchmarks.csv`
