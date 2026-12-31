# 2.19.8 一个生产团队更换引擎：Superhuman

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/case-studies/08-engine-migration.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/case-studies/08-engine-migration.md sha256:5c7dbe05b0187cab -->

**类型：** 案例研究 2.19.8 · **核对日期：** 2026-12-30 · **Main sources：** 主要来源：客户自己的博文和两场演讲，等级 C；卖家的速度宣称，等级 D · **阅读时间：** 10 分钟

## 要点

- Grammarly 背后的公司 Superhuman，把最繁忙的模型从自有的 vLLM 服务器搬到由 Databricks 运行的引擎上。计划是在四周内搬走一半流量。到 2026 年 6 月，新引擎承载了 80% 以上。
- **更快的速度不在它的需求清单上。** 它想要的是产能、更少需要自己运行的服务器，以及一个涵盖数据、训练和服务的平台。
- 两个不同的引擎对约 6% 的相同请求给出不同的答案。一个引擎与自己相比，差异为 0.3%。
- 出了四次问题，**四次都是客户发现的**。
- 不到一年后，该模型又在另一家供应商处运行在 vLLM 上。引擎换了，公司自己的网关没有换。这就是启示。

## 机构与负载

Grammarly 在人们打字时标出错误。没有人主动要求它，所以模型一直在运行。该公司说有 [4,000 万日活用户](https://blog.superhuman.com/scaling-gec-inference/)，每周约 1,000 亿个请求。

模型很小，是一个十亿到四十亿权重的 Llama，用改错数据继续训练过。一个请求约读入 50 词元、写出 50。据一个来源，高峰时[每秒超过 200,000 个请求](https://www.databricks.com/blog/how-superhuman-and-databricks-built-200k-qps-inference-platform-together)，而且 100 次里有 99 次必须在一秒内给出完整答案。

这与[智能体流量](06-coding-agent-traffic.md)恰好相反。没有长提示词，几乎没有什么可复用。有的是潮水般细小而雷同的请求。

## 约束

团队建过自己的服务器。它选择 vLLM，因为没有别的[“比得上 vLLM 的服务效率”](https://blog.superhuman.com/scaling-gec-inference/)。它已经开启了 8 位数字和一种提前猜测。

麻烦在别处。所有芯片都在一家云的一个地区，有时根本租不到。每个新模型都要花几个月调优。工程师不想再做产能规划。他们幻灯片上的第一条理由更宽泛：一个“统一的数据平台”，把数据、训练和服务放在一处。供应商的博文补充说，旧芯片 NVIDIA L40S 已到极限。

所以新供应商必须通过四项测试：同样的答案、相当的成本、承诺的延迟，以及良好的支持。[列出这些测试的幻灯片](https://microsites.databricks.com/sites/default/files/dais/2026/D26B2924.pdf)没有提到更快的速度。

## 他们改了什么

![图 1. 公司只给自己留了一样东西：那扇门。](../../../docs/assets/svg/move-switch.svg)

**图 1. 公司只给自己留了一样东西：那扇门。** 来源：Superhuman，2026 年 6 月和 9 月，经简化。

1. **保留网关。** 所有请求都经过公司自己的软件，它可以把每个请求送往任意一边。
2. **复制流量。** 新引擎得到真实请求的副本。用户从不会看到它的答案。
3. **比较答案**，逐字比较。
4. **比较得分**，用一组公开的语法任务。
5. **在真实用户身上做目标相反的测试。** 目的是证明*没有*任何业务数字发生变化。
6. **用整整一周测量成本**，以 10% 至 30% 的流量进行。百分之一太少，无法判断。
7. 与供应商一起**演练一次故障**。

![图 2. 先测量一个引擎与自己不一致的频率。](../../../docs/assets/svg/move-equal.svg)

**图 2. 先测量一个引擎与自己不一致的频率。** 来源：演讲幻灯片，2026 年 6 月，等级 D：未说明请求数量。

这张表是本案例中最好的点子。没有对角线，94% 看起来令人担忧。有了它，团队就能看到正常的噪声水平，然后再判断另外 6%。演讲者说，其中大多是其他同样有效的改法。[案例 2.19.10](10-same-model-different-answers.md) 解释为什么连同一个引擎也会变化。

![图 3. 计划：四周内搬走一半流量，中间停两次。](../../../docs/assets/charts/move-rollout.svg)

**图 3. 计划：四周内搬走一半流量，中间停两次。** 来源：演讲幻灯片上的项目计划，2026 年 6 月，由肉眼读取。计划没有显示每个日期是否如期完成。

## 用到的技术

| 技术 | 在这里的角色 |
|---|---|
| [2.1 内核、编译器与图优化](../cards/2.01-kernels-compilers-graph.md) | 请求很小时处理器会跟不上。现在由几个进程供给一块芯片 |
| [2.6 量化与数值格式](../cards/2.06-quantization.md) | 8 位权重，两个引擎都用 |
| [2.7 推测解码与多词元预测](../cards/2.07-speculative-decoding.md) | 从提示词中抄写，在旧引擎上。改正后的文字大部分是输入的副本 |
| [2.11 调度与缓存感知路由](../cards/2.11-scheduling-routing.md) | 每个请求送到随机挑出的两台服务器中较闲的一台 |

## 结果

| 说法 | 条件 | 等级 |
|---|---|---|
| 服务的 80% 以上在新引擎上，可用性 99.99% | 2026 年 6 月，用户自己的幻灯片 | C |
| 每块 H100 多处理 60% 的请求，从每秒 750 到 1,200 | 读入和写出约各 50 词元，8 位；未解释负载、版本和起点 | D |
| 等第一个词的时间减半，对最慢的百分之一，从约 1.05 秒到 0.52 秒 | 在自动扩缩的一次改动之后，由肉眼读取 | D |
| 成本在预期范围内 | 没有数字 | D |

**哪里出了错**

- **一次悄无声息的更新。** 一切都已通过。然后一个新的*容器*，即交付软件的包，漏掉了标志文字开头的不可见词元。模型仍能工作，只是变差了。“I likes turtles” 变成了 “He likes turtles”，而不是 “I like turtles”。一位研究人员某天早上注意到建议的数量有点怪。证据只是一次简单的计数：提示词有 5 个词元，而不是 6 个。
- **按错误的信号扩缩。** 系统在许多请求*处理中*时才增加芯片，那已经太晚了。据演讲，它现在跟踪每秒请求数。供应商 5 月的博文描述的仍是旧信号。
- **登录服务。** 在目标的 5% 时一切正常。超过之后，核对调用者身份花的时间比模型还长。供应商的图表看起来完美无缺，因为模型很快。
- **演练先失败了一次。** 供应商的工单系统里没有这类服务的类别。

至少有两次，在人们寻找故障时，网关把流量切了回去。

## 复算

**60% 是真的，但说明不了多少。** 1,200 ÷ 750 是 1.60。给出了两步：8 位数字最多 30%，更多进程 20%。合起来是 1.56，其余可由小改动解释。

![图 4. 著名的 60% 不是相对旧引擎的提升。](../../../docs/assets/charts/move-sixty.svg)

**图 4. 著名的 60% 不是相对旧引擎的提升。** 来源：Databricks 和 Superhuman，2026 年 5 月，等级 D；`scripts/calc/engine_move.py`。

起点 750 是在*新*引擎上的。旧引擎运行在另一种芯片上，而且已经使用 8 位数字。所以这里没有任何东西在比较两个引擎。没有来源宣称比 vLLM 有提升。

**各个用量互相对不上。** 每周 1,000 亿个请求，平均每秒 165,000 个。这是所述峰值的 83%。然而一张幻灯片上的曲线，平均值约为峰值的 38%。各来源统计的对象也不同。联合博文说 200,000 属于这个模型。幻灯片和[会议页面](https://www.databricks.com/dataaisummit/session/running-llama-scale-production-inference-databricks-model-serving)说它属于该团队的所有模型。在后来的一场演讲中，1,000 亿代表整个公司。

**6% 算多吗？** 两个引擎之间的差异，约为一个引擎与自己差异的 22 倍。还有另外一个单独的数字。在下一家供应商处，同一个团队接受了[约 2%](https://www.coreweave.com/resources/videos/how-grammarly-scales-real-time-inference-with-vllm-on-coreweave)，那里两侧运行的都是 vLLM。

## 未披露的内容

- 旧服务器的速度、成本和芯片数量。
- 任何一侧的真实成本。有一张幻灯片展示了一张表，并称它为示例。
- 94% 背后的请求数量。
- 出错的答案上线了多久，有多少人看到。
- 流量今天如何分配。

五个来源中有四个由卖家主办。客户自己的博文证实了方法和问题，没有重复 60% 的说法。

## 别人能学什么，学不来什么

**能照搬的：** 几乎所有要紧的东西。自己的网关。复制的流量。每个引擎与自己对比的那张表。用提示词词元计数作为警报。把时钟放在客户一侧，因为供应商的图表漏掉了四次故障中的两次。

**不能照搬的：** 随叫随到的供应商工程师，以及足以让引擎团队为一个模型调优的流量。这项服务还异常简单：所有请求都短而雷同，所以数一数就能规划产能。

**转折。** 到 2026 年 10 月，同一位工程师 Christoph Stuber 报告说，该模型在 [vLLM 上达到每秒 100,000 个请求](https://www.coreweave.com/resources/videos/how-grammarly-scales-real-time-inference-with-vllm-on-coreweave)，由 CoreWeave 在预留的芯片上运行。给出的理由是芯片短缺、不止一家云，以及价格。公司自己的 vLLM 服务器继续在旁边运行。演讲没有提到 Databricks。

![图 5. 引擎换了三次，门没有变。](../../../docs/assets/svg/move-engines.svg)

**图 5. 引擎换了三次，门没有变。** 来源：Superhuman，2026 年 6 月至 10 月。

**别人更换引擎另有原因。** Meta 想要速度。2025 年 9 月，它把自有引擎与 [vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/) 作了比较，在两个月的合作之后发现 vLLM 领先（等级 C，图表没有印出数值）。[卡片 2.1](../cards/2.01-kernels-compilers-graph.md)讲述 Cloudflare 如何反其道而行，从 vLLM 转到自有引擎，后来又停止了开发。

## 启示

更换引擎是一个质量项目，而不是速度项目。拿新引擎与旧引擎相比，再拿每个引擎与自己相比。并且要自己拥有那扇门：谁控制请求去哪里，谁就能更换门后的一切。

半导体行业最接近的类比是为一个零件认证第二供应商。买家用同样的限值测试两家，然后两家都保留。它在变更控制上不成立：芯片供应商必须通告工艺变更，而在这里，一个新容器一夜之间就上线了。

## 相关页面

- [2.19.10 同一个模型，不同的答案](10-same-model-different-answers.md)
- [2.19.9 当优化出错：三个基础设施故障](09-when-optimization-goes-wrong.md)
- [3.1 vLLM](../../../docs/part-3-frameworks/deep-dives/3.01-vllm.md)
- [2.7 推测解码与多词元预测](../cards/2.07-speculative-decoding.md)

## 来源（保留原文）

- [C] Superhuman (2026-09-16). Scaling grammar inference. <https://blog.superhuman.com/scaling-gec-inference/>
- [D] Databricks and Superhuman (2026-05-08). <https://www.databricks.com/blog/how-superhuman-and-databricks-built-200k-qps-inference-platform-together>
- [C] Slides, Data + AI Summit (2026-06). <https://microsites.databricks.com/sites/default/files/dais/2026/D26B2924.pdf>
- [D] CoreWeave talk (2026-10-20). <https://www.coreweave.com/resources/videos/how-grammarly-scales-real-time-inference-with-vllm-on-coreweave>
- [C] PyTorch blog, Meta and vLLM (2025-09-12). <https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/>
