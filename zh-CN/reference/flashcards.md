# 抽认卡

> 仅供参考的中文译文，以[英文原文](../../docs/reference/flashcards.md)为准。图中文字为英文。

<!-- source: docs/reference/flashcards.md sha256:5fea74ec30e13b03 -->

**类型：** 参考 · **核对日期：** 2026-12-31 · **问题：** 不看答案，你能解释清楚吗？ · **阅读时间：** 全部约 90 分钟，或每天十分钟

## 要点

- **200 张卡片**，按本书的次序排列。先把你的答案说出来，再打开卡片。
- 每个答案都附有页码。如果答错一张，就读那一页的开头。
- 没有写明日期的数字，都是 2026 年底的。价格和名次最先改变。

（利益冲突说明：Anthropic 是这些卡片作者的开发者。它出现在第 79、129、162、180、184 张卡片中。）

## 怎样使用

![图 1. 答对了，卡片前进；答错了，卡片退回。](../../docs/assets/svg/flashcards-boxes.svg)

**图 1. 答对了，卡片前进；答错了，卡片退回。** 来源：本库，依据 Sebastian Leitner 的盒子法（1972 年），2026 年 12 月。

## 第零和第一部分：模型如何作答

<details><summary><b>1.</b> 与训练相对，什么是推理？</summary>

训练把模型制作出来，只做一次。推理使用模型，每次有人提问都要做。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）

</details>

<details><summary><b>2.</b> 说出用户与芯片之间的八层。</summary>

应用、网关、推理服务、集群控制、引擎、缓存、编译器与内核、芯片与连接。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）

</details>

<details><summary><b>3.</b> 大多数技术在哪几层，大多数公司挤在哪一层？</summary>

技术在引擎、缓存和内核。公司在出售答案的服务层。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）

</details>

<details><summary><b>4.</b> 在空闲的服务器上，一个典型答案的大部分时间花在哪里？</summary>

写出答案：约 96%。之前的一切不到三分之一秒。（[0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md)）

</details>

<details><summary><b>5.</b> 如果由 256 人而不是一人共用一台机器，成本和速度会怎样？</summary>

在我们的算例中，一个答案的成本变为二十分之一。它要 86 秒，而不是 7 秒。（[0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md)）

</details>

<details><summary><b>6.</b> 哪一个问题能戳穿大多数性能宣称？</summary>

“在怎样的每用户速度下，与什么相比？”（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）

</details>

<details><summary><b>7.</b> 对同样两台机器做两次诚实的测试，为什么可以得出 3 倍和 81 倍？</summary>

性能是一条曲线。两个数字是在不同的每用户速度上读出的。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）

</details>

<details><summary><b>8.</b> 语言模型的两件工作是什么？</summary>

读取提示词（预填充）和写出答案（解码）。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）

</details>

<details><summary><b>9.</b> 什么限制读取，什么限制写出？</summary>

读取受限于算术，写出受限于内存速度。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）

</details>

<details><summary><b>10.</b> 模型为什么不能一次写出答案的所有词？</summary>

每个词都依赖它前面的词。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）

</details>

<details><summary><b>11.</b> 屋顶线图显示什么？</summary>

一项工作受限于算术还是内存，因此哪种办法会有帮助。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）

</details>

<details><summary><b>12.</b> 算术能力加倍的芯片，会让单个用户的文字写得更快吗？</summary>

几乎不会。为少数用户写出时，等的是内存。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）

</details>

<details><summary><b>13.</b> 什么是 KV 缓存？</summary>

模型为读过的每个词元保留的笔记，这样就不必重读。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）

</details>

<details><summary><b>14.</b> 100,000 个词元的笔记，在旧设计和新设计中各有多大？</summary>

Llama 3.1 70B（2024 年）为 33 GB，DeepSeek V4.1 Flash（2026 年）为 89 MB。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）

</details>

<details><summary><b>15.</b> 笔记再也装不进内存时会怎样？</summary>

服务不是慢慢变慢，而是崩溃，因为用户必须等待，或被重新读取。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）

</details>

<details><summary><b>16.</b> 什么是批？</summary>

芯片在同一步中处理的一组请求。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）

</details>

<details><summary><b>17.</b> 在第 1.4 页那台受测机器上，同时 256 个用户带来了什么？</summary>

21 倍的工作量，而每个用户的文字速度降到 12 分之一。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）

</details>

<details><summary><b>18.</b> 为什么不存在“一个词元的成本”这种东西？</summary>

有的是一条曲线。快的服务在它贵的一端，慢的服务在它便宜的一端。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）

</details>

<details><summary><b>19.</b> 是什么使编程智能体成为特殊的客户？</summary>

它每一步发送 70,000 至 140,000 个词元，写出几百个，并把以前发送过的内容重复十分之九。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）

</details>

<details><summary><b>20.</b> 哪四个问题可以描述任何工作负载？</summary>

读多少，写多少，重复多少，以及多快才够快。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）

</details>

## 第二部分：技术

<details><summary><b>21.</b> 按本库的判断，快速推理的历史中最重要的三个时刻是什么？</summary>

按词元规划（2022 年 7 月），对一项大型服务的首次完整描述（2025 年 3 月），以及智能体接管流量（2026 年）。（[2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md)）

</details>

<details><summary><b>22.</b> 从“便宜 280 倍”这类数字中，为什么没有人知道词元是因为什么变便宜的？</summary>

它们把更好的芯片、更好的软件、更小的模型和降价混在一起。（[2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md)）

</details>

<details><summary><b>23.</b> 什么是内核？</summary>

在一种芯片上完成一项计算的小程序。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）

</details>

<details><summary><b>24.</b> 哪三种习惯使内核变快？</summary>

重要的手工编写，把小步骤合并，并一次全部启动。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）

</details>

<details><summary><b>25.</b> 高效注意力改变了什么？</summary>

模型本身。它在训练中学会用更小或更少的笔记工作。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）

</details>

<details><summary><b>26.</b> 文字多长时，DeepSeek 的稀疏注意力开始划算？</summary>

写出时从约 5,000 个词元起，读取时从 10,000 个起。低于此没有提升。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）

</details>

<details><summary><b>27.</b> 什么是前缀缓存？</summary>

保留一段文字的笔记，使下一个开头相同的提示词不必重读。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）

</details>

<details><summary><b>28.</b> 为什么必须是开头相同，而不能是中间某一部分？</summary>

每条笔记都依赖它前面的全部文字。改动一个词，就毁掉后面所有的笔记。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）

</details>

<details><summary><b>29.</b> 在斯坦福 2024 年的测试中，17 家卖家里有几家在客户之间共用已存储的文字？</summary>

七家。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）

</details>

<details><summary><b>30.</b> 大多数服务用哪种办法把笔记变小？</summary>

每个数字用 8 位。更少的位数和丢弃词元会损失太多准确度。（[2.4 KV 缓存压缩](../part-2-techniques/cards/2.04-kv-cache-compression.md)）

</details>

<details><summary><b>31.</b> 什么时候值得把笔记移到更便宜的内存？</summary>

取回笔记比重读文字更快的时候。这取决于连接和文字的长度。（[2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md)）

</details>

<details><summary><b>32.</b> 在公开测试中，对录制的智能体会话，卸载带来了什么？</summary>

0.94 至 5.59 倍的工作量。（[2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md)）

</details>

<details><summary><b>33.</b> 什么是量化？</summary>

用更少的位数存储数字，使模型更小、读取更快。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）

</details>

<details><summary><b>34.</b> 位数减半通常带来什么？</summary>

每块芯片 1.6 至 2 倍的工作量，前提是芯片减半也够用。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）

</details>

<details><summary><b>35.</b> 4 位在哪里有害？</summary>

在小模型中，在长时间的思考中，以及在智能体的长时间工作中，如果模型没有为 4 位训练过。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）

</details>

<details><summary><b>36.</b> 用两句话解释提前猜测。</summary>

一个小助手提出接下来的几个词。大模型用一步全部检查，并保留正确的。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）

</details>

<details><summary><b>37.</b> 在负载之下，提前猜测通常带来什么？</summary>

1.2 至 2 倍。对单个用户可以超过 3 倍，助手不好时则低于 1。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）

</details>

<details><summary><b>38.</b> 提前猜测为什么不改变答案？</summary>

保留猜测的规则经过设计，使结果的概率与不用它时相同。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）

</details>

<details><summary><b>39.</b> 为什么把读取和写出放在分开的机器上？</summary>

它们需要不同的东西，还互相干扰：这边是算术，那边是内存。（[2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md)）

</details>

<details><summary><b>40.</b> 这种分离什么时候会失败？</summary>

提示词短、机群小，或读写比例发生变化的时候。（[2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md)）

</details>

<details><summary><b>41.</b> 什么是混合专家？</summary>

由许多小模块组成的模型，每个词元只用其中几个。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）

</details>

<details><summary><b>42.</b> DeepSeek V4.1 Flash 的 5,520 亿权重中，写出一个词元用到多少？</summary>

约 160 亿。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）

</details>

<details><summary><b>43.</b> 专家模型为什么需要许多用户或许多芯片？</summary>

否则每个专家从内存中取出来，只为一两个词元。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）

</details>

<details><summary><b>44.</b> 一个模型用更多芯片，带来什么，代价是什么？</summary>

每个用户的文字更快，而每块芯片的工作量大多减少，因为芯片之间必须通信。对用户众多的大型专家模型，更宽的组可以让每块芯片完成更多工作。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）

</details>

<details><summary><b>45.</b> 什么是机柜级系统？</summary>

作为一台机器工作的整个机柜，例如 72 块芯片。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）

</details>

<details><summary><b>46.</b> 缓存感知路由做什么？</summary>

它把请求送到已存有其文字的服务器。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）

</details>

<details><summary><b>47.</b> Meta 用这种路由测得的最好和最差结果是什么？</summary>

在最差等待时间相同时，请求数为 4.19 倍；在很少文字重复时只有一半。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）

</details>

<details><summary><b>48.</b> 路由器、级联和切换有什么区别？</summary>

路由器在作答之前猜测，级联检查小模型的答案，切换则在中途更换模型。（[2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md)）

</details>

<details><summary><b>49.</b> 在 2026 年 12 月的测试中，已公布的路由器在困难的智能体任务上表现如何？</summary>

不比在相同成本下随机混用两个模型更好。（[2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md)）

</details>

<details><summary><b>50.</b> 什么是蒸馏？</summary>

用大模型的答案训练小模型。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）

</details>

<details><summary><b>51.</b> 移除一半专家会怎样？</summary>

代码也许不受影响。困难的一般问题可能崩溃。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）

</details>

<details><summary><b>52.</b> 为什么大多数用于文字的窍门对图片不起作用？</summary>

图片模型不是按次序写出的。它把整张图片清理许多次。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）

</details>

<details><summary><b>53.</b> 是什么使图片模型变快？</summary>

在训练中学会用更少的轮次。五十轮变成了四至八轮。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）

</details>

<details><summary><b>54.</b> 结构化输出做什么？</summary>

它挡住每一个会破坏所要求格式的词。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）

</details>

<details><summary><b>55.</b> 强制的格式能保证答案正确吗？</summary>

不能。它保证的是格式。它甚至可能强制产生一次不该发生的调用。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）

</details>

<details><summary><b>56.</b> AI 系统怎样编写内核？</summary>

它们提出方案，由测试检查速度和正确性，最好的留下来，如此重复几百次。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）

</details>

<details><summary><b>57.</b> 在 NVIDIA 的研究中，已被接受的机器编写内核有多少是不安全的？</summary>

2,876 个中的 5.9%。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）

</details>

<details><summary><b>58.</b> 为什么不应把两项提升相乘？</summary>

它们节省的往往是同一段时间。在 45 个公开读数中，有 38 个两者合用的结果低于乘积。（[2.17 各种技术如何组合](../part-2-techniques/2.17-how-techniques-combine.md)）

</details>

<details><summary><b>59.</b> 本库建议大多数服务按什么次序加入各种技术？</summary>

一个好引擎，重用文字，更小的数字，然后是提前猜测。（[2.17 各种技术如何组合](../part-2-techniques/2.17-how-techniques-combine.md)）

</details>

<details><summary><b>60.</b> 在 120 种可能的技术组合中，我们为多少种找到了公开证据？</summary>

35 种，其中九种有完整的数字。（[2.17 各种技术如何组合](../part-2-techniques/2.17-how-techniques-combine.md)）

</details>

## 第二部分：突破与案例

<details><summary><b>61.</b> 谁在什么时候发表了用于 Transformer 的连续批处理？</summary>

首尔的 Orca 团队，2022 年 7 月。一篇关于较旧网络的论文在 2018 年就有了这个想法。（[2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md)）

</details>

<details><summary><b>62.</b> 在那之前，批处理有什么问题？</summary>

所有请求一起离开。短的要等最长的。（[2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md)）

</details>

<details><summary><b>63.</b> FlashAttention 避免了什么？</summary>

把一张巨大的表写进慢速内存，再读回来。（[2.18.3 FlashAttention](../part-2-techniques/breakthroughs/03-flashattention.md)）

</details>

<details><summary><b>64.</b> 在 PagedAttention 之前，预留的内存中有多少真正存放着笔记？</summary>

只有 20% 至 38%。（[2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md)）

</details>

<details><summary><b>65.</b> PagedAttention 借用了哪个旧想法？</summary>

操作系统把内存切成页的方式。（[2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md)）

</details>

<details><summary><b>66.</b> 谁发现了不改变答案的猜测规则？</summary>

一支 Google 团队于 2022 年 11 月，DeepMind 则在两个月后独立发现。（[2.18.5 推测解码：从最初的论文到多词元预测](../part-2-techniques/breakthroughs/05-speculative-decoding.md)）

</details>

<details><summary><b>67.</b> 2022 年，普通的 8 位为什么在巨型模型上失败？</summary>

少数极端值毁掉了所有其他数字的舍入。（[2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md)）

</details>

<details><summary><b>68.</b> 2023 年 12 月，SGLang 的 RadixAttention 增加了什么？</summary>

引擎自行发现共同的开头，并为后来的用户保留。（[2.18.7 RadixAttention 与缓存词元的价格](../part-2-techniques/breakthroughs/07-radixattention.md)）

</details>

<details><summary><b>69.</b> 就我们所知，哪家卖家首先为已存储的文字定价？</summary>

Google，2024 年 5 月。（[2.19.5 API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../part-2-techniques/case-studies/05-prompt-caching-pricing.md)）

</details>

<details><summary><b>70.</b> 什么是 Mooncake？</summary>

Kimi 的服务，围绕一个共享的笔记存储建立。它的传输软件自 2024 年 11 月起开源，存储自 2025 年 3 月起开源。（[2.18.9 以缓存为系统的中心](../part-2-techniques/breakthroughs/09-mooncake.md)）

</details>

<details><summary><b>71.</b> Mooncake 的制作者后来在实际使用中发现了什么？</summary>

在繁忙时段，在存储中找到的文字比例降到 20% 以下。（[2.19.3 月之暗面：围绕内存构建的聊天服务](../part-2-techniques/case-studies/03-moonshot-mooncake.md)）

</details>

<details><summary><b>72.</b> 模型开始在作答之前思考，带来了什么变化？</summary>

答案变长：中间的答案在聊天中有 129 个词元，在推理型模型中有 1,666 个。写出成为主要成本。（[2.18.11 推理型模型与智能体](../part-2-techniques/breakthroughs/11-reasoning-agents.md)）

</details>

<details><summary><b>73.</b> DeepSeek 的 545% 是什么意思？</summary>

按标价计算，利润除以芯片租金。换算成毛利率是 85%，而真实的销售额低得多。（[2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../part-2-techniques/case-studies/02-deepseek-inference-system.md)）

</details>

<details><summary><b>74.</b> Character.AI 怎样把笔记缩小到二十分之一？</summary>

共用注意力头，大多数层使用短窗口，以及共用笔记的层。几乎所有这些都必须训练进模型。（[2.19.1 Character.AI：重新设计模型及其缓存](../part-2-techniques/case-studies/01-character-ai.md)）

</details>

<details><summary><b>75.</b> 2024 年，Cursor 怎样以每秒 1,000 个词元写出文件？</summary>

它猜测旧文件的大部分保持不变。（[2.19.4 Cursor 与 Fireworks：旧文件就是猜测](../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md)）

</details>

<details><summary><b>76.</b> 与新词元相比，缓存词元的价格是多少？</summary>

2026 年底为 2% 至约 50%。有一家卖家不打折。（[2.19.5 API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../part-2-techniques/case-studies/05-prompt-caching-pricing.md)）

</details>

<details><summary><b>77.</b> 在那份公开记录的编程会话中，缓存能省多少？</summary>

按所用模型的价格计算为 6.2 倍。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）

</details>

<details><summary><b>78.</b> 编程智能体的新读取，大部分由哪些调用造成？</summary>

停顿超过五分钟之后的 3% 调用：占 56%。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）

</details>

<details><summary><b>79.</b> 2025 年 Anthropic 的三个故障有什么共同点？</summary>

全都来自服务方面的日常工作，而且用户比测试先发现。（[2.19.9 当优化出错：三个基础设施故障](../part-2-techniques/case-studies/09-when-optimization-goes-wrong.md)）

</details>

<details><summary><b>80.</b> 同一个开放模型，不同卖家为什么给出不同的答案？</summary>

主要是请求被拒绝、答案被截断和设置被忽略。较少是因为位数更少。（[2.19.10 同一个模型，不同的答案](../part-2-techniques/case-studies/10-same-model-different-answers.md)）

</details>

<details><summary><b>81.</b> 一项测试需要多少个答案才能察觉一分的损失？</summary>

每家卖家约 12,000 个。（[2.19.10 同一个模型，不同的答案](../part-2-techniques/case-studies/10-same-model-different-answers.md)）

</details>

## 第三部分：框架

<details><summary><b>82.</b> 推理引擎做什么？</summary>

它把一个模型文件和一些芯片变成面向许多用户的服务。（[3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md)）

</details>

<details><summary><b>83.</b> 公开项目中使用最多的是哪个引擎？</summary>

vLLM：在 2026 年 8 月的一项研究中有 1,821 个项目，SGLang 为 54 个。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）

</details>

<details><summary><b>84.</b> 最早的 SGLang 需要谁的代码？</summary>

主要对手 vLLM 的，长达十四个月。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）

</details>

<details><summary><b>85.</b> vLLM 归谁所有？</summary>

由 PyTorch 基金会持有。由十一人委员会作决定。（[3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md)）

</details>

<details><summary><b>86.</b> vLLM 和 SGLang 的制作者各创办了哪家公司？</summary>

Inferact 和 RadixArk。（[4.5.3 vLLM 与 Inferact，SGLang 与 RadixArk](../part-4-companies/comparisons/03-inferact-radixark.md)）

</details>

<details><summary><b>87.</b> vLLM 与 SGLang 之间的典型差距有多大？</summary>

一台服务器上 1.5 倍，读取与写出分开时 1.15 倍。两者都可能赢。（[3.15 框架比较与选型指南](../part-3-frameworks/3.15-comparison-guide.md)）

</details>

<details><summary><b>88.</b> 什么带来的变化与选择引擎差不多大？</summary>

一次更新：7 至 14 个月后，中间值为 1.46 倍。（[3.15 框架比较与选型指南](../part-3-frameworks/3.15-comparison-guide.md)）

</details>

<details><summary><b>89.</b> 哪个引擎只在 NVIDIA 芯片上运行？</summary>

TensorRT-LLM。（[3.3 NVIDIA TensorRT-LLM](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)）

</details>

<details><summary><b>90.</b> 2026 年 11 月，NVIDIA 自己的引擎去掉了什么？</summary>

TensorRT 编译器，它的名称就来自于此。（[3.3 NVIDIA TensorRT-LLM](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)）

</details>

<details><summary><b>91.</b> 什么是 Dynamo？</summary>

NVIDIA 在引擎之上的开源层。它引导请求，并把读取与写出分开。（[3.4 NVIDIA Dynamo](../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md)）

</details>

<details><summary><b>92.</b> 什么是 llm-d？</summary>

一个类似的层，用于 Kubernetes，下面是 vLLM，由 Red Hat、Google、IBM 等发起。（[3.5 llm-d 与基于 Kubernetes 的服务](../part-3-frameworks/deep-dives/3.05-llm-d.md)）

</details>

<details><summary><b>93.</b> LMCache 做什么？</summary>

它在芯片、普通内存、硬盘和其他机器之间搬运笔记。（[3.6 LMCache、Mooncake Store 与缓存层](../part-3-frameworks/deep-dives/3.06-cache-layer.md)）

</details>

<details><summary><b>94.</b> 一个人在一台电脑上会使用哪个程序？</summary>

llama.cpp，或通往它的门，如 Ollama 或 LM Studio。（[3.7 llama.cpp、ggml 与本地软件栈](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)）

</details>

<details><summary><b>95.</b> 大型引擎为什么离开编译器？</summary>

SGLang 举出启动慢、每个新内核都要额外工作、代码更多，以及实际使用中速度更低。NVIDIA 和 vLLM 没有给出这样的清单。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）

</details>

<details><summary><b>96.</b> 编译器在哪里仍然胜出？</summary>

在视觉领域、小设备、Google 的 TPU 上，以及没有人手工编写内核的地方。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）

</details>

<details><summary><b>97.</b> NVIDIA 在内核上真正的领先是什么？</summary>

覆盖面：数千个现成的程序，每种芯片、格式和形状的组合各有一个。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）

</details>

<details><summary><b>98.</b> 对一个 350 亿权重的模型，重新训练与直接舍入相比要多少代价？</summary>

735 芯片小时对 1.7 芯片小时。（[3.10 优化工具包](../part-3-frameworks/layers/3.10-toolkits.md)）

</details>

<details><summary><b>99.</b> 负载上升时，帮手为什么来得晚？</summary>

一个大模型的新副本需要 1.5 至 18.5 分钟才能就绪。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）

</details>

<details><summary><b>100.</b> 使用快速存储时，启动中慢的是哪一部分？</summary>

编译，而不是读取权重。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）

</details>

<details><summary><b>101.</b> 什么是沙箱？</summary>

一个封闭的房间，智能体的程序在里面运行而不伤及外部。（[3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md)）

</details>

<details><summary><b>102.</b> 使用工具的哪一部分仍是手工活？</summary>

在模型的文字中找出调用的翻译器。vLLM 带有 57 个。（[3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md)）

</details>

<details><summary><b>103.</b> 图片引擎为什么不能从一步处理多个用户中得利？</summary>

一张图片就已让芯片忙个不停。（[3.13 媒体与多模态框架](../part-3-frameworks/layers/3.13-media-frameworks.md)）

</details>

<details><summary><b>104.</b> “vLLM 可以在芯片 X 上运行”掩盖了什么？</summary>

一个小插头，芯片厂商自己的一大堆代码，以及落后几个版本的引擎。（[3.14 一个框架，多种芯片](../part-3-frameworks/layers/3.14-one-framework-many-chips.md)）

</details>

<details><summary><b>105.</b> 应当按什么次序选择引擎？</summary>

芯片、模型、服务器数量、由谁控制项目。速度放在最后，并用你自己的流量测试。（[3.15 框架比较与选型指南](../part-3-frameworks/3.15-comparison-guide.md)）

</details>

<details><summary><b>106.</b> 每次都等到答案才继续的测试程序，掩盖了什么？</summary>

队列。（[3.16 性能的测量与调试](../part-3-frameworks/3.16-measuring-performance.md)）

</details>

<details><summary><b>107.</b> 本库的微型引擎说明了什么？</summary>

约 500 行就足以运行一个真实的模型，带有批处理、缓存和猜测。（[3.17 自己动手写一个微型推理引擎](../part-3-frameworks/3.17-tiny-engine.md)）

</details>

<details><summary><b>108.</b> “首日支持”实际上是什么意思？</summary>

第一天能运行的是一个特制的软件包。最近一次改变答案的修复，中间的情形约在 55 天后进入稳定版。（[3.19.5 当天可用，几周后才正确：支持一个新模型](../part-3-frameworks/case-studies/05-day-zero-support.md)）

</details>

<details><summary><b>109.</b> 2026 年 12 月，AMD 的 MI355X 比 NVIDIA 的 B200 落后多少？</summary>

按中间值几乎没有落后，为一台服务器工作量的 0.96。但十二对的范围从 0.25 到 2.10，没有一对接近中间值。与较新的机柜相比则远远落后。（[3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../part-3-frameworks/case-studies/06-rocm-amd.md)）

</details>

<details><summary><b>110.</b> 对一个新模型，AMD 要多久才能追平？</summary>

2026 年 4 月为 52 天，后来最好时为 15 天。十四例中有七例，在测试期间没有追平。（[3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../part-3-frameworks/case-studies/06-rocm-amd.md)）

</details>

<details><summary><b>111.</b> Hugging Face 为什么停止开发自家引擎？</summary>

它没有给出理由。它自己的人此前在 vLLM 上投入的工作就已更多。按我们的解读，稀缺的是模型的货架，而不是引擎。（[3.19.3 守着大门，屋里已空：Hugging Face 的 TGI](../part-3-frameworks/case-studies/03-tgi-maintenance.md)）

</details>

## 第四部分：公司

<details><summary><b>112.</b> 这些公司分哪五波出现？</summary>

提供任何模型的商店，编译器和压缩公司，按秒出租 GPU 的公司，按词元出售答案的公司，以及引擎和供智能体使用的房间。（[4.0 这个行业如何形成](../part-4-companies/4.00-history.md)）

</details>

<details><summary><b>113.</b> 2023 年，开放模型的词元价格下降得有多快？</summary>

对一个大型开放模型的一百万词元，从 8 月的 3.00 美元降到 11 月的 0.90 美元。（[4.0 这个行业如何形成](../part-4-companies/4.00-history.md)）

</details>

<details><summary><b>114.</b> 在 175 家以此为或曾以此为主业的公司中，有多少已经离开？</summary>

70 家：58 家被出售，6 家关闭，6 家失去团队。我们专门查找了离开者，所以这不是存活率。（[4.0 这个行业如何形成](../part-4-companies/4.00-history.md)）

</details>

<details><summary><b>115.</b> 一个开放模型发布 16 天后，有多少家卖家提供它？</summary>

47. 在普通报价中，对新文字最贵的要价是最便宜的 23 倍，一个快速报价是 32 倍。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）

</details>

<details><summary><b>116.</b> 词元卖家首批公开的账目显示了什么？</summary>

2025 年，硅基流动付出的多于收入。新闻报道说 PPIO 也是如此。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）

</details>

<details><summary><b>117.</b> Baseten、Fireworks 和 Together 的区别是什么？</summary>

随叫随到的工程师，速度档位，以及研究加裸集群。标准价格往往相同。（[4.5.1 Baseten、Fireworks 与 Together](../part-4-companies/comparisons/01-baseten-fireworks-together.md)）

</details>

<details><summary><b>118.</b> 什么对无服务器账单影响最大？</summary>

等待时间的规则，而不是芯片的价格。同样的任务每月要 12 至 770 美元。（[4.5.2 Modal 与其他无服务器平台](../part-4-companies/comparisons/02-serverless-platforms.md)）

</details>

<details><summary><b>119.</b> 私有引擎与免费引擎的已公布测试，大多由谁进行？</summary>

私有的一方：42 项中的 33 项。（[4.5.4 私有引擎对开源引擎](../part-4-companies/comparisons/04-private-vs-open-engines.md)）

</details>

<details><summary><b>120.</b> 私有引擎的三次领先维持了多久？</summary>

18 至 73 天，直到开源一方追平。（[4.5.4 私有引擎对开源引擎](../part-4-companies/comparisons/04-private-vs-open-engines.md)）

</details>

<details><summary><b>121.</b> 除 OpenAI 的内核之外，中立方测试过哪个闭源引擎，结果如何？</summary>

TileRT，其读取芯片使用免费的 vLLM：在每用户每秒 300 词元以内与 SGLang 持平，超过之后最高达到其 2.4 倍。（[4.5.4 私有引擎对开源引擎](../part-4-companies/comparisons/04-private-vs-open-engines.md)）

</details>

<details><summary><b>122.</b> 年轻的托管商，估值是年化收入的几倍？</summary>

每一美元约 15 美元。出租芯片的上市公司，把债务计算在内为 5 至 8 美元。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）

</details>

<details><summary><b>123.</b> 开源公司靠什么为生？</summary>

额外功能、托管服务，或多年的修复。很少靠免费程序本身。（[4.6.2 把开源引擎变成一家公司](../part-4-companies/case-studies/02-open-source-to-company.md)）

</details>

<details><summary><b>124.</b> 编译器创业公司的结局在哪里？</summary>

OctoAI、Deci 和 CentML 归了 NVIDIA，Modular 归了 Qualcomm。Neural Magic 归了 Red Hat。（[4.6.3 编译器创业公司](../part-4-companies/case-studies/03-compiler-startups.md)）

</details>

<details><summary><b>125.</b> 芯片厂商为什么收购这样的公司？</summary>

为了让自己的芯片更容易使用，其中有些自己就这么说。（[4.6.4 芯片公司为何收购推理软件公司](../part-4-companies/case-studies/04-chip-makers-buy-software.md)）

</details>

<details><summary><b>126.</b> 满载一小时，新芯片和旧芯片哪个带来的收入更多？</summary>

新的：在我们的示例中，按厂商低价时段的价格，收入为 17 美元对 1.40 美元。这是扣除一切成本之前。（[4.6.5 一场价格战](../part-4-companies/case-studies/05-price-war.md)）

</details>

<details><summary><b>127.</b> 哪些工作收回自办，哪些转为外购？</summary>

忙的工作收回自办，闲的工作转为外购。自己的机器按峰值付钱。（[4.6.6 一个客户收回自办，一个客户转为外购](../part-4-companies/case-studies/06-in-house-and-out.md)）

</details>

<details><summary><b>128.</b> Replicate 在下载次数上对 fal 的领先后来怎样？</summary>

到 2026 年 3 月就没有了。Replicate 已于 2025 年 12 月以 5,700 万美元出售。（[4.6.7 丢掉的领先](../part-4-companies/case-studies/07-lost-lead.md)）

</details>

<details><summary><b>129.</b> 哪些大型实验室有自己的引擎？</summary>

OpenAI、Anthropic、Google、Amazon 等。Meta、DeepSeek、Mistral 和智谱（Z.ai）以开源引擎为基础。（[4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md)）

</details>

<details><summary><b>130.</b> 75 个被收购的产品，有多少仍在提供？</summary>

33. （[4.8 交易](../part-4-companies/4.08-deals.md)）

</details>

<details><summary><b>131.</b> 只雇用团队时会怎样？</summary>

服务终止：在我们能追踪的六例中全部如此。（[4.8 交易](../part-4-companies/4.08-deals.md)）

</details>

<details><summary><b>132.</b> NVIDIA 花 170 亿美元从 Groq 得到了什么？</summary>

一份许可和它的工程师。公司留了下来。（[4.8 交易](../part-4-companies/4.08-deals.md)）

</details>

<details><summary><b>133.</b> 哪三项大型收购到 2026 年底尚未完成？</summary>

NVIDIA 收购 Hugging Face，Amazon 收购 Decart 的软件，Palo Alto Networks 收购 Applied Compute。（[4.8 交易](../part-4-companies/4.08-deals.md)）

</details>

<details><summary><b>134.</b> 有来自实验室的创始人的公司，最多出自哪两所大学？</summary>

伯克利和麻省理工，各五家公司。（[4.9 人物与渊源](../part-4-companies/4.09-people-origins.md)）

</details>

<details><summary><b>135.</b> Baseten 出售什么其他家不强调的东西？</summary>

它的工程师，他们与客户一起工作。（[4.3.1 Baseten](../part-4-companies/deep-dives/baseten.md)）

</details>

<details><summary><b>136.</b> 什么是 OpenRouter？</summary>

市场平台：许多卖家前面的一个地址，收取 5.5% 的费用。自 2026 年 11 月起归 Stripe 所有。（[4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md)）

</details>

<details><summary><b>137.</b> 代码是免费的，Red Hat 的版本为什么要收钱？</summary>

它能得到最长 18 个月的修复。免费版本约两周后就被取代。（[4.3.13 Red Hat](../part-4-companies/deep-dives/red-hat.md)）

</details>

<details><summary><b>138.</b> NVIDIA 怎样靠推理软件赚钱？</summary>

主要靠卖芯片。约自 2026 年 8 月起，连它打包好的模型 NIM 也免费。支持服务收费。（[4.3.14 NVIDIA 的推理软件](../part-4-companies/deep-dives/nvidia.md)）

</details>

<details><summary><b>139.</b> Modal 与词元卖家有什么不同？</summary>

它按秒出租芯片，运行客户自己的程序。（[4.3.4 Modal](../part-4-companies/deep-dives/modal.md)）

</details>

<details><summary><b>140.</b> DeepInfra 为什么便宜？</summary>

它的机器是自有的，买得早，用约 30 人来运行。（[4.3.6 DeepInfra](../part-4-companies/deep-dives/deepinfra.md)）

</details>

<details><summary><b>141.</b> Tensormesh 出售什么？</summary>

作为服务的 LMCache：已存储的文字，无需重读。（[4.3.9 Tensormesh（LMCache）](../part-4-companies/deep-dives/tensormesh.md)）

</details>

<details><summary><b>142.</b> Gimlet Labs 押注于什么？</summary>

把一个请求分布到不同种类的芯片上。（[4.3.11 Gimlet Labs](../part-4-companies/deep-dives/gimlet-labs.md)）

</details>

## 第五部分：经济

<details><summary><b>143.</b> 哪三个数字决定一次调用的成本？</summary>

一芯片小时的成本，付费小时的比例，以及满载一小时的调用次数。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>144.</b> 在我们的示例中，一块自有 B200 一小时要多少钱，最大的部分是什么？</summary>

约 3.55 美元。机器及其利息占 64%。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>145.</b> 那一小时里有多少是电费？</summary>

5%。电价加倍，一次调用的成本变动 5%。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>146.</b> 利用率为 50% 时，制作一百万词元要多少成本？</summary>

按我们的示例，写出的约 34 美分，新读的 7 美分，从存储中重读的 0.025 至 0.083 美分。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>147.</b> 成本的哪个输入是秘密？</summary>

制作有人付费的词元的小时所占的比例。就我们所知，没有托管商公布它。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>148.</b> 非常快的文字对成本有什么影响？</summary>

每秒 394 词元的文字，成本将近每秒 148 词元的十倍。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>149.</b> “我们的 GPU 利用率是 90%。”为什么这说明不了什么？</summary>

常用的计数器只要有任何东西在运行就显示“忙碌”。一个用户就可能足够（我们的解读）。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>150.</b> 对一个新模型，在免费引擎上三个月的工作带来了什么？</summary>

同一块芯片在同样速度下完成 7.5 倍的工作。其中一部分来自更宽的布局。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

</details>

<details><summary><b>151.</b> 哪三种价格有三种不同的走法？</summary>

固定的能力下降得快。固定的模型几乎不动。当下最好模型的一个词元，并不比三年前便宜。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>152.</b> 按最好的研究，固定的能力变便宜有多快？</summary>

每年降到约 13 分之一。对真实的软件缺陷只降到 3.6 分之一。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>153.</b> “每年便宜 900 倍”背后是什么？</summary>

四个点。它的范围从 6 到 117,290。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>154.</b> 同一个模型的标价多久变一次？</summary>

很少。在 13 家卖家的 244 个模型中，有 177 个我们没有找到第二个价格。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>155.</b> 对某个测试得分，OpenAI 的价格下降到 363 分之一。对同样的得分，市场价格下降了多少，为什么？</summary>

15 倍或 108 倍，取决于两种词元计数，因为 Google 在第一天就以更低的价格出售同样的得分。363 之中，25 倍来自 OpenAI 价目表上的两次降价，其余大部分来自更短的答案。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>156.</b> 在一家卖家那里，同样大小的模型三年里便宜了多少？</summary>

在 DeepInfra 降到 4.9 分之一，在我们跟踪的另外三家几乎没有变化。芯片租金按宽口径指数降到 2.3 分之一。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>157.</b> 最好的答案为什么没有随它的词元一起变便宜？</summary>

它长到 15 倍，而写出的词元便宜到 5 分之一。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>158.</b> 2026 年，价格是上涨多还是下降多？</summary>

对同一个模型，我们数出 37 次下降和 22 次上涨，但其中 23 次下降来自一家托管商。在各实验室的新模型中，28 个开价高于前一代，20 个更便宜，其中 11 个出现在 9 月以来。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）

</details>

<details><summary><b>159.</b> 2026 年秋天，谁从自己的 100 美元销售额中留下最多？</summary>

内存厂商，72 至 83 美元作为营业利润。NVIDIA 留下 67，台积电 59。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）

</details>

<details><summary><b>160.</b> CoreWeave 从 100 美元中留下多少？</summary>

扣除利息之前约 6 美元，之后为 -17.5。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）

</details>

<details><summary><b>161.</b> 毛利率与营业利润率有什么区别？</summary>

毛利率扣除直接成本。营业利润率还扣除研究、销售和办公费用。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）

</details>

<details><summary><b>162.</b> 同样的月份，Anthropic 的利润率怎么会既是 85 又是 43？</summary>

85 只计入为付费客户提供服务的成本。43 扣除全部算力，包括训练。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）

</details>

<details><summary><b>163.</b> 按占销售额的比例计算，DeepSeek 有名的 545% 是多少？</summary>

每 100 中的 85，只涉及一天，按标价计算。545 是利润除以成本。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）

</details>

<details><summary><b>164.</b> 词元卖家承担哪些按合同出租芯片的卖家不承担的风险？</summary>

空闲时间，以及下跌的词元价格。（[5.4 商业模式](../part-5-economics/5.4-business-models.md)）

</details>

<details><summary><b>165.</b> 词元变便宜时，对词元收取的费用会怎样？</summary>

变少。OpenRouter 的 5.5%，在 2026 年 1 月从一百万付费词元上得到 4.8 美分，11 月为 0.8 美分。（[5.4 商业模式](../part-5-economics/5.4-business-models.md)）

</details>

<details><summary><b>166.</b> 许可从每一美元中留下的，比机器多吗？</summary>

可以。硅基流动两者都卖：许可的毛利率为 82，云为 -119。在 Z.ai，许可留下 38。（[5.4 商业模式](../part-5-economics/5.4-business-models.md)）

</details>

<details><summary><b>167.</b> 客户在托管商那里使用专用机器，多付的钱换来什么？</summary>

自己的模型、速度承诺，或围住数据的墙。时忙时闲时，同样的工作要贵到 2.5 倍。（[5.4 商业模式](../part-5-economics/5.4-business-models.md)）

</details>

<details><summary><b>168.</b> 2026 年，词元在 OpenRouter 上便宜了许多。账单怎样了？</summary>

增长到 6.6 倍，因为付费词元增长到约 36 倍（1 月至 11 月，两端各取四周）。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）

</details>

<details><summary><b>169.</b> 2026 年的增长，是由更便宜的词元引起的吗？</summary>

不单是。从 1 月到 7 月，Ramp 数据中的公司购买的词元增长到 3.7 倍，而价格上下波动，最后高出五分之一。我们认为智能体的作用最大。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）

</details>

<details><summary><b>170.</b> OpenRouter 上平均每个词元为什么变便宜？</summary>

主要是它变成了另一种词元：从存储中重新读取，用于开放模型。同一模型的降价在那里几乎解释不了什么。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）

</details>

<details><summary><b>171.</b> 什么是杰文斯效应，它总是成立吗？</summary>

节省可能使总用量增加。英国在一个世纪里为照明花的钱越来越多，而在下一个世纪的后半段花得更少。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）

</details>

<details><summary><b>172.</b> 自有芯片要完成满载工作量的多大比例，才胜过词元的中间价格？</summary>

24%。租用三年的需要 30%。按小时租用而从不退还的需要 56%。不计工程师。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）

</details>

<details><summary><b>173.</b> 每年的词元账单要多大，才养得起三名工程师？</summary>

约 200 万至 400 万美元，前提是芯片完成满载工作量的 50% 至 75%。如果每天的峰值是平均的 2.5 倍，自有芯片需要约 600 万美元。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）

</details>

<details><summary><b>174.</b> 什么能扭转“购买词元还是自己运行”的答案？</summary>

只有你拥有的模型，能填满夜晚的工作，以及不能让任何卖家看到的文字。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）

</details>

<details><summary><b>175.</b> 买家怎样得知自己能达到多高的使用率？</summary>

用平均的一小时除以最忙的一小时。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）

</details>

## 第六部分：全局

<details><summary><b>176.</b> 在芯片行业，哪三样东西保住了利润率？</summary>

稀缺的商品，每个买家都必须通过的关口，以及没有对手的产品。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）

</details>

<details><summary><b>177.</b> 开放模型的托管商拥有三样中的几样？</summary>

按我们的判断，一样也没有。模型和接口到处都相同，好的引擎又是免费的。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）

</details>

<details><summary><b>178.</b> 设计软件对全球芯片销售额收取的过路费有多少？</summary>

单是软件为 0.8% 至 1.6%，取自 2025 和 2026 年的两个季度。这是一门好生意，但在芯片厂商旁边很小。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）

</details>

<details><summary><b>179.</b> 有用的推理软件，自身为什么赚得这么少？</summary>

它使芯片、云和模型更有用。出售这些东西的人为它付钱，并把它送出去。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）

</details>

<details><summary><b>180.</b> 投资者为内存厂商和 Anthropic 的一美元年销售额各付多少？</summary>

按最近一个季度的速度，为 2.5 至 3 美元，以及 30 美元。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）

</details>

<details><summary><b>181.</b> 与设计软件的类比错在哪里？</summary>

错在关口。芯片必须通过检查工具。引擎则可以先用十分之一的流量试用，同时旧的继续运行。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）

</details>

<details><summary><b>182.</b> AI 编写的内核在哪里获胜，在哪里落败？</summary>

它们胜过普通代码，并在新模型上获胜。在专家打磨多年的地方，以及芯片最新的指令上，它们落败。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>183.</b> 机器编写的代码中，稀缺的是哪一部分？</summary>

证明它正确。在向人和智能体开放的竞赛中，20 个领先的内核有 18 个在规则允许的其他输入上至少失败一次。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>184.</b> 谁可以使用 OpenAI 和 Anthropic 最好的内核编写者？</summary>

在 OpenAI 是受邀伙伴。Anthropic 把自己的留在内部，并限制其公开模型的这项能力。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>185.</b> 我们表中七家年轻的调优公司，有五家做了什么？</summary>

它们如今自己托管模型。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>186.</b> 关于机器编写的代码，FORTRAN 告诉我们什么？</summary>

与手工几乎一样快就足够了。交付十八个月后，在它的计算机上，一半以上的指令由它写出。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>187.</b> ATLAS 告诉我们什么？</summary>

最好的代码长期都是手工制作的。2005 年，它纯由机器生成的代码在十台机器中的九台上落后于最好的手写代码，其中两台落后不多。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>188.</b> 速度变得便宜之后，还剩下什么可以出售？</summary>

机器和运营、检查、多年的修复，或公司自己。（[6.2 由 AI 编写的优化会改变什么](../part-6-synthesis/6.2-ai-written-optimization.md)）

</details>

<details><summary><b>189.</b> 说出到 2030 年各种情景中的三种结局和一个原因。</summary>

免费引擎获胜。芯片厂商凭自己的软件获胜。少数实验室拿走大部分的钱。许多变化背后的原因：由 AI 编写引擎。（[6.3 通往 2030 年的几种情景](../part-6-synthesis/6.3-scenarios.md)）

</details>

<details><summary><b>190.</b> 本库为什么不给它们概率？</summary>

我们找到了针对单项数字的公开预测，没有找到针对这四种情景的。编造的数字只会显得精确。（[6.3 通往 2030 年的几种情景](../part-6-synthesis/6.3-scenarios.md)）

</details>

<details><summary><b>191.</b> 哪个数字能表明免费引擎已经获胜？</summary>

到 2027 年底，在每用户每秒 300 至 450 词元时，最好的私有引擎连续两个季度最多为免费引擎的 1.2 倍。（[6.3 通往 2030 年的几种情景](../part-6-synthesis/6.3-scenarios.md)）

</details>

<details><summary><b>192.</b> 哪个数字能表明 NVIDIA 的软件仍能带来溢价？</summary>

截至 2028 年 1 月的一年，毛利率为 72 或更高。低于 68 则与此相反。内存价格也会影响它。（[6.3 通往 2030 年的几种情景](../part-6-synthesis/6.3-scenarios.md)）

</details>

<details><summary><b>193.</b> 以往关于 AI 的预测告诉我们什么？</summary>

在规则清楚的测试和销售额上，AI 走在预测前面。在世界上的其他用途中，记录好坏参半，而且单薄。（[6.3 通往 2030 年的几种情景](../part-6-synthesis/6.3-scenarios.md)）

</details>

<details><summary><b>194.</b> 为什么 2027 年是对出租芯片的公司的考验？</summary>

CoreWeave 必须在那一年偿还或续借 109.7 亿美元贷款。（[6.3 通往 2030 年的几种情景](../part-6-synthesis/6.3-scenarios.md)）

</details>

<details><summary><b>195.</b> 对宣称速度的卖家，首先要问什么问题？</summary>

在怎样的每用户速度下，用哪种芯片，与什么相比？（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）

</details>

<details><summary><b>196.</b> 托管商的哪个数字最值得先问？</summary>

其芯片制作有人付费的词元的小时，占全部小时的比例。（[6.4 一百个尽职调查问题](../part-6-synthesis/6.4-diligence-questions.md)）

</details>

<details><summary><b>197.</b> 本库对它的九个答案有多大把握？</summary>

四个有高把握：时间与钱、技术、历史、框架。其中每一个都有一处较弱的部分。五个为中等。（[6.5 一页纸上的九个答案](../part-6-synthesis/6.5-nine-answers.md)）

</details>

<details><summary><b>198.</b> 哪一层最重要？</summary>

对新模型是引擎。对非常长的文字是模型的设计。有许多共用文字和许多服务器时是集群。芯片决定上限。（[6.5 一页纸上的九个答案](../part-6-synthesis/6.5-nine-answers.md)）

</details>

<details><summary><b>199.</b> 哪五件事外部没有人知道？</summary>

付费的小时，托管商的利润率，闭源实验室的引擎，长达数小时工作的质量，以及闭源实验室的降价中有多少来自成本下降。（[6.5 一页纸上的九个答案](../part-6-synthesis/6.5-nine-answers.md)）

</details>

<details><summary><b>200.</b> 如果只记住一条关于提升的规则，是哪一条？</summary>

永远不要把两项提升相乘。（[6.5 一页纸上的九个答案](../part-6-synthesis/6.5-nine-answers.md)）

</details>

## 相关页面

- [术语表](glossary.md) · [快速通道](fast-path.md) · [0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)
