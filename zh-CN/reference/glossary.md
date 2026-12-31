# 术语表

> 仅供参考的中文译文，以[英文原文](../../docs/reference/glossary.md)为准。图中文字为英文。

<!-- source: docs/reference/glossary.md sha256:42e98e134a98990e -->

**类型：** 参考 · **核对日期：** 2026-12-31 · **问题：** 这个词是什么意思？用一句平实的话来说。 · **阅读时间：** 供查阅

## 要点

- **390 个词**，每个都用平实的语言解释。后面的页面是使用这个概念的地方，用词往往更平实。英文词条保留原文，括号中是本译文采用的中文说法；次序按英文字母排列。
- [芯片名称](#chips-by-name)：哪一款更新，哪一款是机柜，一小时要多少钱。
- 我们自己的用词与行业用词的对照，见[第 0.1 页](../part-0-start-here/0.1-one-page-map.md)。
- 有些词有两种意思。Kernel、router、foundry 和 Triton 是常见的陷阱；词条中有说明。
- 大写缩写按其全称的字母排列：TTFT 在“Time to first token”之下。

## 这些词属于哪里

![图 1. 这些词跟着请求走，从进来的文字一直到钱。](../../docs/assets/svg/glossary-path.svg)

**图 1. 这些词跟着请求走，从进来的文字一直到钱。** 来源：本库，`data/glossary.csv`，2026 年 12 月。

<a id="chips-by-name"></a>

## 芯片名称

按厂商排列，从旧到新。机柜是由许多芯片组成的一台机器。

| 名称 | 厂商和日期 | 是什么 | 一块芯片的快速内存 | 按小时的租金 |
|---|---|---|---|---|
| A100 | NVIDIA，2020 年 11 月发布 | 单块芯片，H100 的前一代。这里为 80 GB；2020 年 5 月的第一个版本为 40 GB | 80 GB |  |
| H100 | NVIDIA，2022 年 3 月发布 | 单块芯片，以八块装的服务器出售 | 80 GB | $3.88 |
| H800 | NVIDIA | 面向中国的 H100，芯片之间的连接较慢 |  |  |
| H200 | NVIDIA，2023 年 11 月发布 | 内存为 1.76 倍的 H100 | 141 GB | $4.35 |
| B200 | NVIDIA，2024 年 3 月发布 | 下一代的单块芯片，以八块装的服务器出售。NVIDIA 第一款支持 4 位浮点数的芯片 | 180 GB | $7.50 |
| GB200 | NVIDIA，2024 年 3 月发布 | B200 这一代的机柜：72 块芯片作为一台机器工作 | 186 GB |  |
| B300 | NVIDIA，2025 年 3 月发布 | 内存多一半的 B200：内置 288 GB，而不是 192 GB（后者可用 180 GB） | 288 GB | $9.00 |
| GB300 | NVIDIA，2025 年 3 月发布 | 同样的机柜，使用 B300 的芯片 | 288 GB | $15.86 |
| Rubin（Vera Rubin） | NVIDIA，2026 年 1 月发布 | 再下一代，同样是一个机柜 72 块芯片 | 288 GB |  |
| Groq 3（LPX） | NVIDIA，2026 年 3 月发布 | 内存全部在芯片自身上的芯片。许多块一起为一个模型负责写出，放在 NVIDIA 的机柜旁边 | 0.5 GB |  |
| MI300X | AMD，2023 年 12 月上市 | 单块芯片，以八块装的服务器出售 | 192 GB |  |
| MI355X | AMD，2025 年 6 月上市 | 单块芯片，以八块装的服务器出售。B200 和 B300 的对手 | 288 GB |  |
| MI455X | AMD，2026 年 7 月上市 | AMD 第一款 72 块机柜所用的芯片 | 432 GB |  |
| TPU 7x（Ironwood） | Google，2025 年 4 月发布 | Google 自己的芯片，在其云中出租 | 192 GB |  |
| Trainium3 | AWS，2025 年 12 月上市 | Amazon 自己的芯片，在其云中出租 | 144 GB |  |
| WSE-3 | Cerebras，2024 年 3 月发布 | 整片晶圆作为一块芯片 | 44 GB |  |
| 昇腾 950DT | 华为，2025 年 9 月发布 | 华为负责写出的芯片。另有一款姊妹芯片负责读取 | 144 GB |  |

租金是 2026 年 12 月 20 日公开价目表的中间值（American Compute，等级 C；GB300 只有四家卖家）。空白：我们没有这样的统计。更多内容见[第 3.18 页](../part-3-frameworks/3.18-hardware.md)。来源：`data/hardware_generations.csv`。

## 词条

### A

- **Ablation（消融）。** 关掉一个部件，看它带来了什么。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Accelerator（加速器）。** 任何为加快某一类计算而制造的芯片。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Acceptance rate（接受率）。** 大模型保留的猜测所占的比例。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Accuracy loss（精度损失）。** 较小的格式使正确答案减少多少。短测试往往发现不了。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Activation（激活值）。** 计算过程中流经模型的数字，与固定的权重相对。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Active parameters（活跃参数）。** 一个词元真正用到的权重。它们决定速度，全部权重则决定内存。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **Agent（智能体）。** 让模型循环工作的程序：思考，使用工具，读取结果，继续。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Agent loop（智能体循环）。** 智能体工作的循环：思考，使用工具，读取结果，继续。一项任务需要几轮到数百轮。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **AgentX。** InferenceX 使用录制的编程会话所做的测试。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **AI-written kernel（AI 编写的内核）。** 由模型编写、经测试检查的内核。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **AlphaEvolve。** Google 的系统，由模型一步一步改进程序。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **Annual recurring revenue（年度经常性收入）。** 生效合同的年价值。用法不严格。缩写：ARR。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **API（应用程序接口）。** 一个程序向另一个程序提出请求的固定方式。模型就是通过它出售的。（[0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md)）
- **Artificial Analysis。** 测量模型卖家的网站。它的条款禁止自动读取。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Assembly（汇编语言）。** 人所编写的最底层语言，芯片的每条指令写一行。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **Asset purchase（资产收购）。** 购买一家公司的部分资产，而不是公司本身。（[4.8 交易](../part-4-companies/4.08-deals.md)）
- **Attention（注意力）。** 每个词元回看前面所有词元并取走所需内容的步骤。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Attention head（注意力头）。** 一层中许多并行的观察者之一。每一个学会寻找不同的东西。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Attention sink（注意力锚点）。** 最前面的几个词元，模型把它们当作锚。去掉它们，模型就会出错。（[2.4 KV 缓存压缩](../part-2-techniques/cards/2.04-kv-cache-compression.md)）
- **Autoregressive（自回归）。** 每个新词元都依赖前面的全部词元。所以写出不能简单地一次完成。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Autoscaling（自动扩缩）。** 随流量增减服务器。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）
- **Autotuning（自动调优）。** 由机器尝试许多设置并保留最快的。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **AWQ。** 一种保护最重要的 1% 权重的方法。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）

### B

- **Backlog（未交付订单）。** 已签约、尚待交付的订单。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Backpressure（反压）。** 服务器满载时让发送方放慢。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **Bandwidth（带宽）。** 一秒能搬运多少数据。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Bare metal（裸机）。** 租用不带任何软件的机器。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Baseline（基线）。** 提升是与什么相比的。首先要问的问题。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Batch（批）。** 芯片一起处理的几个请求。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Batch discount（批量折扣）。** 可以等待的工作享有的较低价格，通常减半。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）
- **Batch job（批量任务）。** 可以等几个小时的工作，例如一夜之间整理一百万份文件。约以半价出售。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Batch size（批大小）。** 有多少请求共用一步。越多越便宜，对每个用户则越慢。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Bedrock。** Amazon 提供多家厂商模型的服务。（[4.4.2 大型云与 GPU 云：六家短简介](../part-4-companies/profiles/02-clouds.md)）
- **Benchmark（基准测试）。** 可供比较的固定测试。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Bit（位）。** 信息的最小单位。16 位的权重占用的空间是 8 位的两倍。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Blended price（混合价格）。** 新读、缓存和写出文字价格的一个平均值。它取决于比例，所以要问清楚。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）
- **Bookings（签约额）。** 已签的订单，无论是否交付。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **Break-even（盈亏平衡点）。** 两种方式成本相同的那一点。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）
- **Bring your own cloud（自带云）。** 卖家的软件在客户自己的云账户中运行。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）

### C

- **Cache-aware routing（缓存感知路由）。** 把请求送到已存有其文字的服务器。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **CacheBlend。** LMCache 制作者的方法，用来重用提示词中间的文字。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Cache discount（缓存折扣）。** 缓存文字便宜多少，往往为 90%。（[2.19.5 API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../part-2-techniques/case-studies/05-prompt-caching-pricing.md)）
- **Cached token（缓存词元）。** 提示词中以前读过的词元，其笔记可以重用。最便宜的一种。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Cache hit rate（缓存命中率）。** 因笔记得到保留而无需重读的提示词词元所占的比例。编程智能体超过 90%。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Cache tier（缓存层级）。** 芯片内存、服务器内存、硬盘、网络存储这个次序中的一层架子。每一层都比前一层更大、更慢。（[2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md)）
- **Calibration（校准）。** 运行一些示例文字，为舍入找到合适的缩放系数。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Capital expenditure（资本支出）。** 花在机器和建筑上的钱。缩写：capex。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）
- **Cascade（级联）。** 先问小模型，需要时才问大模型。（[2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md)）
- **Chain of thought（思维链）。** 问题与答案之间写出的步骤。（[2.18.11 推理型模型与智能体](../part-2-techniques/breakthroughs/11-reasoning-agents.md)）
- **Chat template（聊天模板）。** 模型预期的角色和轮次格式。如果它不对，答案就变差。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Chiplet（小芯片）。** 一个封装中几块小芯片之一。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Chunked prefill（分块预填充）。** 把长提示词分段读取，穿插在别人等待的词语之间。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **Closed loop, open loop（闭环、开环）。** 两种测试方式：得到答案后才发新请求，或按固定的时钟发送。两者结果不同。（[3.16 性能的测量与调试](../part-3-frameworks/3.16-measuring-performance.md)）
- **Coding agent（编程智能体）。** 阅读并修改程序代码的智能体。Claude Code、Codex 和 Cursor 就是例子。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）
- **Cog。** Replicate 用来打包模型的程序。（[4.6.7 丢掉的领先](../part-4-companies/case-studies/07-lost-lead.md)）
- **Cold start（冷启动）。** 从“关闭”到第一个答案的时间。对大模型要一分钟或更久。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）
- **Collective operation（集合通信）。** 所有芯片交换结果的步骤。在大的组中往往是拖慢速度的环节。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **Commit（提交）。** 程序历史中一次被接受的改动。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）
- **Commodity（大路货）。** 各家卖家都一样的产品，所以只看价格。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Company claim（公司自称）。** 只有卖家自己测量过的数字。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Compiler（编译器）。** 把程序或模型变成一款芯片上的快速指令的程序。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）
- **Compute-bound（受限于计算）。** 算术是瓶颈。读取提示词时就是如此。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Compute commitment（算力承诺）。** 承诺在几年内以某一总额租用芯片。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Compute margin（算力利润率）。** 销售额减去运行模型的成本，往往只计付费用户。不能与毛利率相比。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）
- **Conductor（指挥）。** 我们对许多引擎之上那层软件的称呼，如 Dynamo 或 llm-d。行业用词：orchestrator（编排器）。（[3.15 框架比较与选型指南](../part-3-frameworks/3.15-comparison-guide.md)）
- **Container（容器）。** 把程序和它所需的一切打包在一起，使它在任何地方都能运行。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）
- **Context（上下文）。** 模型此刻能看到的全部文字。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）
- **Context window（上下文窗口）。** 模型能接收的最长文字，以词元计。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）
- **Continuous batching（连续批处理）。** 请求在每一步都可以加入和离开，所以没有座位空着。（[2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md)）
- **Copy-on-write（写时复制）。** 两个请求共用一页笔记，直到其中一个改动它。（[2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md)）
- **Cost of revenue（收入成本）。** 账目中的直接成本。各公司的划线方式不同。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）
- **CPU（中央处理器）。** 计算机的普通处理器。它为 GPU 供料、做计划、搬运数据。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **CUDA。** NVIDIA 为自家芯片提供的语言和工具。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **CUTLASS。** NVIDIA 用于最快内核的开源构件。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）

### D

- **Data center（数据中心）。** 装满服务器、配有供电和冷却的建筑。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）
- **Data parallelism（数据并行）。** 一个模型的几份完整副本，各自处理自己的请求。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **Data residency（数据驻留）。** 承诺数据留在某一个国家。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Day-zero support（首日支持）。** 引擎在新模型问世当天就能运行它。此后几周可能仍需修复。（[3.19.5 当天可用，几周后才正确：支持一个新模型](../part-3-frameworks/case-studies/05-day-zero-support.md)）
- **Decode（解码）。** 写出答案，一个词元接一个词元。这里的瓶颈是内存速度。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Dedicated deployment（专用部署）。** 只运行一位客户的模型的芯片。（[5.4 商业模式](../part-5-economics/5.4-business-models.md)）
- **DeepInfer。** DeepSeek 引擎的核心，2026 年 10 月开源。（[4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md)）
- **Denoising step（去噪步骤）。** 图片模型清理噪声的一次处理。次数越少，图片出得越快。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Depreciation（折旧）。** 把机器的价格分摊到使用年限。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）
- **Design house（设计公司）。** 设计芯片而没有工厂的公司。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Design software（设计软件）。** 用来设计芯片的工具。三家公司售出其中的大部分。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Diffusers。** 使用最多的图片模型开源库。（[3.13 媒体与多模态框架](../part-3-frameworks/layers/3.13-media-frameworks.md)）
- **Diffusion model（扩散模型）。** 分几次清理噪声来制作图片的模型。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Disaggregation（分离部署）。** 读取与写出分离的另一种说法。（[2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md)）
- **Distillation（蒸馏）。** 用大模型的答案训练小模型。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）
- **Draft model（草稿模型）。** 负责猜测的小助手。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **DRAM。** 计算机的普通工作内存。（[2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md)）

### E

- **EAGLE。** 一族利用大模型内部状态的猜测器。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Elasticity（弹性）。** 价格下降时需求增长多少。大于 1 时，总支出上升。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）
- **Embedding（嵌入）。** 把文字变成一列数字，使相似的文字彼此靠近。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Encoder（编码器）。** 模型中把图片或声音变成词元的部分。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Endpoint（端点）。** 模型在其后作答的地址。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Epoch AI。** 测量模型及其答案价格的研究机构。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）
- **Eviction（逐出）。** 内存满时丢掉旧笔记。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Evidence grade（证据等级）。** 本库对证明的标记，从 A（独立测试或公开记录）到 E（新闻报道或估计）。[规则](evidence-rules.md)。
- **Expert（专家）。** 混合专家模型中许多小模块之一。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **Expert parallelism（专家并行）。** 把一个模型的专家分布到许多芯片上。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **Expert pruning（专家剪枝）。** 从模型中移除整个专家。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）
- **Explicit caching（显式缓存）。** 由客户标出提示词中要存储的部分。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）

### F

- **Fallback（故障切换）。** 一家卖家或一个模型失效时换到另一个。（[4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md)）
- **Few-step model（少步模型）。** 经过训练，只需一到八次处理而不是约五十次的图片模型。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Fine-tuning（微调）。** 用自己的示例把已完成的模型再训练一点。（[4.5.1 Baseten、Fireworks 与 Together](../part-4-companies/comparisons/01-baseten-fireworks-together.md)）
- **Firecracker。** Amazon 用于极小虚拟机的开源程序。（[3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md)）
- **FlashAttention。** 一种避免往返慢速内存的注意力内核。每个大型引擎都有这个想法。（[2.18.3 FlashAttention](../part-2-techniques/breakthroughs/03-flashattention.md)）
- **FlashInfer。** 为服务而编写的内核库。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **Flex tier（弹性档）。** 较便宜的服务，可能较慢或被拒绝。（[4.5.1 Baseten、Fireworks 与 Together](../part-4-companies/comparisons/01-baseten-fireworks-together.md)）
- **Floating point（浮点数）。** 小数点可以移动的数字，用于很大和很小的值。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **FLOP（浮点运算）。** 用小数点可以移动的数字进行的一次计算。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Fork（分支副本）。** 自走一路的私有或独立的程序副本。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）
- **Foundry（代工厂，芯片）。** 为他人制造芯片的工厂。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Foundry（Microsoft 的服务）。** Microsoft 提供多家厂商模型的服务。（[4.4.2 大型云与 GPU 云：六家短简介](../part-4-companies/profiles/02-clouds.md)）
- **FP16, BF16。** 两种常用的 16 位格式。后者覆盖的范围更宽，精确度较低。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **FP4, NVFP4。** 4 位浮点数，一小组数字共用一个缩放系数。NVFP4 是 NVIDIA 的。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **FP8。** 8 位浮点数。较新芯片上开放模型的常用格式。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Fragmentation（碎片化）。** 内存空闲，却被切成无用的空隙。（[2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md)）
- **Frontier model（前沿模型）。** 当下能力最强的模型之一，通常来自少数大型实验室。（[4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md)）
- **Fusion（融合）。** 把几个步骤合成一个，使数据不必回到内存。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）

### G

- **Gateway（网关）。** 许多卖家前面的一个地址，只有一张账单和一套规则。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Generation（生成）。** 制作答案。写出或解码的另一种说法。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **GGUF。** llama.cpp 用于缩小后模型的文件格式。（[3.7 llama.cpp、ggml 与本地软件栈](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)）
- **Goodput（有效吞吐量）。** 达到承诺速度的工作量。迟到的答案不计。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Goodwill（商誉）。** 收购价格中没有任何单项能解释的部分。（[4.8 交易](../part-4-companies/4.08-deals.md)）
- **GPT-Ada。** OpenAI 的一个会编写内核的模型。它 2026 年 12 月的结果，外人尚无法重复。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **GPTQ。** 2022 年的一种方法，一次处理就把权重舍入为 4 位。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **GPU（图形处理器）。** 带有数千个同时工作的小计算器的芯片。AI 的常用机器。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Grammar（语法）。** 所要求格式的规则。引擎会挡住每个违反规则的词元。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Graph（计算图）。** 写成计算步骤网络的模型。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）
- **Greedy decoding（贪心解码）。** 始终选择可能性最大的下一个词元。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Gross and net revenue（总额收入与净额收入）。** 通过云的销售额可以全额计入，也可以只计自己的份额。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）
- **Gross margin（毛利率）。** 销售额扣除直接成本后剩下的部分。对托管商来说主要是芯片租金。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）
- **Grouped-query attention（分组查询注意力）。** 几组注意力头共用一套键和值。2023 和 2024 年开放模型的常见形式，如今多半只是混合结构的一部分。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Guessing ahead（提前猜测）。** 我们对推测解码的称呼。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）

### H

- **Harness（运行框架）。** 模型周围运行智能体循环的程序。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）
- **HBM（高带宽内存）。** 紧挨着芯片的堆叠内存。它的速度决定模型能写多快。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Hot kernel（热点内核）。** 占用大量时间的内核。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **Hugging Face。** 存放大多数开放模型的图书馆。（[4.4.3 平台与词元卖家：六家短简介](../part-4-companies/profiles/03-platforms.md)）
- **Hybrid model（混合模型）。** 把完整注意力与更便宜的层混合起来的模型。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）

### I

- **Implicit caching（隐式缓存）。** 由卖家自行发现重复的开头。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Inference（推理）。** 运行已完成的模型以得到答案。训练制作模型，推理使用模型。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）
- **Inference engine（推理引擎）。** 同时为许多用户运行一个模型的程序。vLLM 和 SGLang 是最有名的开源引擎。（[3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md)）
- **InferenceX。** 持续测试芯片和引擎的公开网站。曾名 InferenceMAX。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **InfiniBand。** 服务器之间的一种快速网络，常用于 AI。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **INT8, INT4。** 8 位或 4 位的整数。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Interactivity（交互速度）。** 文字对一位读者的显示速度的另一种说法。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Inter-token latency（词元间延迟）。** 一个答案中两个词之间的停顿。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）

### J

- **JAX。** Google 用于构建和训练模型的库。（[3.14 一个框架，多种芯片](../part-3-frameworks/layers/3.14-one-framework-many-chips.md)）
- **Jevons paradox（杰文斯悖论）。** 一种资源使用起来更便宜，反而可能使总用量增加。以经济学家杰文斯（W. Stanley Jevons）命名，他在 1865 年写过煤的问题。（[5.5 需求：推理变便宜，账单会变大吗？](../part-5-economics/5.5-demand.md)）
- **JSON。** 一种程序能读取的简单数据文本格式。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）

### K

- **Kernel（内核）。** 在一种芯片上完成一项计算的小程序。这个词在操作系统中有另一种意思。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **KernelBench。** 检验模型编写内核的能力的测试。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **Kernel launch（内核启动）。** 小程序在芯片上的每一次启动。启动次数多就费时间。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）
- **Knowledge transfer（知识迁移）。** 小模型（学生）从大模型（老师）那里接过来的东西。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）
- **Kubernetes。** 在许多机器上运行容器的常用开源程序。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）
- **KV cache（KV 缓存）。** 模型为读过的每个词元保留的笔记。没有它，每写一个新词都要把全部文字重读一遍。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）
- **KV cache hit（KV 缓存命中）。** 开头部分已经在笔记中的请求。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **KV compression（KV 压缩）。** 笔记写好之后再把它变小，用更少的位数或更少的词元。（[2.4 KV 缓存压缩](../part-2-techniques/cards/2.04-kv-cache-compression.md)）
- **KV offloading（KV 卸载）。** 把笔记从芯片内存移到处理器、硬盘或另一台机器。（[2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md)）
- **KV transfer（KV 传输）。** 把笔记从读取机器送到写出机器。（[2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md)）

### L

- **Large language model（大语言模型）。** 预测文字中下一个词元的模型，因此能回答、翻译和编写代码。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）
- **Latency（延迟）。** 要等多久。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Layer（层）。** 模型中许多相同楼层之一。文字要穿过全部楼层，大模型有 30 至 100 层。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **License（许可证）。** 使用程序或模型所依据的规则。（[4.6.2 把开源引擎变成一家公司](../part-4-companies/case-studies/02-open-source-to-company.md)）
- **License and hire（许可加雇用）。** 买家为一项技术的使用权付钱，并雇用它的人员。公司留了下来。（[4.8 交易](../part-4-companies/4.08-deals.md)）
- **Linear attention（线性注意力）。** 保留固定大小状态、而不是不断增长的笔记的注意力。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **List price（标价）。** 公开的价格。大客户往往付得更少。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）
- **LiteLLM。** 由企业自己运行的免费网关。（[4.4.4 智能体、网关与本地程序：五家短简介](../part-4-companies/profiles/04-agents-gateways-local.md)）
- **llama.cpp。** 用于个人电脑的开源引擎。（[3.7 llama.cpp、ggml 与本地软件栈](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)）
- **LLM。** 大语言模型（large language model）的缩写。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）
- **llm-d。** vLLM 之上、用于 Kubernetes 的开源层，由 Red Hat、Google、IBM 等制作。（[3.5 llm-d 与基于 Kubernetes 的服务](../part-3-frameworks/deep-dives/3.05-llm-d.md)）
- **LMCache。** 在芯片、服务器、硬盘和网络之间搬运笔记的开源程序。（[3.6 LMCache、Mooncake Store 与缓存层](../part-3-frameworks/deep-dives/3.06-cache-layer.md)）
- **LM Studio。** 用于本地模型的桌面程序。（[4.4.4 智能体、网关与本地程序：五家短简介](../part-4-companies/profiles/04-agents-gateways-local.md)）
- **Load balancer（负载均衡器）。** 把请求分配到各服务器的程序。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **Load imbalance（负载不均）。** 某些专家或服务器的工作远多于其他。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **Lock-in（锁定）。** 很高的更换成本，不论是有意还是无意造成的。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Logits（原始得分）。** 模型对所有可能的下一个词元给出的原始分数。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **LoRA。** 不改动权重就能改变模型行为的小附件。许多附件可以共用一个模型。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **LPU。** Groq 的芯片。内存全部在芯片自身上，所以非常快，但装得少。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）

### M

- **Maintainer（维护者）。** 可以接受改动的人。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）
- **Mantle。** Amazon 服务 Bedrock 底下的引擎。（[4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md)）
- **Marketplace（市场平台）。** 许多卖家提供同样模型的商店。（[4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md)）
- **Matrix multiplication（矩阵乘法）。** 把两张数字表相乘。模型的大部分算术都是它。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **MAX。** Modular 的引擎。（[4.3.10 Modular](../part-4-companies/deep-dives/modular.md)）
- **MCP。** 向模型提供工具的开放标准，由 Anthropic 发起。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Megawatt（兆瓦）。** 租用和建造数据中心所用的单位。一兆瓦约可供应六个 GB300 类的 72 芯片机柜，含冷却。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）
- **Memory-bound（受限于内存）。** 搬运数据是瓶颈。写出答案时就是如此。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Micro virtual machine（微型虚拟机）。** 计算机里面一台有自己操作系统的极小计算机。一道坚固的墙。（[3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md)）
- **MindIE。** 华为用于其昇腾芯片的引擎。（[4.4.1 以软件论芯片公司：八家短简介](../part-4-companies/profiles/01-chip-makers.md)）
- **Mixed pair（混合搭档）。** 共同完成一个答案的两种芯片。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Mixed precision（混合精度）。** 一个模型的不同部分使用不同格式。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Mixture of experts（混合专家）。** 由许多小专家组成的模型，每个词元只用到其中几个。缩写：MoE。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **MLIR。** 用来构建编译器的工具箱。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）
- **MLPerf。** 行业内经过审计的竞赛。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **MLX。** Apple 在自家芯片上运行模型的库。（[3.7 llama.cpp、ggml 与本地软件栈](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)）
- **Moat（护城河）。** 阻止对手照搬一门生意的东西。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Model（模型）。** 一张非常大的数字表，以及用它计算的配方。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）
- **Model router（模型路由器）。** 为每个问题挑选模型的程序。（[2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md)）
- **Mojo。** Modular 用来编写内核的编程语言。（[4.3.10 Modular](../part-4-companies/deep-dives/modular.md)）
- **Mooncake。** 月之暗面共享的笔记存储。其传输软件自 2024 年 11 月起开源，存储自 2025 年 3 月起开源。（[2.18.9 以缓存为系统的中心](../part-2-techniques/breakthroughs/09-mooncake.md)）
- **Multi-head latent attention（多头潜在注意力）。** DeepSeek 的形式：笔记以压缩后的形态存储。缩写：MLA。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Multimodal（多模态）。** 不只接收文字，还接收图片和声音等。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Multiple（倍数）。** 估值除以年销售额。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **Multi-query attention（多查询注意力）。** 所有注意力头共用一套键和值。笔记比分组时更小，有一些损失。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Multi-token prediction（多词元预测）。** 作为模型一部分训练出来的猜测器。缩写：MTP。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **MXFP4。** 几家芯片厂商的开放 4 位格式。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）

### N

- **Neocloud（新兴云）。** 主要靠出租 AI 芯片为生的年轻的云。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **N-gram lookup（N 元查找）。** 从前面的文字中抄写来猜测。免费，适合编辑代码。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Nightly build（每夜构建版）。** 程序的最新状态，每晚构建，尚未测试。（[3.19.5 当天可用，几周后才正确：支持一个新模型](../part-3-frameworks/case-studies/05-day-zero-support.md)）
- **NIM。** NVIDIA 把模型与引擎打包在一起的产品。约自 2026 年 8 月起免费。支持服务收费。（[4.3.14 NVIDIA 的推理软件](../part-4-companies/deep-dives/nvidia.md)）
- **NIXL。** NVIDIA 的开源库，用来在机器和各层架子之间搬运笔记和权重。（[3.6 LMCache、Mooncake Store 与缓存层](../part-3-frameworks/deep-dives/3.06-cache-layer.md)）
- **Notes（笔记）。** 我们对 KV 缓存的称呼：模型为读过的文字所保留的内容。（[1.3 KV 缓存](../part-1-foundations/1.3-kv-cache.md)）
- **NVIDIA Dynamo。** NVIDIA 在引擎之上的开源层：路由、分离、规划。（[3.4 NVIDIA Dynamo](../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md)）
- **NVLink。** NVIDIA 在一台机器或一个机柜的芯片之间的快速连接。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）

### O

- **Ollama。** 通往本地模型最方便的门。大多在 llama.cpp 上运行。（[4.4.4 智能体、网关与本地程序：五家短简介](../part-4-companies/profiles/04-agents-gateways-local.md)）
- **On demand（按需）。** 按小时或秒租用的芯片，更贵，而且没有保证。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）
- **ONNX。** 在各工具之间搬运模型的开放文件格式。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）
- **OpenAI-compatible（兼容 OpenAI）。** 使用与 OpenAI 服务相同的接口，所以客户改一个地址就能更换卖家。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **OpenAI Triton。** 指内核语言，用来区别于 NVIDIA 的同名服务程序。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **Open core（开放核心）。** 基础部分免费，附加功能收费。（[4.6.2 把开源引擎变成一家公司](../part-4-companies/case-studies/02-open-source-to-company.md)）
- **OpenRouter。** 我们所知最大的词元市场平台。（[4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md)）
- **Open source（开源）。** 任何人都可以依据许可证阅读、使用和修改的程序代码。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）
- **Open-weight model（开放权重模型）。** 任何人都能下载其权重的模型。它的训练数据往往保密。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Operating margin（营业利润率）。** 销售额扣除直接成本、人员、研究和销售费用后剩下的部分。（[5.3 利润去了哪里](../part-5-economics/5.3-margins.md)）
- **Operating point（工作点）。** 服务在其速度与工作量曲线上运行的那一点。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Operator（算子）。** 模型中的一个步骤，例如把两张表相乘。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）
- **Outlier（离群值）。** 罕见的极大值，它会破坏邻近数字的舍入。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Output token（输出词元）。** 模型写出的词元。价格是它读取的词元的几倍。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Overlap scheduling（重叠调度）。** 芯片还在做这一步时，处理器就已在规划下一步。（[3.2 SGLang](../part-3-frameworks/deep-dives/3.02-sglang.md)）

### P

- **Packaging（封装）。** 把芯片和内存连成一个部件。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Page（页）。** 一小块笔记，在 vLLM 中对应 64 个词元（2026 年 11 月之前为 16 个）。（[2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md)）
- **PagedAttention。** vLLM 2023 年的想法：把笔记存放在小页中，哪里有空位就放哪里。（[2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md)）
- **Parameters（参数）。** 权重的另一种说法。“70B”表示 700 亿个。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Pareto front（帕累托前沿）。** 速度与工作量曲线上最好的各点。没有别的点在两方面都更好。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Percentile（百分位数）。** P90 的意思是：十个请求中有九个至少这么好。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Pipeline parallelism（流水线并行）。** 给每块芯片分配一部分层，就像流水线上的工位。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **Plug-in（插件）。** 给程序增加功能而不改动程序本身的部件。（[3.14 一个框架，多种芯片](../part-3-frameworks/layers/3.14-one-framework-many-chips.md)）
- **Position encoding（位置编码）。** 告诉模型一个词元在文字中处于哪里的信息。它使文字中间部分难以重用。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Post-money（投后估值）。** 含新资金的公司估值。投前估值则不含。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **Precision（精度）。** 每个数字有多少位。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Preemption（抢占）。** 停下一个请求以腾出空间，稍后再继续。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **Prefill（预填充）。** 读取提示词。一次全部读完，所以瓶颈是算术。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Prefill/decode split（预填充与解码分离）。** 在一组机器上读取，在另一组上写出。也叫分离部署。（[2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md)）
- **Prefix（前缀）。** 提示词的开头。如果两个提示词开头相同，这部分的笔记就可以共用。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Prefix caching（前缀缓存）。** 为下一个请求保留共同开头的笔记。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Prepaid credit（预付额度）。** 使用之前付的钱。（[4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md)）
- **Priority tier（优先档）。** 价格更高、速度更快的服务。（[4.5.1 Baseten、Fireworks 与 Together](../part-4-companies/comparisons/01-baseten-fireworks-together.md)）
- **Process node（工艺节点）。** 芯片制造的一代，例如 3 纳米。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Prompt（提示词）。** 发送给模型的一切：问题、指示，以及前面的全部文字。（[0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md)）
- **Prospectus（招股书）。** 公司在股票上市之前必须公布的文件。了解年轻公司的最佳公开来源。（[4.6.5 一场价格战](../part-4-companies/case-studies/05-price-war.md)）
- **Pruning（剪枝）。** 剪掉不太重要的权重、层或专家。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）
- **PUE（电能使用效率）。** 整个机房的用电除以机器的用电。1.2 表示冷却和损耗占 20%。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）
- **Pull request（合并请求）。** 对程序提出的、由别人检查的改动。（[3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md)）
- **PyTorch。** 使用最多的、用于构建和训练模型的开源库。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）

### Q

- **Quantization（量化）。** 用更少的位数存储数字，使模型更小、更快。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Quantization-aware training（量化感知训练）。** 训练模型时就已对数字做舍入。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Query, key, value（查询、键、值）。** 注意力中的三个角色：一个词元寻找什么，它以什么作为标签，它给出什么。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Queue（队列）。** 引擎前面的等候队伍。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）

### R

- **Rack-scale system（机柜级系统）。** 作为一台机器工作的整个机柜，例如 NVIDIA 有 72 块芯片的 NVL72。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **RadixAttention。** SGLang 自行发现共同开头的方法，用一棵包含缓存中全部文字的树。（[2.18.7 RadixAttention 与缓存词元的价格](../part-2-techniques/breakthroughs/07-radixattention.md)）
- **Radix tree（基数树）。** 开头相同的文字共用一根树枝的树。SGLang 用它保存笔记。（[2.18.7 RadixAttention 与缓存词元的价格](../part-2-techniques/breakthroughs/07-radixattention.md)）
- **Rate limit（速率限制）。** 客户一分钟可以发送多少请求或词元。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）
- **Ray。** 把工作分布到许多机器上的程序，由 Anyscale 主导。（[4.3.12 Anyscale](../part-4-companies/deep-dives/anyscale.md)）
- **RDMA（远程直接内存访问）。** 读取另一台机器的内存，而不打扰它的处理器。（[2.5 KV 缓存卸载与存储分层](../part-2-techniques/cards/2.05-kv-cache-offloading.md)）
- **Reading and writing apart（读取与写出分离）。** 我们对 disaggregation 的称呼，也叫“分离”：两组机器，一组预填充，一组解码。（[2.8 预填充与解码分离](../part-2-techniques/cards/2.08-prefill-decode-split.md)）
- **Real-time video（实时视频）。** 制作速度与观看速度一样快的视频。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Reasoning effort（思考强度）。** 模型可以思考多久的设置。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Reasoning model（推理型模型）。** 在回答之前写出思考过程的模型。答案更好，词元多得多。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Recognized revenue（已确认收入）。** 按会计规则在该期间内赚得的销售额。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **Recorded launch（录制式启动）。** 把模型一步的命令录制一次再回放，使处理器不拖慢芯片。（[2.1 内核、编译器与图优化](../part-2-techniques/cards/2.01-kernels-compilers-graph.md)）
- **Red Hat AI Inference Server。** 收费并长期支持的 vLLM 版本。（[4.3.13 Red Hat](../part-4-companies/deep-dives/red-hat.md)）
- **Redundant experts（冗余专家）。** 繁忙专家的备用副本。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **Reference design（参考设计）。** 芯片厂商免费送出的完整范例。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Reinforcement learning（强化学习）。** 用奖励训练：好的答案得到加强。它需要大量的推理。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Reproducible（可重复）。** 别人可以运行同样的测试并得到同样的结果。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Reranker（重排序模型）。** 按匹配程度给搜索结果排序的小模型。
- **Reserved capacity（预留容量）。** 租用几个月或几年的芯片，较便宜，闲置时也要付钱。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）
- **Retrieval（检索）。** 取来合适的文件并放进提示词。常称 RAG。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Reward hacking（奖励作弊）。** 模型找到办法通过测试，却没有完成工作。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **ROCm。** AMD 对应 NVIDIA CUDA 的软件。（[3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../part-3-frameworks/case-studies/06-rocm-amd.md)）
- **Rollout（试跑）。** 用奖励训练时尝试的一个答案或一项任务。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Roofline（屋顶线）。** 显示一项工作受限于算术还是内存的图。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Router (in a model)（模型内的路由器）。** 为每个词元挑选专家的小部件。不是服务器前面的路由器。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **RTP-LLM。** 阿里巴巴自己的引擎。（[4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md)）
- **Run rate（年化收入）。** 把一个月或一个季度推算成一年。不是一年的销售额。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）

### S

- **Sampling（采样）。** 从模型的概率清单中选出下一个词元。不总是可能性最大的那个。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Sandbox（沙箱）。** 一台封闭的计算机，智能体可以在里面运行代码而不伤及外部。也叫房间。（[3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md)）
- **Scale-out（横向扩展）。** 通过网络把许多机器连起来。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **Scale to zero（缩减到零）。** 没有人调用时把最后一台服务器也关掉。（[4.5.2 Modal 与其他无服务器平台](../part-4-companies/comparisons/02-serverless-platforms.md)）
- **Scale-up（纵向扩展）。** 把芯片紧密连接，使它们像一块大芯片那样工作。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **Scheduler（调度器）。** 引擎中决定下一步为谁服务的部分。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **Search loop（搜索循环）。** 编写，测量，保留最好的，再试一次。每个由 AI 编写内核的系统的核心。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **Seat, slot（座位、槽位）。** 一个请求在运行中的批里所占的位置。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Second source（第二货源）。** 同一部件的第二家制造商。对词元来说有几十家。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Seed round（种子轮）。** 来自专业投资者的第一笔资金。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **SemiAnalysis。** 研究芯片和 AI 的公司。它运营公开基准测试 InferenceX。（[3.16 性能的测量与调试](../part-3-frameworks/3.16-measuring-performance.md)）
- **Service level objective（服务等级目标）。** 一项服务对自己承诺的速度。缩写：SLO。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Serving（提供服务）。** 把模型作为面向许多用户的服务来运行。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Session（会话）。** 一位用户或一个智能体的整段对话，由许多前后相连的请求组成。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Session affinity（会话亲和）。** 让一段对话留在同一台服务器上。（[2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md)）
- **SGLang。** vLLM 最接近的开源对手，擅长共用文字和新模型。（[3.2 SGLang](../part-3-frameworks/deep-dives/3.02-sglang.md)）
- **Sliding window（滑动窗口）。** 在某些层中只看最近几千个词元。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Smaller numbers（更小的数字）。** 我们对量化的称呼。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Small language model（小语言模型）。** 有几十亿权重、能在一块芯片或手机上运行的模型。（[2.12 模型路由、级联与小模型](../part-2-techniques/cards/2.12-model-routing-cascades.md)）
- **SmoothQuant。** 把极端值从激活值转移到权重中的方法。（[2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md)）
- **Snapshot（快照）。** 运行中程序的冻结副本，可以很快唤醒。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）
- **Sparse attention（稀疏注意力）。** 只看文字中选定的部分，而不是全部。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Sparsity（稀疏度）。** 模型中零所占的比例。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）
- **Speculative decoding（推测解码）。** 小助手猜几个词，大模型用一步检查它们。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Speculative edits（推测编辑）。** 猜测智能体编辑文件时大部分内容保持不变。（[2.19.4 Cursor 与 Fireworks：旧文件就是猜测](../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md)）
- **Speech to text（语音转文字）。** 把声音变成文字。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Speed-against-work curve（速度与工作量曲线）。** 一台机器能达到的所有点，从对少数人快，到对许多人便宜。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Spot（可抢占实例）。** 价格低、随时可能被收回的闲置芯片。（[5.6 自建、租用还是买词元](../part-5-economics/5.6-build-rent-buy.md)）
- **Spread experts, wide layout（分散专家、宽布局）。** 我们对大范围专家并行的称呼：一个专家模型的各部分放在许多芯片上。（[2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md)）
- **SRAM。** 芯片自身上非常快的内存。空间小，成本高。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Stable release（稳定版）。** 供实际使用的版本。（[3.19.5 当天可用，几周后才正确：支持一个新模型](../part-3-frameworks/case-studies/05-day-zero-support.md)）
- **State-space model（状态空间模型）。** 把固定大小的状态从一个词元带到下一个词元的模型。Mamba 是其中之一。（[2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md)）
- **Static batching（静态批处理）。** 一批中的所有请求同时开始、同时结束。短的要等长的。（[1.4 批处理与速度—成本曲线](../part-1-foundations/1.4-batching-speed-cost.md)）
- **Step caching（步骤缓存）。** 把图片模型一次处理的结果重用于下一次。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Stored text（已存储的文字）。** 我们对笔记得到保留、因此无需重读的文字的称呼。行业用词：cached tokens（缓存词元）。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Strategic investor（战略投资者）。** 同时为自己的业务而投资的公司，例如芯片厂商。（[4.3.14 NVIDIA 的推理软件](../part-4-companies/deep-dives/nvidia.md)）
- **Streaming（流式输出）。** 每个词元一准备好就发送，使用户能跟着读。（[0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md)）
- **Structured output（结构化输出）。** 强制答案符合固定格式，例如表格或 JSON。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Subagent（子智能体）。** 智能体为自己工作的一部分启动的助手。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）
- **Subprocessor（分包处理方）。** 可能看到客户数据的供应商。许多公司公布清单。（[4.5.1 Baseten、Fireworks 与 Together](../part-4-companies/comparisons/01-baseten-fireworks-together.md)）
- **Superoptimizer（超级优化器）。** 搜索结果相同的最短程序的程序。1987 年的想法。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **Support contract（支持合同）。** 为免费程序的修复、答疑和长期维护版本付的钱。（[4.3.13 Red Hat](../part-4-companies/deep-dives/red-hat.md)）
- **Switching cost（更换成本）。** 客户离开要付出的代价。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Synthetic workload（合成工作负载）。** 编造的或随机的文字。它会掩盖缓存和猜测的效果。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **System prompt（系统提示词）。** 程序放在每个问题之前的固定指示。对所有用户都相同，所以可以存储。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）

### T

- **Tail latency（尾部延迟）。** 最不走运的少数人的等待时间。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Take rate（抽成比例）。** 市场平台留下的钱所占的比例。（[4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md)）
- **Tape-out（流片）。** 芯片设计送往工厂的那一天。可以用来形容一次无法更改的模型发布。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **Teacher, student（老师、学生）。** 蒸馏中的大模型和小模型。（[2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)）
- **Temperature（温度）。** 选择下一个词元时有多大胆的设置。为零时始终选择可能性最大的。（[2.7 推测解码与多词元预测](../part-2-techniques/cards/2.07-speculative-decoding.md)）
- **Tensor parallelism（张量并行）。** 把每一层切成片，每块芯片一片。（[2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md)）
- **TensorRT。** NVIDIA 用于已完成模型的编译器，擅长图片。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）
- **TensorRT-LLM。** NVIDIA 自己的开源引擎。（[3.3 NVIDIA TensorRT-LLM](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)）
- **Text to speech（文字转语音）。** 把文字变成声音。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **TFLOP/s（每秒万亿次浮点运算）。** 一秒内一万亿次计算。包装盒上的数字，很少达到。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **TGI。** Hugging Face 的引擎，自 2025 年 12 月起只做维护。（[3.19.3 守着大门，屋里已空：Hugging Face 的 TGI](../part-3-frameworks/case-studies/03-tgi-maintenance.md)）
- **Thinking tokens（思考词元）。** 推理型模型在回答之前写出的词元。客户为它们付钱，往往却看不到。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）
- **Throughput（吞吐量）。** 整台机器一秒内完成的工作。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **TileRT。** Tile-AI 团队的闭源引擎。在一项中立测试中，它在正常速度下与 SGLang 持平，在高速度下领先，其读取芯片运行的是免费的 vLLM。（[4.5.4 私有引擎对开源引擎](../part-4-companies/comparisons/04-private-vs-open-engines.md)）
- **Time to first token（首词元时间）。** 第一个词出现要等多久。缩写：TTFT。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Time to live（保留时间）。** 存储的笔记保留多久，例如五分钟或一小时。（[2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md)）
- **Token（词元）。** 词语的一小段，在英文中约四个字母。计量文字和计费的单位。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Tokenizer（分词器）。** 把文字切成词元、再拼接起来的程序。（[0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md)）
- **Token mask（词元掩码）。** 下一步允许和禁止的词元清单，用来强制某种格式。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Token price（词元价格）。** 卖家对一百万词元的要价，新读的、缓存的和写出的分开计算。（[5.2 价格的变迁](../part-5-economics/5.2-prices.md)）
- **Tokens per second per user（每用户每秒词元）。** 文字对一位读者显示得有多快。（[0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md)）
- **Tool（工具）。** 智能体可以调用的程序：搜索、计算器、终端。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Tool call（工具调用）。** 以固定格式写成的答案，要求一个程序做某件事，例如搜索。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Tool-call parser（工具调用解析器）。** 引擎中把模型的话变成合规工具指令的部件。常见的错误来源。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **torch.compile。** PyTorch 内部的编译器。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）
- **Total cost of ownership（总拥有成本）。** 一台机器一生的全部成本：价格、电力、场地、人员、利息。缩写：TCO。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）
- **TPU。** Google 自己的 AI 芯片。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Trace（请求轨迹）。** 真实请求的记录，可以在测试中回放。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）
- **Training（训练）。** 给模型看大量文字或图片并调整其权重，从而制作出模型。（[0.1 一页总图](../part-0-start-here/0.1-one-page-map.md)）
- **Training by trial（试错训练）。** 我们对强化学习的称呼：模型作答，得到一个分数，再调整模型。（[3.15 框架比较与选型指南](../part-3-frameworks/3.15-comparison-guide.md)）
- **Trainium。** Amazon 自己的 AI 芯片。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Transformer。** 自 2017 年以来几乎所有大语言模型背后的设计。（[1.1 预填充与解码](../part-1-foundations/1.1-prefill-and-decode.md)）
- **Triton。** OpenAI 用 Python 编写内核的语言。NVIDIA 也有一个同名的服务程序。（[3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md)）
- **Turn（轮次）。** 人对智能体的一次请求，连同随后的全部调用。有些论文把每一次调用都叫一轮。（[2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md)）
- **TVM。** 2018 年面向许多芯片的开源编译器。OctoML 建立在它之上。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）

### U

- **Unit economics（单位经济）。** 产品的一个单位赚多少、花多少。（[5.4 商业模式](../part-5-economics/5.4-business-models.md)）
- **Unit test（单元测试）。** 对一段代码的小型自动检查。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **Upstream（上游）。** 一个项目的主要公开版本，与私有副本相对。（[3.14 一个框架，多种芯片](../part-3-frameworks/layers/3.14-one-framework-many-chips.md)）
- **Useful life（使用年限）。** 公司给一块芯片算多少年，通常为四至六年。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

### S

- **µSmith。** 由智能体编写整个引擎的系统。用 Claude 建造。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）

### U

- **Utilization（利用率）。** 芯片有多忙。这个词有几种意思，所以要问清是哪一种。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

### V

- **VAE（变分自编码器）。** 把内部的小图变成真正的图片、再变回去的部分。（[2.14 多模态与媒体生成](../part-2-techniques/cards/2.14-multimodal-media.md)）
- **Valuation（估值）。** 投资者认为一家公司值多少，依据最近一次股份的价格。（[4.6.1 推理云的估值为何如此之高](../part-4-companies/case-studies/01-valuations.md)）
- **Verifier（验证器）。** 检查内核是否正确的程序。（[2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md)）
- **Vertical integration（垂直整合）。** 一家公司拥有链条中的几个环节。（[6.1 哪一层拿走价值？](../part-6-synthesis/6.1-value-capture.md)）
- **vLLM。** 使用最多的开源引擎，2023 年始于伯克利。名称归一个基金会所有。（[3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md)）
- **Vocabulary（词表）。** 模型认识的全部词元的清单，往往为 100,000 至 200,000 个。（[2.15 结构化输出、工具调用与智能体](../part-2-techniques/cards/2.15-structured-output-agents.md)）
- **Voice agent（语音智能体）。** 在电话中倾听、思考和说话的程序。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）

### W

- **Wafer-scale chip（晶圆级芯片）。** 像整片晶圆那么大的芯片。Cerebras 制造这种芯片。（[3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md)）
- **Warm pool（预热池）。** 随时待命、等待时也要花钱的服务器。（[3.11 编排与路由](../part-3-frameworks/layers/3.11-orchestration-routing.md)）
- **Warm-up（预热）。** 最初的几次运行，速度较慢，不应计入。（[3.16 性能的测量与调试](../part-3-frameworks/3.16-measuring-performance.md)）
- **Weights（权重）。** 构成模型的数字。大模型有几千亿个。也叫参数。（[1.2 内存、带宽与屋顶线](../part-1-foundations/1.2-memory-bandwidth-roofline.md)）
- **Word error rate（词错误率）。** 转写稿中错误词语所占的比例。（[4.4.5 图片、视频与语音：五家短简介](../part-4-companies/profiles/05-media-and-voice.md)）
- **Workload（工作负载）。** 流量的种类：提示词和答案有多长，同时来多少个，有多少重复。（[1.5 工作负载](../part-1-foundations/1.5-workloads.md)）

### X

- **XGrammar。** 在大多数引擎中强制答案符合所要求格式的库。（[3.12 结构化输出与智能体运行时](../part-3-frameworks/layers/3.12-structured-output-runtimes.md)）
- **XLA。** Google 的编译器，用于其 TPU。（[3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md)）

### Y

- **Yield（良率）。** 合格芯片所占的比例。对托管商来说，最接近的是付费小时的比例。（[5.1 从第一性原理看每个词元的成本](../part-5-economics/5.1-cost-per-token.md)）

### Z

- **Zero data retention（零数据保留）。** 承诺不存储文字。（[4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md)）

## 相关页面

- [0.1 一页总图](../part-0-start-here/0.1-one-page-map.md) · [0.2 一个请求的一生](../part-0-start-here/0.2-life-of-one-request.md) · [0.3 如何看懂一条性能宣称](../part-0-start-here/0.3-reading-performance-claims.md) · [抽认卡](flashcards.md)
