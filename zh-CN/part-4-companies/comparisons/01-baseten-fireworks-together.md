# 4.5.1 Baseten、Fireworks 与 Together

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/comparisons/01-baseten-fireworks-together.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/comparisons/01-baseten-fireworks-together.md sha256:696dbfead6671282 -->

**类型：** 比较 4.5.1 · **核对日期：** 2026-12-31 · **问题：** 三家公司出售同样开放模型的答案。区别在哪里？ · **阅读时间：** 8 分钟

## 要点

- **对标准服务来说，没有多少可选的。** 三家都出售的八个模型中，四个在哪里都是完全一样的价格。没有哪家托管商在每个模型上速度都领先。
- **差别在词元周围。** Baseten 出售工程师，Fireworks 出售速度等级。Together 强调研究，也出租裸集群。
- **买家心里清楚。** 在公开供应商清单中提到三家之一的 156 家公司里，43 家至少提到两家。
- **三家在 2026 年都出过安全问题。** 差别在于被取走的是什么，以及由谁告诉客户：在 Baseten 是发现者，而不是托管商。

（利益冲突说明：Anthropic 是本页作者的开发者。三家托管商都与 Anthropic 有共同的投资者；各公司的页面列出了名字。三家都把开放模型作为比 Anthropic 的 Claude 更便宜的选择来出售。）

## 并列比较

|  | [Baseten](../deep-dives/baseten.md) | [Fireworks](../deep-dives/fireworks-ai.md) | [Together](../deep-dives/together-ai.md) |
|---|---|---|---|
| 引擎 | vLLM、SGLang 和 TensorRT-LLM 的调优版本 | 自有，闭源 | 自有，闭源；对一些客户使用开源引擎 |
| 强调什么 | 与客户团队一起工作的工程师 | 一个模型五种价格，按耐心区分 | 研究。三家中唯一也出租裸集群的 |
| 按小时出租的芯片 | 居中 | 最贵或持平 | 最便宜 |
| 生产中使用的芯片厂商 | NVIDIA | NVIDIA、AMD | NVIDIA |
| 训练客户的模型 | 是 | 是 | 是 |
| 在客户自己的云账户中 | 是 | 是 | 是 |
| 最近一次估值 | 260 亿和 300 亿美元，2026 年 12 月 | 175 亿美元，2026 年 7 月 | 83 亿美元，2026 年 7 月 |
| 自己关于收入的说法 | 没有美元数字 | 超过 10 亿美元，年化收入，2026 年 7 月 | 超过 11.5 亿美元，*签约额*，2026 年 7 月 |

*年化收入*是一个月乘以十二。*签约额*是已签的订单。两者不能比较，而 Baseten 两样都没有给出。所以外部没有人能说三家中谁最大。Fireworks 的两个数字也早于它遭到的入侵。此后离开的一位客户 Cursor，截至 2025 年带来了它[约一半](https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html)的收入（CNBC，等级 E）。其首席执行官在同一报道中说，公司到那时已经多元化得多。

![图 1. 对智能体来说，八个模型中有两个值得看一眼价目表。](../../../docs/assets/svg/hosts-bill.svg)

**图 1. 对智能体来说，八个模型中有两个值得看一眼价目表。** 一次调用：读入 94,000 词元，其中十分之九以前读过。对短聊天，GLM-5.3 在 Together 最便宜，低 10%。*1214* 是 DeepSeek 12 月 14 日的版本，*1017* 是它之前的版本。 来源：价格页，2026 年 12 月 29 日和 12 月 30 日，`data/calc/host_bill.csv`。

**为什么价格相同？** 三家大多照搬模型厂商的价目表。差距来自*缓存*文字，即托管商以前读过的文字。智能体会把十分之九的文字再发一遍。对 GLM-5.3，一百万缓存词元在 Baseten 要 14 美分，在 Together 要 23 美分，在 Fireworks 要 26 美分。

连*训练*也跟随同一份价目表。Baseten 和 Fireworks 都为三个模型提供训练。其中两个，Baseten 的要价正好是 Fireworks 的价格减去 20% 的折扣。第三个是 GLM-5.3-Flash，Baseten 的价目表对文字要价不到 Fireworks 的四分之一，对学习步骤要价为一半。到 2027 年 1 月 7 日为止，Fireworks 免费训练它（`data/calc/training_prices.csv`）。

![图 2. 真正不同的是芯片的每小时价格。](../../../docs/assets/charts/hosts-chips.svg)

**图 2. 真正不同的是芯片的每小时价格。** 来源：价格页，2026 年 12 月 29 日，`data/gpu_prices.csv`。

## 测试怎么说

![图 3. 次序随模型而变。靠前的位置要多花钱。](../../../docs/assets/charts/hosts-ranks.svg)

**图 3. 次序随模型而变。靠前的位置要多花钱。** 来源：[Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers)，2026 年 12 月 30 日；名次由我们统计，等级 B。

| 测试 | Baseten | Fireworks | Together | 等级 |
|---|---|---|---|---|
| [600 个简单问题](https://openbenchmarks.com/inference)，典型等待，2026 年 9 月 | **0.33 秒**，10 家中第 1 | 1.95 秒，第 10 | 0.61 秒，第 3 | B |
| 同一测试，最慢的 1% | **3.2 s** | 10.5 s | 12.4 s | B |
| 同一测试，正确的答案 | 95.8% | **99.5%** | 98.5% | B |
| [难题](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep)，三家都出售的一个模型，落后最好卖家的分数，2025 年 12 月 | 4.7，通过市场平台 | 1.1，自家服务 | **0.1**，自家服务 | B |
| 格式正确的[工具指令](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md)，Kimi K3.1 Pro，2026 年底，由模型厂商测试 | 98.0% | 98.6% | **99.8%** | C |
| [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)，2026 年 12 月 31 日的半小时，一个模型，71 个报价 | 最好的等级速度第 12，最便宜的价格第 58 | 速度**第 3**，价格**第 3**，为两个不同的等级 | 速度第 13，价格第 10（与另外三家持平），为两个不同的等级 | B，价格为 A |

在第一项测试中，Baseten 最快，而正确答案在三家中最少。Together 在难题和工具指令上略微领先。对难题，约四分以下的差距[说明不了什么](../../part-2-techniques/case-studies/10-same-model-different-answers.md)。对工具指令，三家都高于厂商自己的 97.2%。唯一的大差距在第一项测试：典型的短答案，Fireworks 用时约为 Baseten 的六倍。那只是一项测试中的一个模型。

**信任。** 客户交出提示词、数据，有时还有模型。（各行见 `data/calc/hosts_trust.csv`。）

| 托管商 | 2026 年发生了什么 | 客户数据被取走了吗？ |
|---|---|---|
| Baseten | 一个弱点，没有已知的入侵。7 月，一家想成为客户的安全公司在一个公开的程序文件中[发现了一把](https://www.strix.ai/blog/baseten-harbor-github-pat-takeover) 2023 年 3 月的密钥。它对 Baseten 的主代码和为个别客户编写的私有代码拥有全部权限。漏洞在一天之内关闭。七周后由发现者告知公众 | 没有已知的。关于是否有别人用过这把密钥，我们没有找到公开说法 |
| Fireworks | [两次入侵](https://fireworks.ai/security/bulletins)，8 月至 10 月。由 Fireworks 自己通报，并不得不更正第一份公告 | 是，部分客户的数据，以及所有客户的账单数据 |
| Together | 6 月和 7 月存储的提示词[被盗](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026)，此前一个 AI 编程智能体把密钥放进了公开代码。由 Together 自己通报，在一家安全公司的诱饵被人使用之后 | 是。没有说明有多少客户 |

## 什么任务选哪一个

我们的解读，依据 2026 年 12 月的公开事实。大客户会议价，我们看不到他们的价格。

| 任务 | 先看 | 因为 |
|---|---|---|
| 使用 GLM-5.3 的智能体 | Baseten | 缓存文字的价格约为 Fireworks 的一半 |
| 使用最新 DeepSeek Flash 的智能体 | Fireworks | 三家中最便宜，低三分之一以上 |
| 答案必须快，不计代价 | Fireworks | 在三个模型上第 2 或第 3，其中两个仍是预览，也是 22 个报价中最贵的。另外两家在测试中各有一个快速等级，为第 4 和第 5 |
| 有自己的模型，但没有人来运行 | Baseten | 派工程师进驻是它的主要服务。Zed 和 Harvey 用自己的话描述了这项工作。Harvey 对 Fireworks 也是如此 |
| 按小时出租的芯片，或整个集群 | Together | 标价最低。但一位测试者两次[下调其集群评级](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)，主要因为可靠性，并说集群不是它的主业 |
| 不只要 NVIDIA 芯片 | Fireworks | 自 2024 年起在生产中使用 AMD |
| 没有特别要求 | 任何一家，旁边再加第二家 | 同样的模型，同样的价格，同样的接口 |

![图 4. Together 的具名客户有三分之二与另外两家共有。](../../../docs/assets/charts/hosts-customers.svg)

**图 4. Together 的具名客户有三分之二与另外两家共有。** 来源：[Third Party Index](https://thirdpartyindex.com/vendors/baseten)，2026 年 12 月 31 日，我们的统计，`data/calc/host_customers.csv`。

## 什么会改变这个答案

- **利润率。** 三家都没有公布。如果在这些价格下一家赚钱而另一家不赚，相同的价目表就维持不下去。
- **自有芯片。** 2026 年 12 月，Fireworks 说希望自 2027 年 1 月起自有一部分。那时它的成本就不再跟随租赁市场，无论是好是坏。
- **低于厂商的价格。** 只要所有人都照搬同一份价目表，卖家就靠速度等级、折扣和人来竞争。[DeepInfra](../deep-dives/deepinfra.md) 对几个模型的要价已经更低。
- **又一次入侵。** 两家知名客户约两周内[离开了 Fireworks](../deep-dives/fireworks-ai.md#customers)。在使用标准接口的托管商那里，只需要这么长时间。

半导体行业最接近的类比是封装同一款芯片的三家封装厂。买家让其中两家保持认证，并把订单分开。这个类比在测试上不成立：封装好的芯片在付款之前会经过测量，词元的买家却很少核对两家托管商给出的答案是否相同。

## 相关页面

- [4.3.1 Baseten](../deep-dives/baseten.md), [4.3.2 Fireworks AI](../deep-dives/fireworks-ai.md), [4.3.3 Together AI](../deep-dives/together-ai.md), [4.3.6 DeepInfra](../deep-dives/deepinfra.md)
- [2.19.10 同一个模型，不同的答案](../../part-2-techniques/case-studies/10-same-model-different-answers.md)
- [4.5.4 私有引擎对开源引擎](04-private-vs-open-engines.md)
- [5.4 商业模式](../../../docs/part-5-economics/5.4-business-models.md)

## 来源（保留原文）

- [B] Price pages of the three hosts, 29 to 31 December 2026: [Baseten](https://www.baseten.co/pricing/), [Fireworks](https://fireworks.ai/pricing), [Together](https://www.together.ai/pricing). Rows in `data/prices.csv` and `data/gpu_prices.csv`.
- [C] Strix (2026-09-01). The key at Baseten. <https://www.strix.ai/blog/baseten-harbor-github-pat-takeover>
- [C] Fireworks, security bulletins, October and November 2026. <https://fireworks.ai/security/bulletins>
- [C] Together AI (2026-11-21). Stolen prompts. <https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026>
- [B] Third Party Index, suppliers named by companies, 31 December 2026. <https://thirdpartyindex.com/vendors/baseten>
- Scores and evidence for each host: `data/calc/advantage_scores.csv`; the outside tests: `data/calc/outside_tests.csv`.
