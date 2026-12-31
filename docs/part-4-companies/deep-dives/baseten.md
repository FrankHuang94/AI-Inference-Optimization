# Baseten

**Type:** company deep dive 4.3.1 · **Checked:** 2026-12-31 · **Group:** inference cloud · **Sources:** company posts, SEC filings, suppliers' filings, five outside tests · **Reading time:** 10 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs open and custom AI models for other companies, and charges by the token or by the GPU-minute |
| Founded | 2019, San Francisco |
| Latest round | Series G, announced 3 December 2026: $3B in two parts, at $26B and $30B ([company release](https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/), grade D) |
| Revenue | We found no dollar figure from the company. See [Revenue](#revenue) |
| Chips | Rented |
| Verdict | **Temporary advantage.** Strong execution and customer ties; little that a well-funded rival could not copy |

(Conflict note: Anthropic made the author of this page. Altimeter, which co-led Baseten's last two rounds, also co-led Anthropic's [Series H](https://www.anthropic.com/news/series-h). Sands Capital, D. E. Shaw Ventures and NVIDIA have [invested in both](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), and so have [General Atlantic and WCM](https://www.anthropic.com/news/anthropic-raises-series-f-at-usd183b-post-money-valuation), [Sound Ventures, Google](https://www.anthropic.com/news/anthropic-series-c) (in Baseten through its sister CapitalG) and Spark Capital, whose partner joined Anthropic's board in 2023. Baseten's open models compete with Anthropic's Claude.)

Baseten rents GPUs from many clouds, tunes open engines, and sells the result with engineers who help.

## Founding story

Tuhin Srivastava, Philip Howes and Amir Haghighat [met at Gumroad](https://greylock.com/portfolio-news/baseten-self-serve-apps-for-ml/), an online store for creators, in 2012. They built models to catch fraud and struggled to run them in production. Srivastava and Howes later founded Shape, [bought by Reflektive](https://www.prnewswire.com/news-releases/reflektive-acquires-shape-leveraging-people-analytics-innovation-for-real-time-performance-management-and-growth-300669954.html) in 2018. Pankaj Gupta, a former Uber engineer, is the fourth founder.

The first product, in 2021, was a tool for building machine-learning apps, complete with a drag-and-drop screen editor. Haghighat has said that for three years ["the company wasn't working"](https://www.baseten.co/blog/building-the-future-of-ai-infrastructure-amir-haghighat/). The change came around 2022. Customers began putting AI models in front of users, where slow answers lose sales. Baseten dropped the app builder and kept the part that ran the models.

## Timeline

![Timeline from 2019 to December 2026, with product launches in blue, funding in orange and acquisitions in violet.](../../assets/svg/baseten-timeline.svg)

**Figure 1. Five quiet years, then five funding rounds in under two years.** Source: company posts and press releases, 2019 to December 2026, in `data/milestones.csv`.

![Bar chart of valuation by round: $200M in March 2024, $825M, $2.15B, $5B, $11B and $13B, then $26B and $30B in December 2026.](../../assets/charts/baseten-valuation.svg)

**Figure 2. The headline value rose about 14-fold in fifteen months.** Source: `data/funding.csv`; early values are press reports, 2024 to 2026.

**Read the last two rounds carefully.** Each was sold at two prices at once. Baseten's own blog gives only the higher number for the Series G. How the dollars split, and whether the values include the new money, is not disclosed. And announced is not received. A [filing](https://www.sec.gov/Archives/edgar/data/1865393/000186539326000004/primary_doc.xml) shows $1.096B of the $1.5B Series F sold by 29 June 2026. We found nothing later.

## What customers buy

![Three options: model APIs paid per token, dedicated inference paid per GPU-minute, and self-hosted or hybrid deployment at a contract price.](../../assets/svg/baseten-doors.svg)

**Figure 3. Three ways in, from least to most control.** Source: Baseten pricing page and documentation, 29 December 2026.

Around this core Baseten has added model training (Loops), closed rooms in which AI agents run code (Sandboxes) and a router. [Grid](https://www.baseten.co/products/grid/), a control layer for a company's coding agents, still has a waiting list. It bought Parsed and Blaxel and hired the team behind Inferless.

## Software stack

![Three layers. Private: capacity manager, tuned engine, speculation engine, router. Open source: vLLM, SGLang, TensorRT-LLM, Dynamo, ModelOpt, Truss. Rented: GPUs from more than 20 clouds.](../../assets/svg/baseten-stack.svg)

**Figure 4. Baseten owns the middle layer; the engines are shared with rivals and the chips belong to others.** Source: Baseten posts and docs, 2024 to 2026; supplier filings, August and October 2026.

Baseten says it uses ["OSS frameworks like TensorRT-LLM, SGLang, and vLLM"](https://www.baseten.co/blog/nvidia-dynamo-day-baseten-inference-stack/), picks one for each workload, and then hardens it. (OSS: open-source software.)

## Technical approach

Only techniques Baseten has documented appear here.

| Technique | What it says it does | Its own claim | Grade |
|---|---|---|---|
| [2.7 Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Keeps training the *guesser*, a small model that writes a draft for the large one, on live traffic | Median acceptance up 20% ([June 2026](https://www.baseten.co/blog/live-draft-model-training-for-speculative-decoding/)) | D |
| [2.11 Cache-aware routing](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Sends a request to the machine that already holds its opening | First word 50% sooner on one coding model ([October 2025](https://www.baseten.co/blog/how-baseten-achieved-2x-faster-inference-with-nvidia-dynamo/)) | D |
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Separate machines for reading and writing | Twice the tokens a second on GLM-5.2 ([June 2026](https://www.baseten.co/blog/how-we-built-the-worlds-fastest-api-for-glm-52/)) | D |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | 4-bit formats made in-house | Listed among several changes in the same GLM-5.2 post | D |
| [2.16 AI-written kernels](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents write GPU code used in production | Time for each step of a picture down 42.3% on Qwen-Image and 15.2% on FLUX.2; tokens a second up 5.5% on MiniMax M3 ([August 2026](https://www.baseten.co/blog/agentic-kernels-in-production/)) | D |

Conditions are missing for most of these. Baseten also publishes limits: its [stack guide](https://www.baseten.co/resources/guide/the-baseten-inference-stack/) says speculation is switched off when servers are busy. Another post says that [EAGLE guessers](https://www.baseten.co/blog/how-to-train-custom-eagle-3-heads-for-speculative-decoding) typically see 1.5 to 2.5 times lower latency in production, against the 4 to 6 times that papers report.

## The insight behind the company

**Treat every cloud as one pool.** GPUs were scarce in 2024, and no single supplier was enough. Baseten built software that spreads a customer's model across [more than 20 clouds](https://www.baseten.co/blog/how-we-secure-100-clusters-across-20-clouds/) and moves it when capacity runs short. That let Baseten grow without owning data centers.

Many customers want engineers, not only software, and Baseten sends its own.

## Contributions to open source

| Project | What the record shows, December 2026 |
|---|---|
| Truss | Baseten's own packaging tool, MIT license, first published July 2022 |
| NVIDIA Dynamo | About 50 commits since August 2025: 44 by one of its engineers from a private address, 8 from Baseten addresses |
| SGLang | Five commits from Baseten addresses in 2026, mostly fixes for new models |
| TensorRT-LLM | No commit from a Baseten address. In March 2026 NVIDIA took over [its code](https://github.com/basetenlabs/sa_spec) for one way of guessing, with credit |
| vLLM | No commit from a Baseten address in 2026 |

Baseten leads neither of the two main open engines. Inferact and RadixArk do.

**A risk below it.** NVIDIA has deleted the compiled path of TensorRT-LLM. Baseten's [documentation](https://docs.baseten.co/engines) still offered it in December 2026. Our reading ([page 3.3](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)): it must keep an old version alive itself or move those customers.

## Independent performance evidence

![Dot chart of six Baseten offers, each with a speed rank and a cost rank. The fast tier ranks 4 of 29 for speed and 20 for cost. Standard tiers rank from 2 of 9 to 20 of 29 for speed and from 3 to 17 for cost.](../../assets/charts/baseten-ranks.svg)

**Figure 5. The fast tier is near the front; most standard tiers are in the middle or behind.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/baseten), 30 December 2026; ranks are our count, grade B.

The site times how long an offer takes to finish a set of tasks. The figure shows every open model with at least eight measured offers, as on the pages of its rivals. On GLM-5.4 Baseten was 16th of 21 for speed but fourth cheapest per task. These are public APIs. Much of Baseten's business is private deployments that nobody outside can measure.

Four more outside tests, printed alike on the pages of all five hosts (`data/calc/outside_tests.csv`):

| Test | Baseten | Our other four hosts, where tested |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference), September 2026: 600 easy questions to ten sellers of GLM-5.3-Flash (B; the site also sells its tests to vendors) | 0.33 seconds for the typical answer and 3.2 for the slowest 1%, **first of ten** in both; 95.8% right, none failed | 0.57 to 1.95 and 3.3 to 17 seconds; 95.5% to 99.5% right, up to 4% failed |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), December 2025: hard questions, one model (B) | 4.7 points behind the best seller, ninth of twelve, through a marketplace | 0.1 to 2.4 points on this model; Modal not in it. The other tests stand on [their pages](fireworks-ai.md). Differences below about 4 [mean little](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/main/README.md), November 2025: orders to tools in the right form, two Kimi models (C; the free engines SGLang and vLLM as downloaded: 73% and 76% on the older model, 96% and 87% on the newer) | **72%** on the older one; not in the table of the newer | 72% to 100%; Modal not in it |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/main/README.md), late 2026, Kimi K3.1 Pro: tools, and 113 coding tasks (C; the maker itself: 97.2% and 75.5%) | 98.0%, and 74.6% | 98.6% to 100%, and 73.5% to 76.4%; DeepInfra not in it |

**Rooms for agents.** In a [test by ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti) of 25 December 2026, 100 rooms at once, Baseten's Blaxel opened a room in 0.32 seconds in the middle, 9th of 55 (grade C; the tester sells a router to these sellers).

Moonshot makes the Kimi models. It gave [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/) the weights of Kimi K3 early, and [Fireworks](https://fireworks.ai/models/kimi.md), [Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) and [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) call themselves its partners.

## Customer case study

**Zed, a code editor, February 2025.** Zed was about to launch a feature that predicts a programmer's next edit, before the programmer moves on. Its [stated targets](https://zed.dev/blog/edit-prediction) were 200 milliseconds for the typical request and 500 for the slowest tenth. At first it was "way over our latency budget".

Zed then chose Baseten. The [listed changes](https://www.baseten.co/resources/customers/zed-industries-serves-2x-faster-code-completions-with-baseten/) were a different engine (TensorRT-LLM in place of vLLM), KV caching, tuned speculative decoding and machines in more regions.

![Three bar pairs with the previous provider set to 100. Slowest-tenth latency falls to 55, throughput rises to 360, and GPUs for the same traffic fall to 28 by our arithmetic.](../../assets/charts/baseten-zed.svg)

**Figure 6. Zed confirms the targets were met; the multiples come from Baseten.** Source: Zed, 13 February 2025; Baseten, 25 July 2025, grade D.

**Checking the arithmetic.** 3.6 times the throughput means the same traffic needs 1 ÷ 3.6 = 28% of the GPUs, if load is steady. Milliseconds, GPU type and price were not published. The switch took less than a day, says Baseten. That ease would also let the customer leave.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Zed](https://zed.dev/blog/edit-prediction), [Harvey](https://www.harvey.ai/blog/post-training-open-legal-agents-with-baseten-research) |
| Quoted by name in Baseten or press material | [Abridge](https://markets.financialcontent.com/stocks/article/bizwire-2026-1-23-baseten-raises-300m-at-a-5b-valuation-to-power-a-multi-model-future), [Canva](https://www.unite.ai/?p=547727) |
| Joint case study with numbers | [Notion](https://www.baseten.co/resources/customers/how-notion-acheived-2-3x-lower-latency-with-ai-meeting-notes/), [OpenEvidence](https://www.baseten.co/resources/customers/openevidence-delivers-instant-medical-information-with-baseten/), [Speechify](https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/), [Writer](https://www.baseten.co/resources/customers/writer/), [Superhuman](https://www.baseten.co/resources/customers/superhuman/) and others |
| Named in the customer's legal list of suppliers | 94 companies in [one index](https://thirdpartyindex.com/vendors/baseten), more than at the other hosts here, among them HubSpot, Datadog, Zendesk, Vercel and Cursor |
| Named by Baseten only | [Cognition and Coinbase](https://www.baseten.co/blog/announcing-our-series-g/), [Clay](https://www.baseten.co/blog/announcing-baseten-s-300m-series-e/) |

Harvey [also works with Fireworks](https://harvey.ai/blog/post-training-update-harvey-tenet). Many customers use two hosts, and that limits what either can charge.

## Pricing

![Dot chart of GPU-hour prices for H100, B200 and B300 across eight providers. Baseten is above DeepInfra, Modal, Together, Lambda and Nebius, at or below Fireworks, and below CoreWeave.](../../assets/charts/baseten-gpu-prices.svg)

**Figure 7. Baseten lists a B300 at $15.00 an hour; one three-year order works out at about $4.52 if every hour is billed.** Source: provider price pages, 29 and 30 December 2026; WhiteFiber filing, August 2026; `data/gpu_prices.csv`.

The two prices are for different things: a three-year order for 1,392 chips, or by the minute with software and support. Without a contract a B300 costs $5.62 to $18.80 an hour at 28 sellers, $9.25 in the middle ([page 4.3.6](deepinfra.md)). None of these gaps is a margin.

Modal bills processor and memory on top. For the same whole machine with an H100 it asks $5.61 and Baseten $6.50, a gap of 14% and not of 34%.

Of eleven models that Baseten and Fireworks both sell, ten cost the same, and one is dearer at Baseten. Per million tokens, input then output:

| Model | Baseten | Fireworks |
|---|---|---|
| Kimi K3.1 Pro | $2.00 / $10.00 | $2.00 / $10.00 |
| DeepSeek V4.1 Flash 1214 | $0.25 / $1.00 | $0.15 / $0.60 |
| GLM-5.3 | $1.40 / $4.40 | $1.40 / $4.40 |

For text seen before it depends on the model: GLM-5.3 costs $0.14 at Baseten and $0.26 at Fireworks, DeepSeek V4.1 Flash 1214 $0.005 and $0.003. Baseten's fast tiers cost 1.5 to 2 times its standard rate.

## Revenue

We found **no revenue figure in dollars** published by Baseten.

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| About $200M, then about $600M | Run rate: last month × 12 | Start and end of Q1 2026 | One unnamed source, The Information, [relayed by PYMNTS](https://www.pymnts.com/news/investment-tracker/2026/inference-firm-baseten-eyes-funding-round-at-11-billion-valuation/) | E |
| About 20 times the year before | Growth multiple; no dollars | Year to June 2026 | [Company post](https://www.baseten.co/blog/announcing-our-series-f/) | D |
| Tripled since June | Run rate; no base given | June to December 2026 | Company release | D |
| Customers' spending above 400% of a year earlier | Net dollar retention | Year to December 2026 | Company release | D |

Some sites multiply these numbers into a December figure. We do not, because no June figure was disclosed. Margin and profit are not public either.

## Compute

Baseten rents. Its own guide says GPUs must be reserved from clouds in blocks, for long periods. Two suppliers' filings show the size of recent promises:

- **WhiteFiber:** 1,392 NVIDIA B300 GPUs for 36 months, about $165.2M ([10-Q, August 2026](https://www.sec.gov/Archives/edgar/data/2042022/000121390026088026/ea0300877-10q_whitefiber.htm), grade A). That works out at $4.52 per GPU-hour.
- **ChronoScale:** about 4 megawatts for three years, subject to financing ([10-Q, October 2026](https://www.sec.gov/Archives/edgar/data/1549084/000162828026065876/chrn-20260831.htm), grade A).

Long orders secure supply, and become a burden if demand slows. Baseten is said to think about GPUs of its own ([a site relaying Bloomberg](https://finance.biggo.com/news/ae91b721-71e7-4269-93dd-43a9b0b59741), grade E).

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Baseten |
|---|---|---|
| [Fireworks AI](fireworks-ai.md) | Its own engine; larger disclosed revenue | More control over a custom deployment |
| [Together AI](together-ai.md) | Lower GPU list prices; publishes its own research | Hands-on engineers |
| [Modal](modal.md) | Any code, not only models; no contract | One price for the whole machine; can run in the customer's own cloud |
| Big clouds | Existing contracts and data | Speed, and freedom to use many clouds. Microsoft [sells models served by Baseten](https://www.baseten.co/blog/baseten-is-now-available-on-microsoft-foundry/) since November 2026 |
| Do it yourself with vLLM | No markup | Skills, time |

**Why customers leave.** We found no named customer who has said it left. [Runpod](https://docs.runpod.io/migrate/baseten.md) and [fal](https://fal.ai/docs/documentation/development/migrate-from-baseten.md) print guides for moving off Baseten.

**Reliability.** Baseten advertises [99.99% uptime](https://www.baseten.co/blog/how-we-built-multi-cloud-capacity-management/). Its [status page](https://status.baseten.co/history) lists 64 incidents from July to 21 December 2026, 15 of them major or critical. One took every shared model API down for 21 minutes on 11 November. Rivals count by other rules (`data/calc/status_pages.csv`).

**Security.** In July 2026 the security firm Strix, a possible customer, [found a key](https://www.strix.ai/blog/baseten-harbor-github-pat-takeover) of 2023 in a public program file. It gave full rights to Baseten's main code and to private code made for single customers, which the finder did not open. The hole was closed within a day. We found no public word on whether others had used the key (grade C).

## Advantage test

![Bar chart of nine advantage scores from 0 to 5. Customer relationships score 4. Access to chips, talent, neutrality and access to capital score 3. The other four score 2.](../../assets/charts/baseten-advantage.svg)

**Figure 8. The clearest strength is customer relationships, not something unique in the software.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Fast tier near the front, first of ten in one test; standard tiers often behind |
| Workflow lock-in | 2 | Broad product, but standard interfaces and open packaging |
| Influence over open source | 2 | Contributes; leads no main engine |
| Access to chips | 3 | Many suppliers and long orders, all rented |
| Customer relationships | 4 | Zed and Harvey speak for themselves, and its engineers build with them |
| Proprietary workload data | 2 | Learns from live traffic, but keeps no customer data by default |
| Talent | 3 | Strong team in a small market where people move |
| Neutrality | 3 | Any open model, many clouds; documented production is all NVIDIA |
| Access to capital | 3 | More than $5B announced since 2025, but rivals raise large rounds too: Fireworks [closed $1.5B](https://www.orrick.com/News/2026/07/Fireworks-AI-Closes-Over-1-5-Billion-in-Series-D-Funding) in July 2026 |

**Could a well-funded rival copy this in 12 months?** Most of the software, yes. The engines are open, and AI systems already write kernels, including Baseten's. The multi-cloud supply network and the customer relationships would take longer.

**Verdict: temporary.** Any speed lead has to be won again with each new model. The customer ties are worth more, but customers can and do use two suppliers.

## Bull case, bear case

**Bull.** Companies replace expensive closed models with cheaper open ones. They want help and one supplier for training, serving and agents. Baseten becomes the default, and its live traffic makes its guessers and routing better than anyone's.

**Bear.** Open engines and AI-written kernels erase speed differences. Customers split traffic between providers and push prices down. Baseten is left with long GPU contracts and falling prices.

**The fact that would settle it:** gross margin after GPU costs, together with how much of the growth comes from a few large customers. Neither is public. A stock-market filing would show both.

The nearest semiconductor comparison is an outsourced assembly and test company in a boom: real skill and full lines, but the customer owns the design and the supplier owns the scarce input. It breaks down because a change of supplier is quick here, for Baseten and for its customers alike.

## Related pages

- [Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md)
- [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) and [TensorRT-LLM](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md), engines that it builds on
- [Fireworks AI](fireworks-ai.md), [Together AI](together-ai.md), [Modal](modal.md), [DeepInfra](deepinfra.md)
- [Baseten, Fireworks and Together compared](../comparisons/01-baseten-fireworks-together.md)
- [DeepSeek's inference system](../../part-2-techniques/case-studies/02-deepseek-inference-system.md), for unit costs at full load

## Sources

- [D] Baseten (2026-12-03). Series G release, reposted by General Atlantic. <https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/>
- [A] SEC Form D filings, Baseten Labs, Inc. (2021, 2026). <https://www.sec.gov/Archives/edgar/data/1865393/000186539326000004/primary_doc.xml>
- [A] WhiteFiber 10-Q (2026-08-12). <https://www.sec.gov/Archives/edgar/data/2042022/000121390026088026/ea0300877-10q_whitefiber.htm>
- [A] ChronoScale 10-Q (2026-10-14). <https://www.sec.gov/Archives/edgar/data/1549084/000162828026065876/chrn-20260831.htm>
- [A] Baseten pricing page, opened 2026-12-29. <https://www.baseten.co/pricing>
- [B] Artificial Analysis provider benchmarks, opened 2026-12-30. <https://artificialanalysis.ai/providers/baseten>
- [C] Zed (2025-02-13). Edit prediction. <https://zed.dev/blog/edit-prediction>
- [C] Baseten engineering posts and founder interview, 2024 to 2026. <https://www.baseten.co/blog>
- [E] PYMNTS (2026-05-27), relaying The Information. <https://www.pymnts.com/news/investment-tracker/2026/inference-firm-baseten-eyes-funding-round-at-11-billion-valuation/>
