# 4.4.6 更小的模型、更快的内核、存放笔记的货架：五家短简介

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/profiles/06-optimizers-and-stores.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/profiles/06-optimizers-and-stores.md sha256:80c06a262cba97b9 -->

**类型：** 短简介 4.4.6 · **核对日期：** 2026-12-31 · **问题：** 谁靠把模型变小、把芯片变快或把内存变大为生？ · **阅读时间：** 10 分钟

## 如何阅读这些简介

本页涵盖 Unsloth、Multiverse Computing、Wafer、WEKA 和 VAST Data。前两家缩小模型，第三家为芯片调优软件，后两家出售存储。每篇简介次序相同：公司、产品与价格、软件、外部证据、麻烦、我们的判断。

- **“位”** 指模型中每个数字的大小。位数越少，文件越小，模型也越不精确（[卡片 2.6](../../part-2-techniques/cards/2.06-quantization.md)）。
- 价格中的 **“读取”和“写出”**，指问题和答案的每百万词元。*内核*是在一种芯片上完成一项计算的小程序。
- **“笔记”** 是模型对读过的文字所保留的内容，即它的 KV 缓存。更大的架子可以省去重读同样的文字（[卡片 2.5](../../part-2-techniques/cards/2.05-kv-cache-offloading.md)）。
- **一条适用于全部五家的规则：** 要问提升是与什么相比。在本页上，同一产品可以是对方的 1.5 倍，也可以是 76 倍，取决于与什么相比。六项比较中没有一项是与竞争产品相比。

（利益冲突说明：Anthropic 是本页作者的开发者。Lightspeed 投资了 Unsloth 和 [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，NVIDIA 投资了 WEKA、VAST Data 和 Anthropic，Fidelity 投资了 VAST Data 和 Anthropic。AMD 持有 Wafer 和 Anthropic 的股份。WEKA 的测试数据有一部分录制自 Claude Code。图 1 背后那项研究的五位作者之一，目前[从原单位休假、在 Anthropic 工作](../4.09-people-origins.md)。）

<a id="unsloth"></a>

## Unsloth

**公司。** 2023 年由 Daniel Han 和 Michael Han 在旧金山创立。十二人，独立。融资金额和收入都没有公开。

**产品与价格。** 在一台机器上训练、缩小和运行模型的免费程序，以及新开放模型的现成小文件。面向企业的付费版本需要询价。

**软件。** 全部开源。属于它自己的部分，是让模型每一层有各自位数的方法。运行模型则依靠 [llama.cpp](../../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)。用户挑一个内存装得下的文件，按下启动即可。

![图 1. 缩到五分之一损失很小，再往下就是悬崖。](../../../docs/assets/charts/small-unsloth.svg)

**图 1. 缩到五分之一损失很小，再往下就是悬崖。** 来源：NVIDIA 和 ISTA 研究所的[五位作者](https://arxiv.org/abs/2609.26333)，2026 年 9 月，等级 B，使用 Qwen3.8-27B，各运行一次。他们有自己的方法要展示。

**外部证据。** 图 1 是最好的证据。Unsloth 自己也提醒不要把最小的文件用于智能体。

**麻烦。** 2026 年有两个安全漏洞，都已修复。其中一个，精心准备的模型可以在用户的机器上[运行程序](https://osv.dev/vulnerability/CVE-2026-93348)。

**判断。** 在新的开放模型与个人电脑之间，它的手最快。它还没有找到可以出售的东西。**2027 年留意：** 价目表。

<a id="multiverse-computing"></a>

## Multiverse Computing

**公司。** 2019 年在圣塞巴斯蒂安成立，起初制作量子软件。西班牙国家持有股份。据[新闻报道](https://www.democrata.es/economia/multiverse-dispara-sus-perdidas-hasta-rozar-los-24-millones-en-2025-en-plena-expansion/)引其账目，2025 年销售额 1,110 万欧元，亏损约 2,400 万欧元（等级 E）。[2026 年 7 月宣布](https://thequantuminsider.com/2026/07/27/multiverse-computing-announces-series-c-fundraising-targeting-up-to-570-million/)的一轮最多 5.7 亿美元的融资，有些报纸称已完成。我们没有找到公司这样说的通知。

**产品与价格。** 开放模型的缩小版，按词元或以文件形式出售。由 GLM-5.3 制成的 Quasar 1.2，每百万写出词元 [0.33 美元](https://docs.compactif.ai/pricing/)。原版在同一家店里是 0.64 美元。

**软件。** 方法不公开，被称为“受量子启发”。公开的文件显示的东西更为人熟悉。HyperNova 60B 的部件与 OpenAI 的 gpt-oss-120b 相同，只是更少：36 层中的 32 层，128 个专家中的 80 个（我们对文件的解读）。这就是[剪枝并重新训练](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md)。

![图 2. 由选哪些测试来决定。](../../../docs/assets/charts/small-multiverse.svg)

**图 2. 由选哪些测试来决定。** 来源：Multiverse 的页面和 [Artificial Analysis](https://artificialanalysis.ai/models/quasar-1-2-358b)，2026 年 12 月 31 日，等级 C 和 B。

**外部证据。** Artificial Analysis 对两个模型做了十一项测试。Quasar 保住原版得分的 51% 至 93%，中间值 73%。公司展示的是其中最好的三项。损失最大的是智能体任务和不编造事实。公司承诺通常少于 5%。2025 年 8 月，它缩小的 gpt-oss-120b 解出了[一项数学测试的 36.7%](https://simonwillison.net/2025/Aug/15/inconsistent-performance/)，而原版最好的卖家达到 93.3%。作为完整 GLM-5.4 的卖家，它在 21 个中最便宜，按时间第 7。咨询公司 Sopra Steria 的四位作者发现，缩小的 Llama 每个词元[能耗少 25.6%](https://arxiv.org/abs/2507.08836)（等级 B）。

**麻烦。** 2026 年 10 月至 12 月，它自己的探测程序写下 95 条通知，大多很短。Quasar 有 [98.7%](https://status.compactif.ai/) 的时间可用。

**判断。** 一半大小，一半价格，并有真实的损失。**2027 年留意：** 全部外部测试的中间值能否超过 90%，以及该轮融资是否完成。

<a id="wafer"></a>

## Wafer

**公司。** 2025 年成立，位于旧金山，21 人。它起初做的是为芯片改写慢速代码的智能体。它的一位投资者写道，那个产品[“没有打开局面”](https://www.wing.vc/content/investing-in-wafer)。于是工具的制作者变成了词元的卖家。2026 年 9 月，它以 2.2 亿美元的估值融资 4,000 万美元。同一位投资者说每年约 800 万美元（等级 D）。

**产品与价格。** 按词元出售十六个开放模型，属于最便宜之列。GLM-5.3 [读取 0.179 美元，写出 1.40 美元](https://www.wafer.ai/pricing.md)。对 GLM-5.3 和另外两个模型，已存储的文字几乎与新文字一样贵。对主要发送已存储文字的智能体，价格优势在那里缩小。对它的大多数模型，已存储的文字只要五分之一或更少。

**软件。** 在租来的芯片上使用 SGLang 和 AMD 自己的引擎。不公开的是搜索最佳设置并编写内核的智能体。

![图 3. 在 AMD 芯片上多百分之八十，没有用到一个自己的内核。](../../../docs/assets/charts/small-wafer.svg)

**图 3. 在 AMD 芯片上多百分之八十，没有用到一个自己的内核。** 来源：[Wafer](https://www.wafer.ai/blog/glm52-amd)，2026 年 7 月，自测，等级 C。

它在 AMD 芯片上的四项纪录中，三项不需要新内核。Wafer 自己也这么说。提升来自对设置的搜索。

**外部证据。** 便宜，而且大多慢：在 Artificial Analysis 上按时间 29 个中第 27、22 个中第 16、22 个中第 15 和 21 个中第 6，按成本第 3 至第 9（2026 年 12 月 30 日，我们的统计，等级 B）。它在 InferenceX 中没有结果。客户、学习应用 [Brilliant](https://www.wafer.ai/cases/brilliant) 说，账单减半，速度是原来卖家的三倍，因为它不必再事先写好答案（等级 C）。12 月，一家外部公司[检验了它](https://www.wafer.ai/security)不保留客户数据的承诺，针对经由 Vercel 网关的请求：六点中检验了五点，全部达到（由 Wafer 讲述，等级 C）。

**麻烦。** 在 2026 年的最后四十天，该服务有 99.56% 的时间[可用](https://status.wafer.ai/)。

**判断。** 它从便宜的机器中榨出很多。最接近的翻版是 AMD 自己的进步。**2027 年留意：** 一项它同时也很快的外部测试。

<a id="weka"></a>

## WEKA

**公司。** 2013 年成立，位于加利福尼亚和特拉维夫，独立，超过 500 人。融资 3.75 亿美元，最近一次估值为 2024 年的 16 亿美元。2024 年收入超过[每年 1 亿美元](https://www.weka.io/article/a-strategic-step-forward-for-weka-an-open-letter-from-our-ceo)，为全部存储业务（公司自称，等级 D）。

**产品与价格。** 把许多机器的闪存盘合成一个存储的软件。模型的笔记可以放在那里，并回到任何芯片。AWS 上的标价是[每 TB 闪存每年 1,000 美元](https://aws.amazon.com/marketplace/pp/prodview-2mfqnh6p4yurs)。

**软件。** 闭源。用于免费缓存程序 LMCache 的插件如今已算过时。WEKA 免费提供[一个回放工具](https://www.weka.io/article/meet-weka-kvlab)用于测试，附有录制的智能体会话。

![图 4. 同样的架子，是对方的 1.5 倍或 76 倍，取决于与什么相比。](../../../docs/assets/charts/small-weka.svg)

**图 4. 同样的架子，是对方的 1.5 倍或 76 倍，取决于与什么相比。** 有些提升是等待时间，另一些是工作量。来源：WEKA 及其合作伙伴，2025 和 2026 年，自己的测试，等级 C 和 D。

**外部证据。** 自 2026 年 9 月起有了一项官方测试 [MLPerf Storage 3.0](https://github.com/mlcommons/storage_results_v3.0)。它测量存储交出笔记有多快，而不是用户得到什么。一家云提交了使用 WEKA 的系统。按每秒读取的数据量，在三种设置下，它在八家卖家的共享存储中排第三、第四和最后，占用的空间也多于大多数（我们的统计，`data/calc/mlperf_storage_kv.csv`，等级 A）。

**麻烦。** 服务器厂商 HPE 在 2026 年停止出售 WEKA 和另外两家的软件，以推销自己的（[新闻报道](https://www.blocksandfiles.com/file/2025/11/07/hpe-stops-selling-qumulo-scality-and-weka-software/1721655)，等级 E）。

**判断。** 在服务器内存装不下笔记时有用。WEKA 自己也这么说。**2027 年留意：** 它承诺过的、与服务器内存的比较。

<a id="vast-data"></a>

## VAST Data

**公司。** 2016 年成立，位于纽约和以色列，约 1,200 人。2026 年 4 月估值 [300 亿美元](https://www.cnbc.com/2026/04/22/nvidia-backs-ai-company-vast-data.html)。它报告每年超过 5 亿美元的合同，同样是全部存储业务（公司自称，等级 D）。

**产品与价格。** 用于一家 AI 云全部数据的一套系统。模型的笔记是同一许可的一种用途。价格没有公开。新的 AI 云可以[在一段时间内免费](https://www.vastdata.com/press-releases/vast-data-launches-vast-takeoff-global-ai-cloud-provider-initiative)使用该软件。

**软件。** 闭源。对笔记来说，VAST 是最底层的架子，由上面的免费程序决定什么放到那里。它的[指南](https://docs.vastdata.com/develop/docs/inference)涵盖 vLLM、LMCache、Mooncake、SGLang 和 NVIDIA 的 Dynamo。

![图 5. 在 1,000 多名客户中，十四名在三个季度里承诺了超过 100 亿美元。](../../../docs/assets/charts/small-vast.svg)

**图 5. 在 1,000 多名客户中，十四名在三个季度里承诺了超过 100 亿美元。** VAST 没有说明这占总额的多大比例。来源：[VAST Data](https://www.vastdata.com/press-releases/leading-ai-builders-massive-commitments-vast-powered-infrastructure)，2026 年 11 月，等级 D。金额包含合作伙伴的硬件。

**外部证据。** 关于笔记，我们没有找到。它不在 MLPerf 这类笔记测试的十二家卖家之中。它自己和合作伙伴的测试显示，第一个词早到 2.1 至 127 倍。所有这些都是与重读文字或只用芯片内存相比。在同样的存储上，由上面的免费程序决定提升是 2.5 倍还是 4.9 倍。

**麻烦。** 2026 年 12 月 18 日，一个团伙声称掌握其客户系统中的约 317,000 条记录（[Calcalist](https://www.calcalistech.com/ctechnews/article/ozrcmahci)，等级 E）。没有人证实。我们没有找到 VAST 的回应。

**判断。** 几家大型 AI 云底下的存储。我们没有找到说自己把模型笔记放在那里的客户。**2027 年留意：** 上市文件。

## 相关页面

- [4.4 三十五家公司短简介](README.md) · [4.3.9 Tensormesh（LMCache）](../deep-dives/tensormesh.md)，LMCache 背后的公司
- [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) · [2.13 剪枝、稀疏与蒸馏](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) · [2.5 KV 缓存卸载与存储分层](../../part-2-techniques/cards/2.05-kv-cache-offloading.md)
- [2.19.10 同一个模型，不同的答案](../../part-2-techniques/case-studies/10-same-model-different-answers.md)

## 来源（保留原文）

- [A] MLCommons, results of MLPerf Storage 3.0 (2026-09-01). <https://github.com/mlcommons/storage_results_v3.0>
- [B] Five authors (2026-09-22). Disaggregated quantization, table 5. <https://arxiv.org/abs/2609.26333>
- [B] Artificial Analysis, Quasar 1.2 and GLM-5.3, 31 December 2026. <https://artificialanalysis.ai/models/quasar-1-2-358b>
- [C] Wafer (2026-07-03). GLM-5.2 on AMD chips. <https://www.wafer.ai/blog/glm52-amd>
- [C] Nebius and WEKA (2026-09-24). <https://nebius.com/blog/posts/nebius-weka-shared-kv-cache-benchmark-hgx-b300>
- Money and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
