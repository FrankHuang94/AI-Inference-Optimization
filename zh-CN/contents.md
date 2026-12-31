# 按问题列出的所有页面

> 仅供参考的中文译文，以[英文目录](../docs/README.md)为准。图中文字为英文。

<!-- source: docs/README.md sha256:77dc28fe8503e777 -->

每一页都列出它回答的问题和阅读时间（按英文原文计算）。第一次来？[快速通道](reference/fast-path.md)有三条路线，[术语表](../docs/reference/glossary.md)解释各个词。

**可以动手操作的页面**（英文，下载后用浏览器打开）：[批处理模拟器](../docs/interactive/batching-simulator.html) · [突破时间线](../docs/interactive/breakthrough-timeline.html) · [自建还是购买计算器](../docs/interactive/build-against-buy-calculator.html) · [公司市场地图](../docs/interactive/company-market-map.html) · [每词元成本模型](../docs/interactive/cost-per-token-model.html) · [框架比较浏览器](../docs/interactive/framework-comparison-explorer.html) · [KV 缓存计算器](../docs/interactive/kv-cache-calculator.html) · [预填充与解码分离模拟器](../docs/interactive/prefill-decode-split-simulator.html) · [前缀缓存模拟器](../docs/interactive/prefix-cache-simulator.html) · [价格历史浏览器](../docs/interactive/price-history-explorer.html) · [请求生命周期浏览器](../docs/interactive/request-lifecycle-explorer.html) · [屋顶线浏览器](../docs/interactive/roofline-explorer.html) · [推测解码模拟器](../docs/interactive/speculative-decoding-simulator.html) · [技术叠加计算器](../docs/interactive/technique-stacking-calculator.html) · [公司数据库](../docs/database.html)

**本库如何运作：** [证据规则](reference/evidence-rules.md) · 以下为英文：[图表规范](../docs/reference/visual-style.md) · [数据指南](../docs/reference/data-schema.md) · [核实日志](../docs/reference/verify-log.md) · [对早期各库的审查](../docs/reference/audit-of-earlier-repos.md) · [进度](../PROGRESS.md)

## 第 0 部分：从这里开始

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 0.1 | [一页总图](part-0-start-here/0.1-one-page-map.md) | 有哪些组成部分，谁处在哪里？ | 9 |
| 0.2 | [一个请求的一生](part-0-start-here/0.2-life-of-one-request.md) | 时间和钱都花到哪里去了？ | 10 |
| 0.3 | [如何看懂一条性能宣称](part-0-start-here/0.3-reading-performance-claims.md) | 同一组数据怎么能既说一个机柜快 3 倍，又说快 81 倍？ | 11 |

## 第一部分：基础

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 1.1 | [预填充与解码](part-1-foundations/1.1-prefill-and-decode.md) | 为什么同一个模型的表现像两个不同的程序？ | 11 |
| 1.2 | [内存、带宽与屋顶线](part-1-foundations/1.2-memory-bandwidth-roofline.md) | 为什么运算能力更强的芯片可能一点也不更快？ | 10 |
| 1.3 | [KV 缓存](part-1-foundations/1.3-kv-cache.md) | 缓存是什么，它会变得多大，为什么它塑造了整个行业？ | 11 |
| 1.4 | [批处理与速度—成本曲线](part-1-foundations/1.4-batching-speed-cost.md) | 为什么同一台机器的每词元成本可以相差二十倍？ | 10 |
| 1.5 | [负载](part-1-foundations/1.5-workloads.md) | 流量的类型如何改变该优化什么？ | 10 |

## 第二部分：优化技术

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 2.0 | [推理是如何变快的：一部历史](part-2-techniques/2.00-history.md) | 哪些突破改变了这个领域，谁赚到了钱？ | 26 |
| 2.1 | [内核、编译器与图优化](../docs/part-2-techniques/cards/2.01-kernels-compilers-graph.md)（英文） | 为什么同一块芯片换个软件，运行同一个模型能快好几倍？ | 19 |
| 2.2 | [高效注意力设计](../docs/part-2-techniques/cards/2.02-efficient-attention.md)（英文） | 模型保留的笔记如何在两年里缩小到百分之一？ | 18 |
| 2.3 | [前缀缓存与缓存复用](../docs/part-2-techniques/cards/2.03-prefix-caching.md)（英文） | 为什么同一个智能体任务，读取费用可以是 27 美分，也可以是 2.76 美元？ | 18 |
| 2.4 | [KV 缓存压缩](../docs/part-2-techniques/cards/2.04-kv-cache-compression.md)（英文） | 服务器真正使用的是哪种缩小笔记的方法？ | 19 |
| 2.5 | [KV 缓存卸载与存储分层](../docs/part-2-techniques/cards/2.05-kv-cache-offloading.md)（英文） | 什么时候取回旧笔记比重读文字更快？ | 18 |
| 2.6 | [量化与数值格式](../docs/part-2-techniques/cards/2.06-quantization.md)（英文） | 更少的位数省下什么，短测试又掩盖了什么？ | 19 |
| 2.7 | [推测解码与多词元预测](../docs/part-2-techniques/cards/2.07-speculative-decoding.md)（英文） | 模型如何在写一个词的时间里写出好几个，什么时候会适得其反？ | 20 |
| 2.8 | [预填充与解码分离](../docs/part-2-techniques/cards/2.08-prefill-decode-split.md)（英文） | 读取和写出该不该放在不同的机器上？ | 20 |
| 2.9 | [部署专家模型（混合专家）](../docs/part-2-techniques/cards/2.09-moe-serving.md)（英文） | 为什么按每块芯片算，32 块有时比四块产出更多？ | 19 |
| 2.10 | [并行与机柜级服务](../docs/part-2-techniques/cards/2.10-parallelism-rack-scale.md)（英文） | 72 芯片的机柜买到了什么，什么时候是浪费？ | 20 |
| 2.11 | [调度与缓存感知路由](../docs/part-2-techniques/cards/2.11-scheduling-routing.md)（英文） | 同样的服务器，换一扇更聪明的门，怎么就能做两倍的工作？ | 19 |
| 2.12 | [模型路由、级联与小模型](../docs/part-2-techniques/cards/2.12-model-routing-cascades.md)（英文） | 小模型在前、大模型在后，真的省钱吗？ | 19 |
| 2.13 | [剪枝、稀疏与蒸馏](../docs/part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)（英文） | 模型的哪些部分可以切掉，由谁来修补？ | 20 |
| 2.14 | [多模态与媒体生成](../docs/part-2-techniques/cards/2.14-multimodal-media.md)（英文） | 为什么同一个开放模型，在一家要 4 秒，在另一家要 3 分钟？ | 20 |
| 2.15 | [结构化输出、工具调用与智能体](../docs/part-2-techniques/cards/2.15-structured-output-agents.md)（英文） | 为什么同样的权重，在某些卖家那里每四次工具调用就坏一次？ | 19 |
| 2.16 | [由 AI 编写的推理软件](../docs/part-2-techniques/cards/2.16-ai-written-inference.md)（英文） | 模型能写出让模型变快的代码吗？ | 21 |
| 2.17 | [各种技术如何组合](../docs/part-2-techniques/2.17-how-techniques-combine.md)（英文） | 一个技巧带来 2 倍，另一个带来 3 倍，合起来是 6 倍吗？ | 18 |
| 2.18.1 | [缩小注意力的内存占用](../docs/part-2-techniques/breakthroughs/01-attention-memory.md)（英文） | 共享笔记，压缩笔记，再只存在少数几层里 | 8 |
| 2.18.2 | [连续批处理](../docs/part-2-techniques/breakthroughs/02-continuous-batching.md)（英文） | 每个词之后都可以加入和离开 | 8 |
| 2.18.3 | [FlashAttention](../docs/part-2-techniques/breakthroughs/03-flashattention.md)（英文） | 慢的是搬运数字，而不是相乘 | 9 |
| 2.18.4 | [PagedAttention 与 vLLM 的诞生](../docs/part-2-techniques/breakthroughs/04-pagedattention.md)（英文） | 一个来自 1960 年代操作系统的想法 | 8 |
| 2.18.5 | [推测解码：从最初的论文到多词元预测](../docs/part-2-techniques/breakthroughs/05-speculative-decoding.md)（英文） | 2018 年连同开源代码一起发表，却有四年几乎无人使用 | 8 |
| 2.18.6 | [低精度推理：从 8 位到 4 位](../docs/part-2-techniques/breakthroughs/06-low-precision.md)（英文） | 从 16 位到 4 位，三群人出于三种动机 | 8 |
| 2.18.7 | [RadixAttention 与缓存词元的价格](../docs/part-2-techniques/breakthroughs/07-radixattention.md)（英文） | 引擎不再丢掉笔记，旧文字有了自己的价格 | 8 |
| 2.18.8 | [预填充与解码分离](../docs/part-2-techniques/breakthroughs/08-prefill-decode-split.md)（英文） | 两件互相干扰的事 | 8 |
| 2.18.9 | [以缓存为系统的中心](../docs/part-2-techniques/breakthroughs/09-mooncake.md)（英文） | 一项聊天服务从宕机中学到了什么 | 8 |
| 2.18.10 | [跨多台机器部署巨型专家模型](../docs/part-2-techniques/breakthroughs/10-giant-moe.md)（英文） | 为什么巨型模型的运行变便宜了 | 9 |
| 2.18.11 | [推理型模型与智能体](../docs/part-2-techniques/breakthroughs/11-reasoning-agents.md)（英文） | 瓶颈在两年里移动了两次 | 9 |
| 2.18.12 | [会写推理代码的 AI 系统](../docs/part-2-techniques/breakthroughs/12-ai-written-code.md)（英文） | 难的是诚实的测试 | 9 |
| 2.19.1 | [Character.AI：重新设计模型及其缓存](../docs/part-2-techniques/case-studies/01-character-ai.md)（英文） | 聊一小时只花一美分，还会太贵吗？ | 9 |
| 2.19.2 | [DeepSeek：V3/R1 推理系统及其账目复算](../docs/part-2-techniques/case-studies/02-deepseek-inference-system.md)（英文） | 著名的 545% 利润率，重算一遍还站得住吗？ | 12 |
| 2.19.3 | [月之暗面：围绕内存构建的聊天服务](../docs/part-2-techniques/case-studies/03-moonshot-mooncake.md)（英文） | 525% 的提升从哪里来，真实流量里还剩多少？ | 11 |
| 2.19.4 | [Cursor 与 Fireworks：旧文件就是猜测](../docs/part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md)（英文） | 模型怎么能每秒写 1,000 个词元？ | 9 |
| 2.19.5 | [API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../docs/part-2-techniques/case-studies/05-prompt-caching-pricing.md)（英文） | 为什么标价更低的卖家可能更贵？ | 9 |
| 2.19.6 | [编程智能体的流量：52 个人的智能体到底发送了什么](../docs/part-2-techniques/case-studies/06-coding-agent-traffic.md)（英文） | 52 个人的智能体到底发送了什么？ | 10 |
| 2.19.7 | [机柜上的 vLLM 与 SGLang：每一步贡献了多少](../docs/part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md)（英文） | 25 倍的提升里，哪一步是机柜的功劳？ | 11 |
| 2.19.8 | [一个生产团队更换引擎：Superhuman](../docs/part-2-techniques/case-studies/08-engine-migration.md)（英文） | 如何在一项繁忙的服务底下更换引擎？ | 10 |
| 2.19.9 | [当优化出错：三个基础设施故障](../docs/part-2-techniques/case-studies/09-when-optimization-goes-wrong.md)（英文） | 三个故障如何隐藏了几个星期？ | 11 |
| 2.19.10 | [同一个模型，不同的答案](../docs/part-2-techniques/case-studies/10-same-model-different-answers.md)（英文） | 两个卖家出售同一个模型，卖的是同一样东西吗？ | 10 |

## 第三部分：框架与软件系统

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 3.0 | [推理软件的发展历程](../docs/part-3-frameworks/3.00-history.md)（英文） | 哪个引擎从哪个引擎那里拿了什么，每个想法何时成为标配？ | 24 |
| 3.1 | [vLLM](../docs/part-3-frameworks/deep-dives/3.01-vllm.md)（英文） | 使用最广的开源引擎是怎么造的，真正由谁控制？ | 22 |
| 3.2 | [SGLang](../docs/part-3-frameworks/deep-dives/3.02-sglang.md)（英文） | 一种写提示词的语言，如何变成 vLLM 最接近的对手？ | 20 |
| 3.3 | [NVIDIA TensorRT-LLM](../docs/part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)（英文） | NVIDIA 的付费产品为什么放弃了 NVIDIA 自己的引擎？ | 20 |
| 3.4 | [NVIDIA Dynamo](../docs/part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md)（英文） | 引擎之上是什么，为什么它几乎全部默认关闭？ | 20 |
| 3.5 | [llm-d 与基于 Kubernetes 的服务](../docs/part-3-frameworks/deep-dives/3.05-llm-d.md)（英文） | 一个请求该为已经读过它文字的服务器等多久？ | 19 |
| 3.6 | [LMCache、Mooncake Store 与缓存层](../docs/part-3-frameworks/deep-dives/3.06-cache-layer.md)（英文） | 为什么给一块内存命名比搬动它更难？ | 19 |
| 3.7 | [llama.cpp、ggml 与本地软件栈](../docs/part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)（英文） | 一个免费程序怎么能在几乎任何机器上运行模型？ | 19 |
| 3.8 | [编译器与图优化](../docs/part-3-frameworks/layers/3.08-compilers.md)（英文） | 大型引擎为什么疏远了它们的编译器？ | 13 |
| 3.9 | [内核与内核语言](../docs/part-3-frameworks/layers/3.09-kernels.md)（英文） | 最内层的程序由谁编写，机器来写之后又会怎样？ | 12 |
| 3.10 | [优化工具包](../docs/part-3-frameworks/layers/3.10-toolkits.md)（英文） | 哪些免费工具能缩小模型，质量和金钱上的代价是什么？ | 13 |
| 3.11 | [编排与路由](../docs/part-3-frameworks/layers/3.11-orchestration-routing.md)（英文） | 从“加一台服务器”到第一个答案之间发生了什么？ | 12 |
| 3.12 | [结构化输出与智能体运行时](../docs/part-3-frameworks/layers/3.12-structured-output-runtimes.md)（英文） | 模型不在写的时候，智能体的请求把时间花在哪里？ | 12 |
| 3.13 | [媒体与多模态框架](../docs/part-3-frameworks/layers/3.13-media-frameworks.md)（英文） | 图片、视频和语音为什么需要别的引擎？ | 12 |
| 3.14 | [一个框架，多种芯片](../docs/part-3-frameworks/layers/3.14-one-framework-many-chips.md)（英文） | “vLLM 可在芯片 X 上运行”到底承诺了什么？ | 12 |
| 3.15 | [框架比较与选型指南](../docs/part-3-frameworks/3.15-comparison-guide.md)（英文） | 哪个引擎适合哪种任务，著名的速度宣称又证明了什么？ | 13 |
| 3.16 | [性能的测量与调试](../docs/part-3-frameworks/3.16-measuring-performance.md)（英文） | 尺子怎么会不准，你又如何察觉？ | 12 |
| 3.17 | [自己动手写一个微型推理引擎](../docs/part-3-frameworks/3.17-tiny-engine.md)（英文） | 用约 500 行代码，每个想法开启后有什么作用？ | 15 |
| 3.18 | [一章讲完硬件](../docs/part-3-frameworks/3.18-hardware.md)（英文） | 软件为每类芯片要做什么不同的事，为什么芯片如今成对使用？ | 23 |
| 3.19.1 | [飞行途中换引擎：vLLM](../docs/part-3-frameworks/case-studies/01-vllm-history.md)（英文） | 所有人都在开车时，怎么换引擎？ | 10 |
| 3.19.2 | [造出引擎又退居幕后的语言：SGLang](../docs/part-3-frameworks/case-studies/02-sglang-history.md)（英文） | 放弃自己的发明时，你留下什么？ | 9 |
| 3.19.3 | [守着大门，屋里已空：Hugging Face 的 TGI](../docs/part-3-frameworks/case-studies/03-tgi-maintenance.md)（英文） | 一份许可证保护了什么，又漏掉了什么？ | 9 |
| 3.19.4 | [芯片公司为何把软件送出去：TensorRT-LLM 与 Dynamo](../docs/part-3-frameworks/case-studies/04-nvidia-opens-software.md)（英文） | 最富有的芯片公司为什么要喂养自家引擎的对手？ | 10 |
| 3.19.5 | [当天可用，几周后才正确：支持一个新模型](../docs/part-3-frameworks/case-studies/05-day-zero-support.md)（英文） | 从“已支持”到“正确”要多久？ | 9 |
| 3.19.6 | [每出一个新模型就重新拉开的差距：AMD 的软件](../docs/part-3-frameworks/case-studies/06-rocm-amd.md)（英文） | 为什么每出一个新模型，差距就重新拉开？ | 12 |

## 第四部分：公司版图

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 4.0 | [这个行业如何形成](../docs/part-4-companies/4.00-history.md)（英文） | 谁试过靠运行模型谋生，后来怎样了？ | 27 |
| 4.1 | [市场地图与十二个类别简介](../docs/part-4-companies/4.01-market-map.md)（英文） | 从用户到芯片之间，谁卖什么，赚多少？ | 41 |
| 4.2 | [公司数据库](../docs/part-4-companies/4.02-database.md)（英文） | 我们知道哪 278 家公司，了解多少？ | 5 |
| 4.3.1 | [Baseten](../docs/part-4-companies/deep-dives/baseten.md)（英文） | 一家估值 260 亿至 300 亿美元的推理公司，拥有什么对手无法复制的东西？ | 15 |
| 4.3.2 | [Fireworks AI](../docs/part-4-companies/deep-dives/fireworks-ai.md)（英文） | 两位知名客户在两周内离开，一家有自研引擎的公司会怎样？ | 16 |
| 4.3.3 | [Together AI](../docs/part-4-companies/deep-dives/together-ai.md)（英文） | 在出租芯片的生意里，响亮的研究名声值多少？ | 15 |
| 4.3.4 | [Modal](../docs/part-4-companies/deep-dives/modal.md)（英文） | 芯片按年卖，怎么按秒卖？ | 15 |
| 4.3.5 | [fal](../docs/part-4-companies/deep-dives/fal.md)（英文） | 一家卖别人模型的店，自己拥有什么？ | 15 |
| 4.3.6 | [DeepInfra](../docs/part-4-companies/deep-dives/deepinfra.md)（英文） | 三十个人能用自己的机器打赢价格战吗？ | 16 |
| 4.3.7 | [Inferact（vLLM）](../docs/part-4-companies/deep-dives/inferact.md)（英文） | vLLM 背后的团队如何用免费的东西赚钱？ | 14 |
| 4.3.8 | [RadixArk（SGLang）](../docs/part-4-companies/deep-dives/radixark.md)（英文） | SGLang 背后的团队为什么说引擎不是它的生意？ | 13 |
| 4.3.9 | [Tensormesh（LMCache）](../docs/part-4-companies/deep-dives/tensormesh.md)（英文） | 会有人为存放模型笔记的货架付钱吗？ | 13 |
| 4.3.10 | [Modular](../docs/part-4-companies/deep-dives/modular.md)（英文） | Qualcomm 花三十亿美元买到了什么？ | 15 |
| 4.3.11 | [Gimlet Labs](../docs/part-4-companies/deep-dives/gimlet-labs.md)（英文） | 一个模型能同时在两家厂商的芯片上运行吗，划算吗？ | 12 |
| 4.3.12 | [Anyscale](../docs/part-4-companies/deep-dives/anyscale.md)（英文） | 一家主导着广泛使用的免费程序的公司值多少？ | 14 |
| 4.3.13 | [Red Hat](../docs/part-4-companies/deep-dives/red-hat.md)（英文） | 谁会为一个静止不动的免费引擎付钱？ | 13 |
| 4.3.14 | [NVIDIA 的推理软件](../docs/part-4-companies/deep-dives/nvidia.md)（英文） | 芯片公司为什么把推理软件送出去？ | 15 |
| 4.3.15 | [硅基流动（SiliconFlow）](../docs/part-4-companies/deep-dives/siliconflow.md)（英文） | 一家词元卖家的账本显示了什么？ | 16 |
| 4.3.16 | [OpenRouter（外卡）](../docs/part-4-companies/deep-dives/openrouter.md)（英文） | 一家抽成 5.5% 的店，如何从下跌的价格中赚钱？ | 16 |
| 4.4 | [三十五家公司短简介](../docs/part-4-companies/profiles/README.md)（英文） | 还有谁，从 Groq 到 VAST Data？ | 10 |
| 4.4.1 | [以软件论芯片公司：八家短简介](../docs/part-4-companies/profiles/01-chip-makers.md)（英文） | 今天的模型有多少真能在每种芯片上运行，又由谁来干活？ | 15 |
| 4.4.2 | [大型云与 GPU 云：六家短简介](../docs/part-4-companies/profiles/02-clouds.md)（英文） | 各家云用什么软件运行模型，开发者得到什么？ | 15 |
| 4.4.3 | [平台与词元卖家：六家短简介](../docs/part-4-companies/profiles/03-platforms.md)（英文） | 当引擎、路由器和芯片都来自别人，卖家还拥有什么？ | 12 |
| 4.4.4 | [智能体、网关与本地程序：五家短简介](../docs/part-4-companies/profiles/04-agents-gateways-local.md)（英文） | 谁在卖模型周围的部件：智能体工作的房间、通往许多模型的门、你自己电脑上的程序？ | 11 |
| 4.4.5 | [图片、视频与语音：五家短简介](../docs/part-4-companies/profiles/05-media-and-voice.md)（英文） | 谁在卖模型做的图片、动态画面和声音，用什么软件？ | 10 |
| 4.4.6 | [更小的模型、更快的内核、存放笔记的货架：五家短简介](../docs/part-4-companies/profiles/06-optimizers-and-stores.md)（英文） | 谁靠把模型变小、把芯片变快或把内存变大谋生？ | 10 |
| 4.5.1 | [Baseten、Fireworks 与 Together](../docs/part-4-companies/comparisons/01-baseten-fireworks-together.md)（英文） | 三家托管商，一个市场：差别在哪里？ | 8 |
| 4.5.2 | [Modal 与其他无服务器平台](../docs/part-4-companies/comparisons/02-serverless-platforms.md)（英文） | 为什么同样的小任务每月花 12 美元，或者 770 美元？ | 8 |
| 4.5.3 | [vLLM 与 Inferact，SGLang 与 RadixArk](../docs/part-4-companies/comparisons/03-inferact-radixark.md)（英文） | 选 vLLM 还是 SGLang，背后的公司重要吗？ | 7 |
| 4.5.4 | [私有引擎对开源引擎](../docs/part-4-companies/comparisons/04-private-vs-open-engines.md)（英文） | 谁更快，又是谁测的？ | 8 |
| 4.5.5 | [fal 与其他图片和视频卖家](../docs/part-4-companies/comparisons/05-media-inference.md)（英文） | 六家店卖同样的模型。差别是什么？ | 8 |
| 4.6.1 | [推理云的估值为何如此之高](../docs/part-4-companies/case-studies/01-valuations.md)（英文） | 要什么成真，一家托管商才值 300 亿美元？ | 9 |
| 4.6.2 | [把开源引擎变成一家公司](../docs/part-4-companies/case-studies/02-open-source-to-company.md)（英文） | 更早的公司如何靠免费程序赚钱？ | 8 |
| 4.6.3 | [编译器创业公司](../docs/part-4-companies/case-studies/03-compiler-startups.md)（英文） | 四家出售速度的公司，为什么最后都归了芯片公司？ | 9 |
| 4.6.4 | [芯片公司为何收购推理软件公司](../docs/part-4-companies/case-studies/04-chip-makers-buy-software.md)（英文） | 买家自己给出了哪些理由？ | 7 |
| 4.6.5 | [一场价格战](../docs/part-4-companies/case-studies/05-price-war.md)（英文） | 48 家卖家同时提供一个模型，会发生什么？ | 9 |
| 4.6.6 | [一个客户搬进来，一个客户搬出去](../docs/part-4-companies/case-studies/06-in-house-and-out.md)（英文） | 什么时候自己运行模型才划算？ | 8 |
| 4.6.7 | [丢掉的领先](../docs/part-4-companies/case-studies/07-lost-lead.md)（英文） | fal 为什么超过了 Replicate？ | 7 |
| 4.7 | [大公司的自有团队](../docs/part-4-companies/4.07-in-house-teams.md)（英文） | 大型实验室自己运行什么，还买什么？ | 10 |
| 4.8 | [交易](../docs/part-4-companies/4.08-deals.md)（英文） | 厂商被卖掉之后，产品会怎样？ | 12 |
| 4.9 | [人物与渊源](../docs/part-4-companies/4.09-people-origins.md)（英文） | 这些公司背后站着哪些实验室？ | 11 |

## 第五部分：经济账

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 5.1 | [从第一性原理看每个词元的成本](../docs/part-5-economics/5.1-cost-per-token.md)（英文） | 生产一个词元要花多少钱，众多输入里哪些重要？ | 11 |
| 5.2 | [价格的变迁](../docs/part-5-economics/5.2-prices.md)（英文） | 词元便宜得有多快，其中多少来自更便宜的计算？ | 15 |
| 5.3 | [利润去了哪里](../docs/part-5-economics/5.3-margins.md)（英文） | 客户为 AI 答案付的一美元里，谁留下多少？ | 12 |
| 5.4 | [商业模式](../docs/part-5-economics/5.4-business-models.md)（英文） | 公司如何为推理收费，每种方式赚什么，又如何失败？ | 10 |
| 5.5 | [需求：推理变便宜，账单会变大吗？](../docs/part-5-economics/5.5-demand.md)（英文） | 智能体、长思考和下跌的价格：买家最后花得更多还是更少？ | 12 |
| 5.6 | [自建、租用还是买词元](../docs/part-5-economics/5.6-build-rent-buy.md)（英文） | 什么时候自己运行模型比买它的词元更划算？ | 13 |

## 第六部分：综合

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| 6.1 | [哪一层拿走价值？](../docs/part-6-synthesis/6.1-value-capture.md)（英文） | 推理的哪一层留住了钱，芯片行业对此有什么启发？ | 14 |
| 6.2 | [由 AI 编写的优化会改变什么](../docs/part-6-synthesis/6.2-ai-written-optimization.md)（英文） | 如果 AI 自己就能写高速推理代码，以优化为产品的公司会怎样？ | 15 |
| 6.3 | [通往 2030 年的几种情景](../docs/part-6-synthesis/6.3-scenarios.md)（英文） | 2030 年的推理生意会是什么样，哪些迹象会提前显现？ | 15 |
| 6.4 | [一百个尽职调查问题](../docs/part-6-synthesis/6.4-diligence-questions.md)（英文） | 想了解这个领域的一家公司，该问什么？ | 15 |
| 6.5 | [一页纸上的九个答案](part-6-synthesis/6.5-nine-answers.md) | 这个库用一刻钟讲完是什么意思，又有多大把握？ | 13 |

## 参考

| 页 | 标题 | 回答什么 | 分钟 |
|---|---|---|---|
| R.1 | [术语表](../docs/reference/glossary.md)（英文） | 这个词用一句大白话说是什么意思？ |  |
| R.2 | [六十篇关键论文](../docs/reference/key-papers.md)（英文） | 哪些论文造就了这个领域，每篇说明了什么，哪些值得你花一个晚上？ | 16 |
| R.3 | [总时间线](../docs/reference/master-timeline.md)（英文） | 技术、引擎、模型、价格、公司和芯片：什么时候发生了什么？ | 11 |
| R.4 | [对话指南](../docs/reference/conversation-guide.md)（英文） | 与工程师、创始人、云销售、买家或投资人谈 AI 推理时，如何跟上并引导谈话？ | 8 |
| R.5 | [快速通道](reference/fast-path.md) | 如果没有时间全读，我该先读什么？ | 4 |
| R.6 | [抽认卡](../docs/reference/flashcards.md)（英文） | 不看答案，你能解释它吗？ | 90 |
