# 4.3.14 NVIDIA 的推理软件

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/nvidia.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/nvidia.md sha256:b6b202233ca587c0 -->

**类型：** 公司深度解析 4.3.14 · **核对日期：** 2026-12-31 · **类别：** 芯片厂商，它的软件业务 · **来源：** 申报文件、文档、发布说明、价格页、代码历史、一位客户的博文、新闻报道 · **阅读时间：** 15 分钟

**本页涵盖什么。** 只讲运行、打包和分发模型的软件，而且只把它当作生意来讲。引擎 [TensorRT-LLM](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) 和流量指挥 [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) 各有专页。[公开封闭的核心](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md)一事也有专页。

## 概况

| | |
|---|---|
| 作用 | 运行模型的软件大多免费提供。按芯片出售支持、更稳定的版本和一些闭源部分 |
| 标价 | 每芯片每年 [4,500 美元](https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html)，或在云中每小时 1 美元 |
| 软件销售的最后一个数字 | 每年 [15 亿美元](https://www.fool.com/earnings/call-transcripts/2024/11/20/nvidia-nvda-q3-2025-earnings-call-transcript/)，为全部软件、服务和支持的年化收入，2024 年 11 月（其首席财务官，等级 C） |
| 最新的收购 | Hugging Face。据申报文件约 119 亿美元，加上给留任员工的额外报酬为 [129 亿美元](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/)。2026 年 9 月达成协议，尚未完成 |
| 芯片 | 自己制造 |
| 结论 | **暂时的优势。** 它自己的容器如今在由别人领导的开源引擎上运行，而且每年都有更多软件变成免费。持久的东西在下面：CUDA 和芯片 |

（利益冲突说明：Anthropic 是本页作者的开发者。NVIDIA 承诺向 Anthropic [投资最多 100 亿美元](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships)，并在其上市时[买入股份](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm)，据一位[分析师](https://futurumgroup.com/insights/anthropic-ipo-makes-its-biggest-suppliers-shareholders/)引用的新闻报道约为 100 亿美元（等级 E）。本页的对手 AMD 也买入了股份，并将自 2027 年起向 Anthropic 供货。Anthropic 在 NVIDIA 芯片上运行模型。Claude Code 帮助编写了 Dynamo 和 TensorRT-LLM 的部分代码。）

## 创立故事

这里没有创始人，只有一次缓慢的转向。2006 年，NVIDIA 把用于自家芯片的语言 CUDA 交给程序员。2016 年有了针对成品模型的编译器，2018 年有了服务器程序。这一切都是为了卖芯片。

2023 年前后，软件要成为一门独立的生意。那年 11 月，首席财务官承诺软件和支持到 1 月达到 [10 亿美元的年化收入](https://www.fool.com/investing/2023/11/28/nvda-stock-earnings-call-q3-ai-stocks/)。2024 年 3 月，NVIDIA 把模型连同引擎装进一个名为 NIM 的容器出售。8 月，它的目标是每年近 20 亿美元。

**然后方向变了。** 2025 年 3 月，免费的 Dynamo 出现，TensorRT-LLM 的核心公开。2026 年 3 月，NIM 去掉 NVIDIA 自己的引擎，改用免费的 vLLM（版本见 `data/calc/nim_engine_versions.csv`）。约自 2026 年 8 月起，NIM 本身也[免费](https://docs.nvidia.com/nim/large-language-models/2.1.8/about-nim-llm/nim-offerings)了。10 月，NVIDIA 开源了用于共享芯片的程序 [Run:ai](https://developer.nvidia.com/blog/nvidia-runai-is-now-open-source-as-part-of-nvidia-dsx-ai-factory-platform/)，据报道当初以 7 亿美元收购。NVIDIA 解释过单个步骤：它写道，开源的 Run:ai 让合作伙伴能更快地把产品推向市场。对整个转向，我们没有找到公开说明。

## 时间线

![图 1. 十年里可卖的越来越多，两年里送出的越来越多。](../../../docs/assets/svg/nvidia-timeline.svg)

**图 1. 十年里可卖的越来越多，两年里送出的越来越多。** 来源：`data/milestones.csv` 和 `data/deals.csv`，2006 至 2026 年。

## 客户买的是什么

![图 2. 最新的版本免费。固定不变的版本和可以打电话找的人要收钱。](../../../docs/assets/svg/nvidia-doors.svg)

**图 2. 最新的版本免费。固定不变的版本和可以打电话找的人要收钱。** 来源：NVIDIA 的价格页和许可证页，以及 AWS Marketplace，2026 年 12 月。

NVIDIA 不出售词元。它在 [OpenRouter](https://openrouter.ai/providers) 上免费提供四个自家模型，30 天约 28 万亿词元，并可用在那里得到的文字进行训练（等级 A）。

## 软件栈

![图 3. 底层闭源，中间开源，容器里的引擎来自别人。](../../../docs/assets/svg/nvidia-stack.svg)

**图 3. 底层闭源，中间开源，容器里的引擎来自别人。** 来源：许可证和发布说明，2026 年 12 月。

闭源底层的条款很明白。CUDA 的工具、TensorRT 和驱动程序[“仅授权在使用 NVIDIA 平台的系统上运行”](https://www.nvidia.com/en-us/agreements/enterprise-software/product-specific-terms-for-ai-products/)。开源部分使用自由许可证。带支持的版本只有针对 NVIDIA 芯片的。

## 技术路线

| 技术 | 作用 | 它给的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | TensorRT-LLM 内有 9,330 个编译好的程序 | 在相同的用户速度下，为最好对手的 0.25 至 1.76 倍，16 对公开结果（[第 3.3 页](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)） | A |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Dynamo 把读取和写出交给不同的服务器 | 与普通引擎相比，八对公开结果：在最低的每用户速度下八对全部领先，工作量为 1.2 至 2.6 倍。在中间速度下，七对为 0.99 至 1.4，使用编程会话的一对为 2.5。在最高速度下，八对中有七对落后，为 0.16 至 0.68。模型、芯片和日期见 [`dynamo_vs_plain.csv`](../../../data/calc/dynamo_vs_plain.csv)（[第 3.4 页](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md)） | A |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | NVFP4，内建于其较新芯片的 4 位格式 | 见该卡片，附质量测试 |  |
| [2.13 剪枝、稀疏与蒸馏](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | Puzzle，由随 Deci 收购的团队制作：从 700 亿个数字的模型得到一个 510 亿的模型 | 在一块 H100 上[工作量 2.17 倍，测试得分保持原模型的 98.4%](https://arxiv.org/abs/2411.19146)，自己的测试 | C |

## 公司背后的洞见

![图 4. 三笔交易的花费，远超 NVIDIA 上次所说的软件年收入。](../../../docs/assets/charts/nvidia-money.svg)

**图 4. 三笔交易的花费，远超 NVIDIA 上次所说的软件年收入。** 来源：2026 年的申报文件；2024 年 11 月的财报电话会。交易是一次性付款，销售额是年化数字，而且早两年。Groq 设计芯片，其价格是一份许可的价格。Hugging Face 尚未完成。

**软件卖的是芯片。** 这是我们的解读，数字与之相符。在给出最后一个软件数字的那个季度，全部销售额是 351 亿美元。所以软件和支持约为百分之一。2025 和 2026 年的年度报告带有同样的标准警告：NVIDIA [“可能无法卖出任何有意义的独立软件或服务”](https://s201.q4cdn.com/141608511/files/doc_financials/2026/q4/10K-NVDA.pdf)。

首席执行官的看法不同。2026 年 10 月，Jensen Huang 说，软件许可将成为业务的“重要部分”，例如运行智能体的软件[每芯片每年约 2,000 美元](https://www.tomshardware.com/pc-components/gpus/nvidia-discusses-usd2-000-per-gpu-annual-software-fee-for-running-agents-on-ai-infrastructure-firm-already-charges-more-than-twice-that-amount-for-its-ai-enterprise-software-platform)（新闻报道，等级 E）。这只是一个例子，没有产品，也没有日期。它不到今天标价的一半。

## 对开源的贡献

![图 5. 在别人的引擎里，NVIDIA 很卖力，AMD 更卖力。](../../../docs/assets/charts/nvidia-people.svg)

**图 5. 在别人的引擎里，NVIDIA 很卖力，AMD 更卖力。** 来源：代码历史，2026 年 7 月至 12 月，按公司邮箱地址统计，`data/calc/chipmakers_in_projects.csv` 和 `pytorch_people.csv`，等级 A。

2024 年全年，NVIDIA 的人对 vLLM 和 SGLang 做了七次改动。2026 年的半年里是 760 次。NVIDIA 还拥有一些有用的部件：在芯片之间搬运数据的 NIXL，缩小模型的 Model Optimizer，以及自 2025 年 12 月起的 Slurm，即许多超级计算机的任务规划程序。一些用户[担心](https://www.thestar.com.my/tech/tech-news/2026/04/07/nvidia-acquisition-of-schedmd-sparks-worry-among-ai-specialists-about-software-access) Slurm 如今会偏向 NVIDIA 芯片（新闻报道，等级 E）。一年后，针对 AMD、Intel 和 Amazon 的插件仍在，而且 2026 年 10 月 NVIDIA 自己的人为 AMD 写了一个新的（我们对其代码的解读，等级 A）。

## 独立的性能证据

NVIDIA 不出售答案，所以其他公司页面上的外部测试不适用。我们没有找到对 NIM 的外部测试。有更好的东西：NVIDIA 自己的问题清单。

![图 6. 在最后一个带有自家引擎的容器中，NVIDIA 建议大模型使用另一个引擎。](../../../docs/assets/charts/nvidia-nim.svg)

**图 6. 在最后一个带有自家引擎的容器中，NVIDIA 建议大模型使用另一个引擎。** 来源：[NIM 1.15 的发布说明](https://archive.docs.nvidia.com/nim/large-language-models/1.15.0/release-notes.html)，2026 年 12 月读取，我们的统计，等级 C。已知问题的清单只显示输的情形。

下一个版本就不带自家引擎了。在公开基准 InferenceX 中，情形好坏参半：TensorRT-LLM 在一些模型上明显领先，在另一些上远远落后。

## 客户案例

**Microsoft Bing，2024 年 12 月。** 最好的案例[由客户](https://blogs.bing.com/search-quality-insights/2024/12/Bing-s-Transition-to-LLM-SLM-Models-Optimizing-Search-with-TensorRT-LLM/)讲述。Bing 把用于“深度搜索”的一个小语言模型从 vLLM 搬到 TensorRT-LLM，使用 A100 芯片。二十批中有十九批在 3.03 秒内就绪，此前为 4.76 秒。一个运行中的副本每秒回答 6.6 个查询，此前为 4.2 个。Bing 写道，成本下降了 57%。

**核对算术。** 6.6 比 4.2 多 57%。所以博文似乎把多 57% 的查询当成了少 57% 的成本（我们的解读）。在机器价格相同时，一次查询的成本少 36%。

**而且两样东西同时变了。** 旧的一方是 2023 年 10 月的 vLLM，使用 16 位数字。新的一方年轻半年，使用 8 位。所以这一提升既归功于引擎，也归功于格式和版本新旧。等级 D。

## 客户

| 证据水平 | 谁 |
|---|---|
| 自己的说法，关于免费软件 | Bing；Baseten、DeepInfra、Prime Intellect 和 Together AI 使用 [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) |
| 由 NVIDIA 在自己的材料中引用或提及 | [Pinterest](https://nvidianews.nvidia.com/news/dynamo-1-0) 关于 Dynamo；[Amgen（用于训练）和 ServiceNow](https://www.nvidia.com/en-us/data-center/products/ai-enterprise/) 关于付费套餐 |
| 转售或托管它 | AWS、Microsoft、Google 和 Oracle 在各自的商店中；AWS 还托管 Dynamo |
| 在收购后失去服务 | OctoAI、Lepton 和 CentML 的客户。Inception 在 2026 年 12 月 28 日终止服务；NVIDIA 收购该公司只是报道（等级 E） |

我们没有找到公开说自己为该软件付多少钱的客户。

## 定价

4,500 美元的许可，如果芯片从不休息，是每小时 51 美分。在云中，同样的权利每小时 1 美元。所以每年超过 4,500 小时，即约一半的时间，按年许可更便宜（由我们计算）。买五年的价格与四年相同。某些卡附带五年许可。学校和年轻公司付四分之一。

## 收入

| 说法的日期 | 软件、服务和支持的数字 | 类型 | 等级 |
|---|---|---|---|
| 2023 年 11 月 21 日 | 到 2024 年 1 月每年 10 亿美元 | 预测 | C |
| 2024 年 8 月 28 日 | 到 2025 年 1 月每年近 20 亿美元 | 预测 | C |
| 2024 年 11 月 20 日 | 每年 15 亿美元，到 2025 年 1 月超过 20 亿美元 | 年化收入和预测 | C |
| 此后 | 没有，在我们打开的每次电话会和每份申报文件中都没有 |  |  |

**两年的沉默也是一项发现。** 这些数字不只包含推理，例如还有用于仿真的软件。NVIDIA 的报告没有单列软件一项。

## 算力

它制造芯片，并最先得到新的。为了自己的研究，它也租用：其首席财务官在 2026 年 11 月 17 日的[财报电话会](https://s201.q4cdn.com/141608511/files/content_files/NVDA-3Q27-Earnings-Transcript.pdf)中说，数据中心和云的合同略超过 1,000 亿美元（等级 C）。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 NVIDIA |
|---|---|---|
| [vLLM 和 Inferact](inferact.md)、[SGLang 和 RadixArk](radixark.md) | 免费，支持许多种芯片，最先支持新模型 | 同样的引擎，针对其芯片测试过，附带支持 |
| [Red Hat](red-hat.md) | 在几种芯片上对 vLLM 的支持 | 芯片和软件由一家供应商提供 |
| [Modular](modular.md)，归 Qualcomm 所有 | 一个程序用于几家芯片厂商 | 成品内核的范围最广 |
| AMD 的软件 | 免费，在开源引擎中投入的人更多 | CUDA 多年的领先 |

**一家公司，四种角色。** NVIDIA 现在或曾经是我们十六家公司中八家的股东：Baseten、Fireworks、Together、fal、DeepInfra、RadixArk、Tensormesh，以及出售之前的 OpenRouter（`data/calc/nvidia_stakes.csv`）。它制造其中几乎所有公司都在租用的芯片。它在其中大多数公司使用的两个引擎里编写代码，并在旁边出售支持。融到的钱有多少以订单形式回到 NVIDIA，就我们所知没有人说过。

**收购方面的麻烦。** 美国司法部正在审查 Groq 交易的结构是否[为了避开审查](https://thenextweb.com/news/doj-nvidia-groq-licensing-antitrust-review)（《纽约时报》，2026 年 9 月，经转述，等级 E）。它还[关注了](https://www.tomshardware.com/tech-industry/artificial-intelligence/dept-of-justice-reportedly-probes-nvidia-over-usd13-billion-hugging-face-ai-platform-acquisition-concerns-raised-over-competition-in-ai-and-pressure-on-customers) Hugging Face 和 Slurm 的制作者（Reuters，经转述，等级 E）。NVIDIA 称 Groq 的故事是“美国制度按设计运转的绝佳例子”。两家美国机构在 12 月 17 日写道，这类大型交易[必须事先申报](https://www.ftc.gov/system/files/ftc_gov/pdf/joint-ftc-doj-reverse-acquihire-statement.pdf)。对 Hugging Face，NVIDIA 自己[请求](https://ieu-monitoring.com/editorial/eu-commission-to-review-nvidias-proposed-acquisition-of-hugging-face/1257079)欧盟委员会审查，在审查结束之前不得完成交易。

**软件方面的麻烦。** 2026 年 5 月，NVIDIA 关闭了其[服务程序 Triton 的一个漏洞](https://www.tenable.com/cve/CVE-2026-24207)，评分为 10 分中的 9.8 分，陌生人不必登录就能进入。2025 年 8 月，安全公司 Wiz 展示过如何[完全接管](https://www.infosecurity-magazine.com/news/vulnerabilities-nvidias-triton/)一台运行 Triton 的服务器。在一次检索中，我们没有找到以这种方式真正入侵的报告。十二个 NIM 模型（包括 Kimi K3 的容器）将在 [2027 年 1 月 17 日](https://docs.nvidia.com/nim/large-language-models/2.1.8/resources/eol-notices)失去支持。NVIDIA 承诺至少提前 30 天通知。页面没有写明它在哪一天告知客户。2026 年 5 月，一些以声音为业的人起诉 NVIDIA 和另外八家公司，称其未经同意用他们的声音进行训练（[新闻报道](https://capitolnewsillinois.com/news/tech-giants-sued-over-stealing-voices-of-well-known-journalists-voice-actors-to-train-ai/)，等级 E）。

**它收购的公司后来怎样，** 见关于[交易](../4.08-deals.md)和[编译器创业公司](../case-studies/03-compiler-startups.md)的页面。

## 优势检验

![图 7. 强项在软件下面，而不在软件里面。](../../../docs/assets/charts/nvidia-advantage.svg)

**图 7. 强项在软件下面，而不在软件里面。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 没有对其所售产品的外部测试；自家引擎在一些测试中领先，在另一些中落败 |
| 流程锁定 | 2 | 用 CUDA 写的代码要离开就得重写，但这里所说的 NIM 和 Dynamo 使用标准接口 |
| 对开源的影响力 | 3 | 拥有广泛使用的部件；两个主要引擎一个也不领导 |
| 获取芯片的能力 | 5 | 自己制造 |
| 客户关系 | 2 | 赞扬和案例都关于免费软件；没有人谈到付费版 |
| 独有的工作负载数据 | 1 | 可用发给其免费模型的文字进行训练；没有展示对其软件的收益 |
| 人才 | 4 | 整个领域都在使用的格式和内核的作者 |
| 中立性 | 3 | 任何模型，任何大型云，只用一家厂商的芯片 |
| 融资能力 | 5 | 世界上最大公司之一的资产负债表 |

**资金充足的对手能在 12 个月内照搬吗？** 容器、规划者和芯片共享可以。Red Hat 出售的东西大致相同。带有几千个内核的 CUDA 不行。但运行 vLLM 的客户几乎碰不到 CUDA，而 vLLM 也能在其他芯片上运行。

**结论：暂时的，** 这是就软件作为生意而言。它的引擎在两年半之内，就在自家产品中把位置让给了免费的对手。下面的基础已经维持了二十年，它赚的钱体现在芯片的价格里。

## 看多与看空

**看多。** 有几百万块芯片在使用。对每一块收取少量费用，用于智能体和支持，就会是一门大生意。有了 Hugging Face，NVIDIA 将拥有大多数开放模型所在的地方。

**看空。** 它收过费的一切，过一段时间都会变成免费。引擎由别人领导，AMD 在其中投入的人更多，而它的收购如今遇上了监管机构。

**能一锤定音的事实：** 申报文件中的软件数字，或智能体软件的价目表。

半导体行业最接近的类比是芯片工厂交给客户的设计套件。它对客户来说花费很少，只适用于一家工厂，并带来晶圆订单。这个类比在对手上不成立：只有工厂自己能编写自己的设计套件，而 NVIDIA 芯片的引擎有免费的对手，它们也能用于其他芯片。

## 相关页面

- [3.3 NVIDIA TensorRT-LLM](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md), [3.4 NVIDIA Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md), [3.19.4 芯片公司为何把软件送出去：TensorRT-LLM 与 Dynamo](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md)
- [4.6.4 芯片公司为何收购推理软件公司](../case-studies/04-chip-makers-buy-software.md), [4.8 交易](../4.08-deals.md)
- [3.18 一章讲完硬件](../../part-3-frameworks/3.18-hardware.md)
- [6.3 通往 2030 年的几种情景](../../part-6-synthesis/6.3-scenarios.md)

## 来源（保留原文）

- [A] NVIDIA, annual report for the year to January 2026. <https://s201.q4cdn.com/141608511/files/doc_financials/2026/q4/10K-NVDA.pdf>
- [B] NVIDIA, price list and license guide, opened 2026-12-31. <https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html>
- [B] NVIDIA, NIM offerings, version 2.1.8, opened 2026-12-31. <https://docs.nvidia.com/nim/large-language-models/2.1.8/about-nim-llm/nim-offerings>
- [B] NVIDIA, release notes of NIM 1.15 (2025), last changed 2026-08-21. <https://archive.docs.nvidia.com/nim/large-language-models/1.15.0/release-notes.html>
- [C] Earnings call of 20 November 2024, transcript. <https://www.fool.com/earnings/call-transcripts/2024/11/20/nvidia-nvda-q3-2025-earnings-call-transcript/>
- [D] Bing (2024-12-17). TensorRT-LLM in search. <https://blogs.bing.com/search-quality-insights/2024/12/Bing-s-Transition-to-LLM-SLM-Models-Optimizing-Search-with-TensorRT-LLM/>
