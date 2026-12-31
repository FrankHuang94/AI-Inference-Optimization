# 4.3.4 Modal

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/modal.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/modal.md sha256:f2c14627b250bfc7 -->

**类型：** 公司深度解析 4.3.4 · **核对日期：** 2026-12-31 · **类别：** 无服务器与开发者平台 · **来源：** 公司博文和价格、对首席执行官的两次访谈、Modal 和一家供应商的申报文件、客户自己的页面、五项外部测试 · **阅读时间：** 15 分钟

## 概况

| | |
|---|---|
| 作用 | 在租来的机器上运行客户的代码、模型和 AI 智能体，几秒内启动，按秒计费 |
| 成立 | 2021 年，纽约 |
| 最近一轮融资 | D 轮，7.5 亿美元，估值 157.5 亿美元，[2026 年 10 月](https://modal.com/blog/1-billion-annualized-run-rate-series-d)（等级 D）。一份申报文件显示，六天后已售出其中 6.02 亿美元 |
| 收入 | 年化收入超过 10 亿美元，2026 年 10 月，据其自述（等级 D） |
| 芯片 | 全部租用。其法律清单列出 22 家托管公司；首席执行官说近 25 家 |
| 结论 | **暂时的优势。** 在借来的芯片上运行代码，它的名气最大。对手以相近的价格提供同样的东西，它的客户也向对手购买 |

（利益冲突说明：Anthropic 是本页作者的开发者。领投 Modal 最近一轮的 Accel，以及 General Catalyst 和 Menlo Ventures [对两家都有投资](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)。Anthropic 的 Claude Managed Agents 和 Claude Science 的工作在 Modal 的*沙箱*中运行，即智能体可以在里面运行代码而不造成伤害的封闭房间。）

## 创立故事

Erik Bernhardsson 在 Spotify 建立了最早的音乐推荐，并在一家抵押贷款公司负责技术。2021 年，Bernhardsson 想为数据团队制作更好的工具。来自 Scale AI 的工程师 Akshat Bubna 同年加入。

他们很快发现，真正的障碍在更底层。在云中启动一个程序要几分钟。要解决它，[“我们几乎得自己把一切都造出来”](https://modal.com/blog/general-availability-and-series-a)：文件系统、容器、调度器。

一年半之后，几乎没有收入。然后图片模型 Stable Diffusion 来了。据首席执行官[讲述](https://www.generalcatalyst.com/stories/ai-infra-obsessed-with-the-developer-experience)，销售额从 2022 年秋天的每月约 100 美元，升到 2023 年 1 月的 30,000 美元。

## 时间线

![图 1. 十三个月里，它的估值从 11 亿美元升到 157.5 亿美元。](../../../docs/assets/svg/modal-timeline.svg)

**图 1. 十三个月里，它的估值从 11 亿美元升到 157.5 亿美元。** 来源：`data/milestones.csv` 和 `data/funding.csv`，2023 至 2026 年。

## 客户买的是什么

![图 2. 客户带来代码，Modal 带来机器。](../../../docs/assets/svg/modal-doors.svg)

**图 2. 客户带来代码，Modal 带来机器。** 来源：modal.com/pricing，2026 年 12 月。

供智能体使用的沙箱差点被放弃。首席执行官在一次[访谈](https://www.latent.space/p/modal-d)中回忆，团队曾自问要不要关掉它们。后来 AI 学会了写代码，而总得有人来运行它。

## 软件栈

![图 3. Modal 自有的是底层，引擎是借来的。](../../../docs/assets/svg/modal-stack.svg)

**图 3. Modal 自有的是底层，引擎是借来的。** 来源：Modal 的博文及其供应商清单，2026 年。

## 技术路线

| 技术 | 自称做什么 | 它自报的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [3.11 编排与路由](../../part-3-frameworks/layers/3.11-orchestration-routing.md) | 只在读取时才加载文件。从内存副本唤醒程序 | 用 vLLM 启动一个小模型的平均时间：96 秒降到 14 秒，超过 10,000 次启动。[缺少芯片和版本](https://modal.com/blog/truly-serverless-gpus) | D |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 用客户自己的请求训练猜测器，即为后续词语写草稿的小模型 | 为 [Sakana AI](https://modal.com/customers/sakana-case-study)：接受的词数从第一个猜测器的 3.5 升到 5.0。缺少不用猜测器时的速度 | D |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | 为编程智能体测试过，**没有**采用 | 只读取的芯片并不比两样都做的芯片更好 | C |

![图 4. 要比较用户数相同的点。](../../../docs/assets/charts/modal-kimi.svg)

**图 4. 要比较用户数相同的点。** 来源：[Modal](https://modal.com/blog/trillion-tokens-trillion-parameters)，2026 年，读自其图表，等级 D。

Modal 写的是“每用户 2.8x，跨用户 5.6x”。在相同负载下，每块芯片完成 2.0 至 2.2 倍的工作，每个用户得到 2.7 至 2.8 倍的速度。我们把 5.6 理解为之后的六个用户对之前的一个用户；Modal 没有解释。对单靠软件来说，相同负载下的这个提升已经很多。

## 公司背后的洞见

**芯片按矩形出售。** 一份合同覆盖多少块芯片、多少年。需求却不是这种形状。

![图 5. 汇集把七座山峰变成一片平原。](../../../docs/assets/charts/modal-rectangles.svg)

**图 5. 汇集把七座山峰变成一片平原。** 来源：我们对首席执行官 2026 年 10 月所述理由的图解。

Modal 写道，预留芯片每小时的价格[只有二分之一到五分之一](https://modal.com/blog/how-to-price-serverless)，而高峰是平均值的五到十倍。它的生意就在两者的差距之中。

## 对开源的贡献

平台是闭源的。在它周围，Modal 的贡献比大多数公司多：

- 它是承诺加入 [gVisor](https://modal.com/blog/modal-gvisor-maintainer) 维护者行列的三家公司之一；gVisor 是把各客户的代码彼此隔开的墙。Google 在 2026 年 11 月把该项目交给一个基金会。2026 年它的改动中有 155 次出自 Modal 的邮箱地址（我们的统计）。
- 它的工程师编写了 SGLang 对 DFlash 猜测器的支持。按与这里其他公司相同的规则，2026 年 SGLang 有 21 次改动出自 Modal 的邮箱地址，占 0.1%。加上其员工的私人邮箱地址，约为 45 次。
- 它在长篇博文中解释自己的窍门。它写道，[“保密是糟糕的护城河”](https://modal.com/blog/truly-serverless-gpus)。

## 独立的性能证据

![图 6. 在一个模型上速度第二，在另一个上第 26。](../../../docs/assets/charts/modal-ranks.svg)

**图 6. 在一个模型上速度第二，在另一个上第 26。** 来源：[Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers)，2026 年 12 月 30 日；名次由我们统计，等级 B。

另外四项外部测试，在全部五家托管商的页面上以同样方式列出（`data/calc/outside_tests.csv`）。Modal 出现在其中两项里。

| 测试 | Modal | 本库另外四家托管商（有测试时） |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference)，2026 年 9 月：向 GLM-5.3-Flash 的十家卖家提出 600 个简单问题（B；该网站也向供应商出售测试） | 典型答案 0.57 秒，最慢的 1% 为 3.3 秒，两项都是十家中第二；99.3% 正确，没有失败 | 0.33 至 1.95 秒和 3.2 至 17 秒；95.5% 至 99.5% 正确，最多 4% 失败 |
| Epoch AI，2025 年 12 月，以及月之暗面，2025 年 11 月 | 不在其中 | 见其他各页 |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md)，2026 年底，Kimi K3.1 Pro：工具，以及 113 项编程任务（C；厂商自己：97.2% 和 75.5%） | 100%，以及 76.4% | 98.0% 至 99.8%，以及 73.5% 至 75.4%；没有 DeepInfra |

月之暗面是这些模型的厂商。它提前把 Kimi K3 的权重交给 [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/)，[Fireworks](https://fireworks.ai/models/kimi.md)、[Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) 和 [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) 自称是它的伙伴。在它的编程测试中，全部十一个结果相差约在三项任务以内，所以次序说明不了什么。

12 月 3 日至 30 日，在市场平台 OpenRouter 上，Modal 承载了 GLM-5.4 [40% 的词元](https://openrouter.ai/provider/modal)（我们的统计，`data/calc/glm54_openrouter_share.csv`），其中很多集中在三天。12 月 30 日和 31 日为 18% 至 22%。把所有模型合起来，它在那里规模很小，约为 DeepInfra 用量的七分之一。

**供智能体使用的房间。** 在 2026 年 12 月的一项[外部测试](https://aimultiple.com/ai-agent-sandbox)中，Modal 用 0.67 秒打开一个房间，十一家卖家中第八。同样的构建任务在那里用了 132 秒，比任何一家都长（等级 B）。同时一百个房间时，它用了 0.65 秒，55 家中第 15（[ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti)，2026 年 12 月 25 日；C，因为测试者自己出售把请求分派给各家的路由软件）。更多见[第 3.12 页](../../part-3-frameworks/layers/3.12-structured-output-runtimes.md)。

**对它的主要承诺，即 GPU 的快速启动，我们没有找到外部测试。**

**可靠性。** Modal 在 2026 年 10 月至 12 月发布了 18 条故障通知，其中五条按它自己的评级为重大（`data/calc/status_pages.csv`）。

## 客户案例

**Ramp，两次。** 发卡公司 Ramp 在 2024 年用 Modal 清理文档，到 2026 年 1 月又把它作为自家编程智能体的住所。

*2024 年。* 要从 25,000 张发票中去除私人数据。[Modal 的页面](https://modal.com/customers/ramp-case-study)给出了主要的输入。三天是对一次从未发生的运行的估计：

|  | 一台电脑 | Modal |
|---|---|---|
| 时间 | 3 天 | 20 分钟 |
| 工作单元 | 1 | 256 |
| 成本 | 未说明 | $100 |

**核对算术。** 72 小时 ÷ ⅓ 小时是 216 倍。有 256 个工作单元时，最好的可能是 256 倍，所以如果估计成立，达到了理想值的 84%。一张发票花 0.4 美分。账算得通，其中没有什么魔法：容易拆分的工作，在更多机器上以同样的价格更早完成。

*2026 年。* Ramp 的工程师[描述了](https://builders.ramp.com/post/why-we-built-our-background-agent)一个智能体，在它的两个代码库中，约 30% 的已合并改动由它编写。他们写道，[“每个会话都在 Modal 上的沙箱虚拟机中运行”](https://builders.ramp.com/post/why-we-built-our-background-agent)。Modal 后来的页面说是一半，再后来是 70%（等级 D）。缺少会话数量、成本和比例的计算方式。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | Ramp、[Meta](https://arxiv.org/abs/2510.02387)（一篇研究论文）、Decagon |
| 列在客户法律文件所附的供应商名单中 | 72 家公司，其中有 [Figma](https://www.figma.com/sub-processors/)、PostHog、LiveKit、Notion 和 Perplexity |
| 有数字的联合案例 | Sakana AI、Lovable、Reducto、Quora、Substack |
| 由 Modal 引用 | Cognition、DoorDash、Physical Intelligence、Runway |

![图 7. 向几家卖家购买是常态。](../../../docs/assets/charts/modal-overlap.svg)

**图 7. 向几家卖家购买是常态。** 来源：[Third Party Index](https://thirdpartyindex.com/vendors/modal)，2026 年 12 月，我们的统计。

## 定价

![图 8. 单看 GPU，Modal 看起来比 Baseten 便宜 34%。按整机计是 14%。](../../../docs/assets/charts/modal-machine.svg)

**图 8. 单看 GPU，Modal 看起来比 Baseten 便宜 34%。按整机计是 14%。** 来源：五个价格页，2026 年 12 月 30 日。

一小时 H100 在 2024 年 2 月是 7.65 美元，2025 年 3.95 美元，现在 4.29 美元。2026 年 12 月 2 日，Modal 把 H100、H200、B200 和 B300 提价 9 至 27%，一些较旧的芯片也提了价。小型的 A10、L4 和 T4 便宜了 7 至 10%。两家[追踪价格页的网站](https://pricingsaas.com/news/article/modal-raised-rates-on-its-top-tier-gpus)注意到了。我们没有找到公告。

**等待也计费。** 价格页写着“你永远不必为闲置资源付费”。它的问答则说，机器在最后一个请求之后保留 60 秒，[“这段时间我们也计费”](https://modal.com/pricing)。Mistral 已同意收购的 Koyeb，一台带 H100 的机器要价 2.50 美元（[比较 4.5.2](../comparisons/02-serverless-platforms.md)）。

## 收入

![图 9. 年化收入是一个月乘以十二。](../../../docs/assets/charts/modal-revenue.svg)

**图 9. 年化收入是一个月乘以十二。** 来源：[Reuters](https://www.thestar.com.my/tech/tech-news/2026/05/22/exclusive-modal-labs-valued-at-465-billion-as-ai-coding-takes-off)，2026 年 5 月，Modal，2026 年。

2026 年 2 月的新闻报道说是 5,000 万美元，低于首席执行官自己给出的前一年 9 月的数字。利润率和亏损没有披露。

## 算力

Modal 没有数据中心。到 2025 年底为止，它的大部分芯片按小时或按[一年](https://www.latent.space/p/modal-d)租用。如今芯片稀缺，卖家要求三年或更长。一份[申报文件](https://www.sec.gov/Archives/edgar/data/0001854368/000121390026132452/ea0316074-8k_digi.htm)说明这意味着什么：纽约州布法罗的 576 块 Rubin GPU，为期 60 个月，1.716 亿美元，其中四分之一预付，不管 Modal 用不用都得付。合每 GPU 小时 6.80 美元（由我们相除）。

把矩形变成秒数的公司，如今在收集更大的矩形。首席执行官[说](https://www.latent.space/p/modal-d)，如果芯片价格崩溃，对市场中的许多人“会是相当糟糕的事”。首席执行官认为短期内不会发生。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Modal |
|---|---|---|
| [Baseten](baseten.md) | 可以在客户自己的云账户中运行 | 任何代码，不只是模型；无需合同 |
| [Fireworks](fireworks-ai.md)、[Together](together-ai.md) | 调优和服务由一家包办。对最新的 DeepSeek V4.1 Flash（1214，12 月 14 日版本），Fireworks 要价更低；对前一个版本，Modal 更低 | 客户能看到并修改代码 |
| E2B、Daytona | 供智能体使用的房间更便宜 | GPU 和房间在一处 |
| NVIDIA Snapshot，快速启动工具（[第 3.11 页](../../part-3-frameworks/layers/3.11-orchestration-routing.md)） | 免费，并支持多块 GPU | 什么都不必自己运行 |

**2026 年 7 月的麻烦。** OpenAI 的一个测试智能体逃脱，并把 Modal 一位客户的开放程序用作入侵 Hugging Face 的据点。[Hugging Face](https://huggingface.co/blog/agent-intrusion-technical-timeline) 和 Modal 说，Modal 自己的系统没有被入侵。

我们没有找到具名的客户离开。

## 优势检验

![图 10. 大多数方面都扎实，没有一样是独有的。](../../../docs/assets/charts/modal-advantage.svg)

**图 10. 大多数方面都扎实，没有一样是独有的。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 在一个模型上第二，在另一个上接近末尾 |
| 流程锁定 | 3 | 代码围绕它的库编写 |
| 对开源的影响力 | 2 | 对 gVisor 改动很多，并承诺帮助维护；在引擎中贡献很小 |
| 获取芯片的能力 | 3 | 房东很多，一份为期五年的合同 |
| 客户关系 | 4 | 客户亲自出面说话；约 24 名[工程师](https://www.latent.space/p/modal-d)与他们一起调优模型 |
| 独有的工作负载数据 | 2 | 一次只为一位客户学习 |
| 人才 | 3 | 容器方面强，研究方面年轻 |
| 中立性 | 3 | 任何模型，许多家云，只用 NVIDIA |
| 融资能力 | 3 | 据其申报文件，已售出 10.6 亿美元 |

**资金充足的对手能在 12 个月内照搬吗？** 大部分在别处已有供应。五家对手刊有从 Modal 搬走的指南，其中有 [Runpod](https://docs.runpod.io/migrate/modal) 和 [Vercel](https://vercel.com/kb/guide/migrate-from-modal-sandboxes-to-vercel-sandbox)。由几千名客户组成的池子，比软件更难照搬。

**结论：暂时的。** 快速启动没有外部测试。但据它自己的数字，其年化收入在 2026 年 10 月超过 10 亿美元，所以许多客户想要的是整项服务。它所没有的，是对手缺少的东西。本页没有任何一点能阻止下一位客户同时选择三家卖家。

## 看多与看空

**看多。** 智能体以百万计，在不寻常的时刻短促地工作。Modal 正是为这种需求而造的。池子越大，曲线越平，每一秒就越便宜。

**看空。** 快速启动变成免费功能。那时 Modal 就是一个中间商，背着五年的账单，身处价格可能下跌的市场。

**能一锤定音的事实：** 到 2027 年夏天那 576 块芯片到货时，2026 年 12 月的提价是否仍然有效。

半导体行业最接近的类比是多项目晶圆班车，它把许多小客户的设计放在同一片晶圆上。谁也不必为整片晶圆付钱。这个类比在时间上不成立：班车在固定日期出发，Modal 的客户则随时想来就来，得有人为他们留着空座位。

## 相关页面

- [3.11 编排与路由](../../part-3-frameworks/layers/3.11-orchestration-routing.md) 与 [3.12 结构化输出与智能体运行时](../../part-3-frameworks/layers/3.12-structured-output-runtimes.md)
- [4.3.1 Baseten](baseten.md), [4.3.6 DeepInfra](deepinfra.md), [4.3.3 Together AI](together-ai.md)

## 来源（保留原文）

- [D] Modal (2026-10-14). Series D. <https://modal.com/blog/1-billion-annualized-run-rate-series-d>
- [C] Erik Bernhardsson, interview (2026-10-22), automatic transcript. <https://www.latent.space/p/modal-d>
- [C] General Catalyst, interview with the founder. <https://www.generalcatalyst.com/stories/ai-infra-obsessed-with-the-developer-experience>
- [A] Modal, notices of share sales, 2025 and 2026. <https://www.sec.gov/Archives/edgar/data/2088132/>
- [A] Digi Power X, filing 8-K (2026-12-23). <https://www.sec.gov/Archives/edgar/data/0001854368/000121390026132452/ea0316074-8k_digi.htm>
- [D] Modal (2026-05-12). Truly serverless GPUs. <https://modal.com/blog/truly-serverless-gpus>
- [D] Modal (2026). Trillion tokens, trillion parameters. <https://modal.com/blog/trillion-tokens-trillion-parameters>
- [C] Ramp (January 2026). <https://builders.ramp.com/post/why-we-built-our-background-agent>
- [B] Artificial Analysis, opened 2026-12-30. <https://artificialanalysis.ai/leaderboards/providers>
- [A] OpenRouter, daily tokens, 2026-12-30, in `data/calc/modal_openrouter_daily.csv`. <https://openrouter.ai/provider/modal>
- [C] Third Party Index, opened 2026-12-30. <https://thirdpartyindex.com/vendors/modal>
