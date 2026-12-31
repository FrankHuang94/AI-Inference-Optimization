# 4.4 三十五家公司短简介

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/profiles/README.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/profiles/README.md sha256:949be08a86471de3 -->

**类型：** 索引 4.4 · **核对日期：** 2026-12-31 · **问题：** 还有谁出售运行模型的软件，各自有什么特别之处？ · **阅读时间：** 10 分钟

## 要点

- **自有引擎与开源引擎平分秋色。** 35 家公司中，13 家用自己的闭源引擎出售服务。十三家主要建立在 vLLM、SGLang、llama.cpp 或其他开源引擎之上，其中五家旁边还有或曾有自己的引擎。六家不需要引擎，因为它们出售房间、网关或存储。三家没有说明。
- **三分之一没有经过中立外部人士的测量。** 对 24 家，我们找到了中立测试；对 4 家，测试出自利益相关方或为二手；对 7 家没有找到。
- **一半以上在 2026 年出过安全事件。** 对十九家，我们找到了这些页面所述软件或服务中的漏洞、泄露或入侵，由公司自己或发现者说明。影响到几乎所有人的 Linux 本身的漏洞没有计入。没有找到并不说明什么。
- **只有 Cerebras 在申报文件中单独列出这项业务的销售额。** 大公司把它藏在更大的数字里，年轻公司给出年化数字或什么也不给。

（利益冲突说明：Anthropic 是这些页面作者的开发者。35 家中有许多与它有共同的投资者或业务往来，各页开头都有说明。）

## 全部三十五家

| 公司 | 出售 | 引擎 | 外部测试 | 一句话 |
|---|---|---|---|---|
| [Groq](01-chip-makers.md#groq) | 自有芯片上的答案 | 自有，闭源 | 是 | 把配方许可给 NVIDIA，失去了厨师 |
| [Cerebras](01-chip-makers.md#cerebras) | 晶圆大小的芯片上的答案，或机器本身 | 自有，闭源 | 是 | 最高速度，最高价格，两位客户占销售额的 72% |
| [SambaNova](01-chip-makers.md#sambanova) | 使用自有芯片的风冷机柜，一个小型云 | 开源，他人开发或合作开发 | 是 | 旧芯片上三十四个模型，新芯片上一个 |
| [Etched](01-chip-makers.md#etched) | 只适合一类模型的机柜 | 自有，闭源 | 未发现 | 没有外部测试，一位具名客户，同时也是投资者 |
| [AMD](01-chip-makers.md#amd) | 芯片和机柜，软件免费 | 开源，他人开发或合作开发 | 是 | 能运行几乎每个新的开放模型，而新模型仍最先在那里出问题 |
| [Tenstorrent](01-chip-makers.md#tenstorrent) | 卡、服务器、设计、词元 | 开源，他人开发或合作开发 | 只由对手或二手来源给出 | 最开放；按它自己的评分，语言模型只走到一半 |
| [d-Matrix](01-chip-makers.md#d-matrix) | 由 GPU 读问题、由它写答案的卡 | 自有，闭源 | 未发现 | 为一个快速答案用两块 GPU 和 24 张卡 |
| [Huawei](01-chip-makers.md#huawei) | 中国的芯片、机柜和词元 | 开源，他人开发或合作开发 | 只由对手或二手来源给出 | 开源引擎最大的插件，一年 863 人 |
| [AWS](02-clouds.md#aws) | 一份合同下的模型，机器 | 自有，闭源 | 是 | 新的开放模型来得晚，有些四个月后就离开 |
| [Google Cloud](02-clouds.md#google-cloud) | Gemini，少数开放模型，TPU | Gemini 用自己的，开放模型用 vLLM | 是 | 送出路由器，留下芯片 |
| [Microsoft](02-clouds.md#microsoft) | 宽阔的模型货架，包括对手的 | 词元未说明；出租芯片用 vLLM 等 | 是 | 也出售 Fireworks 和 Baseten 的服务 |
| [Nebius](02-clouds.md#nebius) | 词元和专用服务器 | 自有，闭源 | 是 | 收购专业公司，以便从每块芯片多赚 |
| [CoreWeave](02-clouds.md#coreweave) | 芯片、词元、面向开发者的工作台 | 开源，他人开发或合作开发 | 是 | 每年超过 2.5 亿美元的模型运行订单 |
| [DigitalOcean](02-clouds.md#digitalocean) | 面向小公司的便宜而开放的工具包 | 开源，他人开发或合作开发 | 是 | 外人可以把它全部重建出来 |
| [FriendliAI](03-platforms.md#friendliai) | 答案，或在你的芯片上运行它的引擎 | 自有，闭源 | 是 | 连续批处理的发明者，与自己的想法竞争 |
| [Novita AI](03-platforms.md#novita-ai) | 便宜的词元，供智能体使用的房间 | 未说明 | 是 | 一个错误设置使部分文字在半年里被送往另一家公司 |
| [Cloudflare](03-platforms.md#cloudflare) | AI 只是其网络中又一个开关 | 开源，他人开发或合作开发 | 是 | 十六个月后把自己的引擎送了出去 |
| [Hugging Face](03-platforms.md#hugging-face) | 开放模型的图书馆，按小时出租芯片 | 开源，他人开发或合作开发 | 未发现 | 停止开发自家引擎，交出路由器，同意出售自己 |
| [Runpod](03-platforms.md#runpod) | 按秒出租芯片 | 开源，他人开发或合作开发 | 未发现 | 会公布自己不好的数字 |
| [Vercel](03-platforms.md#vercel) | AI 程序的工具包和网关 | 无，这不是它的业务 | 是 | 工具包带来流量 |
| [E2B](04-agents-gateways-local.md#e2b) | 供智能体使用的封闭房间 | 无，这不是它的业务 | 是 | 对所有人免费的墙 |
| [Daytona](04-agents-gateways-local.md#daytona) | 封闭房间，首先用于训练 | 无，这不是它的业务 | 是 | 2026 年 6 月关闭了源代码 |
| [LiteLLM](04-agents-gateways-local.md#litellm) | 面向企业的免费网关 | 无，这不是它的业务 | 未发现 | 握有通往每个模型的钥匙，两次被投毒 |
| [Ollama](04-agents-gateways-local.md#ollama) | 一条命令运行本地模型 | 开源，他人开发或合作开发 | 只由对手或二手来源给出 | 门是自己的，引擎是 llama.cpp |
| [LM Studio](04-agents-gateways-local.md#lm-studio) | 运行本地模型的桌面程序 | 开源，他人开发或合作开发 | 是 | 同类中最完善的，使用借来的引擎 |
| [Runware](05-media-and-voice.md#runware) | 532 个图片和视频模型 | 自有，闭源 | 是 | 想成为建造者的商店 |
| [WaveSpeedAI](05-media-and-voice.md#wavespeedai) | 一千多个模型，预付费 | 自有，闭源 | 是 | 它最好的想法对所有对手免费 |
| [Decart](05-media-and-voice.md#decart) | 让芯片更快的软件；实时视频 | 自有，闭源 | 未发现 | Amazon 同意收购软件和团队 |
| [Deepgram](05-media-and-voice.md#deepgram) | 语音转文字 | 自有，闭源 | 是 | 65 个中速度第一，错误率第 28 |
| [ElevenLabs](05-media-and-voice.md#elevenlabs) | 语音，电话智能体 | 自有，闭源 | 是 | 最受喜爱的声音，价格在下降 |
| [Unsloth](06-optimizers-and-stores.md#unsloth) | 新模型的免费小文件 | 开源，他人开发或合作开发 | 只由对手或二手来源给出 | 缩到五分之一损失很小，缩到九分之一则损失大半 |
| [Multiverse Computing](06-optimizers-and-stores.md#multiverse-computing) | 按词元出售减半的模型 | 未说明 | 是 | 在十一项外部测试的中间，保住原版的 73% |
| [Wafer](06-optimizers-and-stores.md#wafer) | AMD 芯片上的便宜词元 | 开源，他人开发或合作开发 | 是 | 靠更好的设置，同样的芯片多做百分之八十的工作 |
| [WEKA](06-optimizers-and-stores.md#weka) | 供许多机器使用的一个存储 | 无，这不是它的业务 | 是 | 好 1.5 倍或 76 倍，取决于与什么相比 |
| [VAST Data](06-optimizers-and-stores.md#vast-data) | 供 AI 云使用的一个存储 | 无，这不是它的业务 | 未发现 | 十四位客户在三个季度里承诺了超过 100 亿美元 |

*引擎*指计算客户所购答案的程序。*外部测试*计入对速度、答案正确与否，或智能体房间墙壁的测试，由与销售没有利益关系的人进行。2026 年 12 月 31 日，由我们分类。

![图 1. 有自有芯片，或没有好的免费引擎的地方，才是自有引擎的家。](../../../docs/assets/svg/short-engines.svg)

**图 1. 有自有芯片，或没有好的免费引擎的地方，才是自有引擎的家。** Google 在这里指 Gemini。AMD、华为、Cloudflare、Hugging Face 和 Ollama 也有或曾有自己的引擎。 来源：`data/calc/short_profiles.csv`，2026 年 12 月。

## 它们合起来说明什么

**自有引擎大多出现在三个地方：** 专用芯片的厂商、语音和图片领域，以及流量很大的云。FriendliAI 是例外。

![图 2. 七家公司只有自己的说法。](../../../docs/assets/charts/short-tests.svg)

**图 2. 七家公司只有自己的说法。** 来源：`data/calc/short_profiles.csv`，2026 年 12 月，我们的统计。Etched、d-Matrix、Hugging Face、Runpod、LiteLLM、Decart 和 VAST Data。

![图 3. 事件集中在云、平台和智能体工具上。](../../../docs/assets/charts/short-security.svg)

**图 3. 事件集中在云、平台和智能体工具上。** 来源：公司通知、发现者的报告和公开的漏洞清单，2026 年，`data/calc/short_profiles.csv` 中有事件和链接，我们的统计。针对 VAST Data 的一项说法未经证实，没有计入。

![图 4. 近一半不到六岁。](../../../docs/assets/charts/short-age.svg)

**图 4. 近一半不到六岁。** 来源：公司页面、申报文件和名录，`data/calc/company_life.csv`，2026 年 12 月，等级 A 至 E。

<a id="the-same-tests-for-all-who-sell-tokens"></a>

### 对所有词元卖家使用同样的测试

35 家中有十三家出售开放模型的答案，并至少出现在其中一项测试里。（Cloudflare、Tenstorrent、华为和 Ollama 也出售词元，但一项也没有出现。）前三项关于答案是否正确，最后一项关于速度。

| 卖家 | [数学测试](https://simonwillison.net/2025/Aug/15/inconsistent-performance/)，2025 年 8 月：gpt-oss-120b 的正确答案 | [难题](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep)，2025 年 12 月：落后最好卖家的分数 | 格式正确的工具指令，[2025 年](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md)和 [2026 年底](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md) | 按时间的名次，2026 年 12 月 |
|---|---|---|---|---|
| Groq | 30 个中的 26 个 | 2.6 至 3.2（3 个结果） | 2025 年 100%，时机只有 70 分 | 其他模型，见其页面 |
| Cerebras | 30 个中的 28 个 | 1.8 至 26.4（2 个结果） | 未列入 | 其他模型，见其页面 |
| SambaNova | 未列入 | 0 至 22.2（3 个结果） | 未列入 | 其他模型，见其页面 |
| AWS | 30 个中的 25 个 | 0 至 9.8（3 个结果） | 2026 年 97.3% | G 21 个中第 17；K 22 个中第 5（快速等级） |
| Google Cloud | 30 个中的 25 个 | 1.1 至 4.1（5 个结果） | 2025 年 85.76%，时机 73 分或更高 | 未计入 |
| Microsoft | 30 个中的 24 个 | 未列入 | 2026 年 100% | 未计入 |
| Nebius | 30 个中的 28 个 | 0 至 3.6（5 个结果） | 2025 年 84.47%，时机只有 51 分；2026 年 97.3% | D 29 个中第 16；F 22 个中第 13；G 21 个中第 4；K 22 个中第 4；N 9 个中第 5 |
| CoreWeave | 未列入 | 0 至 4.2（4 个结果） | 未列入 | D 29 个中第 17；F 22 个中第 5；N 9 个中第 1 |
| DigitalOcean | 未列入 | 未列入 | 2026 年 98% | D 29 个中第 15；F 22 个中第 11；K 22 个中第 6；N 9 个中第 9 |
| FriendliAI | 未列入 | 7.2 至 28（2 个结果） | 未列入 | D 29 个中第 10；F 22 个中第 8；G 21 个中第 3 |
| Novita AI | 30 个中的 28 个 | 0 至 27.1（7 个结果） | 2025 年 100% 和 96.46%，时机 80 分或更高，以及 72 分 | D 29 个中第 25；F 22 个中第 18；G 21 个中第 19 |
| Multiverse | 30 题中 11 题，它自己的缩短版本 | 未列入 | 未列入 | G 21 个中第 7 |
| Wafer | 未列入 | 未列入 | 未列入 | D 29 个中第 27；F 22 个中第 16；G 21 个中第 6；K 22 个中第 15 |

来源：`data/calc/short_tests.csv`，等级 B 和 C。名次由我们于 2026 年 12 月 30 日在 [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers) 的榜单中统计。D 为 DeepSeek V4.1 Flash，F 为 GLM-5.3-Flash，G 为 GLM-5.4，K 为 Kimi K3.1 Pro，N 为 Nemotron 3.5 Super VL。“未计入”：该网站的条款禁止自动读取，所以我们停止了。

**如何阅读。** 它们相隔最多十六个月。在数学测试中，Google 的结果晚五天。到那时 Groq 和 Microsoft 已是 30 题中 28 题。2025 年的核查有两半：指令的格式和合适的时机。对时机，测试者与厂商比较，以 100 分计。它的及格线是 80，对 Kimi K2 Thinking 是 73。Groq、Nebius 以及在一个模型上的 Novita 没有达到。2026 年底的核查是另一项更难的测试（厂商自己得到 97.2%）。所以那里更好的数字并不能证明修好了什么。

**两条规律（我们的解读）。** 出售速度的人，每个月都必须胜过免费的引擎。而许多第一名来自一次只发一个请求的测试。

## 相关页面

- [4.1 市场地图与十二个类别简介](../4.01-market-map.md) · [4.2 公司数据库](../4.02-database.md)
- Deep dives, among them [4.3.1 Baseten](../deep-dives/baseten.md), [4.3.2 Fireworks AI](../deep-dives/fireworks-ai.md) 与 [4.3.14 NVIDIA 的推理软件](../deep-dives/nvidia.md)
- [4.8 交易](../4.08-deals.md)

## 来源（保留原文）

- The profile pages link most sources. Facts: `data/calc/short_profiles.csv`, `profile_facts.csv`.
