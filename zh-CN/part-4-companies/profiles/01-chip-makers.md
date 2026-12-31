# 4.4.1 以软件论芯片公司：八家短简介

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/profiles/01-chip-makers.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/profiles/01-chip-makers.md sha256:968ad667bfd1d2e9 -->

**类型：** 短简介 4.4.1 · **核对日期：** 2026-12-31 · **问题：** 今天的模型有多少真正能在每种芯片上运行，工作由谁来做？ · **阅读时间：** 15 分钟

## 如何阅读这些简介

本页涵盖 Groq、Cerebras、SambaNova、Etched、AMD、Tenstorrent、d-Matrix 和华为。[NVIDIA](../deep-dives/nvidia.md) 有自己的一页。每篇简介次序相同：公司、产品与价格、软件、外部证据、麻烦、我们的判断。主题是软件。芯片见第 [3.18 一章讲完硬件](../../part-3-frameworks/3.18-hardware.md) 页。

- **一个问题就能区分：** 今天出了一个新的开放模型，由谁把它带到这款芯片上？对 AMD 和华为，是开源引擎的制作者与公司一起。对 Tenstorrent，任何人都可以尝试。对其余五家，只有公司自己，d-Matrix 则与一个伙伴一起。
- **速度名次**（如“13 个中第一”）由我们于 2026 年 12 月 31 日在 [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers) 的卖家榜单中按每秒词元数统计，等级 B。另外四项测试，对所有词元卖家以同样方式列在[一张表](README.md#the-same-tests-for-all-who-sell-tokens)里。
- **另外两个名字：** InferenceX 是芯片和引擎的公开测试台。MLPerf 是经过审计的行业竞赛。
- 价格中的 **“读取”和“写出”**，指问题和答案的每百万词元。*内核*是在一种芯片上完成一项计算的小程序。
- **“权重”** 是构成模型的数字。客户“自己的权重”，指它自己改动过的模型。

![图 1. 八家中只有两家有开源引擎站在自己一边。](../../../docs/assets/svg/chips-table.svg)

**图 1. 八家中只有两家有开源引擎站在自己一边。** 来源：2026 年 12 月的 vLLM 和 SGLang 代码；各公司的模型清单，2026 年 12 月 31 日；`data/calc/outside_tests.csv`。

（利益冲突说明：Anthropic 是本页作者的开发者。AMD、NVIDIA 和 Google 持有 Anthropic 的股份，AMD 自 2027 年起向它供货。这些公司中有几家与 Anthropic 共有的投资者包括 Fidelity、BlackRock、Altimeter、T. Rowe Price、Sequoia、Jane Street、淡马锡、QIA、Coatue 和 Blackstone。Claude 模型编写了华为插件的部分代码和 AMD 的部分修复。）

<a id="groq"></a>

## Groq

**公司。** 2016 年成立。2025 年 12 月，NVIDIA 以 170 亿美元取得其技术许可，[其中 130 亿美元立即支付](https://s201.q4cdn.com/141608511/files/doc_financials/2026/q4/10K-NVDA.pdf)，并雇用了它的创始人和许多工程师。这不是收购该公司（[第 4.8 页](../4.08-deals.md)）。留下的是一家云，首席执行官是新的，十二个月里的第三位。它在 2026 年融资 [10 亿美元](https://groq.com/newsroom/groq-closes-usd350-million-series-a-building-the-world-s-leading-ai-inference-cloud)，据其计划和新闻报道，NVIDIA 是投资者之一。

**产品与价格。** 在自有芯片 LPU 上按词元出售开放模型。gpt-oss-120b [读取 0.33 美元，写出 0.71 美元](https://console.groq.com/docs/models)，为 12 月 1 日提价后的价格。此前是 0.15 和 0.60 美元。

**软件。** 编译器、运行环境和服务都是闭源的。外人无法运行。每个模型都由 Groq 自己适配到芯片。

![图 2. 向所有人提供十个模型，其中四个写文字。](../../../docs/assets/charts/chips-groq.svg)

**图 2. 向所有人提供十个模型，其中四个写文字。** 十二个中有五个只对没有合同的客户关闭。在许可之前的一年里，Groq 关闭了 22 个。来源：Groq 的[模型](https://console.groq.com/docs/models)和[弃用](https://console.groq.com/docs/deprecations)清单，2026 年 12 月 31 日，我们的统计，等级 B。

**外部证据。** 快：在它出现的全部五份榜单中第一或第二。在其中四份里价格贵。在答案正确性上，Epoch AI 在 2025 年 12 月把它排在 18 个中第 10、第 10 和第 13。在月之暗面 2025 年 11 月的核查中，每条工具指令的格式都正确，但在 Kimi K2 0905 上，Groq 选择调用工具的时机与厂商的吻合度只有 100 分中的 70 分（及格线为 80，等级 C）。

**麻烦。** 免费方案如今每个模型[每天允许 100 个请求](https://console.groq.com/docs/rate-limits)（等级 B）。一篇博客记得是 [1,000 个](https://www.grizzlypeaksoftware.com/articles/p/groq-free-tier-in-2027-whats-left-after-a-year-of-cuts-veoij16h)（等级 E）。两名持股的前工程师因该交易[起诉董事](https://www.cnbc.com/2026/10/05/nvidia-groq-deal-stockholder-lawsuit.html)。Groq 称诉讼“毫无根据”。

**判断。** 它许可了配方，失去了厨师，还打算把做好的菜买回来：即装有自家芯片的 NVIDIA 版本的机柜。**2027 年留意：** 人人都能购买的模型数量。

<a id="cerebras"></a>

## Cerebras

**公司。** 2015 年成立。它制造整片晶圆大小的芯片。2026 年 5 月上市。2026 年第三季度：销售额 [2.108 亿美元](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073366/cbrsannouncesfinancialresu.htm)，其中 1.419 亿美元来自云和其他服务（等级 A）。单是 OpenAI 就带来 [7,240 万美元](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm)。OpenAI 还[借给 Cerebras](https://techcrunch.com/2026/05/04/openais-cozy-partner-cerebras-is-on-track-for-a-blockbuster-ipo/) 约 10 亿美元，并可购买其超过 3,300 万股股份。

**产品与价格。** 按词元出售答案、预留容量，或机器。gpt-oss-120b 为 0.35 和 0.75 美元，2025 年底为 0.25 和 0.69 美元，重复的文字没有折扣。

**软件。** 编译器和引擎是闭源的。在由 GPU 为晶圆读取的地方，读取由 vLLM 或 SGLang 完成。

![图 3. 向所有人提供三个，按合同提供 55 个，包含这三个。](../../../docs/assets/charts/chips-cerebras.svg)

**图 3. 向所有人提供三个，按合同提供 55 个，包含这三个。** 来源：Cerebras 的[公开](https://inference-docs.cerebras.ai/models/overview)和[专用](https://inference-docs.cerebras.ai/dedicated/overview.md)模型清单，2026 年 12 月 31 日，我们的统计，等级 B。

**外部证据。** gpt-oss-120b 最快的卖家，13 个中第一和 12 个中第一，两次也都最贵。它的答案在 10 月达到参照值的 [91.8%](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1)，误差范围为 84.9% 至 98.7%。我们没有找到解释（[案例 2.19.10](../../part-2-techniques/case-studies/10-same-model-different-answers.md)）。2025 年 12 月，Epoch AI 把它在一个模型上排在 18 个中第 4，在另一个上排在 15 个中第 11，落后 26 分，因为 39% 的答案被截断或从未返回。

**麻烦。** 一家做空机构（在股价下跌时赚钱的公司）在 10 月写道，一片晶圆约能用两年。Cerebras [予以否认](https://www.cerebras.ai/blog/what-it-took-to-build-wafer-scale-and-why-it-lasts)，并指出有一项针对十年寿命的测试。12 月，一位股东以同样的理由[提起诉讼](https://esgnews.com/cerebras-ipo-lawsuit-chip-lifespan/)。Cerebras 曾把账目中的使用年限从一至三年[提高到三至五年](https://www.cerebras.ai/blog/what-it-took-to-build-wafer-scale-and-why-it-lasts)。法院尚未作出裁决。它的[状态页](https://status.cerebras.ai/)显示 2026 年有 23 条故障通知。其免费模型代码集中的一个[漏洞](https://nvd.nist.gov/vuln/detail/CVE-2026-137418)在 11 月公开（旧评分标准 10 分中 6.3 分，新标准 2.1 分），而 Cerebras 没有回复发现者（等级 B）。

**判断。** 最高的速度，最高的价格，两位客户占销售额的 72%。**2027 年留意：** 这一比例是否下降。

<a id="sambanova"></a>

## SambaNova

**公司。** 2017 年成立。2026 年 7 月[以 110 亿美元的估值融资 10 亿美元](https://sambanova.ai/press/sambanova-completes-first-close-of-1b-financing-at-11b-valuation)。没有公开的销售数字。

**产品与价格。** 带有自家服务软件的风冷机柜，以及一个小型云。gpt-oss-120b 在那里为 0.22 和 0.59 美元。云上的四个模型全部是“预览”，[“不应用于生产环境”](https://docs.sambanova.ai/docs/en/models/sambacloud-models)。

**软件。** 编译器是闭源的。上面运行 vLLM，配一个私有插件 `vllm-rdu`，任何公开的软件包仓库里都没有它。

![图 4. 旧芯片上三十四个模型，新芯片上一个。](../../../docs/assets/charts/chips-sambanova.svg)

**图 4. 旧芯片上三十四个模型，新芯片上一个。** 来源：SambaNova，3.0.3 版的[清单](https://docs.sambanova.ai/docs/en/sambastack/service-administration/model-deployment/supported-models-and-bundles)，2026 年 12 月 21 日，我们的统计，等级 B。

**外部证据。** 在五份速度榜单中排第二至第六，总在较贵的那一半。作为 NVIDIA 芯片旁边负责写出的一半，按每块芯片计，它完成的工作[不如一个好的 NVIDIA 机柜](../../part-3-frameworks/3.18-hardware.md)。Epoch AI 把它排在 18 个中第三、第一和最后。

**麻烦。** 在旧芯片上，最新的模型一次只能服务 4 至 8 个请求。它的状态页仍列着五个已撤下的模型。

**判断。** 许多模型在一台机器上待命，切换很快。这更适合研究中心，而不是大众服务。**2027 年留意：** 有多少模型能在 SN50 上运行。

<a id="etched"></a>

## Etched

**公司。** 2022 年成立。只适合一类模型即 Transformer 的芯片。2026 年 7 月融资 3 亿美元，8 月[以 210 亿美元的估值融资 7 亿美元](https://www.etched.com/progress/from-zero-to-one)。据其自述，“10 亿美元需求”指已签订单。

**产品与价格。** 机柜，需要询价。没有价格，也没有模型清单。

**软件。** 全部自有并且闭源。我们找到的唯一公开部分，是一个带有早期编译器的 [2023 年软件包](https://pypi.org/project/etched/)。

![图 5. 256 个用户时，新代码的工作量是调优过的代码的两倍以上。](../../../docs/assets/charts/chips-etched.svg)

**图 5. 256 个用户时，新代码的工作量是调优过的代码的两倍以上。** 来源：[OpenAI 和 Etched](https://openai.com/index/faster-inference-with-etched/)，2026 年 12 月 18 日，自己的测试，等级 D。没有给出以词元计的速度。

**外部证据。** 我们没有找到。12 月的一则招聘启事要找人把这款芯片带到 InferenceX、Artificial Analysis 和 MLPerf。

**麻烦。** 它在 2024 年宣称的极高速度，就我们所知从未向外人展示过。

**判断。** 它唯一的具名客户、交易公司 Jane Street，也领投了它最近一轮。**2027 年留意：** 在公开基准中的第一行结果。

<a id="amd"></a>

## AMD

**公司。** 唯一向所有人出售的 NVIDIA 大对手。其数据中心业务在 2026 年第三季度收入 85.46 亿美元，包含处理器（等级 A）。其软件的历史见案例 [3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../../part-3-frameworks/case-studies/06-rocm-amd.md)。

**产品与价格。** 芯片和机柜。软件免费。MI355X 在 DigitalOcean 每小时 [4.50 美元](https://www.digitalocean.com/pricing/gpu-droplets)，是一项可以收回的报价。

**软件。** 全部开源。AMD 的代码位于 vLLM 和 SGLang 的主项目中。自 2026 年 7 月起，它名为 [Hyperloom](https://github.com/AMD-AGI/Hyperloom/blob/c98504e3485e4121b1856f91f6ba83fa6b4cdd68/docs/upstream-results.md) 的智能体寻找损失的速度并提交修复，由 Claude 和 Codex 驱动。

![图 6. 被接受的修复中，近一半只是让模型能运行或正确作答。](../../../docs/assets/charts/chips-amd.svg)

**图 6. 被接受的修复中，近一半只是让模型能运行或正确作答。** 来源：Hyperloom 的清单和两个引擎的历史，2026 年 12 月 2 日，我们的统计，等级 A。

**外部证据。** InferenceX 的 7,568 次运行中，2,703 次在 AMD 上。在 14 种新模型情形中的 7 种，AMD 的 MI355X 在 15 至 69 天后追到 NVIDIA B200 工作量的十分之九。另外七种在测试期间没有达到。完整比较见[案例 3.19.6](../../part-3-frameworks/case-studies/06-rocm-amd.md)。

**麻烦。** 连接其芯片的库中有一个缺陷，网络中的邻居可借此[运行代码](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-6033.html)。它在 2026 年 7 月修复，9 月公开。而且，vLLM 只在某一个 Python 版本上能用一行命令安装。使用较旧的版本时，装上的是为 NVIDIA 准备的程序，然后失败。

**判断。** 这里唯一能运行几乎每个新开放模型的芯片，代码人人可读。新模型仍最先在那里出问题。**2027 年留意：** MI455X 的首个公开结果。

<a id="tenstorrent"></a>

## Tenstorrent

**公司。** 2016 年成立，约 1,000 人。2026 年 10 月[以 62 亿美元的估值融资 15 亿美元](https://finance.yahoo.com/technology/ai/articles/tenstorrent-announces-1-5b-series-120000649.html)。

**产品与价格。** 卡、[9,999 美元](https://www.storagereview.com/news/tenstorrent-quietbox-2-brings-risc-v-ai-inference-to-the-desktop)起的工作站、服务器、设计许可，如今还有词元。

**软件。** 一直到驱动程序都是开源的，并有用于 vLLM 的开源插件。任何人都可以带来模型。新类型的模型必须手工编写。

![图 7. 按它自己的评分，开源软件在语言模型上只走到一半。](../../../docs/assets/charts/chips-tenstorrent.svg)

**图 7. 按它自己的评分，开源软件在语言模型上只走到一半。**“可用”（functional）指至少达到可能速度的十分之一，“完成”（complete）指至少一半。对图片、声音和视频，46 项中有 43 项为“完成”。来源：Tenstorrent，[0.29.0 版发布清单](https://github.com/tenstorrent/tt-inference-server/tree/a75c3561d4a1a005816f35778d85c992800a023a)，2026 年 12 月 30 日，116 对语言模型与机器的组合，我们的统计，等级 A。

**外部证据。** 一项二手的媒体测试：2026 年 4 月发布前，EE Times 在 16 台各有 32 块芯片的服务器上，看到 DeepSeek R1 单用户[每秒 255 词元](https://www.indexbox.io/blog/tenstorrent-launches-galaxy-blackhole-server-and-cluster/)。公司说“最高 350”（等级 E）。它不在 InferenceX 中。

**麻烦。** 它的一个模型 GLM-5.3，在最近九十天里只有 [94.2%](https://status.tenstorrent.com/) 的时间可用。大部分空档以维护的名义事先通知过。2026 年 10 月，它的开源库中的一个[漏洞](https://nvd.nist.gov/vuln/detail/CVE-2026-113743)公开（旧评分标准 10 分中 6.3 分，新标准 2.1 分）。较新的版本已将其关闭。

**判断。** 它是其中最开放的，并诚实地给自己打分。一个意外：在市场平台 OpenRouter 上，它三十天售出 1.402 万亿词元，多于 Groq、Cerebras 和 SambaNova 的总和。它在那里便宜，但不快。它的五个模型中有三个由哪种芯片提供服务，没有公开。**2027 年留意：** 第一个标为“top performance”（顶级性能）的语言模型。

<a id="d-matrix"></a>

## d-Matrix

**公司。** 2019 年成立，超过 250 人。融资 4.5 亿美元，最近一轮在 2025 年，估值 20 亿美元。

**产品与价格。** 负责写出的卡，单独使用或放在 GPU 旁边。没有公开价格。演示云需要排队等候。

**软件。** 除一个工具外都是闭源的。2026 年它收购了 [Wallaroo](https://www.unite.ai/d-matrix-buys-wallaroo-to-orchestrate-inference-across-chips/)，后者的程序在混合芯片上指挥模型。

![图 8. 两块 GPU 和 24 张卡，共 50 块芯片，只为一个快速的答案。](../../../docs/assets/charts/chips-dmatrix.svg)

**图 8. 两块 GPU 和 24 张卡，共 50 块芯片，只为一个快速的答案。** 来源：[d-Matrix](https://www.d-matrix.ai/from-20b-to-120b-heterogeneous-attention-ffn-disaggregation-for-gpt-oss-120b-with-d-matrix-corsair-and-nvidia-h100/)，2026 年 12 月，自己的测试，等级 D；另外三项来自 InferenceX，等级 B。最后一根柱子是四个用户中每个用户的数值。

**外部证据。** 我们没有找到。

**麻烦。** 一张卡有 2 GB 快速内存。对一个中等大小的模型，d-Matrix 需要 24 张。它还让专家的选择偏向已经加载的那些。它自己说明了这一点：92.1% 的词保持不变。

**判断。** 它通过普通网络，把模型的每一层切分到两家厂商的芯片之间。我们不知道更早的例子。NVIDIA 用自家的芯片做同样的事。**2027 年留意：** 首个外部结果。

<a id="huawei"></a>

## 华为

**公司。** 1987 年成立，未上市。[2025 年](https://www.huawei.com/en/news/2026/3/annual-report-2025)销售额 8,809 亿元。其 AI 芯片昇腾没有单列。

**产品与价格。** 芯片、机柜，以及来自其云的词元，软件全部免费。

**软件。** 三条路同时走：自己的引擎 MindIE、vLLM 的插件，以及 SGLang 内部的代码。基础层 CANN 是公开的，但其许可证只允许[“仅用于装有华为 AI 处理器的系统”](https://raw.gitcode.com/cann/ops-transformer/raw/master/LICENSE)。所以它不是通常意义上的开源。

![图 9. 投入外来引擎插件的工作，多于华为自己的引擎。](../../../docs/assets/charts/chips-huawei.svg)

**图 9. 投入外来引擎插件的工作，多于华为自己的引擎。** 来源：GitHub 上的主分支，2026 年 1 月至 12 月，我们的统计，等级 A。MindIE 的主站在另一个网站，所以它的计数可能偏低。

**外部证据。** 没有中立的。京东的工程师用自己的引擎，从同样的芯片得到 MindIE [1.2 至 1.7 倍](https://arxiv.org/abs/2510.14686)的工作（等级 B，旧版本）。DeepSeek [写道](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/cdd32f0ce5827ccdb817745d961d27c5353ec61e/doc/inference_deployment_qa.md)，按其夜间价格，一块昇腾 950DT 每小时赚 17.6 美元，一块 NVIDIA SM100 赚 47.5 美元（等级 C）。

**麻烦。** 据[美国 2025 年 5 月的指引](https://www.bis.gov/media/1575)，使用昇腾 910B、910C 和 910D 可能违反出口规定（等级 A）。其清单是开放式的，针对这一级别的所有中国芯片。DeepSeek 使用的较新的 950 没有点名。vLLM 自己的[昇腾测试任务](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/.buildkite/hardware_tests/ascend_npu.yaml)曾被关闭一段时间。12 月 31 日它又开始运行，失败也不会阻止发布。

**判断。** 我们没有找到另一家既在两个开源引擎内部、又有顶级实验室在其芯片上正式运行模型的中国芯片厂商。代价是一支庞大的团队（我们的解读）：一年里有 863 人为插件编写代码，并非都是华为的人。**2027 年留意：** 插件能否在两个版本之内跟上 vLLM。12 月底，它的稳定版落后六个版本，测试版落后一个。

## 相关页面

- [4.4 三十五家公司短简介](README.md) · [4.3.14 NVIDIA 的推理软件](../deep-dives/nvidia.md) · [4.3.11 Gimlet Labs](../deep-dives/gimlet-labs.md)
- [3.14 一个框架，多种芯片](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) · [3.18 一章讲完硬件](../../part-3-frameworks/3.18-hardware.md) · [3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../../part-3-frameworks/case-studies/06-rocm-amd.md)
- [4.6.4 芯片公司为何收购推理软件公司](../case-studies/04-chip-makers-buy-software.md)

## 来源（保留原文）

- [A] Cerebras, 10-Q for the third quarter of 2026. <https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm>
- [A] Tenstorrent, release list of tt-inference-server, 30 December 2026. <https://github.com/tenstorrent/tt-inference-server>
- [B] Epoch AI, sweep of sellers, December 2025. <https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep>
- [B] JD.com (2025-10-16). xLLM. <https://arxiv.org/abs/2510.14686>
- [D] OpenAI and Etched (2026-12-18). <https://openai.com/index/faster-inference-with-etched/>
- Money, purchases and counts: `data/funding.csv`, `data/deals.csv` and `data/calc/profile_facts.csv`, with a link in each row.
