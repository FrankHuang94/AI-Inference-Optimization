# 4.6.1 推理云的估值为何如此之高

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/01-valuations.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/01-valuations.md sha256:c530858f6a16dc0b -->

**类型：** 商业案例 4.6.1 · **核对日期：** 2026-12-31 · **问题：** 2023 年还鲜为人知的公司，为什么到 2026 年底合计值 880 亿美元？要有什么成真才行？ · **阅读时间：** 9 分钟

## 要点

- **五家托管商一年里从 150 亿美元涨到 880 亿美元：** Baseten、Fireworks、fal、Modal 和 Together，按各自最近一轮融资的最高价格计算。
- **上涨大部分来自销售额。** 在过去一年，只有 Fireworks 的投资者为同样一美元的销售额付了更多钱。
- **投资者按软件公司给它们定价。** 在我们知道销售额的几轮中，他们为每年一美元的销售额付 15 美元，不算 Together 则为 18 美元。出租芯片的上市公司得到 5 至 8 美元。
- **这个价格需要大量增长。** 在我们知道销售额的几轮中，估值合计 710 亿美元；按我们的简单模型，这一价格要求五年内销售额达到当时的十二倍。按 880 亿美元的估值计，则要求每年 670 亿美元的销售额。
- **五家都没有公布利润率。** 外部估计 Together 为 45%，Fireworks 为 50%（等级 E）。Snowflake 和 Datadog 留下 66% 和 80%。

（利益冲突说明：Anthropic 是本页作者的开发者。这些托管商的几位投资者也投资了 Anthropic，其中有 Altimeter、Accel、Lightspeed、Sequoia、General Catalyst 和 NVIDIA。Anthropic 两种产品的用户可以在 Modal 的房间里运行自己的工作，并为此向 Modal 付费。[各公司页面](../deep-dives/baseten.md)逐一列出。）

## 事情经过

**2023 年，这种商品不值钱。** 8 月 11 日，一家卖家对一个大型开放模型的一百万词元要价 3.00 美元。十七天后，另一家要价 1.00 美元（[第 4.0 页](../4.00-history.md)）。任何人都可以租芯片，下载免费引擎。

**后来有四件事变了。**

1. **开放模型好到可以用于付费工作。** 在 Vercel 的网关上，它们占全部词元的比例从 [2025 年 12 月的 7%](https://vercel.com/blog/the-state-of-production-ai-in-2026) 升到 2026 年 9 月的 75% 以上，11 月为 62%（等级 C）。
2. **智能体来了。** 它们分许多步骤工作，发送的文字多得多。在 OpenRouter 上，自 2026 年 2 月起，它们发送的[词元多于人](https://openrouter.ai/state-of-ai/2026)。
3. **商品变了。** 托管商如今出售专用机器、训练，以及供智能体使用的封闭房间。在 Modal，10 亿美元的年化收入中，单是房间就带来 [3 亿美元](https://www.accel.com/news/our-investment-in-modal)（其投资者，等级 C）。年化收入是一个月乘以十二。
4. **销售额在几个月内成倍增长，** 每次随后就是下一轮融资。

![图 1. Together 领先到 2025 年秋天，如今垫底。](../../../docs/assets/charts/value-rounds.svg)

**图 1. Together 领先到 2025 年秋天，如今垫底。** 来源：`data/funding.csv`，2024 至 2026 年，等级 C 至 E。

## 数字

![图 2. 一美元销售额的价格，一年来相当稳定。](../../../docs/assets/charts/value-multiples.svg)

**图 2. 一美元销售额的价格，一年来相当稳定。** 来源：`data/calc/valuation_multiples.csv`，2024 年 3 月至 2026 年 11 月的各轮融资，等级 D 和 E。

| 托管商，最近一轮已知销售额的融资 | 估值 | 接近该日期的年化收入 | 一美元销售额的价格（美元） | 等级 |
|---|---|---|---|---|
| Fireworks，2026 年 7 月 | 175 亿美元 | 超过 10 亿美元 | 17.5 | D |
| Modal，2026 年 10 月 | 157.5 亿美元 | 超过 10 亿美元 | 15.8 | D |
| fal，2026 年 11 月 | 160 亿美元 | 超过 8 亿美元 | 20 | E |
| Baseten，2026 年 6 月 | 130 亿美元 | 6 亿美元，3 月 | 21.7 | E |
| Together，2026 年 7 月 | 83 亿美元 | 12 亿美元 | 6.9 | E |

四点提醒。Baseten 的销售额是 3 月的，估值是 6 月的，所以真实的价格更低。fal 也是如此：它的销售数字没有月份，只说“今年早些时候”。Baseten 最新的估值，即 2026 年 12 月的 300 亿美元，没有附带销售数字。公司说自 6 月以来销售额增长到三倍，而估值升到 2.3 倍。在两半都来自公司自己的地方，即 Fireworks 和 Modal，范围更窄：14 至 18。Together 价格低有一个可能的原因，这是我们的解读：它有相当一部分业务是出租整个集群。它的年化收入来自新闻报道，公司自己说的是订单。

**对外宣布的是两个价格中较高的一个。** Baseten 的新股一部分按 [260 亿美元、一部分按 300 亿美元](https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/)的估值出售，6 月则为 110 亿和 130 亿美元。各按哪个价格卖了多少没有公开。fal 和 Modal 今年也是这样做的（`data/funding.csv`，等级 A 和 E）。

## 复算

**第一道算术：上涨来自哪里？** 估值等于销售额乘以一美元销售额的价格。所以上涨可以拆成两部分。

![图 3. 五家托管商中有四家，一美元销售额在约一年内变便宜了。](../../../docs/assets/charts/value-growth.svg)

**图 3. 五家托管商中有四家，一美元销售额在约一年内变便宜了。** 来源：`data/calc/valuation_growth.csv`，2025 和 2026 年。fal：4 × 0.89 = 3.6。各期间从 Baseten 的五个月到 Together 的十七个月不等。在 fal，一美元销售额的价格在前一年曾翻倍有余，从 8 到 22。

**第二道算术：这算多吗？** 在那几轮中，五家合计值 706 亿美元，年化收入 46 亿美元。即一美元销售额对 15.3 美元。

![图 4. 与 Snowflake 和 Datadog 价格相同，是出租芯片公司的两到三倍。](../../../docs/assets/charts/value-listed.svg)

**图 4. 与 Snowflake 和 Datadog 价格相同，是出租芯片公司的两到三倍。** 来源：公司报告和 2026 年 12 月 30 日的股价，`data/calc/valuation_listed.csv`。两边的衡量方式不同。对上市公司，加上债务、扣除现金，并把最近一个季度乘以四。对托管商，则是单纯的估值，以及一个月乘以十二。

**在我们这张七家公司的表中，价格从芯片转向了软件。** 从 2026 年 7 月 1 日到 12 月 30 日，四家拥有芯片和云的公司股价下跌：CoreWeave 37%，DigitalOcean 45%，Cerebras 48%，Nebius 62%。其中两家的销售额翻倍有余。三家软件公司中，Cloudflare 上涨 69%，Snowflake 上涨 17%，Datadog 下跌 23%。同一个半年里，Baseten、fal 和 Modal 的估值在私募融资中至少翻倍。

**第三道算术：它们属于哪一类，为什么重要？** 一家云可以说明芯片会怎样处理一美元的销售额。

![图 5. 利息又拿走 23 美分，所以 CoreWeave 每一美元亏 19 美分。](../../../docs/assets/charts/value-dollar.svg)

**图 5. 利息又拿走 23 美分，所以 CoreWeave 每一美元亏 19 美分。** 来源：[CoreWeave](https://investingnews.com/coreweave-reports-strong-third-quarter-2026-results/)，2026 年 11 月，等级 D。数字经过四舍五入；其余为税和其他项目。

托管商的芯片大多是租来的，所以这笔账单藏在租金里到达它们手上。要比云赚得更多，要么它们的软件从芯片中得到的工作比客户自己能得到的更多，要么客户愿意为省心付钱。

**第四道算术：要有什么成真才行？** 一位希望五年里每年赚 25% 的投资者，需要 3.05 倍的钱。我们假设一家成熟公司值其营业利润的 20 倍，每一美元留下 20 美分。对 Modal：157.5 亿美元 × 3.05 = 480 亿美元；除以 20，利润为 24 亿美元；除以 0.2，需要每年 120 亿美元的销售额。这是今天的十二倍。

![图 6. 利润率减半，销售额就要加倍。](../../../docs/assets/charts/value-needs.svg)

**图 6. 利润率减半，销售额就要加倍。** 来源：我们的模型，`scripts/calc/valuations.py`，2026 年 12 月。不是预测。

按表中的估值，五家合计到约 2031 年需要每年 540 亿美元，即每年增长 64%。作为参照：单是 Anthropic 就报告 2026 年第三季度 [170 亿美元](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072952/anthropicpbc-fwpukmaterials.htm)，通过云的销售额按全额计入。四个这样的季度是 680 亿美元。所以这个数额很大，但并不荒谬。它要求五家开放模型托管商合起来，达到今天一家领先 AI 实验室的五分之四。

## 未披露的内容

- 五家的**利润率、利润和亏损**。
- **最大的客户带来多少。** 在 Fireworks，两家知名客户[在约两周内离开](../deep-dives/fireworks-ai.md)。其中一家曾带来 2025 年约一半的收入（新闻报道，等级 E）。
- **最新股份的特殊权利。** 这类权利可以使对外宣布的估值高于旧股份能卖出的价格。
- **各种预测的依据。** 一位投资者预计，到 2030 年用于运行模型的支出将[超过 3 万亿美元](https://www.blackbird.vc/blog/baseten-the-whole-game)，但没有写明来源。另一位说它将是[“世界上最大的市场”](https://apoorv03.com/p/why-we-are-doubling-down-on-baseten)。

## 启示

托管商变得值钱，并不是因为运行模型不再是大路货。[价格战](05-price-war.md)还在继续。按我们的解读，它们变得值钱，是因为需求的增长快于价格的下跌，也因为它们大多出售的不只是词元。

这个价格假设两件事会持续：增长，以及像软件那样的利润率。前者已被证明了一两年。后者还没有人证明过。据说 Fireworks [以 60% 为目标](https://sacra.com/c/fireworks-ai/)，那仍低于 Snowflake（等级 E）。了解账目的人说，整个行业的利润率[很薄](https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/)（新闻报道，等级 E）。中国词元卖家[硅基流动](../deep-dives/siliconflow.md)经过审计的账目显示，2025 年的情况恰好相反。

半导体行业最接近的类比是没有工厂的设计公司。按每一美元销售额计，它比工厂更值钱，因为利润率更高，又不拥有机器。这个类比在产品上不成立：芯片设计多年归其所有者，开放模型则属于所有人。

## 相关页面

- [4.3.1 Baseten](../deep-dives/baseten.md), [4.3.2 Fireworks AI](../deep-dives/fireworks-ai.md), [4.3.3 Together AI](../deep-dives/together-ai.md), [4.3.4 Modal](../deep-dives/modal.md), [4.3.5 fal](../deep-dives/fal.md)
- [4.5.1 Baseten、Fireworks 与 Together](../comparisons/01-baseten-fireworks-together.md), [4.6.5 一场价格战](05-price-war.md), [4.0 这个行业如何形成](../4.00-history.md)
- [5.3 利润去了哪里](../../part-5-economics/5.3-margins.md)

## 来源（保留原文）

- [A] SiliconFlow, draft prospectus (2026-06-30). <https://www1.hkexnews.hk/app/sehk/2026/108701/documents/sehk26063002928.pdf>
- [C] Accel (2026-10-14). Investment in Modal. <https://www.accel.com/news/our-investment-in-modal>
- [C] Blackbird (2026-06-23). Investment in Baseten. <https://www.blackbird.vc/blog/baseten-the-whole-game>
- [E] SiliconANGLE (2026-11-03). fal's round, and margins. <https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/>
- [E] Sacra. Fireworks AI. <https://sacra.com/c/fireworks-ai/>
- [C] Vercel (2026-12-09). AI in use, 2026. <https://vercel.com/blog/the-state-of-production-ai-in-2026>
- [D] CoreWeave, third quarter of 2026, copy of the release. <https://investingnews.com/coreweave-reports-strong-third-quarter-2026-results/>
- Rounds and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
