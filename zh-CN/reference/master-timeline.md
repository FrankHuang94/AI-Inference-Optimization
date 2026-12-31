# 总时间线

> 仅供参考的中文译文，以[英文原文](../../docs/reference/master-timeline.md)为准。图中文字为英文。

<!-- source: docs/reference/master-timeline.md sha256:035374d480362831 -->

**类型：** 参考 · **核对日期：** 2026-12-31 · **问题：** 在技术、引擎、模型、价格、公司和芯片各方面，什么时候发生了什么？ · **阅读时间：** 11 分钟

## 要点

- 从 1987 年到 2026 年 12 月的 **94 个事件**，选自 `data/milestones.csv` 中的 1,478 个。
- **★ 标出 18 个转折点。** 由我们挑选。
- 每个日期都是我们找到的第一个公开来源的日期，每一行都链接到它。只有年份或月份的日期，表示来源没有给出具体日子。
- 想搜索和筛选其中的 1,310 个，请打开离线的[突破时间线](../../docs/interactive/breakthrough-timeline.html)。与技术无关的单家公司事件在公司页面上。

（利益冲突说明：Anthropic 是本页作者的开发者。它或它的工具 Claude Code 出现在五行中：2024 年 8 月的缓存文字、2025 年 2 月的 Claude Code、Claude Fable 5.1 的价格、它 2026 年 11 月的上市，以及 µSmith。）

## 整体的形状

![图 1. 先有想法，再有引擎，然后是价格和收购。](../../docs/assets/charts/master-timeline.svg)

**图 1. 先有想法，再有引擎，然后是价格和收购。** 来源：`data/master_timeline.csv`，2026 年 12 月。

## 2016 年之前

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 1987 年 10 月 | [由机器搜索能完成一项工作的最短程序](https://bibtex.github.io/ASPLOS-1987-Massalin.html) | 技术 | 今天由 AI 编写内核背后的想法，已有将近四十年 | [2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 1997 年 12 月 | [ATLAS 在机器上计时，以此调优矩阵代码](https://www.netlib.org/lapack/lawnspdf/lawn131.pdf) | 技术 | 用尝试代替手工来调优 | [2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 2015 年 3 月 9 日 | [蒸馏得名](https://arxiv.org/abs/1503.02531) | 技术 | 小模型向大模型学习 | [2.13 剪枝、稀疏与蒸馏](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |
| 2015 年 4 月 9 日 | [Amazon 以每 1,000 次 0.10 美元出售预测](https://aws.amazon.com/blogs/aws/amazon-machine-learning-make-data-driven-decisions-at-scale/) | 价格 | 我们找到的第一个简单的推理价格 | [4.1 市场地图与十二个类别简介](../part-4-companies/4.01-market-map.md) |

## 2016

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 2 月 16 日 | [Google 开放 TensorFlow Serving](https://research.google/blog/running-your-models-in-production-with-tensorflow-serving/) | 引擎 | 第一个被广泛使用的、为已完成模型提供服务的服务器程序 | [3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md) |
| 6 月 19 日 | [NVIDIA 宣布 GPU Inference Engine，即后来的 TensorRT](https://developer.nvidia.com/blog/production-deep-learning-nvidia-gpu-inference-engine/) | 引擎 | 芯片厂商进入推理软件 | [3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md) |

## 2017

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 1 月 23 日 | [Google 建造由许多小专家组成的层](https://arxiv.org/abs/1701.06538) | 技术 | 今天大型开放模型的根源 | [2.9 部署专家模型（混合专家）](../part-2-techniques/cards/2.09-moe-serving.md) |
| 11 月 29 日 | [Amazon 开放 SageMaker](https://aws.amazon.com/blogs/aws/sagemaker/) | 公司 | 训练一个模型，再为它租一个地址 | [4.0 这个行业如何形成](../part-4-companies/4.00-history.md) |

## 2018

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 2 月 12 日 | [TVM：编译器为许多芯片搜索快速代码](https://arxiv.org/abs/1802.04799) | 技术 | 开启了编译器浪潮 | [3.8 编译器与图优化](../part-3-frameworks/layers/3.08-compilers.md) |
| 4 月 23 日 | [BatchMaker 让请求加入和离开运行中的批](https://par.nsf.gov/servlets/purl/10311675) | 技术 | 连续批处理，早了四年，针对其他网络 | [2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 11 月 7 日 | [Google 研究人员一次猜几个词并一起检查](https://arxiv.org/abs/1811.03115) | 技术 | 提前猜测的第一个完整形式 | [2.18.5 推测解码：从最初的论文到多词元预测](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |

## 2019

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 10 月 23 日 | [OctoML 首次融资 390 万美元](https://siliconangle.com/2019/10/23/octoml-bags-3-9m-optimize-ai-models-multi-platform-world/) | 公司 | 建立在免费编译器 TVM 之上的公司 | [4.6.3 编译器创业公司](../part-4-companies/case-studies/03-compiler-startups.md) |
| 11 月 6 日 | [一层中所有观察者共用一套笔记](https://arxiv.org/abs/1911.02150) | 技术 | 更小的笔记，两年里很少有人使用 | [2.18.1 缩小注意力的内存占用](../part-2-techniques/breakthroughs/01-attention-memory.md) |
| 11 月 6 日 | [MLPerf Inference，行业的共同测试](https://arxiv.org/abs/1911.02549) | 技术 | 宣称可以相互比较 | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) |

## 2020

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 6 月 11 日 | ★ [OpenAI 以内测形式开放 GPT-3 的 API](https://openai.com/index/openai-api/) | 模型 | 自 10 月起按词元出售 | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) |

## 2021

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 7 月 28 日 | [OpenAI 发布 Triton 1.0](https://openai.com/index/triton/) | 引擎 | 用接近 Python 的语言编写内核 | [3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md) |

## 2022

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 3 月 22 日 | [NVIDIA 发布 H100](https://nvidianews.nvidia.com/news/nvidia-announces-hopper-architecture-the-next-generation-of-accelerated-computing) | 芯片 | NVIDIA 第一款支持 8 位浮点数的芯片 | [2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 5 月 27 日 | ★ [FlashAttention 避免往返慢速内存](https://arxiv.org/abs/2205.14135) | 技术 | 说明瓶颈在于搬运数据 | [2.18.3 FlashAttention](../part-2-techniques/breakthroughs/03-flashattention.md) |
| 7 月 11 日 | ★ [Orca 一次规划一个词](https://www.usenix.org/conference/osdi22/presentation/yu) | 技术 | 用于 Transformer 的连续批处理 | [2.18.2 连续批处理](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 8 月 15 日 | [8 位的大模型](https://arxiv.org/abs/2208.07339) | 技术 | 内存减半，还没有更快 | [2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 8 月 22 日 | [Stable Diffusion 开放其权重](https://stability.ai/news-updates/stable-diffusion-public-release) | 模型 | 开启了提供图片服务的市场 | [4.0 这个行业如何形成](../part-4-companies/4.00-history.md) |
| 10 月 31 日 | [GPTQ 一次处理就把权重舍入为 4 位](https://arxiv.org/abs/2210.17323) | 技术 | 私人机器上的大模型 | [2.18.6 低精度推理：从 8 位到 4 位](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 11 月 30 日 | ★ [Google 提出不改变答案的提前猜测规则](https://arxiv.org/abs/2211.17192) | 技术 | 引擎所使用的形式 | [2.18.5 推测解码：从最初的论文到多词元预测](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |
| 11 月 30 日 | ★ [OpenAI 开放 ChatGPT](https://openai.com/index/chatgpt/) | 模型 | 巨大的需求从这里开始 | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) |

## 2023

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 2 月 3 日 | [Hugging Face 给它的引擎 Text Generation Inference 打上版本标签](https://github.com/huggingface/text-generation-inference/tree/v0.2.0) | 引擎 | 第一个流行的开源引擎 | [3.19.3 守着大门，屋里已空：Hugging Face 的 TGI](../part-3-frameworks/case-studies/03-tgi-maintenance.md) |
| 3 月 1 日 | [GPT-3.5 Turbo 的价格是前一个模型的十分之一](https://openai.com/index/introducing-chatgpt-and-whisper-apis/) | 价格 | 距 ChatGPT 三个月 | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) |
| 3 月 10 日 | [llama.cpp 在笔记本电脑上运行 Llama](https://github.com/ggml-org/llama.cpp) | 引擎 | 本地使用从此成为大众爱好 | [3.7 llama.cpp、ggml 与本地软件栈](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) |
| 3 月 14 日 | [OpenAI 发布 GPT-4](https://openai.com/index/gpt-4-research/) | 模型 | 后来更便宜模型的衡量标准 | [5.2 价格的变迁](../part-5-economics/5.2-prices.md) |
| 5 月 22 日 | [几组观察者共用笔记](https://arxiv.org/abs/2305.13245) | 技术 | 2023 和 2024 年开放模型的常见形式 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 6 月 20 日 | ★ [vLLM 问世](https://vllm.ai/blog/2023-06-20-vllm) | 引擎 | 笔记放在小页中，向所有人开放 | [3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md) |
| 7 月 14 日 | [Together 开放其 API](https://www.together.ai/blog/api-announcement) | 公司 | 开放模型的词元成为一种产品 | [4.3.3 Together AI](../part-4-companies/deep-dives/together-ai.md) |
| 7 月 18 日 | [Llama 2 附带开放权重](https://arxiv.org/abs/2307.09288) | 模型 | 让托管商有东西可卖 | [4.0 这个行业如何形成](../part-4-companies/4.00-history.md) |
| 8 月 11 日 | [开放模型的第一个简单词元价格：每百万 3.00 美元](https://www.together.ai/blog/august-2023-pricing-update) | 价格 | 价格曲线的起点 | [4.0 这个行业如何形成](../part-4-companies/4.00-history.md) |
| 8 月 31 日 | [长提示词分段读取](https://arxiv.org/abs/2308.16369) | 技术 | 不再等在长文字后面 | [2.11 调度与缓存感知路由](../part-2-techniques/cards/2.11-scheduling-routing.md) |
| 9 月 9 日 | [NVIDIA 宣布 TensorRT-LLM](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-supercharges-large-language-model-inference-on-nvidia-h100-gpus/) | 引擎 | 它自己对开源引擎的回应 | [3.3 NVIDIA TensorRT-LLM](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) |
| 9 月 12 日 | ★ [PagedAttention 论文](https://arxiv.org/abs/2309.06180) | 技术 | 吞吐量是 2022 年系统的 2 至 4 倍 | [2.18.4 PagedAttention 与 vLLM 的诞生](../part-2-techniques/breakthroughs/04-pagedattention.md) |
| 11 月 30 日 | ★ [读取和写出在分开的机器上](https://arxiv.org/abs/2311.18677) | 技术 | 关于分离的第一篇完整论文 | [2.18.8 预填充与解码分离](../part-2-techniques/breakthroughs/08-prefill-decode-split.md) |
| 12 月 11 日 | [Mixtral 8x7B，第一个流行的开放专家模型](https://mistral.ai/news/mixtral-of-experts/) | 模型 | 引发了围绕单个模型的第一场价格战 | [2.18.10 跨多台机器部署巨型专家模型](../part-2-techniques/breakthroughs/10-giant-moe.md) |
| 12 月 12 日 | ★ [SGLang 自行发现共同的开头](https://arxiv.org/abs/2312.07104) | 技术 | 使长而重复的提示词变便宜 | [2.18.7 RadixAttention 与缓存词元的价格](../part-2-techniques/breakthroughs/07-radixattention.md) |

## 2024

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 1 月 16 日 | [SGLang 可以安装了](https://pypi.org/project/sglang/0.1.3/) | 引擎 | vLLM 有了最接近的对手 | [3.2 SGLang](../part-3-frameworks/deep-dives/3.02-sglang.md) |
| 3 月 18 日 | [NVIDIA 发布 GB200 NVL72](https://developer.nvidia.com/blog/nvidia-gb200-nvl72-delivers-trillion-parameter-llm-training-and-real-time-inference/) | 芯片 | 72 块芯片像一块那样工作 | [2.10 并行与机柜级服务](../part-2-techniques/cards/2.10-parallelism-rack-scale.md) |
| 5 月 6 日 | ★ [DeepSeek-V2 每百万词元读入 1 元、写出 2 元](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray) | 价格 | 引发了中国的价格战 | [4.6.5 一场价格战](../part-4-companies/case-studies/05-price-war.md) |
| 5 月 7 日 | ★ [DeepSeek-V2 以压缩后的形态存储笔记](https://arxiv.org/abs/2405.04434) | 技术 | 模型自己完成了缓存软件的工作 | [2.18.1 缩小注意力的内存占用](../part-2-techniques/breakthroughs/01-attention-memory.md) |
| 5 月 14 日 | [Google 为已存储的文字定价](https://simonwillison.net/2024/May/14/context-caching-for-google-gemini/) | 价格 | 缓存词元的第一个价格 | [2.19.5 API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../part-2-techniques/case-studies/05-prompt-caching-pricing.md) |
| 6 月 20 日 | [Character.AI 讲述它如何每秒服务 20,000 个问题](https://blog.character.ai/optimizing-ai-inference-at-character-ai/) | 模型 | 模型、引擎和产品一起设计 | [2.19.1 Character.AI：重新设计模型及其缓存](../part-2-techniques/case-studies/01-character-ai.md) |
| 6 月 24 日 | ★ [Kimi 的服务围绕一个共享的笔记存储](https://arxiv.org/abs/2407.00079) | 技术 | 分离在线上使用中得到证明 | [2.18.9 以缓存为系统的中心](../part-2-techniques/breakthroughs/09-mooncake.md) |
| 8 月 `[VERIFY]` | [Anyscale 停止出售词元](https://www.anyscale.com/press/anyscale-launches-new-service-anyscale-endpoints-10x-more-cost-effective-for-most-popular-open-source-llms) | 公司 | 我们找到的第一家放弃词元业务的托管商。所链接的 2024 年 6 月的说明，只是把它并入平台；具体日子 8 月 1 日，我们只在搜索结果中见过。2026 年 12 月它又回来了 | [4.3.12 Anyscale](../part-4-companies/deep-dives/anyscale.md) |
| 8 月 2 日 | [DeepSeek 把提示词存到硬盘上，减价 90%](https://api-docs.deepseek.com/news/news0802/) | 价格 | 缓存变成自动的 | [2.19.5 API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../part-2-techniques/case-studies/05-prompt-caching-pricing.md) |
| 8 月 14 日 | [Anthropic 以十分之一的价格出售缓存文字](https://platform.claude.com/docs/en/release-notes/overview) | 价格 | 智能体赖以为生的折扣 | [2.19.5 API 供应商的提示词缓存：一个系统技巧如何变成一种价格](../part-2-techniques/case-studies/05-prompt-caching-pricing.md) |
| 9 月 12 日 | ★ [OpenAI 发布 o1-preview，一个先思考的模型](https://openai.com/index/learning-to-reason-with-llms/) | 模型 | 写出成为主要成本 | [2.18.11 推理型模型与智能体](../part-2-techniques/breakthroughs/11-reasoning-agents.md) |
| 9 月 25 日 | [NVIDIA 收购 OctoAI](https://www.geekwire.com/2024/chip-giant-nvidia-acquires-octoai-a-seattle-startup-that-helps-companies-run-ai-models/) | 公司 | NVIDIA 五个月内收购的第二家优化公司，在 Deci 之后 | [4.6.3 编译器创业公司](../part-4-companies/case-studies/03-compiler-startups.md) |
| 11 月 12 日 | [Red Hat 同意收购 Neural Magic](https://www.redhat.com/en/about/press-releases/red-hat-acquire-neural-magic) | 公司 | Red Hat 得到一支编写 vLLM 的团队 | [4.3.13 Red Hat](../part-4-companies/deep-dives/red-hat.md) |
| 12 月 26 日 | [DeepSeek-V3 自带猜测器](https://api-docs.deepseek.com/news/news1226/) | 模型 | 跨模型、引擎和芯片的设计 | [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |

## 2025

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 1 月 20 日 | ★ [DeepSeek 以开放权重发布 R1](https://api-docs.deepseek.com/news/news250120/) | 模型 | 如今任何人都能出售推理型模型 | [4.0 这个行业如何形成](../part-4-companies/4.00-history.md) |
| 2 月 24 日 | [Anthropic 展示 Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) | 模型 | 编程智能体成为主要负载 | [2.19.6 编程智能体的流量：52 个人的智能体到底发送了什么](../part-2-techniques/case-studies/06-coding-agent-traffic.md) |
| 3 月 1 日 | ★ [DeepSeek 公布其服务设计和理论利润率](https://raw.githubusercontent.com/deepseek-ai/open-infra-index/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) | 技术 | 对线上服务最详细的描述 | [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |
| 3 月 18 日 | [NVIDIA 推出 Dynamo](https://nvidianews.nvidia.com/news/nvidia-dynamo-open-source-library-accelerates-and-scales-ai-reasoning-models) | 引擎 | 所有引擎之上的一个开源层 | [3.4 NVIDIA Dynamo](../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) |
| 3 月 27 日 | [在 NVIDIA 芯片上，SGLang 不再需要 vLLM](https://raw.githubusercontent.com/sgl-project/sglang/v0.4.4.post2/python/pyproject.toml) | 引擎 | 在对手的肩膀上站了十四个月之后 | [3.19.2 造出引擎又退居幕后的语言：SGLang](../part-3-frameworks/case-studies/02-sglang-history.md) |
| 5 月 5 日 | [SGLang 团队公开重复 DeepSeek 的设计](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/) | 引擎 | 专家模型成为托管商的常规 | [2.19.7 机柜上的 vLLM 与 SGLang：每一步贡献了多少](../part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) |
| 5 月 7 日 | [PyTorch 基金会接收 vLLM](https://pytorch.org/blog/press-release-pytorch-foundation-expands-welcomes-projects-vllm-deepspeed/) | 引擎 | 它的名称不归任何公司 | [3.1 vLLM](../part-3-frameworks/deep-dives/3.01-vllm.md) |
| 5 月 14 日 | [Google 展示 AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | 技术 | 模型改进了自己所运行的软件 | [2.16 由 AI 编写的推理软件](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 5 月 20 日 | [Red Hat、Google 等推出 llm-d](https://www.redhat.com/en/about/press-releases/red-hat-launches-llm-d-community-powering-distributed-gen-ai-inference-scale) | 引擎 | 用于 Kubernetes 的路由和分离 | [3.5 llm-d 与基于 Kubernetes 的服务](../part-3-frameworks/deep-dives/3.05-llm-d.md) |
| 6 月 10 日 | [OpenAI 把 o3 的价格降低 80%](https://community.openai.com/t/o3-is-80-cheaper-and-introducing-o3-pro/1284925) | 价格 | 同一个模型，一夜之间只要五分之一的价格 | [5.2 价格的变迁](../part-5-economics/5.2-prices.md) |
| 6 月 16 日 | [SGLang 团队展示 DeepSeek 在 72 块芯片的机柜上运行](https://www.lmsys.org/blog/2025-06-16-gb200-part-1/) | 引擎 | 按每块芯片计，产出是 H100 的 2.7 倍，据其制作者 | [2.19.7 机柜上的 vLLM 与 SGLang：每一步贡献了多少](../part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) |
| 6 月 24 日 | [NVIDIA 介绍其 4 位格式 NVFP4](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/) | 芯片 | 位数再减半，缩放系数做进芯片 | [2.6 量化与数值格式](../part-2-techniques/cards/2.06-quantization.md) |
| 8 月 5 日 | [OpenAI 以 4 位发布 gpt-oss](https://openai.com/index/introducing-gpt-oss/) | 模型 | 来自大型实验室的美国开放模型 | [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) |
| 9 月 29 日 | [DeepSeek 加入稀疏注意力，并在同一天把价格减半](https://api-docs.deepseek.com/news/news250929/) | 价格 | 新的模型设计以价格的形式传递出去 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 10 月 9 日 | [InferenceMAX 上线，后来改名 InferenceX](https://newsletter.semianalysis.com/p/inferencemax-open-source-inference) | 技术 | 永不停止的公开测试 | [3.16 性能的测量与调试](../part-3-frameworks/3.16-measuring-performance.md) |
| 12 月 11 日 | [Hugging Face 停止开发自家引擎](https://raw.githubusercontent.com/huggingface/text-generation-inference/main/README.md) | 引擎 | 它把用户送往 vLLM 和 SGLang | [3.19.3 守着大门，屋里已空：Hugging Face 的 TGI](../part-3-frameworks/case-studies/03-tgi-maintenance.md) |
| 12 月 24 日 | ★ [NVIDIA 取得 Groq 技术的许可，并雇用其创始人](https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale) | 公司 | 不是收购：是连同人员的许可 | [4.8 交易](../part-4-companies/4.08-deals.md) |

## 2026

| 日期 | 事情经过 | 类型 | 为何重要 | 本库页面 |
|---|---|---|---|---|
| 1 月 8 日 | [智谱在香港上市](https://www.caixinglobal.com/2026-01-08/chinas-zhipu-ai-jumps-in-hong-kong-debut-102401610.html) | 公司 | 就我们所知，第一家主要靠语言模型为生而公开账目的公司 | [4.6.5 一场价格战](../part-4-companies/case-studies/05-price-war.md) |
| 1 月 21 日 | [AMD 芯片成为 vLLM 的标准目标](https://rocm.blogs.amd.com/software-tools-optimization/vllm-omni/README.html) | 芯片 | 93% 的测试组通过 | [3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../part-3-frameworks/case-studies/06-rocm-amd.md) |
| 1 月 22 日 | [Inferact 以 1.5 亿美元起步](https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference) | 公司 | vLLM 的制作者创办公司 | [4.3.7 Inferact（vLLM）](../part-4-companies/deep-dives/inferact.md) |
| 2 月 6 日 | ★ [在 OpenRouter 上，智能体发送的词元多于人](https://openrouter.ai/state-of-ai/2026) | 模型 | 在这个市场平台上，主要客户是程序 | [1.5 工作负载](../part-1-foundations/1.5-workloads.md) |
| 3 月 5 日 | [用于 Blackwell 芯片的 FlashAttention-4](https://arxiv.org/abs/2603.05451) | 技术 | 每一代芯片都要重新编写内核 | [3.9 内核与内核语言](../part-3-frameworks/layers/3.09-kernels.md) |
| 3 月 16 日 | [NVIDIA 宣布装有 Groq 芯片的机柜](https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/) | 芯片 | 两种芯片共同完成一个答案 | [3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md) |
| 5 月 5 日 | [RadixArk 以 1 亿美元起步](https://www.radixark.com/blog/radixark-launches-100m-seed) | 公司 | SGLang 的制作者创办公司 | [4.3.8 RadixArk（SGLang）](../part-4-companies/deep-dives/radixark.md) |
| 5 月 14 日 | [Cerebras 在纳斯达克上市](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026056357/cbrs-20260630.htm) | 公司 | 拥有推理云的芯片厂商公开账目 | [4.4.1 以软件论芯片公司：八家短简介](../part-4-companies/profiles/01-chip-makers.md) |
| 7 月 27 日 | [2.8 万亿权重的 Kimi K3](https://arxiv.org/abs/2607.24653) | 模型 | 大多数层没有不断增长的笔记 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 7 月 28 日 | [Qualcomm 完成对 Modular 的收购](https://www.sec.gov/Archives/edgar/data/0000804328/000080432826000086/qcom-20260628.htm) | 公司 | 以 31 亿美元股份买下一个编译器和引擎 | [4.3.10 Modular](../part-4-companies/deep-dives/modular.md) |
| 8 月 14 日 | [SpaceX 完成对 Cursor 制作者的收购](https://www.sec.gov/Archives/edgar/data/1181412/000162828026056945/spcx-20260814.htm) | 公司 | 托管商的一位大客户加入一家实验室 | [2.19.4 Cursor 与 Fireworks：旧文件就是猜测](../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md) |
| 9 月 1 日 | [GPU 小时在 Fireworks 涨价 11% 至 30%](https://www.usagepricing.com/blueprint/activity/fireworks-ai-2026-08-12-gpu-price-increase) | 价格 | 芯片再次短缺 | [4.3.2 Fireworks AI](../part-4-companies/deep-dives/fireworks-ai.md) |
| 9 月 1 日 | [Anthropic 在 Claude Fable 5.1 上把缓存文字定为输入价格的 2.5%](https://platform.claude.com/docs/en/release-notes/overview) | 价格 | 把同样的文字再读一遍几乎免费 | [2.3 前缀缓存与缓存复用](../part-2-techniques/cards/2.03-prefix-caching.md) |
| 9 月 2 日 | ★ [NVIDIA 同意收购 Hugging Face](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm) | 公司 | 按申报文件为 119 亿美元，按其自己的博文为 129 亿美元；到年底尚未完成 | [4.8 交易](../part-4-companies/4.08-deals.md) |
| 9 月 10 日 | [DeepSeek V4.1 Flash 的笔记所需的快速内存，是前一代的四分之一](https://api-docs.deepseek.com/news/news260910/) | 模型 | 小笔记，低价格 | [2.2 高效注意力设计](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 10 月 20 日 | [DeepSeek 开放其引擎的核心](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/doc/inference_deployment_qa.md) | 引擎 | 并说明它源自 vLLM | [4.7 大公司的自有团队](../part-4-companies/4.07-in-house-teams.md) |
| 11 月 10 日 | [Stripe 完成对 OpenRouter 的收购](https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026) | 公司 | 词元贸易的收银台换了主人 | [4.3.16 OpenRouter（意外之选）](../part-4-companies/deep-dives/openrouter.md) |
| 11 月 19 日 | [Anthropic 在纳斯达克上市](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) | 公司 | 一家实验室按季度公布成本 | [5.3 利润去了哪里](../part-5-economics/5.3-margins.md) |
| 11 月 20 日 | [TensorRT-LLM 去掉 TensorRT 编译器](https://nvidia.github.io/TensorRT-LLM/release-notes.html) | 引擎 | NVIDIA 用于文字的引擎，失去了赋予它名称的编译器 | [3.3 NVIDIA TensorRT-LLM](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) |
| 11 月 25 日 | [Amazon 的 Trainium3 首次公开结果](https://inferencex.semianalysis.com/news#2026-11-25-trainium3-results) | 芯片 | 又有一款芯片可以比较 | [3.18 一章讲完硬件](../part-3-frameworks/3.18-hardware.md) |
| 12 月 1 日 | [µSmith：智能体编写整个引擎](https://arxiv.org/abs/2612.02898) | 技术 | 用 Claude 建造；没有公开代码 | [2.18.12 会写推理代码的 AI 系统](../part-2-techniques/breakthroughs/12-ai-written-code.md) |
| 12 月 1 日 | [一些卖家提高一个旧开放模型的价格](https://github.com/sst/models.dev) | 价格 | 词元价格并非只降不升 | [5.2 价格的变迁](../part-5-economics/5.2-prices.md) |
| 12 月 3 日 | [Together 以高出 72% 的价格续租 3,072 块 H100 芯片](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/ex99-1.htm) | 价格 | 2022 年的芯片越老越值钱 | [4.3.3 Together AI](../part-4-companies/deep-dives/together-ai.md) |
| 12 月 21 日 | [由 OpenAI 的 GPT-Ada 编写的内核在一项公开测试中领先](https://inferencex.semianalysis.com/news/2026-12-21-kimi-k31-pro-gb300-gpt-ada) | 技术 | 外人尚无法重复 | [2.18.12 会写推理代码的 AI 系统](../part-2-techniques/breakthroughs/12-ai-written-code.md) |

## 相关页面

- [2.0 推理是如何变快的：一部历史](../part-2-techniques/2.00-history.md) · [3.0 推理软件的发展历程](../part-3-frameworks/3.00-history.md) · [4.0 这个行业如何形成](../part-4-companies/4.00-history.md) · [4.8 交易](../part-4-companies/4.08-deals.md) · [六十篇关键论文](key-papers.md)
