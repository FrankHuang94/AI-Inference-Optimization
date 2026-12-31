# 4.3.3 Together AI

**Type:** company deep dive 4.3.3 · **Checked:** 2026-12-31 · **Group:** inference cloud · **Sources:** company posts and documentation, filings of suppliers, six outside tests, two customers' own accounts · **Reading time:** 15 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs, tunes and trains open AI models for other companies, and rents out clusters of chips |
| Founded | June 2022, San Francisco |
| Latest round | Series C, $800M at $8.3B after the new money, [July 2026](https://aramcoventures.com/news/together-ai-raises-800-million-at-8-3-billion-valuation-to-make-frontier-ai-accessible-to-all/) (grade D) |
| Revenue | Not published. "Annual bookings" above $1.15B, which is not the same. See [Revenue](#revenue) |
| Chips | Mostly rented, some owned |
| Verdict | **Temporary advantage.** First-rate research, and most of it is public |

(Conflict note: Anthropic made the author of this page. General Catalyst and Coatue have invested [in both](https://www.anthropic.com/news/series-h), and so have [Salesforce Ventures](https://www.anthropic.com/news/anthropic-series-c) and [NVIDIA](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) and [SK Telecom](https://www.anthropic.com/news/skt-partnership-announcement). Together sells open models as a cheaper choice than Anthropic's Claude. In the published experiments the agents of its compiler ran on Claude Code with Claude Opus 5.5, and Claude Code alone was the rival in some of them.)

## Founding story

The founders told it themselves [in a podcast](https://www.latent.space/p/together) of February 2024. Vipul Ved Prakash had written a famous spam filter and sold a search engine for tweets to Apple. Ce Zhang, a professor, had spent ten years on squeezing the traffic between computers. Christopher Ré of Stanford brought them together, and Percy Liang, also of Stanford, joined.

The first idea was to pool idle GPUs "around the internet". In November 2022 a [first version](https://www.together.ai/blog/benchmarking-language-models-using-the-together-research-computer) ran mostly on spare university machines. By July 2023 Together sold access from ordinary data centers. We found no explanation. Our reading: customers wanted chips that stay on. In the same week Tri Dao, first author of [FlashAttention](../../part-2-techniques/breakthroughs/03-flashattention.md), joined as chief scientist.

## Timeline

![Timeline from June 2022 to January 2027: research and products in blue, funding and prices in orange, suppliers in violet, and in red two rating cuts and a prompt leak.](../../assets/svg/together-timeline.svg)

**Figure 1. The idea changed in the first year; the research team stayed.** Source: `data/milestones.csv` and `data/funding.csv`, 2022 to 2026.

![Bar chart of value by round: $1.25B in March 2024, $3.3B in February 2025, $8.3B in July 2026. No value is published for the first two rounds.](../../assets/charts/together-value.svg)

**Figure 2. The value grew 6.6 times in 28 months.** Baseten and Fireworks grew faster. Source: `data/funding.csv`, 2023 to 2026.

## What customers buy

![Four options: a shared service by the token, reserved machines or tokens, GPU clusters by the hour, and training with sandboxes.](../../assets/svg/together-doors.svg)

**Figure 3. Unlike Baseten and Fireworks, Together also rents out bare clusters.** Source: Together price page and documentation, December 2026.

The shelf changes fast. We counted 231 models that left the shared service since August 2024. Pictures and video [end on 4 January 2027](https://docs.together.ai/docs/deprecations). On 31 December 2026 the shop offered none any more. Many of them were resold from a specialist, [Runware](https://www.together.ai/blog/40-new-image-and-video-models), all along.

## Software stack

![Three layers. Private: inference engine, guessers, compiler. Open source: vLLM, TensorRT-LLM, Dynamo, FlashAttention, Mamba. Rented and some owned: seven named suppliers.](../../assets/svg/together-stack.svg)

**Figure 4. Its own engine leads, but open engines work beside it.** Source: Together posts, 2023 to 2026; suppliers' filings and releases, 2026.

Two of its customer stories name an open engine: [vLLM](https://www.together.ai/customers/yutori) for Yutori and [TensorRT-LLM](https://www.together.ai/blog/learn-how-cursor-partnered-with-together-ai-to-deliver-real-time-low-latency-inference-at-scale) for Cursor.

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.16 AI-written software](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents, here Claude Opus 5.5, rewrite the *kernels* of live models, the small programs that do the arithmetic on the chip | 1.04 to 1.76 times the best public result, middle 1.24, in [six pairs](https://arxiv.org/abs/2611.14681) with one user. In the highest one Together used eight chips and the other side four; by its paper the rival's software was no faster on eight | D |
| [2.7 Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md) | ATLAS, a small model that drafts the next words and learns from live traffic | [2.65 to 3.18 times](https://www.together.ai/blog/adaptive-learning-speculator-system-atlas) the speed without a guesser with one user, 1.41 to 1.96 with eight. Over its own fixed guesser 1.39 to 1.75. All after it had fully adapted to one narrow set of questions | D |
| [2.11 Scheduling](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Sends prompts that nobody has read yet to a pool of their own | [Up to 35% to 40%](https://www.together.ai/blog/cache-aware-disaggregated-inference) more requests | D |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Prints the number format beside each price | [14 of 23 offers](https://docs.together.ai/docs/serverless-models) run in 4 bits; three state no format | B |

## The insight behind the company

**Speed is a matter of moving data.** Zhang says it in one sentence: "It's always about data movement". FlashAttention keeps data close to the chip's arithmetic, and the later kernels follow the same idea.

**The business idea is a cloud for everyone else.** The large labs have clouds of their own. Prakash wants to host all other models.

The research is real. What it is worth as a lead can be read in Together's own posts:

![Dots and bars from 2023 to 2026. The claimed lead in speed for each user: about 3 times in 2024, 1.24 in 2025, 1.31 and 1.24 in 2026. In the work of the machine: up to 4.5 times in 2024, 2.5 to 3 in 2025, 1.3 to 3 in 2026. One claim of 2023, up to 3 times, does not say which.](../../assets/charts/together-lead.svg)

**Figure 5. The claimed lead depends on what is measured.** Source: Together posts, 2023 to 2026, all grade D. In speed for each user it has shrunk from about 3 times in 2024 to about 1.2 or 1.3. For the work of the whole machine Together still [claims](https://www.together.ai/polymorphic-inference) 1.3 to 3 times the best open engines on NVIDIA's Blackwell chips, and up to 3.7 on one of AMD's. We found no outside test of that.

Together also reports its failures. In 2026 it deleted the giant kernels that it had written by hand. They had served ["one model, one batch size, and one customer"](https://www.together.ai/blog/road-to-together-compiler).

## Contributions to open source

FlashAttention and Mamba come from its scientists, but the code belongs to university labs. RedPajama, its open training text, has been silent since 2024. Authors sued over pirated books that it allegedly contained; the case is [still open](https://lawsuits.fru.dev/cases/james-v-together) (grade E). In 2026 its addresses made two commits to vLLM and one to SGLang (`data/calc/company_commits.csv`).

## Independent performance evidence

![Dot chart of five Together offers. The fast tier ranks 5th of 29 for speed and 25th for cost. Standard tiers rank 14th of 29, 6th of 22, 19th of 22 and 4th of 9 for speed.](../../assets/charts/together-ranks.svg)

**Figure 6. No clear place: 6th of 22 on one model, 19th of 22 on another.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/togetherai), 30 December 2026; ranks are our count, grade B.

Four more outside tests, printed alike on the pages of all five hosts (`data/calc/outside_tests.csv`):

| Test | Together | Our other four hosts, where tested |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference), September 2026: 600 easy questions to ten sellers of GLM-5.3-Flash (B; the site also sells its tests to vendors) | 0.61 seconds for the typical answer, third of ten, but 12.4 for the slowest 1%, eighth; 98.5% right, 1% failed | 0.33 to 1.95 and 3.2 to 17 seconds; 95.5% to 99.5% right, up to 4% failed |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), December 2025: hard questions, seven tests on five models (B) | Own service: 0 to 3.4 points behind the best seller. Through a marketplace 1.4 to 6.8 | 0.4 to 6.7 points; Fireworks through a marketplace also 11, 21 and 72, mostly because answers never came. Modal not in it. Differences below about 4 [mean little](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md), November 2025: orders to tools in the right form, two Kimi models (C; the free engines SGLang and vLLM as downloaded: 73% and 76% on the older model, 96% and 87% on the newer) | 72% and 85%, through a marketplace | 72% to 100%; Modal not in it |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md), late 2026, Kimi K3.1 Pro: tools, and 113 coding tasks (C; the maker itself: 97.2% and 75.5%) | 99.8%, and 73.5% | 98.0% to 100%, and 74.6% to 76.4%; DeepInfra not in it |

**Rooms for agents.** With 100 rooms opened at once, CodeSandbox, which Together owns, needed 10.3 seconds, 51st of 55 ([ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti), 25 December 2026; C, for the tester sells a router). Together's documentation calls this kit its older one. We found no test of the new one.

Moonshot makes the Kimi models. It gave [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/) the weights of Kimi K3 early, and [Fireworks](https://fireworks.ai/models/kimi.md), [Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) and [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) call themselves its partners. In its coding test all eleven results lie within about three tasks, so their order means little. Its two tests are not the same, so they do not prove that Together repaired anything.

**Clusters.** SemiAnalysis rents and tests GPU clusters. It rated Together Gold in March 2025, Silver in November, and [Bronze](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard) in September 2026, mainly for reliability (grade B). It adds that clusters are not Together's main source of revenue.

**The leak.** On 21 November 2026 Together disclosed that [stored prompts had been stolen](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026). By its own account it had kept samples from June and July for tests, and was allowed to. An AI coding agent, which it does not name, put a key to them into public code. The number of customers hit is not stated. New accounts now store no prompts.

**Reliability.** The [status page](https://status.together.ai/) posts no notices of trouble. It measures instead: from October to December 2026 the middle of 23 models was up 99.96% of the time, the lowest 99.07% (`data/calc/status_pages.csv`). Other sellers count differently.

## Customer case study

**Decagon, voice agents for customer service.** People hang up when a machine thinks too long, so each turn of a talk must be quick.

![Two panels. Together claims that the model's part of 95 of 100 turns took under 400 milliseconds, at a sixth of the cost. Modal and Decagon claim 65% less delay for the same product, on SGLang.](../../assets/svg/together-decagon.svg)

**Figure 7. Two suppliers tell the success of one product.** Source: [Together](https://www.together.ai/customers/decagon); [Modal and Decagon](https://decagon.ai/blog/real-time-voice-ai-on-modal), November 2025; [The New York Times](https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution), July 2026.

**Checking the arithmetic.** Decagon's co-founder told the newspaper that moved tasks cost a fifth to a seventh as much. That is 14% to 20% of the old bill. Together says "nearly 6×", against closed models such as GPT-5 mini, which is 17%. The two accounts agree. The 400 milliseconds are the model's part of a turn, not the whole wait. Dollars, tokens, chips and the share that runs at Together are missing.

**The other lesson.** Both sellers claim one product, and Decagon lists at least [six hosts](https://thirdpartyindex.com/vendors/decagon) (grade E). A happy customer is still not a captive one.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | Decagon |
| Named in the customer's legal list of suppliers | 28 companies in [one index](https://thirdpartyindex.com/vendors/together-ai), on 30 December 2026. [Cursor](https://thirdpartyindex.com/vendors/cursor), which left Fireworks in November, names Together as host of its own models. Also [DuckDuckGo](https://duckduckgo.com/duckai/privacy-terms), [Datadog](https://www.datadoghq.com/subprocessors/) and [Luma AI](https://lumalabs.ai/legal/subprocessors) |
| Own words, and gone | [Ramp](https://trust.ramp.com/) stopped after 12 weeks, without a reason |
| Joint case with numbers | [The Washington Post, Dippy AI, Arcee, Wonderful](https://www.together.ai/customers) |
| Named by Together only | Cognition, ElevenLabs, Suno |

## Pricing

Token prices mostly follow the maker's list. We found nine models at both Together and Fireworks on 30 December 2026. Six cost the same. Together is cheaper on two (GLM-5.3 by 10%, and the input of one NVIDIA model) and 60% dearer on DeepSeek V4.1 Flash 1214 (of 14 December), $0.24 against $0.15 for input. DeepInfra is cheaper than both on most of the models that it sells (`data/prices.csv`).

Chips got dearer. An H100 in a cluster rose from $2.99 in September 2025 to $3.99, a B200 from $5.50 to $9.29. An H100 behind a managed model jumped from $3.99 to $5.49 in one day, 1 October 2026.

## Revenue

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| Above $1.15B | **Annual bookings** | Quarter before July 2026 | Company release | D |
| $1.2B | Run rate | The same quarter | The New York Times, no source named | E |
| Above $5B a year | Forecast, gross | First year of a venture in Saudi Arabia | Joint release | D |

Bookings are orders signed, not money earned. How much comes from tokens and how much from clusters is not disclosed. [Sacra](https://sacra.com/c/together-ai/) sees the larger share in clusters, SemiAnalysis does not (both grade E). Margin and profit are not disclosed either.

## Compute

At least seven suppliers name Together as a customer. The largest deals of 2026 are $270M with [Rumble](https://www.sec.gov/Archives/edgar/data/0001830081/000121390026065051/ea0293603-8k_rumble.htm), $240M with [IBM](https://newsroom.ibm.com/2026-08-11-IBM-and-Together-AI-Sign-Multi-Year-Agreement-to-Scale-Open-Source-AI-Inference-with-NVIDIA-AI-Infrastructure-on-IBM-Cloud), a large part of an [order in India](https://www.larsentoubro.com/pressreleases/2026/2026-08-13-larsen-toubro-secures-mega-order-as-part-of-a-strategic-partnership-with-together-ai-to-build-india-s-largest-nvidia-b300-ai-factory) that is worth more than $1B, and 250 megawatts in Saudi Arabia with [HUMAIN](https://finance.yahoo.com/technology/ai/articles/together-ai-humain-form-strategic-120000648.html). Aramco owns 49% of HUMAIN, and its venture arm led Together's last round.

**One filing shows what an old chip costs.** ChronoScale had a single customer for its H100 chips in the year to May 2026, Together, and [reported](https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm) the revenue.

![Bar chart for one hour of an H100. Together pays one supplier about $1.3 now and about $2.3 from March 2027. It charges $3.99 in a cluster and $5.49 behind a model.](../../assets/charts/together-rent.svg)

**Figure 8. The renewal costs 72% more an hour, for a chip designed in 2022.** It covers half of the chips, and the supplier must first improve the network. Source: ChronoScale filings, [August](https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm) and [December 2026](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/form8-k.htm), grade A; the hourly rate is our division. The [press release](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/ex99-1.htm) with the 72% calls the buyer "an AI-native customer"; the filing that carries it names Together.

The gap between what it pays and what it charges is not profit. Idle hours, power for its own machines, staff and discounts come out of it. But the floor under the price is rising.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Together |
|---|---|---|
| [Baseten](baseten.md) | Engineers who tune your model with you | Cheaper chips, its own research |
| [Fireworks AI](fireworks-ai.md) | Quicker top tiers, AMD chips | Cheaper chips, whole clusters |
| [DeepInfra](deepinfra.md) | Cheaper tokens | Training, clusters, research help |
| CoreWeave, Nebius | More reliable clusters | Models ready to use |

SemiAnalysis knows several ["exceptionally unhappy customers"](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard) and ties the trouble to one rented site in Canada, with outages that lasted whole weekends. It adds that other sites may be better, and it also blames Together itself, for "unforced errors" of its support.

## Advantage test

![Bar chart of nine scores from 0 to 5. Talent scores 4. Capital, neutrality, customers, chips and influence over open source score 3. Data, lock-in and speed score 2.](../../assets/charts/together-advantage.svg)

**Figure 9. Many good marks, one strong one.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | From 4th of 9 to 19th of 22, by model |
| Workflow lock-in | 2 | Much in one account, on standard interfaces |
| Influence over open source | 3 | Its chief scientist leads FlashAttention; the code belongs to a university lab |
| Access to chips | 3 | Seven named suppliers; rising rents |
| Customer relationships | 3 | Decagon speaks for it, and its engineers tune models with customers. One point less for the unhappy cluster customers |
| Proprietary workload data | 2 | ATLAS learns from traffic; less is stored now |
| Talent | 4 | Authors of methods that everybody uses |
| Neutrality | 3 | Any open model, chips by NVIDIA |
| Access to capital | 3 | About $1.3B; rivals raised as much or more |

**Could a well-funded rival copy this in 12 months?** Much of it is already published. The kernels are open, and AI agents now write new ones, also at Together. The people are harder to copy.

**Verdict: temporary.** Together's people invent methods and publish them. That wins respect and staff. It does not keep a price up.

## Bull case, bear case

**Bull.** Open models replace closed ones for most work. Research lowers the cost of a token, clusters and tokens fill the same chips, and others pay for the buildings.

**Bear.** Open engines come closer. Rents rise while token prices fall. After a leak and two rating cuts, customers move to the next host on their list.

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
