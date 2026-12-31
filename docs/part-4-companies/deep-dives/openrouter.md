# 4.3.16 OpenRouter (the wild card)

**Type:** company deep dive 4.3.16 · **Checked:** 2026-12-31 · **Group:** routing · **Sources:** its posts, documentation, public statistics and code, a long interview with its chief executive, Stripe, the press · **Reading time:** 16 minutes

**Why this company?** One of our sixteen places was kept for a surprise. OpenRouter runs no model and owns no chip. But it is the one shop in which nearly all sellers of this field stand side by side, with price, speed and errors in public. Much of what this repository knows about prices comes from there. Whoever steers that shop has a say in who of the others lives.

## Snapshot

| | |
|---|---|
| What it does | One account, one address and one bill for almost any AI model. It passes each request on to one of 109 sellers and adds a fee of 5.5% when customers buy credits |
| Founded | 2023, New York |
| State | Belongs to the payment firm Stripe [since November 2026](https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026). The price is not published. The New York Times wrote $7.5 billion, other papers more than $7 and more than $8 billion (grade E) |
| Revenue | Never published. An outside estimate of $140 million a year (July 2026, grade E) does not fit OpenRouter's own figures |
| Chips | None, owned or rented |
| Verdict | **Temporary advantage, with the clearest lead of our sixteen.** Rivals without a fee stand far behind, but one of them has not given up. How much the lead earns is another question |

(Conflict note: Anthropic made the author of this page. Menlo Ventures, Sequoia, AMP and NVIDIA have invested [in both](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), and so has [Google](https://www.anthropic.com/news/anthropic-series-c), here through its fund CapitalG. Anthropic sells its models at OpenRouter, and Claude took 42% to 54% of the money that customers spent there on the four large closed labs in each week since October.)

## Founding story

Alex Atallah had co-founded OpenSea, a market for digital collectibles. On 18 March 2023 the first code of [Window AI](https://github.com/alexanderatallah/window.ai) was saved. It was a small add-on for the browser: the user picks a model once, and every website may ask it. The fourth change of that night reads "add button for stripe". Louis Vichy, who had written the kit for such add-ons, sent in changes, and so the two met.

The add-on had no room to show which model is good at what. It was ["not the right form factor for LLMs"](https://latent.space/p/openrouter), Atallah said later (the transcript mixes up the two speakers). In May 2023 the shop behind it became the product.

Until 2024 OpenRouter was also a seller. It ran rare models itself, with vLLM on machines rented from [Modal](modal.md).

What proved the idea was a price war. In December 2023 [eight sellers](../case-studies/05-price-war.md) undercut each other with one new model within a week. Somebody was needed who compares.

## Timeline

![Timeline from March 2023 to December 2026: Window AI, the switch to a marketplace, the fee of 5.5%, two outages, the sale to Stripe, a new rule for choosing sellers, three sellers dropped and tests with bait.](../../assets/svg/openrouter-timeline.svg)

**Figure 1. Three years of growth, and one autumn that tested the trust.** Source: `data/milestones.csv`, `data/funding.csv` and `data/deals.csv`, 2023 to 2026.

## What customers buy

![Four ways to buy: standard at 5.5% on top of each purchase, business at 8%, own keys free up to $25,000 a month, and a contract. The tokens cost what the seller asks at OpenRouter.](../../assets/svg/openrouter-doors.svg)

**Figure 2. The tokens cost what the seller asks there. OpenRouter lives on the fee.** A seller may ask another price on its own site: for one model Perplexity and Cloudflare asked less than half as much at OpenRouter ([case 4.6.5](../case-studies/05-price-war.md)). Source: [price page](https://openrouter.ai/pricing), 31 December 2026.

![Flow of money. A customer pays $105.50. OpenRouter keeps $5.50. The seller receives the price that it has set at OpenRouter, up to $100.](../../assets/svg/openrouter-money.svg)

**Figure 3. The fee is taken when credits are bought, not when they are used.** Source: price page and [rules for sellers](https://openrouter.ai/docs/guides/community/for-providers), December 2026.

A discount that users see is paid by the seller. We found no fee for sellers and no paid place in the ranking. Free models are given away by their sellers, sometimes in exchange for the text: three of the 109 sellers, DeepSeek, NVIDIA and Liquid, train on what customers send.

## Software stack

![Three layers. Private: router, counting and billing, test bench, bait tests. Open source: plug-ins for programmers. Rented: Cloudflare, Vercel, Stripe, web search.](../../assets/svg/openrouter-stack.svg)

**Figure 4. A thin layer on other people's networks. Two of its landlords sell rival gateways.** Source: OpenRouter's documentation and posts, 2026.

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.11 Choosing a seller](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Works out what a *good* answer costs at each seller: the price really paid, plus the waiting, plus the failures | See Figure 5 | C |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Keeps a conversation with the seller that has read it before | 85% of paid prompt text came from a cache in November 2026, 28% in January. That is the whole marketplace, thanks mostly to agents and to the sellers' own work, by its report | C |
| [2.12 Choosing a model](../../part-2-techniques/cards/2.12-model-routing-cascades.md) | Picks a model by the question | Researchers with a rival method found the older version [25% less accurate](https://arxiv.org/abs/2601.07206) than the best single model. Failed calls counted as wrong, and it chose from other models | B |
| [2.15 Tools](../../part-2-techniques/cards/2.15-structured-output-agents.md) | Counts broken orders to tools for each seller and prints them | 0.12% of 22.8 million requests to one model on 30 December | A |

![Pairs of bars, old rule against new rule. First word 1,007 against 837 milliseconds. Slowest 5%: 4.6 against 3.7 seconds. Requests refused at least once: 7.1% against 3.8%. Cost of a request: 100 against 106.](../../assets/charts/openrouter-rule.svg)

**Figure 5. The new rule buys speed and pays 6% for it.** Source: [OpenRouter](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/), October 2026, grade C: one week, 24 million requests.

Until October 2026 the cheapest seller got most of the work. OpenRouter admits that this led to "vanishing margins" and "pricing games". Now a seller that fails or stalls loses its share even if it is cheap. A customer can still ask for the cheapest or the fastest, or name the sellers.

## The insight behind the company

**A model does not explain itself.** It has no label that tells what it is good for. So developers look at what others use. OpenRouter prints that list every day, and the list brings the customers. The second insight is commercial: with dozens of sellers for one model, somebody neutral must choose.

![Three bars, first week of January to last week of November 2026: paid tokens 52 times, paid spending 8.4 times, price of a token down by 84%.](../../assets/charts/openrouter-growth.svg)

**Figure 6. A percentage of a falling price.** Source: [State of AI](https://openrouter.ai/state-of-ai), December 2026, grade C.

By its own report the growth of spending has slowed sharply since October.

## Contributions to open source

Small kits only. Its [plug-in for Vercel's AI kit](https://github.com/OpenRouterTeam/ai-sdk-provider) was loaded 20.7 million times in 30 days, machines included. The router itself is closed. We found no change from its address in vLLM or SGLang.

## Independent performance evidence

**We found no neutral test of the service as it is today.** A [test by AIMultiple](https://aimultiple.com/ai-gateways) with an old model gives 0.40 to 0.45 seconds for the first word, level with buying from Together directly. A long answer took 25 seconds, against 11 from Together directly (grade C). In a [rival's test](https://dev.to/smakosh/openrouter-vs-vercel-vs-llmgateway-performance-1f6a) with Anthropic's Claude Haiku 4.5 the first word took 1.39 seconds against 0.91 (grade C). The rival went to Anthropic directly, OpenRouter at least once through Amazon.

Others trust its numbers. An institute of the US government cites its counts as a measure of which models are used, [says OpenRouter](https://openrouter.ai/data).

**Reliability.** From October to December 2026 it posted nine notices of trouble. Six concerned one seller or one model, none the whole service. In February 2026 it was down [twice for about half an hour](https://openrouter.ai/blog/announcements/openrouter-outages-on-february-17-and-19-2026/), and its customers saw the message "user not found".

## Customer case study

**Sentry, July to October 2026.** Sentry sells tools that find faults in software. It had contracts with Anthropic and OpenAI, about 500 keys, and no names on the bills. One engineer's add-on broke the cache with every request, and the bill reached $3,000 a day. Now each person has a key and a budget of $1,500 a week ([joint story](https://openrouter.ai/customers/sentry), a director of Sentry speaks, grade C).

**Checking the arithmetic.** The page advertises a "~93% lower ceiling on runaway bills". Seven days at $3,000 are $21,000. Against $1,500 that is 92.9% less. So the sum is right, and it is no saving. It compares one accident with a limit. The page says itself that the move "didn't change the volume of Sentry's spend".

**The other lesson.** Most of Sentry's text still goes to Anthropic and OpenAI on Sentry's own keys. On those OpenRouter's fee starts only above $25,000 a month. What Sentry wanted was control, and control brings in little. Missing are the total bill, the fee paid, and any number from the time before.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words, on OpenRouter's site | Sentry, [Mercor](https://openrouter.ai/customers/mercor), Descript, Prime Intellect (also a seller there) |
| Partner that sends its users | [Hugging Face](https://huggingface.co/changelog). Its counter for other firms' models has run through OpenRouter since 16 November 2026 |
| Named by Stripe | NVIDIA, Zoom, Lovable |
| Counted by the company | More than 15 million users |

We found no customer who names it with a number on a page of their own. Mercor's cost for a million tokens fell by 80% in five months. Most of that came from choosing cheaper *models*, it says, and not cheaper sellers.

## Pricing

| Gateway | Its cut on tokens, 31 December 2026 |
|---|---|
| OpenRouter | 5.5%, business 8% |
| Cloudflare, Requesty | 5% |
| Vercel, Hugging Face | None |
| LiteLLM | None. The customer runs it |

Before June 2025 the fee was 5% plus 35 cents, by its [own table](https://openrouter.ai/blog/announcements/simplifying-our-platform-fee/). The change made purchases of $10 to $100 a little cheaper, those of $5 and $1,000 dearer. So the fee has hardly moved in years in which token prices fell by most of their value.

## Revenue

We found no figure from the company. Estimates by the research firm Sacra run from $50 million at the end of 2025 to [$140 million in July 2026](https://sacra.com/research/openrouter-growing-29-mom-at-140m-year/) (grade E), and Sacra's pages contradict each other.

**The higher estimate is too high by OpenRouter's own numbers.** Its [report](https://openrouter.ai/state-of-ai) names the last full week of November as the one with the highest spending of the year. 250 trillion tokens went through, and a million paid tokens cost $0.14 on average. That is at most $35 million. A fee of 5.5% on such a week, all year long, is about $100 million (our calculation; contracts and customers' own keys are not counted). The dearer plan at 8% [began in September](https://www.usagepricing.com/blueprint/activity/openrouter-2026-09-07-business-tier-launch), after the month of the estimate. If everybody had it, the sum would be $146 million.

What the company publishes is *spending of customers*: a yearly rate above $100 million in May 2025. Spending is not revenue. Of $100 spent, OpenRouter keeps about $5.50, and less when large customers bring their own keys.

## Compute

None. It does not store the working memory of a conversation either; the sellers do.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose OpenRouter |
|---|---|---|
| Vercel's gateway | No cut, and part of a kit that programmers already use | More models and sellers |
| Cloudflare's gateway | Already stands in front of many websites | Switches between sellers by itself |
| [LiteLLM](../profiles/04-agents-gateways-local.md) | Requests stay in the company's own network | Nobody has to run it |
| AWS, Google, Microsoft | An existing contract | New models on the first day |
| The seller itself | No fee, but not always the same price | One bill for all |

OpenRouter prints its own break-even. With servers for $200 a month, LiteLLM is cheaper from about [$3,600 of spending a month](https://openrouter.ai/blog/insights/openrouter-vs-litellm/). That works out: 200 ÷ 0.055 is 3,636.

**The autumn that tested the trust.** In November 2026 a security firm reported that text had been stolen at [three hosts](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens) which it did not name. Three days later OpenRouter [dropped three sellers](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/), without names, and took the label "no storage" from 125 offers. Eight sellers, among them Together AI, Novita and Prime Intellect, published notices of their own. It says that its own systems were not broken into. Since December it hides bait in requests to every seller.

![One bar. What the 109 sellers say about prompts: 61 store none, 11 keep them for a limited time, 28 keep them, 9 unknown.](../../assets/charts/openrouter-sellers.svg)

**Figure 7. Promises are cheap. Only one seller has passed an audit so far.** Source: [list of sellers](https://openrouter.ai/providers) and [post on the tiers](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/), December 2026.

A seller can also reach the top tier through a check by Stripe, OpenRouter's owner. Google, Amazon and OpenAI did. By OpenRouter's own words bait can catch a seller who *uses* a text. It cannot prove that the text was deleted.

## Advantage test

![Bar chart of nine scores from 0 to 5. Capital and neutrality score 4. Customer relationships score 3. Talent, data, open source and lock-in score 2. Speed and chips score 1.](../../assets/charts/openrouter-advantage.svg)

**Figure 8. Our nine factors do not measure its best one: both sides of the counter are full.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | No outside test of today's service, and a fee where rivals take none |
| Workflow lock-in | 2 | Keys, budgets and rules in one place, behind a standard interface |
| Influence over open source | 2 | One plug-in that is loaded a lot; the router is closed |
| Access to chips | 1 | The sellers bring them, and none has promised anything |
| Customer relationships | 3 | Sentry and Mercor speak with numbers, on OpenRouter's site |
| Proprietary workload data | 2 | The widest view of this market that we know of. Only OpenRouter itself has measured what it brings |
| Talent | 2 | Good marketplace builders, no known authors of engines |
| Neutrality | 4 | Nearly all makers and several kinds of chips. Since November 2026 it has an owner with interests of its own |
| Access to capital | 4 | A strong parent pays |

**Could a well-funded rival copy this in 12 months?** The software, yes. Vercel and Cloudflare have it. The crowd on both sides of the counter, less quickly. Sellers go where the buyers are, and buyers look where most sellers are.

**Verdict: temporary, with the clearest lead of our sixteen.** Our rule keeps the word "durable" for a firm whose rivals have tried for a year and failed. Here one gave up, which we read as a failure, and one did not. Hugging Face opened a counter without a fee in January 2025. After 22 months it [handed the routing to OpenRouter](https://openrouter.ai/blog/announcements/hugging-face-inference-providers/). Vercel has offered the [same service without a cut](https://vercel.com/blog/ai-gateway-is-now-generally-available) since August 2025. In the summer of 2026 it spoke of ["tens of trillions"](https://vercel.com/blog/ai-gateway-production-index-july-2026) of tokens a month, in November of [more than 100 trillion](https://vercel.com/i/what-is-an-ai-gateway). OpenRouter carried 182 to 250 trillion a *week* that month, and nearly half of its tokens of the year came in the last eight weeks (all by their own count). So nothing shows that the gap is closing. The word "temporary" comes from the rule, not from lost ground.

What speaks for a lasting lead is the fee. OpenRouter still takes 5.5% where others take nothing, and the traffic stays. For customers with keys of their own it gave way: since October 2025 the first part of each month is free.

## Bull case, bear case

**Bull.** Models change every few weeks. Companies want one contract, one budget and one set of rules for all of them. The shop that sees every price and every error chooses best, and Stripe brings the customers.

**Bear.** OpenRouter takes a share of a price that falls, while rivals take nothing. Large customers bring their own keys. A theft at one seller hurts the shop's name. And the owner earns money from the sellers between whom the shop is meant to choose.

**The fact that would settle it:** the fee on its price page at the end of 2027, set beside Vercel's traffic and the weekly spending that OpenRouter's own reports print.

The nearest semiconductor comparison is a distributor that publishes how often each maker's parts fail. Buyers come for the table and stay for the single invoice. The comparison breaks on stock. A distributor buys parts and carries the risk. OpenRouter never owns a token.

## Related pages

- [Orchestration and routing](../../part-3-frameworks/layers/3.11-orchestration-routing.md) and [model routing](../../part-2-techniques/cards/2.12-model-routing-cascades.md)
- [A price war](../case-studies/05-price-war.md), with prices from its shelves
- [Market map, brief 7](../4.01-market-map.md#7-routing-and-orchestration)
- [5.5 Demand](../../part-5-economics/5.5-demand.md)

## Sources

- [B] OpenRouter, price page, list of sellers and documentation, 31 December 2026. <https://openrouter.ai/pricing>
- [C] Alex Atallah, interview (2026-09-25). <https://latent.space/p/openrouter>
- [C] OpenRouter (2026-10-28). The new rule for sellers. <https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/>
- [C] OpenRouter (2026-12). State of AI. <https://openrouter.ai/state-of-ai>
- [C] OpenRouter (2026-12-21). Tests and audits of sellers. <https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/>
- [C] Dragos (2026-11-19). Prompts stolen at sellers. <https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens>
- [C] Stripe (2026-12-08). On OpenRouter's data. <https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026>
- [E] Press on the price of the sale, relayed by The Next Web. <https://thenextweb.com/news/stripe-openrouter-acquisition-confirmed>
- [A] First code of Window AI (2023-03-18). <https://github.com/alexanderatallah/window.ai>
