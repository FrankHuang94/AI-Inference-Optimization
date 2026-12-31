# 2.18.6 低精度推理：从 8 位到 4 位

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/06-low-precision.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/06-low-precision.md sha256:166c56851fd8f74b -->

**类型：** 突破故事 2.18.6 · **核对日期：** 2026-12-30 · **Mechanism：** [卡片 2.6](../cards/2.06-quantization.md) · **阅读时间：** 8 分钟

> **一句话概括：** 学生、爱好者和芯片厂商想从更小的数字里得到三种不同的东西，合在一起，他们改变了模型发布的形式。

## 此前的问题

2022 年，最大的开放模型有 1,750 亿个*权重*，即模型学到的数字。以 16 位存储，约为 350 GB。当时 NVIDIA 最大的芯片有 80 GB。一位研究人员在 2024 年写道，连 700 亿权重的模型也需要[“15 万美元起”](https://digital.lib.washington.edu/researchworks/bitstreams/63e54e0c-bcaa-42e8-b164-5a8e4db7a715/download)的服务器。

人人都知道更少的位数会有帮助。对小模型它有效，对巨型模型则惨败。一个 1,750 亿权重的模型，16 位时在一组测试中答对 72%，用普通的 8 位只答对 **32%**，接近瞎猜。

## 谁解决了它

![图 1. 三群人，三种动机，一个结果。](../../../docs/assets/svg/bits-groups.svg)

**图 1. 三群人，三种动机，一个结果。** 来源：论文，代码和访谈，2022 至 2025 年。

**学者。** 华盛顿大学的 Tim Dettmers 在 Facebook 访问期间主持了 2022 年 8 月的 [LLM.int8()](https://arxiv.org/abs/2208.07339)。在维也纳附近的 Elias Frantar 和 Dan Alistarh，与苏黎世的同事在 10 月发表了 [GPTQ](https://arxiv.org/abs/2210.17323)。麻省理工学院的 Guangxuan Xiao、Ji Lin 和 Song Han 随后带来 SmoothQuant 和 AWQ。

**爱好者。** Georgi Gerganov 在 2023 年 3 月 10 日把 [llama.cpp](https://changelog.com/podcast/532) 放到网上。最初的说明写着，它“是一个晚上赶出来的”。目标是在 MacBook 上以 4 位运行一个模型。

**芯片厂商。** IBM 提出过一种 8 位浮点数，既能表示很大的数值，也能表示很小的。NVIDIA 在 2022 年 3 月宣布了支持这种数字的 H100。当年晚些时候，Graphcore 公布了自己的版本，NVIDIA、Arm 和 Intel 公布了一个共同的版本。

## 洞见

![图 2. 少数巨大的数值，毁掉了所有其他数值的刻度。](../../../docs/assets/svg/bits-before-after.svg)

**图 2. 少数巨大的数值，毁掉了所有其他数值的刻度。** 来源：LLM.int8()，2022 年 8 月，经简化。

八位给出 256 级。最大的数值决定各级之间的间隔。大模型读取时，它算出的少数数值远大于其他数值。把它们放进同一把尺子，其他一切就都落在两三级上。

**所以要单独对付巨数。** LLM.int8() 把它们保留为 16 位。SmoothQuant 事先把它们移到权重里。AWQ 找出最要紧的 1% 的权重并加以保护。

后来走到 4 位，用的是同一个思路的另一种形式。**给每一小块数字自己的缩放系数。** 这样一个巨数只会伤到它的邻居。

## 别人为何没想到

**模型太小了。** LLM.int8() 论文说，早先的方法是在 3.5 亿权重以下的模型上研究的。巨数到了约 *67 亿*权重附近才变得有规律。在小模型上，它们危害不大。

有一个团队离答案很近。2021 年 5 月，[BERT Busters](../cards/2.06-quantization.md) 发现，少数带有极端数值的通道支撑着一个语言模型。它讲的是损坏，而不是节省内存。

**而且这个题目看起来很无聊，** 至少在一位作者看来如此。Dettmers [描述](https://timdettmers.com/2022/08/17/llm-int8-and-emergent-features/)在一次会议上试了两种介绍方式。量化就像打印机：“没有人关心打印机。”那些古怪的巨数才让人竖起耳朵。

## 最初的结果

| 被反复引用的数字 | 它实际上是什么 | 等级 |
|---|---|---|
| 8 位“没有损失”，LLM.int8() | 对论文中的测试成立。在同样的芯片上，它*慢* 6%。收益在于只用 3 块芯片，而不是 8 块 | C |
| “快 3.25 倍”，GPTQ | 一个 **3 位**模型，一个用户，一块芯片对五块 | C |
| 71.2% 对 71.6%，SmoothQuant | 1,750 亿权重，8 位，四项测试的平均值 | B |

前两条讲的是*装得下*，而不是速度。这正是要点。能装进一块芯片的模型，不需要其他芯片。

## 如何传播开来

![图 3. 从权宜之计，到模型发布的方式。](../../../docs/assets/svg/bits-timeline.svg)

**图 3. 从权宜之计，到模型发布的方式。** 来源：`data/milestones.csv`，2021 至 2026 年。

论文发表两天后，LLM.int8() 就进了 Hugging Face 的库。llama.cpp 的 4 位取自 Gerganov 更早的语音工作，*而不是*像许多说法那样来自 GPTQ。它把 32 个数值存成一块，共用一个缩放系数。半年后，七家公司把 32 个一块定为[标准](../cards/2.06-quantization.md)。

然后模型厂商接手了。OpenAI 在 2025 年 8 月以 4 位交付 gpt-oss。月之暗面为此训练了 Kimi K2 Thinking。

![图 4. 使用最多的开放模型中，有一半现在以 4 位发布。](../../../docs/assets/svg/bits-native.svg)

**图 4. 使用最多的开放模型中，有一半现在以 4 位发布。** 来源：我们对模型文件的解读，2026 年 12 月，见 `data/native_formats.csv`。

以 16 位发布的那七个，也都有官方的缩小版。

## 它淘汰了什么

**“模型以 16 位制作、再由用户压缩”这条惯例。** 压缩成了制作的一部分。

**8 位整数，** 在芯片能以 8 位浮点计算之后。Dettmers 曾称旧格式对这项工作来说是“糟糕的数据类型”。之所以用它，是因为芯片没有别的。

GPTQ 和 AWQ 在较旧的芯片和家庭使用中继续存在。图 4 中的十个 4 位模型，没有一个提到它们。

## 谁赚到了钱

![图 5. 论文是免费的，作者的公司则被收购了。](../../../docs/assets/svg/bits-money.svg)

**图 5. 论文是免费的，作者的公司则被收购了。** 来源：公司声明和监管文件，2024 至 2026 年，见 `data/deals.csv`。

**NVIDIA 获益最多。** 它的首席科学家 Bill Dally 把十年里一千倍的提升拆成了几部分。

![图 6. 芯片厂商自己的账：数字胜过晶体管。](../../../docs/assets/charts/bits-thousand.svg)

**图 6. 芯片厂商自己的账：数字胜过晶体管。** 来源：[NVIDIA](https://blogs.nvidia.com/blog/huangs-law-dally-hot-chips/)，2023 年 9 月，等级 D：单块芯片的峰值速度。

**论文身边的公司都卖掉了。** Alistarh 在 GPTQ 论文上的署名已经带有第二个单位 Neural Magic。Red Hat 在 2025 年 1 月收购了它，没有公布价格。AWQ 的一位作者参与创立了 Eigen AI。[Nebius](https://nebius.com/newsroom/nebius-agrees-to-acquire-eigen-ai-strengthening-nebius-token-factory-as-a-frontier-inference-platform) 宣布以约 6.43 亿美元收购它，而账目中显示为 3.31 亿美元。

**免费的工具仍然免费。** Dettmers 的库每月约被下载四百万次，其中很多由机器完成。我们没有发现它带来收入。

## 后来被什么取代或改进

巧妙的转换让位于为少位数而训练。问题也变了。最初的论文问的是：模型*能不能*在 4 位下工作？今天悬而未决的是，长时间工作中损失了什么，而短测试看不到这一点（[卡片 2.6](../cards/2.06-quantization.md)）。

低于约 3 位时，质量会跌下悬崖。

## 与半导体的类比

在这里它不是类比，就是事情本身。乘法器的面积大致随数字宽度的平方缩小。位数减半，同样的硅片上就能放下多得多的单元。这就是 Dally 所说的 16 倍。

它比另一条路更早走到尽头。晶体管到下一代工艺还可能再缩小，数字却不能一直减到零位。

## 相关页面

- [2.6 量化与数值格式](../cards/2.06-quantization.md)
- [2.19.10 同一个模型，不同的答案](../case-studies/10-same-model-different-answers.md)
- [2.4 KV 缓存压缩](../cards/2.04-kv-cache-compression.md)
- [2.18.10 跨多台机器部署巨型专家模型](10-giant-moe.md)

## 来源（保留原文）

- [B] Dettmers et al. (2022-08-15). LLM.int8(). <https://arxiv.org/abs/2208.07339>
- [B] Frantar et al. (2022-10-31). GPTQ. <https://arxiv.org/abs/2210.17323>
- [B] Xiao et al. (2022-11-18). SmoothQuant. <https://arxiv.org/abs/2211.10438>
- [C] Gerganov, podcast (2023-03). <https://changelog.com/podcast/532>
- [D] NVIDIA (2023-09-29). Dally at Hot Chips. <https://blogs.nvidia.com/blog/huangs-law-dally-hot-chips/>
- [B] Dettmers, thesis (2024). <https://digital.lib.washington.edu/researchworks/bitstreams/63e54e0c-bcaa-42e8-b164-5a8e4db7a715/download>
