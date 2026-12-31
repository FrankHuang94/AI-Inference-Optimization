# 4.5.3 vLLM 与 Inferact，SGLang 与 RadixArk

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/comparisons/03-inferact-radixark.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/comparisons/03-inferact-radixark.md sha256:796d4d558d54d3df -->

**类型：** 比较 4.5.3 · **核对日期：** 2026-12-31 · **问题：** 两个免费引擎，各有一家围绕它建立的公司。选择引擎时，公司重要吗？ · **阅读时间：** 7 分钟

## 要点

- **没有哪个引擎总体获胜，而选错的代价很大。** 在 31 对公开运行中，vLLM 领先 13 次，SGLang 领先 14 次，四对持平。但在一台服务器上，典型的一对中获胜者完成 1.5 倍的工作，最高 4.4 倍。
- **两个项目的构造不同。** vLLM 属于一个基金会，席位分散在十多家雇主中。SGLang 属于一家小型慈善机构，负责把改动并入主线的人有一半在 RadixArk 工作。
- **两家公司押注不同的东西。** [Inferact](../deep-dives/inferact.md) 今天就在按价目表出售词元。[RadixArk](../deep-dives/radixark.md) 让引擎保持免费，希望靠训练赚钱。
- **速度不由公司决定。** 没有公司，两个引擎照样运行，而且更大的公司为两者都出售支持。关于安全，值得一问的是由谁关闭漏洞，有多快。

（利益冲突说明：Anthropic 是本页作者的开发者。它与两家公司都有共同的投资者：与 Inferact 有 Lightspeed、Sequoia 和 Altimeter；与 RadixArk 有 Spark、Accel、NVIDIA 和 AMD。两家公司对引擎所做的许多改动中，Claude 是共同作者。）

## 并列比较

|  | vLLM和Inferact | SGLang和RadixArk |
|---|---|---|
| 引擎自何时起免费 | 2023 年 6 月 | 2024 年 1 月 |
| 名称归谁所有 | 一个基金会 | 慈善机构 LMSYS |
| 关于争端的成文规则 | 有。由五位首席维护者决定，其中三位在 Inferact | 我们没有找到 |
| 版本 | 0.36，约每两周一次 | 1.0，自 2026 年 12 月起 |
| 使用它的公开 Python 项目，[2026 年 8 月的研究](https://arxiv.org/abs/2608.03036) | 1,821 | 54 |
| 公司起步于 | 2025 年 11 月 | 2025 年 8 月 |
| 融资额 | 1.5 亿美元，估值 8 亿美元（未说明是投前还是投后） | 1 亿美元，投后估值 4 亿美元 |
| 以公开价格出售的 | 词元 | 无 |
| 不公开的 | 控制层，以及对更好设置的搜索。没有说明其本地部署的引擎与免费的有何不同 | 用于训练的软件 |
| 安全，一个[公开数据库](https://osv.dev/list?ecosystem=PyPI&q=vllm)中的漏洞，2026 年 12 月 31 日 | 115 个，其中 83 个在 2026 年，九个为严重 | 十二个，其中十一个在 2026 年，六个为严重。自 2026 年 12 月 15 日起有报告漏洞的规范 |
| 说自己付费的客户 | 我们未发现 | 我们未发现 |

![图 1. vLLM 失去任何一个雇主都能继续。SGLang 却很难失去 RadixArk。](../../../docs/assets/charts/engines-seats.svg)

**图 1. vLLM 失去任何一个雇主都能继续。SGLang 却很难失去 RadixArk。** 后半句是我们的解读。来源：两个项目的名单，2026 年 12 月 30 日，`data/calc/maintainers_by_employer.csv`。

**代码由谁编写？** 没有哪家公司单独包办。按人统计，2026 年 vLLM 的改动中，Inferact 占 14.1%，AMD 占 13.5%，Red Hat 占 8.1%。SGLang 的改动中 RadixArk 占 23.1%。只按公司邮箱地址计，AMD 在两者中都遥遥领先，因为两家年轻公司的员工大多使用私人邮箱地址。

![图 2. 在带公司邮箱地址的改动中，芯片厂商领先。](../../../docs/assets/charts/engines-authors.svg)

**图 2. 在带公司邮箱地址的改动中，芯片厂商领先。** 来源：git 历史，2026 年，`data/calc/company_commits.csv`。这类邮箱地址只覆盖 vLLM 改动的 28% 和 SGLang 改动的 15%。按人的统计见 `data/calc/vllm_by_company.csv` 和 `project_share_new.csv`。图中的注释给出 7 月至 12 月的范围。

## 测试怎么说

| 问题 | vLLM | SGLang | 等级 |
|---|---|---|---|
| 一台服务器上每块芯片完成更多工作，20 对运行，其中 17 对日期不同 | 11 对领先 | 7 对领先 | A |
| 同上，读取与写出分开，11 对 | 2 对领先 | 7 对领先 | A |
| 典型差距，不管谁赢 | 一台服务器上 1.5 倍，分离部署时 1.15 倍 | 同左 | A |
| 主代码能运行新模型所需的天数，十个模型的中间值 | 3 | 7.5 | A |
| 稳定版本包含它所需的天数 | 16 | 18 | A |

![图 3. 每个引擎都有一种自己更常获胜的布局。](../../../docs/assets/charts/engines-pairs.svg)

**图 3. 每个引擎都有一种自己更常获胜的布局。** 来源：[InferenceX](https://inferencex.semianalysis.com)，2026 年 9 月 至 12 月，`data/calc/sglang_vllm_pairs.csv`。

这些测试测量的是免费引擎。**关于公司自己的服务，证据很少。** 对 Inferact，我们有一次读数：2026 年 12 月 31 日，它的 DeepSeek V4.1 Flash 快速版是 [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) 上 71 个在售版本中最快的，也是最贵的（等级 B，价格为 A）。对 Inferact 还有损坏工具指令的统计：在八个模型上，名次从第一到 56 个中第 55（[.txt](https://providers.dottxt.ai/providers/inferact-vllm.json)，2026 年 12 月）。月之暗面[对 Kimi K3 的核查](https://github.com/MoonshotAI/Kimi-Vendor-Verifier)发现两家都接近厂商：解出编程任务的 69.5% 和 66.7%，厂商为 67.5%（等级 C；两家都是它的参考伙伴）。RadixArk 没有可供测试的公开服务。

![图 4. 在稳定版本上打成平手。在主代码中 vLLM 更快，十个模型中有六个领先，对方三个。](../../../docs/assets/charts/engines-days.svg)

**图 4. 在稳定版本上打成平手。在主代码中 vLLM 更快，十个模型中有六个领先，对方三个。** 来源：git 历史和软件包索引，2025 和 2026 年，`data/calc/zero_days.csv`；完整故事见[案例 3.19.5](../../part-3-frameworks/case-studies/05-day-zero-support.md)。

## 什么任务选哪一个

| 任务 | 我们的解读 |
|---|---|
| 你自己运行引擎 | 用自己的流量做测试来选（[第 3.15 页](../../part-3-frameworks/3.15-comparison-guide.md)）。对速度来说，公司不重要。关于安全，要问由谁关闭漏洞、有多快。2026 年 11 月，有陌生人[通过 SGLang](https://thehackernews.com/2026/11/sglang-rce-exploit-breaches-near-ai.html) 侵入托管商 NEAR AI（新闻报道，等级 E） |
| 你想要支持合同 | 两家公司都没有公布价格。按年计，Red Hat 对 vLLM 每芯片小时约收 0.29 美元，NVIDIA 对两个引擎收 0.51 美元。按小时计为 0.05 至 0.74 美元和 1.00 美元（[第 4.3.13 页](../deep-dives/red-hat.md)） |
| 今天就要由别人来运行 | Inferact 有价目表。但[较老的托管商](01-baseten-fireworks-together.md)也有，而且经验丰富 |
| 你用试错训练模型，引擎在循环之中 | SGLang 和 RadixArk 的免费工具 Miles |
| 你的芯片不是 NVIDIA 的 | 两个引擎都能在几家厂商的芯片上运行。先看[插件有多旧](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) |
| 你发布开放模型 | 两者都要。两个引擎的容器往往在第一天就已备好 |
| 你担心免费引擎有一天会闭源 | 从文件上看 vLLM 更安全：它的名称归一个基金会所有。两者的许可证都允许任何人从最后一个免费版本继续下去 |

## 什么会改变这个答案

- **一位付费的具名客户。** 对任何一家公司来说，都将是我们所知的第一位。
- **免费引擎中迟到的改动。** 两家都说自己毫无保留。证据将是外部能够测量的、私有版与免费版之间的差距。
- **人员流动。** 在 vLLM 中，席位属于个人，而不是公司。如果其中几位离开 Inferact 或 RadixArk，公司就会失去主要资产。
- **第三个引擎。** [TokenSpeed](https://lightseek.org/blog/lightseek-tokenspeed) 在 2026 年 5 月出现，创作者来自 NVIDIA、AMD 等公司。

半导体行业最接近的类比是 RISC-V 这样的开放芯片设计，以及围绕它建立的公司。买家先选设计，再选供应商。这个类比在速度上不成立：芯片设计出一个新版本要几年，这些引擎出一个新版本只要两周。

## 相关页面

- [4.3.7 Inferact（vLLM）](../deep-dives/inferact.md) 与 [4.3.8 RadixArk（SGLang）](../deep-dives/radixark.md)
- [3.1 vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) 与 [3.2 SGLang](../../part-3-frameworks/deep-dives/3.02-sglang.md)，这两个引擎
- [3.15 框架比较与选型指南](../../part-3-frameworks/3.15-comparison-guide.md)
- [4.6.2 把开源引擎变成一家公司](../case-studies/02-open-source-to-company.md)

## 来源（保留原文）

- [A] Git histories of vLLM and SGLang, counted on 30 December 2026: `data/calc/company_commits.csv`, `maintainers_by_employer.csv`, `zero_days.csv`
- [A] InferenceX, runs of September to December 2026: `data/calc/sglang_vllm_pairs.csv`. <https://inferencex.semianalysis.com>
- [B] vLLM, rules of the project. <https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/governance/process.md>
- [A] SGLang, list of maintainers. <https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/.github/MAINTAINER.md>
- [B] .txt (2026-12-30). Broken tool calls by seller. <https://providers.dottxt.ai/providers/inferact-vllm.json>
- Money, customers and quotes: the pages of the two companies.
