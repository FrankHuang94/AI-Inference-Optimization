# 2.18.3 FlashAttention

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/03-flashattention.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/03-flashattention.md sha256:c0c3081a5e0a626f -->

**类型：** 突破故事 2.18.3 · **核对日期：** 2026-12-30 · **Mechanism：** [卡片 2.1](../cards/2.01-kernels-compilers-graph.md) · **阅读时间：** 9 分钟

> **一句话概括：** 2022 年 5 月，以两位博士生为核心的一个团队，靠少搬数据而不是少做计算，让注意力快了好几倍，而且不改变答案。

## 此前的问题

*注意力*把一段文字中的每个词与其他每个词比较。1,024 个词，每个头就是一张有一百万个得分的表。芯片算得很快，但它把这张表写到大内存里，再读回来，一遍又一遍。64 段这样的文字，每段 16 个头，一步训练就这样搬运了 **40 GB**。新方法搬运 4.4 GB。

NVIDIA A100 有两种内存。大的每秒搬运 1.5 TB。芯片上极小的那块每秒搬运 19 TB。通常的软件用的是慢的那种。

## 谁解决了它

斯坦福的博士生 **Tri Dao** 和 **Daniel Y. Fu**，同校的 **Stefano Ermon** 和 **Christopher Ré**，以及布法罗大学的 **Atri Rudra**。[论文](https://arxiv.org/abs/2205.14135)于 2022 年 5 月 27 日发表，附有可用的代码。

他们先试过另一条路。七个月前，五人中的三人发表了 [Scatterbrain](https://arxiv.org/abs/2110.15343)，一种*近似*计算注意力的方法。在 2023 年的一期[播客](https://www.latent.space/p/flashattention)里，Dao 讲述了转变的原因。训练大模型的人并不使用这类方法，因为它们计算得更少，却没有更快，“这在当时让我很意外”。Dao 说，与系统工程师的长谈促成了方向的改变。

## 洞见

![图 1. 同样的答案，搬运少得多。](../../../docs/assets/svg/flash-before-after.svg)

**图 1. 同样的答案，搬运少得多。** 来源：FlashAttention 论文，2022 年 5 月，经简化。

**数搬动的字节，而不是数运算。** 把表切成装得进那块极小内存的小块。做完一块，留下一个简短的累计结果，然后把这块丢掉。完整的表从不写下来。这种方法做的运算甚至还*多*一点。

## 别人为何没想到

![图 2. 两个阵营，各握有一半答案。](../../../docs/assets/svg/flash-near-misses.svg)

**图 2. 两个阵营，各握有一半答案。** 来源：论文和代码，2019 至 2022 年；解读由我们做出。

**AI 一方数的是计算量。** 论文说，早先的工作集中在计算量上，往往忽略内存的代价。警告其实早已见诸文字。Google 的一篇[综述](https://arxiv.org/abs/2009.06732)说过，许多“高效”模型按时钟算可能更慢。

**系统一方差了一步。** 工程师懂得把几个步骤合并成一个*内核*，即在芯片上运行的小程序。但注意力中有一步需要一整行得分，大多数人在那里就放弃了。钥匙已经存在四年。2018 年 5 月，两位 NVIDIA 工程师 Maxim Milakov 和 Natalia Gimelshein 展示了如何[一段一段地处理一行](https://arxiv.org/abs/1805.02867)。Dao 坦率地说，“很多想法早就在那里了”。

**工具把它藏了起来。** PyTorch 没有让用户决定使用哪种内存。

捷径并不总是更慢或更差。在论文自己的测试里，有一种比普通注意力快 2.5 倍，但损失了质量。另一种快 2.3 倍，没有损失。FlashAttention 快 2.4 倍，答案完全准确。作者自己在它之上建立的捷径达到 2.8。

## 最初的结果

![图 3. 一篇论文，一种方法，提升从 1.15 到 7.6 倍。](../../../docs/assets/charts/flash-numbers.svg)

**图 3. 一篇论文，一种方法，提升从 1.15 到 7.6 倍。** 来源：FlashAttention，2022 年 5 月，等级 C；PyTorch，2023 年 4 月，等级 D。

五个数字都对，回答的是不同的问题。7.6 是工作中的一步。3.5 是整个训练过程与普通代码相比。与 NVIDIA 最好的代码相比是 1.7。一年后，PyTorch 团队测得 [1.27](https://pytorch.org/blog/accelerating-large-language-models/)。

**这些全都是关于训练的。** 最接近读提示词的，是只做前向计算的注意力步骤。在那里，提升是 2 至 3.4 倍。论文没有给整段提示词计时。对一次*写出*一个词元的答案，第一个版本完全不适用。更旧、更小的芯片 T4 收益较小。这种方法靠那块极小的内存吃饭，而 T4 上这种内存很少。

## 如何传播开来

![图 4. 十个月后进入 PyTorch。在 vLLM 里，先出局，又回来。](../../../docs/assets/svg/flash-timeline.svg)

**图 4. 十个月后进入 PyTorch。在 vLLM 里，先出局，又回来。** 来源：`data/milestones.csv`，2021 至 2026 年。

Dao 曾对一位导师说，代码会比论文更重要。人们第一天就能安装它。一个月后，媒体报道说，有个研究生把一家云公司在行业基准 MLPerf 中的最好训练时间缩短了约十分之一。到 11 月，NVIDIA 在自己创纪录的运行中使用了仿照它的内核。2023 年 3 月，PyTorch 2.0 把它提供给所有人。

OpenAI 在 2025 年 8 月关于其开放模型的报告中点了它的名。

**一个著名的引擎反复过。** vLLM 的代码历史显示了这一点。该项目在 2023 年 3 月 1 日加入 FlashAttention。5 月 5 日，它换用 Meta 的一个库，并在 6 月交付了没有 FlashAttention 的第一个版本。我们没有找到说明的理由。安装说明曾提醒，安装可能要花十分钟。它在 2024 年 3 月的 0.4 版中回归。

![图 5. vLLM 弃用它付出的代价。](../../../docs/assets/charts/flash-writing.svg)

**图 5. vLLM 弃用它付出的代价。** 来源：[Microsoft Research India](https://arxiv.org/abs/2405.04437)，2025 年 1 月版本，等级 C。

## 它淘汰了什么

**大多数近似注意力，持续约三年。** 32,000 词元的文字不再需要捷径。到 2025 年，一百万词元的文字又带来一种新的（[卡片 2.2](../cards/2.02-efficient-attention.md)）。2023 年 6 月的 ChatGLM2 感谢 FlashAttention 让它从 2,000 词元扩展到 32,000。

**vLLM 自己的第一个内核**，名为 PagedAttention，在 2026 年 7 月被删除。[那个故事](04-pagedattention.md)讲述了它的*想法*为什么留了下来。

## 谁赚到了钱

![图 6. 代码免费，身边仍有一家公司。](../../../docs/assets/svg/flash-money.svg)

**图 6. 代码免费，身边仍有一家公司。** 来源：公司博文和`data/funding.csv`，2023 至 2026 年。

代码是免费的。AI 模型云 **Together AI** 的创始人中有 Christopher Ré。第 2 版发布当天，Dao 加入该公司任首席科学家。公司称这篇论文是其[内核团队](https://together.ai/blog/inside-the-together-ai-kernels-team)的基石，但从未把收入数字与它挂钩。Dao 还列出 15 家自己担任顾问或投资人的公司，并请读者默认其中存在经济利益。

**NVIDIA** 不花钱就受益。每个版本都让它的芯片更快，它还把这个想法做进了自己的库。

## 后来被什么取代或改进

每款新芯片都需要新版本：2024 年 7 月的第三版针对 H100，2026 年 3 月的第四版针对 B200。[卡片 2.1](../cards/2.01-kernels-compilers-graph.md)解释了它们。

与其说它被取代，不如说它被吸收。在今天的引擎里，它是三四个内核之一，由软件按芯片来选。在 B200 上，vLLM 先试 NVIDIA 的库，再试 FlashAttention。2026 年 9 月，Meta 展示了一个工具，能根据简短的描述写出同等水平的内核。两位学生亲手学会的手艺，正在变成软件的工作。

## 与半导体的类比

自 1980 年代以来，数学库就把工作切成小块，使每一块都装得进处理器的缓存。FlashAttention 把这个习惯带到了 AI 芯片上。

它有一处不成立：普通的缓存自己决定留下什么。在这些芯片上，由程序员一行一行地决定。所以这件事需要专家，每款新芯片都得重做一遍。

## 相关页面

- [2.1 内核、编译器与图优化](../cards/2.01-kernels-compilers-graph.md)
- [1.2 内存、带宽与屋顶线](../../part-1-foundations/1.2-memory-bandwidth-roofline.md)
- [2.18.4 PagedAttention 与 vLLM 的诞生](04-pagedattention.md)
- [2.18.12 会写推理代码的 AI 系统](12-ai-written-code.md)

## 来源（保留原文）

- [B] Dao, Fu, Ermon, Rudra and Ré (2022-05-27). FlashAttention. <https://arxiv.org/abs/2205.14135>
- [B] Chen et al. (2021-10-28). Scatterbrain. <https://arxiv.org/abs/2110.15343>
- [C] Dao, podcast (2023-07-26). <https://www.latent.space/p/flashattention>
- [D] PyTorch (2023-04-19). <https://pytorch.org/blog/accelerating-large-language-models/>
- [B] Prabhu et al. (2024-05). vAttention. <https://arxiv.org/abs/2405.04437>
- [C] Together AI (2026-04-01). <https://together.ai/blog/inside-the-together-ai-kernels-team>
