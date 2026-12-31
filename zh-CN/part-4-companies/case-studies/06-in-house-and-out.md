# 4.6.6 一个客户收回自办，一个客户转为外购

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/06-in-house-and-out.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/06-in-house-and-out.md sha256:2fee8541960024a2 -->

**类型：** 商业案例 4.6.6 · **核对日期：** 2026-12-31 · **问题：** 什么时候自己运行模型划算，什么时候交给别人？ · **阅读时间：** 8 分钟

## 要点

- **收回自办：** Intercom 的客服智能体 Fin 把其中一个步骤从 GPT-4.1 移到自己租用机器上的一个小模型。那一步的账单大概是每月 250,000 美元。经理说，“几乎全部”都省了下来。按公司自己的研究，新成本应约为二十分之一。
- **转为外购：** Salesforce 把一些经过调优的小模型移到 Amazon Bedrock。它报告成本最多降低 40%。
- **两者如今是同一家公司。** Salesforce 于 2026 年 9 月 10 日[收购了 Fin](https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/)，即 Intercom 今天的名字。搬迁都发生在此之前。
- **一条规则可以解释两者（我们的解读）。** 自己的机器按峰值付钱，买来的按用量付钱。忙的工作收回自办，闲的工作转为外购。第三家公司 Speechify 流量非常大，却也转为外购，这条规则只能解释其中一部分。
- **模型的大小也起决定作用。** 在 Fin 的研究中，自己为大模型提供服务的成本会是 GPT-4.1 的 1.7 至 2.2 倍。
- **两家都没有公布完整的账单。** 搬迁之后的美元数字由我们计算。

（利益冲突说明：Anthropic 是本页作者的开发者。Fin 后来把主要步骤从 Claude Sonnet 4.0 移走，所以 Anthropic 失去了这项工作。Amazon 投资了 Anthropic，并在 Bedrock 上转售 Claude。Salesforce 也[投资了 Anthropic](https://www.anthropic.com/news/anthropic-series-c)，并[在其智能体中](https://www.anthropic.com/news/salesforce-anthropic-expanded-partnership)使用 Claude。对 Intercom 的 Fergal Reid 的访谈由出售引擎的 Modular 的一名员工主持。）

## 事情经过

![图 1. 两次搬迁都不是最后一次。](../../../docs/assets/svg/inout-times.svg)

**图 1. 两次搬迁都不是最后一次。** 来源：两家公司的博文和演讲，2025 和 2026 年，等级 C 至 E，大多见 `data/milestones.csv` 中的各行。

**Fin，收回自办。** 该智能体替其他公司回答客户的问题。2023 年，它在预留机器上用 GPT-4 运行，公司如今写道，那是[“亏本的！”](https://fin.ai/blog/apex-3)。每次对话需要几个步骤，其中一步改写问题，使搜索能找到答案。到 2026 年初，这一步在 Qwen 3 14B 上运行，由 Fin 继续训练，机器在 AWS。Intercom 的 Fergal Reid 说，用 GPT-4.1 时，它[“可能是每月二十五万美元左右”](https://chainofthought.show/podcast/49-how-intercom-cut-250k-month-by-ditching-gpt-for-qwen/)。紧接着又说：“我记不清确切数字了”。据 Reid 说，这次搬迁省下了“几乎全部”。2026 年 3 月，主要步骤也跟着搬了：从 Claude Sonnet 4.0 换到自己的模型。

**Salesforce，转为外购。** 它为专门的工作训练许多小模型。每个模型都由一个团队租用机器并选择引擎。计划必须假设[“最坏情况的流量，结果是昂贵的过度配置”](https://engineering.salesforce.com/how-amazon-bedrock-cmi-cut-ai-model-onboarding-time-by-75/)。2025 年，它把一些模型移到 Amazon Bedrock 的一项服务，该服务运行客户自己的模型，并按分钟计费。

## 数字

![图 2. 与 GPT-4.1 相比，小模型自己运行便宜得多，大模型则更贵。](../../../docs/assets/charts/inout-size.svg)

**图 2. 与 GPT-4.1 相比，小模型自己运行便宜得多，大模型则更贵。** 来源：[Fin 的研究](https://fin.ai/research/cost-of-serving-llms/)，2025 年 9 月，按峰值配置的 AWS 预留机器，等级 C。研究对每种大小使用不同的提示词，所以每根柱子应单独阅读。

**尺子很重要。** 该研究还有另外两把，见 `data/calc/fin_cost_study.csv`。与较小的 GPT-4.1 mini 相比，两个中等模型也更贵，为 1.7 和 2.1 倍，大模型为 8.5 至 10.8 倍。与 Claude Sonnet 3.7 相比，大模型的成本为 1.1 至 1.4 倍。

| Salesforce | 自己的机器 | Bedrock |
|---|---|---|
| 新模型上线所需时间，据其[自己的博客](https://engineering.salesforce.com/how-amazon-bedrock-cmi-cut-ai-model-onboarding-time-by-75/)，2025 年 7 月 | 6 至 8 周 | 1 至 2 周 |
| 同上，据联合博文，2025 年 10 月 | 1 | 时间减少 30% |
| 最慢的 5% 请求，一次一个 | 约 12.9 秒，如果“低 44%”指的就是它们（由我们相除） | [7.2 秒](https://aws.amazon.com/blogs/machine-learning/how-amazon-bedrock-custom-model-import-streamlined-llm-deployment-for-salesforce/) |
| 最慢的 5%，一次 32 个 | 未给出 | 10.4 秒 |
| 成本 | 1 | “最多”低 40% |

关于等待的两行只涉及一个模型，即一个经过调优、阅读程序代码的 Qwen 2.5 13B。它自己的机器有一块 L40S 芯片。其余各行涉及全部搬迁的模型，流量有大有小，其中也有测试机器。除第一行外，所有内容都来自与卖家的联合博文（等级 C）。没有说明 Bedrock 背后是哪种芯片。没有人解释为什么时间减少 75% 在三个月里变成了 30%。

## 复算

全部算式见 `scripts/calc/inhouse_cases.py`。

**Fin。** 250,000 美元 × 0.05 = 约**每月 12,500 美元**。如果这一步与研究中的流量相似，每年省下 285 万美元。

![图 3. 二十分之一，前提是研究适用于这一步。](../../../docs/assets/charts/inout-fin.svg)

**图 3. 二十分之一，前提是研究适用于这一步。** 来源：2026 年 2 月的访谈（等级 D）和 2025 年 9 月的研究（等级 C），由我们计算。

12,500 美元可以支付九块 A100 芯片整整一个月。满载时它们能处理 1.65 万亿词元。旧账单买到的文字远没有这么多。所以如果研究中的比例成立，自己的机器可以有 70% 至 98% 的时间闲着，成本仍是二十分之一。

**Salesforce。** 买来的一小时要 3.43 美元。自己的机器按小时租用时为 2.61 美元。那么买来的价格**为 1.32 倍**，但没有人调用时不计费。

![图 4. 忙碌时间低于 76% 时购买划算；与预留数年的机器相比，则要低于 25% 至 38%。](../../../docs/assets/charts/inout-break-even.svg)

**图 4. 忙碌时间低于 76% 时购买划算；与预留数年的机器相比，则要低于 25% 至 38%。** 来源：AWS 的价格页和价目表，2026 年 12 月，等级 A 和 B；预留时“便宜 2 至 3 倍”，出自 Fin 的研究；由我们计算。联合博文提到“全天候预留容量”，这指向图中的那条带。没有说明它花了多少钱。

博文说“最多 40%”，大概指整个一组（我们的解读）。如果它适用于单个模型，该模型有 46% 的时间在工作，与预留机器相比则为 15% 至 23%。价格是 2026 年 12 月的，比该宣称晚一年。**难处在于：** 睡着的模型最多要几分钟才能醒来。Salesforce 建议每 14 分钟调用一次，让它保持清醒。这样至少要花按小时租用机器的 47%，也许比全部还多。规则没有说明两次调用之间的时间如何计费。

## 未披露的内容

- Fin：搬迁之后以美元计的账单、芯片数量、训练成本，以及小模型有多好。
- Intercom 的 AI 团队到 2026 年 3 月从 10 人增加到 [60 人](https://www.intercom.com/blog/announcing-fin-apex-the-age-of-vertical-models-is-here/)，到 12 月增加到 [80 人](https://fin.ai/blog/apex-3)。没有说明其中多少人负责运行模型。他们的薪酬很可能超过这一步省下的钱（我们的解读）。
- Salesforce：任何以美元计的金额，以及它的 19 个模型中搬了几个。

## 启示

![图 5. 两家公司都摆脱了错误的付费单位。](../../../docs/assets/svg/inout-rule.svg)

**图 5. 两家公司都摆脱了错误的付费单位。** 来源：我们对两个案例的解读，2026 年 12 月。

**有两个案例标出了这条规则的边界。** Speechify 曾在 18 个区域运行最多 1,500 块芯片。它[转为外购](https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/)，交给 Baseten，放弃了自己的约 940 块。一百万个字符如今便宜 44%，而它的流量增长了 7%（卖家的页面，等级 D）。卖家举出三个原因：随流量增减的机器、更快的模型，以及模型周围更好的软件。第一个符合规则，另外两个不符合。Thinking Machines Lab 满是引擎专家，却每年付给 Crusoe [6,500 万美元](https://www.crusoe.ai/resources/newsroom/crusoe-thinking-machines-lab-inference-partnership)。它买的是省事，以及芯片。

**而且没有什么是最终的。** 据[一份关于演讲的报道](https://www.zenml.io/llmops-database/productionizing-fine-tuned-open-weight-models-for-crm-agents)（没有日期，等级 E），Salesforce 在向 Amazon 租用的机器上用 vLLM 运行较新的调优模型。它们取代了对大型实验室模型的调用，成本低 23%。报道提到每月数十亿次调用，所以忙的工作又收了回来。它没有说芯片用得有多满。

## 相关页面

- [4.7 大公司的自有团队](../4.07-in-house-teams.md) · [4.5.4 私有引擎对开源引擎](../comparisons/04-private-vs-open-engines.md)
- [4.3.1 Baseten](../deep-dives/baseten.md) · [4.4.2 大型云与 GPU 云：六家短简介](../profiles/02-clouds.md)
- [2.19.8 一个线上服务团队更换引擎：Superhuman](../../part-2-techniques/case-studies/08-engine-migration.md)
- [5.6 自建、租用还是买词元](../../part-5-economics/5.6-build-rent-buy.md)

## 来源（保留原文）

- [C] Fin (2025-09-10). Cost of serving. <https://fin.ai/research/cost-of-serving-llms/>
- [C] Salesforce (2025-07-15). Bedrock. <https://engineering.salesforce.com/how-amazon-bedrock-cmi-cut-ai-model-onboarding-time-by-75/>
- [C] AWS and Salesforce (2025-10-14). <https://aws.amazon.com/blogs/machine-learning/how-amazon-bedrock-custom-model-import-streamlined-llm-deployment-for-salesforce/>
- [A] Salesforce (2026-09-10). Purchase of Fin. <https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/>
- [D] Interview with Fergal Reid (2026-02-26). <https://chainofthought.show/podcast/49-how-intercom-cut-250k-month-by-ditching-gpt-for-qwen/>
- [D] Baseten (2026-05-12). Speechify. <https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/>
- [E] Summary of a talk of Salesforce, no date given. <https://www.zenml.io/llmops-database/productionizing-fine-tuned-open-weight-models-for-crm-agents>
