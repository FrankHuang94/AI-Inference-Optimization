# 4.4.2 Large clouds and GPU clouds: six short profiles

**Type:** short profiles 4.4.2 · **Checked:** 2026-12-31 · **Question:** with what software do the clouds run models, and what does a developer get? · **Reading time:** 15 minutes

## How to read these profiles

This page covers Amazon, Google, Microsoft, Nebius, CoreWeave and DigitalOcean. Every profile has the same order: the firm, the offer and its price, the software, outside evidence, trouble, our judgment. The subject is the software under the service, not the data centers.

- **"17th of 21 by time"** is a place in the list of sellers of one model at Artificial Analysis on 30 December 2026. It goes by the minutes that a seller needs for one task of the tester's set. We counted the places (`data/calc/seller_ranks.csv`, grade B). For Google and Microsoft we have none, because the site's terms forbid automated reading. More tests stand for all sellers alike in [one table](README.md#the-same-tests-for-all-who-sell-tokens).
- **"Read" and "written"** in a price mean a million tokens of the question and of the answer.
- **None of the six says in dollars what running models brings.** CoreWeave comes closest.
- **All six run open engines somewhere.** Amazon and Nebius name an engine of their own for open models. Google serves Gemini on software of its own ([page 4.7](../4.07-in-house-teams.md)).

![Bar chart of the price of one H200 chip for one hour with the seller's serving software: DigitalOcean 4.47 dollars, Hugging Face 5.00, Nebius 5.60, FriendliAI 7.00, CoreWeave 8.14, AWS and Microsoft 9.10, Google 12.00.](../../assets/charts/clouds-hour.svg)

**Figure 1. The same chip, managed by the seller, at prices 2.7 times apart.** Source: price lists of December 2026, `data/calc/h200_hour.csv`; Nebius by the press. Machines differ in processor and memory.

(Conflict note: Anthropic made the author of this page. Amazon, Google and Microsoft own parts of Anthropic, sell its Claude models and rent it computing power. CoreWeave has a [contract](https://coreweave.com/news/coreweave-announces-multi-year-agreement-with-anthropic) with Anthropic over several years. NVIDIA has invested in Nebius, CoreWeave and [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), Accel in Nebius and Anthropic, Coatue in CoreWeave and Anthropic. DigitalOcean resells Claude. In June 2026 an American export order forbade foreigners to use two Claude models, Fable 5 and Mythos 5. Anthropic could not tell who was one and shut both off for everybody, on the three large clouds as well. (Mythos 5 had been open to chosen partners only.) The order was [lifted on 30 June](https://techcrunch.com/2026/06/30/trump-drops-restrictions-on-anthropics-mythos-and-fable-models/). By the press the order went back to a [finding of Amazon's researchers](https://www.itpro.com/technology/artificial-intelligence/why-the-us-imposed-export-controls-on-anthropics-fable-and-mythos-models-and-why-theyve-been-lifted).)

## AWS

**The firm.** Part of Amazon. All of AWS took in [$46.0 billion](https://www.sec.gov/Archives/edgar/data/0001018724/000101872426000038/amzn-20260930xex991.htm) in the third quarter of 2026. Its service for models, Bedrock, gives no amount.

**Offer and price.** Answers by the token (Bedrock) or a server by the hour (SageMaker). Priority costs 75% more, slow work half. Amazon's own open model Ergo 1.0 costs $1.00 for a million tokens read and $3.00 written.

**Software.** Under Bedrock runs [Mantle](https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints.html), an engine of its own and closed. Six engineers built it in 76 days with Amazon's coding agent Kiro, its [yearly letter](https://www.aboutamazon.com/news/innovation-at-amazon/andy-jassy-amazon-reinvention) says (grade D). Another account speaks of nine and of four to five months ([page 4.7](../4.07-in-house-teams.md)). Kiro offers Claude among other models. Which one was used is not said. Most of Bedrock runs on Amazon's own chip Trainium. Whoever wants to run models on Trainium takes an [open plug-in for vLLM](https://raw.githubusercontent.com/vllm-project/vllm-neuron/1c45123d3f14f50adbf80457eb80fd7726af8d05/README.md), ready for general use since November 2026. Its list of tested models has no DeepSeek, Kimi or GLM. A developer needs a key and an address in the style of OpenAI or Anthropic.

**Outside evidence.** Uneven for right answers: first, 14th and 16th of 18 in December 2025, at three settings of effort. The setting seems to have had no effect there (our reading). Near the end for cost. GLM-5.4 stands 17th of 21 by time and 18th by cost, the fast Kimi K3.1 Pro 5th and 17th of 22.

![Bar chart of days from the first sale of an open model to Bedrock: DeepSeek V3.2 71, Kimi K2.5 14, GLM 5 35, DeepSeek V4 not there after 251, Kimi K3 64, GLM 5.3 48, DeepSeek V4.1 Flash not there after 112, Kimi K3.1 Pro 12, GLM 5.4 2.](../../assets/charts/clouds-aws.svg)

**Figure 2. Two days, or never.** Source: AWS notices and first listings at OpenRouter, 2025 and 2026, our count, `data/calc/bedrock_days.csv`, grade B.

**Trouble.** The chief information officer of Capitec Bank speaks of ["Bedrock lag"](https://andrewbaker.ninja/2026/08/21/aws-bedrock-model-lag-when-your-ai-platform-leaves-you-a-generation-behind/). And what comes may soon go: [Kimi K3](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html) and GLM 5.3 end on 30 January 2027, after 134 and 117 days. The American database of flaws lists eight holes of 2026 in its kit for agents, AgentCore, two of them rated 9.0 of 10 (our count; [an example](https://aws.amazon.com/security/security-bulletins/2026-065-aws/)). In April researchers showed that the starter kit gives such agents [far too many rights](https://unit42.paloaltonetworks.com/exploit-of-aws-agentcore-iam-god-mode/) by default. AWS answers that this setting is not meant for live use.

**Judgment.** Its strength is the contract that large firms already have. **To watch in 2027:** the days until a new open model reaches Bedrock.

## Google Cloud

**The firm.** Part of Alphabet. Google Cloud took in [$30.7 billion](https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf) in the third quarter of 2026. The name Vertex AI is gone. Since April 2026 the service is a part of the ["Gemini platform"](https://docs.cloud.google.com/gemini/platform/release-notes).

**Offer and price.** Google's own Gemini and seven or eight open models by the token; a machine by the hour; or a cluster with a smart gateway. gpt-oss-120b costs $0.09 read and $0.36 written. An H200 costs $12.00 an hour, the most of eight sellers.

**Software.** The engine under Gemini has no public name. In open projects Google works on [llm-d](../../part-3-frameworks/deep-dives/3.05-llm-d.md), the router that sends a request to the server that still holds its text. Google writes a tenth of its changes and sells it as a managed gateway. Three plug-ins bring vLLM and SGLang to its TPU chips. A developer picks an open model, and a button starts a vLLM server.

![Before and after on Google's own platform: the part of a prompt found in the cache rose from 35% to 70%.](../../assets/charts/clouds-google.svg)

**Figure 3. Google moved its own traffic behind the open router that it sells.** Source: [Google](https://cloud.google.com/blog/topics/ai-infrastructure/llm-d-1-0-an-open-source-stack-for-distributed-inference), October 2026, grade D. Model, chip and period are not stated.

**Outside evidence.** Weak for one model. gpt-oss-120b on this service reached 78.2% of the score of a reference server in [October 2026](https://artificialanalysis.ai/models/gpt-oss-120b/providers) (grade B). In the test of Epoch AI Google stood 1.1 to 4.1 points behind the best seller. In a [study of four universities](https://arxiv.org/html/2609.37902v1) it was last with one model, by small gaps.

**Trouble.** On 24 and 25 December 2026 an intruder [copied code](https://en.money.it/alphabet-8-k-gemini-4-code-copied-cybersecurity-incident) of two Gemini models from a separate test cloud. Alphabet's report to the stock market says that it found no sign that data of customers were reached (press on the filing, grade E). On 21 October [sixteen open models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models) left the token service, three months after the notice. Security researchers showed that a hostile agent on the platform [got far too many rights](https://unit42.paloaltonetworks.com/double-agents-vertex-ai/). In May 2026 speakers filed nine suits. They say that Google, Amazon, Microsoft, NVIDIA and others trained on their voices without consent ([press](https://capitolnewsillinois.com/news/tech-giants-sued-over-stealing-voices-of-well-known-journalists-voice-actors-to-train-ai/), grade E).

**Judgment.** Google lives on the open router that it gives away. The router can be copied tomorrow, the TPU not. **To watch in 2027:** how many open models are still sold by the token.

## Microsoft

**The firm.** Listed. Its service Foundry has more than 120,000 customers, and sales of open models there grew tenfold in a year, by the [results call](https://finance.yahoo.com/markets/stocks/articles/microsoft-msft-q1-2027-earnings-052921146.html) of October 2026 (grade C). No amounts.

**Offer and price.** Tokens; reserved throughput; and since November 2026 a [chip by the hour](https://devblogs.microsoft.com/foundry/managed-compute-ga/) on which Microsoft runs an open model. An H100 costs $7.91, an H200 $9.10.

**Software.** For these chips Microsoft names its engines: [vLLM by default](https://learn.microsoft.com/en-us/azure/foundry/concepts/managed-compute-overview), also SGLang, TensorRT-LLM and llama.cpp. For the token service it names none. More than 150 open models start in 10 to 15 minutes. Foundry also sells the services of Fireworks and Baseten. Its own chip Maia works inside Microsoft's products only.

**Outside evidence.** In Moonshot's check of its model Kimi K3.1 Pro all orders to tools came in the right form (grade C). Which seller inside Foundry had answered is not said. In August 2025 an old version of vLLM had pushed gpt-oss-120b [down to 80%](https://simonwillison.net/2025/Aug/15/inconsistent-performance/) in a math test. Five days later it was back at 93.3%, level with the best.

![Bar chart of three outages in 2026. A setting that the engine did not know: 20.2 hours. Up to 48 tries for one failed request: 7.4 hours. Caches emptied by an update: 5.9 hours.](../../assets/charts/clouds-microsoft.svg)

**Figure 4. Three long outages, and no broken chip among the causes.** Source: [Microsoft's reviews](https://azure.status.microsoft/en-us/status/history/?trackingId=8GCS-858), March, May and September 2026, grade A.

**Trouble.** Beside the outages the same database lists seven holes of 2026 in Foundry, three of them scored 10.0 of 10 (our count). The last of these, a [missing check of identity](https://nvd.nist.gov/vuln/detail/CVE-2026-85889), was closed in September. By Microsoft's account nobody had used it.

**Judgment.** A wide shelf under one contract, with rivals on it. **To watch in 2027:** whether customers can choose Maia, and at what price.

## Nebius

**The firm.** Listed, headquarters in the Netherlands, came out of the Russian group Yandex. Group sales were [$980.8 million](https://assets.nebius.com/assets/721c566e-9ba5-4935-ad24-b1209116a4cc/Nebius-SHL-2026-Q3.pdf) in the third quarter of 2026, a third of it one-off. The service for models, Token Factory, nears a run rate of "multi-hundred" millions.

**Offer and price.** Tokens in two speeds, or a private server by the hour. An H200 with software costs $5.60 (press, grade E), the bare machine [$5.40](https://nebius.com/prices). So the software costs 20 cents an hour.

**Software.** ["Our internal runtime"](https://nebius.com/blog/posts/mone-expert-pruning-vllm), grown out of its work on vLLM and closed. It accepts vLLM's settings. One part, for models with fewer experts, went back into vLLM.

![Pairs of bars: price and the part booked as technology, in million dollars. Tavily 189.4 and 14.7, Clarifai 97.4 and 2.5, Eigen AI 331.4 and 6.0.](../../assets/charts/clouds-nebius.svg)

**Figure 5. In two purchases and one license with its team Nebius paid for people and hopes (our reading). Technology was 4% of the price.** The license was Clarifai's. Source: [Nebius, accounts](https://www.sec.gov/Archives/edgar/data/0001513845/000110465926126238/nbis-ex99d2.htm) to September 2026, grade A.

**Outside evidence.** Fast with the two largest models (4th of 21 and 4th of 22 by time), in the middle with the others (16th of 29, 13th of 22, 5th of 9). By cost from 11th of 22 to last of 9. In one [test of ten sellers](https://openbenchmarks.com/inference) 14.8% of its requests failed, the most of all, and the answers that came were written fastest. In MLPerf 6.1 it was level with CoreWeave at the top for gpt-oss-120b. In Moonshot's check of November 2025 its choice of the moment to call a tool matched the maker's by 51 of 100 points with Kimi K2 0905, the lowest of all sellers tested (the bar was 80). In the newer check of 2026 the form of its orders is level with the maker (grade C).

**Trouble.** On 25 December 2026 its tokens at the marketplace OpenRouter fell from 0.265 trillion a day to 0.004. OpenRouter now [lists it](https://openrouter.ai/provider/nebius) only for customers who bring their own Nebius key. Nebius has not said why, that we found. One US site was short of chips for 382 hours, by its [status page](https://status.nebius.com/history). In May a [hole in Linux](https://nebius.com/blog/posts/cve-2026-31431-copy-fail-vulnerability-requires-immediate-mitigation.md) that hit nearly all Linux systems reached its machines, too. Its newest images were repaired, and customers with older ones had to act.

**Judgment.** A landlord of chips that buys specialists to earn more from each. Money can copy that. **To watch in 2027:** an amount for Token Factory in the accounts.

## CoreWeave

**The firm.** Listed, New Jersey, rents out chips. Sales were $3,661 million in the third quarter of 2026. For running models it had [more than $250 million](https://s205.q4cdn.com/133937190/files/content_files/CoreWeave-3Q26-Transcript-_1_.pdf) of signed orders a year by November 2026 (its chief financial officer, grade C). Orders are not sales.

**Offer and price.** 25 open models by the token, a private server by the hour, or a bare cluster. GLM-5.3 costs $0.75 read and $3.00 written, 46% and 32% below its maker's price. An H200 costs $8.14 with the serving software and without it.

**Software.** [NVIDIA Dynamo with vLLM](https://docs.coreweave.com/products/inference/models.md) is recommended, plain vLLM is about to end. So the engine is open. CoreWeave adds a fast loader for weights and the workbench Weights & Biases, with which developers watch and tune models.

![Row of events: Weights & Biases bought in May 2025, OpenPipe in September 2025, OpenPipe's service ends in July 2026, all tools under the name Forge in September 2026.](../../assets/svg/clouds-coreweave.svg)

**Figure 6. Two bought tools became the door to the chips.** A third, the notebook program marimo, belongs to CoreWeave as well. Source: CoreWeave's report and posts, 2025 and 2026.

**Outside evidence.** From 1st of 9 to 17th of 29 by time, 2nd to 6th by cost. In the audited test [MLPerf 6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv) it and Nebius were level at the top for each chip with gpt-oss-120b, within 1%, on the same chips and NVIDIA's engine. For right answers it was 1st, 8th, 16th and 18th of 18 in December 2025. In a [study of four universities](https://arxiv.org/html/2609.37902v1) it was last of six with one model, with 85% right, level with the cheapest seller.

**Trouble.** Three models were down for 3.9 hours on 1 December 2026. In April a hole in marimo, rated 9.3 of 10, was [used by attackers](https://www.infoworld.com/article/4157823/critical-flaw-in-marimo-python-notebook-exploited-within-10-hours-of-disclosure-2.html) less than ten hours after it became public. OpenPipe's own service ended in July, 73 days after the notice. Customers were offered a move to Weights & Biases ([told by a competitor](https://turion.ai/blog/openpipe-shutdown-migration/), grade E).

**Judgment.** Seventy percent of its new cloud customers in the third quarter already used one of these tools (its call). Nebius and Together try the same. **To watch in 2027:** whether the orders become sales.

## DigitalOcean

**The firm.** Listed, New York, a cloud for small firms since 2011. Sales were $321.2 million in the third quarter of 2026. Gross margin fell from 59.6% to 50.1% in a year.

**Offer and price.** Tokens, a chip by the hour, batch work, and a router that picks the model. An H200 costs [$4.47](https://docs.digitalocean.com/products/inference/details/pricing/), the least of eight sellers, an AMD MI325X $2.98.

**Software.** [Ray with vLLM](https://www.digitalocean.com/blog/serverless-inference-deep-dive), tuned with Inferact. The router comes from Katanemo, bought in April 2026, and is open. An outsider could rebuild all of it.

![Bar chart of trillion tokens a day through OpenRouter: October 0.555, November 0.594, December 0.357, last week of December 0.266.](../../assets/charts/clouds-digitalocean.svg)

**Figure 7. The marketplace as a valve.** Its chief executive calls OpenRouter ["our spillover for idle cycles"](https://www.fool.com/earnings/call-transcripts/2026/11/03/digitalocean-docn-q3-2026-earnings-call-transcript/). Source: [OpenRouter](https://openrouter.ai/provider/digitalocean), October to December 2026, grade B. The fall can mean fuller machines or lost buyers.

**Outside evidence.** Mostly the middle by time: 15th of 29, 11th of 22, 6th of 22, last of 9. A [study of four universities](https://arxiv.org/html/2609.37902v1) measured it with one model. There it was the slowest and the cheapest, with right answers level with the others.

**A case told by the sellers.** On the blog of the customer [Character.AI](https://blog.character.ai/technical-deep-dive-how-digitalocean-and-amd-delivered-a-2x-production-inference-performance-increase-for-character-ai/) DigitalOcean and AMD tell of up to twice the requests from each server, against an untuned setup elsewhere (grade D). Character.AI went bankrupt in October 2026 ([page 4.8](../4.08-deals.md)).

**Trouble.** In July 2026 one model answered slowly or not at all for 50.7 hours, another gave empty or broken answers for 12.3, and its platform for agents returned errors for 20.9 ([its history](https://status.digitalocean.com/history), our count). A [hole in the helper program](https://cve.circl.lu/api/cve/CVE-2026-24516) on its servers, public since March, could let an attacker who controls an inner service of the cloud run commands with full rights. The newest version no longer has the part.

**Judgment.** A cheap and open kit for small firms. Nothing in it is hard to copy. **To watch in 2027:** the gross margin.

## Related pages

- [Thirty-five short profiles](README.md) · [token sellers and platforms](03-platforms.md)
- [Large clouds on the market map](../4.01-market-map.md) · [one framework, many chips](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md)
- [Deals](../4.08-deals.md), with the purchases of Nebius, CoreWeave and DigitalOcean

## Sources

- [A] Results of Amazon, Alphabet, Microsoft, Nebius, CoreWeave and DigitalOcean for the third quarter of 2026. Rows in `data/revenue.csv`.
- [A] Microsoft, reviews of outages, 2026. <https://azure.status.microsoft/en-us/status/history/>
- [B] AWS, model cards and life cycle, opened 2026-12-31. <https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html>
- [B] CoreWeave, documentation of engines, opened 2026-12-31. <https://docs.coreweave.com/products/inference/models.md>
- [B] Microsoft, engines of Managed Compute, opened 2026-12-31. <https://learn.microsoft.com/en-us/azure/foundry/concepts/managed-compute-overview>
- [B] Four universities (2026-09-29). Cheap and dear sellers of the same model. <https://arxiv.org/html/2609.37902v1>
- [C] Andrew Baker (2026-08-21). Bedrock lag. <https://andrewbaker.ninja/2026/08/21/aws-bedrock-model-lag-when-your-ai-platform-leaves-you-a-generation-behind/>
