# 快速通道

> 仅供参考的中文译文，以[英文原文](../../docs/reference/fast-path.md)为准。图中文字为英文。

<!-- source: docs/reference/fast-path.md sha256:846e546c155ac53c -->

**类型：** 参考 · **核对日期：** 2026-12-31 · **问题：** 如果没有时间全读，我该先读什么？ · **阅读时间：** 4 分钟

## 要点

- **半小时：** 三页给出全貌。
- **一个晚上：** 再读八页，弄懂它如何运作、钱去了哪里。
- **一个周末：** 再读十四页，就能与工程师或创始人从容对谈。
- 每条路线都以前一条为基础。如果你只有一个问题，请直接用下面的表格。
- 阅读时间按英文每分钟 200 词、每张图半分钟计算。

## 三条路线

![图 1. 时间用完就停。每一行都建立在前一行之上。](../../docs/assets/svg/fast-path-map.svg)

**图 1. 时间用完就停。每一行都建立在前一行之上。** 来源：本库，`data/fast_path.csv`，2026 年 12 月。

### 半小时（32 分钟）

| 站 | 页面 | 分钟 | 原因 |
|---|---|---|---|
| 1 | [0.1 一页总图](../part-0-start-here/0.1-one-page-map.md) | 9 | 总图：八层，以及谁在哪里 |
| 2 | [0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md) | 10 | 追踪一个问题，从键盘到芯片 |
| 3 | [6.5 一页纸上的九个答案](../part-6-synthesis/6.5-nine-answers.md) | 13 | 九个答案及其把握程度。第一遍先读第 1、6、7、9 个。其他几个的用语会在两条更长的路线上出现 |

### 一个晚上（约 1.5 小时）

| 站 | 页面 | 分钟 | 原因 |
|---|---|---|---|
| 1 | [0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md) | 11 | 速度宣称里的十个陷阱。看任何数字之前先读它 |
| 2 | [1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md) | 11 | 读取和写出是两件不同的事 |
| 3 | [1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md) | 11 | 模型保留的笔记。这个领域有一半围着它转 |
| 4 | [1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md) | 10 | 为什么不存在唯一的词元成本 |
| 5 | [2.3 前缀缓存与缓存复用](../../docs/part-2-techniques/cards/2.03-prefix-caching.md) | 18 | 复用已知文字：智能体的第一根杠杆 |
| 6 | [5.3 利润去了哪里](../../docs/part-5-economics/5.3-margins.md) | 12 | 一美元里谁留下多少 |
| 7 | [6.1 哪一层拿走价值？](../../docs/part-6-synthesis/6.1-value-capture.md) | 14 | 哪一层拿走价值 |
| 8 | [3.15 框架比较与选型指南](../../docs/part-3-frameworks/3.15-comparison-guide.md) | 13 | 各引擎真正的差别 |

### 一个周末（约 4 小时）

| 站 | 页面 | 分钟 | 原因 |
|---|---|---|---|
| 1 | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) | 26 | 十年里的六个时代 |
| 2 | [2.6 量化与数值格式](../../docs/part-2-techniques/cards/2.06-quantization.md) | 19 | 更小的数字 |
| 3 | [2.7 推测解码与多词元预测](../../docs/part-2-techniques/cards/2.07-speculative-decoding.md) | 20 | 提前猜测 |
| 4 | [2.8 预填充与解码分离](../../docs/part-2-techniques/cards/2.08-prefill-decode-split.md) | 20 | 在不同的机器上读取和写出 |
| 5 | [2.17 各种技术如何组合](../../docs/part-2-techniques/2.17-how-techniques-combine.md) | 18 | 为什么两个提升不能相乘 |
| 6 | [2.16 由 AI 编写的推理软件](../../docs/part-2-techniques/cards/2.16-ai-written-inference.md) | 21 | 由 AI 编写的程序 |
| 7 | [2.18.2 连续批处理](../../docs/part-2-techniques/breakthroughs/02-continuous-batching.md) | 8 | 没有人需要等待的批次：它的故事 |
| 8 | [3.1 vLLM](../../docs/part-3-frameworks/deep-dives/3.01-vllm.md) | 22 | 从内部看使用最广的引擎 |
| 9 | [4.0 这个行业如何形成](../../docs/part-4-companies/4.00-history.md) | 27 | 公司如何来来去去 |
| 10 | [4.5.4 私有引擎对开源引擎](../../docs/part-4-companies/comparisons/04-private-vs-open-engines.md) | 8 | 私有引擎对免费引擎 |
| 11 | [4.6.5 一场价格战](../../docs/part-4-companies/case-studies/05-price-war.md) | 9 | 一场账目公开的价格战 |
| 12 | [5.1 从第一性原理看每个词元的成本](../../docs/part-5-economics/5.1-cost-per-token.md) | 11 | 从芯片往上算一个词元的成本 |
| 13 | [5.2 价格的变迁](../../docs/part-5-economics/5.2-prices.md) | 15 | 价格的变迁 |
| 14 | [6.3 通往 2030 年的几种情景](../../docs/part-6-synthesis/6.3-scenarios.md) | 15 | 四种未来，以及如何察觉它们 |

## 按问题查找

这就是建立本库要回答的九个问题。

| 问题 | 阅读 |
|---|---|
| 模型回答时，时间和钱花在哪里？ | [0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md) · [1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md) · [1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md) · [5.1 从第一性原理看每个词元的成本](../../docs/part-5-economics/5.1-cost-per-token.md) |
| 有哪些技术，每种到底省多少？ | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) · [2.3 前缀缓存与缓存复用](../../docs/part-2-techniques/cards/2.03-prefix-caching.md) · [2.6 量化与数值格式](../../docs/part-2-techniques/cards/2.06-quantization.md) · [2.7 推测解码与多词元预测](../../docs/part-2-techniques/cards/2.07-speculative-decoding.md) |
| 哪些能很好地叠加，哪些互相抵消？ | [2.17 各种技术如何组合](../../docs/part-2-techniques/2.17-how-techniques-combine.md) · [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../../docs/part-2-techniques/case-studies/02-deepseek-inference-system.md) |
| 哪一层最重要：模型、内核、引擎、集群还是芯片？ | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) · [2.19.7 机柜上的 vLLM 与 SGLang：每一步贡献了多少](../../docs/part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) · [3.15 框架比较与选型指南](../../docs/part-3-frameworks/3.15-comparison-guide.md) · [5.1 从第一性原理看每个词元的成本](../../docs/part-5-economics/5.1-cost-per-token.md) |
| 有哪些公司，它们的优势是什么？ | [4.1 市场地图与十二个类别简介](../../docs/part-4-companies/4.01-market-map.md) · [4.5.1 Baseten、Fireworks 与 Together](../../docs/part-4-companies/comparisons/01-baseten-fireworks-together.md) · [4.5.4 私有引擎对开源引擎](../../docs/part-4-companies/comparisons/04-private-vs-open-engines.md) · [4.8 交易](../../docs/part-4-companies/4.08-deals.md) |
| 词元价格为什么跌得这么快，谁还能赚钱？ | [5.2 价格的变迁](../../docs/part-5-economics/5.2-prices.md) · [5.3 利润去了哪里](../../docs/part-5-economics/5.3-margins.md) · [4.6.5 一场价格战](../../docs/part-4-companies/case-studies/05-price-war.md) |
| 这一切如何开始，谁赚到了钱？ | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) · [3.0 推理软件的发展历程](../../docs/part-3-frameworks/3.00-history.md) · [4.0 这个行业如何形成](../../docs/part-4-companies/4.00-history.md) · [4.9 人物与渊源](../../docs/part-4-companies/4.09-people-origins.md) |
| 各引擎是怎么造的，哪个适合哪种任务？ | [3.15 框架比较与选型指南](../../docs/part-3-frameworks/3.15-comparison-guide.md) · [3.1 vLLM](../../docs/part-3-frameworks/deep-dives/3.01-vllm.md) · [3.2 SGLang](../../docs/part-3-frameworks/deep-dives/3.02-sglang.md) · [3.3 NVIDIA TensorRT-LLM](../../docs/part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) |
| 如果 AI 自己就能写高速代码，会怎样？ | [2.16 由 AI 编写的推理软件](../../docs/part-2-techniques/cards/2.16-ai-written-inference.md) · [4.5.4 私有引擎对开源引擎](../../docs/part-4-companies/comparisons/04-private-vs-open-engines.md) · [4.7 大公司的自有团队](../../docs/part-4-companies/4.07-in-house-teams.md) · [6.2 由 AI 编写的优化会改变什么](../../docs/part-6-synthesis/6.2-ai-written-optimization.md) |

## 按你想做的事查找

| 你想 | 阅读 | 然后试试 |
|---|---|---|
| 听懂工程师之间的谈话 | [0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md) · [1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md) · [1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md) · [2.11 调度与缓存感知路由](../../docs/part-2-techniques/cards/2.11-scheduling-routing.md) | [对话指南](../../docs/reference/conversation-guide.md) |
| 判断一条速度宣称 | [0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md) · [1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md) · [3.16 性能的测量与调试](../../docs/part-3-frameworks/3.16-measuring-performance.md) · [2.17 各种技术如何组合](../../docs/part-2-techniques/2.17-how-techniques-combine.md) | [屋顶线浏览器](../../docs/interactive/roofline-explorer.html) |
| 判断一家公司 | [4.2 公司数据库](../../docs/part-4-companies/4.02-database.md) · [4.5.4 私有引擎对开源引擎](../../docs/part-4-companies/comparisons/04-private-vs-open-engines.md) · [5.3 利润去了哪里](../../docs/part-5-economics/5.3-margins.md) · [6.4 一百个尽职调查问题](../../docs/part-6-synthesis/6.4-diligence-questions.md) | [公司数据库](../../docs/database.html) |
| 选择引擎 | [3.15 框架比较与选型指南](../../docs/part-3-frameworks/3.15-comparison-guide.md) · [3.16 性能的测量与调试](../../docs/part-3-frameworks/3.16-measuring-performance.md) · [2.19.8 一个生产团队更换引擎：Superhuman](../../docs/part-2-techniques/case-studies/08-engine-migration.md) | [框架比较浏览器](../../docs/interactive/framework-comparison-explorer.html) |
| 弄懂钱的问题 | [5.1 从第一性原理看每个词元的成本](../../docs/part-5-economics/5.1-cost-per-token.md) · [5.2 价格的变迁](../../docs/part-5-economics/5.2-prices.md) · [5.6 自建、租用还是买词元](../../docs/part-5-economics/5.6-build-rent-buy.md) · [4.6.6 一个客户搬进来，一个客户搬出去](../../docs/part-4-companies/case-studies/06-in-house-and-out.md) | [每词元成本模型](../../docs/interactive/cost-per-token-model.html) |
| 判断 NVIDIA 在软件上的领先 | [3.9 内核与内核语言](../../docs/part-3-frameworks/layers/3.09-kernels.md) · [6.2 由 AI 编写的优化会改变什么](../../docs/part-6-synthesis/6.2-ai-written-optimization.md) · [3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../../docs/part-3-frameworks/case-studies/06-rocm-amd.md) · [4.3.14 NVIDIA 的推理软件](../../docs/part-4-companies/deep-dives/nvidia.md) | [框架比较浏览器](../../docs/interactive/framework-comparison-explorer.html) |
| 看它运行 | [3.17 自己动手写一个微型推理引擎](../../docs/part-3-frameworks/3.17-tiny-engine.md) · [1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md) · [2.7 推测解码与多词元预测](../../docs/part-2-techniques/cards/2.07-speculative-decoding.md) | [微型引擎](../../labs/tiny-engine/README.md) |

## 开始时可以跳过什么

- 代码摘录。每段代码前面的那句话已经解释了它。
- 证据表。等有人引用其中的数字时再来看。
- 单个公司的深度解析。等某家公司的名字出现时再读那一篇。

不认识的词？查[术语表](../../docs/reference/glossary.md)。

## 相关页面

- [0.1 一页总图](../part-0-start-here/0.1-one-page-map.md) · [术语表](../../docs/reference/glossary.md) · [对话指南](../../docs/reference/conversation-guide.md) · [6.5 一页纸上的九个答案](../part-6-synthesis/6.5-nine-answers.md)
