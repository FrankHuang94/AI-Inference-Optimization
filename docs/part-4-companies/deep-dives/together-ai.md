# Together AI

**Type:** company deep dive 4.3.3 · **Checked:** 2026-12-30 · **Group:** inference cloud · **Sources:** company posts and documentation, filings of suppliers, tests by outsiders, two customers' own accounts · **Reading time:** 10 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs, tunes and trains open AI models for other companies, and rents out clusters of chips |
| Founded | June 2022, San Francisco |
| Latest round | Series C, $800M at $8.3B after the new money, [July 2026](https://aramcoventures.com/news/together-ai-raises-800-million-at-8-3-billion-valuation-to-make-frontier-ai-accessible-to-all/) (grade D) |
| Revenue | Not published. "Annual bookings" above $1.15B, which is not the same. See [Revenue](#revenue) |
| Chips | Mostly rented, some owned |
| Verdict | **Temporary advantage.** First-rate research, and most of it is public |

(Conflict note: Anthropic made the author of this page. General Catalyst, Coatue, Salesforce Ventures and NVIDIA have invested [in both](https://www.anthropic.com/news/series-h). Together sells open models as a cheaper choice than Anthropic's Claude, and used Claude Code in the tests of its compiler.)

## Founding story

The founders told it themselves [in a podcast](https://www.latent.space/p/together) of February 2024. Vipul Ved Prakash had written a famous spam filter and sold a search engine for tweets to Apple. Ce Zhang, a professor, had spent ten years on squeezing the traffic between computers. Christopher Ré of Stanford brought them together, and Percy Liang, also of Stanford, joined.

The first idea was to pool idle GPUs "around the internet". In November 2022 a [first version](https://www.together.ai/blog/benchmarking-language-models-using-the-together-research-computer) ran on spare university machines. By July 2023 Together sold access from ordinary data centers. It never said why. Our reading: customers wanted chips that stay on. In the same week Tri Dao, first author of [FlashAttention](../../part-2-techniques/breakthroughs/03-flashattention.md), joined as chief scientist.

## Timeline

![Timeline from June 2022 to January 2027: research and products in blue, funding and prices in orange, suppliers in violet, and in red two rating cuts and a prompt leak.](../../assets/svg/together-timeline.svg)

**Figure 1. The idea changed in the first year; the research team stayed.** Source: `data/milestones.csv` and `data/funding.csv`, 2022 to 2026.

![Bar chart of value by round: $1.25B in March 2024, $3.3B in February 2025, $8.3B in July 2026. No value is published for the first two rounds.](../../assets/charts/together-value.svg)

**Figure 2. The value grew 6.6 times in 28 months.** Baseten and Fireworks grew faster. Source: `data/funding.csv`, 2023 to 2026.

## What customers buy

![Four options: a shared service by the token, reserved machines or tokens, GPU clusters by the hour, and training with sandboxes.](../../assets/svg/together-doors.svg)

**Figure 3. Unlike Baseten and Fireworks, Together also rents out bare clusters.** Source: Together price page and documentation, December 2026.

The shelf changes fast. We counted 231 models that left the shared service since August 2024. Pictures and video [leave in January 2027](https://docs.together.ai/docs/deprecations). Many of them were resold from a specialist, [Runware](https://www.together.ai/blog/40-new-image-and-video-models), all along.

## Software stack

![Three layers. Private: inference engine, guessers, compiler. Open source: vLLM, TensorRT-LLM, Dynamo, FlashAttention, Mamba. Rented and some owned: six named suppliers.](../../assets/svg/together-stack.svg)

**Figure 4. Its own engine leads, but open engines work beside it.** Source: Together posts, 2023 to 2026; suppliers' filings and releases, 2026.

Two of its customer stories name an open engine: [vLLM](https://www.together.ai/customers/yutori) for Yutori and [TensorRT-LLM](https://www.together.ai/blog/learn-how-cursor-partnered-with-together-ai-to-deliver-real-time-low-latency-inference-at-scale) for Cursor.

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.16 AI-written software](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents rewrite the GPU code of live models | 1.04 to 1.76 times the best public result, middle 1.24, in [six pairs](https://arxiv.org/abs/2611.14681) with one user | D |
| [2.7 Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md) | ATLAS, a guesser that learns from live traffic | 501 against 105 tokens a second, its best case | D |
| [2.11 Scheduling](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Sends prompts that nobody has read yet to a pool of their own | [Up to 35% to 40%](https://www.together.ai/blog/cache-aware-disaggregated-inference) more requests | D |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Prints the number format beside each price | 14 of 22 language models run in 4 bits | B |

## The insight behind the company

**Speed is a matter of moving data.** Zhang says it in one sentence: "It's always about data movement". FlashAttention keeps data close to the chip's arithmetic, and the later kernels follow the same idea.

**The business idea is a cloud for everyone else.** The large labs have clouds of their own. Prakash wants to host all other models.

The research is real. What it is worth as a lead can be read in Together's own posts:

![Dots from 2023 to 2026. The claimed lead over open engines: up to 3 times, 4 times, 2.5 to 3 times, then 1.24, 1.31 and 1.24 times.](../../assets/charts/together-lead.svg)

**Figure 5. The open engines caught up.** Source: Together posts, 2023 to 2026, all grade D. The tests differ, so read the direction and not the decimals.

Together also reports its failures. In 2026 it deleted the giant kernels that it had written by hand. They had served ["one model, one batch size, and one customer"](https://www.together.ai/blog/road-to-together-compiler).

## Contributions to open source

FlashAttention and Mamba come from its scientists, but the code belongs to university labs. RedPajama, its open training text, has been silent since 2024. Authors sued over pirated books that it allegedly contained; the case is [still open](https://lawsuits.fru.dev/cases/james-v-together) (grade E). In 2026 its addresses made two commits to vLLM and one to SGLang (`data/calc/company_commits.csv`).

## Independent performance evidence

![Dot chart of five Together offers. The fast tier ranks 5th of 29 for speed and 25th for cost. Standard tiers rank 14th of 29, 6th of 22, 19th of 22 and 4th of 9 for speed.](../../assets/charts/together-ranks.svg)

**Figure 6. No clear place: 6th of 22 on one model, 19th of 22 on another.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/togetherai), 30 December 2026; ranks are our count, grade B.

- **Quality.** In November 2025 only [72% of its tool calls](../../part-2-techniques/cards/2.15-structured-output-agents.md) for one Kimi model were valid, tested through a marketplace. In Moonshot's [newer test](https://github.com/MoonshotAI/Kimi-Vendor-Verifier) it reached 99.8%, above Moonshot itself (97.2%). On coding tasks it was the lowest of eleven, 73.5% against 75.5% (grade C). In Epoch AI's test of December 2025 it ranged from 1st to 16th place, depending on the model.
- **Clusters.** SemiAnalysis rents and tests GPU clusters. It rated Together Gold in March 2025, Silver in November, and [Bronze](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard) in September 2026, both times for reliability (grade B). It adds that clusters are not Together's main source of revenue.

**The leak.** On 21 November 2026 Together disclosed that [stored prompts had been stolen](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026). It had kept samples from June and July for tests. An AI coding agent, which it does not name, put a key to them into public code. The number of customers hit is not stated. New accounts now store no prompts.

**Reliability.** The [status page](https://status.together.ai/) posts no notices of trouble. It measures instead: from October to December 2026 the middle of 23 models was up 99.96% of the time, the lowest 99.07% (`data/calc/status_pages.csv`). Other sellers count differently.

## Customer case study

**Decagon, voice agents for customer service.** People hang up when a machine thinks too long, so each turn of a talk must be quick.

![Two panels. Together claims 95 of 100 turns under 400 milliseconds at a sixth of the cost. Modal and Decagon claim 65% less delay for the same product, on SGLang.](../../assets/svg/together-decagon.svg)

**Figure 7. Two suppliers tell the success of one product.** Source: [Together](https://www.together.ai/customers/decagon); [Modal and Decagon](https://decagon.ai/blog/real-time-voice-ai-on-modal), November 2025; [The New York Times](https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution), July 2026.

**Checking the arithmetic.** Decagon's co-founder told the newspaper that moved tasks cost a fifth to a seventh as much. That is 14% to 20% of the old bill. Together says "sixfold", which is 17%. The two accounts agree. Dollars, tokens, chips and the share that runs at Together are missing.

**The other lesson.** Both sellers claim one product, and Decagon lists at least [six hosts](https://thirdpartyindex.com/vendors/decagon) (grade E). A happy customer is still not a captive one.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | Decagon; [DuckDuckGo](https://duckduckgo.com/duckai/privacy-terms), [Datadog](https://www.datadoghq.com/subprocessors/) and [Luma AI](https://lumalabs.ai/legal/subprocessors) name it as a supplier |
| Own words, and gone | [Ramp](https://trust.ramp.com/) stopped after 12 weeks, without a reason |
| Joint case with numbers | [The Washington Post, Dippy AI, Arcee, Wonderful](https://www.together.ai/customers) |
| Named by Together only | Cursor, Cognition, ElevenLabs, Suno |

## Pricing

Token prices follow the maker's list. On six models that we compared Together equals Fireworks on five and is 10% cheaper on GLM-5.3. DeepInfra is cheaper on four of the five that it sells.

Chips got dearer. An H100 in a cluster rose from $2.99 in September 2025 to $3.99, a B200 from $5.50 to $9.29. An H100 behind a managed model jumped from $3.99 to $5.49 in one day, 1 October 2026.

## Revenue

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| Above $1.15B | **Annual bookings** | Quarter before July 2026 | Company release | D |
| $1.2B | Run rate | The same quarter | The New York Times, no source named | E |
| Above $5B a year | Forecast, gross | First year of a venture in Saudi Arabia | Joint release | D |

Bookings are orders signed, not money earned. How much comes from tokens and how much from clusters is not disclosed, and two research firms disagree. Margin and profit are not disclosed either.

## Compute

At least seven suppliers name Together as a customer. The largest deals of 2026 are $270M with [Rumble](https://www.sec.gov/Archives/edgar/data/0001830081/000121390026065051/ea0293603-8k_rumble.htm), $240M with [IBM](https://newsroom.ibm.com/2026-08-11-IBM-and-Together-AI-Sign-Multi-Year-Agreement-to-Scale-Open-Source-AI-Inference-with-NVIDIA-AI-Infrastructure-on-IBM-Cloud), a large part of an [order in India](https://www.larsentoubro.com/pressreleases/2026/2026-08-13-larsen-toubro-secures-mega-order-as-part-of-a-strategic-partnership-with-together-ai-to-build-india-s-largest-nvidia-b300-ai-factory) that is worth more than $1B, and 250 megawatts in Saudi Arabia with [HUMAIN](https://finance.yahoo.com/technology/ai/articles/together-ai-humain-form-strategic-120000648.html). Aramco owns 49% of HUMAIN, and its venture arm led Together's last round.

**One filing shows what an old chip costs.** ChronoScale had a single customer for its H100 chips in the year to May 2026, Together, and [reported](https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm) the revenue.

![Bar chart for one hour of an H100. Together pays one supplier about $1.3 now and about $2.3 from March 2027. It charges $3.99 in a cluster and $5.49 behind a model.](../../assets/charts/together-rent.svg)

**Figure 8. The renewal costs 72% more for a chip four years old.** Source: ChronoScale filings, [August](https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm) and [December 2026](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/form8-k.htm), grade A; the hourly rate is our division. The [press release](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/ex99-1.htm) with the 72% calls the buyer "an AI-native customer"; the filing that carries it names Together.

The gap between what it pays and what it charges is not profit. Idle hours, power for its own machines, staff and discounts come out of it. But the floor under the price is rising.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Together |
|---|---|---|
| [Baseten](baseten.md) | Engineers who tune your model with you | Cheaper chips, its own research |
| [Fireworks AI](fireworks-ai.md) | Quicker top tiers, AMD chips | Cheaper chips, whole clusters |
| [DeepInfra](deepinfra.md) | Cheaper tokens | Training, clusters, research help |
| CoreWeave, Nebius | More reliable clusters | Models ready to use |

SemiAnalysis writes that it knows several ["exceptionally unhappy customers"](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard) of the clusters, with outages that lasted whole weekends.

## Advantage test

![Bar chart of nine scores from 0 to 5. Talent scores 4. Capital, neutrality, customers, chips and influence over open source score 3. Data, lock-in and speed score 2.](../../assets/charts/together-advantage.svg)

**Figure 9. Many good marks, one strong one.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | From 5th to 19th place, by model |
| Workflow lock-in | 2 | Much in one account, on standard interfaces |
| Influence over open source | 3 | FlashAttention, through its chief scientist |
| Access to chips | 3 | Seven named suppliers; rising rents |
| Customer relationships | 3 | Decagon praises it; cluster users complain |
| Proprietary workload data | 2 | ATLAS learns from traffic; less is stored now |
| Talent | 4 | Authors of methods that everybody uses |
| Neutrality | 3 | Any open model, chips by NVIDIA |
| Access to capital | 3 | About $1.3B; rivals raised as much or more |

**Could a well-funded rival copy this in 12 months?** Much of it is already published. The kernels are open, and AI agents now write new ones, also at Together. The people are harder to copy.

**Verdict: temporary.** Together's people invent methods and publish them. That wins respect and staff. It does not keep a price up.

## Bull case, bear case

**Bull.** Open models replace closed ones for most work. Research lowers the cost of a token, clusters and tokens fill the same chips, and others pay for the buildings.

**Bear.** Open engines close the last gap. Rents rise while token prices fall. After a leak and two rating cuts, customers move to the next host on their list.

**The fact that would settle it:** the margin of the token service after rent, set against the renewed price of the old chips. A stock-market filing would show it. An investor says the company is ["headed towards the public markets"](https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution) (grade E).

The nearest semiconductor comparison is a research consortium that also runs a small fab. Its papers move the whole industry, and its own output has to compete on price. The comparison breaks on speed. A process recipe takes years to copy, a kernel takes weeks.

## Related pages

- [FlashAttention](../../part-2-techniques/breakthroughs/03-flashattention.md), the paper behind its kernels
- [AI-written inference software](../../part-2-techniques/cards/2.16-ai-written-inference.md), with its compiler as the case
- [Compilers](../../part-3-frameworks/layers/3.08-compilers.md), on the giant kernels that it deleted
- [Baseten](baseten.md), [Fireworks AI](fireworks-ai.md), [Modal](modal.md)

## Sources

- [D] Together AI (2026-07-01). Series C release. <https://aramcoventures.com/news/together-ai-raises-800-million-at-8-3-billion-valuation-to-make-frontier-ai-accessible-to-all/>
- [A] ChronoScale 10-K (August 2026) and 8-K (December 2026). <https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm>
- [C] Together AI (2026-11-21). Security event. <https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026>
- [B] SemiAnalysis, ClusterMAX 1 to 3 (2025 and 2026). <https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard>
- [C] Together AI (2026-11-10). Together Compiler. <https://arxiv.org/abs/2611.14681>
- [C] Prakash and Zhang on Latent Space (2024-02-08). <https://www.latent.space/p/together>
- [E] The New York Times (2026-07-01), read in The Star. <https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution>
- [B] Together AI price page and documentation, opened 2026-12-30. <https://www.together.ai/pricing>
- [B] Artificial Analysis provider table, opened 2026-12-30. <https://artificialanalysis.ai/leaderboards/providers>
- [C] Moonshot AI, Kimi Vendor Verifier, opened 2026-12-30. <https://github.com/MoonshotAI/Kimi-Vendor-Verifier>
