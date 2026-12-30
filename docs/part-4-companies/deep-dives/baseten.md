# Baseten

**Type:** company deep dive 4.3.1 · **Checked:** 2026-12-29 · **Group:** inference cloud · **Sources:** company posts, SEC filings, suppliers' filings, one independent benchmark · **Reading time:** 10 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs open and custom AI models for other companies, and charges by the token or by the GPU-minute |
| Founded | 2019, San Francisco |
| Latest round | Series G, announced 3 December 2026: $3B in two parts, at $26B and $30B ([company release](https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/), grade D) |
| Revenue | We found no dollar figure from the company. See [Revenue](#revenue) |
| Chips | Rented |
| Verdict | **Temporary advantage.** Strong execution and customer ties; little that a well-funded rival could not copy |

Baseten calls itself the "operating system for intelligence". In plain terms, it rents GPUs from many clouds, tunes open-source engines, and sells the result with hands-on engineering help.

## Founding story

Tuhin Srivastava, Philip Howes and Amir Haghighat [met at Gumroad](https://greylock.com/portfolio-news/baseten-self-serve-apps-for-ml/), an online store for creators, in 2012. They built models to catch fraud and struggled to run them in production. Srivastava and Howes later started Shape, a workplace-analytics company, [bought by Reflektive](https://www.prnewswire.com/news-releases/reflektive-acquires-shape-leveraging-people-analytics-innovation-for-real-time-performance-management-and-growth-300669954.html) in 2018. Pankaj Gupta, a former Uber engineer, is the fourth founder.

The first product, in 2021, was a tool for building machine-learning apps, complete with a drag-and-drop screen editor. It did not take off. Haghighat has said that for three years ["the company wasn't working"](https://www.baseten.co/blog/building-the-future-of-ai-infrastructure-amir-haghighat/). The change came around 2022. Customers began putting AI models in front of users, where slow answers lose sales. Baseten dropped the app builder and kept the part that ran the models.

## Timeline

![Timeline from 2019 to December 2026, with product launches in blue, funding in orange and acquisitions in violet.](../../assets/svg/baseten-timeline.svg)

**Figure 1. Five quiet years, then five funding rounds in under two years.** Source: company posts and press releases, 2019 to December 2026, in `data/milestones.csv`.

![Bar chart of valuation by round: $200M in March 2024, $825M, $2.15B, $5B, $11B and $13B, then $26B and $30B in December 2026.](../../assets/charts/baseten-valuation.svg)

**Figure 2. The headline value rose about 14-fold in fifteen months.** Source: `data/funding.csv`; early values are press reports, 2024 to 2026.

**Read the last two rounds carefully.** Each was sold at two prices at once. Baseten's own blog gives only the higher number for the Series G. The split of dollars between the two prices is not disclosed, and neither is whether the values are before or after the new money. Announced is also not the same as received. A [filing](https://www.sec.gov/Archives/edgar/data/1865393/000186539326000004/primary_doc.xml) shows $1.096B of the $1.5B Series F sold by 29 June 2026. We found no later update, and no filing for the Series G.

## What customers buy

![Three options: model APIs paid per token, dedicated inference paid per GPU-minute, and self-hosted or hybrid deployment at a contract price.](../../assets/svg/baseten-doors.svg)

**Figure 3. Three ways in, from least to most control.** Source: Baseten pricing page and documentation, 29 December 2026.

Around this core Baseten has added model training (Loops), a service that picks a model for each request (Router), and isolated machines for AI agents (Sandboxes). To speed this up it bought Parsed and Blaxel and hired the team behind Inferless. No prices were disclosed.

## Software stack

![Three layers. Private: capacity manager, tuned engine, speculation engine, router. Open source: vLLM, SGLang, TensorRT-LLM, Dynamo, ModelOpt, Truss. Rented: GPUs from more than 20 clouds.](../../assets/svg/baseten-stack.svg)

**Figure 4. Baseten owns the middle layer; the engines are shared with rivals and the chips belong to others.** Source: Baseten posts and docs, 2024 to 2026; supplier filings, August and October 2026.

Baseten says it uses ["OSS frameworks like TensorRT-LLM, SGLang, and vLLM"](https://www.baseten.co/blog/nvidia-dynamo-day-baseten-inference-stack/), picks one for each workload, and then hardens it. OSS means open-source software. ([Our vLLM page](../../part-3-frameworks/deep-dives/3.01-vllm.md) explains what such an engine does.)

## Technical approach

Only techniques Baseten has documented appear here.

| Technique | What it says it does | Its own claim | Grade |
|---|---|---|---|
| [2.7 Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Keeps training the guesser on live traffic | Median acceptance up 20% ([June 2026](https://www.baseten.co/blog/live-draft-model-training-for-speculative-decoding/)) | D |
| 2.11 Cache-aware routing | Sends a request to the machine that already holds its opening | First word 50% sooner on one coding model ([October 2025](https://www.baseten.co/blog/how-baseten-achieved-2x-faster-inference-with-nvidia-dynamo/)) | D |
| 2.8 Prefill and decode split | Separate machines for reading and writing | Twice the tokens a second on GLM-5.2 ([June 2026](https://www.baseten.co/blog/how-we-built-the-worlds-fastest-api-for-glm-52/)) | D |
| 2.6 Quantization | 4-bit formats made in-house | Listed among several changes in the same GLM-5.2 post | D |
| [2.16 AI-written kernels](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents write GPU code used in production | Time for each step of a picture down 42.3% on Qwen-Image and 15.2% on FLUX.2; tokens a second up 5.5% on MiniMax M3 ([August 2026](https://www.baseten.co/blog/agentic-kernels-in-production/)) | D |

Conditions are incomplete for most of these, which is why the grade is D. Baseten does publish limits as well as wins. Its [stack guide](https://www.baseten.co/resources/guide/the-baseten-inference-stack/) says speculation is switched off when servers are busy. Another post says that [EAGLE guessers](https://www.baseten.co/blog/how-to-train-custom-eagle-3-heads-for-speculative-decoding) typically see 1.5 to 2.5 times lower latency in production, against the 4 to 6 times that papers report.

## The insight behind the company

**Treat every cloud as one pool.** GPUs were scarce in 2024, and no single supplier was enough. Baseten built software that spreads a customer's model across [many clouds and regions](https://www.baseten.co/blog/how-we-secure-100-clusters-across-20-clouds/) and moves it when capacity runs short. It counts more than 20 clouds and 100 clusters. That solved the problem customers felt most, and it let Baseten grow without owning data centers.

The second insight was commercial. Many customers want engineers, not only software. Baseten sends its own to tune the model with the customer.

## Contributions to open source

We checked the code repositories rather than the marketing.

| Project | What the record shows, December 2026 |
|---|---|
| Truss | Baseten's own packaging tool, MIT license, first published July 2022 |
| NVIDIA Dynamo | Steady contributor: about 50 commits since August 2025 |
| SGLang | A few commits, mostly fixes for new models |
| TensorRT-LLM, vLLM | Little or nothing from Baseten addresses |

Baseten leads none of the main engines. It depends on projects steered by others, including Inferact, RadixArk and NVIDIA.

## Independent performance evidence

![Dot chart of eight Baseten endpoints, each with a speed rank and a cost rank. The two fast tiers rank 2 of 24 and 4 of 28 for speed. Standard tiers range from 2 of 4 to 14 of 18.](../../assets/charts/baseten-ranks.svg)

**Figure 5. Baseten's fast tiers are near the front; most of its standard tiers are in the middle or behind.** Source: [Artificial Analysis](https://artificialanalysis.ai/providers/baseten), 29 December 2026; ranks are our count.

Artificial Analysis times how long each public endpoint takes to finish a set of test tasks. The figure shows all eight Baseten endpoints for which the pages we opened gave that measure. The site does not know the chips behind most endpoints, so we grade it B.

Speed is not the whole story. On GLM-5.4 Baseten was 14th of 18 for speed but fourth cheapest per task. "Fast" tiers cost more, so speed there is partly a pricing choice. And these are public APIs, while much of Baseten's business is private deployments that nobody outside can measure.

A [September 2025 post](https://www.baseten.co/blog/announcing-baseten-150m-series-d/) claims Baseten wins 95% of direct customer trials by 40% to 50%. It gives no conditions, so we give it no weight.

## Customer case study

**Zed, a code editor, February 2025.** Zed was about to launch a feature that predicts a programmer's next edit. The answer must appear before the programmer moves on. Its [stated targets](https://zed.dev/blog/edit-prediction) were 200 milliseconds for the typical request and 500 for the slowest tenth. At first it was "way over our latency budget".

After a short contest between providers, Zed chose Baseten. The [listed changes](https://www.baseten.co/resources/customers/zed-industries-serves-2x-faster-code-completions-with-baseten/) were a different engine (TensorRT-LLM in place of vLLM), KV caching, tuned speculative decoding and machines in more regions.

![Three bar pairs with the previous provider set to 100. Slowest-tenth latency falls to 55, throughput rises to 360, and GPUs for the same traffic fall to 28 by our arithmetic.](../../assets/charts/baseten-zed.svg)

**Figure 6. Zed confirms the targets were met; the multiples come from Baseten.** Source: Zed, 13 February 2025; Baseten, 25 July 2025, grade D.

**Checking the arithmetic.** 3.6 times the throughput means the same traffic needs 1 ÷ 3.6 = 28% of the GPUs, if load is steady. Actual milliseconds before and after, GPU type and price were not published. So we can check the logic but not the result.

**The other lesson.** Zed says it kept full view of the deployment. Baseten says the switch took less than a day with no code changes. That ease brought the customer in, and it would let the customer leave.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Zed](https://zed.dev/blog/edit-prediction), [Harvey](https://www.harvey.ai/blog/post-training-open-legal-agents-with-baseten-research) |
| Quoted by name in Baseten or press material | [Abridge](https://markets.financialcontent.com/stocks/article/bizwire-2026-1-23-baseten-raises-300m-at-a-5b-valuation-to-power-a-multi-model-future), [Canva](https://www.unite.ai/?p=547727) |
| Joint case study with numbers | [Notion](https://www.baseten.co/resources/customers/how-notion-acheived-2-3x-lower-latency-with-ai-meeting-notes/), [OpenEvidence](https://www.baseten.co/resources/customers/openevidence-delivers-instant-medical-information-with-baseten/), [Speechify](https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/), [Writer](https://www.baseten.co/resources/customers/writer/), [Superhuman](https://www.baseten.co/resources/customers/superhuman/) and others |
| Named by Baseten only | [Cursor](https://www.baseten.co/blog/announcing-our-series-f/), [Cognition and Coinbase](https://www.baseten.co/blog/announcing-our-series-g/), [Clay](https://www.baseten.co/blog/announcing-baseten-s-300m-series-e/) |

Harvey [also works with Fireworks](https://harvey.ai/blog/post-training-update-harvey-tenet). Using two providers at once is common, and it limits either one's pricing power. How much revenue comes from the largest customers is not disclosed.

## Pricing

![Dot chart of GPU-hour prices for H100, B200 and B300 across seven providers. Baseten is above Modal, Together, Lambda and Nebius, at or below Fireworks, and below CoreWeave.](../../assets/charts/baseten-gpu-prices.svg)

**Figure 7. Baseten lists a B300 at $15.00 an hour; one three-year order works out at about $4.52 if every hour is billed.** Source: provider price pages, 29 December 2026; WhiteFiber filing, August 2026; `data/gpu_prices.csv`.

The two prices are for different things. One is a three-year order for 1,392 chips, planned to start in late 2026. The other is by the minute, with software, support and idle time included. A fairer middle point is the $9.50 that Lambda and Nebius charge for a bare B300 on demand. None of these gaps is a margin. They show where a margin must come from: keeping rented chips busy.

Rivals' figures are not fully alike either. Modal bills processor and memory on top. For an H100 with the same 16 processors and 118 GiB, Modal's list price is $5.61 and Baseten's $6.50, a gap of 14% and not of 34%.

Token prices match Fireworks on several models and differ both ways on others. Per million tokens, input then output:

| Model | Baseten | Fireworks |
|---|---|---|
| Kimi K3.1 Pro | $2.00 / $10.00 | $2.00 / $10.00 |
| DeepSeek V4.1 Flash 1214 | $0.25 / $1.00 | $0.15 / $0.60 |
| gpt-oss-120b | $0.10 / $0.50 | $0.15 / $0.60 |

Fireworks' price page still shows gpt-oss-120b. Its [change log](https://docs.fireworks.ai/updates/changelog) says that the shared service dropped the model on 20 November 2026.

Baseten's fast tiers cost 1.5 to 2 times its standard rate.

## Revenue

We found **no revenue figure in dollars** published by Baseten.

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| About $200M, then about $600M | Run rate: last month × 12 | Start and end of Q1 2026 | One unnamed source, The Information, [relayed by PYMNTS](https://www.pymnts.com/news/investment-tracker/2026/inference-firm-baseten-eyes-funding-round-at-11-billion-valuation/) | E |
| About 20 times the year before | Growth multiple; no dollars | Year to June 2026 | [Company post](https://www.baseten.co/blog/announcing-our-series-f/) | D |
| Tripled since June | Run rate; no base given | June to December 2026 | Company release | D |
| Customers' spending above 400% of a year earlier | Net dollar retention | Year to December 2026 | Company release | D |

Some sites multiply these numbers and print a December figure. We do not, because we found no disclosed June starting point. Gross margin and profit are not disclosed either.

## Compute

Baseten rents. Its own guide says GPUs must be reserved from clouds in blocks, for long periods. Two suppliers' filings show the size of recent promises:

- **WhiteFiber:** 1,392 NVIDIA B300 GPUs for 36 months, about $165.2M ([10-Q, August 2026](https://www.sec.gov/Archives/edgar/data/2042022/000121390026088026/ea0300877-10q_whitefiber.htm), grade A). That works out at $4.52 per GPU-hour.
- **ChronoScale:** about 4 megawatts for three years, subject to financing ([10-Q, October 2026](https://www.sec.gov/Archives/edgar/data/1549084/000162828026065876/chrn-20260831.htm), grade A).

Long orders cut both ways. They secure supply while GPU rents rise. They become a burden if demand slows. Baseten is reportedly exploring buying its own GPUs and data-center capacity. We could read that only on [a site relaying Bloomberg](https://finance.biggo.com/news/ae91b721-71e7-4269-93dd-43a9b0b59741), so treat it as grade E.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Baseten |
|---|---|---|
| [Fireworks AI](fireworks-ai.md) | Its own engine; larger disclosed revenue | More control over a custom deployment |
| [Together AI](together-ai.md) | Lower GPU list prices; publishes its own research | Hands-on engineers |
| [Modal](modal.md) | Any code, not only models; no contract | One price for the whole machine; can run in the customer's own cloud |
| Big clouds | Existing contracts and data | Speed, and freedom to use many clouds |
| Do it yourself with vLLM | No markup | Skills and time |

**Why customers leave.** We found no named customer who has said it left. We did find that [Runpod](https://docs.runpod.io/migrate/baseten.md) and [fal](https://fal.ai/docs/documentation/development/migrate-from-baseten.md) publish step-by-step guides for moving off Baseten.

**Reliability.** Baseten advertises [99.99% uptime](https://www.baseten.co/blog/how-we-built-multi-cloud-capacity-management/). Its [status page](https://status.baseten.co/history) lists 64 incidents from July to 21 December 2026: 1 critical, 14 major and 49 minor. The critical one took every shared model API down for 21 minutes on 11 November. The page does not say how many customers each one touched, so it neither proves nor disproves the claim. We did not count rivals' incidents.

## Advantage test

Each factor gets a score from 0 to 5: 0 none, 1 weak, 2 some, 3 clear but copyable, 4 strong, 5 hard to copy with proof.

![Bar chart of nine advantage scores from 0 to 5. Customer relationships score 4. GPU access, talent, neutrality and access to capital score 3. The other four score 2.](../../assets/charts/baseten-advantage.svg)

**Figure 8. The clearest strength is customer relationships, not something unique in the software.** Source: this repo's judgment, December 2026; evidence for and against each score is in `data/calc/baseten_advantage.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Fast tiers near the front; standard tiers often behind |
| Workflow lock-in | 2 | Broad product, but standard interfaces and open packaging |
| Influence over open source | 2 | Contributes; leads no main engine |
| Access to GPUs | 3 | Many suppliers and long orders, all rented |
| Customer relationships | 4 | Embedded engineers; customers who speak publicly |
| Proprietary workload data | 2 | Learns from live traffic, but keeps no customer data by default |
| Talent | 3 | Strong team in a small market where people move |
| Neutrality | 3 | Any open model, many clouds; documented production is all NVIDIA |
| Access to capital | 3 | More than $5B announced since 2025, but rivals raise large rounds too: Fireworks [announced $1.5B](https://finance.yahoo.com/technology/ai/articles/fireworks-raises-1-5-billion-130000636.html) in July 2026 |

**Could a well-funded rival copy this in 12 months?** Most of the software, yes. The engines are open, and AI systems already write kernels, including Baseten's. The multi-cloud supply network and the customer relationships would take longer.

**Verdict: temporary.** Any speed lead has to be won again with each new model. The customer ties are worth more, but customers can and do use two suppliers.

## Bull case, bear case

**Bull.** Companies replace expensive closed models with cheaper open ones. They want help and one supplier for training, serving and agents. Baseten becomes the default, and its live traffic makes its guessers and routing better than anyone's.

**Bear.** Open engines and AI-written kernels erase speed differences. Customers split traffic between providers and push prices down. Baseten is left with long GPU contracts and falling prices.

**The fact that would settle it:** gross margin after GPU costs, together with how much of the growth comes from a few large customers. Neither is public. A stock-market filing would show both.

The nearest semiconductor comparison is an outsourced assembly and test company in a boom: real skill and full lines, but the customer owns the design and the supplier owns the scarce input. It breaks down because moving work to a new supplier is quick here, for Baseten and for its customers alike.

## Related pages

- [Speculative decoding](../../part-2-techniques/cards/2.07-speculative-decoding.md)
- [vLLM deep dive](../../part-3-frameworks/deep-dives/3.01-vllm.md)
- [DeepSeek's inference system](../../part-2-techniques/case-studies/02-deepseek-inference-system.md), for unit costs at full load

## Sources

- [D] Baseten (2026-12-03). Series G release, reposted by General Atlantic. <https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/>
- [A] SEC Form D filings, Baseten Labs, Inc. (2021, 2026). <https://www.sec.gov/Archives/edgar/data/1865393/000186539326000004/primary_doc.xml>
- [A] WhiteFiber 10-Q (2026-08-12). <https://www.sec.gov/Archives/edgar/data/2042022/000121390026088026/ea0300877-10q_whitefiber.htm>
- [A] ChronoScale 10-Q (2026-10-14). <https://www.sec.gov/Archives/edgar/data/1549084/000162828026065876/chrn-20260831.htm>
- [A] Baseten pricing page, opened 2026-12-29. <https://www.baseten.co/pricing>
- [B] Artificial Analysis provider benchmarks, opened 2026-12-29. <https://artificialanalysis.ai/providers/baseten>
- [C] Zed (2025-02-13). Edit prediction. <https://zed.dev/blog/edit-prediction>
- [C] Baseten engineering posts and founder interview, 2024 to 2026. <https://www.baseten.co/blog>
- [E] PYMNTS (2026-05-27), relaying The Information. <https://www.pymnts.com/news/investment-tracker/2026/inference-firm-baseten-eyes-funding-round-at-11-billion-valuation/>
