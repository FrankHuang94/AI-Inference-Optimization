# 六十篇关键论文

> 仅供参考的中文译文，以[英文原文](../../docs/reference/key-papers.md)为准。图中文字为英文。

<!-- source: docs/reference/key-papers.md sha256:e0f4996ae18f3bba -->

**类型：** 参考 · **核对日期：** 2026-12-31 · **问题：** 哪些论文造就了这个领域，每一篇说明了什么，哪些值得花你一个晚上？ · **阅读时间：** 16 分钟

## 要点

- **十一组，六十篇论文。** 每一篇都写明：它说明了什么，为什么读它，有多难，以及本库中使用它的页面。
- **时间不多？** 从标为“容易”的 15 篇开始。它们不需要编程背景。
- **由我们挑选：** 同类中的第一篇，或今天仍在使用，或必要的质疑。这不是排名。标题、第一作者和日期取自出版方自己的记录。
- 论文最醒目的数字只适用于它自己的测试。本库的页面会给出条件。

（利益冲突说明：Anthropic 是本页作者的开发者。它的工具 Claude Code 出现在第 56 和第 60 篇论文中，第 27 和第 31 篇论文的一位作者目前[从原单位休假、在那里工作](https://daslab.ista.ac.at/)。）

## 它们何时出现

![图 1. 今天的引擎，大部分是在三年之内发表的。](../../docs/assets/charts/key-papers-timeline.svg)

**图 1. 今天的引擎，大部分是在三年之内发表的。** 来源：arXiv、USENIX 和 ACM 的记录，`data/key_papers.csv`，2026 年 12 月。

## 基础与注意力

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 1 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762)<br>Ashish Vaswani 等，Google，2017 年 6 月 | Transformer：一个只由注意力构成的模型。它在八块芯片上训练 3.5 天，就胜过当时最好的翻译模型。 | 第 3.1 和 3.2 节。此后的一切，都是改动这台机器的某一部分。 | 中 | [1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md) |
| 2 | [Roofline: An Insightful Visual Performance Model for Floating-Point Programs and Multicore Architectures](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf)<br>Samuel Williams 等，加州大学伯克利分校，2008 年 10 月 | 芯片要么受限于算术，要么受限于通往内存的道路。一张图就能显示任何工作属于哪一种。 | 看那张图。写出文字处在斜坡上。 | 易 | [1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md) |
| 3 | [Efficiently Scaling Transformer Inference](https://arxiv.org/abs/2211.05102)<br>Reiner Pope 等，Google，2022 年 11 月 | 如何把一个 5,400 亿权重的模型分到 64 块 TPU 芯片上，每 29 毫秒写出一个词。 | 大型实验室给出的最清楚的服务成本模型。 | 难 | [2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md) |
| 4 | [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)<br>Noam Shazeer，Google，2019 年 11 月 | 文字的许多观察者可以共用一套笔记。这减少了服务器必须保留的笔记。 | 一位作者，两页代码。两年里很少有人使用。 | 中 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 5 | [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)<br>Joshua Ainslie 等，Google，2023 年 5 月 | 中间道路：几个观察者组成的小组共用笔记。质量接近完整形式，速度接近只用一套笔记。 | 2023 和 2024 年开放模型的常见形式。 | 中 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 6 | [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434)<br>DeepSeek-AI，DeepSeek，2024 年 5 月 | DeepSeek-V2 以压缩后的形态存储笔记，压缩是模型的一部分。 | 第 2.1 节。它使把提示词存到硬盘上变得便宜。 | 难 | [2.18.1 缩小注意力的内存占用](../part-2-techniques/breakthroughs/01-attention-memory.md) |
| 7 | [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)<br>Albert Gu 等，卡内基梅隆大学；普林斯顿大学，2023 年 12 月 | 一个携带固定大小状态、不回看全文的模型。所需时间只随长度增长。 | 一个旧想法的回归。它的一些部分存在于今天的混合模型中。 | 难 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 8 | [Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089)<br>Jingyang Yuan 等，DeepSeek；北京大学；华盛顿大学，2025 年 2 月 | 模型可以在训练中学会看长文字的哪些部分，并按适合芯片的块来看。 | 从未以这种形式投入使用，却是通往那里的路。 | 难 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 9 | [Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692)<br>Kimi Team，月之暗面，2025 年 10 月 | 四层中有三层没有不断增长的笔记，在 480 亿权重的对等测试中仍胜过完整注意力。 | 支持混合注意力的最有力论据，出自其制作者。 | 难 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |

## 内核与编译器

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 10 | [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135)<br>Tri Dao 等，斯坦福大学，2022 年 5 月 | 结果相同，往返慢速内存的次数少得多。它有名的提升（15% 至 3 倍）是针对训练的。 | 为什么瓶颈是搬运数据，而不是算术。 | 中 | [2.18.3 FlashAttention](../part-2-techniques/breakthroughs/03-flashattention.md) |
| 11 | [TVM: An Automated End-to-End Optimizing Compiler for Deep Learning](https://arxiv.org/abs/1802.04799)<br>Tianqi Chen 等，华盛顿大学等，2018 年 2 月 | 一个编译器，接收来自任何工具的模型，并为许多芯片搜索快速代码。 | 编译器浪潮的起点，也是 OctoML 的起点。 | 中 | [3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md) |

## 批处理与引擎

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 12 | [Low Latency RNN Inference with Cellular Batching](https://par.nsf.gov/servlets/purl/10311675)<br>Pin Gao 等，清华大学；纽约大学，2018 年 4 月 | 请求可以在每一步加入和离开运行中的批。针对较旧的网络，比 Orca 早四年。 | 被遗忘的第一篇。 | 中 | [2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 13 | [Orca: A Distributed Serving System for Transformer-Based Generative Models](https://www.usenix.org/conference/osdi22/presentation/yu)<br>Gyeong-In Yu 等，首尔大学；FriendliAI，2022 年 7 月 | 把同样的想法用于 Transformer：对 GPT-3 大小的模型，在延迟相同时吞吐量是较旧系统的 36.9 倍。 | 第 3 节。服务的转折点。 | 中 | [2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 14 | [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)<br>Woosuk Kwon 等，加州大学伯克利分校；斯坦福；加州大学圣迭戈分校，2023 年 9 月 | 像操作系统那样，把笔记放在小页中。吞吐量是 2022 年系统的 2 至 4 倍。 | vLLM 背后的论文。没有编程背景也读得懂。 | 易 | [2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md) |
| 15 | [SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills](https://arxiv.org/abs/2308.16369)<br>Amey Agrawal 等，Microsoft Research India；佐治亚理工学院，2023 年 8 月 | 把长提示词切成段，穿插在别人等待的词语之间。 | 在 vLLM 和 llama.cpp 中默认开启，在 SGLang 和 TensorRT-LLM 中是一个开关。 | 中 | [2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md) |
| 16 | [SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)<br>Lianmin Zheng 等，加州大学伯克利分校；斯坦福大学（LMSYS），2023 年 12 月 | SGLang：引擎自行发现提示词的共同开头，只读一次。 | 第 3 节。智能体为什么变得用得起。 | 中 | [2.18.7 RadixAttention 与缓存词元的价格](../part-2-techniques/breakthroughs/07-radixattention.md) |
| 17 | [On Evaluating Performance of LLM Inference Serving Systems](https://arxiv.org/abs/2507.09019)<br>Amey Agrawal 等，佐治亚理工学院；Microsoft Research；Intel Labs，2025 年 7 月 | 十二篇知名论文，在测量速度时反复出现的八种错误，以及一份核对清单。 | 在相信这里的任何其他论文之前，先读它。 | 易 | [3.16 性能的测量与调试](../part-3-frameworks/3.16-measuring-performance.md) |
| 18 | [FlexGen: High-Throughput Generative Inference of Large Language Models with a Single GPU](https://arxiv.org/abs/2303.06865)<br>Ying Sheng 等，斯坦福大学；加州大学伯克利分校；苏黎世联邦理工学院等，2023 年 3 月 | 在一块 16 GB 的服务器芯片上运行 1,750 亿权重的模型，用内存和硬盘接纳溢出部分：144 段文字合计约每秒一个词元。 | 没有人等待时，速度与成本就分道扬镳。 | 中 | [2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md) |

## 缓存

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 19 | [CacheGen: KV Cache Compression and Streaming for Fast Large Language Model Serving](https://arxiv.org/abs/2310.07240)<br>Yuhan Liu 等，芝加哥大学；Microsoft 等，2023 年 10 月 | 把模型的笔记当作文件：缩小它，存储它，通过网络发送它。 | LMCache 和 Tensormesh 的根源。 | 中 | [2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md) |
| 20 | [CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion](https://arxiv.org/abs/2405.16444)<br>Jiayi Yao 等，芝加哥大学；斯坦福大学；Microsoft，2024 年 5 月 | 连提示词中间的笔记也重用，并修补因此受损的少数词语。 | 至今仍是最有名的尝试。 | 中 | [2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md) |
| 21 | [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](https://arxiv.org/abs/2407.00079)<br>Ruoyu Qin 等，月之暗面；清华大学，2024 年 6 月 | Kimi 的服务：读取和写出在分开的机器上，围绕一个共享的笔记存储。 | 我们找到的第一篇讲述把两项工作分开的大型线上服务的论文。 | 中 | [2.19.3 月之暗面：围绕内存构建的聊天服务](../part-2-techniques/case-studies/03-moonshot-mooncake.md) |
| 22 | [Auditing Prompt Caching in Language Model APIs](https://arxiv.org/abs/2502.07776)<br>Chenchen Gu 等，斯坦福大学，2025 年 2 月 | 17 家卖家中有七家在客户之间共用已存储的文字。第一个词出现的时间泄露了这一点。 | 缓存为什么是安全问题。 | 易 | [2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md) |
| 23 | [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](https://arxiv.org/abs/2402.02750)<br>Zirui Liu 等，莱斯大学等，2024 年 2 月 | 2 位的笔记，无需训练。大多数服务停在 8 位。 | 在论文里有效，也就留在了论文里。 | 中 | [2.4 KV 缓存压缩](../part-2-techniques/cards/2.04-kv-cache-compression.md) |
| 24 | [H2O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models](https://arxiv.org/abs/2306.14048)<br>Zhenyu Zhang 等，得克萨斯大学奥斯汀分校；斯坦福；Meta AI 等，2023 年 6 月 | 保留最近的词语和少数最重要的，丢掉其余的。 | 请读基线：对慢的系统是 29 倍，对好的系统是 3 倍。 | 中 | [2.4 KV 缓存压缩](../part-2-techniques/cards/2.04-kv-cache-compression.md) |
| 25 | [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453)<br>Guangxuan Xiao 等，麻省理工学院；Meta AI；卡内基梅隆；NVIDIA，2023 年 9 月 | 模型需要最前面的几个词作为锚。有了它们，它可以一直运行下去。 | 一个改变了模型设计的小发现。 | 中 | [2.4 KV 缓存压缩](../part-2-techniques/cards/2.04-kv-cache-compression.md) |

## 数值格式

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 26 | [LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale](https://arxiv.org/abs/2208.07339)<br>Tim Dettmers 等，华盛顿大学；Meta，2022 年 8 月 | 大模型用 8 位而不损失准确度，前提是把少数极端值分开保存。它节省了内存，没有节省时间。 | 它使 8 位对最大的模型也变得安全。ZeroQuant 早十周尝试过。 | 中 | [2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 27 | [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323)<br>Elias Frantar 等，奥地利科学技术研究所；苏黎世联邦理工学院，2022 年 10 月 | 一次处理得到 4 位的权重，只需几小时计算。 | 它把大模型放到了私人机器上。 | 难 | [2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 28 | [SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models](https://arxiv.org/abs/2211.10438)<br>Guangxuan Xiao 等，麻省理工学院；NVIDIA，2022 年 11 月 | 把极端值从激活值转移到权重中。这样 8 位既小又快。 | 从更小走向更快的一步。 | 中 | [2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md) |
| 29 | [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978)<br>Ji Lin 等，麻省理工学院，2023 年 6 月 | 保护最重要的 1% 权重，把其余的舍入为 4 位。 | 简单，大多数引擎中都有。 | 中 | [2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md) |
| 30 | [With Shared Microexponents, A Little Shifting Goes a Long Way](https://arxiv.org/abs/2302.08007)<br>Bita Rouhani 等，Microsoft；Meta，2023 年 2 月 | 每一小块数字共用一个缩放系数，直接做进芯片里。 | 今天芯片 4 位格式背后的想法。 | 难 | [2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 31 | [Disaggregated Quantization: Specializing LLM Prefill and Decode](https://arxiv.org/abs/2609.26333)<br>Andrei Panferov 等，NVIDIA；奥地利科学技术研究所，2026 年 9 月 | 读取用一种数值格式，写出用另一种。在写出较多的任务上，对 Qwen 3 找回 1.9 分准确度，对 Gemma 3 找回 3.1 分。 | 两项工作的分离为什么会延伸到格式。 | 中 | [2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md) |
| 32 | [Model Equality Testing: Which Model Is This API Serving?](https://arxiv.org/abs/2410.20247)<br>Irena Gao 等，斯坦福大学，2024 年 10 月 | 一项花费不到一美元的测试，能显示卖家提供的是不是它所说的模型。31 个中有 11 个不同。 | 供买家使用的工具。 | 中 | [2.19.10 同一个模型，不同的答案](../part-2-techniques/case-studies/10-same-model-different-answers.md) |

## 提前猜测

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 33 | [Blockwise Parallel Decoding for Deep Autoregressive Models](https://arxiv.org/abs/1811.03115)<br>Mitchell Stern 等，加州大学伯克利分校（在 Google Brain 实习）；Google Brain，2018 年 11 月 | 一次猜几个词，用一次处理检查，保留正确的。在翻译中最快达到 3.3 倍，文字略差。 | 第一个完整的形式，比那些有名的论文早四年。 | 中 | [2.18.5 推测解码：从最初的论文到多词元预测](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |
| 34 | [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)<br>Yaniv Leviathan 等，Google Research，2022 年 11 月 | 小模型猜测，大模型检查，结果与大模型自己写的完全一致。1.4 至 3.4 倍。 | 提升的公式值得一学。 | 中 | [2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 35 | [Accelerating Large Language Model Decoding with Speculative Sampling](https://arxiv.org/abs/2302.01318)<br>Charlie Chen 等，DeepMind，2023 年 2 月 | 同样的规则，由 DeepMind 独立发现，用在一个 700 亿权重的模型上。 | 两支团队，相隔九周。 | 中 | [2.18.5 推测解码：从最初的论文到多词元预测](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |
| 36 | [EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty](https://arxiv.org/abs/2401.15077)<br>Yuhui Li 等，北京大学；Microsoft Research；滑铁卢大学；Vector Institute，2024 年 1 月 | 根据大模型的内部状态猜测，而不是根据词语。 | 此后常用的基线。 | 难 | [2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 37 | [Speculative Decoding: Performance or Illusion?](https://arxiv.org/abs/2601.11580)<br>Xiaoxuan Liu 等，加州大学伯克利分校，2025 年 12 月 | 真实引擎中的各种方法：1.2 至 2 倍，每多一个用户就少一些。 | 大标题之后的冷静看法。 | 易 | [2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 38 | [Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737)<br>Fabian Gloeckle 等，Meta，2024 年 4 月 | 训练时就一次预测几个词的模型，编写的代码更好，而且不需要第二个模型就能提前猜测。 | 许多新开放模型自带的猜测器的根源。 | 难 | [2.18.5 推测解码：从最初的论文到多词元预测](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |

## 把读取与写出分开

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 39 | [Splitwise: Efficient generative LLM inference using phase splitting](https://arxiv.org/abs/2311.18677)<br>Pratyush Patel 等，华盛顿大学；Microsoft，2023 年 11 月 | 在一种机器上读取提示词，在另一种上写出答案。在模拟中，工作量为 1.4 倍，成本低 20%。 | 关于分离的第一篇完整论文。 | 易 | [2.18.8 预填充与解码分离](../part-2-techniques/breakthroughs/08-prefill-decode-split.md) |
| 40 | [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](https://arxiv.org/abs/2401.09670)<br>Yinmin Zhong 等，北京大学；阶跃星辰；加州大学圣迭戈分校，2024 年 1 月 | 用按时完成的请求来评判分离，而不是用原始工作量。 | 我们找到的在此处首次使用 goodput（有效吞吐量）一词的论文。 | 中 | [2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md) |
| 41 | [Beyond the Buzz: A Pragmatic Take on Inference Disaggregation](https://arxiv.org/abs/2506.05508)<br>Tiyasa Mitra 等，NVIDIA，2025 年 6 月 | NVIDIA 自己的提醒：分离“不是万能的解决办法”。它需要长提示词、大模型和中等速度。 | 一家卖家说出了限度。 | 易 | [2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md) |
| 42 | [Prefill-as-a-Service: KVCache of Next-Generation Models Could Go Cross-Datacenter](https://arxiv.org/abs/2604.15039)<br>Ruoyu Qin 等，月之暗面；清华大学，2026 年 4 月 | 笔记小时，读取甚至可以在另一个数据中心进行。成本相同，工作量为 1.15 倍。 | 分离接下来可能走向哪里。 | 中 | [2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md) |

## 专家模型与机柜

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 43 | [Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538)<br>Noam Shazeer 等，Google，2017 年 1 月 | 有数千个小专家的模型，每个词只用其中几个。它也说出了麻烦：每个专家得到的工作太少。 | 第 3.1 节，批变小的问题。 | 中 | [2.18.10 跨多台机器部署巨型专家模型](../part-2-techniques/breakthroughs/10-giant-moe.md) |
| 44 | [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066)<br>Damai Dai 等，DeepSeek，2024 年 1 月 | 许多小专家加上一些共用专家，使每个活跃权重带来更好的质量。 | 今天的大型开放模型为什么大多是这个样子。 | 中 | [2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md) |
| 45 | [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)<br>DeepSeek-AI，DeepSeek，2024 年 12 月 | 把一个大型开放模型和它底下的机器放在一起讲述：专家、小笔记、8 位、内置猜测器。 | 跨层设计的最佳范例。 | 中 | [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |
| 46 | [Serving Large Language Models on Huawei CloudMatrix384](https://arxiv.org/abs/2506.12708)<br>Pengfei Zuo 等，华为；硅基流动，2025 年 6 月 | DeepSeek-R1 在 384 块相连的华为芯片上运行，320 个裸片各放一个专家。 | 把一个机柜当作一台计算机，而且没有 NVIDIA。 | 难 | [2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md) |

## 选择与缩小模型

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 47 | [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176)<br>Lingjiao Chen 等，斯坦福大学，2023 年 5 月 | 先问便宜的模型，需要时才为贵的付钱。在一个数据集上成本最多低 98%。 | 请看是哪个数据集。其他数据集省得较少。 | 易 | [2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md) |
| 48 | [RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/abs/2406.18665)<br>Isaac Ong 等，加州大学伯克利分校；Anyscale；Canva，2024 年 6 月 | 用 65,000 张人类投票训练的路由器，代码开源。 | 使模型路由流行起来的论文。 | 易 | [2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md) |
| 49 | [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)<br>Geoffrey Hinton 等，Google，2015 年 3 月 | 小模型从大模型的犹疑中学到的，多于只从正确答案中学到的。 | 易读的九页，整个小模型领域都建立在它之上。 | 易 | [2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |
| 50 | [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679)<br>Saurav Muralidharan 等，NVIDIA，2024 年 7 月 | 剪掉模型的一部分，再由原版教剩下的部分，所用训练文字不到 3%。 | 经受住时间考验的配方。 | 中 | [2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |
| 51 | [REAP the Experts: Why Pruning Prevails for One-Shot MoE compression](https://arxiv.org/abs/2510.13999)<br>Mike Lasby 等，Cerebras；卡尔加里大学，2025 年 10 月 | 移除非常大的模型的一半专家，在代码上损失很小。 | 请核对代码以外的测试。 | 中 | [2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |

## 图片、格式与智能体

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 52 | [One-step Diffusion with Distribution Matching Distillation](https://arxiv.org/abs/2311.18828)<br>Tianwei Yin 等，麻省理工学院；Adobe Research，2023 年 11 月 | 需要许多步的图片模型，学会一步完成。 | 快速的图片为什么来自训练，而不是来自引擎。 | 难 | [2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md) |
| 53 | [Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702)<br>Brandon T. Willard 等，Normal Computing，2023 年 7 月 | 固定格式的答案：查找允许的词，而不是逐个测试。 | 使强制格式变得便宜的窍门。这个想法出自 2016 年。 | 中 | [2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md) |
| 54 | [XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100)<br>Yixin Dong 等，MLC 社区；卡内基梅隆等，2024 年 11 月 | 预先准备好“允许哪些词？”的答案。检查的成本几乎消失。 | 大型引擎里面的那个库。 | 难 | [3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md) |
| 55 | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)<br>Jason Wei 等，Google Research, Brain Team，2022 年 1 月 | 给模型看几个解好的例子，它就会先写出步骤。答案变长，也变好。 | 使写出成为主要成本的那次变化。 | 易 | [2.18.11 推理型模型与智能体](../part-2-techniques/breakthroughs/11-reasoning-agents.md) |
| 56 | [TraceLab: Characterizing Coding Agent Workloads for LLM Serving](https://arxiv.org/abs/2606.30560)<br>Kan Zhu 等，华盛顿大学，2026 年 6 月 | 使用 Claude Code 和 Codex 进行日常工作的公开记录。它们发送的文字几乎都已发送过。 | 关于智能体、任何人都能重新计数的最好数据。 | 易 | [2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md) |
| 57 | [State of AI: An Empirical 100 Trillion Token Study with OpenRouter](https://arxiv.org/abs/2601.10088)<br>Malika Aubakirova 等，a16z；OpenRouter，2025 年 12 月 | 一个市场平台上的 100 万亿词元用在了什么地方。并不中立：该平台的一位投资者是合著者。 | 真实的需求，透过一扇门看到。 | 易 | [1.5 工作负载](../part-1-foundations/1.5-workloads.md) |
| 58 | [Measuring the environmental impact of delivering AI at Google Scale](https://arxiv.org/abs/2508.15734)<br>Cooper Elsworth 等，Google，2025 年 8 月 | 向 Gemini 提一个问题要多少电，以及背后的各种窍门。按 Google 的计算，一年里减少到三十三分之一。 | 难得窥见一项闭源服务的内部。 | 易 | [4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md) |

## 由机器编写的代码

|  | 论文 | 证明了什么 | 为何要读 | 难度 | 本库页面 |
|---|---|---|---|---|---|
| 59 | [KernelBench: Can LLMs Write Efficient GPU Kernels?](https://arxiv.org/abs/2502.10517)<br>Anne Ouyang 等，斯坦福大学，2025 年 2 月 | 编写快速芯片代码的 250 项任务，由自动裁判评判。一次尝试时，模型在不到五分之一的任务上胜过标准实现。 | 2025 年初的起跑线。 | 易 | [2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 60 | [µSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines](https://arxiv.org/abs/2612.02898)<br>Yaoyao Ding 等，NVIDIA；多伦多大学，2026 年 12 月 | 智能体为一个模型和一款芯片编写整个引擎，并胜过当时的公开引擎。没有公开代码。（智能体是 Claude。） | 2026 年底，界线所在的位置。 | 中 | [2.18.12 会写推理代码的 AI 系统](../part-2-techniques/breakthroughs/12-ai-written-code.md) |

## 相关页面

- [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) · [3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md) · [总时间线](master-timeline.md) · [快速通道](fast-path.md)
