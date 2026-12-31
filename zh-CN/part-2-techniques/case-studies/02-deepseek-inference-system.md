# 2.19.2 DeepSeek：V3/R1 推理系统及其账目复算

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/case-studies/02-deepseek-inference-system.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/case-studies/02-deepseek-inference-system.md sha256:b33937ef9909e0ff -->

**类型：** 案例研究 2.19.2 · **核对日期：** 2026-12-29 · **Main source：** 主要来源：一篇公司博文，等级 C · **阅读时间：** 12 分钟

## 要点

- 2025 年 3 月 1 日，DeepSeek 公布了完整一天的服务数字：词元、机器、成本，以及这些词元按标价本可赚到多少。很少有 AI 公司展示过这么多。
- **数字彼此对得上。** 成本和收入可以从所述输入精确重建。公布的速度与机器数量也在取整范围内互相吻合。
- **著名的 545% 是利润除以成本。** 按通常的毛利率计算是 85%，而且只涵盖 GPU 租金。DeepSeek 自己说，实际收入低得多。
- 长久的启示在软件。收益来自把模型、缓存和网络作为一个系统来运行。

## 机构与负载

DeepSeek 是一家中国 AI 实验室，训练权重公开的模型，并通过网站、应用和 API 提供服务。数字涵盖 V3 和 R1 合计，时间为北京时间 2025 年 2 月 27 日中午起的 24 小时（[第 6 天博文](https://github.com/deepseek-ai/open-infra-index/blob/56d86855fcf6e08fdfd45ce6280bd24322c93351/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)）。

| 当天的数字 | 数值 |
|---|---|
| 输入词元 | 6,080 亿，其中 3,420 亿来自磁盘缓存 |
| 输出词元 | 1,680 亿 |
| 机器，每台八块 H800 GPU | 平均 226.75 台，峰值 278 台 |
| 每台机器的速度 | 每秒约 73,700 输入词元（含缓存命中），或每秒约 14,800 输出词元 |
| 每用户速度 | 每秒 20 至 22 词元 |

## 约束

DeepSeek-V3 有 6,710 亿个参数。在每一层的 256 个专门子网络（称为*专家*）中，每个词元只用 8 个。这节省运算，但带来两个问题。专家即使闲着也占满 GPU 内存；而且每个专家一次看到的词元太少，无法高效运行。

出口管制又加上第三个问题。H800 是 NVIDIA H100 面向中国的版本。它在[同一台机器内 GPU 之间的连接](https://arxiv.org/abs/2505.09343)，双向合计为每秒 400 GB，而不是 900。DeepSeek 用每台机器八张高速网卡来弥补。这促使设计转向把工作分散到多台机器，因为那里不受削减影响。

## 他们改了什么

![图 1. 读取和写出在不同的机器组上运行，磁盘缓存省去了一半以上的读取。](../../../docs/assets/svg/deepseek-architecture.svg)

**图 1. 读取和写出在不同的机器组上运行，磁盘缓存省去了一半以上的读取。** 来源：[DeepSeek 第 6 天博文](https://github.com/deepseek-ai/open-infra-index)，2025 年 3 月 1 日，重绘；平均机器数由我们计算。

**第 1 步：把读取与写出分开。** *预填充*读提示词，* 解码*写答案。它们需要不同的设置，所以各有自己的机器组。

**第 2 步：把专家铺得很薄。** 一个解码单元在 144 块 GPU 上共享一套专家。每块 GPU 每层存两个路由专家和一个共享专家。由此腾出的内存用于用户请求，而每个专家现在能同时从多得多的用户那里收集词元。

![图 2. 从 16 块 GPU 增加到 144 块，留给请求的内存从 17 GB 升到 58 GB。](../../../docs/assets/charts/deepseek-memory.svg)

**图 2. 从 16 块 GPU 增加到 144 块，留给请求的内存从 17 GB 升到 58 GB。** 来源：我们根据[公布的模型尺寸](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/config.json)和第 6 天博文计算，2025 年 2 月的配置。

**第 3 步：把网络藏起来。** 词元现在必须跑到存有其专家的 GPU 上。DeepSeek 把每个批次一分为二，一半在计算时，另一半在路上。

![图 3. 重叠执行把网络时间从停顿变成后台工作。](../../../docs/assets/svg/deepseek-overlap.svg)

**图 3. 重叠执行把网络时间从停顿变成后台工作。** 来源：DeepSeek 第 6 天博文，2025 年 3 月 1 日，经简化。

**第 4 步：三重均衡。** 一个均衡器摊匀提示词的工作，一个摊匀写出时的缓存使用，一个复制最忙的专家，使没有哪块 GPU 拖累其余。

**第 5 步：把旧提示词留在磁盘上。** DeepSeek 在 2024 年 8 月就[推出了磁盘缓存](https://api-docs.deepseek.com/news/news0802/)。它说，是自己紧凑的注意力设计使这件事负担得起：V3 [每词元约存 70 KB](https://arxiv.org/abs/2505.09343)，Llama 3.1 405B 则为 516 KB。

**第 6 步：夜间归还机器。** 夜里需求下降，机器就转去做研究和训练。

![图 4. 夜间归还机器使账单减少 18%。](../../../docs/assets/charts/deepseek-nodes.svg)

**图 4. 夜间归还机器使账单减少 18%。** 来源：各级台阶由肉眼从第 6 天博文的图表读取，2025 年 3 月 1 日。

如果 278 台机器全天运行，成本会是 106,752 美元，利润率为 81%，而不是 84.5%。节省是真实的，但不算大。它还需要给闲置的机器安排其他工作，而大多数供应商没有。

## 用到的技术

| 技术 | 在这里的角色 |
|---|---|
| 2.2 高效注意力 | 潜在注意力缩小每词元的缓存 |
| 2.3 和 2.5 前缀缓存与卸载 | 56% 的输入从磁盘读取 |
| 2.6 量化 | 权重和专家流量用 8 位，注意力保持 16 位 |
| 2.8 预填充与解码分离 | 设置不同的独立机器组 |
| 2.9 和 2.10 部署专家与并行 | 每个预填充单元 32 块 GPU，每个解码单元 144 块 |
| [2.7 推测解码与多词元预测](../cards/2.07-speculative-decoding.md) | V3 自带一个猜测下一个词元的附加头。后来的一篇论文报告生成速度为 1.8 倍。第 6 天博文没有说它是否开启 |

## 结果

| 说法 | 条件 | 等级 |
|---|---|---|
| 每台机器每秒 14,800 输出词元 | V3 和 R1，八块 H800，8 位，线上流量，24 小时平均，每用户每秒 20 至 22 词元，缓存上下文 4,989 词元 | C |
| 每日成本 87,072 美元 | 假设每 GPU 小时 2 美元；只含租金 | C |
| 理论收入 562,027 美元 | 每个词元都按 R1 标价计费 | D：假设性 |
| 每台机器每秒 50,302 输入词元和 17,373 输出词元 | [LMSYS 复现](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/)，2025 年 5 月 5 日：SGLang，八块 H100，提示词 4,000 词元，每块 GPU 128 个请求，72 块 GPU 用于解码，多词元预测为模拟。测试由引擎制作者进行，未说明版本 | D |

![图 5. 一个外部团队用开源代码就接近了，这让所宣称的水平显得可信。](../../../docs/assets/charts/deepseek-replication.svg)

**图 5. 一个外部团队用开源代码就接近了，这让所宣称的水平显得可信。** 来源：LMSYS Org，2025 年 5 月 5 日。硬件和负载不同，所以只能比较大致水平。

图 5 中的线上读取速度约为每秒 32,200 词元，因为它不含由缓存提供的词元。这是 DeepSeek 自己实验室速率的一半。我们的解读是，差距大多来自真实流量：长短不一的提示词、备用产能和不完美的均衡。DeepSeek 没有说明。

## 复算

**成本。** 226.75 台机器 × 8 块 GPU × 24 小时 × 2 美元 = **87,072 美元**。完全吻合。

**收入。** 3,420 亿 × 0.14 美元 + 2,660 亿 × 0.55 美元 + 1,680 亿 × 2.19 美元，均按每百万计 = **562,100 美元**。比所述数字多 73 美元，属于取整。

**机器。** 每日词元数除以所述速度，得到 95.5 台预填充机器和 131.4 台解码机器。合计 226.9，对比所述的 226.75。这是一致性检查，不是独立证明，因为平均速度本身就是词元数除以机器时间。它确实告诉我们 DeepSeek 没有说出的两件事：公布的速度是全天平均值，不是峰值；而且约 42% 的机器在读取，58% 在写出。

![图 6. 公布的数字互相吻合，并意味着读取与写出之比为 42 比 58。](../../../docs/assets/charts/deepseek-reconcile.svg)

**图 6. 公布的数字互相吻合，并意味着读取与写出之比为 42 比 58。** 来源：我们根据第 6 天博文计算，2025 年 3 月 1 日；脚本见 `scripts/calc/deepseek_day.py`。

**内存。** 这是合理性检验，因为 DeepSeek 没有公布可供核对的数字。在每秒 20 至 22 词元时，每块解码 GPU 同时服务 84 至 93 个用户。他们的缓存需要 29 至 32 GB，模型约需 22 GB。在 80 GB 里绰绰有余。

**利润率。** 利润除以成本是 5.45，所以是“545%”。利润除以收入是 84.5%。它依赖两个假设：GPU 每小时 2 美元，以及每个词元都按 R1 价格计费。

![图 7. 按 V3 价格计算，同一天的利润率为 69%，尚未扣除任何免费使用。](../../../docs/assets/charts/deepseek-margin.svg)

**图 7. 按 V3 价格计算，同一天的利润率为 69%，尚未扣除任何免费使用。** 来源：我们的模型，依据第 6 天博文以及 DeepSeek 的 [V3](https://api-docs.deepseek.com/news/news1226/) 和 [R1](https://api-docs.deepseek.com/news/news250120/) 价格说明，2024 年 12 月和 2025 年 1 月。

单位成本比利润率更有用。按每 GPU 小时 2 美元计，写出一百万词元花费 **0.30 美元**，计算一百万未缓存的输入词元花费 **0.14 美元**。R1 的标价是 2.19 和 0.55 美元。

![图 8. 输出占词元的 22%，占理论收入的 65%。](../../../docs/assets/charts/deepseek-tokens-money.svg)

**图 8. 输出占词元的 22%，占理论收入的 65%。** 来源：第 6 天博文，2025 年 3 月 1 日；2025 年 1 月 20 日的 R1 价格。

## 未披露的内容

- 实际收入，以及付费与免费用户、V3 与 R1 之间的划分。
- DeepSeek 真正为 GPU 付多少钱。2 美元是租金假设。
- 人员、网络、存储和备用产能。成本中都没有包含。
- 第一个词出现之前的等待时间，以及请求变慢或失败的频率。
- 多词元预测是否在运行。2026 年 7 月的一篇论文说，DeepSeek 曾在生产中使用一词元版本，没有给出日期（[卡片 2.7](../cards/2.07-speculative-decoding.md)）。

## 别人能学什么，学不来什么

**能照搬的。** DeepSeek 在那一周公开了[内核、网络库和均衡器](https://github.com/deepseek-ai/open-infra-index)。SGLang 在十周内达到了大致水平。到 2025 年 12 月，vLLM 团队报告[每块 H200 GPU 每秒 2,200 词元](https://vllm.ai/blog/2025-12-17-large-scale-serving)，即每台机器约 17,600，用的是同样的模式和更新的芯片（项目博文，等级 C）。

**不能照搬的。** DeepSeek 把模型的形状与服务系统一起选定。它有足够的流量让 144 块 GPU 的单元保持满载，也有研究工作来消化空闲的夜晚。只有十个客户、十个模型的供应商两者都没有。引擎本身也保密了二十个月。DeepSeek 说它是[早期 vLLM 的一个改动很大的分支](https://github.com/deepseek-ai/open-infra-index/blob/56d86855fcf6e08fdfd45ce6280bd24322c93351/OpenSourcing_DeepSeek_Inference_Engine/README.md)，与自己的系统绑得太紧，无法发布。2026 年 10 月，它开源了后继者 DeepInfer。该版本[没有包含](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/README.md)缓存存储库、负载均衡器和分离部署的一部分。

**后来如何。** DeepSeek 继续缩小缓存。它 2026 年 9 月关于较小模型 V4.1-Flash 的论文报告，缓存中必须留在 GPU 内存里的部分为[每词元 890 字节](https://arxiv.org/abs/2609.19969)。DeepSeek 在两次访问之间存在磁盘上的，也是同样的部分。V3 需要 70 KB，约为它的 79 倍。两者并非完全可比，因为 V4.1 还把缓存压成了更小的数字。在其[当前价目表](https://api-docs.deepseek.com/quick_start/pricing/)上，V4-Pro 的缓存词元比新词元便宜 97%。在 R1 的价目表上，折扣是 75%。

## 启示

半导体行业最接近的类比是把工艺和产品一起设计的代工厂。利用率与峰值速度同样重要，而大部分优势在于整合。这个类比有一处不成立：DeepSeek 公布了配方，对手在几周而不是几年内就重建了其中很大一部分。

对任何读到利润率宣称的人，要问三个问题。是利润除以成本，还是利润除以收入？所有词元真的都付了钱吗？闲置的时间由谁付钱？

## 相关页面

- [2.7 推测解码与多词元预测](../cards/2.07-speculative-decoding.md)
- [3.1 vLLM](../../../docs/part-3-frameworks/deep-dives/3.01-vllm.md), the engine DeepSeek's own system grew from
- [rules](../../reference/evidence-rules.md)

## 来源（保留原文）

- [C] DeepSeek (2025-03-01). Day 6: DeepSeek-V3/R1 inference system overview. <https://github.com/deepseek-ai/open-infra-index>
- [C] DeepSeek (2025-04-14). The path to open-sourcing the DeepSeek inference engine. <https://github.com/deepseek-ai/open-infra-index>
- [B] DeepSeek-AI (2024). DeepSeek-V3 technical report. <https://arxiv.org/abs/2412.19437>
- [B] Zhao et al. (2025). Insights into DeepSeek-V3 (ISCA 2025). <https://arxiv.org/abs/2505.09343>
- [D] LMSYS Org (2025-05-05). Deploying DeepSeek on 96 H100 GPUs. <https://www.lmsys.org/blog/2025-05-05-large-scale-ep/>
- [B] DeepSeek-AI (2026-09-17). DeepSeek-V4.1-Flash. <https://arxiv.org/abs/2609.19969>
- [A] DeepSeek price notes: 2024-08-02, 2024-12-26, 2025-01-20 and the current page. <https://api-docs.deepseek.com/quick_start/pricing/>
