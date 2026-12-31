# 4.3.6 DeepInfra

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/deepinfra.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/deepinfra.md sha256:5177f3359bda467f -->

**类型：** 公司深度解析 4.3.6 · **核对日期：** 2026-12-31 · **类别：** 推理云 · **来源：** 公司博文、对首席执行官的两次访谈、它的公开代码和状态数据、一个市场平台的公开价格、七项外部测试 · **阅读时间：** 16 分钟

## 概况

| | |
|---|---|
| 作用 | 在自己的机器上运行开放 AI 模型，以低价按词元出售产出 |
| 成立 | 2022 年 9 月，加利福尼亚州帕洛阿尔托 |
| 最近一轮融资 | B 轮，1.07 亿美元，[2026 年 5 月](https://deepinfra.com/blog/deepinfra-series-b)（等级 D）。没有给出估值。两个数据库列出 2.63 亿和 4.28 亿美元，其中一个只列出 7,150 万美元的股份（等级 E，见 `data/funding.csv` 中的一行）。其余可能是信贷，或后来才到账；没有人说明 |
| 收入 | 年化收入超过 1.05 亿美元（把一段短时期放大为一年；没有说明是哪一段），2026 年 9 月，据其自述（等级 D） |
| 芯片 | **自有，** 放在租来的机房里 |
| 结论 | **暂时的优势。** 自有机器带来低成本，约 30 人。除价格和习惯之外，很少有什么能留住共享服务的客户 |

（利益冲突说明：Anthropic 是本页作者的开发者。DeepInfra 转售九个 Claude 模型，并把相应的提示词转给 Anthropic。[NVIDIA](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) 和[三星](https://www.anthropic.com/news/series-h)对两家公司都有投资。）

## 创立故事

Nikola Borisov、Georgios Papoutsis 和 Yessenzhar Kanapin 曾为[即时通讯软件 imo](https://deepinfra.com/about) 建造服务器，它每月有 2 亿用户。Borisov 加入时约有 100 台机器，后来扩展到超过 2,000 台。[在播客中讲到的](https://palebluenexus.com/transcripts/nikola-borisov.txt)教训是：机器要自有，而且保留五到七年，而不是三年。旧机器转去做较轻松的工作。

2022 年，AI 领域几乎所有的钱都投入训练。三人押注运行模型会成为更大的工作。此后赌注没有变过。这使 DeepInfra 在这里与众不同，因为它的大多数对手起步时做的是别的事。

## 时间线

![图 1. 三轮融资，一个想法。](../../../docs/assets/svg/deepinfra-timeline.svg)

**图 1. 三轮融资，一个想法。** 来源：`data/milestones.csv`和`data/funding.csv`，2022 至 2026 年。

## 客户买的是什么

![图 2. 它也为别人建造归其所有的机器。](../../../docs/assets/svg/deepinfra-doors.svg)

**图 2. 它也为别人建造归其所有的机器。** 来源：DeepInfra 价格页，2026 年 12 月。

它不提供模型调优。在它的 94 个文字模型中，21 个是转售的，其中有 Claude 和 Gemini。

## 软件栈

![图 3. 与 Baseten 相反：借来的引擎，自有的芯片。](../../../docs/assets/svg/deepinfra-stack.svg)

**图 3. 与 Baseten 相反：借来的引擎，自有的芯片。** 来源：DeepInfra 的博文和公开代码，2026 年 12 月。

大部分工作由哪个引擎承担，并不清楚。2026 年 6 月 29 日，公司写道，vLLM [“涵盖了大部分”](https://deepinfra.com/blog/priority-service-tier)文字模型。一天后，它与 NVIDIA 一起写道，自己的软件[以 TensorRT-LLM 为基础](https://deepinfra.com/blog/deepinfra-nvidia-inference-stack)。

## 技术路线

| 技术 | 自称做什么 | 自报数字 | 等级 |
|---|---|---|---|
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 标明几乎每个模型的数值格式。目标是与原版相差不超过 1% | 4 位“有时可以”使产出翻倍 | D |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 保留以前读过的文字 | 在 DeepSeek V4.1 Flash 上超过 90% 来自缓存。一家对手的测试得到 95% | D |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md)、[2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 两者都通过 NVIDIA Dynamo | 没有给出 | D |

公司还[写明了](https://deepinfra.com/blog/nvidia-blackwell-efficient-ai-inference)推测解码，以及把模型的笔记停放在芯片之外，没有给出自己的数字。

## 公司背后的洞见

**在大路货里，成本最低者胜。** 公司用一句话说明：[“拥有自己的基础设施”](https://deepinfra.com/about)才能控制成本。

![图 4. 摊到三年：自有者 4.14 美元，租用者 5.07 美元。](../../../docs/assets/charts/deepinfra-own.svg)

**图 4. 摊到三年：自有者 4.14 美元，租用者 5.07 美元。** 来源：[DeepInfra](https://deepinfra.com/blog/own-vs-rent-b300-gpu-cluster-cost)，2026 年 12 月 28 日，等级 C；`data/calc/b300_own_or_rent.csv`。

前面的数字针对由客户拥有、由 DeepInfra 运行的集群。摊到三年，它比租用三年便宜 18%，而且包含人工。但所有者必须签五年；DeepInfra 不提供更短的合同。广告上的 2.80 美元需要用满五年，并且芯片一直有用、一直忙碌。租金上涨时（如 2026 年），自有者得利；租金下跌时则亏损。

## 对开源的贡献

DeepInfra 对开源引擎改动很多，却几乎什么也不送回去。它公开的 TensorRT-LLM、Dynamo 和 vLLM 副本含有约 900 处自己的不同改动，如果每个版本分支都重复计算则为 1,800 处。2026 年，出自它地址的改动有三处被 TensorRT-LLM 和 LMCache 接受（`data/calc/company_commits.csv`），加上其员工的私人地址至少五处。它对 Dynamo 的改动中，有四分之三把 Claude 列为共同作者。

## 独立的性能证据

![图 5. 在 DeepSeek 和 GLM-5.4 上便宜，在 Kimi 上贵，很少快。](../../../docs/assets/charts/deepinfra-ranks.svg)

**图 5. 在 DeepSeek 和 GLM-5.4 上便宜，在 Kimi 上贵，很少快。** 来源：[Artificial Analysis](https://artificialanalysis.ai/providers/deepinfra)，2026 年 12 月 30 日；名次由我们统计，等级 B。

另外四项外部测试，在全部五家托管商的页面上以同样方式列出（`data/calc/outside_tests.csv`）：

| 测试 | DeepInfra | 本库另外四家托管商（有测试时） |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference)，2026 年 9 月：向 GLM-5.3-Flash 的十家卖家提出 600 个简单问题（B；该网站也向供应商出售测试） | 典型答案 1.83 秒，十家中第九；最慢的 1% 为 17 秒，最后；全部 600 题中 95.5% 正确，**4% 从未返回**，超过该网站 1% 的上限 | 0.33 至 1.95 秒和 3.2 至 12 秒；95.8% 至 99.5% 正确，最多 1% 失败 |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep)，2025 年 12 月：难题，五个模型上的七项测试（B） | 落后最好的卖家 0.6 至 6.7 分，通过市场平台 | 0 至 6.8 分；Fireworks 通过市场平台还有 11、21 和 72 分，主要是因为答案根本没有返回。没有 Modal。约 4 分以下的差别[意义不大](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md)，2025 年 11 月：以正确格式向工具发出指令，两个 Kimi 模型（C；原样下载的免费引擎 SGLang 和 vLLM：在较旧的模型上 73% 和 76%，在较新的上 96% 和 87%） | 100% 和 87% | 72% 至 100%；没有 Modal |
| 月之暗面，2026 年底，Kimi K3.1 Pro | 不在其中 | 见其他各页 |

月之暗面是这些模型的厂商。它提前把 Kimi K3 的权重交给 [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/)，[Fireworks](https://fireworks.ai/models/kimi.md)、[Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) 和 [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) 自称是它的伙伴。

- **价格与质量。** [四所大学](https://arxiv.org/html/2609.37902v1)在 2026 年 9 月的一篇论文中比较了卖家。DeepInfra 在 17 种情形中有 12 种最便宜。它的答案在一个 Llama 模型上名列最前，在一个小模型上名列最后，作者认为这一差距尚未得到证明。他们对整个市场的发现是：更高的价格买到的是速度，而不是更好的答案。
- **损坏的工具指令。** 智能体以固定格式写出指令来启动程序。2025 年 10 月 10 日，用一个 Kimi 模型在 DeepInfra 写出的指令有 26% 是损坏的，与 Baseten、Fireworks 和 Together 差不多。两周后一个也没有。在 11 月的下一个模型上，又有 13% 损坏。2026 年 12 月，在有 20 个或更多报价的模型上，它的名次从 20 个中第 5 到 36 个中第 34（[.txt](https://providers.dottxt.ai/providers/deepinfra.json)，等级 B；.txt 出售治疗损坏调用的办法）。
- **智能体的陷阱。** 在两个 GLM 模型上，如果系统消息（给模型的隐藏指令）在聊天中途到来，它会[丢掉整个已保存的提示词](https://raw.githubusercontent.com/sst/models.dev/26e745ff8de22d2cc5ee9e5ee2847da82b8e6a27/providers/deepinfra/models/zai-org/GLM-5.3.toml)。Baseten 和 Fireworks 会保留（等级 B）。

**可靠性。** 它的状态页由自己的探测程序写成，不是手工填写。它显示 2026 年 10 月至 12 月有 41 起单个模型的重大中断，其中一半短于 53 分钟。最长的持续了十天半：[Hy4-flash](https://status.deepinfra.com/models/hy4-flash)，从 11 月 23 日到 12 月 4 日。在测量超过 60 天的 114 个模型中，居中的一个有 99.998% 的时间可用。Hy4-flash 较新，不在其中（`data/calc/status_pages.csv`）。

## 客户案例

**游戏 AI Dungeon 的制作者 Latitude，2026 年 2 月。** DeepInfra 和 [NVIDIA](https://blogs.nvidia.com/blog/inference-open-source-models-blackwell-reduce-cost-per-token/) 一起讲述这个故事。一百万词元的成本从 20 美分降到 5 美分。

![图 6. “最高 20 倍”混合了新模型、新芯片和新数值格式。](../../../docs/assets/charts/deepinfra-latitude.svg)

**图 6. “最高 20 倍”混合了新模型、新芯片和新数值格式。** 来源：DeepInfra和NVIDIA，2026 年 2 月，等级 D。

**核对算术。** 对 Latitude，20 ÷ 5 是 4，一半来自芯片，一半来自格式。这算得通。DeepInfra 还宣传[“最高 20x”](https://deepinfra.com/blog/deepinfra-series-b)，并归功于新芯片和软件。它自己 2 月的表显示，其中 5 倍的一步来自更换模型：从每个词都用上全部权重的模型，换成只用一小部分的[专家混合模型](../../part-2-techniques/cards/2.09-moe-serving.md)。缺少负载、文字长度、速度，以及“成本”包含什么。也缺少 Latitude 付多少钱。

**更好的一笔账来自对手。** 卖家 Keln [回放了](https://keln.ai/blog/ai-inference-provider-benchmark-2026)编程智能体的 1,440 轮会话，录制自 Anthropic 的工具 Claude Code。DeepInfra 全部作了回答，在五家中价格最低，写出速度最慢。

![图 7. 约 5,900 万词元的提示词，账单 1.57 美元。](../../../docs/assets/charts/deepinfra-bill.svg)

**图 7. 约 5,900 万词元的提示词，账单 1.57 美元。** 来源：Keln，2026 年 11 月，等级 D；DeepSeek V4.1 Flash 1017，按那一周的价格；拆分由我们计算。

Keln 没有印出总数。5,900 万是 1,440 轮乘以中间长度 40,665 词元。所以一百万词元约花 3 美分。**卖家可以让词元翻倍，收入却几乎不动。**

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [LiveKit](https://livekit.com/legal/sub-processors) 把它列为供应商，与 Baseten、Groq、Modal 等并列 |
| 列在客户的法定供应商名单中 | 在[一份索引](https://thirdpartyindex.com/vendors/deepinfra)中有 10 家公司，其中有 LiveKit、Telnyx 和 Requesty |
| 联合案例，数字由卖家给出 | Latitude |
| 由 DeepInfra 引用或提及 | Venice AI、OpenCode。LiveKit 说[“每天几十亿词元”](https://www.financialcontent.com/article/gnwcq-2026-9-29-deepinfra-surpasses-100m-arr-triples-token-volume)。humans& [订购了](https://finance.yahoo.com/technology/ai/articles/deepinfra-humans-partner-power-next-130000366.html)一个超过 1,000 块 B300 的集群；其联合创始人 Georges Harik 是 DeepInfra 最近一轮的领投人之一，也是 imo 的联合创始人 |
| 通过市场平台 | 如果它 12 月所说的每周 40 万亿成立，约 39% 的词元来自 OpenRouter（由我们相除） |

最近 30 天，它在 [OpenRouter](https://openrouter.ai/provider/deepinfra) 上售出的其他厂商模型的词元多于任何人：71 万亿，占全部此类词元的 10%（`data/calc/openrouter_sellers.csv`）。最近一周，Morph 以 18 万亿对 16 万亿超过了它。

## 定价

许多人认为 DeepInfra 最便宜。它确实便宜，但很少是最便宜的：

![图 8. 对智能体的工作，在每个新模型上都有别家要价更低。](../../../docs/assets/charts/deepinfra-place.svg)

**图 8. 对智能体的工作，在每个新模型上都有别家要价更低。** 来源：OpenRouter 的公开价格，2026 年 12 月 30 日，由我们计算。

**它为什么卖得这么多？** 我们的解读：它在该平台上列出的模型多于任何其他卖家（81 个），而且不保留提示词。许多买家让平台来选择，而那种选择考虑的不只是价格。

![图 9. 价目表只是一张快照。](../../../docs/assets/charts/deepinfra-history.svg)

**图 9. 价目表只是一张快照。** 来源：目录 models.dev 中带日期的条目，2026 年 2 月至 12 月。

芯片则走向相反。2026 年 5 月，Borisov 说 B200 每小时的价格是 2.75 美元。12 月的价目表写的是 4.89 美元，贵了 78%。

## 收入

| 数字 | 类型 | 时期 | 谁说的 | 等级 |
|---|---|---|---|---|
| 超过 1.05 亿美元 | 年化收入 | 2026 年 9 月 | [公司新闻稿](https://finance.yahoo.com/technology/ai/articles/deepinfra-surpasses-100m-arr-triples-130000123.html) | D |
| 超过 1 亿美元 | 年化收入 | 2026 年 12 月 | 首席执行官，[访谈](https://tfir.io/cut-ai-inference-costs-deepinfra/) | E |

两个日期之间，它的词元几乎翻倍，从每周 22 万亿增至超过 40 万亿。（12 月 28 日的一篇博文仍写 22。）收入数字没有动。也许只是旧数字。也可能如图 7 所示，词元与钱已经脱节。利润率和利润没有披露。

## 算力

DeepInfra 在美国八处机房拥有服务器。建筑归运营商所有。2026 年 7 月宣布了第九处，在多伦多，用于推理。12 月，Borisov 说所有推理都在美国运行。所以我们不知道多伦多在做什么。

它用股份和贷款付款。Borisov 称[债务](https://palebluenexus.com/transcripts/nikola-borisov.txt)是“一种重要的工具”。没有公开贷款方、金额或利率。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 DeepInfra |
|---|---|---|
| Parasail、ModelRun（[Modular](modular.md)）和几十家年轻卖家 | 新模型上价格更低 | 清单更长，有多年的记录 |
| [Fireworks](fireworks-ai.md)、[Baseten](baseten.md) | 速度、调优、工程师 | 在一些模型上约为一半的价格 |
| [Together AI](together-ai.md) | 训练、集群 | 词元和芯片更便宜 |
| 模型的厂商 | 最先有新版本 | 一个地址后面有许多厂商 |

没有找到离开并明说的客户。在市场平台上，离开不需要宣布。

## 优势检验

![图 10. 低成本生产者，也有低成本生产者的弱点。](../../../docs/assets/charts/deepinfra-advantage.svg)

**图 10. 低成本生产者，也有低成本生产者的弱点。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 在一些模型上便宜，在另一些上居中 |
| 流程锁定 | 2 | 几种服务，都在标准接口后面；不提供调优 |
| 对开源的影响力 | 1 | 拿得多，给得少 |
| 获取芯片的能力 | 3 | 自有；规模不明 |
| 客户关系 | 3 | LiveKit 给出了自己的要求和用量。大多数客户自己上门 |
| 独有的负载数据 | 1 | 不保留提示词 |
| 人才 | 2 | 擅长以低成本运行机器 |
| 中立性 | 3 | 任何开放模型，只用 NVIDIA 芯片 |
| 融资能力 | 2 | 共 1.33 亿美元 |

**资金充足的对手能在 12 个月内照搬吗？** 软件可以。早早买下、部分靠信贷的自有机器，以及用 30 人运行它们的习惯，则没那么快。

**结论：暂时的。** 低成本是真实的优势，也是最容易被竞争掉的优势。几十家新卖家的要价已经更低。

## 看多与看空

**看多。** 开放模型的词元变成像内存芯片那样的大路货。那时，成本最低的生产者活下来。DeepInfra 拥有自己的设备，让旧机器保持忙碌，需要的人很少。

**看空。** 价格下降得比成本快。五个月里，它把 GLM-5.2 降价 40%。价格缩水时，贷款不会跟着缩水。

**能一锤定音的事实：** 每芯片小时的收入，与 DeepInfra 出租同一芯片的 5.89 美元相对照。

半导体行业最接近的类比是标准内存芯片的厂商。产品到处都一样，买家会为一美分更换供应商，每比特成本最低者胜。在那里，最低成本来自最新的机器，所以内存厂商必须不断购买。DeepInfra 的创始人押注的恰好相反：一直忙碌的旧机器。这个类比在进入门槛上不成立：内存工厂要花几十亿美元，新的词元卖家用租来的芯片和免费的引擎就能起步。

## 相关页面

- [4.3.2 Fireworks AI](fireworks-ai.md), [4.3.3 Together AI](together-ai.md), [4.3.1 Baseten](baseten.md)
- [2.19.10 同一个模型，不同的答案](../../part-2-techniques/case-studies/10-same-model-different-answers.md), a test of sellers
- [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md), which decides an agent's bill

## 来源（保留原文）

- [D] DeepInfra (2026-05-04). Series B. <https://deepinfra.com/blog/deepinfra-series-b>
- [C] Nikola Borisov, podcast (May 2026), automatic transcript. <https://palebluenexus.com/transcripts/nikola-borisov.txt>
- [E] TFiR (2026-12-16). Interview. <https://tfir.io/cut-ai-inference-costs-deepinfra/>
- [C] DeepInfra (2026-12-28). Owning or renting a B300 cluster. <https://deepinfra.com/blog/own-vs-rent-b300-gpu-cluster-cost>
- [D] DeepInfra and NVIDIA (2026-02-12). <https://deepinfra.com/blog/nvidia-blackwell-efficient-ai-inference>
- [B] Universities of Sydney, Johns Hopkins, Stanford and City University of Hong Kong (2026-09-29). <https://arxiv.org/html/2609.37902v1>
- [D] Keln (November 2026). <https://keln.ai/blog/ai-inference-provider-benchmark-2026>
- [A] OpenRouter, public prices and counts, 2026-12-30. <https://openrouter.ai/provider/deepinfra>
- [B] Artificial Analysis, opened 2026-12-30. <https://artificialanalysis.ai/providers/deepinfra>
- [A] DeepInfra, status feed, opened 2026-12-30. <https://status.deepinfra.com/status.atom>
