# 4.3.7 Inferact（vLLM）

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/inferact.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/inferact.md sha256:f5101eeed989f453 -->

**类型：** 公司深度解析 4.3.7 · **核对日期：** 2026-12-31 · **类别：** 引擎公司 · **来源：** 公司博文、其合同和文档、vLLM 的治理文件和 git 历史、一个市场平台的公开计数 · **阅读时间：** 14 分钟

## 概况

| | |
|---|---|
| 作用 | 出售词元、预留容量和本地部署的服务平台，全部建立在免费引擎 vLLM 之上 |
| 成立 | 2025 年 11 月，旧金山（新闻报道，等级 E）；2026 年 1 月正式亮相 |
| 最近一轮融资 | 种子轮，1.5 亿美元，估值 8 亿美元，[2026 年 1 月](https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference)（等级 D）。未说明是投前还是投后 |
| 收入 | 我们没找到数字 |
| 芯片 | 租用；未公布供应商 |
| 结论 | **未经证实。** 它的一位创始人写了引擎第一个版本的大部分。我们没有找到任何公开说自己付费的人 |

（利益冲突说明：Anthropic 是本页作者的开发者。Lightspeed 领投过 Anthropic 的一轮融资，并共同领投了另一轮。Sequoia 和 Altimeter 是其 [H 轮](https://www.anthropic.com/news/series-h)的领投方之一。三家都持有 Inferact 的一部分。Inferact [内部使用](https://inferact.ai/news/agent-v-connecting-people-and-agents-for-autonomous-inference)的一个智能体，约 31% 的词元由 Claude 处理。自 2026 年 7 月以来，出自 Inferact 地址的 vLLM 改动中，60% 把 Claude 列为共同作者，大多是 Claude Opus 5.5。）

本页讲的是公司。引擎有[自己的一页](../../part-3-frameworks/deep-dives/3.01-vllm.md)和[自己的历史](../../part-3-frameworks/case-studies/01-vllm-history.md)。

## 创立故事

vLLM 出自伯克利的一个实验室。公司由它的四位制作者经营：Simon Mo 任首席执行官，Woosuk Kwon 任首席技术官，Kaichao You 任首席科学家，以及 Roger Wang。Kwon 是 [vLLM 背后论文](../../part-2-techniques/breakthroughs/04-pagedattention.md)的第一作者，先后经过 Google DeepMind 和 Thinking Machines Lab。他们的教授 Ion Stoica 和 Joseph Gonzalez 在公司亮相的博文上署名。论文的九位作者中有几位在别处工作。最有名的是另一位第一作者 Zhuohan Li，[在 Meta 工作](https://zhuohan.li/)。

**计划在一年之内改变了。** 1 月，投资者 Andreessen Horowitz 写道，公司打算[“与现有供应商合作，而不是与它们竞争”](https://a16z.com/announcement/investing-in-inferact/)。11 月，Inferact 开始以自己的名义出售词元，与那些供应商并列。它没有解释这一变化。说这是变化，是我们的解读。

## 时间线

![图 1. 在公司出现之前，引擎已经免费了两年半。](../../../docs/assets/svg/inferact-timeline.svg)

**图 1. 在公司出现之前，引擎已经免费了两年半。** 来源：`data/milestones.csv`和`data/funding.csv`，2023 至 2026 年。

## 客户买的是什么

![图 2. 四个价格中只有一个是公开的。](../../../docs/assets/svg/inferact-doors.svg)

**图 2. 四个价格中只有一个是公开的。** 来源：[Inferact 的价格页](https://inferact.ai/pricing)和[文档](https://docs.inferact.ai/index.md)，2026 年 12 月。

## 软件栈

![图 3. 核心是免费的引擎，外面是需要许可的平台。](../../../docs/assets/svg/inferact-stack.svg)

**图 3. 核心是免费的引擎，外面是需要许可的平台。** 来源：Inferact 的合同和博文，2026 年 11 月和 12 月。

2026 年 11 月 3 日的[合同](https://inferact.ai/msa)把“推理引擎组件”列入安装在客户处的软件。它禁止客户反编译，也禁止公布性能结果。它没有说明引擎以什么形式提供，也没有说明与免费版有何不同。开源部分保留各自的许可证。首席执行官[写道](https://inferact.ai/news/building-autonomous-inference-system)，在一次部署中，开源和生产在“同一个分支上”运行。

## 技术路线

| 技术 | 自称做什么 | 自报数字 | 等级 |
|---|---|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 在 Google 的 TPU 上，整个写出步骤用一个程序 | Kimi K3 在 16 块 TPU 芯片上单用户[每秒超过 700 词元](https://inferact.ai/news/tpu-megakernels)，在 16 块 GB200 上为 452。这需要连续六个猜测的词都正确，是通常 3 至 6 个的上限。不用猜测时为 1.4 至 2 倍 | C |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 规划已保存的文字放在哪里 | 在[一种 TPU 配置](https://inferact.ai/news/scaling-kimi-k3-1-pro-agentic-serving-on-tpu)上，提示词词元有 75% 放在写答案的芯片那里，此前是 31%（Kimi K3.1 Pro） | C |
| [2.10 并行与机柜级服务](../../part-2-techniques/cards/2.10-parallelism-rack-scale.md) | 按层拆分模型来读提示词 | 见下文 | C |
| [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md) | 由智能体搜索更好的设置 | 一天之后，在很长的提示词上第一个词早到 2.8 倍 | D |

Inferact 公布的细节比大多数公司多。它[关于按层拆分的博文](https://inferact.ai/news/pipeline-parallelism-in-agentic-era)写明了自己的局限：

![图 4. 新布局在中段获胜，在没有耐心的用户那里落败，满载时打平。](../../../docs/assets/charts/inferact-pipeline.svg)

**图 4. 新布局在中段获胜，在没有耐心的用户那里落败，满载时打平。** 来源：Inferact，2026 年 11 月，等级 C。

## 公司背后的洞见

**运行流量，从中学习，并把引擎的改动送出去。** 用 Mo 的话说，“我们找到的每一项性能改进都会[回到上游](https://inferact.ai/news/building-autonomous-inference-system)的 vLLM。”Inferact 出售的是运行，而不是程序。同一篇文章承认了弱点：这个循环“仍然狭窄”，因为 Inferact 只看得到自己的服务器，以及别人愿意分享的内容。

**为什么不出售支持？** 我们的解读：赚不了多少。在 AWS 上，内含其 vLLM 版本的 Red Hat AI 专用 Linux，在八块 H100 的服务器上[每小时 0.40 美元](https://aws.amazon.com/marketplace/pp/prodview-vc3qboqpcobr6)。即每块芯片 0.05 美元，是芯片租金的 1% 至 2%。按年购买时，单独的引擎约为 0.29 美元，按小时购买的完整平台为 0.74 美元（[第 4.3.13 页](red-hat.md)）。

## 对开源的贡献

![图 5. 四分之一的席位，以及裁决争端的五席中的三席。](../../../docs/assets/charts/inferact-seats.svg)

**图 5. 四分之一的席位，以及裁决争端的五席中的三席。** 来源：vLLM 的提交者名单，2026 年 12 月；`data/calc/maintainers_by_employer.csv`。

在十一位负责人之上，[项目规则](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/governance/process.md)还列出五位*首席维护者*。其他人无法达成一致时由他们决定，对规则的修改也由他们通过。五人中有三人经营 Inferact，一人在 Meta，一人在 Red Hat。

vLLM 这个名字是一个基金会的[注册商标](https://lfprojects.org/policies/trademark-policy/)，不属于 Inferact。项目规则说，席位属于个人，而不是公司。Red Hat 及其所有者 IBM 合计有 15 个席位，Inferact 有 16 个。

**它写了多少代码？** 2026 年 7 月至 12 月，vLLM 的改动有 5% 出自它的地址，即 10,563 次中的 525 次。加上其员工的私人地址，是 15% 至 20%。一个使用 Inferact 地址的机器人让它看起来多得多：

![图 6. 这个机器人把别人提出的改动更新到最新状态，自己几乎不写。](../../../docs/assets/charts/inferact-agent.svg)

**图 6. 这个机器人把别人提出的改动更新到最新状态，自己几乎不写。** 来源：vLLM 的 git 历史，2026 年 12 月，我们的统计；[第 61592 号改动](https://github.com/vllm-project/vllm/commit/d36158f91)。

## 独立的性能证据

- **答案。** 月之暗面测试谁能正确地提供它的 Kimi 模型。在 Kimi K3.1 Pro 上，Inferact 在全部五项测试中[与厂商相差两分以内，或高于厂商](https://github.com/MoonshotAI/Kimi-Vendor-Verifier)，十一家外部卖家几乎都是如此（等级 C）。两家是[伙伴](https://inferact.ai/news/moonshot-partnership)：Inferact 在发布前帮助准备了该模型。所以这是厂商的核查，不是外部测试。
- **工具调用。** [.txt](https://providers.dottxt.ai/providers/inferact-vllm.json) 在 2026 年 12 月 23 日至 29 日统计了一个市场平台上损坏的工具调用。在八个模型上，Inferact 的名次从第一到 56 个中第 55（等级 B；.txt 出售治疗损坏调用的办法）。
- **速度。** 只有一次读数。2026 年 12 月 31 日，它的 DeepSeek V4.1 Flash 快速版是 [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) 上 71 个报价中最快的，每秒 791 词元，也是最贵的（等级 B，价格为 A）。免费引擎在 [InferenceX](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) 上的结果是公开的，由它自己提交。

## 客户案例

**中国模型厂商 MiniMax，2026 年 10 月。** Inferact 说，[自发布以来](https://inferact.ai/news/minimax-partnership)，它与 MiniMax 自己的机器一起承载了 MiniMax M3.1 Flash 的部分流量。切换之前，它把所有线上请求复制给新模型，作为预演。

**核对算术。** 第一个词在 0.8 秒后到来，而不是 1.5 秒，[这是一半请求的情况](https://inferact.ai/news/building-autonomous-inference-system)。即少 47%。但 1.5 秒是 Inferact 自己的第一个版本，在它把读取与写出分开之前。所以这个数字显示的是进步，而不是对任何人的领先。博文没有给出芯片数量，也没有给出词元数、份额、价格或合同期限。

**另一个教训。** 对开放模型的厂商来说，第一天最重要。引擎公司最好的客户，也许就是在那一天需要多一双手的实验室。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [Prime Intellect](https://www.primeintellect.ai/blog/prime-inference)：与 Inferact 和 NVIDIA “密切合作开发”。它没有说自己付费 |
| 带数字的案例，只由 Inferact 讲述 | MiniMax |
| 联合新闻稿 | [腾讯](https://inferact.ai/news/tencent-partnership)：Inferact 在生产中运行其模型 Hy4 |
| 在其网站上具名引用 | MiniMax、Prime Intellect、月之暗面、阿里巴巴的 Qwen 团队、Applied Compute、AMD |

我们没有找到任何公开说自己付费给 Inferact 的人。免费引擎的用户不是客户。

## 定价

它自己的价目表大多照搬厂商的价格。在市场平台 OpenRouter 上，同一家公司要的是别的价格，有高有低。DeepSeek V4.1 Flash 1214 的快速版每百万输出词元 3.65 美元。这是它自己价目表上标准版的十倍，也是 72 个报价中最高的。Kimi K3 则比其价目表便宜。

## 收入

我们**没有找到数字**，连新闻报道里也没有。能统计的是市场平台：

![图 7. 新模型来得快，去得也快。](../../../docs/assets/charts/inferact-market.svg)

**图 7. 新模型来得快，去得也快。** 来源：[OpenRouter](https://openrouter.ai/provider/inferact-vllm)，2026 年 12 月，计数为等级 A；`data/calc/flash1214_daily.csv`。

2026 年 12 月 14 日，DeepSeek 发布了一个新模型。在我们考察的八家卖家中，六家（包括厂商和 Inferact）次日就已出售，再过一天八家全部出售。在 Inferact 最好的一天，即 17 日，Together 和 Morph 卖得更多。两天后，它的用量少了 88%，到 26 日几乎全部消失。原因不明。12 月 30 日，它在那里只出售一个快速版，价格是所有人中最高的。把所有模型合起来，它从每天 2.8 万亿词元降到 0.05 万亿。

## 算力

Inferact 租用 GPU，为客户运行 AMD 芯片，并使用 Google 的 TPU。2026 年 11 月，它宣称每天服务[超过 7 万亿词元](https://inferact.ai/news/7-trillion-tokens-a-day)（等级 D），使用“几千块 GPU”。按它报告的最好速度，即每块 GB300 每分钟 140 万词元，约 3,500 块芯片就够了（由我们计算）。我们没有找到从外部核对这一宣称的办法。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Inferact |
|---|---|---|
| 免费的引擎 | 没有价格，没有合同，代码可读 | 由别人来运行 |
| Red Hat | 每小时几美分的支持；背后有一家大公司 | 领导引擎的许多人 |
| [RadixArk](radixark.md) | 引擎 SGLang，以及训练 | vLLM，以及公开的价格 |
| [Baseten](baseten.md)、[Fireworks](fireworks-ai.md) | 多年的托管经验 | 在一些模型发布前就做准备；也支持 TPU |

**生意里自带的冲突。** 许多使用 vLLM 的公司也出售词元。它们如今依赖的项目里，一个竞争者占有十一个负责人席位中的五个，以及五个决定席位中的三个。它的一则招聘启事以自己的方式说出了这一点：要求有在合作伙伴、客户和[“潜在竞争者经常重叠”](https://jobs.ashbyhq.com/inferact/3b56b255-cf92-48a1-970b-9aee61564231)的环境中工作的经验。

## 优势检验

![图 8. 在引擎周围强，在钱周围弱。](../../../docs/assets/charts/inferact-advantage.svg)

**图 8. 在引擎周围强，在钱周围弱。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 在一个市场平台的一个模型上，71 个报价中最快也最贵。免费引擎的好成绩对每个对手都开放 |
| 流程锁定 | 2 | 标准接口后面的本地部署平台 |
| 对开源的影响力 | 4 | vLLM 五个决定席位中的三个，但不拥有这个名字 |
| 获取芯片的能力 | 2 | 租用；有三家芯片厂商相助 |
| 客户关系 | 2 | 两家实验室与它一起宣布由它运行其生产环境。仅有的数字是它自己的，没有人说自己付费 |
| 独有的负载数据 | 2 | 在真实流量上发现引擎的改进；不得用它训练 |
| 人才 | 4 | 写了 vLLM 第一个版本大部分的创始人，以及十一位负责人中的五位 |
| 中立性 | 4 | 使用 NVIDIA、AMD 和 Google 的芯片 |
| 融资能力 | 2 | 一轮 1.5 亿美元 |

**资金充足的对手能在 12 个月内照搬吗？** 服务可以。在项目中的地位不行。但地位本身不带来钱。

**结论：未经证实。** 公司只有一岁，而它的主要主张，即最了解引擎就能谋生，还没有外部证据。

## 看多与看空

**看多。** 每家发布开放模型的实验室，都需要它在第一天就能在任何芯片上运行良好。很少有人能比编写引擎的人更快做到。它的用户就是销售渠道。

**看空。** 让服务更快的东西都白送了。剩下的是机柜、合同和支持，而更有钱的公司也在做这些。市场平台已经显示用量离开得有多快。

**能一锤定音的事实：** 有客户公开说出 Inferact 的名字、用量和价格。到目前为止我们没有找到。

半导体行业最接近的类比是 SiFive，由免费指令集 RISC-V 的发明者创立。标准归一个基金会所有，公司出售建立在其上的设计。这个类比在复制上不成立：芯片设计随每块芯片收费，而引擎可以零成本复制。

## 相关页面

- [3.1 vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) 与 [3.19.1 飞行途中换引擎：vLLM](../../part-3-frameworks/case-studies/01-vllm-history.md)
- [3.14 一个框架，多种芯片](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md), with the plug-in for TPU
- [4.3.8 RadixArk（SGLang）](radixark.md), the same question for SGLang
- [3.19.3 守着大门，屋里已空：Hugging Face 的 TGI](../../part-3-frameworks/case-studies/03-tgi-maintenance.md), an engine whose owner found no business in it

## 来源（保留原文）

- [D] Inferact (2026-01-22). Launch. <https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference>
- [B] Inferact, master contract (2026-11-03), documentation and prices, opened 2026-12-30. <https://inferact.ai/msa>
- [C] Simon Mo (2026-11-18). <https://inferact.ai/news/building-autonomous-inference-system>
- [C] Andreessen Horowitz (January 2026). <https://a16z.com/announcement/investing-in-inferact/>
- [A] vLLM, governance files and git history, 2026-12-30. <https://docs.vllm.ai/en/latest/governance/committers/>
- [A] OpenRouter, provider page, opened 2026-12-30. <https://openrouter.ai/provider/inferact-vllm>
- [B] .txt, reliability of providers, 23 to 29 December 2026. <https://providers.dottxt.ai/providers/inferact-vllm.json>
- [C] Moonshot AI, Kimi Vendor Verifier, opened 2026-12-30. <https://github.com/MoonshotAI/Kimi-Vendor-Verifier>
- [E] 36Kr (2026-01-23), relaying Bloomberg. <https://eu.36kr.com/en/p/3651294559003015>
