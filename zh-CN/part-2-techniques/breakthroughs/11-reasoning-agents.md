# 2.18.11 推理型模型与智能体

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/11-reasoning-agents.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/11-reasoning-agents.md sha256:ce125f233684d6a8 -->

**类型：** 突破故事 2.18.11 · **核对日期：** 2026-12-30 · **Mechanism：** [卡片 2.15](../cards/2.15-structured-output-agents.md)和[第 1.5 页](../../part-1-foundations/1.5-workloads.md) · **阅读时间：** 9 分钟

> **一句话概括：** 2024 年，模型学会了先思考再回答；2025 年，学会了行动；每走一步，服务的瓶颈都移到另一侧。

> 本页作者的开发者 Anthropic 出售的产品和模型，在这个故事里出现过。图 4 中的智能体流量来自它的 Claude Code。

## 此前的问题

聊天模型立刻作答。在 Microsoft 2023 年的流量里，中位数的回答有 129 词元。回答有多好，在模型训练完成那天就定了。想要更好的答案，通常的办法是更大的模型。

而更大的模型在推理上并没有好多少。在一项面向中学生的数学竞赛上，GPT-4o 解出 **12%** 的题目。

## 谁解决了它

**写下步骤。** Google 的 Jason Wei、Denny Zhou 及其同事在 [2022 年 1 月](https://arxiv.org/abs/2201.11903)证明，如果提示词里带有解题示例，大模型能解出更多题目。他们称之为*思维链*。两个月前，Google 和麻省理工学院的 Maxwell Nye 等人训练了会使用[草稿纸](https://arxiv.org/abs/2112.00114)的模型。

**用步骤来训练。** 2022 年 3 月，斯坦福的一个团队让模型从自己正确的解答中学习。OpenAI 的 o1 把这个想法变成了产品。它的三位负责人曾参与更早的一篇 OpenAI 论文，让模型写出许多答案再选最好的。

**让它行动。** 2022 年 10 月来自普林斯顿和 Google 的 ReAct 把思考与工具结合起来。2024 年 5 月来自普林斯顿的 SWE-agent 给了模型一张修理软件的工作台。

## 洞见

![图 1. 从一次回答到一个循环。](../../../docs/assets/svg/think-before-after.svg)

**图 1. 从一次回答到一个循环。** 来源：示意图；流量为 2023 年的。

**质量可以在回答的那一刻买到。** 让模型在定稿之前写得更久，它就会变得更好。计算从训练这一次性成本，移到了每个问题的成本上。

第二个洞见属于智能体。**模型不必知道，它可以去看。** 它打开文件，运行测试，读取错误，然后再试。

## 别人为何没想到

**在当时的模型上，它有害无益。** 2022 年的论文报告说，写出步骤让大多数不到 100 亿权重的模型变得更差。只有接近 1,000 亿时才出现收益。很少有人能试用那样的模型。

**已发表的测试令人沮丧。** 在 o1 之前五周，伯克利和 Google DeepMind 的一篇论文指出，早先的工作大多得到[负面的结果](https://arxiv.org/abs/2408.03314)。

**试一次就算，是当时的习惯，** 这是我们的解读。用户和开发者问一次，得到什么就用什么。

**甚至在 OpenAI 内部也有争议。** 做过每一步都先思考的扑克程序的 Noam Brown [说](https://www.latent.space/p/noam-brown)，2023 年末已有明显的苗头，但把资源投到那里是有争议的。

## 最初的结果

![图 2. 一次大跃进，然后为剩下的部分付出一千倍的工作。](../../../docs/assets/charts/think-tries.svg)

**图 2. 一次大跃进，然后为剩下的部分付出一千倍的工作。** 来源：[OpenAI](https://openai.com/index/learning-to-reason-with-llms/)，2024 年 9 月，等级 D。

从 12% 到 74% 的跃进改变了这个领域。OpenAI 没有说明用了多少隐藏词元、花了多久或多少钱。最后 19 分需要尝试一千次。

**局限在五周前就已印出。** Snell 及其同事的论文发现，在简单和中等的问题上，多思考可以胜过一个大 14 倍的模型。在最难的问题上帮助很小。而写得非常多的繁忙服务，往往用更大的模型更划算。

**DeepSeek 展示了配方。** 它在 [2025 年 1 月](https://arxiv.org/abs/2501.12948v1)的试验模型 R1-Zero，在训练过程中于同一项竞赛上从 16% 提高到 71%。论文后来的版本印的是 78%。它的答案自行变长，没有人要求。权重是免费的。

## 如何传播开来

![图 3. 从一个提示词技巧，到占一个市场平台的大部分词元，用了四年。](../../../docs/assets/svg/think-timeline.svg)

**图 3. 从一个提示词技巧，到占一个市场平台的大部分词元，用了四年。** 来源：`data/milestones.csv`，2021 至 2026 年。

**阿里巴巴最先公开权重**，比 R1 早 53 天。登上头条的是 R1。2025 年 1 月 27 日，NVIDIA 一天之内市值下跌 17%，约 5,900 亿美元。

让投资者受惊的数字，是 560 万美元的训练成本。它不在 R1 的论文里，而在已经公开一个月的 [V3](https://arxiv.org/abs/2412.19437) 报告中。它只涵盖最后一次训练，报告里也是这么写的。

**智能体来自给程序员的工具。** 据其创造者[回忆](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built)，Claude Code 起初是终端里的一个玩具，能说出正在播放什么音乐。得到文件的访问权之后，它开始自己探索代码。

**瓶颈移动了两次。**

![图 4. 推理让答案变长，智能体让提示词变长。](../../../docs/assets/charts/think-lengths.svg)

**图 4. 推理让答案变长，智能体让提示词变长。** 来源：三项流量研究，2023 至 2026 年，见 `data/workloads.csv`。智能体的数字是五项研究中最高的。其中最大的一项，即 GitHub Copilot 的研究，得到读入 68,000、写出 247。

首先，*写出*成了问题。在这两项研究中，推理型模型写的约为聊天模型的 13 倍。然后智能体把长答案切成许多短答案，中间夹着工具调用。每次调用都重发全部历史。于是问题又回到*读取*，以及存储读过的内容。

## 它淘汰了什么

![图 5. 有些技术变得至关重要，有些失去了意义。](../../../docs/assets/svg/think-winners.svg)

**图 5. 有些技术变得至关重要，有些失去了意义。** 来源：卡片 2.3、2.7、2.11 和 2.12；SWE-agent，2024 年 5 月。

**事先取来合适的文件**曾是让模型看到代码的标准做法。GPT-4 Turbo 用它解决了 1.3% 的[真实软件缺陷](https://arxiv.org/abs/2405.15793)，用工作台则是 12.5%。用 Anthropic 的模型 Claude 3 Opus 时，两个数字是 3.8% 和 10.5%。工作台处理每个缺陷的花费更高。

**按平均聊天来配置服务**的做法也结束了。

大模型*没有*过时。2024 年的那条局限仍然成立：多思考不能代替模型缺少的知识。

## 谁赚到了钱

![图 6. 思考按词元出售，隐藏的思考也算在账单里。](../../../docs/assets/svg/think-money.svg)

**图 6. 思考按词元出售，隐藏的思考也算在账单里。** 来源：价格页和公司声明，2024 至 2026 年，等级 C 和 D。

OpenAI 对 o1 每百万词元收 60 美元，隐藏的思考也计入。DeepSeek 对 R1 收 2.19 美元，便宜 27 倍。

**NVIDIA** 把这次冲击变成了论据。在最糟糕的那天过去七周后，它的首席执行官说，世界需要的计算“轻易就是”预期的 100 倍。附带的算式是 10 倍的词元乘以 10 倍的速度。这是卖家给出的整数（等级 D）。

**编程工具的厂商**随后增长最快。[Claude Code](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) 和 [Cursor](https://cursor.com/blog/series-d) 给出的是年化收入，即把一小段时间放大到一年，依据公司自己的说法。没有人直接从思维链赚到钱。它是一篇论文。

## 后来被什么取代或改进

- **按剂量思考。** 买家现在可以选择强度。对 Anthropic 的 Claude Opus 5.6，低强度时答案的第一个词在 10 秒后出现，最高强度时在 163 秒后（[独立测试](https://artificialanalysis.ai/models/claude-opus-5-6)，2026 年 12 月 29 日）。
- **以智能体为主要场景。** 在一个大型市场平台上，它们占词元的 79%。
- **调度整个会话。** 引擎开始为工具运行时的停顿做规划。

## 与半导体的类比

一个小的运算单元用许多个时钟周期，可以完成一个大单元一次完成的工作。设计者称之为以面积换时间。o1 就是被反复使用的小单元。

它在确定性上不成立。慢的电路给出完全相同的结果。思考更久的模型仍然可能出错，而且每多一步，帮助越小。

## 相关页面

- [1.5 负载](../../part-1-foundations/1.5-workloads.md)
- [2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../case-studies/06-coding-agent-traffic.md)
- [2.15 结构化输出、工具调用与智能体](../cards/2.15-structured-output-agents.md)
- [2.3 前缀缓存与缓存复用](../cards/2.03-prefix-caching.md)

## 来源（保留原文）

- [B] Wei et al. (2022-01-28). Chain of thought. <https://arxiv.org/abs/2201.11903>
- [D] OpenAI (2024-09-12). Learning to reason. <https://openai.com/index/learning-to-reason-with-llms/>
- [B] Snell et al. (2024-08-06). Test-time compute. <https://arxiv.org/abs/2408.03314>
- [B] DeepSeek-AI (2025-01-22). DeepSeek-R1. <https://arxiv.org/abs/2501.12948>
- [B] Yang et al. (2024-05-06). SWE-agent. <https://arxiv.org/abs/2405.15793>
- [C] The Pragmatic Engineer. How Claude Code is built. <https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built>
