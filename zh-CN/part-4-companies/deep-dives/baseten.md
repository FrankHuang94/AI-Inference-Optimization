# 4.3.1 Baseten

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/baseten.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/baseten.md sha256:eb2a64cab2f81b14 -->

**类型：** 公司深度解析 4.3.1 · **核对日期：** 2026-12-31 · **类别：** 推理云 · **来源：** 公司博文、SEC 申报文件、供应商的申报文件、五项外部测试 · **阅读时间：** 15 分钟

## 概况

| | |
|---|---|
| 作用 | 为其他公司运行开放模型和定制 AI 模型，按词元或 GPU 分钟收费 |
| 成立 | 2019 年，旧金山 |
| 最近一轮融资 | G 轮，2026 年 12 月 3 日宣布：30 亿美元，分两部分，估值 260 亿和 300 亿美元（[公司新闻稿](https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/)，等级 D） |
| 收入 | 我们没有找到公司给出的美元数字。见[收入](#revenue) |
| 芯片 | 租用 |
| 结论 | **暂时的优势。** 执行力强，客户关系牢；资金充足的对手照搬不了的东西很少 |

（利益冲突说明：Anthropic 是本页作者的开发者。共同领投 Baseten 最近两轮融资的 Altimeter，也共同领投了 Anthropic 的 [H 轮](https://www.anthropic.com/news/series-h)。Sands Capital、D. E. Shaw Ventures 和 NVIDIA [对两家都有投资](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，[General Atlantic 和 WCM](https://www.anthropic.com/news/anthropic-raises-series-f-at-usd183b-post-money-valuation)、[Sound Ventures、Google](https://www.anthropic.com/news/anthropic-series-c)（通过其姊妹公司 CapitalG 投资 Baseten）以及 Spark Capital 也是如此，后者的一位合伙人在 2023 年加入 Anthropic 董事会。Baseten 的开放模型与 Anthropic 的 Claude 竞争。）

Baseten 从许多云租用 GPU，调优开源引擎，并把成果连同提供帮助的工程师一起出售。

## 创立故事

Tuhin Srivastava、Philip Howes 和 Amir Haghighat 于 2012 年[在网上商店 Gumroad 相识](https://greylock.com/portfolio-news/baseten-self-serve-apps-for-ml/)。他们制作了识别欺诈的模型，却难以让它们在生产环境中运行。Srivastava 和 Howes 创办了 Shape，2018 年[被 Reflektive 收购](https://www.prnewswire.com/news-releases/reflektive-acquires-shape-leveraging-people-analytics-innovation-for-real-time-performance-management-and-growth-300669954.html)。前 Uber 工程师 Pankaj Gupta 是第四位创始人。

2021 年的第一个产品，是用拖放编辑器搭建机器学习应用的工具。Haghighat 说过，有三年时间[“公司没有走上正轨”](https://www.baseten.co/blog/building-the-future-of-ai-infrastructure-amir-haghighat/)。变化出现在 2022 年前后。客户开始把 AI 模型放到用户面前，在那里，答案慢就会丢掉销售。Baseten 放弃了应用搭建工具，保留了运行模型的那部分。

## 时间线

![图 1. 五年沉寂，随后不到两年融资五轮。](../../../docs/assets/svg/baseten-timeline.svg)

**图 1. 五年沉寂，随后不到两年融资五轮。** 来源：公司博文和新闻稿，2019 年至 2026 年 12 月，见 `data/milestones.csv`。

![图 2. 对外宣布的估值在十五个月里涨到约 14 倍。](../../../docs/assets/charts/baseten-valuation.svg)

**图 2. 对外宣布的估值在十五个月里涨到约 14 倍。** 来源：`data/funding.csv`；早期估值来自新闻报道，2024 至 2026 年。

**最近两轮要仔细看。** 每一轮都同时以两个价格出售。对 G 轮，Baseten 自己的博客只给出较高的那个数字。金额如何分配，估值是否包含新资金，都没有披露。而且宣布不等于到账。一份[申报文件](https://www.sec.gov/Archives/edgar/data/1865393/000186539326000004/primary_doc.xml)显示，到 2026 年 6 月 29 日，15 亿美元的 F 轮已售出 10.96 亿美元。我们没有找到更晚的信息。

## 客户买的是什么

![图 3. 三种用法，控制权从小到大。](../../../docs/assets/svg/baseten-doors.svg)

**图 3. 三种用法，控制权从小到大。** 来源：Baseten 价格页和文档，2026 年 12 月 29 日。

围绕这个核心，Baseten 增加了模型训练（Loops）、供 AI 智能体运行代码的封闭房间（Sandboxes）和一款路由软件。[Grid](https://www.baseten.co/products/grid/) 是管理企业编程智能体的控制层，目前仍需排队等候。它收购了 Parsed 和 Blaxel，并雇用了 Inferless 背后的团队。

## 软件栈

![图 4. Baseten 拥有中间层；引擎与对手共用，芯片归别人所有。](../../../docs/assets/svg/baseten-stack.svg)

**图 4. Baseten 拥有中间层；引擎与对手共用，芯片归别人所有。** 来源：Baseten 的博文和文档，2024 至 2026 年；供应商申报文件，2026 年 8 月和 10 月。

Baseten 说它使用[“TensorRT-LLM、SGLang 和 vLLM 等开源框架”](https://www.baseten.co/blog/nvidia-dynamo-day-baseten-inference-stack/)，为每种工作负载选一个，然后加固它。

## 技术路线

| 技术 | 自称做什么 | 它自己的宣称 | 等级 |
|---|---|---|---|
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 用线上流量持续训练*猜测器*，即为大模型写草稿的小模型 | 接受率中位数提高 20%（[2026 年 6 月](https://www.baseten.co/blog/live-draft-model-training-for-speculative-decoding/)） | D |
| [2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 把请求送到已存有其开头的机器 | 在一个编程模型上，第一个词早到 50%（[2025 年 10 月](https://www.baseten.co/blog/how-baseten-achieved-2x-faster-inference-with-nvidia-dynamo/)） | D |
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | 读取和写出使用不同的机器 | GLM-5.2 上每秒词元数翻倍（[2026 年 6 月](https://www.baseten.co/blog/how-we-built-the-worlds-fastest-api-for-glm-52/)） | D |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 自制的 4 位格式 | 在同一篇 GLM-5.2 博文中，列为几项改动之一 | D |
| [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md) | 由智能体编写用于生产环境的 GPU 代码 | 图片每一步的时间，在 Qwen-Image 上减少 42.3%，在 FLUX.2 上减少 15.2%；在 MiniMax M3 上每秒词元数提高 5.5%（[2026 年 8 月](https://www.baseten.co/blog/agentic-kernels-in-production/)） | D |

其中大多数缺少测试条件。Baseten 也公布局限：它的[技术栈指南](https://www.baseten.co/resources/guide/the-baseten-inference-stack/)说，服务器繁忙时会关闭推测。另一篇博文说，[EAGLE 猜测器](https://www.baseten.co/blog/how-to-train-custom-eagle-3-heads-for-speculative-decoding)在生产环境中通常使延迟降到 1.5 至 2.5 分之一，而论文报告的是 4 至 6 分之一。

## 公司背后的洞见

**把所有云当作一个池子。** 2024 年 GPU 稀缺，单一供应商都不够用。Baseten 编写了软件，把客户的模型分布到[超过 20 家云](https://www.baseten.co/blog/how-we-secure-100-clusters-across-20-clouds/)，并在容量不足时搬动它。这让 Baseten 不必拥有数据中心就能成长。

许多客户想要的是工程师，而不只是软件，Baseten 会派出自己的人。

## 对开源的贡献

| 项目 | 记录显示了什么，2026 年 12 月 |
|---|---|
| Truss | Baseten 自己的打包工具，MIT 许可证，2022 年 7 月首次发布 |
| NVIDIA Dynamo | 自 2025 年 8 月以来约 50 次提交：44 次出自它的一位工程师使用的私人邮箱地址，8 次出自 Baseten 的邮箱地址 |
| SGLang | 2026 年有五次提交出自 Baseten 的邮箱地址，大多是针对新模型的修复 |
| TensorRT-LLM | 没有出自 Baseten 邮箱地址的提交。2026 年 3 月，NVIDIA 采用了[它的代码](https://github.com/basetenlabs/sa_spec)用于一种猜测方法，并注明了来源 |
| vLLM | 2026 年没有出自 Baseten 邮箱地址的提交 |

两个主要开源引擎，Baseten 一个也不领导。领导它们的是 Inferact 和 RadixArk。

**它脚下的风险。** NVIDIA 已删除 TensorRT-LLM 的编译路径。2026 年 12 月，Baseten 的[文档](https://docs.baseten.co/engines)仍在提供它。我们的解读（[第 3.3 页](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)）：它必须自己维持一个旧版本，或者把那些客户搬走。

## 独立的性能证据

![图 5. 快速档靠近前列，大多数标准档居中或落后。](../../../docs/assets/charts/baseten-ranks.svg)

**图 5. 快速档靠近前列，大多数标准档居中或落后。** 来源：[Artificial Analysis](https://artificialanalysis.ai/providers/baseten)，2026 年 12 月 30 日；名次由我们统计，等级 B。

该网站测量每个在售版本完成一组任务需要多久。凡是至少有八个在售版本被测过的开放模型，图中都列出，与对手各页相同。在 GLM-5.4 上，Baseten 的速度在 21 个中排第 16，但按每项任务计第四便宜。这些是公共接口。Baseten 有很大一部分业务是私有部署，外部没有人能测量。

另外四项外部测试，对全部五家托管商以同样方式列出：

| 测试 | Baseten | 本库另外四家托管商（有测试时） |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference)，2026 年 9 月：向 GLM-5.3-Flash 的十家卖家提出 600 个简单问题（B；该网站也向供应商出售测试） | 典型答案 0.33 秒，最慢的 1% 为 3.2 秒，两项都是**十家中第一**；95.8% 正确，没有失败 | 0.57 至 1.95 秒和 3.3 至 17 秒；95.5% 至 99.5% 正确，最多 4% 失败 |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep)，2025 年 12 月：难题，一个模型（B） | 落后最好的卖家 4.7 分，十二家中第九，通过市场平台测试 | 在这个模型上为 0.1 至 2.4 分；没有 Modal。约 4 分以下的差别[意义不大](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md)，2025 年 11 月：以正确格式向工具发出指令，两个 Kimi 模型（C；原样下载的免费引擎 SGLang 和 vLLM：在较旧的模型上 73% 和 76%，在较新的上 96% 和 87%） | 在较旧的模型上 **72%**；不在较新模型的表中 | 72% 至 100%；没有 Modal |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md)，2026 年底，Kimi K3.1 Pro：工具，以及 113 项编程任务（C；厂商自己：97.2% 和 75.5%） | 98.0%，以及 74.6% | 98.6% 至 100%，以及 73.5% 至 76.4%；没有 DeepInfra |

**供智能体使用的房间。** 同时打开 100 个房间时，Baseten 的 Blaxel 用了 0.32 秒，55 家中第 9（[ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti)，2026 年 12 月 25 日；C，因为测试者自己出售把请求分派给各家的路由软件）。

月之暗面是 Kimi 模型的厂商。它提前把 Kimi K3 的权重交给 [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/)，[Fireworks](https://fireworks.ai/models/kimi.md)、[Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) 和 [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) 自称是它的伙伴。

## 客户案例

**代码编辑器 Zed，2025 年 2 月。** Zed 即将推出一项功能，在程序员转到别处之前预测其下一处编辑。它[公布的目标](https://zed.dev/blog/edit-prediction)是典型请求 200 毫秒，最慢的十分之一 500 毫秒。起初它“远超我们的延迟预算”。

Zed 随后选择了 Baseten。[列出的改动](https://www.baseten.co/resources/customers/zed-industries-serves-2x-faster-code-completions-with-baseten/)有：换用另一个引擎（以 TensorRT-LLM 取代 vLLM）、KV 缓存、调优过的推测解码，以及更多地区的机器。

![图 6. Zed 确认目标已达到；倍数则出自 Baseten。](../../../docs/assets/charts/baseten-zed.svg)

**图 6. Zed 确认目标已达到；倍数则出自 Baseten。** 来源：Zed，2025 年 2 月 13 日；Baseten，2025 年 7 月 25 日，等级 D。

**核对算术。** 3.6 倍的吞吐量意味着，如果负载稳定，同样的流量需要 1 ÷ 3.6 = 28% 的 GPU。毫秒数、GPU 类型和价格都没有公布。Baseten 说，切换用了不到一天。这种容易也让客户能够离开。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [Zed](https://zed.dev/blog/edit-prediction)、[Harvey](https://www.harvey.ai/blog/post-training-open-legal-agents-with-baseten-research) |
| 在 Baseten 或新闻材料中具名引用 | [Abridge](https://markets.financialcontent.com/stocks/article/bizwire-2026-1-23-baseten-raises-300m-at-a-5b-valuation-to-power-a-multi-model-future)、[Canva](https://www.unite.ai/?p=547727) |
| 带数字的联合案例研究 | [Notion](https://www.baseten.co/resources/customers/how-notion-acheived-2-3x-lower-latency-with-ai-meeting-notes/)、[OpenEvidence](https://www.baseten.co/resources/customers/openevidence-delivers-instant-medical-information-with-baseten/)、[Speechify](https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/)、[Writer](https://www.baseten.co/resources/customers/writer/)、[Superhuman](https://www.baseten.co/resources/customers/superhuman/) 等 |
| 列在客户法律文件所附的供应商名单中 | 在[一份索引](https://thirdpartyindex.com/vendors/baseten)中有 94 家公司，多于这里的其他托管商，其中有 HubSpot、Datadog、Zendesk、Vercel 和 Cursor |
| 仅由 Baseten 提及 | [Cognition 和 Coinbase](https://www.baseten.co/blog/announcing-our-series-g/)、[Clay](https://www.baseten.co/blog/announcing-baseten-s-300m-series-e/) |

Harvey [也与 Fireworks 合作](https://harvey.ai/blog/post-training-update-harvey-tenet)。许多客户使用两家托管商，这限制了任何一家的要价。

## 定价

![图 7. Baseten 的 B300 标价是每小时 15.00 美元；如果每小时都计费，一份三年订单约合 4.52 美元。](../../../docs/assets/charts/baseten-gpu-prices.svg)

**图 7. Baseten 的 B300 标价是每小时 15.00 美元；如果每小时都计费，一份三年订单约合 4.52 美元。** 来源：各供应商的价格页，2026 年 12 月 29 日和 30 日；WhiteFiber 申报文件，2026 年 8 月；`data/gpu_prices.csv`。

两个价格买的是不同的东西：一个是 1,392 块芯片的三年订单，一个是按分钟计、带软件和支持。没有合同时，28 家卖家的 B300 每小时 5.62 至 18.80 美元，中间值 9.25 美元（[第 4.3.6 页](deepinfra.md)）。这些差价都不是利润率。

Modal 对处理器和内存另外计费。同样一台带 H100 的整机，它要价 5.61 美元，Baseten 要价 6.50 美元，差距是 14%，而不是 34%。

Baseten 和 Fireworks 都出售的十一个模型中，十个价格相同，一个在 Baseten 更贵。每百万词元，先输入后输出：

| 模型 | Baseten | Fireworks |
|---|---|---|
| Kimi K3.1 Pro | $2.00 / $10.00 | $2.00 / $10.00 |
| DeepSeek V4.1 Flash 1214 | $0.25 / $1.00 | $0.15 / $0.60 |
| GLM-5.3 | $1.40 / $4.40 | $1.40 / $4.40 |

对以前见过的文字，取决于模型：GLM-5.3 在 Baseten 是 0.14 美元，在 Fireworks 是 0.26 美元；DeepSeek V4.1 Flash 1214 是 0.005 和 0.003 美元。Baseten 快速档的价格是标准价的 1.5 至 2 倍。

<a id="revenue"></a>

## 收入

我们没有找到 Baseten 公布的**以美元计的收入数字**。

| 数字 | 类型 | 时期 | 谁说的 | 等级 |
|---|---|---|---|---|
| 约 2 亿美元，然后约 6 亿美元 | 年化收入：最近一个月 × 12 | 2026 年第一季度初和末 | 一位未具名的消息人士，The Information，[由 PYMNTS 转述](https://www.pymnts.com/news/investment-tracker/2026/inference-firm-baseten-eyes-funding-round-at-11-billion-valuation/) | E |
| 约为上一年的 20 倍 | 增长倍数；没有美元金额 | 截至 2026 年 6 月的一年 | [公司博文](https://www.baseten.co/blog/announcing-our-series-f/) | D |
| 自 6 月以来增至三倍 | 年化收入；没有给出基数 | 2026 年 6 月至 12 月 | 公司发布 | D |
| 客户支出超过一年前的 400% | 净收入留存率 | 截至 2026 年 12 月的一年 | 公司发布 | D |

有些网站把这些数字相乘，得出 12 月的数字。我们不这样做，因为 6 月的数字没有披露。利润率和利润也没有公开。

## 算力

Baseten 是租用的。它自己的指南说，GPU 必须向云成批、长期预留。两家供应商的申报文件显示了近期承诺的规模：

- **WhiteFiber：** 1,392 块 NVIDIA B300 GPU，为期 36 个月，约 1.652 亿美元（[10-Q，2026 年 8 月](https://www.sec.gov/Archives/edgar/data/2042022/000121390026088026/ea0300877-10q_whitefiber.htm)，等级 A）。约合每 GPU 小时 4.52 美元。
- **ChronoScale：** 约 4 兆瓦，为期三年，以融资到位为前提（[10-Q，2026 年 10 月](https://www.sec.gov/Archives/edgar/data/1549084/000162828026065876/chrn-20260831.htm)，等级 A）。

长期订单保证供应，但需求放缓时会成为负担。据说 Baseten 在考虑拥有自己的 GPU（[一家转述 Bloomberg 的网站](https://finance.biggo.com/news/ae91b721-71e7-4269-93dd-43a9b0b59741)，等级 E）。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Baseten |
|---|---|---|
| [Fireworks AI](fireworks-ai.md) | 自己的引擎；披露的收入更高 | 对定制部署有更多控制权 |
| [Together AI](together-ai.md) | GPU 标价更低；发表自己的研究 | 亲自动手的工程师 |
| [Modal](modal.md) | 任何代码，不只是模型；无需合同 | 整机一个价格；可以在客户自己的云中运行 |
| 大型云 | 已有的合同和数据 | 速度，以及使用多家云的自由。自 2026 年 11 月起，Microsoft [出售由 Baseten 提供服务的模型](https://www.baseten.co/blog/baseten-is-now-available-on-microsoft-foundry/) |
| 用 vLLM 自己动手 | 没有加价 | 技能、时间 |

**客户为什么离开。** 我们没有找到具名的客户说自己离开了。[Runpod](https://docs.runpod.io/migrate/baseten.md) 和 [fal](https://fal.ai/docs/documentation/development/migrate-from-baseten.md) 刊有从 Baseten 搬走的指南。

**可靠性。** Baseten 宣传 [99.99% 的可用率](https://www.baseten.co/blog/how-we-built-multi-cloud-capacity-management/)。它的[状态页](https://status.baseten.co/history)列出 2026 年 7 月至 12 月 21 日的 64 起事件，其中 15 起为重大或严重。11 月 11 日的一起让所有共享模型接口中断 21 分钟。对手按别的规则计数。

**安全。** 2026 年 7 月，安全公司 Strix（一个潜在客户）在一个公开的程序文件中[发现了一把 2023 年的密钥](https://www.strix.ai/blog/baseten-harbor-github-pat-takeover)。它对 Baseten 的主代码和个别客户的私有代码拥有全部权限。漏洞在一天之内关闭。关于是否有别人用过这把密钥，我们没有找到公开说法（等级 C）。

## 优势检验

![图 8. 最明显的强项是客户关系，而不是软件中独有的东西。](../../../docs/assets/charts/baseten-advantage.svg)

**图 8. 最明显的强项是客户关系，而不是软件中独有的东西。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 快速档靠近前列，在一项测试中十家排第一；标准档常常落后 |
| 流程锁定 | 2 | 产品面广，但接口标准、打包开放 |
| 对开源的影响力 | 2 | 有贡献；不领导任何主要引擎 |
| 获取芯片的能力 | 3 | 供应商多、订单长，全部是租的 |
| 客户关系 | 4 | Zed 和 Harvey 亲自出面说话，它的工程师与他们一起开发 |
| 独有的工作负载数据 | 2 | 从线上流量中学习，但默认不保留客户数据 |
| 人才 | 3 | 团队强，但人才市场小，人员流动 |
| 中立性 | 3 | 任何开放模型，许多家云；有记录的生产环境全是 NVIDIA |
| 融资能力 | 3 | 自 2025 年以来宣布的融资超过 50 亿美元，但对手也有大额融资：Fireworks 在 2026 年 7 月[完成 15 亿美元](https://www.orrick.com/News/2026/07/Fireworks-AI-Closes-Over-1-5-Billion-in-Series-D-Funding) |

**资金充足的对手能在 12 个月内照搬吗？** 大部分软件可以。引擎是开源的，AI 系统已经在编写内核，包括 Baseten 的。多云供应网络和客户关系则需要更久。

**结论：暂时的。** 任何速度上的领先，都要在每个新模型上重新赢得。客户关系更有价值，但客户可以、也确实在使用两家供应商。

## 看多与看空

**看多。** 企业用更便宜的开放模型取代昂贵的闭源模型。它们想要帮助，并希望训练、服务和智能体由一家供应商提供。Baseten 成为默认之选，它的线上流量让其猜测器和路由胜过任何人。

**看空。** 开源引擎和由 AI 编写的内核抹平速度差别。客户把流量分给几家供应商，把价格压低。Baseten 剩下的是长期的 GPU 合同和下跌的价格。

**能一锤定音的事实：** 扣除 GPU 成本后的毛利率，以及增长中有多少来自少数大客户。两者都没有公开。上市申报文件会把两者都显示出来。

半导体行业最接近的类比是景气时的外包封装测试公司：手艺真实、产线满载，但设计归客户所有，稀缺的投入归供应商所有。这个类比不成立之处在于，在这里对双方来说换供应商都很快。

## 相关页面

- [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md)
- [3.1 vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) 与 [3.3 NVIDIA TensorRT-LLM](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)，它所依靠的引擎
- [4.3.2 Fireworks AI](fireworks-ai.md), [4.3.3 Together AI](together-ai.md), [4.3.4 Modal](modal.md), [4.3.6 DeepInfra](deepinfra.md)
- [4.5.1 Baseten、Fireworks 与 Together](../comparisons/01-baseten-fireworks-together.md)
- [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../../part-2-techniques/case-studies/02-deepseek-inference-system.md)，看满载时的单位成本

## 来源（保留原文）

- [D] Baseten (2026-12-03). Series G release, reposted by General Atlantic. <https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/>
- [A] SEC Form D filings, Baseten Labs, Inc. (2021, 2026). <https://www.sec.gov/Archives/edgar/data/1865393/000186539326000004/primary_doc.xml>
- [A] WhiteFiber 10-Q (2026-08-12). <https://www.sec.gov/Archives/edgar/data/2042022/000121390026088026/ea0300877-10q_whitefiber.htm>
- [A] ChronoScale 10-Q (2026-10-14). <https://www.sec.gov/Archives/edgar/data/1549084/000162828026065876/chrn-20260831.htm>
- [A] Baseten pricing page, opened 2026-12-29. <https://www.baseten.co/pricing>
- [B] Artificial Analysis provider benchmarks, opened 2026-12-30. <https://artificialanalysis.ai/providers/baseten>
- [C] Zed (2025-02-13). Edit prediction. <https://zed.dev/blog/edit-prediction>
- [C] Baseten engineering posts and founder interview, 2024 to 2026. <https://www.baseten.co/blog>
- [E] PYMNTS (2026-05-27), relaying The Information. <https://www.pymnts.com/news/investment-tracker/2026/inference-firm-baseten-eyes-funding-round-at-11-billion-valuation/>
