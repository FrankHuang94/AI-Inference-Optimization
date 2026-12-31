# 3.19.5 当天可用，几周后才正确：支持一个新模型

> 仅供参考的中文译文，以[英文原文](../../../docs/part-3-frameworks/case-studies/05-day-zero-support.md)为准。图中文字为英文。

<!-- source: docs/part-3-frameworks/case-studies/05-day-zero-support.md sha256:466d937bd35e5aea -->

**类型：** 案例研究 3.19.5 · **核对日期：** 2026-12-30 · **主要来源：** 各项目的 git 历史和容器仓库，等级 A；我们对修复的解读，等级 C；引擎团队的博文，等级 C · **阅读时间：** 9 分钟

## 要点

- 新的开放模型出现时，vLLM 和 SGLang 往往当天就能运行它。**“首日支持”（Day 0）指的是一个特制的容器，而不是发布版本。**
- 在十个模型的中间，vLLM 的主代码在 3 天后跟上，SGLang 在 7.5 天后。稳定版本方面，vLLM 用了 16 天，SGLang 用了 18 天。
- **最初的支持还不是正确的支持。** 在六个模型的中间，最后一个会改变答案的修复，在 vLLM 上 55 天后、在 SGLang 上 56 天后进入稳定版本。
- **工作量取决于模型里有什么新东西。** Qwen3.5 在 vLLM 中需要 1,500 行新代码，Kimi K3 需要 38,700 行，Kimi K3.1 Pro 需要 41,000 行。其中约一半是内核。
- **厂商自己的代码也可能出错。** DeepSeek 演示代码中的一个错误，在三个引擎里待了几周。
- *利益冲突说明。* 在带来首次支持的 47 次改动中，有九次把 Anthropic 开发的 Claude 列为共同作者：在 vLLM 中是 DeepSeek V4.1、Kimi K3.1 Pro 和 Ergo，在 SGLang 中是 DeepSeek V4、Kimi K3、DeepSeek V4.1 和 Muse Spark，在 llama.cpp 中是 Kimi K3，在 MLX-LM 中是 MiniMax M3。本页也由 Claude 撰写。

## 机构与负载

开放模型的厂商希望模型第一天就能到处运行。卖词元的人希望几小时内就能提供它们。站在两者之间的是引擎团队：志愿者，以及 Inferact、RadixArk、NVIDIA、AMD 和 Red Hat 等公司的员工。

我们跟踪了 2025 年 8 月至 2026 年 12 月的十个模型在五个引擎中的经过。

## 约束

模型发布时是一个数字文件，加上一个说明如何使用它们的短程序。那个程序很慢，是给人读的。引擎必须把它重建，使几千人能同时使用，能在几种芯片上运行，并用上第二部分的每一种窍门。

日期由厂商定，设计直到最后一刻都可能改变。

## 他们改了什么

![图 1. “支持”是八项工作。](../../../docs/assets/svg/zero-steps.svg)

**图 1. “支持”是八项工作。** 来源：vLLM 对 Kimi K3 的首次支持，2026 年 7 月；划分是我们做的。

**工作有多少，取决于一个问题：这些部件是已知的吗？** Qwen3.5 由 vLLM 已有的部件组成，需要 1,500 行。DeepSeek V4.1 需要 4,000 行，几乎全是测试。Kimi K3 带来一种新的注意力，需要的是 Qwen3.5 的 26 倍。

![图 2. 模型中的新想法，在引擎里变成内核和测试。](../../../docs/assets/charts/zero-lines.svg)

**图 2. 模型中的新想法，在引擎里变成内核和测试。** Kimi K3.1 Pro 只计入六个部分中的前三个。来源：vLLM 的 git 历史，2025 和 2026 年，我们的统计。

**第 5 步是外人容易忽略的。** 模型看到聊天之前，聊天会变成一整段带特殊标记的长文字，答案也必须再拆开来。DeepSeek V4 和 Kimi K3 为此附带一个程序，而不是简单的模板。一个较旧的 Kimi 模型在 vLLM 上只有 218 次工具调用成功，而在厂商自己的服务上是 1,286 次。运算全都正确，格式却不对。

**厂商如今及早帮忙。** 月之暗面分享了 Kimi K3 的设计，编写了与 vLLM 的首个连接，并与 vLLM 团队一起挑选测试伙伴。而且它在公布权重之前十一天就宣布了模型。vLLM 团队曾[要求留出这段间隔](https://vllm.ai/blog/2026-07-22-kimi-k3-preview)：临到最后的改动，让各引擎一直在追赶移动的目标。

## 用到的技术

| 技术 | 新模型对它的要求 |
|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 每家芯片厂商各要一套新的 |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 新的笔记类型，例如持续更新的摘要 |
| [2.9 部署专家模型（混合专家）](../../part-2-techniques/cards/2.09-moe-serving.md) | 分散专家的新方式 |
| [2.15 结构化输出、工具调用与智能体](../../part-2-techniques/cards/2.15-structured-output-agents.md) | 能读懂该模型自有标记的读取器 |

## 结果

![图 3. 大引擎对什么都快，小引擎对简单的模型快。](../../../docs/assets/svg/zero-table.svg)

**图 3. 大引擎对什么都快，小引擎对简单的模型快。** 来源：各项目的 git 历史，2026 年 12 月 30 日，我们的统计。所有日期按 UTC 计算。

**什么是首日容器。** 2026 年 7 月 27 日，Kimi K3 的文件于 UTC 时间 13:31 出现在 Hugging Face 上。vLLM 和 SGLang 的容器在 15:16 至 15:18 之间上传。这些改动在 3 天和 8 天后进入主代码，在 14 天和 12 天后进入稳定版本。

![图 4. “就绪”的五种不同含义。](../../../docs/assets/svg/zero-lanes.svg)

**图 4. “就绪”的五种不同含义。** 来源：Docker Hub 和 git，2026 年 7 月至 9 月，我们的统计。

| 测量了什么 | 条件 | 结果 | 等级 |
|---|---|---|---|
| 后来的速度对比首日 | [InferenceX](https://inferencex.semianalysis.com)，B200 上的 DeepSeek V4 Pro，SGLang，读入 8,192 词元、写出 1,024，不提前猜测，每用户每秒 10 至 30 词元 | 68 天后**产出为 3.2 至 5.8 倍**。从第 2 天算起，为 2.1 至 3.7 倍 | B |
| 同上，使用 vLLM | 从第 3 天到第 132 天 | 2.0 至 2.6 倍 | B |
| 首日的质量 | [vLLM 的博文](https://vllm.ai/blog/2026-07-27-k3)，Kimi K3 | 四个得分，旁边没有厂商的数值 | C |
| 后来的质量，未说明版本 | [月之暗面自己的清单](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md)，12 月 30 日读取 | 在四项测试中，vLLM 和 SGLang 与厂商服务相差在 0.02 以内 | C |

## 复算

![图 5. 最后一步用时最长，却没有人宣布。](../../../docs/assets/charts/zero-ladder.svg)

**图 5. 最后一步用时最长，却没有人宣布。** 来源：各项目的 git 历史，2025 和 2026 年，我们的解读。

对最后一步，我们读了提到六个模型之一的所有修复的标题，并打开了我们选定的改动。有三点局限要注意。

- “我们找到的最后一个修复”并不是实际存在的最后一个。
- 许多修复只涉及一种芯片或一种数值格式。大多数用户可能更早就得到了正确的答案。
- 热门模型的修复更多，因为看的人更多。没有修复的模型，也许只是没有用户的模型。

**所占比例。** Kimi K3 的 38,722 行中，18,301 行是内核：47%。加上模型本身是 68%，测试占 19%，格式占 11%。总量是 Qwen3.5 的 25.8 倍。K3 的一部分工作早先已经合并，没有计入。发布日期取自软件包索引。

**修复是什么样子。** 有两周时间，如果最大长度不是一个规整的数，DeepSeek V4 在 vLLM 上可能给出错误的答案。药方是改动两个地方的一个词：

```diff
-  const int64_t stride = logits.size(1);     // wrong: the width of the table
+  const int64_t stride = logits.stride(0);   // right: the distance between two rows
```

取自 vLLM 的 [`csrc/topk.cu`](https://github.com/vllm-project/vllm/blob/986edc858a13d92aa9bd2731710bd95e9e5c672d/csrc/topk.cu#L23)，2026 年 5 月的第 42169 号改动，Apache 2.0，注释为我们所加。

内存中的表，每一行末尾可能有未使用的空间。挑选最佳词语的那一步假定没有这种空间，于是读错了行。

## 未披露的内容

- 各团队在发布日期之前多久拿到模型，以及谁被拒绝。
- 一次首日工作花的工时和费用。
- 哪些卖家运行了有缺陷的版本，他们的用户看到了什么。

## 别人能学什么，学不来什么

![图 6. 三个引擎有同样的错误。](../../../docs/assets/svg/zero-demo.svg)

**图 6. 三个引擎有同样的错误。** 来源：DeepSeek 的模型卡和各项目的 git 历史，2025 年。

**能照搬的有厂商的代码，连同其中的错误。** DeepSeek [在 2025 年 11 月 17 日写道](https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/README.md)，它的演示代码对位置的处理有误。三个引擎都在两天内修复。

**能照搬的还有测试。** 月之暗面公布了它用于卖家的测试。对一个较早的模型，它在两台八芯片服务器上约需 15 小时。在它的清单里，vLLM 和 SGLang 在 Kimi K3 上与厂商的服务相符。

**小团队无法照搬的是广度。** MLX-LM 没有 DeepSeek V4、Kimi K3.1 或 Ergo 的版本。llama.cpp 为 DeepSeek V3.2 的特殊注意力花了 242 天。

**而且首日支持可能是空头承诺。** 第 8 天，DeepSeek V4 在 AMD 的 MI355X 上的产出是 B200 的十七分之一（[案例 3.19.6](06-rocm-amd.md)）。

## 启示

**有人说“支持”时，要问四个问题。** 在哪个版本？在哪种芯片上？速度多少？以什么为标准核对过？

对出售答案的服务来说，稳妥的习惯很枯燥。非要首日提供就提供，但要自己跑一遍厂商的测试，并在两个月内每来一个新版本就再跑一遍。

半导体行业最接近的类比是代工厂的一款新产品。如果使用库里的单元，只需几天；如果需要新的晶体管，就需要新的工艺步骤。这个类比在出货之后不成立：软件可以带着已知的缺陷发布，然后每周修复，而这里正是如此。

## 相关页面

- [2.9 部署专家模型（混合专家）](../../part-2-techniques/cards/2.09-moe-serving.md) 与 [2.15 结构化输出、工具调用与智能体](../../part-2-techniques/cards/2.15-structured-output-agents.md)
- [3.1 vLLM](../deep-dives/3.01-vllm.md) 与 [3.2 SGLang](../deep-dives/3.02-sglang.md)
- [3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](06-rocm-amd.md)

## 来源（保留原文）

- [A] Git histories of vLLM, SGLang, TensorRT-LLM, llama.cpp and MLX-LM; Docker Hub. Counts in `data/calc/zero_days.csv`, `zero_types.csv`, `zero_footprint.csv` and `zero_correct.csv`
- [C] vLLM (2026-07-22). Kimi K3 preview. <https://vllm.ai/blog/2026-07-22-kimi-k3-preview>
- [B] DeepSeek (2025-11-17). Note in the model card of V3.2-Exp. <https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/README.md>
- [A] InferenceX, results for DeepSeek V4 Pro (2026). <https://inferencex.semianalysis.com>
- [B] Moonshot AI (2026). Kimi Vendor Verifier. <https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md>
