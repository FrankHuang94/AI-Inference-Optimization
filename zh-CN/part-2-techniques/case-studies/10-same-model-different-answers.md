# 2.19.10 同一个模型，不同的答案

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/case-studies/10-same-model-different-answers.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/case-studies/10-same-model-different-answers.md sha256:aa23a48f539f5c81 -->

**类型：** 案例研究 2.19.10 · **核对日期：** 2026-12-30 · **Main sources：** 主要来源：两家独立测试者，等级 A；其中一家的原始日志由我们重新统计 · **阅读时间：** 10 分钟

## 要点

- 许多公司出售同一个开放模型的使用权。在一次测试中，同一个模型的得分在 9% 到 81% 之间，取决于卖家。
- **差距大多不是因为模型更差。** 而是因为被拒绝的请求、写到一半被截断的答案，以及被忽略的设置。
- 人们通常怀疑的更少位数，能解释的很少。一个大模型的六家 4 位卖家中，有五家与它的 8 位参考版持平。
- 许多公布的差异只是运气。要察觉 1 分的损失，一项测试需要**每家卖家约 12,000 个答案**。5 分则需要 500 个。
- 一项有用的测试，每家卖家约花 10 美元。其中的第一个小时就能发现大多数故障。

## 机构与负载

本案例依据两家独立测试者。

- 研究机构 **Epoch AI** 在 [2025 年 12 月](https://epoch.ai/gradient-updates/why-benchmarking-is-hard)测试了五个开放模型各自最多 18 家卖家。它把 198 道困难的科学题各问了四遍，并公布了每个答案。转售其中许多卖家的市场平台 OpenRouter 支付了请求费用。Epoch 保留对文字的控制权。
- 基准公司 **Artificial Analysis** 把卖家与自己的参考服务器比较。它自 2026 年 8 月起发布一个[指数](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1)。

## 约束

买家看到的是模型的名字、价格，也许还有 “FP8” 之类的标签。标签是卖家自己的说法。在我们的[标签清单](../../../data/precision_labels.csv)上，一个模型的 29 家托管商里有 10 家根本没有说明数值格式。菜单上也没有写明答案最长多少，或安装的是哪个版本的聊天模板。

![图 1. 文件是一样的。另外六样东西不是。](../../../docs/assets/svg/seller-layers.svg)

**图 1. 文件是一样的。另外六样东西不是。** 来源：本页提到的测试，2025 和 2026 年。

## 他们改了什么

这个故事里没有哪一家公司改变了什么。是测试者分四步改变了*问题*。

**1. 到底是不是同一个模型？** 2024 年 10 月，斯坦福的一个团队展示了如何用[几百个答案](https://arxiv.org/abs/2410.20247)、花不到一美元来测试。在 31 项出售 Llama 模型的服务中，11 项与原始权重不符。“不同”不等于“更差”，该团队也这么说。

**2. 差多远？** OpenAI 在 2025 年 8 月发布 gpt-oss-120b。六天后，Artificial Analysis 公布了各卖家在一项数学测试上的图表。最好的是 93.3%，Groq 86.7%，Microsoft Azure 80.0%，一家小卖家 36.7%（由 Simon Willison [列出的数值](https://simonwillison.net/2025/Aug/15/inconsistent-performance/)，等级 B）。

有些人把图表当作卖家偷工减料的证据。一位 Microsoft 工程师给出了更平淡的理由。可以告诉模型思考多用力，而 Azure 较旧的 vLLM 版本忽略了这个设置。首张图表九天之后，Azure 和 Groq 都达到 93.3%。

**3. 为什么不同？** Epoch 公布了原始答案，所以人人都可以查看。这是本页的核心。

**4. 能不能持续监测差异？** 2026 年的指数重复进行三项测试，并在找到原因时点明。

## 用到的技术

| 技术 | 在这里的角色 |
|---|---|
| [2.6 量化与数值格式](../cards/2.06-quantization.md) | 通常的怀疑对象，却很少是原因 |
| [2.15 结构化输出、工具调用与智能体](../cards/2.15-structured-output-agents.md) | 模板和工具调用的读取程序。该卡片讲述 Kimi 的厂商如何测试自己的卖家 |
| [2.7 推测解码与多词元预测](../cards/2.07-speculative-decoding.md) | 不应改变答案。有一个使用“不同服务栈”的快速档得分略低 |
| [2.11 调度与缓存感知路由](../cards/2.11-scheduling-routing.md) | 谁与你共用一步，可能改变你的答案 |

## 结果

**当模型思考时间短时，这项测试没有发现差异。**

![图 2. 十八个端点，这项测试看不出差异。](../../../docs/assets/charts/seller-spread.svg)

**图 2. 十八个端点，这项测试看不出差异。** 来源：Epoch AI 的原始日志，2025 年 12 月，等级 B；我们的统计。有些卖家没有说明数值格式。

得分围绕平均值波动 0.94 分。单是运气就会带来 0.99 分。所以这份名单的次序毫无意义。这项测试会漏掉小于约 4 分的损失。

**当模型思考时间长时，卖家之间差别很大。** GLM-4.6 在回答之前常常写几千词元。

![图 3. 起决定作用的是缺失的答案。](../../../docs/assets/charts/seller-missing.svg)

**图 3. 起决定作用的是缺失的答案。** 来源：Epoch AI 的原始日志，2025 年 12 月，等级 B；我们的统计，每个被拒绝的请求都算错。

看看缺失的答案停在哪里。在 FriendliAI，323 个中有 321 个恰好在 8,000 词元处结束。在 Cerebras，311 个中有 310 个在 8,192 处结束。测试者允许的是 32,000。这些是卖家设定的上限，而且没有告诉用户。

同一家卖家可以出现两次。Fireworks 通过自己的服务得分 79%。通过 OpenRouter 得分 9%，因为大多数请求被拒绝。（Epoch 只统计有返回的运行，印的是 23%。）

**精度和质量不是一回事。** Novita 对 GLM-4.6 声明的是 16 位，是名单上最高的格式，得分 62%。它的答案很短，约 600 词元，而厂商那里是 4,900。按我们的解读，思考步骤被关掉了。DeepInfra 声明 4 位，得分 74%，与声明 8 位的最好卖家持平。

**一年后，情形依旧。** 2026 年 12 月 30 日，151 个端点中有 24 个明显低于 Artificial Analysis 的参考值。它的页面为其中 22 个点明了原因。

![图 4. 卖家落后时，原因很少是数值格式。](../../../docs/assets/charts/seller-causes.svg)

**图 4. 卖家落后时，原因很少是数值格式。** 来源：Artificial Analysis，2026 年 12 月 30 日，等级 B；由我们归类。外部测试者无法直接看到格式。

| 说法 | 条件 | 等级 |
|---|---|---|
| GLM-5.3 的六家 4 位卖家中，有五家与 8 位参考版持平 | 三项测试，自有参考服务器，2026 年 10 月 | A |
| 真实卖家上的 4 位对 8 位，GLM-4.6：−0.6 分，误差正负 2.3 | 各 792 个答案 | A |
| 45 个端点中有 10 个在几周内由及格变为不及格，或反过来 | 指数的两个版本；数值格式各异 | B |

第二行显示了这类测试的局限。“没有发现损失”仍可能有 2 至 3 分的损失。而且所有这些测试都很短。[卡片 2.6](../cards/2.06-quantization.md)讲到，有些用户在工作了几个小时之后才不喜欢一个 4 位模型。

**连一台服务器也会与自己不一致。** 年轻的 AI 实验室 Thinking Machines 在关闭所有随机性的情况下，把同一个问题问了一个模型 [1,000 次](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)，得到 80 个不同的答案。原因在于批次。舍入取决于有多少其他用户共用这一步。专用内核消除了这种现象。在一个较小的模型上，它们多花约 60% 的时间（自测，等级 D）。

## 复算

**Epoch 的日志可以重现。** 对全部 97 个没有拒绝请求的端点，我们的统计都等于 Epoch 的数字。

**2025 年 8 月那张著名的图表，依据是 30 道题，各问 32 遍。** 得分都是三十分之几，所以 93.3% 是典型一轮答对 28 题，86.7% 是 26 题。每家卖家有 960 个答案，6.7 分的差距就不只是运气。但 30 道题很难说明其他类型的工作。

**测试要多大才够？** 这取决于模型与自己不一致的频率。在 Epoch 的日志里，同一个模型对同一道题的两次运行，有 15% 的情形不同。

![图 5. 小的损失需要很大的测试。](../../../docs/assets/charts/seller-need.svg)

**图 5. 小的损失需要很大的测试。** 来源：`scripts/calc/same_model.py`，2026 年 12 月。两家卖家得到同样的题目。

一项有 30 道题、只问一遍的测试，能看到约 20 分的损失。198 道题约为 8 分。凡是依据这类测试宣称损失 1 分的，都是噪声。

## 未披露的内容

- 每家卖家的引擎、模板、缓存格式和负载。
- 为什么 Groq 的得分在 2025 年 8 月上升。
- Artificial Analysis 指数背后的答案。它公布的是得分和说明。
- 是否有卖家为了成本而有意改变配置。

## 别人能学什么，学不来什么

**一项谁都能委托进行的测试：**

![图 6. 先做便宜的检查。](../../../docs/assets/svg/seller-recipe.svg)

**图 6. 先做便宜的检查。** 来源：本库对已发表方法的总结，2025 和 2026 年。

1. **设置，一小时。** 以低强度和高强度各问二十个问题。高强度的答案必须长得多。要求一个很长的答案，记下它停在哪里。发送二十次工具调用。单是这一步，就能发现 Azure、FriendliAI 和 Cerebras 的问题。
2. **当天的参考。** 使用厂商自己的服务，或按厂商配方配置的租用服务器。关闭任何自动更换卖家的功能。
3. **给两者同样的问题，** 在一天中分散进行，其中要有一个繁忙的小时。
4. **四个数字：** 拒绝的、截断的、写出的词数、答对的。
5. 通过线上地址**重复小型测试**。也要留意答案的长度，它会先于得分发生变化。

用 800 个答案，按常见价格每家卖家约花 10 美元。人工比词元更花钱。再加上 100 至 200 道你自己的真实任务，因为通用测试会漏掉只影响某一类工作的故障。

**谁也无法照搬的，** 是内部的视角。外人可以证明两项服务不同，却无法证明为什么。

## 启示

要买的是*实际提供的*模型。先问答案会停在哪里、哪些设置有效，然后再问位数。

半导体行业最接近的类比是在两家代工厂生产的同一个设计。买家用测试晶圆来认证每座工厂，而不是凭设计的名字。它在变更控制上不成立：代工厂必须通告工艺变更，而卖家今晚就可以改变配置，不告诉任何人。

## 相关页面

- [2.19.9 当优化出错：三个基础设施故障](09-when-optimization-goes-wrong.md), the same problem from inside one company
- [2.6 量化与数值格式](../cards/2.06-quantization.md), with one model, two 4-bit files 与 two verdicts
- [2.15 结构化输出、工具调用与智能体](../cards/2.15-structured-output-agents.md)
- [0.3 如何看懂一条性能宣称](../../part-0-start-here/0.3-reading-performance-claims.md)

## 来源（保留原文）

- [A] Epoch AI (2025-12-23). Why benchmarking is hard. <https://epoch.ai/gradient-updates/why-benchmarking-is-hard>; raw logs: <https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep>
- [A] Artificial Analysis (2026-11-09). Endpoint accuracy index 1.1. <https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1>
- [B] Willison (2025-08-15). Inconsistent performance. <https://simonwillison.net/2025/Aug/15/inconsistent-performance/>
- [B] Gao, Liang and Guestrin (2024-10-26). Model equality testing. <https://arxiv.org/abs/2410.20247>
- [D] Thinking Machines (2025-09-10). <https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/>
- [B] Karvonen (2025-11-28). DiFR. <https://adamkarvonen.github.io/machine_learning/2025/11/28/difr.html>
- Data: `data/seller_quality.csv`, 111 endpoint runs
