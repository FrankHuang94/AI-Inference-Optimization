# 4.3.3 Together AI

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/together-ai.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/together-ai.md sha256:d1bf34931c68dabf -->

**类型：** 公司深度解析 4.3.3 · **核对日期：** 2026-12-31 · **类别：** 推理云 · **来源：** 公司博文和文档、供应商的申报文件、六项外部测试、两位客户自己的说法 · **阅读时间：** 15 分钟

## 概况

| | |
|---|---|
| 作用 | 为其他公司运行、调优并训练开放 AI 模型，并出租芯片集群 |
| 成立 | 2022 年 6 月，旧金山 |
| 最近一轮融资 | C 轮，8 亿美元，投后估值 83 亿美元，[2026 年 7 月](https://aramcoventures.com/news/together-ai-raises-800-million-at-8-3-billion-valuation-to-make-frontier-ai-accessible-to-all/)（等级 D） |
| 收入 | 未公布。“年度签约额”超过 11.5 亿美元，这不是一回事。见[收入](#revenue) |
| 芯片 | 大多为租用，部分自有 |
| 结论 | **暂时的优势。** 一流的研究，而其中大部分是公开的 |

（利益冲突说明：Anthropic 是本页作者的开发者。General Catalyst 和 Coatue [对两家都有投资](https://www.anthropic.com/news/series-h)，[Salesforce Ventures](https://www.anthropic.com/news/anthropic-series-c)、[NVIDIA](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) 和 [SK Telecom](https://www.anthropic.com/news/skt-partnership-announcement) 也是如此。Together 把开放模型作为比 Anthropic 的 Claude 更便宜的选择来出售。在公布的实验中，其编译器的智能体在使用 Claude Opus 5.5 的 Claude Code 上运行，其中一些实验的对手就是单独的 Claude Code。）

## 创立故事

创始人在 2024 年 2 月的[一期播客](https://www.latent.space/p/together)中亲口讲过这段经历。Vipul Ved Prakash 编写过著名的垃圾邮件过滤器，并把一个推文搜索引擎卖给了 Apple。教授 Ce Zhang 用了十年时间压缩计算机之间的流量。斯坦福的 Christopher Ré 把他们聚到一起，同在斯坦福的 Percy Liang 也加入进来。

最初的想法是把“互联网各处”闲置的 GPU 汇集起来。2022 年 11 月，[第一个版本](https://www.together.ai/blog/benchmarking-language-models-using-the-together-research-computer)主要在大学的空闲机器上运行。到 2023 年 7 月，Together 出售的是普通数据中心里的算力。我们没有找到解释。我们的解读：客户想要一直开着的芯片。同一周，[FlashAttention](../../part-2-techniques/breakthroughs/03-flashattention.md) 的第一作者 Tri Dao 作为首席科学家加入。

## 时间线

![图 1. 想法在第一年改变了；研究团队留了下来。](../../../docs/assets/svg/together-timeline.svg)

**图 1. 想法在第一年改变了；研究团队留了下来。** 来源：`data/milestones.csv`和`data/funding.csv`，2022 至 2026 年。

![图 2. 估值在 28 个月里增长到 6.6 倍。](../../../docs/assets/charts/together-value.svg)

**图 2. 估值在 28 个月里增长到 6.6 倍。** Baseten 和 Fireworks 增长得更快。 来源：`data/funding.csv`，2023 至 2026 年。

## 客户买的是什么

![图 3. 与 Baseten 和 Fireworks 不同，Together 还出租裸集群。](../../../docs/assets/svg/together-doors.svg)

**图 3. 与 Baseten 和 Fireworks 不同，Together 还出租裸集群。** 来源：Together 价格页和文档，2026 年 12 月。

货架变化很快。我们统计到，自 2024 年 8 月以来有 231 个模型离开了共享服务。图片和视频[将在 2027 年 1 月 4 日终止](https://docs.together.ai/docs/deprecations)。2026 年 12 月 31 日，店里已经一个也没有了。其中许多一直转售自一家专业公司 [Runware](https://www.together.ai/blog/40-new-image-and-video-models)。

## 软件栈

![图 4. 以自己的引擎为主，但旁边也有开源引擎在工作。](../../../docs/assets/svg/together-stack.svg)

**图 4. 以自己的引擎为主，但旁边也有开源引擎在工作。** 来源：Together 的博文，2023 至 2026 年；供应商的申报文件和新闻稿，2026 年。

它的两个客户故事点名了开源引擎：Yutori 用 [vLLM](https://www.together.ai/customers/yutori)，Cursor 用 [TensorRT-LLM](https://www.together.ai/blog/learn-how-cursor-partnered-with-together-ai-to-deliver-real-time-low-latency-inference-at-scale)。

## 技术路线

| 技术 | 自称做什么 | 自报数字 | 等级 |
|---|---|---|---|
| [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md) | 由智能体（这里是 Claude Opus 5.5）重写线上模型的*内核*，即在芯片上完成运算的小程序 | 在一个用户的[六对比较](https://arxiv.org/abs/2611.14681)中，为最好公开结果的 1.04 至 1.76 倍，中间值 1.24。最高的那一对，Together 用八块芯片，对方用四块；据其论文，对手的软件在八块上并不更快 | D |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | ATLAS，一个为后续词语写草稿、从线上流量中学习的小模型 | 一个用户时为不用猜测器的 [2.65 至 3.18 倍](https://www.together.ai/blog/adaptive-learning-speculator-system-atlas)，八个用户时为 1.41 至 1.96 倍。与它自己的固定猜测器相比为 1.39 至 1.75 倍。以上都是在它完全适应了一组范围很窄的问题之后 | D |
| [2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 把还没有人读过的提示词送到单独的池 | 请求数[最多增加 35% 至 40%](https://www.together.ai/blog/cache-aware-disaggregated-inference) | D |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 在每个价格旁标明数值格式 | [23 个报价中有 14 个](https://docs.together.ai/docs/serverless-models)以 4 位运行；三个没有说明格式 | B |

## 公司背后的洞见

**速度就是搬运数据的问题。** Zhang 用一句话说明：“归根结底都是数据搬运。”FlashAttention 让数据靠近芯片的运算单元，后来的内核遵循同样的想法。

**商业上的想法是为其他所有人建一个云。** 大型实验室有自己的云。Prakash 想托管其余所有的模型。

研究是真实的。它作为领先值多少，可以从 Together 自己的博文中读出：

![图 5. 宣称的领先取决于测量什么。](../../../docs/assets/charts/together-lead.svg)

**图 5. 宣称的领先取决于测量什么。** 来源：Together 的博文，2023 至 2026 年，全部为等级 D。按每用户速度计，领先从 2024 年的约 3 倍缩小到约 1.2 或 1.3 倍。按整台机器的工作量计，Together 仍[宣称](https://www.together.ai/polymorphic-inference)在 NVIDIA 的 Blackwell 芯片上是最好开源引擎的 1.3 至 3 倍，在一款 AMD 芯片上最高 3.7 倍。我们没有找到对此的外部测试。

Together 也报告自己的失败。2026 年，它删除了自己手写的巨型内核。它们只服务于[“一个模型、一种批大小、一位客户”](https://www.together.ai/blog/road-to-together-compiler)。

## 对开源的贡献

FlashAttention 和 Mamba 出自它的科学家，但代码属于大学实验室。它的开放训练文本 RedPajama 自 2024 年以来没有动静。有作者因其据称包含盗版书籍而起诉；案件[仍未了结](https://lawsuits.fru.dev/cases/james-v-together)（等级 E）。2026 年，它的地址对 vLLM 提交了两次，对 SGLang 提交了一次（`data/calc/company_commits.csv`）。

## 独立的性能证据

![图 6. 没有固定的位置：在一个模型上 22 个中排第 6，在另一个上 22 个中排第 19。](../../../docs/assets/charts/together-ranks.svg)

**图 6. 没有固定的位置：在一个模型上 22 个中排第 6，在另一个上 22 个中排第 19。** 来源：[Artificial Analysis](https://artificialanalysis.ai/providers/togetherai)，2026 年 12 月 30 日；名次由我们统计，等级 B。

另外四项外部测试，在全部五家托管商的页面上以同样方式列出（`data/calc/outside_tests.csv`）：

| 测试 | Together | 本库另外四家托管商（有测试时） |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference)，2026 年 9 月：向 GLM-5.3-Flash 的十家卖家提出 600 个简单问题（B；该网站也向供应商出售测试） | 典型答案 0.61 秒，十家中第三，但最慢的 1% 为 12.4 秒，第八；98.5% 正确，1% 失败 | 0.33 至 1.95 秒和 3.2 至 17 秒；95.5% 至 99.5% 正确，最多 4% 失败 |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep)，2025 年 12 月：难题，五个模型上的七项测试（B） | 自家服务：落后最好的卖家 0 至 3.4 分。通过市场平台为 1.4 至 6.8 分 | 0.4 至 6.7 分；Fireworks 通过市场平台还有 11、21 和 72 分，主要是因为答案根本没有返回。没有 Modal。约 4 分以下的差别[意义不大](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md)，2025 年 11 月：以正确格式向工具发出指令，两个 Kimi 模型（C；原样下载的免费引擎 SGLang 和 vLLM：在较旧的模型上 73% 和 76%，在较新的上 96% 和 87%） | 72% 和 85%，通过市场平台 | 72% 至 100%；没有 Modal |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md)，2026 年底，Kimi K3.1 Pro：工具，以及 113 项编程任务（C；厂商自己：97.2% 和 75.5%） | 99.8%，以及 73.5% | 98.0% 至 100%，以及 74.6% 至 76.4%；没有 DeepInfra |

**供智能体使用的房间。** 同时打开 100 个房间时，Together 旗下的 CodeSandbox 用了 10.3 秒，55 家中第 51（[ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti)，2026 年 12 月 25 日；C，因为测试者出售路由器）。Together 的文档称这是它较旧的一套。对新的那套，我们没有找到测试。

月之暗面是 Kimi 模型的厂商。它提前把 Kimi K3 的权重交给 [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/)，[Fireworks](https://fireworks.ai/models/kimi.md)、[Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) 和 [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) 自称是它的伙伴。在它的编程测试中，全部十一个结果相差约在三项任务以内，所以次序说明不了什么。它的两次测试并不相同，所以不能证明 Together 修好了什么。

**集群。** SemiAnalysis 租用并测试 GPU 集群。它在 2025 年 3 月给 Together 评为金级，11 月为银级，2026 年 9 月为[铜级](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)，主要原因是可靠性（等级 B）。它补充说，集群不是 Together 的主要收入来源。

**泄露。** 2026 年 11 月 21 日，Together 披露[存储的提示词被盗](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026)。据它自己说，它为测试保留了 6 月和 7 月的样本，并且有权这样做。一个它没有点名的 AI 编程智能体，把通往这些样本的密钥放进了公开代码。没有说明波及多少客户。新账户如今不存储提示词。

**可靠性。** [状态页](https://status.together.ai/)不发布故障通知，而是给出测量值：2026 年 10 月至 12 月，23 个模型的中间值为 99.96% 的时间可用，最低的为 99.07%（`data/calc/status_pages.csv`）。其他卖家的计数方式不同。

## 客户案例

**Decagon，用于客户服务的语音智能体。** 机器想得太久，人们就会挂断，所以对话的每一轮都必须很快。

![图 7. 两家供应商讲述同一个产品的成功。](../../../docs/assets/svg/together-decagon.svg)

**图 7. 两家供应商讲述同一个产品的成功。** 来源：[Together](https://www.together.ai/customers/decagon)；[Modal 和 Decagon](https://decagon.ai/blog/real-time-voice-ai-on-modal)，2025 年 11 月；[《纽约时报》](https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution)，2026 年 7 月。

**核对算术。** Decagon 的联合创始人对报社说，搬过去的任务只花五分之一到七分之一的钱。即旧账单的 14% 至 20%。Together 说“近 6 倍”，对比的是 GPT-5 mini 等闭源模型，即 17%。两种说法相符。400 毫秒是模型在一轮中所占的部分，不是全部等待时间。缺少美元金额、词元数、芯片，以及在 Together 运行的比例。

**另一个教训。** 两家卖家都把同一个产品算作自己的功劳，而 Decagon 列出了至少[六家托管商](https://thirdpartyindex.com/vendors/decagon)（等级 E）。满意的客户仍不是被拴住的客户。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | Decagon |
| 列在客户的法定供应商名单中 | 在[一份索引](https://thirdpartyindex.com/vendors/together-ai)中有 28 家公司，2026 年 12 月 30 日。11 月离开 Fireworks 的 [Cursor](https://thirdpartyindex.com/vendors/cursor) 称 Together 是其自有模型的托管商。还有 [DuckDuckGo](https://duckduckgo.com/duckai/privacy-terms)、[Datadog](https://www.datadoghq.com/subprocessors/) 和 [Luma AI](https://lumalabs.ai/legal/subprocessors) |
| 自己的说法，已离开 | [Ramp](https://trust.ramp.com/) 在 12 周后停用，没有给出理由 |
| 有数字的联合案例 | [《华盛顿邮报》、Dippy AI、Arcee、Wonderful](https://www.together.ai/customers) |
| 仅由 Together 提及 | Cognition、ElevenLabs、Suno |

## 定价

词元价格大多跟随厂商的价目表。2026 年 12 月 30 日，我们在 Together 和 Fireworks 都找到九个模型。六个价格相同。Together 在两个上更便宜（GLM-5.3 低 10%，以及一个 NVIDIA 模型的输入），在 DeepSeek V4.1 Flash 1214（12 月 14 日版本）上贵 60%，输入为 0.24 美元对 0.15 美元。在 DeepInfra 出售的模型中，它在大多数上比两家都便宜（`data/prices.csv`）。

芯片变贵了。集群中的 H100 从 2025 年 9 月的 2.99 美元涨到 3.99 美元，B200 从 5.50 美元涨到 9.29 美元。托管模型背后的 H100，在 2026 年 10 月 1 日一天之内从 3.99 美元跳到 5.49 美元。

<a id="revenue"></a>

## 收入

| 数字 | 类型 | 时期 | 谁说的 | 等级 |
|---|---|---|---|---|
| 超过 11.5 亿美元 | **年度签约额** | 2026 年 7 月之前的季度 | 公司发布 | D |
| $1.2B | 年化收入 | 同一季度 | 《纽约时报》，没有写明消息来源 | E |
| 每年超过 50 亿美元 | 预测，总额 | 沙特阿拉伯一家合资企业的第一年 | 联合新闻稿 | D |

签约额是已签的订单，不是已赚的钱。其中多少来自词元、多少来自集群，没有披露。[Sacra](https://sacra.com/c/together-ai/) 认为较大的部分在集群，SemiAnalysis 则不这么认为（均为等级 E）。利润率和利润也没有披露。

## 算力

至少七家供应商称 Together 为客户。2026 年最大的几笔交易是：与 [Rumble](https://www.sec.gov/Archives/edgar/data/0001830081/000121390026065051/ea0293603-8k_rumble.htm) 的 2.7 亿美元，与 [IBM](https://newsroom.ibm.com/2026-08-11-IBM-and-Together-AI-Sign-Multi-Year-Agreement-to-Scale-Open-Source-AI-Inference-with-NVIDIA-AI-Infrastructure-on-IBM-Cloud) 的 2.4 亿美元，[印度一份订单](https://www.larsentoubro.com/pressreleases/2026/2026-08-13-larsen-toubro-secures-mega-order-as-part-of-a-strategic-partnership-with-together-ai-to-build-india-s-largest-nvidia-b300-ai-factory)的大部分（总值超过 10 亿美元），以及与 [HUMAIN](https://finance.yahoo.com/technology/ai/articles/together-ai-humain-form-strategic-120000648.html) 在沙特阿拉伯的 250 兆瓦。沙特阿美持有 HUMAIN 49% 的股份，其风险投资部门领投了 Together 最近一轮。

**一份申报文件显示了旧芯片的价格。** 在截至 2026 年 5 月的一年里，ChronoScale 的 H100 芯片只有一位客户，即 Together，并[报告了](https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm)这笔收入。

![图 8. 续约后每小时贵 72%，而这款芯片是 2022 年设计的。](../../../docs/assets/charts/together-rent.svg)

**图 8. 续约后每小时贵 72%，而这款芯片是 2022 年设计的。** 它覆盖一半的芯片，而且供应商必须先改进网络。来源：ChronoScale 申报文件，[8 月](https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm)和 [2026 年 12 月](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/form8-k.htm)，等级 A；每小时价格由我们相除得出。写有 72% 的[新闻稿](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/ex99-1.htm)称买家是“一家 AI 原生客户”；附有该新闻稿的申报文件点名了 Together。

它付出的与它收取的之间的差额不是利润。闲置时间、自有机器的电力、员工和折扣都要从中支出。但价格下面的地板正在升高。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Together |
|---|---|---|
| [Baseten](baseten.md) | 与你一起调优模型的工程师 | 芯片更便宜，自己的研究 |
| [Fireworks AI](fireworks-ai.md) | 更快的顶级等级，AMD 芯片 | 芯片更便宜，整个集群 |
| [DeepInfra](deepinfra.md) | 词元更便宜 | 训练、集群、研究上的帮助 |
| CoreWeave、Nebius | 更可靠的集群 | 可直接使用的模型 |

SemiAnalysis 知道有几位[“极度不满的客户”](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)，并把问题归于加拿大的一处租用机房，那里的中断持续了整个周末。它补充说其他机房可能更好，并且也怪罪 Together 自己，因为其支持出现了“非受迫性失误”。

## 优势检验

![图 9. 许多不错的分数，一个强项。](../../../docs/assets/charts/together-advantage.svg)

**图 9. 许多不错的分数，一个强项。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 从 9 个中第 4 到 22 个中第 19，视模型而定 |
| 流程锁定 | 2 | 一个账户里有很多东西，使用标准接口 |
| 对开源的影响力 | 3 | 它的首席科学家领导 FlashAttention；代码属于一个大学实验室 |
| 获取芯片的能力 | 3 | 七家具名供应商；租金上涨 |
| 客户关系 | 3 | Decagon 为它说话，它的工程师与客户一起调优模型。因有不满的集群客户，少一分 |
| 独有的负载数据 | 2 | ATLAS 从流量中学习；如今存储的更少 |
| 人才 | 4 | 人人都在使用的方法的作者 |
| 中立性 | 3 | 任何开放模型，NVIDIA 的芯片 |
| 融资能力 | 3 | 约 13 亿美元；对手的融资同样多或更多 |

**资金充足的对手能在 12 个月内照搬吗？** 其中很多已经发表。内核是开源的，AI 智能体如今能编写新的，Together 也是如此。人更难照搬。

**结论：暂时的。** Together 的人发明方法并公开发表。这赢得尊重和人才，却维持不住价格。

## 看多与看空

**看多。** 开放模型在大多数工作中取代闭源模型。研究降低词元的成本，集群和词元填满同样的芯片，厂房由别人付钱。

**看空。** 开源引擎越来越近。租金上涨，词元价格下跌。在一次泄露和两次降级之后，客户转向清单上的下一家托管商。

**能一锤定音的事实：** 词元服务扣除租金后的利润率，与旧芯片续约价格的对照。上市申报文件会显示这一点。一位投资者说，公司正[“走向公开市场”](https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution)（等级 E）。

半导体行业最接近的类比是同时经营一家小晶圆厂的研究联盟。它的论文推动整个行业，而它自己的产出必须在价格上竞争。这个类比在速度上不成立：工艺配方要几年才能照搬，内核只要几周。

## 相关页面

- [2.18.3 FlashAttention](../../part-2-techniques/breakthroughs/03-flashattention.md), the paper behind its kernels
- [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md), with its compiler as the case
- [3.8 编译器与图优化](../../part-3-frameworks/layers/3.08-compilers.md), on the giant kernels that it deleted
- [4.3.1 Baseten](baseten.md), [4.3.2 Fireworks AI](fireworks-ai.md), [4.3.4 Modal](modal.md)

## 来源（保留原文）

- [D] Together AI (2026-07-01). Series C release. <https://aramcoventures.com/news/together-ai-raises-800-million-at-8-3-billion-valuation-to-make-frontier-ai-accessible-to-all/>
- [A] ChronoScale 10-K (August 2026) and 8-K (December 2026). <https://www.sec.gov/Archives/edgar/data/1549084/000162828026058018/chrn-20260531.htm>
- [C] Together AI (2026-11-21). Security event. <https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026>
- [B] SemiAnalysis, ClusterMAX 1 to 3 (2025 and 2026). <https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard>
- [C] Together AI (2026-11-10). Together Compiler. <https://arxiv.org/abs/2611.14681>
- [C] Prakash and Zhang on Latent Space (2024-02-08). <https://www.latent.space/p/together>
- [E] The New York Times (2026-07-01), read in The Star. <https://thestar.com.my/tech/tech-news/2026/07/02/as-companies-race-for-cheaper-ai-options-this-startup-pitches-a-solution>
- [B] Together AI price page and documentation, opened 2026-12-30. <https://www.together.ai/pricing>
- [B] Artificial Analysis provider table, opened 2026-12-30. <https://artificialanalysis.ai/leaderboards/providers>
- [C] Moonshot AI, Kimi Vendor Verifier, opened 2026-12-30. <https://github.com/MoonshotAI/Kimi-Vendor-Verifier>
