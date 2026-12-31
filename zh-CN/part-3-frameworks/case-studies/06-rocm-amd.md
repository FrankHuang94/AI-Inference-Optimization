# 3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件

> 仅供参考的中文译文，以[英文原文](../../../docs/part-3-frameworks/case-studies/06-rocm-amd.md)为准。图中文字为英文。

<!-- source: docs/part-3-frameworks/case-studies/06-rocm-amd.md sha256:beb1b49a58b61822 -->

**类型：** 案例研究 3.19.6 · **核对日期：** 2026-12-30 · **主要来源：** 公开的每日测试（InferenceX），等级 B；源代码，等级 A；SemiAnalysis 和 AMD，等级 C 至 D · **阅读时间：** 12 分钟

## 要点

- AMD 的芯片多年来都有足够的内存和运算能力。缺的是软件：*ROCm*，即它对 NVIDIA CUDA 的回应，以及上面的内核。
- **2026 年 12 月，在十二对结果的中间，一台 MI355X 服务器完成一台 B200 服务器 0.96 的工作。** 范围从 0.25 到 2.10。
- **答案取决于 NVIDIA 芯片的年份。** 与 2025 年的 B300 相比是 0.70，与 2025 年的机柜相比，按每块芯片计是 0.46。与 2026 年的机柜相比是 0.07。测试者把后者称为预览结果，而且九个模型中只有两个，别人能拿到 NVIDIA 的软件。
- **每来一个新模型，差距就重新拉开。在我们跟踪的十四种情形中，有七种又合上了。** 第一次是 2026 年 4 月，用了 52 天；最快的是 10 月和 12 月，用了 15 天。另外七种在测试期间始终没有达到。
- **用于测试的机器太少。** 最有名的 AMD 批评者称这是其软件的主要风险之一，并不怪罪工程师。
- *利益冲突说明。* 开发 Claude 的 Anthropic 已在本页所测的 MI355X 上运行。2026 年 7 月，它同意部署最多两吉瓦的 AMD 下一代芯片。AMD 承诺向 Anthropic 投资最多 50 亿美元。11 月，AMD 是合计[买入 260 亿美元](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) Anthropic 股份的七家公司之一，NVIDIA 也是。Claude 帮助编写 AMD 的软件。测试中的编程会话录制自 Claude Code。本页也由 Claude 撰写。

## 机构与负载

AMD 出售与 NVIDIA 竞争的加速器。它的大客户有能力自己编写内核。其他所有人都指望开放引擎能用。

所以 AMD 的工作负载是别人的软件。一块 MI355X 的价值，就是 vLLM 和 SGLang 能从它身上得到的东西。

## 约束

**每条快速路径都必须存在两份。** 引擎调用几百个为 NVIDIA 芯片编写的小程序。在缺少 AMD 对应版本的地方，引擎退回到慢速的通用版本。它仍能工作，但可能慢好几倍。

2024 年 12 月，SemiAnalysis 的分析师[发表了五个月的测试](https://newsletter.semianalysis.com/p/mi300x-vs-h100-vs-h200-benchmark-part-1-training)。他们无法用 AMD 公开发布的软件得到正常的训练速度。他们归咎于薄弱的质量控制，以及用户难以上手。AMD 首席执行官 Lisa Su 在几小时内就打电话给他们。

## 他们改了什么

| 年份 | 变化 |
|---|---|
| 2023 至 2025 | AMD 收购团队：Nod.ai、Silo AI（约 6.65 亿美元）、Brium 和 MK1 |
| 2025 | 它的芯片进入 PyTorch 的自动测试；9 月发布 ROCm 7.0 |
| 2025 | 它开始做自己的引擎 ATOM |
| 2026 年 1 月 | vLLM 0.14 为 AMD 提供现成的软件包 |
| 2026 年 8 月 | 在两台和四台相连的 AMD 服务器上的测试加入 vLLM 的检查；ROCm 10.0 |
| 2026 年 12 月 | 在 Anush Elangovan 领导下成立统一的软件部门 |

**按我们的解读，最枯燥的变化最重要。** 随 vLLM 每次改动一起运行的测试，能立即显示 AMD 上有什么坏了。2026 年 7 月，SemiAnalysis 写道，工程师[“因缺乏投资而受阻”](https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing)，缺的就是做这类测试的机器。

![图 1. 没有测试的芯片，就是每周都会出故障的芯片。](../../../docs/assets/charts/amdgap-tests.svg)

**图 1. 没有测试的芯片，就是每周都会出故障的芯片。** 来源：vLLM 的测试设置，2025 和 2026 年，我们的统计。

据 AMD 统计，2025 年 11 月它在 vLLM 中的测试组有 37% 通过，2026 年 1 月为 93%。7 月，SemiAnalysis 写道，那些能够阻止改动的测试已[“大幅退步”](https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing)，因为 AMD 的测试机器不稳定。

**一次修复，逐步来看。** Kimi K2.5 把注意力分成 64 个*头*，即并排工作的部分。在八块芯片上，每块分到八个。AMD 的快速内核只接受 16 或 128 个。vLLM 检查到这一点，拒绝了它，改用慢的那个。

![图 2. 加一个垫片，而不是造新工具。](../../../docs/assets/svg/amdgap-shim.svg)

**图 2. 加一个垫片，而不是造新工具。** 来源：vLLM，2026 年 3 月，InferenceX，2026 年 4 月。

```python
        self._needs_head_repeat = num_heads < 16
        self._head_repeat_factor = 16 // num_heads if num_heads < 16 else 1
        # ... before the kernel runs:
        if self._needs_head_repeat:
            q = q.repeat_interleave(self._head_repeat_factor, dim=1)   # each head twice
            kernel_num_heads = 16
        # ... after it:
        if self._needs_head_repeat:
            o = o[:, :: self._head_repeat_factor, :]                   # keep every second one
```

有删减地取自 vLLM 的 [`rocm_aiter_mla.py`](https://github.com/vllm-project/vllm/blob/c188749bcdaa2c72cc3c8a4a28e722af2abc4bb8/vllm/v1/attention/backends/mla/rocm_aiter_mla.py#L233)，2026 年 3 月 6 日的第 35850 号改动，Apache 2.0，注释为我们所加。此后代码已有变化。

## 用到的技术

| 技术 | 在 AMD 上的状况 |
|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | AITER 库；vLLM 中有 18 个模型的手工调优文件夹，NVIDIA 有 21 个 |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | MI355X 上使用 AMD 自己的格式 MXFP4 |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | 可用，但来得晚，测试较少 |
| [2.9 部署专家模型（混合专家）](../../part-2-techniques/cards/2.09-moe-serving.md) | 在跨许多服务器时最弱 |

## 结果

![图 3. 大多数曲线从低处起步，其中一半到达终点。](../../../docs/assets/charts/amdgap-restart.svg)

**图 3. 大多数曲线从低处起步，其中一半到达终点。** 来源：InferenceX，2026 年，由我们在两种芯片都能达到的速度的中间位置读取。

![图 4. 在爬升成功的地方，所需时间变短了。](../../../docs/assets/charts/amdgap-ninety.svg)

**图 4. 在爬升成功的地方，所需时间变短了。** 来源：InferenceX，2026 年，我们的判断。

**有两个模型不计入。** GLM-5.3-Flash 的首次 4 位测试到第 116 天才有，Kimi K2.5 在 B200 上的结果忽高忽低。两者都曾在某个时刻超过十分之九。

**关于这些天数的两点提醒。** 它们标记的是首次超过十分之九，比较对象是当时 B200 最近一次运行，有时已是几周前的。而且差距可能重新拉开。DeepSeek V4.1 和 Qwen3.8 就是这样，发生在 NVIDIA 一方重新测试之时。

| 测试 | 条件 | MI355X 对比 | 等级 |
|---|---|---|---|
| [InferenceX](https://inferencex.semianalysis.com)，2026 年 12 月 | 12 对，一台服务器，同一引擎，编程智能体 | B200：**0.96**（0.25 至 2.10） | B |
| 相同 | 16 对 | B300：**0.70**（0.29 至 1.96） | B |
| 同上，各取最好的公开配置 | 16 种模型与格式的组合 | 2025 年的 GB300 机柜：**0.46**（0.08 至 1.08） | B |
| 相同 | 9 种模型与格式的组合。预览结果；NVIDIA 的软件只对其中两种公开 | 2026 年的 Rubin 机柜：**0.07**（0.04 至 0.21）。对那两种为 0.16 和 0.21 | B |
| [MLPerf 6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv)，2026 年 9 月 | gpt-oss-120b，AMD 自己的提交对 NVIDIA 芯片最好的八芯片提交，无时限 | B300：1.06。GB300：0.92 | B |

![图 5. 由对手的年份决定。](../../../docs/assets/charts/amdgap-december.svg)

**图 5. 由对手的年份决定。** 来源：InferenceX，截至 2026 年 12 月 24 日的结果，由我们读取。

**B200 是较旧的对手。** 按日期，MI355X 与 NVIDIA 的 B300 更接近。AMD 自己用于机柜的芯片 MI455X 还没有公开结果。

**没有哪一对恰好在 0.96 附近。** 六对在 0.25 至 0.89 之间，六对在 1.04 至 2.10 之间。三对使用 8 位权重的都不到一半。

**MLPerf 看起来更宽厚，自 2024 年以来都是如此。** 在那里，厂商为一个旧模型调优几个月。InferenceX 则在新模型上运行公开的配方。两者都对，只是回答的问题不同。

## 复算

**我们如何读取一对。** 同样的模型、引擎（vLLM 或 SGLang）和数值格式。每用户速度在固定长度的测试中取中间值，在编程智能体的测试中取十分之九用户能达到的值。我们取每种芯片最近一条完整的曲线，在两者都能达到的速度的中间位置读取产出。我们对六对结果与 InferenceX 自己的读数作了比较，差别最多为 0.11。

**这些月份掩盖了什么。** 2025 年 10 月，七对的中间值是 0.60，全部是较旧的模型和固定长度。2026 年 12 月，十二对的中间值是 0.96，全部是编程智能体。那是另一组测试。所以我们不说差距从 0.60 缩小到 0.96。在*同样*的测试上，答案取决于模型：

![图 6. 一个上升，一个下跌后恢复一半，一个原地不动。](../../../docs/assets/charts/amdgap-old.svg)

**图 6. 一个上升，一个下跌后恢复一半，一个原地不动。** 来源：InferenceX，2025 年和 2026 年，我们的判断。

**曲线会跳动，因为双方轮流更新。** 一方的软件每出一个新版本，比值就会移动，直到另一方重新测试。在 gpt-oss 上，到 5 月为止发生了两件事。NVIDIA 的结果在一个速度上提高了 53%。AMD 从私有镜像换成公开镜像时，结果下降了。大约到 2026 年 1 月之前，AMD 的结果出自[用户不容易拿到的镜像](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs)。

**其中两次跳动不全是 AMD 的作为。** DeepSeek R1 的最后一个点，是拿 AMD 10 月的软件与 NVIDIA 5 月的相比。双方都用 5 月的时是 0.75。gpt-oss 在 6 月恢复，用的是同样的 vLLM：测试者[换掉了 AMD 版本的权重](https://inferencex.semianalysis.com/api/v1/workflow-info?date=2026-06-05)，改用 OpenAI 的。

**上面那次修复。** 八块芯片、64 个用户时，每块芯片每秒 1,647 对 348.5 词元，是 4.7 倍。新版本最好的结果 2,687 出自*四*块芯片。在那里每块芯片有十六个头，什么也不必复制。它是 B200 最好成绩 4,021 的 67%。测试者提醒，同一次测试中还换了更新的 vLLM 和其他改动。

**按每一美元计。** 测试者估算，拥有一块 MI355X 每小时 1.50 美元，B200 为 1.73 美元。于是每块芯片 0.96 就是每一美元 1.11。与每小时 2.31 美元的 GB300 相比是 0.71，与 3.61 美元的 Rubin 相比是 0.18。这些是[测试者的成本估计](https://inferencex.semianalysis.com/api/v1/views/options)，不是有人付过的价格。

## 未披露的内容

- AMD 在这套软件上花多少钱，有多少人在做。
- 它最大的客户运行什么。他们没有公布自己的内核。
- 新的 MI455X 的任何公开推理结果；AMD 说它已批量出货。
- 谁在生产中使用 ATOM。2026 年 2 月，SemiAnalysis 写的是[“零客户”](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs)。8 月，它点名了阿里巴巴的[一个小部门](https://inferencex.semianalysis.com/blog/agentx-inferencexv3-does-cuda-moat)。

## 别人能学什么，学不来什么

**能照搬的是方法：** 公开的引擎、公开的测试，以及身在项目内部的工程师。Intel、华为等正在这样做（[第 3.14 章](../layers/3.14-one-framework-many-chips.md)）。

**无法照搬的是压力。** 一项公开的测试每天都显示 AMD 处在什么位置。它点出缺陷，而客户会去读。

**一种新的帮手。** AMD 说，编程智能体 Claude Code 和 Codex 在 2026 年 5 月至 11 月间把 [127 个程序](https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html)从 CUDA 移到 ROCm。按同样的统计，其中 38 项改动已被目标项目接受。这是 AMD 自己的统计，我们不知道有任何外部核查。如果智能体能写好内核，每条快速路径的另一份就会更便宜。NVIDIA 也可以使用它们。

## 启示

**软件差距是一种速率，而不是距离。** NVIDIA 的内核与模型一起到来，AMD 的晚几周。在我们的一半情形中，爬升提早停下，最后一次测试停在 0.55 至 0.87 之间。想评判一款芯片的人，应当问它落后多少天，而不只是落后多少。

**然后与用途对照。** 一年只用一个模型的服务，可以等待爬升，如果它会来的话。必须在第一周就提供每个新模型的卖家则不能。

半导体行业最接近的类比是良率。每款新产品都从低处起步，要紧的是曲线上升得多快。这个类比在邻居身上不成立：晶圆厂在自己的晶圆上学习，而 AMD 必须追赶一个不断进步的对手。

## 相关页面

- [3.14 一个框架，多种芯片](../layers/3.14-one-framework-many-chips.md)
- [3.9 内核与内核语言](../layers/3.09-kernels.md)
- [3.19.4 芯片公司为何把软件送出去：TensorRT-LLM 与 Dynamo](04-nvidia-opens-software.md)

## 来源（保留原文）

- [B] InferenceX, results from September 2025 to December 2026, read by us; `data/calc/amd_*.csv`, the middle for each month in `amd_median.csv`. <https://inferencex.semianalysis.com>
- [A] vLLM source code and test settings; counts in `data/calc/amd_tests.csv`
- [C] SemiAnalysis (2024-12-22, 2025-04-23, 2026-02-16, 2026-07-25). <https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing>
- [D] AMD (2026-07-22). Agreement with Anthropic. <https://ir.amd.com/news-events/press-releases/detail/1292>
