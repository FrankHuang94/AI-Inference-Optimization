# 2.18.9 以缓存为系统的中心

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/09-mooncake.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/09-mooncake.md sha256:f4bcec89f6912cb7 -->

**类型：** 突破故事 2.18.9 · **核对日期：** 2026-12-30 · **Mechanism：** [卡片 2.5](../cards/2.05-kv-cache-offloading.md) · **阅读时间：** 8 分钟

> **一句话概括：** 2024 年 6 月，一家中国聊天公司和一所大学证明，服务系统里最值钱的不是芯片，而是它已经做好的笔记。

## 此前的问题

2024 年 3 月 20 日，聊天助手 Kimi 被用户挤爆。企业客户收到[“引擎过载”](https://m.cls.cn/detail/1626146)的错误，第二天应用宕机（新闻报道，等级 E）。它的开发者月之暗面无法很快弄到更多芯片。

很多工作做了两遍。模型边读边记笔记，即 [KV 缓存](../../part-1-foundations/1.3-kv-cache.md)。当用户带着同一份长文档回来时，这些笔记本可以省去几乎全部读取。但它们已经没了，或者躺在另一台服务器上。公司公布了 Kimi 一小时的聊天记录，约为 16 台服务器的负载。它的笔记**大约半小时**就会填满其中每一台的内存，之后旧笔记就会丢失。

## 谁解决了它

2024 年 6 月 24 日的[论文](https://arxiv.org/abs/2407.00079)来自月之暗面和北京的清华大学。Ruoyu Qin 在月之暗面实习期间完成了部分工作。Xinran Xu 在那里负责工程。大学一方是 Mingxing Zhang、Yongwei Wu 和 Weimin Zheng。

背景很重要。Zhang 的领域不是 AI，而是[计算机之间共享的内存](https://madsys.cs.tsinghua.edu.cn/author/mingxing-zhang/)。在内存专家眼里，满屋子内存闲置的服务器，就是一个没有使用的大仓库。

名字呼应了公司自己的名字。月之暗面指月亮背对地球的一面，而月饼（mooncake）是中秋节吃的点心。

## 洞见

![图 1. 该问笔记在哪里，而不是哪块芯片空着。](../../../docs/assets/svg/center-before-after.svg)

**图 1. 该问笔记在哪里，而不是哪块芯片空着。** 来源：示意图，依据 Mooncake 论文，2024 年 6 月。

通常的问题是：哪块芯片空着？新的问题是：**笔记在哪里，哪块芯片能最快拿到它们？**

由此得出两点。所有服务器的闲置内存变成*一个*仓库。调度器则把取回、等待和读取其余部分的时间相加，选总和最小的。后来的一个标题把它说成一笔交易：[“以更多存储换更少计算”](https://www.usenix.org/system/files/fast25-qin.pdf)。

## 别人为何没想到

![图 2. 每个人都握有一块拼图。](../../../docs/assets/svg/center-near-misses.svg)

**图 2. 每个人都握有一块拼图。** 来源：arXiv 上的首个版本，2023 和 2024 年；解读由我们做出。

**他们以为网络太慢。** 后来的 Mooncake 论文就是这样评价更早的系统的。它们把笔记留在一台服务器内部，因为它们假设所需的网络速度会[“高得离谱”](https://www.usenix.org/system/files/fast25-qin.pdf)。论文算了这笔账。对八块较旧芯片上的 700 亿权重模型，大约每秒 6 GB 以上，取回就胜过重读。而那些服务器的网络是 100。

**他们的测试只用一台机器。** 在一台机器上，没有人会注意到笔记放错了服务器。

**而且时机已经成熟。** 华为云及其伙伴的 MemServe [晚一天](https://arxiv.org/abs/2406.17565)出现，并宣称首次把共享笔记与分离部署结合起来。所以有这个想法的不止 Mooncake。它拥有的是 Kimi：一项确实需要它的大型线上服务。

## 最初的结果

论文的标题数字是请求数“最多增加 525%”。这个数字是模拟得出的，针对一种文字长度。在按真实到达时间的回放中，约 100% 的请求跟上了节奏，旧引擎为 57%。这就是公布的 **75%**（两者均为等级 C）。测试使用了*假模型*，论文没有说明它的权重是什么。[案例 2.19.3](../case-studies/03-moonshot-mooncake.md) 拆解了这些数字，并讲述线上使用中出了什么问题。

## 如何传播开来

![图 3. 从拥挤的聊天服务到标准部件，用了两年。](../../../docs/assets/svg/center-timeline.svg)

**图 3. 从拥挤的聊天服务到标准部件，用了两年。** 来源：`data/milestones.csv`，2024 至 2026 年。

下一家做类似事情的大型服务走了另一条路。论文发表六周后，DeepSeek 把每个客户的笔记都存到[硬盘](https://api-docs.deepseek.com/news/news0802/)上，对见过的文字收十分之一的价格。我们没有找到把两者联系起来的来源。

代码分两部分发布：传输软件在 2024 年 11 月，存储库本身在 2025 年 3 月。其间，论文在关于*存储*的会议 FAST 上获得最佳论文奖。SGLang 在 14 个月后可以使用共享存储库，vLLM 在 23 个月后正式支持。NVIDIA 的集群软件 Dynamo 把 Mooncake 列为给它启发的工作之一。

开发者也变了。2026 年 11 月，该项目[列出四位维护者](https://raw.githubusercontent.com/kvcache-ai/Mooncake/db57dc1e89ef45dda2dc1dc7791e4f6f9d95cf6a/MAINTAINERS.md)：两位来自阿里云，一位是论文作者，一位来自下文介绍的趋境科技（Approaching.AI）。没有一位来自月之暗面。

## 它淘汰了什么

**粘性服务器。** 以前，想保留笔记的服务必须把每个用户送回同一台服务器，这就把用户绑在了繁忙的机器上。有了一个共同的仓库，任何服务器都行。

它并没有处处消除这个习惯。月之暗面自己最新的系统又把每个会话绑到一个*集群*，因为集群之间的连接很慢。旧规则在更高一级回来了。

## 谁赚到了钱

![图 4. 这个想法通过两位作者参与创立的公司赚到了钱。](../../../docs/assets/svg/center-money.svg)

**图 4. 这个想法通过两位作者参与创立的公司赚到了钱。** 来源：公司声明，2025 和 2026 年，等级 D。

月之暗面多处理了请求，并从 2024 年 7 月 1 日起向自己的客户出售缓存文字。我们没有找到许可费。最清楚的生意是北京的**趋境科技**。两位作者 Mingxing Zhang 和 Yongwei Wu [参与创立了它](https://www.qbitai.com/2026/07/448820.html)，第三位 Weimin Zheng 是它的顾问。它为其他公司运行大型开放模型，并在 [2026 年 7 月](https://www.qbitai.com/2026/07/448820.html)说，六个月内融资超过 10 亿元人民币（公司声明，等级 D）。

**Tensormesh** 出自芝加哥的平行项目 LMCache，而不是出自 Mooncake。我们没有找到出售 Mooncake 本身的公司。

## 后来被什么取代或改进

![图 5. 更小的笔记，让大仓库不那么紧迫。](../../../docs/assets/charts/center-smaller.svg)

**图 5. 更小的笔记，让大仓库不那么紧迫。** 来源：Mooncake 论文；`data/models.csv`，2026 年 12 月。

**模型厂商缩小了笔记。** 曾经需要 16 台服务器的那部分会增长的笔记，用 Kimi 2026 年 12 月的模型，如今一台就装得下。但该模型还为每段存储的聊天保留一张固定的表。把表算进去，我们估计是三台。DeepSeek 最新的模型把笔记的长期部分直接送到硬盘，短期部分则留在所有服务器共享的[普通内存池](https://arxiv.org/abs/2609.19969)里。

**新的设计也打破了简单的规则。** 有些模型保留不断更新的摘要，无法退回到更早的位置（[卡片 2.2](../cards/2.02-efficient-attention.md)）。对它们来说，如果没有保存副本，“相同的开头，相同的笔记”就不再成立。

想法本身赢了。如今每个主要引擎和集群工具都会问笔记在哪里。

## 与半导体的类比

想象由许多处理器核心共享的缓存。任何地方命中，都省去一趟慢速往返，而只有总线足够快时才划算。这里也是如此：网络必须胜过运算。

它有一处不成立。核心找不到的东西，无法重新计算。模型却总可以把文字重读一遍。所以仓库必须比芯片更快，否则没有人会用它。

## 相关页面

- [3.6 LMCache、Mooncake Store 与缓存层](../../../docs/part-3-frameworks/deep-dives/3.06-cache-layer.md): Mooncake Store 与 LMCache today
- [2.19.3 月之暗面：围绕内存构建的聊天服务](../case-studies/03-moonshot-mooncake.md), with the numbers rebuilt
- [2.5 KV 缓存卸载与存储分层](../cards/2.05-kv-cache-offloading.md)
- [2.11 调度与缓存感知路由](../cards/2.11-scheduling-routing.md)
- [2.18.7 RadixAttention 与缓存词元的价格](07-radixattention.md)

## 来源（保留原文）

- [B] Qin et al. (2024-06-24). Mooncake. <https://arxiv.org/abs/2407.00079>
- [B] Qin et al. (2025-02-25). Mooncake at FAST 2025. <https://www.usenix.org/system/files/fast25-qin.pdf>
- [B] Hu et al. (2024-06-25). MemServe. <https://arxiv.org/abs/2406.17565>
- [B] AttentionStore (2024-03-23). <https://arxiv.org/abs/2403.19708>
- [D] Approaching.AI (2026-07-13), press report. <https://www.qbitai.com/2026/07/448820.html>
