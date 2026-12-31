# 3.19.4 芯片公司为何把软件送出去：TensorRT-LLM 与 Dynamo

> 仅供参考的中文译文，以[英文原文](../../../docs/part-3-frameworks/case-studies/04-nvidia-opens-software.md)为准。图中文字为英文。

<!-- source: docs/part-3-frameworks/case-studies/04-nvidia-opens-software.md sha256:08126a257998145d -->

**类型：** 案例研究 3.19.4 · **核对日期：** 2026-12-30 · **主要来源：** 源代码和发布说明，等级 A 至 B；NVIDIA 的申报文件、电话会和博文，等级 A 至 D · **阅读时间：** 10 分钟

## 要点

- 2025 年 3 月，NVIDIA 公开了自家引擎原本封闭的核心。一周后，它发布了 Dynamo，一个也能运行对手引擎的免费指挥。
- **它公开了规则，留下了运算。** 规划者的代码人人可读，为芯片编译好的程序则不能读。
- 一年后，它的付费容器去掉了 NVIDIA 的引擎，只保留 vLLM。
- 2026 年下半年，NVIDIA 的人对 vLLM 和 SGLang 做了 760 次改动。2024 年全年是七次。
- **按我们的解读，算术比声明更能说明问题。** 一年数据中心销售额的百分之一是 19 亿美元。2024 年底，NVIDIA 的全部软件、服务和支持每年带来 15 亿至 20 亿美元。
- 我们没有找到它说明为什么公开引擎核心。本页的每个动机都注明是对方所说，还是我们的解读。
- *利益冲突说明。* NVIDIA 在 2025 年 11 月承诺向开发 Claude 的 Anthropic [投资最多 100 亿美元](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships)。Anthropic 在 2026 年 11 月上市时，NVIDIA 是合计[买入 260 亿美元](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm)其股份的七家公司之一。本页由 Claude 撰写。

产品见[第 3.3 页](../deep-dives/3.03-tensorrt-llm.md)和[第 3.4 页](../deep-dives/3.04-nvidia-dynamo.md)。

## 机构与工作负载

NVIDIA 出售芯片，也越来越多地出售整个机柜。截至 2026 年 1 月的一年里，其数据中心业务带来 1,937 亿美元。这些芯片中的每一块，都得有软件才能为买家赚钱。

所以这里的工作负载是间接的。NVIDIA 的软件必须让几百万块属于别人的芯片保持忙碌。

## 约束

2023 年，NVIDIA 没有公开其引擎的核心。两年后，有三件事对它不利。

1. **选择它的用户很少。** 我们没有 2025 年初的统计。在 2026 年 8 月的一项研究中，1,821 个公开的 Python 项目使用 vLLM，15 个使用 TensorRT-LLM。人们想要一个可以阅读和修改的引擎，这是我们的解读。
2. **新模型先在别处运行。** 2025 年 1 月 DeepSeek R1 震动市场时，NVIDIA 自己的付费产品在带来这个模型的版本里加入了 SGLang。
3. **每个模型都得编译，** 针对每种芯片和大小各一次，要花几分钟到几小时。

## 他们改了什么

**2025 年 3 月：公开核心。**

![图 1. 什么可以阅读，什么不可以。](../../../docs/assets/svg/gift-closed.svg)

**图 1. 什么可以阅读，什么不可以。** 来源：TensorRT-LLM 的四个版本，2023 至 2026 年，我们的统计。

规划者的源代码在 3 月 11 日到来，夹在一次大改动中，没有任何说明。3 月 22 日，README 里的一行字宣布了这件事。

**同一个月：上一层楼。** Dynamo 把工作分配到许多服务器。它从第一天起就免费，并把 vLLM 和 SGLang 与 NVIDIA 自己的并列为可用引擎。

**2025 年 5 月和 6 月：喂养对手。** NVIDIA 把自己的注意力程序放进开源库 FlashInfer。它的工程师[写明了原因](https://developer.nvidia.com/blog/run-high-performance-llm-inference-kernels-from-nvidia-using-flashinfer/)：“便于集成到 vLLM、SGLang 和自制的推理引擎中”。

![图 2. 从客人到常客。](../../../docs/assets/charts/gift-people.svg)

**图 2. 从客人到常客。** 来源：各项目的 git 历史，2026 年 12 月 30 日，为下限。

**2026 年 3 月：把自家引擎从产品中去掉。** NIM 是 NVIDIA 用于语言模型的容器。当时在正式业务中使用它，每块芯片每年收费 4,500 美元，含支持。约自 2026 年 8 月起，容器是[免费](https://docs.nvidia.com/nim/large-language-models/2.1.8/about-nim-llm/nim-offerings)的，NVIDIA 对支持以及一个更新较慢、更稳定的版本收费。vLLM 从第一个版本起就在里面。

![图 3. 套装还在，引擎换了。](../../../docs/assets/svg/gift-nim.svg)

**图 3. 套装还在，引擎换了。** 来源：NIM 的发布说明，2024 至 2026 年。

2.0.1 版的说明写出一条设计规则：“一个容器，一个后端”。它没有说为什么那一个是 vLLM。此前最后一个版本的说明已很接近答案。对 490 亿参数及以上的模型，NVIDIA “为获得最佳性能”[推荐 vLLM](https://archive.docs.nvidia.com/nim/large-language-models/1.15.0/release-notes.html)。它列出 36 种配置，其中自家引擎完成的工作少于免费的那个，中间值为少 19.5%（我们的统计）。这样的清单只显示输的情形。

## 用到的技术

| 技术 | 现在谁能得到 |
|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 每个引擎，以编译好的程序形式 |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 每个引擎；相关工具是免费的 |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | 免费，随 Dynamo 和 NIXL 库提供 |
| [2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 免费，随 Dynamo 提供 |

## 结果

| 问题 | 证据 | 答案 | 等级 |
|---|---|---|---|
| 用户回到 TensorRT-LLM 了吗？ | 新开的报告：2024 年 1,372 份，2025 年 714 份，2026 年 279 份。报告减少并不等于用户数的统计 | 大概没有 | C |
| 对手的引擎运行 NVIDIA 的内核吗？ | 在 B200 上，vLLM 和 SGLang 默认使用它们（[第 3.9 章](../layers/3.09-kernels.md)） | 是 | A |
| 有人使用 Dynamo 吗？ | 三家大型云提供它或为它写了文档，四家卖家说自己在使用（[第 3.4 页](../deep-dives/3.04-nvidia-dynamo.md)）。我们没有找到收入数字 | 有，多少不清楚 | C |
| 软件赚钱吗？ | 2024 年 11 月为每年 15 亿美元。在后来的六次电话会中，我们没有找到更新的数字 | 很少 | C |

**我们看不到公开引擎赢回用户的迹象。** 它的本意也许就不在此。

## 复算

![图 4. 与它帮助卖出的东西相比，这份礼物很小。](../../../docs/assets/charts/gift-scale.svg)

**图 4. 与它帮助卖出的东西相比，这份礼物很小。** 来源：NVIDIA，截至 2026 年 1 月的年度报告和 2024 年 11 月的电话会。

**第一条路。** 2024 年 11 月，财务主管 Colette Kress 说，软件、服务和支持的年化收入为 15 亿美元，并预计到 2025 年 1 月超过 20 亿美元。与该季度 351 亿美元销售额乘以四相比，15 亿美元是 1.1%。

**从申报文件再看一眼。** 年度报告显示有多少收入来自预付合同：2025 财年约 9 亿美元，2026 财年 15 亿美元，两次都是销售额的 0.7%。它包含硬件支持，又不含一次性入账的软件。这是另一个规模相近的数量，不能证明第一个。

**下面这句话是我们说的。** 如果免费软件能多卖出百分之一的芯片，它带来的收入就大约相当于 2024 年底整个软件业务。今天的软件数字没有公开。我们没有找到 NVIDIA 有谁公开算过这笔账。

对另一条路，申报文件很谦虚。它把 NVIDIA “可能无法卖出任何有意义的独立软件或服务”列为一项风险。

## 未披露的内容

- 2024 年 11 月以来的软件收入，以及其中有多少来自推理。
- 有多少付费许可。
- 为什么在 2025 年 3 月公开核心。
- 为什么选择 vLLM 而不是自家的引擎。

![图 5. 把三栏分开来看。](../../../docs/assets/svg/gift-motives.svg)

**图 5. 把三栏分开来看。** 来源：NVIDIA 的新闻稿、博文、年度报告和电话会，2025 和 2026 年；分组是我们做的。

关于这套逻辑，最清楚的公开表述讲的是模型，而不是引擎。2025 年 5 月，首席执行官 Jensen Huang 对投资者说，在美国平台上调优的热门模型会带来使用、反馈和改进。年度报告把相反的情形描述为危险：在竞争对手芯片上运行得最好的开放模型，可能减少需求。

## 别人能学什么，学不来什么

**AMD 可以，也在这样做。** 它在 vLLM 中的人比 NVIDIA 还多，半年里是 165 个名字对 131 个（`data/calc/vllm_community.csv`）。进展如何，见[案例 3.19.6](06-rocm-amd.md)。

**云可以做到一部分。** Google 和 Amazon 免费提供自家芯片的软件，因为这有助于出租那些芯片。但外部很少有人能买到这些芯片，所以这份礼物触及的程序更少。

**软件公司做不到。** 它没有能把钱赚回来的芯片。所以围绕 vLLM 和 SGLang 的公司 Inferact 和 RadixArk，必须留下一些东西来卖。

**按我们的解读，上一层楼是它自由的选择。** 引擎装满一台服务器，而当时已有三个不错的免费引擎。集群还没有主人。而且，把一个模型分散到整个机柜的程序让机柜变得有用，而机柜是 NVIDIA 最贵的产品。也有一个反例：2026 年 12 月 1 日，NVIDIA 和 Cerebras 宣布了一套系统，由 Dynamo 同时指挥两者，NVIDIA 的芯片读取，Cerebras 的芯片写出。

## 启示

**要问送礼的人卖什么。** 芯片厂商的免费软件，只要在该厂商的芯片上运行得最好，就是诚实的。当它不再有助于卖芯片时，也可能被放弃。TensorRT-LLM 的编译器和 Dynamo 的缓存管理器都在几个月内遭遇了这种命运。

对用户来说这意味着：收下礼物，并查清离开有多难。开放接口后面的内核容易离开，整个引擎则不然。

半导体行业最接近的类比是代工厂免费赠送设计套件以赢得晶圆订单。这个类比在适用范围上不成立：设计套件只适合一家代工厂，而这些内核如今位于也能在 AMD 芯片上运行的引擎里。

## 相关页面

- [3.3 NVIDIA TensorRT-LLM](../deep-dives/3.03-tensorrt-llm.md) 与 [3.4 NVIDIA Dynamo](../deep-dives/3.04-nvidia-dynamo.md)
- [3.9 内核与内核语言](../layers/3.09-kernels.md)
- [3.19.3 守着大门，屋里已空：Hugging Face 的 TGI](03-tgi-maintenance.md)

## 来源（保留原文）

- [A] TensorRT-LLM source code at versions 0.5.0, 0.18.2, 0.19.0 and 1.3.0; counts in `data/calc/case_counts.csv` and `nvidia_people.csv`
- [A] NVIDIA, annual report (10-K) for the year to 25 January 2026
- [B] NVIDIA, release notes of NIM for language models, versions 1.0 to 2.1
- [C] NVIDIA, earnings call (2024-11-20). <https://www.fool.com/earnings/call-transcripts/2024/11/20/nvidia-nvda-q3-2025-earnings-call-transcript/>
- [C] NVIDIA (2025-06-13). Kernels in FlashInfer. <https://developer.nvidia.com/blog/run-high-performance-llm-inference-kernels-from-nvidia-using-flashinfer/>
