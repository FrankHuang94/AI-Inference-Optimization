# 2.18.5 推测解码：从最初的论文到多词元预测

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/05-speculative-decoding.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/05-speculative-decoding.md sha256:63c4989c1f540cca -->

**类型：** 突破故事 2.18.5 · **核对日期：** 2026-12-30 · **Mechanism：** [卡片 2.7](../cards/2.07-speculative-decoding.md) · **阅读时间：** 8 分钟

> **一句话概括：** 一种在写一个词的时间里写出好几个词的办法，2018 年连同开源代码一起发表，沉寂了四年几乎无人使用，如今已内置于最大的模型中。

## 此前的问题

语言模型一次写一个词，每写一个都得从内存读出全部权重。Google 后来写道，对大模型来说，这可能意味着[“每个词要读 1 TB 的数据”](https://research.google/blog/looking-back-at-speculative-decoding/)。芯片把时间花在等待上，而不是计算上。

更多芯片几乎没有帮助。下一个词取决于上一个，所以这些词不能并排写。

## 谁解决了它

![图 1. 一个想法，由三群人分三块找到。](../../../docs/assets/svg/guess-three.svg)

**图 1. 一个想法，由三群人分三块找到。** 来源：arXiv 上的首个版本，2018 至 2022 年。

**2018 年。** 伯克利的 Mitchell Stern 在 Google Brain 实习期间，与 Transformer 的两位作者 Noam Shazeer 和 Jakob Uszkoreit 合作。他们的[论文](https://arxiv.org/abs/1811.03115)让翻译的写出快了三倍。一个月后，代码进入一个开源库。

**2021 和 2022 年。** 北京大学和 Microsoft 的 Xin Sun、Heming Xia 和 Tao Ge。他们想在你打字时就完成语法纠正。

**2022 年。** Google 的 Yaniv Leviathan、Matan Kalman 和 Yossi Matias。他们做过会打电话的助手 *Duplex*。2018 年关于它的一篇博文说，当回答不能等待时，系统使用[“更快的近似”](https://research.google/blog/google-duplex-an-ai-system-for-accomplishing-real-world-tasks-over-the-phone/)。我们没有找到把两者联系起来的来源。作者自己提到的是另一个榜样：凭猜测提前运行的处理器。

**2023 年。** DeepMind 的 Charlie Chen 及其同事独立发现了同样的规则，晚两个月发表。

## 洞见

![图 2. 检查几个词的花费，与写一个词差不多。](../../../docs/assets/svg/guess-before-after.svg)

**图 2. 检查几个词的花费，与写一个词差不多。** 来源：示意图，依据 Leviathan 等人，2022 年 11 月。

**检查比写便宜。** 如果有人递给模型五个词，它可以一次运行就检查全部五个。内存只读一遍，而不是五遍。那就让一个又小又快的猜测器跑在前面。

最后一块拼图是那条*精确的规则*。模型按概率随机选词。2022 年的规则说明了何时保留一个猜测、否则该写什么，使最终文字的概率完全不变。有了它，就不需要训练，连很差的猜测器也不会损害答案。

## 别人为何没想到

它就在他们自己手里。

![图 3. 早了五年：2018 年那篇论文的被引次数。](../../../docs/assets/charts/guess-citations.svg)

**图 3. 早了五年：2018 年那篇论文的被引次数。** 来源：`data/citations.csv`，2026 年 12 月读取。

**Google 的第二篇论文没有引用第一篇。** 2022 年那项工作的首个版本只提到语法论文，没有提到 Google Brain 2018 年的工作。它在 2023 年 5 月的第二版中才补上。

**它要求作出牺牲。** 在 2018 年，要得到速度就得重新训练模型，还会损失一些质量。如果不动模型，每次运行平均保留不到两个词。

**收益看起来很小。** 第二群人后来写道，不大的加速让这种方法沉寂了好几年。

**甚至在 2023 年 9 月**，著名变体 Medusa 背后的团队还[指出](https://www.together.ai/blog/medusa)这种方法没有得到广泛使用，并称 2018 年的论文是“被低估的瑰宝”。

我们的解读，未经证明：2018 年的模型很小，痛苦也很小。

## 最初的结果

Google 的测试在一块芯片上、为一个用户运行 110 亿权重的模型。十二种设置给出 **1.4 至 3.4 倍**。当模型总是取首选词时，是 1.7 至 3.4 倍。当它按概率选词时（即需要新规则的情形），是 1.4 至 2.6 倍。DeepMind 在 16 块芯片上用 700 亿权重，得到 1.9 至 2.5 倍。两者都是等级 C，因为缺少条件。

陷阱就印在同一篇论文里。当没有富余的计算能力时，这种方法[没有帮助](https://arxiv.org/abs/2211.17192)。繁忙的服务器就没有富余。对一种较新猜测器的外部测试，在一块 H100 上同时处理 128 个请求，得到 1.2 倍（[卡片 2.7](../cards/2.07-speculative-decoding.md)，等级 A）。

## 如何传播开来

![图 4. 安静了四年，然后约两年内进入大多数引擎。](../../../docs/assets/svg/guess-timeline.svg)

**图 4. 安静了四年，然后约两年内进入大多数引擎。** 来源：`data/milestones.csv`，2018 至 2026 年。

**哪个产品最先用上它？** 没有人能说清。2024 年 12 月，Google 写道，它已在多个产品中使用，没有给出日期。我们找到的第一个有日期、并点明方法的服务是 Together AI 在 2023 年 11 月推出的。

**然后来了一个转折。** 2024 年 4 月，Meta 训练了一个[一次预测几个词](https://arxiv.org/abs/2404.19737)的模型。目的是让模型更*聪明*，速度只是附带的。2024 年 12 月的 DeepSeek V3 对其内置猜测器也是同样的说法：它[“主要旨在提升模型的性能”](https://arxiv.org/abs/2412.19437)。2018 年的技巧以训练方法的面目回归，速度则是白送的。

## 它淘汰了什么

**用质量换速度。** 2018 年流行的是一次写出所有词、错误更多的模型。2018 年的论文就与它们作了比较。后来几乎没有大型文字模型走那条路。

**在已完成的模型上加装附加头**，如 Medusa。vLLM 在 2026 年 10 月[移除了它们](../cards/2.07-speculative-decoding.md)。如今模型自带猜测器。

## 谁赚到了钱

![图 5. 想法的作者，并不是从中赚钱的人。](../../../docs/assets/svg/guess-money.svg)

**图 5. 想法的作者，并不是从中赚钱的人。** 来源：公司博文，2023 至 2026 年，等级 D。

我们没有发现 2018 至 2022 年那些论文的作者直接从这个想法赚到钱的迹象。今天最清楚的生意是**快速档**。小米对快速版收十倍的正常价格，并说更早的版本使用了猜测。OpenAI、Anthropic（本页作者的开发者）、月之暗面和 Fireworks 收两到四倍。它们的价格页没有说明如何达到这样的速度。

## 后来被什么取代或改进

- **更好的猜测器。** 新的猜测器一次提出一整块词（[卡片 2.7](../cards/2.07-speculative-decoding.md)）。
- **按负载猜测。** 服务器清闲时引擎多猜，满载时停止。
- **以输入作为猜测器，** 适用于大部分是抄写的文字。[案例 2.19.4](../case-studies/04-cursor-fireworks-speculative-edits.md)讲述它如何获胜，以及为什么今天不那么需要它了。

## 与半导体的类比

这是作者自己点明的灵感来源。处理器猜测程序会往哪边走，并提前干活。猜错了，就把做过的丢掉。

它在“谁付钱”上不成立。在处理器里，提前干活的单元本来就会闲着。在共享的服务器上，它们属于下一位客户。所以推测解码在一个用户时大放异彩，在人群中则黯然失色。

## 相关页面

- [2.7 推测解码与多词元预测](../cards/2.07-speculative-decoding.md)
- [2.19.4 Cursor 与 Fireworks：旧文件就是猜测](../case-studies/04-cursor-fireworks-speculative-edits.md)
- [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../case-studies/02-deepseek-inference-system.md)
- [2.0 推理是如何变快的：一部历史](../2.00-history.md)

## 来源（保留原文）

- [B] Stern, Shazeer and Uszkoreit (2018-11-07). <https://arxiv.org/abs/1811.03115>
- [B] Leviathan, Kalman and Matias (2022-11-30). <https://arxiv.org/abs/2211.17192>
- [B] Chen et al. (2023-02-02). <https://arxiv.org/abs/2302.01318>
- [C] Google (2024-12-06). Looking back at speculative decoding. <https://research.google/blog/looking-back-at-speculative-decoding/>
- [B] Gloeckle et al. (2024-04-30). <https://arxiv.org/abs/2404.19737>
- [B] DeepSeek-AI (2024-12-27). <https://arxiv.org/abs/2412.19437>
