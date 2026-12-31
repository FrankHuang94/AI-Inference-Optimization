# 4.4.2 大型云与 GPU 云：六家短简介

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/profiles/02-clouds.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/profiles/02-clouds.md sha256:7bd6cd14afa2f71a -->

**类型：** 短简介 4.4.2 · **核对日期：** 2026-12-31 · **问题：** 各家云用什么软件运行模型，开发者得到什么？ · **阅读时间：** 15 分钟

## 如何阅读这些简介

本页涵盖 Amazon、Google、Microsoft、Nebius、CoreWeave 和 DigitalOcean。每篇简介次序相同：公司、供应与价格、软件、外部证据、麻烦、我们的判断。主题是服务底下的软件，而不是数据中心。

- **“按时间 21 个中第 17”** 是 2026 年 12 月 30 日 Artificial Analysis 上某个模型卖家榜单中的名次。它依据卖家完成测试者任务集中一项任务所需的分钟数。名次由我们统计（`data/calc/seller_ranks.csv`，等级 B）。Google 和 Microsoft 没有名次，因为该网站的条款禁止自动读取。更多测试对所有卖家以同样方式列在[一张表](README.md#the-same-tests-for-all-who-sell-tokens)里。
- 价格中的 **“读取”和“写出”**，指问题和答案的每百万词元。
- **六家都没有以美元说明运行模型带来多少收入。** CoreWeave 最接近。
- **六家都在某处运行开源引擎。** Amazon 和 Nebius 说自己有用于开放模型的引擎。Google 用自己的软件提供 Gemini（[第 4.7 页](../4.07-in-house-teams.md)）。

![图 1. 同样的芯片，由卖家托管，价格相差 2.7 倍。](../../../docs/assets/charts/clouds-hour.svg)

**图 1. 同样的芯片，由卖家托管，价格相差 2.7 倍。** 来源：2026 年 12 月的价目表，`data/calc/h200_hour.csv`；Nebius 据新闻报道。各机器的处理器和内存不同。

（利益冲突说明：Anthropic 是本页作者的开发者。Amazon、Google 和 Microsoft 持有 Anthropic 的一部分，出售其 Claude 模型并向它出租算力。CoreWeave 与 Anthropic 有一份为期数年的[合同](https://coreweave.com/news/coreweave-announces-multi-year-agreement-with-anthropic)。NVIDIA 投资了 Nebius、CoreWeave 和 [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，Accel 投资了 Nebius 和 Anthropic，Coatue 投资了 CoreWeave 和 Anthropic。DigitalOcean 转售 Claude。2026 年 6 月，美国的一项出口命令禁止外国人使用 Claude 的两个模型 Fable 5 和 Mythos 5。Anthropic 无法分辨谁是外国人，于是对所有人关闭了两者，三大云上也是如此。（Mythos 5 原本只对选定的伙伴开放。）该命令[于 6 月 30 日解除](https://techcrunch.com/2026/06/30/trump-drops-restrictions-on-anthropics-mythos-and-fable-models/)。据新闻报道，这项命令源于 [Amazon 研究人员的一项发现](https://www.itpro.com/technology/artificial-intelligence/why-the-us-imposed-export-controls-on-anthropics-fable-and-mythos-models-and-why-theyve-been-lifted)。）

<a id="aws"></a>

## AWS

**公司。** Amazon 的一部分。整个 AWS 在 2026 年第三季度收入 [460 亿美元](https://www.sec.gov/Archives/edgar/data/0001018724/000101872426000038/amzn-20260930xex991.htm)。其模型服务 Bedrock 没有给出金额。

**供应与价格。** 按词元出售答案（Bedrock），或按小时出租服务器（SageMaker）。优先处理贵 75%，慢速工作半价。Amazon 自己的开放模型 Ergo 1.0，每百万词元读取 1.00 美元，写出 3.00 美元。

**软件。** Bedrock 底下运行的是 [Mantle](https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints.html)，一个自有的闭源引擎。其[年度信](https://www.aboutamazon.com/news/innovation-at-amazon/andy-jassy-amazon-reinvention)说，六名工程师用 Amazon 的编程智能体 Kiro 在 76 天内建成了它（等级 D）。另一种说法是九人、四到五个月（[第 4.7 页](../4.07-in-house-teams.md)）。Kiro 提供 Claude 等模型，没有说明用的是哪一个。Bedrock 大部分在 Amazon 自己的芯片 Trainium 上运行。想在 Trainium 上运行模型的人，使用一个[开源的 vLLM 插件](https://raw.githubusercontent.com/vllm-project/vllm-neuron/1c45123d3f14f50adbf80457eb80fd7726af8d05/README.md)，自 2026 年 11 月起正式可用。它的已测试模型清单里没有 DeepSeek、Kimi 或 GLM。开发者需要一把密钥，以及 OpenAI 或 Anthropic 风格的地址。

**外部证据。** 答案正确性参差不齐：2025 年 12 月，在三种思考强度设置下，18 个中第一、第 14 和第 16。这一设置在那里似乎没有起作用（我们的解读）。成本接近末尾。GLM-5.4 按时间 21 个中第 17，按成本第 18；快速版 Kimi K3.1 Pro 在 22 个中为第 5 和第 17。

![图 2. 两天，或者永远不来。](../../../docs/assets/charts/clouds-aws.svg)

**图 2. 两天，或者永远不来。** 来源：AWS 的通知和在 OpenRouter 上首次列出的日期，2025 和 2026 年，我们的统计，`data/calc/bedrock_days.csv`，等级 B。

**麻烦。** Capitec 银行的首席信息官提到[“Bedrock 滞后”](https://andrewbaker.ninja/2026/08/21/aws-bedrock-model-lag-when-your-ai-platform-leaves-you-a-generation-behind/)。而且来了的可能很快就走：[Kimi K3](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html) 和 GLM 5.3 将在 2027 年 1 月 30 日终止，只存在了 134 天和 117 天。美国的缺陷数据库列出其智能体工具包 AgentCore 在 2026 年的八个漏洞，其中两个评分为 10 分中的 9.0 分（我们的统计；[一个例子](https://aws.amazon.com/security/security-bulletins/2026-065-aws/)）。4 月，研究人员展示，入门工具包默认给这类智能体[过多的权限](https://unit42.paloaltonetworks.com/exploit-of-aws-agentcore-iam-god-mode/)。AWS 回应说，这一设置不是用于线上的。

**判断。** 它的强项是大公司已经签下的合同。**2027 年留意：** 新的开放模型多少天后到达 Bedrock。

<a id="google-cloud"></a>

## Google Cloud

**公司。** Alphabet 的一部分。Google Cloud 在 2026 年第三季度收入 [307 亿美元](https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf)。Vertex AI 这个名字已不再使用。自 2026 年 4 月起，该服务是[“Gemini 平台”](https://docs.cloud.google.com/gemini/platform/release-notes)的一部分。

**供应与价格。** 按词元出售 Google 自己的 Gemini 和七八个开放模型；按小时出租机器；或带智能网关的集群。gpt-oss-120b 读取 0.09 美元，写出 0.36 美元。一块 H200 每小时 12.00 美元，八家卖家中最贵。

**软件。** Gemini 底下的引擎没有公开的名字。在开源项目方面，Google 参与 [llm-d](../../part-3-frameworks/deep-dives/3.05-llm-d.md)，即把请求送到仍存有其文字的服务器的路由器。Google 编写其中十分之一的改动，并把它作为托管网关出售。三个插件把 vLLM 和 SGLang 带到它的 TPU 芯片上。开发者挑选一个开放模型，按一个按钮就启动 vLLM 服务器。

![图 3. Google 把自己的流量移到它所出售的开源路由器后面。](../../../docs/assets/charts/clouds-google.svg)

**图 3. Google 把自己的流量移到它所出售的开源路由器后面。** 来源：[Google](https://cloud.google.com/blog/topics/ai-infrastructure/llm-d-1-0-an-open-source-stack-for-distributed-inference)，2026 年 10 月，等级 D。没有说明模型、芯片和期间。

**外部证据。** 在一个模型上较弱。[2026 年 10 月](https://artificialanalysis.ai/models/gpt-oss-120b/providers)，这项服务上的 gpt-oss-120b 达到参照服务器得分的 78.2%（等级 B）。在 Epoch AI 的测试中，Google 落后最好的卖家 1.1 至 4.1 分。在[四所大学的研究](https://arxiv.org/html/2609.37902v1)中，它在一个模型上最后，差距很小。

**麻烦。** 2026 年 12 月 24 日和 25 日，一名入侵者从一个单独的测试云中[复制了](https://en.money.it/alphabet-8-k-gemini-4-code-copied-cybersecurity-incident)两个 Gemini 模型的代码。Alphabet 向股市提交的报告说，没有发现客户数据被触及的迹象（新闻报道引申报文件，等级 E）。10 月 21 日，[十六个开放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models)离开词元服务，距通知三个月。安全研究人员展示，平台上的恶意智能体[得到了过多的权限](https://unit42.paloaltonetworks.com/double-agents-vertex-ai/)。2026 年 5 月，一些配音者提起九宗诉讼，称 Google、Amazon、Microsoft、NVIDIA 等未经同意用他们的声音进行训练（[新闻报道](https://capitolnewsillinois.com/news/tech-giants-sued-over-stealing-voices-of-well-known-journalists-voice-actors-to-train-ai/)，等级 E）。

**判断。** Google 自己就靠它送出去的开源路由器运转。路由器明天就能被照搬，TPU 则不能。**2027 年留意：** 还有多少开放模型按词元出售。

<a id="microsoft"></a>

## Microsoft

**公司。** 上市公司。据 2026 年 10 月的[财报电话会](https://finance.yahoo.com/markets/stocks/articles/microsoft-msft-q1-2027-earnings-052921146.html)，其服务 Foundry 有超过 120,000 名客户，那里的开放模型销售额一年增长到十倍（等级 C）。没有金额。

**供应与价格。** 词元；预留吞吐量；自 2026 年 11 月起还有[按小时出租的芯片](https://devblogs.microsoft.com/foundry/managed-compute-ga/)，由 Microsoft 在上面运行开放模型。H100 为 7.91 美元，H200 为 9.10 美元。

**软件。** 对这些芯片，Microsoft 说明了引擎：[默认 vLLM](https://learn.microsoft.com/en-us/azure/foundry/concepts/managed-compute-overview)，也可用 SGLang、TensorRT-LLM 和 llama.cpp。对词元服务则没有说明。超过 150 个开放模型能在 10 至 15 分钟内启动。Foundry 还出售 Fireworks 和 Baseten 的服务。它自己的芯片 Maia 只在 Microsoft 的产品内部工作。

**外部证据。** 在月之暗面对其模型 Kimi K3.1 Pro 的核查中，所有工具指令的格式都正确（等级 C）。没有说明由 Foundry 内的哪家卖家作答。2025 年 8 月，一个旧版本的 vLLM 曾使 gpt-oss-120b 在一项数学测试中[降到 80%](https://simonwillison.net/2025/Aug/15/inconsistent-performance/)。五天后回到 93.3%，与最好的持平。

![图 4. 三次长时间中断，原因中没有芯片损坏。](../../../docs/assets/charts/clouds-microsoft.svg)

**图 4. 三次长时间中断，原因中没有芯片损坏。** 来源：[Microsoft 的事后回顾](https://azure.status.microsoft/en-us/status/history/?trackingId=8GCS-858)，2026 年 3 月、5 月和 9 月，等级 A。

**麻烦。** 除中断之外，同一数据库列出 Foundry 在 2026 年的七个漏洞，其中三个评分为 10 分中的 10.0 分（我们的统计）。其中最后一个，即[缺少身份检查](https://nvd.nist.gov/vuln/detail/CVE-2026-85889)，在 9 月关闭。据 Microsoft 说，没有人利用过它。

**判断。** 一份合同下的宽阔货架，上面也有对手。**2027 年留意：** 客户能否选择 Maia，价格是多少。

<a id="nebius"></a>

## Nebius

**公司。** 上市公司，总部在荷兰，脱胎于俄罗斯集团 Yandex。集团 2026 年第三季度销售额为 [9.808 亿美元](https://assets.nebius.com/assets/721c566e-9ba5-4935-ad24-b1209116a4cc/Nebius-SHL-2026-Q3.pdf)，其中三分之一是一次性的。其模型服务 Token Factory 的年化收入接近“数亿”美元。

**供应与价格。** 两种速度的词元，或按小时出租的专用服务器。带软件的 H200 为 5.60 美元（新闻报道，等级 E），裸机为 [5.40 美元](https://nebius.com/prices)。所以软件每小时 20 美分。

**软件。** [“我们的内部运行环境”](https://nebius.com/blog/posts/mone-expert-pruning-vllm)，由它在 vLLM 上的工作发展而来，是闭源的。它接受 vLLM 的设置。其中用于减少专家数量的模型的一部分，已回馈给 vLLM。

![图 5. 在两次收购和一次连同团队的许可中，Nebius 付钱买的是人和希望（我们的解读）。技术只占价格的 4%。](../../../docs/assets/charts/clouds-nebius.svg)

**图 5. 在两次收购和一次连同团队的许可中，Nebius 付钱买的是人和希望（我们的解读）。技术只占价格的 4%。** 许可来自 Clarifai。来源：[Nebius 账目](https://www.sec.gov/Archives/edgar/data/0001513845/000110465926126238/nbis-ex99d2.htm)，截至 2026 年 9 月，等级 A。

**外部证据。** 在两个最大的模型上快（按时间 21 个中第 4 和 22 个中第 4），在其他模型上居中（29 个中第 16，22 个中第 13，9 个中第 5）。按成本从 22 个中第 11 到 9 个中最后。在[对十家卖家的一项测试](https://openbenchmarks.com/inference)中，它有 14.8% 的请求失败，是最多的，而返回的答案写得最快。在 MLPerf 6.1 中，它在 gpt-oss-120b 上与 CoreWeave 并列最前。在月之暗面 2025 年 11 月的核查中，在 Kimi K2 0905 上，它选择调用工具的时机与厂商的吻合度为 100 分中的 51 分，是所有受测卖家中最低的（及格线为 80）。在 2026 年较新的核查中，其指令的格式与厂商持平（等级 C）。

**麻烦。** 2026 年 12 月 25 日，它在市场平台 OpenRouter 上的词元从每天 0.265 万亿降到 0.004 万亿。OpenRouter 如今只为自带 Nebius 密钥的客户[列出它](https://openrouter.ai/provider/nebius)。就我们所知，Nebius 没有说明原因。据其[状态页](https://status.nebius.com/history)，一处美国机房缺芯片达 382 小时。5 月，一个影响几乎所有 Linux 系统的 [Linux 漏洞](https://nebius.com/blog/posts/cve-2026-31431-copy-fail-vulnerability-requires-immediate-mitigation.md)也波及它的机器。它最新的镜像已修复，使用较旧镜像的客户必须自己处理。

**判断。** 一个芯片房东，收购专业公司以便从每块芯片多赚。有钱就能照搬。**2027 年留意：** 账目中 Token Factory 的金额。

<a id="coreweave"></a>

## CoreWeave

**公司。** 上市公司，位于新泽西，出租芯片。2026 年第三季度销售额为 36.61 亿美元。到 2026 年 11 月，它在运行模型方面每年有[超过 2.5 亿美元](https://s205.q4cdn.com/133937190/files/content_files/CoreWeave-3Q26-Transcript-_1_.pdf)的已签订单（其首席财务官，等级 C）。订单不是销售额。

**供应与价格。** 按词元出售 25 个开放模型，按小时出租专用服务器，或裸集群。GLM-5.3 读取 0.75 美元，写出 3.00 美元，比厂商价格低 46% 和 32%。一块 H200 无论带不带服务软件都是 8.14 美元。

**软件。** 推荐使用[配 vLLM 的 NVIDIA Dynamo](https://docs.coreweave.com/products/inference/models.md)，普通 vLLM 即将停止。所以引擎是开源的。CoreWeave 加上了快速权重加载工具，以及开发者用来观察和调优模型的工作台 Weights & Biases。

![图 6. 两个收购来的工具成了通往芯片的门。](../../../docs/assets/svg/clouds-coreweave.svg)

**图 6. 两个收购来的工具成了通往芯片的门。** 第三个，即笔记本程序 marimo，也属于 CoreWeave。来源：CoreWeave 的报告和博文，2025 和 2026 年。

**外部证据。** 按时间从 9 个中第 1 到 29 个中第 17，按成本第 2 至第 6。在经过审计的测试 [MLPerf 6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv) 中，它与 Nebius 在 gpt-oss-120b 上按每块芯片计并列最前，相差在 1% 以内，使用同样的芯片和 NVIDIA 的引擎。在答案正确性上，2025 年 12 月为 18 个中第 1、第 8、第 16 和第 18。在[四所大学的研究](https://arxiv.org/html/2609.37902v1)中，它在一个模型上六家中最后，85% 正确，与最便宜的卖家持平。

**麻烦。** 2026 年 12 月 1 日，三个模型中断 3.9 小时。4 月，marimo 中一个评分为 10 分中 9.3 分的漏洞，在公开后不到十小时就[被攻击者利用](https://www.infoworld.com/article/4157823/critical-flaw-in-marimo-python-notebook-exploited-within-10-hours-of-disclosure-2.html)。OpenPipe 自己的服务在 7 月终止，距通知 73 天。客户可以选择搬到 Weights & Biases（[由一家竞争者讲述](https://turion.ai/blog/openpipe-shutdown-migration/)，等级 E）。

**判断。** 第三季度的新云客户中，百分之七十已在使用其中一种工具（据其电话会）。Nebius 和 Together 也在尝试同样的做法。**2027 年留意：** 订单是否变成销售额。

<a id="digitalocean"></a>

## DigitalOcean

**公司。** 上市公司，位于纽约，自 2011 年起为小公司提供云服务。2026 年第三季度销售额为 3.212 亿美元。毛利率一年里从 59.6% 降到 50.1%。

**供应与价格。** 词元、按小时出租的芯片、批量工作，以及挑选模型的路由器。一块 H200 [4.47 美元](https://docs.digitalocean.com/products/inference/details/pricing/)，八家卖家中最便宜；一块 AMD MI325X 为 2.98 美元。

**软件。** [配 vLLM 的 Ray](https://www.digitalocean.com/blog/serverless-inference-deep-dive)，与 Inferact 一起调优。路由器来自 2026 年 4 月收购的 Katanemo，是开源的。外人可以把它全部重建出来。

![图 7. 把市场平台当作阀门。](../../../docs/assets/charts/clouds-digitalocean.svg)

**图 7. 把市场平台当作阀门。** 其首席执行官称 OpenRouter 是[“我们闲置算力的溢流口”](https://www.fool.com/earnings/call-transcripts/2026/11/03/digitalocean-docn-q3-2026-earnings-call-transcript/)。来源：[OpenRouter](https://openrouter.ai/provider/digitalocean)，2026 年 10 月至 12 月，等级 B。下降可能意味着机器更满，也可能意味着失去了买家。

**外部证据。** 按时间大多居中：29 个中第 15，22 个中第 11，22 个中第 6，9 个中最后。[四所大学的研究](https://arxiv.org/html/2609.37902v1)用一个模型测量过它。在那里它最慢也最便宜，答案正确率与其他家持平。

**由卖家讲述的案例。** 在客户 [Character.AI](https://blog.character.ai/technical-deep-dive-how-digitalocean-and-amd-delivered-a-2x-production-inference-performance-increase-for-character-ai/) 的博客上，DigitalOcean 和 AMD 讲述每台服务器的请求数最多达到两倍，对比的是别处未经调优的配置（等级 D）。Character.AI 在 2026 年 10 月破产（[第 4.8 页](../4.08-deals.md)）。

**麻烦。** 2026 年 7 月，一个模型有 50.7 小时作答缓慢或完全不作答，另一个有 12.3 小时给出空白或损坏的答案，它的智能体平台有 20.9 小时返回错误（[其历史记录](https://status.digitalocean.com/history)，我们的统计）。其服务器上[辅助程序中的一个漏洞](https://cve.circl.lu/api/cve/CVE-2026-24516)自 3 月起公开，可能让控制了云内部服务的攻击者以全部权限运行命令。最新版本已没有这个部分。

**判断。** 面向小公司的便宜而开放的工具包。其中没有什么难以照搬。**2027 年留意：** 毛利率。

## 相关页面

- [4.4 三十五家公司短简介](README.md) · [4.4.3 平台与词元卖家：六家短简介](03-platforms.md)
- [4.1 市场地图与十二个类别简介](../4.01-market-map.md) · [3.14 一个框架，多种芯片](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md)
- [4.8 交易](../4.08-deals.md), with the purchases of Nebius, CoreWeave 与 DigitalOcean

## 来源（保留原文）

- [A] Results of Amazon, Alphabet, Microsoft, Nebius, CoreWeave and DigitalOcean for the third quarter of 2026. Rows in `data/revenue.csv`.
- [A] Microsoft, reviews of outages, 2026. <https://azure.status.microsoft/en-us/status/history/>
- [B] AWS, model cards and life cycle, opened 2026-12-31. <https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html>
- [B] CoreWeave, documentation of engines, opened 2026-12-31. <https://docs.coreweave.com/products/inference/models.md>
- [B] Microsoft, engines of Managed Compute, opened 2026-12-31. <https://learn.microsoft.com/en-us/azure/foundry/concepts/managed-compute-overview>
- [B] Four universities (2026-09-29). Cheap and dear sellers of the same model. <https://arxiv.org/html/2609.37902v1>
- [C] Andrew Baker (2026-08-21). Bedrock lag. <https://andrewbaker.ninja/2026/08/21/aws-bedrock-model-lag-when-your-ai-platform-leaves-you-a-generation-behind/>
