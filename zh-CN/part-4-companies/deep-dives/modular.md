# 4.3.10 Modular

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/modular.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/modular.md sha256:1eea863cfdf4ea5a -->

**类型：** 公司深度解析 4.3.10 · **核对日期：** 2026-12-31 · **类别：** 归芯片厂商所有的编译器与引擎公司 · **来源：** 买方的申报文件、公司博文和许可证、源代码、对创始人的两次长篇访谈、一位客户的博文、一个公开的市场平台 · **阅读时间：** 15 分钟

## 概况

| | |
|---|---|
| 作用 | 编写一种语言（Mojo）和一个引擎（MAX），使同一个模型能在几家厂商的芯片上运行。出售词元和预留机器 |
| 成立 | 2022 年 1 月，旧金山湾区 |
| 所有者 | Qualcomm，自 2026 年 7 月 28 日起（[新闻稿](https://www.qualcomm.com/news/releases/2026/07/qualcomm-completes-acquisition-of-modular)；日期见其年度报告） |
| 出售价格 | 完成当日约 31 亿美元的股票；在买方账目中为 [26.15 亿美元](https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf)（申报文件，等级 A） |
| 此前融资 | 3.8 亿美元；最后一次估值 16 亿美元，2025 年 9 月 |
| 收入 | 未公布，Modular 和其所有者都没有公布 |
| 芯片 | 租用 |
| 结论 | **未经证实。** 有这个领域一些最优秀的编译器人才。但没有中立基准有 MAX 的结果，而且承诺提供中立地带的公司，如今归一家芯片厂商所有 |

（利益冲突说明：Anthropic 是本页作者的开发者。General Catalyst 投资了 Modular 和 [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)。Modular 股份的最大卖方 GV 属于 Alphabet，后者持有 Anthropic 的一部分。Modular 的工程师使用 Claude 等工具。它的服务出售与 Claude 竞争的开放模型。）

## 创立故事

Chris Lattner 开创了 LLVM（大多数编译器所用的工具套件），并在 Apple 开创了 Swift 语言。Tim Davis 曾在 Google 领导 TensorFlow 的产品。两人在那里相识，当时 Lattner 负责 Google TPU 芯片的软件。

2021 年，Davis [询问了](https://www.latent.space/p/modular) 50 至 100 家公司痛点在哪里。答案成了公司的想法：最快的代码由芯片厂商编写，各自只为自己的芯片。有两种芯片的公司，一切都需要两份。

他们并没有打算做新语言。Lattner 最初的想法是[“我不打算发明一种编程语言”](https://signalsandthreads.com/why-ml-needs-a-new-programming-language/)。但团队没有找到别的办法，能为几种芯片写出同一个快速的程序。

**产品改变过一次。** 2023 年 5 月，Modular 展示了一个在*处理器*上运行成品模型的引擎。2024 年 12 月，MAX 开始在 NVIDIA 的显卡芯片上提供语言模型服务，于是成了 [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) 的对手。公司没有说明原因。我们把它解读为对语言模型的回应。

## 时间线

![图 1. 从第一行代码到出售，四年半。](../../../docs/assets/svg/modular-timeline.svg)

**图 1. 从第一行代码到出售，四年半。** 来源：`data/milestones.csv`、`data/funding.csv` 和 `data/deals.csv`，2022 至 2026 年。

## 客户买的是什么

![图 2. 工具免费，运行模型收费。](../../../docs/assets/svg/modular-doors.svg)

**图 2. 工具免费，运行模型收费。** 来源：Modular 的[价格](https://www.modular.com/pricing)和 OpenRouter，2026 年 12 月。

在市场平台 OpenRouter 上，这项服务用另一个名字 [ModelRun](https://openrouter.ai/provider/modelrun)。同样的调用，在 Modular 自己网站上的价格是那里的 1 至 7 倍，七个模型的中间值为 2.3 倍（`data/calc/modular_own_vs_openrouter.csv`）。我们没有找到关于原因的说明。

## 软件栈

![图 3. 四分之三的代码是开源的，但引擎本身不是。](../../../docs/assets/svg/modular-stack.svg)

**图 3. 四分之三的代码是开源的，但引擎本身不是。** 来源：26.8.0 版的源代码树，2026 年 12 月，我们的统计，`data/calc/modular_source_tree.csv`，等级 A。

**MAX 可以免费阅读和使用，但它不是开源。** 它的[许可证](https://www.modular.com/legal/max-license)允许任何人修改并传播成果，但只能是成品程序。修改后的源代码，只能在为送回改动而制作的副本中展示。把它作为服务出售的人必须显示 Modular 的标志。通常的开源定义不允许这样的限制。Mojo 自 2026 年 8 月起是开源的。

内核是在芯片上完成一步运算的小程序。Mojo 是 Modular 编写它们所用的语言。

有一个细节很能说明问题：引擎的新核心 Mach 是用 Rust 而不是 Mojo 编写的。计划重写。

## 技术路线

| 技术 | 作用 | 它给的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 适用于所有芯片的一个内核库，126 万行 | 方阵乘法在一种尺寸上与 NVIDIA 的库持平，在下一种尺寸上为其 90%。[公司自己也说](https://www.modular.com/blog/matrix-multiplication-on-blackwell-part-4---breaking-sota)，语言模型不使用这样的方阵 | C |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 五种方法 | 无 |  |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md)、[2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 知道已存文字的路由器 | 聊天中“超过 2x”，其余全部缺少 | D |
| [2.14 多模态与媒体生成](../../part-2-techniques/cards/2.14-multimodal-media.md) | 用其编译器运行 FLUX.2 | 为免费的 Diffusers 的 3.4 至 4.1 倍，视图片尺寸而定 | D |

**它对 vLLM 的宣称越来越大，细节却越来越少。** 2024 年 12 月的第一次测试几乎给出了所有条件。MAX 与 vLLM [“相差在 2% 以内”](https://www.modular.com/blog/max-gpu-state-of-the-art-throughput-on-a-new-genai-platform)（等级 C）。后来的八项宣称从“持平或更好”到 2.2 倍的工作量，其中一项说第一个词为 5.5 倍。每一项都省略了负载、模型或对手的版本（等级 D）。

## 公司背后的洞见

**“AI 的 LLVM”。** 在 LLVM 之前，每家芯片厂商都编写自己的编译器。后来它们共用一个，语言和芯片就能各自独立变化。Modular 想为模型做同样的事。

2025 年 4 月，Lattner 解释了芯片厂商为什么做不成这件事：它们[“在结构上无法把软件生态看作独立的产品”](https://www.modular.com/blog/democratizing-ai-compute-part-9-why-do-hw-companies-struggle-to-build-ai-software)。博文点名了 Intel、AMD、Apple 和 Qualcomm。十四个月后，Modular 同意成为其中一家的一部分。

与 LLVM 的类比在一点上不成立：LLVM 属于一个基金会，MAX 属于一家公司，而那家公司属于一家芯片厂商。

## 对开源的贡献

Mojo 及其内核放在一个[大型公开代码库](https://github.com/modular/modular)中，2026 年下半年有 275 个作者名字。自 9 月起，外部人士可以修改编译器。使用量仍然很小。12 月，MAX 的软件包三十天下载 14,000 次，vLLM 为 300 万次（`data/calc/modular_downloads.csv`，包含机器下载）。

## 独立的性能证据

![图 4. 七个模型中有五个便宜，小模型快，而承载其大部分流量的两个慢。](../../../docs/assets/charts/modular-places.svg)

**图 4. 七个模型中有五个便宜，小模型快，而承载其大部分流量的两个慢。** 来源：[OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)，2026 年 12 月 31 日的半小时，我们的统计，价格为等级 A，速度为 B。

8 月，公司[写道](https://www.modular.com/blog/modcon-announcements)，它的接口在第一个词和速度上“处于或接近榜首”。12 月下旬，这对 Gemma 4 31B 成立，对两个 DeepSeek 模型则不成立，而它们承载了它在 OpenRouter 上 94% 的词元。8 月时是否成立，我们无法核对。

| 测试（与其对手相同） | Modular | 等级 |
|---|---|---|
| [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers)，2026 年 12 月 30 日，只保存了一个模型；名次由我们统计 | DeepSeek V4.1 Flash：按速度 29 个中第 29，按成本第 22，也许用的是其自己网站上较高的价格（我们的解读） | B |
| 损坏的工具指令，[.txt](https://providers.dottxt.ai/providers/modelrun.json)，2026 年 12 月 24 日至 31 日 | 七个模型：从 18 个中第 2 到 56 个中第 43 | B |
| Openbenchmarks、Epoch AI、月之暗面的核查 | 不在其中 |  |
| InferenceX 和 MLPerf，即引擎的公开测试 | 没有 MAX 的结果 |  |
| 两家芯片出租商的测试，一块芯片，Llama 3.1 8B | [Spheron](https://www.spheron.network/blog/modular-max-mojo-gpu-cloud-llm-inference/)，2026 年 5 月：比 vLLM 多做 7% 至 16% 的工作，与 NVIDIA 的引擎持平。[Vast.ai](https://vast.ai/article/modular-max-vs-vllm-performance-comparison-on-vast-ai)，2025 年 7 月：多 18%，依次提出五个问题 | 两者都是 D。Spheron 没有写明 NVIDIA 引擎的版本 |

**这种语言经过外部人士测试。** [橡树岭国家实验室](https://arxiv.org/abs/2509.21039)的科学家用 Mojo 编写了四个科学程序（2025 年 9 月，等级 A）。在由内存决定上限的地方，Mojo 与 AMD 的语言持平，达到 NVIDIA 语言的 78% 至 102%。在繁重的运算中，它在 NVIDIA 芯片上达到 59% 和 82%，在 AMD 芯片上达到 38%。第四个程序在三种尺寸上比 NVIDIA 的版本快一倍以上，在最大的尺寸上速度不到其 50 分之一。在 AMD 芯片上，凡是跑完的尺寸，速度都不到 100 分之一。四个程序中没有语言模型。

**可靠性。** ModelRun 在 2026 年 11 月 11 日至 15 日以及 12 月 5 日至 7 日完全没有提供服务。12 月，在那几天前后有流量的 85 家卖家中，它是唯一出现这种空档的（我们的统计）。我们没有找到解释。

## 客户案例

**为应用出售语音的公司 Inworld，2025 年 8 月。** 它的工程师[写道](https://inworld.ai/blog/how-we-made-state-of-the-art-speech-synthesis-scalable-with-modular)，他们与 Modular 一起，在不到八周内把一个语音模型从 vLLM 搬到 MAX。最初两秒的声音“平均快约 70%”到来。价格可以比原本低约 60%（等级 D，因为缺少负载）。

**核对算术。** 只能核对一部分。第一个声音最快在 0.2 秒后到来。“快 70%”可能指 30% 的时间，也可能指 1.7 倍的速度。所以之前的时间是 0.67 或 0.34 秒。缺少用户数和之前的价格，而 60% 是与一个从未存在过的价格相比。已知的是芯片（一块 B200）和 vLLM 的版本。

**后来怎样。** 该页面如今用过去时讲述这个故事。2026 年 10 月 Inworld 开设自己的服务时，提到的是 NVIDIA 的引擎，而不是 Modular。没有说明它是否离开了。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | Inworld，用过去时 |
| 附有赞扬的引用 | MiniMax。其总裁[说](https://www.modular.com/case-studies/minimax)，Modular “在大规模的生产环境中”运行其模型 M3。Modular 说是[每分钟几十亿词元](https://www.modular.com/blog/modcon-announcements)（公司自称，等级 D） |
| 带有 Modular 数字的联合案例 | [Hippocratic AI](https://www.modular.com/case-studies/hippocratic)：最慢的 1% 答案约快 30%。它与 Modular 有共同的投资者 |
| 匿名 | OpenRouter 上的买家：2026 年 12 月 19.0 万亿词元，11 月 1.8 万亿 |

![图 5. 它在 OpenRouter 上的大部分用量只有三周历史。](../../../docs/assets/charts/modular-volume.svg)

**图 5. 它在 OpenRouter 上的大部分用量只有三周历史。** 来源：OpenRouter，2026 年 10 月至 12 月，等级 A。12 月的三分之二是一个模型，价格在 71 个报价中第二低。

**一个没有兑现到底的承诺。** 2026 年 2 月，Modular 收购了运行模型的工具 BentoML 及其云。一位创始人写道，[“对我们的客户来说什么都不会改变”](https://forum.modular.com/t/modular-has-acquired-bentoml-ask-us-anything/2706)。10 月，同一个人写道，该云正在[逐步停止](https://forum.modular.com/t/bentoml-oss-status/3569)。

## 定价

GLM-5.3 每百万写出词元，在 Modular 的网站上是 4.40 美元，以 ModelRun 之名是 1.80 美元。对使用 DeepSeek V4.1 Flash 的一次智能体调用，差距是 7.1 倍（由我们计算，`data/calc/modular_own_vs_openrouter.csv`）。预留机器的价格没有公开。

## 收入

没有公布。所有者的年度报告称 Modular 是一个规模太小、不单独报告的部门。两个数据库印出了没有说明方法的估计。我们不使用它们。

![图 6. 一次收购，四个价格，全都正确。](../../../docs/assets/charts/modular-price.svg)

**图 6. 一次收购，四个价格，全都正确。** 来源：2026 年 6 月至 9 月的申报文件，等级 A，第一个来自新闻报道。以股票支付，而股价下跌了。

卖方得到的大多是股票。1,800 万股中约 400 万股给了少数领导者，并以工作四年为条件。最早的投资者 GV 说是其最初投资的 27 倍（新闻报道，等级 E）。

## 算力

它是租用的。其[信任页面](https://trust.modular.com/)列出芯片来自 Cirrascale、HydraHost 和 TensorWave，TPU 来自 Google，基础设施来自 AWS。TensorWave 出租 AMD 芯片。金额没有公开。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Modular |
|---|---|---|
| vLLM和SGLang | 免费、开源、有公开测量，支持更多种芯片 | NVIDIA 和 AMD 用同一份代码，容器小 |
| 芯片厂商自己的软件 | 在自家芯片上的最后几个百分点 | 代码不受限于一家芯片厂商 |
| [Gimlet Labs](gimlet-labs.md) | 把一个模型分散到几种芯片上 | 客户可以扩展的语言和内核 |
| Fireworks、Together、Baseten | 有知名客户，服务更广 | 在市场平台上价格更低 |

**它还中立吗？** 公司说，它会支持[“与 Qualcomm 直接竞争的硬件”](https://www.modular.com/blog/modcon-announcements)。据其文档，它定期在两种芯片上测试，一种是 NVIDIA 的，一种是 AMD 的。为新芯片发布的第一个插件，是 2026 年 12 月针对 Qualcomm 自家加速器的。Google 的 TPU 由一家外部公司完成，代码承诺会公开。

## 优势检验

![图 7. 人就是资产。](../../../docs/assets/charts/modular-advantage.svg)

**图 7. 人就是资产。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 在市场平台的某半小时里价格低，用量大的地方慢，没有对引擎的中立测试 |
| 流程锁定 | 2 | Mojo 有约束力，但大多数买家使用标准接口，一行 Mojo 也不写 |
| 对开源的影响力 | 2 | 一种开源语言及其内核；引擎不开源 |
| 获取芯片的能力 | 2 | 三家托管商和 Google，全部是租的 |
| 客户关系 | 3 | MiniMax 给出赞扬；一位客户有自己的数字，用过去时讲述；BentoCloud 终止 |
| 独有的工作负载数据 | 1 | 三周的匿名流量和一家大型实验室；没有展示收益 |
| 人才 | 4 | LLVM 和 MLIR 的创始人，大多数新编译器都以它们为基础 |
| 中立性 | 4 | 使用 NVIDIA 和 AMD；所有者制造芯片 |
| 融资能力 | 4 | 强大的母公司付钱并做决定 |

**资金充足的对手能在 12 个月内照搬吗？** 服务可以。两家厂商芯片的内核大体上可以；免费引擎已经有了。带有这种质量编译器的语言不行。但它如今是开源的，对手不必照搬。

**结论：未经证实。** 它的主张是，一层软件可以与每家厂商自己的软件一样快。四年半过去了，还没有中立的测试者为语言模型测量过这一点。

## 看多与看空

**看多。** 芯片的种类越来越多，没有哪家厂商能写出所有软件。一个拥有最优秀编译器人才和富有所有者的共享层，可能成为通用的那个。Qualcomm 的首席执行官说这是[“一个 Android 时刻”](https://s204.q4cdn.com/645488518/files/doc_events/2026/July/InvestorDay2026_Transcript_Final.pdf)。

**看空。** 其他芯片厂商可能不愿建立在对手的财产上。Amazon 和 Google 免费送出自己的桥梁。vLLM 无处不在，AI 也已开始编写内核。

**能一锤定音的事实：** 在 InferenceX 这样的公开测试中，有 MAX 在两家厂商芯片上运行某个知名模型的结果。或者有 Qualcomm 以外的芯片厂商把 MAX 作为主要路径。到 2026 年 12 月 31 日，两者都不存在。

半导体行业最接近的类比是设计工具厂商。相互竞争的芯片厂商都使用它的程序，因为它不卖芯片。这个类比在所有者上不成立：自 7 月起，Modular 属于其中一家。

## 相关页面

- [3.8 编译器与图优化](../../part-3-frameworks/layers/3.08-compilers.md), [3.9 内核与内核语言](../../part-3-frameworks/layers/3.09-kernels.md), [3.14 一个框架，多种芯片](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md)
- [4.6.3 编译器创业公司](../case-studies/03-compiler-startups.md), [4.6.4 芯片公司为何收购推理软件公司](../case-studies/04-chip-makers-buy-software.md)

## 来源（保留原文）

- [A] Qualcomm, annual report for the year to 27 September 2026, note 9. <https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf>
- [A] OpenRouter, seller ModelRun, read on 31 December 2026. <https://openrouter.ai/provider/modelrun>
- [A] Oak Ridge National Laboratory (2025-09-25). Mojo in science. <https://arxiv.org/abs/2509.21039>
- [B] MAX License, 21 October 2026. <https://www.modular.com/legal/max-license>
- [D] Spheron (2026-05-13). Four engines on one chip. <https://www.spheron.network/blog/modular-max-mojo-gpu-cloud-llm-inference/>
- [D] Modular (2026-08-18). News of its conference. <https://www.modular.com/blog/modcon-announcements>
- [C] Founders' interviews: Latent Space (2023-09-14), <https://www.latent.space/p/modular>; Jane Street (2025-09-03), <https://signalsandthreads.com/why-ml-needs-a-new-programming-language/>
- [D] Inworld (2025-08). <https://inworld.ai/blog/how-we-made-state-of-the-art-speech-synthesis-scalable-with-modular>
