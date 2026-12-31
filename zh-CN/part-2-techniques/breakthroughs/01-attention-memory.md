# 2.18.1 缩小注意力的内存占用

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/01-attention-memory.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/01-attention-memory.md sha256:d7a6f7fd2a9964b6 -->

**类型：** 突破故事 2.18.1 · **核对日期：** 2026-12-30 · **Mechanism：** [卡片 2.2](../cards/2.02-efficient-attention.md) · **阅读时间：** 8 分钟

> **一句话概括：** 模型写得慢，是因为每写一个词都要重读笔记。先共享笔记，再压缩笔记，最后只在少数几层保存笔记，让它们缩小到百分之一。

## 此前的问题

语言模型一次写一个词元。每写一个，它都通过*注意力*回头看整段文字，由几个*头*各问一个不同的问题。每个头都为每个先前的词元各自保存笔记。这些笔记就是 [KV 缓存](../../part-1-foundations/1.3-kv-cache.md)。

2019 年的一次测试显示了代价。一个小型翻译模型**读完**全部输入需要 **222 毫秒**，之后**每写一个词需要 47 毫秒**。运算微不足道，时间花在从内存取笔记上。

## 谁解决了它

当时在 Google 的 **Noam Shazeer** 独自写了 2019 年 11 月 6 日的[论文](https://arxiv.org/abs/1911.02150)。Shazeer 是 Transformer 的作者之一，而这篇论文降低的正是这种设计的成本。

Google Research 的 **Joshua Ainslie** 及其同事在 2023 年 5 月找到了[折中办法](https://arxiv.org/abs/2305.13245)。Falcon 模型的制作者大约同时独立得出了同样的办法。

**DeepSeek** 在 [2024 年 5 月](https://arxiv.org/abs/2405.04434)走了另一条路。论文把关键想法归功于 Huazuo Gao 和 Wangding Zeng。公司创始人梁文锋在一次[采访](https://www.chinatalk.media/p/deepseek-ceo-interview-with-chinas)中说，一位年轻研究员梳理了注意力设计的演变，想找一个替代方案，随后一个团队为此工作了几个月。

## 洞见

![图 1. 许多问题并不需要许多套笔记。](../../../docs/assets/svg/mem-before-after.svg)

**图 1. 许多问题并不需要许多套笔记。** 来源：Shazeer，2019 年 11 月。

**2019 年：共享。** 各个头需要的是不同的*问题*，并不需要不同的*笔记*。让它们都读同一套。有八个头时，笔记缩小到八分之一，每一步用时 3.9 毫秒，而不是 47。

**2023 年：分组共享。** 所有头共用一套可能损害质量。每四个或八个头共用一套，能保住大部分收益和几乎全部质量。

**2024 年：压缩。** 不让头共享，而是存一份简短的摘要，每个头都能以自己的方式展开它。DeepSeek 称之为*潜在注意力*。

## 别人为何没想到

论文是公开的。27 个月里，我们没有找到使用它的大模型。没有人写下原因。后来的论文和代码显示出四个障碍。说它们解释了这段延迟，是我们的解读。

**文字短时，它几乎无关紧要。** Google 自己的工程师在 [2022 年](https://arxiv.org/abs/2211.05102)写道，在一项基准中看不出收益，因为文字太短。

**在许多芯片上，节省消失了。** 大模型按头切分到各芯片。只有一套共享笔记时没有东西可切，所以每块芯片都保留一份副本。

![图 2. 在许多芯片上节省消失了，直到工作被重新划分。](../../../docs/assets/charts/mem-split.svg)

**图 2. 在许多芯片上节省消失了，直到工作被重新划分。** 来源：Pope 等人，2022 年 11 月，等级 C。

**对质量损失没有共识。**

![图 3. 四家厂商，四个答案。](../../../docs/assets/charts/mem-quality.svg)

**图 3. 四家厂商，四个答案。** 来源：四篇论文，2019 至 2024 年，等级 C。

Google 的首次测试发现很小的损失，AlphaCode 没有发现，Meta 发现明显的损失，DeepSeek 发现很大的损失。我们的解读是：测试越难、共享的那套越小，损失越大。

**软件还没有准备好。** 2023 年 7 月，出售模型使用权的 Fireworks 写道，在公开的引擎里[“很难找到”](https://fireworks.ai/blog/multi-query-attention-is-all-you-need)快速的版本。代码证实了这一点。2024 年 1 月的 vLLM 0.3 在读提示词之前，仍把共享的笔记复制给每个头。

## 最初的结果

| 数字 | 是什么 | 等级 |
|---|---|---|
| 写出快 **12 倍**，2019 年 | 一个小模型，同时 1,024 段文字，一块有 8 个核心的 Google TPU v2 板卡。就整项工作而言是 9 倍 | C |
| **12.8 倍**，AlphaCode，2022 年 | 一个为每道题最多尝试一百万个程序的代码模型 | C |
| **缓存少 93%**，DeepSeek-V2，2024 年 | 与它的上一个大模型相比。压缩带来 82%，其余来自以 6 位存储 | C |

关于最后一个数字的提醒：它常被引用为潜在注意力单独的效果（[卡片 2.2](../cards/2.02-efficient-attention.md)）。

## 如何传播开来

![图 4. 两年无人理会，四年成为常见，2024 年再次被压缩。](../../../docs/assets/svg/mem-timeline.svg)

**图 4. 两年无人理会，四年成为常见，2024 年再次被压缩。** 来源：`data/milestones.csv`，2019 至 2026 年。

DeepMind 的 AlphaCode 和 Google 的 PaLM 在 2022 年初使用了它。开放模型在 2023 年跟上：1 月是 SantaCoder，5 月 4 日是有 155 亿权重的 [StarCoder](https://huggingface.co/blog/starcoder)，三周后是有 400 亿权重的 Falcon。

**它最先出现在哪里？** 在写出就是全部成本的地方。DeepMind 的 AlphaCode 抽取大量程序，只留下最好的。写一百万份草稿的模型，对每一毫秒都有切肤之感。

## 它淘汰了什么

每个头一整套笔记的做法。Epoch AI 在 2026 年 12 月统计了[开放模型](../cards/2.02-efficient-attention.md)，新的领先模型没有一个这样做。

## 谁赚到了钱

没有人出售这个想法。我们没有找到许可费，也没有找到以它为基础的公司。**受益的是买家**，通过价格。

DeepSeek-V2 在 2024 年 5 月上市，每百万词元读入 1 元，写出 2 元。十五天后，阿里巴巴把一项价格下调 [97%](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray)（新闻报道，等级 E）。许多说法把这场价格战归功于潜在注意力。创始人自己的话更笼统：公司在探索新设计的过程中，成本降了下来。V2 还同时用上了[专家](10-giant-moe.md)（每个词元只用其中几块的模块）和 8 位权重。

**清晰的联系出现在 2024 年 8 月。** DeepSeek 把以前见过的文字的价格从 0.14 美元降到 0.014 美元。它的[页面](https://api-docs.deepseek.com/news/news0802/)点名说明了原因：[“DeepSeek V2 中的 MLA 架构”](https://api-docs.deepseek.com/news/news0802/)。小笔记可以存放在便宜的硬盘上。

Shazeer 的人生与巨额资金有过交集，但不是因为这篇论文。Shazeer 参与创立的 Character.AI 在 2024 年以[“约 27 亿美元”](../case-studies/01-character-ai.md)把技术许可给 Google，Shazeer 回到了 Google。2026 年 6 月，Shazeer [说](https://www.thestar.com.my/tech/tech-news/2026/06/18/google-gemini-co-lead-noam-shazeer-to-join-ipo-bound-openai)下一个雇主是 OpenAI（新闻报道，等级 E）。

## 后来被什么取代或改进

![图 5. 两年缩小一百倍，大部分来自只在 40 层中的 4 层存笔记。](../../../docs/assets/charts/mem-sizes.svg)

**图 5. 两年缩小一百倍，大部分来自只在 40 层中的 4 层存笔记。** 来源：公布的模型设置，2024 至 2026 年。

图中的第一步是压缩：4.7 倍。第二步的 22 倍来自另一个想法。DeepSeek V4.1 Flash 只在 40 层中的 4 层保留会增长的笔记。每个请求还需要固定数量的短程笔记，图中没有画出。

**只读要紧的部分。** 最新的设计又加了一个想法：查找笔记中选定的一部分，而不是全部。2026 年 12 月使用最多的 20 个开放模型里，没有一个只用潜在注意力。有几个把它留作这种选择之下的存储方式。

**第一个想法回来了。** DeepSeek V4、Mistral 5 和 MiniMax M4 又用一套共享笔记，不过更宽。MiniMax 发现，一个 256 个数字的头与两个 128 个数字的头一样好。2019 年的设计是对的，只是太窄。

## 与半导体的类比

它像几个处理单元共用一个寄存器堆，这样每个单元不必各带一份副本。布线更少，流量更小，偶尔会有冲突。

它有一处不成立：在硬件里，共享只改变时序。在这里，模型必须重新训练，答案也会改变。

## 相关页面

- [2.2 高效注意力设计](../cards/2.02-efficient-attention.md)
- [1.3 KV 缓存](../../part-1-foundations/1.3-kv-cache.md)
- [2.5 KV 缓存卸载与存储分层](../cards/2.05-kv-cache-offloading.md), which small notes made cheap
- [2.19.1 Character.AI：重新设计模型及其缓存](../case-studies/01-character-ai.md), an early user

## 来源（保留原文）

- [B] Shazeer (2019-11-06). <https://arxiv.org/abs/1911.02150>
- [B] Pope et al. (2022-11-09). <https://arxiv.org/abs/2211.05102>
- [B] Ainslie et al. (2023-05-22). GQA. <https://arxiv.org/abs/2305.13245>
- [B] DeepSeek-AI (2024-05-07). DeepSeek-V2. <https://arxiv.org/abs/2405.04434>
- [C] Liang Wenfeng, interview of July 2024, in translation. <https://www.chinatalk.media/p/deepseek-ceo-interview-with-chinas>
- [B] DeepSeek (2024-08-02). Price note. <https://api-docs.deepseek.com/news/news0802/>
