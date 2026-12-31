# 4.3.5 fal

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/fal.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/fal.md sha256:2cd175e4fcc7fa32 -->

**类型：** 公司深度解析 4.3.5 · **核对日期：** 2026-12-31 · **类别：** 媒体推理 · **来源：** 公司博文和价格、对创始人的四次访谈（大多在投资者的频道上）、各厂商的价格页、两项外部测试、关于资金的新闻报道 · **阅读时间：** 15 分钟

## 概况

| | |
|---|---|
| 作用 | 运行别人的图片、视频和声音模型，按产出计费 |
| 成立 | 2021 年，旧金山 |
| 最近一轮融资 | F 轮，13 亿美元，估值 160 亿美元，[2026 年 11 月](https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/)（新闻报道，等级 E）。[fal 自己的博文](https://fal.ai/blog/series-e-f)没有给出金额；同一篇报道引用该公司说两轮合计 16.5 亿美元 |
| 收入 | 年化收入（一个月乘以十二）超过 8 亿美元，在 2026 年某时越过，由一位未具名人士告诉媒体（等级 E） |
| 芯片 | 租用。自 2026 年秋天起，fal 也购买一些 |
| 结论 | **暂时的优势。** 每个新模型立即上架，都在一个接口后面。对闭源模型，它是一家按厂商价格或更高价格出售的商店 |

（利益冲突说明：Anthropic 是本页作者的开发者。Bessemer、Sequoia 和 NVIDIA [对两家都有投资](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，[Salesforce Ventures、Sound Ventures](https://www.anthropic.com/news/anthropic-series-c)、[T. Rowe Price](https://www.anthropic.com/news/series-h) 以及 Google（通过一个[面向初创公司的基金](https://blog.fal.ai/series-c/)）也是如此。fal 还通过一款路由软件转售 Claude。）

## 创立故事

Burkay Gur 曾在 Coinbase 从事机器学习，Gorkem Yurtseven 曾是 Amazon 的开发者。2021 年，他们为数据团队制作工具。公司名代表“特征与标签”（features and labels），即训练样本的两半。

2023 年，fal 还在租来的机器上运行 Python 函数。创始人发现，一位又一位客户都用它做同一件事：Stable Diffusion，各自用自己的慢速版本。于是 fal 为所有人运行一个快速的副本。

有几个月，它同时出售两种产品。一位投资者[问](https://review.firstround.com/podcast/the-pivot-that-paid-off-how-fal-found-explosive-growth-in-generative-media-gorkem-yurtseven-co-founder-and-ceo/)哪个会先达到 100 万美元，哪个会先达到 1,000 万美元。他们猜数据工具先到一百万，图片先到一千万。结果两个都是图片先到。2024 年 4 月，第一个产品终止。

他们还拒绝了文字。Yurtseven 后来说，[“托管语言模型不是一门好生意”](https://www.latent.space/p/fal)，因为在那里的对手会是 OpenAI 和 Anthropic。

## 时间线

![图 1. 五年，三门生意。](../../../docs/assets/svg/fal-timeline.svg)

**图 1. 五年，三门生意。** 来源：`data/milestones.csv` 和 `data/funding.csv`，2021 至 2026 年。

## 客户买的是什么

![图 2. 引擎慢，花的是 fal 的钱，不是客户的。](../../../docs/assets/svg/fal-doors.svg)

**图 2. 引擎慢，花的是 fal 的钱，不是客户的。** 来源：fal.ai，2026 年 12 月。

有些模型根本不由 fal 运行。它的文档称之为“合作伙伴 API”，并说由合作伙伴托管。按我们对其[目录](https://fal.ai/api/models)的统计，313 个在售视频条目中有 249 个属于这一类，558 个图片条目中有 200 个（2026 年 12 月 31 日）。收入中有多少来自它们，是本页最大的缺口。

## 软件栈

![图 3. fal 说明了使用哪些部件，引擎则不公开。](../../../docs/assets/svg/fal-stack.svg)

**图 3. fal 说明了使用哪些部件，引擎则不公开。** 来源：fal 的博文和访谈，2025 和 2026 年。

## 技术路线

| 技术 | 自称做什么 | 它自报的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.13 剪枝、稀疏与蒸馏](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | 把开放模型进一步训练，直到只需很少的步骤 | H3 Max：5 秒的视频[不到 3 秒](https://blog.fal.ai/introducing-h3-max-by-fal/)完成，为已在运行的机器上的时间，不含排队 | D |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 以 4 位提供一个图片模型 | Ideogram V4：2.75 秒降到 0.44 秒。[同时有四项改动](https://blog.fal.ai/serving-sub-second-ideogram-v4-without-quality-loss/)，缺少芯片 | D |
| [2.10 并行与机柜级服务](../../part-2-techniques/cards/2.10-parallelism-rack-scale.md) | 在芯片交换数据的同时计算 | 交换缩短四分之一，[整个步骤缩短 3%](https://blog.fal.ai/ulysses-unbound-experiments-in-communication-computation-overlap/) | C |

最后一行是诚实的工程。一个部分减少四分之一，整体只减少 3%。关于 Ideogram 的博文还说明了什么失败了：普通的 4 位数字使颜色发白，模型不得不重新训练。

## 公司背后的洞见

![图 4. 图片和视频是逐件购买的，因为每一件都很重。](../../../docs/assets/charts/fal-work.svg)

**图 4. 图片和视频是逐件购买的，因为每一件都很重。** 来源：[Gorkem Yurtseven](https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed)，2025 年 12 月，数量级。

**图片和视频模型不长久。** 2025 年年中，fal 统计到，前五名中的模型有一半在约 30 天后就不见了。围绕一个模型建立服务的人，每隔几周就得重建一次。所以 fal 出售的就是变化本身：新模型往往在发布当天就上架，接口不变。

公司知道局限所在。工程负责人说，其引擎的领先只能维持[“三个月，最多领先六个月”](https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed)。

自 2026 年 8 月起，fal 更进一步。它训练其他厂商的模型，并出售自己的版本。2027 年 1 月，它将停用阿里巴巴 Wan 的 42 个在售条目，其中 31 个把客户引向 H3 Max。

## 对开源的贡献

fal 免费提供快速权重加载工具 [FlashPack](https://github.com/fal-ai/flashpack) 和自己的客户端程序。它早先的开放模型，如 AuraFlow，已不再有人照料。它关于内核的博文很有教益。引擎本身是闭源的。

## 独立的性能证据

我们找到的最好的中立测试出自 Artificial Analysis，有[视频](https://artificialanalysis.ai/video/models)和[图片](https://artificialanalysis.ai/image/models)两类。它们为 fal 出售的十二个模型计时（2026 年 12 月 31 日，我们的统计见 `data/calc/media_seller_ranks.csv`，等级 B）。fal 自己的[目录](https://fal.ai/api/models?keywords=minimax%20h3)显示每个模型由谁运行。我们把“serverless”理解为 fal，把“proxy”理解为合作伙伴：

| 模型 | fal 的速度在各卖家中的名次 | 由谁运行 |
|---|---|---|
| 视频：Wan 2.2 | 4 家中第 1 | 不在目录中，大概是 fal |
| 图片：FLUX.1 schnell | 6 家中第 3 | fal |
| 图片：FLUX.2 dev、klein 9B、klein 4B | 6 家中第 5，8 家中第 5，10 家中第 6 | fal |
| 图片：Qwen Image、Z-Image Turbo | 5 家中最后，4 家中最后 | fal |
| 视频：Vidu Q3 Pro 和 Turbo | 4 家中第 3，2 家中最后 | 合作方 |
| 视频：LTX-2.3 Fast 和 Pro | 两者都是 5 家中第 4 | 合作方 |
| 视频：MiniMax H3 | 7 家中最后 | 合作方 |

**在由它自己运行的开放模型上，fal 七次中有一次第一，五次在后半段。** 测试一次只发一个请求，对许多用户同时使用的情形没有说明。fal 自己的 H3 版本，即 H3 Max，没有在那里测量过。

![图 5. 在 fal 购买的 H3，是九个在售版本中最慢的。](../../../docs/assets/charts/fal-clip.svg)

**图 5. 在 fal 购买的 H3，是九个在售版本中最慢的。** 两家小得多的公司排在最前。来源：Artificial Analysis，2026 年 12 月 30 日，等级 B；Runware 的示例运行和 fal 自己的数字，等级 D。如果某个在售版本经过提速，或测试中某项设置缺失或不起作用，该网站会标注“modified”（经过修改）。

**H3 Max 的质量。** fal 在 2026 年 8 月写道，它在两项外部投票中排第一。在该网站 12 月较新的榜单上，它排第 13，在误差之内与原版持平（等级 B）。

把工作分派给几家卖家的路由软件 Lumenfall [刊出了](https://lumenfall.ai/models/black-forest-labs/flux.1-schnell/providers)其客户在 30 天里看到的情况。对一个简单的图片模型，fal 用 3.7 秒，Replicate 3.8 秒，Runware 4.5 秒。发给 fal 的 1,031 个请求全部成功（等级 C，不是受控测试）。

**可靠性。** fal 在 2026 年发布了 18 条故障通知，9 月之后只有一条。最长的中断超过四小时，在 4 月 8 日。同一页面显示其主要服务在那个月为 100%（`data/calc/status_pages.csv`）。

## 客户案例

**Facetune。** 这款照片应用把近 70 项功能从自己的机器搬到 fal。搬家用了四周的准备工作。

![图 6. 有用的提升，但缺少条件。](../../../docs/assets/charts/fal-facetune.svg)

**图 6. 有用的提升，但缺少条件。** 来源：[fal](https://fal.ai/case-studies/facetune)，2026 年 12 月 30 日读取，等级 D。

**核对算术。** 四项时间相加，之前 6.47 秒，之后 4.67 秒，即少 28%。页面印出 9%、10%、28% 和 39%，作为节省的时间是对的。缺少的是双方的芯片、负载、价格，以及另外 66 项功能。单是换用更新的芯片就可能解释这个提升。

**销售页面很少说的两个细节。** 刚搬完时，有些功能变慢了。而且 Facetune 的所有者 Lightricks 在 fal 上出售自己的视频模型 LTX。所以这位客户也是供应商。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [Prism](https://news.ycombinator.com/item?id=47338789)，一家小型视频公司。我们没有找到大公司 |
| 列在客户法律文件所附的供应商名单中 | 在[一份索引](https://thirdpartyindex.com/vendors/fal)中有 22 家公司，2026 年 12 月 31 日，其中有 Adobe、Canva、ElevenLabs、Figma 和 Genspark |
| 有数字的联合案例 | Facetune、Dream Labs、Kotoba、Layer |
| 由 fal 引用 | Quora、Perplexity（其首席执行官投资了 fal）等 |

一处引语说明了为什么这个次序很重要。2025 年，fal 刊出，Quora 的 Poe 上 [40% 的官方图片和视频机器人](https://blog.fal.ai/fal-raises-49m-series-b-to-power-the-future-of-ai-video/)由它运行，署名是 Quora 的首席执行官。如今的[案例页面](https://fal.ai/case-studies/quora)是同一句话，数字变成 50%，名字换了一个。

## 定价

![图 7. 对闭源模型，便利要么多花钱，要么不花钱。](../../../docs/assets/charts/fal-ratio.svg)

**图 7. 对闭源模型，便利要么多花钱，要么不花钱。** 来源：标价，2026 年 12 月 30 日，`data/calc/fal_price_ratio.csv`。按标价，在我们比较的 20 个闭源模型中，fal 没有一个更便宜。fal 或厂商的短期优惠可能使情况改变几周。大客户付多少钱没有公开。

**奇怪的货架。** H3 的厂商 MiniMax 在[自己的价格页](https://platform.minimax.io/docs/guides/pricing-paygo)上出售四家外部公司制作的自家模型的版本。768 线的视频，fal 的 H3 Max 在那里每秒 8 美分，其 Turbo 版 4 美分，MachGen 的版本 4 美分，Nunchux 的 3 美分。厂商成了自家模型更快版本的商店。

## 收入

| 数字 | 类型 | 时期 | 谁说的 | 等级 |
|---|---|---|---|---|
| 约 200 万美元 | 年化收入 | 2024 年 8 月 | Yurtseven，一年后 | D |
| 超过 1 亿美元 | 年化收入 | 2025 年 10 月 | Yurtseven | D |
| 2 亿美元 | 年化收入 | 2025 年 10 月 | Bloomberg，经转述 | E |
| 超过 8 亿美元 | 年化收入 | 2026 年早些时候；11 月 3 日报道 | 未具名人士告诉 Bloomberg，经转述 | E |

对转售的模型，整个价格都可能计为收入，而其中大部分要转给厂商。没有人说明 fal 如何记账。利润率没有披露。

![图 8. 2026 年 4 月至 11 月间，估值翻倍。](../../../docs/assets/charts/fal-rounds.svg)

**图 8. 2026 年 4 月至 11 月间，估值翻倍。** 来源：`data/funding.csv`，2022 至 2026 年；前三个数值是估计，等级 E。

## 算力

fal 是租用的。[通过一份索引读到的](https://thirdpartyindex.com/vendors/fal)能接触客户数据的供应商清单，列出了 Amazon、Google Cloud、Crusoe 和 Lambda。2025 年底，它与[约 35 个数据中心](https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed)合作。2026 年夏天，因为缺少机器，它不得不限制客户（其首席执行官，由新闻转述，等级 E）。11 月，The Information 报道（[此处转述](https://www.itiger.com/news/1154829327)），fal 已开始购买 NVIDIA 芯片，并打算用债务付款。数量不清楚。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 fal |
|---|---|---|
| Runware、Nunchux、MachGen | 在开放模型上更便宜或更快 | 多出几百个模型 |
| Replicate，现属 Cloudflare | 周围有一整个云 | 内核工程师的帮助 |
| 厂商自己 | 价格更低或相同 | 一份合同涵盖全部 |
| Lumenfall 等路由软件 | 自行切换卖家 | 链条中少一家卖家 |

**一个对手离开。** Together AI 已宣布将在 2027 年 1 月 4 日终止全部图片和视频模型。2026 年 12 月 31 日，它的店里已经一个也没有了。

出售视频和图片的各家商店的并排比较，见[单独的一页](../comparisons/05-media-inference.md)。

**这一行的风险。** 2025 年 9 月，三家电影公司[起诉了](https://storage.courtlistener.com/recap/gov.uscourts.cacd.987146/gov.uscourts.cacd.987146.60.0.pdf) MiniMax 视频工具海螺（Hailuo）背后的公司。据辩方 2026 年 6 月的文件，针对其中两家的案件仍未了结。案件早于 H3，而 fal 的 H3 Max 是在 H3 上制作的。我们没有找到点名 fal 的诉讼。2026 年 12 月，研究人员发现了[用来攻击的文件](https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/)，针对的是媒体托管商加载用户附加组件的方式。他们认为目标是 fal。没有入侵的报告。

## 优势检验

![图 9. 分数不错，没有满分。](../../../docs/assets/charts/fal-advantage.svg)

**图 9. 分数不错，没有满分。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 在一个开放模型上第一，在它运行的七个中有五个在后半段；闭源模型上是六家卖家中最贵的；H3 Max 没有测量 |
| 流程锁定 | 2 | 范围广，容易替换 |
| 对开源的影响力 | 2 | 一个有用的工具 |
| 获取芯片的能力 | 3 | 房东很多，开始有自己的芯片 |
| 客户关系 | 3 | 有带数字的案例，独立的声音很少 |
| 独有的工作负载数据 | 1 | 知道什么卖得好。我们没有找到它从请求中学习的迹象；其[条款](https://fal.ai/legal/terms-of-service)允许使用匿名或汇总的数据 |
| 人才 | 3 | 小而强的内核团队 |
| 中立性 | 3 | 几乎谁的都卖，只用 NVIDIA |
| 融资能力 | 3 | 2026 年融资 16.5 亿美元 |

**资金充足的对手能在 12 个月内照搬吗？** 接口和模型清单可以。改变开发者先看 fal 的习惯则需要更久。

**结论：暂时的。** 关于技术上的领先，工程负责人自己就是这么说的：三到六个月。模型的范围和开发者的习惯可能维持得更久。

## 看多与看空

**看多。** 视频需要的工作是图片的一百倍，需求增长比芯片快。fal 的清单是最广的之一，而它自己的版本连厂商都在转售。

**看空。** 厂商开设自己的商店。在开放模型上，小对手几周内就以更低的价格出售。而且下一个伟大的模型可能根本不开放，那就没有什么可调优的了。

**能一锤定音的事实：** 收入中有多少来自 fal 自己运行的模型。

半导体行业最接近的类比是目录分销商，它备有每家厂商的元件，当天发货。工程师为此多付一点钱。这个类比在 fal 改动元件的地方不成立：没有哪家分销商会制作供应商芯片的更快版本，然后在供应商自己的价目表上看到它。

## 相关页面

- [2.14 多模态与媒体生成](../../part-2-techniques/cards/2.14-multimodal-media.md) 与 [3.13 媒体与多模态框架](../../part-3-frameworks/layers/3.13-media-frameworks.md)
- [4.3.4 Modal](modal.md), [4.3.3 Together AI](together-ai.md)

## 来源（保留原文）

- [D] fal (2026-11-03). Series E and F. <https://fal.ai/blog/series-e-f>
- [E] SiliconANGLE (2026-11-03). <https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/>
- [C] Founders and head of engineering, podcast of Sequoia, an investor (December 2025). <https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed>
- [C] Gorkem Yurtseven, podcast of First Round, an investor (2025-10-22). <https://review.firstround.com/podcast/the-pivot-that-paid-off-how-fal-found-explosive-growth-in-generative-media-gorkem-yurtseven-co-founder-and-ceo/>
- [C] fal (2026-09-17). H3 Max, built with fal. <https://blog.fal.ai/h3-max-built-with-fal-inference-and-training/>
- [D] fal, case Facetune, read 2026-12-30. <https://fal.ai/case-studies/facetune>
- [B] Price pages of fal and of the makers, 2026-12-30: `data/media_prices.csv`, one link for each row
- [B] Artificial Analysis, December 2026. <https://artificialanalysis.ai/video/models>
- [C] Lumenfall, read 2026-12-29. <https://lumenfall.ai/models/black-forest-labs/flux.1-schnell/providers>
