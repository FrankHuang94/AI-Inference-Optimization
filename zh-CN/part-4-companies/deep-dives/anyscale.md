# 4.3.12 Anyscale

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/anyscale.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/anyscale.md sha256:d26ae9072fd314dc -->

**类型：** 公司深度解析 4.3.12 · **核对日期：** 2026-12-31 · **类别：** 把 AI 工作分散到许多机器的软件 · **来源：** 固定状态下的 Ray 代码和规则、价目表、一份招股书、公司博文、一项外部研究、关于失败出售的新闻报道 · **阅读时间：** 14 分钟

## 概况

| | |
|---|---|
| 作用 | 出售 Ray 的托管版本；Ray 是把 AI 工作分散到许多机器的免费程序。自 2026 年 12 月起重新出售词元，据 Nscale 说是在该公司的机器上。它已宣布将出租芯片 |
| 成立 | 2019 年，旧金山，由伯克利的 Ray 制作者创立 |
| 最近一轮融资 | 2022 年，估值 13.8 亿美元（新闻报道，等级 E）。[出售给 Nscale](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement) 的交易在 2026 年 12 月失败 |
| 收入 | 从未给出金额。[TechCrunch](https://techcrunch.com/2026/07/30/nscale-buys-anyscale-as-it-seeks-to-own-more-of-the-ai-compute-stack/) 转述公司的说法：2026 年某季度比上一季度多 70%（等级 E） |
| 芯片 | 客户的，或它在大型云账户中的机器。2026 年 12 月签下自己的首批租约，规模没有公开 |
| 结论 | **暂时的优势。** 围绕自己所领导的程序的、可被照搬的产品。Ray 使用广泛。有多少人付费没有公开 |

（利益冲突说明：Anthropic 是本页作者的开发者。Addition 投资了 Anyscale 和 [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)。Nscale 是 Anthropic 的供应商。Anyscale 的员工大量使用 Claude 编写 Ray，下面的案例则关于取代 Claude。其中的评判者是 Claude 模型。）

## 创立故事

Robert Nishihara 和 Philipp Moritz 曾是伯克利的博士生。他们想研究机器学习，结果却[“把大部分时间花在搭建基础设施上”](https://www.anyscale.com/blog/ray-by-anyscale-joins-pytorch-foundation)。最早的代码写于 2016 年 2 月 7 日。它起初叫“orchestra”，6 月有一周叫“halo”，此后叫 Ray。

[论文](https://arxiv.org/abs/1712.05889)在 2017 年发表，公司在 2019 年成立。Databricks 的创始人之一 Ion Stoica 和 Michael I. Jordan 加入了他们。2019 年，Simon Mo 写下 Ray 用于模型服务的最早代码，后来领导 vLLM 并创办了 [Inferact](inferact.md)。

## 时间线

![图 1. 两次成为词元卖家，一次差点被出售。](../../../docs/assets/svg/anyscale-timeline.svg)

**图 1. 两次成为词元卖家，一次差点被出售。** 来源：`data/milestones.csv`、`data/funding.csv` 和 `data/deals.csv`，2016 至 2026 年。

**失败的出售。** 英国数据中心建造商 Nscale 在 2026 年 7 月 28 日签约。Bloomberg 给出的价格是 16.5 亿美元的股票（等级 E）。收购取决于 [Nscale 的上市](https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm)，而上市推迟到了 2027 年。12 月 9 日，即签约 134 天后，双方终止了交易。Bloomberg [写道](https://news.bgov.com/mergers-and-acquisitions/nscale-axes-1-65-billion-anyscale-deal-in-deepening-cash-crunch)，Nscale 为缓解现金紧张而放弃收购（等级 E）。Nscale 说这是[双方共同的决定](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement)。Anyscale 写的是：[“我们决定离开”](https://www.anyscale.com/blog/building-a-multi-cloud-full-stack-ai-platform)。

## 客户买的是什么

![图 2. 费用跟着机器的价格走，而不是跟着工作量走。](../../../docs/assets/svg/anyscale-doors.svg)

**图 2. 费用跟着机器的价格走，而不是跟着工作量走。** 来源：[价目表](https://www.anyscale.com/pricing-detail)和 AWS 价格数据，2026 年 12 月，由我们相除，`data/calc/anyscale_fee.csv`。618 种机器类型中，551 种与四分之一相差在百分之一以内，其中包括全部 40 种带 GPU 的。价目表以点数计价；我们按[主价格页](https://www.anyscale.com/pricing)取每点 0.185 美元。

在 AWS 享受 40% 折扣的客户，仍按全价付这笔费用。所以除非合同另有规定，25% 变成实际账单的 42%（由我们计算）。在客户自己的云中，同样一台带一块 H100 的机器，Anyscale 每小时收费 1.72 美元，Northflank 0.44 美元，Beam 2.61 美元（`data/calc/byoc_fees.csv`）。

## 软件栈

![图 3. 自家免费程序的闭源版本，使用别人的引擎。](../../../docs/assets/svg/anyscale-stack.svg)

**图 3. 自家免费程序的闭源版本，使用别人的引擎。** 来源：Anyscale [文档](https://docs.anyscale.com/runtime)和 de9edcc 提交处的 Ray，2026 年 12 月。

**Ray 不是引擎。** 答案由 vLLM 计算。Ray Serve 启动 vLLM 的副本，把它们放到机器上，向它们发送请求，并改变它们的数量。所以它做的工作与 [llm-d](../../part-3-frameworks/deep-dives/3.05-llm-d.md) 和 [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) 相同。差别在于：Ray 还在同一个 Python 程序里处理数据和训练。

## 技术路线

| 技术 | 作用 | 它给的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 把请求转给各副本 | 用随机文字和极小的模型，工作量为自己旧版本的 [4.4 和 24.8 倍](https://www.anyscale.com/blog/high-performance-distributed-inference-ray-serve-llm-vllm-google-kubernetes-gke)。旧版本原有的一项补救措施在双方都被关闭。与 vLLM 的免费路由器持平：到第一个词为千分之 355 秒对 389。缺少数值格式 | D |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | 读取和写出使用不同的芯片 | 在相同的芯片上，请求数为 [1.3 至 2.3 倍](https://www.anyscale.com/blog/ray-vllm-prefill-decode-disaggregation-amd-mi325x-67-percent-savings)，AMD MI325X。如果只看第一个词，则落败。缺少数值格式 | D |
| [2.5 KV 缓存卸载与存储分层](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | 把读过的内容存在服务器内存里 | 使用取自 Claude 会话的 58 段真实提示词，请求数为 [3.8 倍](https://www.anyscale.com/blog/run-coding-agents-on-your-own-gpus)，一台机器，一个模型副本。缺少引擎版本 | D |

**它最好的教训来自一次错误。** 在 2026 年 12 月的一次测试中，因为两项设置不匹配，它的新路由器起初丢弃了每一条关于已存文字的消息。而“每一个路由决定”仍被报告为考虑了缓存。只有测量才揭示了这一点。修复之后，能容纳的请求多了 26%。

## 公司背后的洞见

应当由一个程序准备数据、训练模型并提供服务。第一篇论文在 2017 年就提出了这一点。商业的那一半是后来才有的。

2026 年 12 月出现了一句新话：客户希望从一家卖家得到软件**和**芯片。此前，公司一直以客户自带芯片为荣。

## 对开源的贡献

![图 4. Ray 属于一个基金会，制作者仍在掌舵。](../../../docs/assets/charts/anyscale-control.svg)

**图 4. Ray 属于一个基金会，制作者仍在掌舵。** 来源：Ray 的[规则和历史](https://github.com/ray-project/ray/blob/de9edcc0d6f3c7c83b96275e75bf95c51c827bfb/doc/source/ray-governance/index.md)，2026 年 7 月至 12 月，2,238 次改动，我们的统计，等级 A。

2025 年 10 月，名称归了 PyTorch 基金会。委员会超过 67% 的票数可以更换成员，而 Anyscale 的人占 71%。2026 年 12 月 28 日，Google 得到了第一个属于其他公司的席位。

**付费版的领先流入免费版。** 有一个开关，在付费版中[宣传](https://docs.anyscale.com/runtime/serve)可使请求“最多增加 54%”，其实已在免费代码里。它是关闭的，任何人都可以打开。

2026 年下半年，Ray 的改动中有 45% 注明了 AI 工具，几乎总是 Claude。12 月是 57%（`data/calc/anyscale_ai_share.csv`）。Anyscale 自己[说是 90%](https://www.anyscale.com/blog/migrating-claude-code-traffic)，使用 Claude 或 Codex。并非每次改动都注明帮手。

## 独立的性能证据

**对付费平台，我们没有找到。** 它在 OpenRouter 上的词元由外部人士测量：

| 测试（与其对手相同） | Anyscale 的 DeepSeek V4.1 Flash | 等级 |
|---|---|---|
| [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)，2026 年 12 月 31 日的半小时，我们的统计 | 71 个中，按减价 50% 后的价格第 31，按速度第 28，按等第一个词的时间第 30 | B，价格为 A |
| 损坏的工具指令，[.txt](https://providers.dottxt.ai/providers/anyscale.json)，2026 年 12 月 24 日至 31 日 | 56 个中第 23 和 41 个中第 18，该模型的两个版本 | B |
| Artificial Analysis、Openbenchmarks、Epoch AI、InferenceX、MLPerf | 我们没有找到结果 |  |

免费的 Ray 也经过测试。芝加哥大学和阿贡的一项外部[研究](https://arxiv.org/abs/2609.10812)在 Intel 芯片上运行了它。

![图 5. 它扩展得很好，启动得很慢。](../../../docs/assets/charts/anyscale-scale.svg)

**图 5. 它扩展得很好，启动得很慢。** 来源：ExaServe，2026 年 9 月，经修改的 Ray 2.53.0，Llama 3 8B，每台机器 12 个副本，等级 C。

答案整段发送时，256 台机器每秒回答 27,100 个请求，几乎与机器数量同步增长。像聊天那样逐词发送答案时，每一种常用的前门都撑不住。Ray 自 2.55 版起提供的 HAProxy，在每秒约 4,700 个请求处停住。Ray 自己的前门只完成了 3%。

## 客户案例

**我们没有找到可以重新计算的客户案例，所以采用 Anyscale 自己的使用。** 它的员工使用 Claude Opus 5.5 编写代码。2026 年，它把其中很大一部分工作搬到自家平台上的开放模型 GLM-5.3，并[公布了金额](https://www.anyscale.com/blog/migrating-claude-code-traffic)（等级 C）。它的许多工程师仍把 Opus 用作主要智能体。

- 这笔账假设智能体每写一个词元要读 142 个，其中 95% 来自缓存。公开的记录显示为 117 至 269。
- 于是 Claude Opus 5.5 每百万词元 0.58 美元，GLM-5.3 按厂商标价为 0.35 美元。
- 一块 B200 芯片每秒写 64.3 个词元。按每小时 5.50 美元且一直忙碌计，是 **0.17 美元**，即 Opus 的 3.5 分之一（博文说 3.4）。

三笔账都正确（`scripts/calc/anyscale_case.py`）。博文写明了一个隐情：人们让这类机器忙碌的时间也许只占一周的 15% 至 30%，而低于 29% 时 Opus 更便宜。

![图 6. 同一个模型的便宜卖家，要价不高于裸芯片的成本。](../../../docs/assets/charts/anyscale-case.svg)

**图 6. 同一个模型的便宜卖家，要价不高于裸芯片的成本。** 来源：Anyscale，2026 年 12 月；DeepInfra 和 OpenRouter 的价格，2026 年 12 月；由我们计算。自有芯片按一直忙碌计算。

**博文没有写明的。** 厂商的标价不是市场价格。按同样的算法，如果来自缓存的比例相同，DeepInfra 和 Modular 出售同一模型的价格是 0.14 至 0.16 美元。这不高于从不休息的自有芯片的成本。而且 5.50 美元是预留一年的价格。加上 Anyscale 价目表上的费用是 0.27 美元，按其每小时标价 17.80 美元则是 0.54 美元。

**质量也下降了。** 在 50 项真实任务上，由三个 Claude 模型担任评判，得分是 10 分中的 6.3 对 8.5。Anyscale 提醒，它们“可能偏向 Opus”。博文引用的一项外部指数也把 Opus 排在前面，59 对 32。

**一个较旧的案例**没有日期。招聘网站 Handshake 使用经过调优的小模型 Llama 2 7B，每小时 3,500 万词元[付 2.00 美元](https://www.anyscale.com/resources/case-study/how-handshake-saves-50-on-llm-gpu-costs-with-anyscale)。即每百万 0.057 美元（等级 D）。缺少芯片种类和等待时间。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [Notion](https://www.notion.com/blog/two-years-of-vector-search-at-notion)：“我们没有专门的机器学习基础设施团队”。它预计其中一个步骤的成本会下降 90% 以上 |
| 有数字的联合案例 | Handshake、Attentive、Geotab、Coinbase、Canva、Runway |
| 仅提及名字 | BMW、TripAdvisor、Physical Intelligence |
| 免费 Ray 的大用户 | Amazon 的数据团队、Samsara、Uber、腾讯。是否付费没有公开 |

## 定价

时隔两年多，词元在 2026 年 12 月 15 日回来了。它在 OpenRouter 上的用量很小，在截至 12 月 29 日的一周里，有流量的 100 家卖家中排第 41（`data/calc/openrouter_sellers.csv`；它自己各天的数据见 `anyscale_openrouter_daily.csv`）。第一项服务始于 2023 年 9 月，每百万词元 1 美元。它在 2024 年 8 月关闭 `[VERIFY]`：[2024 年 6 月的一则说明](https://www.anyscale.com/press/anyscale-launches-new-service-anyscale-endpoints-10x-more-cost-effective-for-most-popular-open-source-llms)把它并入平台，而 8 月 1 日这个日期，我们只在搜索结果中见到。我们没有找到公布的理由。一位分析师在 2023 年 12 月写过，所有这类服务都在亏钱（等级 E，[第 4.0 页](../4.00-history.md)）。Anyscale 自己没有提到价格。

## 收入

从未给出金额。一家基金给出了较为冷静的估值。Fundrise 在 2023 年以 4.88 美元买入股份。到 2026 年 11 月，即使在 16.5 亿美元的收购要约之后，它仍[按该价格记账](https://www.sec.gov/Archives/edgar/data/1867090/000186709026000135/primary_doc.xml)（等级 A）。

## 算力

客户的云，或 Anyscale 在大型云自有账户中的机器。2026 年 12 月，它签下[“首批 GPU 交易”](https://www.anyscale.com/blog/building-a-multi-cloud-full-stack-ai-platform)，承诺由一家提供芯片和软件。这项服务尚未开放。据 [Nscale 12 月 9 日的公告](https://www.nscale.com/press-releases/nscale-and-anyscale-end-acquisition-agreement)，词元服务在该公司的机器上运行，而它曾想收购 Anyscale。没有提到其他卖家和规模。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Anyscale |
|---|---|---|
| 免费的 Ray | 同样的程序，不收费 | 不需要团队来运行 |
| [Modal](modal.md)、Runpod | 按秒付费，立即开始 | 数据、训练和服务在一个程序里 |
| llm-d、Dynamo | 为 Kubernetes 和 NVIDIA 的机柜而造 | 用 Python，而不是一整套云机制 |

**麻烦。** Ray 多年来没有锁，制作者认为它应当放在封闭的网络里。攻击者利用了这一点。2025 年 11 月，一家安全公司[描述了](https://www.oligo.security/blog/shadowray-2-0-attackers-turn-ai-against-itself-in-global-campaign-that-hijacks-ai-into-self-propagating-botnet)第二轮攻击，攻击者接管开放的 Ray 机器来挖掘数字货币。2026 年 8 月，[另一个漏洞](https://www.anyscale.com/blog/ray-cve-2025-62593-kev-what-you-need-to-know)被列入美国的在用漏洞清单；它早在九个月前就已修复。自 2026 年 10 月起，Ray 在单台机器上[默认要求密钥](https://github.com/ray-project/ray/blob/de9edcc0d6f3c7c83b96275e75bf95c51c827bfb/doc/source/ray-security/token-auth.md)，自 2026 年 12 月起在每个集群中都是如此。

## 优势检验

![图 7. 它掌舵一个广泛使用的程序，此外很少有别人缺少的东西。](../../../docs/assets/charts/anyscale-advantage.svg)

**图 7. 它掌舵一个广泛使用的程序，此外很少有别人缺少的东西。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 词元居中，71 个中价格第 31、速度第 28。平台没有外部测试 |
| 流程锁定 | 2 | 用 Ray 编写的程序在免费的 Ray 上也能运行 |
| 对开源的影响力 | 3 | 它掌舵广泛使用的程序 Ray，但没有引擎 |
| 获取芯片的能力 | 2 | 从大型云和 Nscale 租用，规模不明 |
| 客户关系 | 3 | Notion 亲自出面说话并给出预测；六个联合案例 |
| 独有的工作负载数据 | 1 | 没有展示 |
| 人才 | 3 | 由 Ray 的制作者领导 |
| 中立性 | 4 | 四家芯片厂商，三家云 |
| 融资能力 | 2 | 融资 2.59 亿美元，最后一笔在 2022 年；一次失败的出售 |

**资金充足的对手能在 12 个月内照搬吗？** 产品可以：任何云都可以出售托管的 Ray，Google 和 Amazon 就在这样做。委员会的席位不行。

**结论：暂时的优势。** 围绕自己所领导的程序的、可被照搬的产品。领先是真实的。四年里它的价值几乎没有增长：2022 年为 13.8 亿美元，2026 年有一份 16.5 亿美元的换股收购要约，没有兑现。

## 看多与看空

**看多。** 智能体和训练需要在许多机器上运行许多不同的程序。Ray 正是为此而造。重获独立后，它能与每家云保持伙伴关系。

**看空。** 免费版本几个月内就会得到付费版的领先之处。Kubernetes 上的服务归了 llm-d 和 Dynamo。而且，经营芯片的生意需要公司没有的钱。

**能一锤定音的事实：** 2027 年的新一轮融资，或首次公布的收入金额。

半导体行业最接近的类比是设计工具厂商：免费送出基础工具，出售用于大型项目的版本。这个类比不成立之处在于，客户不改一行就能回到免费的工具。

## 相关页面

- [4.5.2 Modal 与其他无服务器平台](../comparisons/02-serverless-platforms.md) · [4.3.7 Inferact（vLLM）](inferact.md) · [4.3.4 Modal](modal.md)
- [3.11 编排与路由](../../part-3-frameworks/layers/3.11-orchestration-routing.md) · [4.6.2 把开源引擎变成一家公司](../case-studies/02-open-source-to-company.md)
- [4.8 交易](../4.08-deals.md)

## 来源（保留原文）

- [A] Ray, rules and code at commit de9edcc, 30 December 2026. <https://github.com/ray-project/ray>
- [A] Nscale (2026-11-12). Prospectus, amended. <https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm>
- [B] Moritz and others (2017). Ray. <https://arxiv.org/abs/1712.05889>
- [B] Anyscale, prices in detail, 31 December 2026. <https://www.anyscale.com/pricing-detail>
- [E] Bloomberg (2026-12-09). Why the sale ended. <https://news.bgov.com/mergers-and-acquisitions/nscale-axes-1-65-billion-anyscale-deal-in-deepening-cash-crunch>
- [C] University of Chicago, Argonne (2026-09-09). ExaServe. <https://arxiv.org/abs/2609.10812>
- [C] Anyscale (2026-12-10). Moving Claude Code traffic. <https://www.anyscale.com/blog/migrating-claude-code-traffic>
