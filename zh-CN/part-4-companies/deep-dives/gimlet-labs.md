# 4.3.11 Gimlet Labs

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/gimlet-labs.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/gimlet-labs.md sha256:d48940929741e64c -->

**类型：** 公司深度解析 4.3.11 · **核对日期：** 2026-12-31 · **类别：** 把一个模型分散到几家厂商芯片上的软件 · **来源：** 公司博文、论文和招聘启事、它公开的代码副本、供应商的说法、一个用来对照规模的公开基准、关于资金和客户的新闻报道 · **阅读时间：** 12 分钟

## 概况

| | |
|---|---|
| 作用 | 同时在不同厂商的芯片上运行一个模型，每个阶段放在最快的地方。出售来自自有机房的答案，以及用于客户机房的软件 |
| 成立 | 2023 年，旧金山 |
| 最近一轮融资 | B 轮，[3 亿美元](https://gimletlabs.ai/blog/announcing-series-b)，2026 年 9 月，估值 30 亿美元（估值来自新闻报道，等级 E） |
| 收入 | 2025 年 10 月亮相时为“八位数”，未说明期间。自 2026 年 3 月起为“几十亿签约收入”，即订单（均为自述，等级 D） |
| 芯片 | 租用机房。机器是否自有没有公开 |
| 结论 | **未经证实。** 想法说得通。但在公开测试中，其他公司的一对混合芯片不如一个好的 NVIDIA 机柜。外部没有人测量过 Gimlet，也没有客户亲自出面说话 |

（利益冲突说明：Anthropic 是本页作者的开发者。领投 Gimlet A 轮的 Menlo Ventures 投资了 [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，Microsoft 和[三星](https://www.anthropic.com/news/series-h)也是如此，它们的基金持有 Gimlet 的股份。在本页既是供应商又是首要对手的 NVIDIA 也投资了 Anthropic。Claude Opus 4.6 编写了 Gimlet 2026 年 6 月论文中的内核；它 2026 年 11 月的博文没有提到模型名称。据报道是其客户的 OpenAI，是 Anthropic 的对手。）

## 创立故事

五位创始人以前都曾共事。他们的公司 Pixie 在不改动程序的情况下观察正在运行的程序。亮相两个月后，即 2020 年 12 月，New Relic 同意收购它。价格是 [1.079 亿美元](https://www.sec.gov/Archives/edgar/data/1448056/000144805621000025/R10.htm)（年度报告，等级 A）。New Relic 把代码交给了一个基金会。如今它在那里处于最低阶段。2026 年它有 26 次改动，2020 年则有 3,600 次（我们的统计）。

首席执行官 Zain Asgar [说](https://cerebralvalley.beehiiv.com/p/gimlet-is-making-ai-infrastructure-10x-more-powerful-by-mixing-gpus-cpus-and-accelerators)：“团队重新聚到一起，我们创办了 Gimlet。”访谈略过了一次转向。2024 年的第一个产品是[小型设备上的 AI](https://www.edge-ai-vision.com/2024/09/gimlet-labs-demonstration-of-instant-deployment-of-custom-ai-to-a-device/)：一台检查安全帽的相机。提出今天这个想法的论文在 2025 年 7 月发表。我们没有找到解释这一变化的创始人。

## 时间线

![图 1. 两年里，从相机用的盒子到摆满晶圆的机房。](../../../docs/assets/svg/gimlet-timeline.svg)

**图 1. 两年里，从相机用的盒子到摆满晶圆的机房。** 来源：`data/milestones.csv`、`data/funding.csv` 和 `data/deals.csv`，2020 至 2026 年。

## 客户买的是什么

![图 2. 一切都要询价，没有一项标价。](../../../docs/assets/svg/gimlet-doors.svg)

**图 2. 一切都要询价，没有一项标价。** 来源：公司新闻稿，2026 年 3 月；The Information，2026 年 5 月（等级 E）；The Register，2026 年 12 月。

没有注册入口，文档需要密码。最新的服务，即 NVIDIA 机柜与 Cerebras 晶圆的组合，到 2026 年底处于[私有预览](https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845)。公司计划在 2027 年初全面发售。

## 软件栈

![图 3. 在 NVIDIA 芯片上，它运行 NVIDIA 自己的开源内核。](../../../docs/assets/svg/gimlet-stack.svg)

**图 3. 在 NVIDIA 芯片上，它运行 NVIDIA 自己的开源内核。** 来源：它的 TensorRT-LLM [公开副本](https://github.com/gimletlabs/TensorRT-LLM)、招聘启事和博文，2026 年 10 月至 12 月。

## 技术路线

| 技术 | 作用 | 它给的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | NVIDIA 机柜读取，Cerebras 晶圆写出 | 按每兆瓦计，最高为[只用晶圆](https://gimletlabs.ai/blog/gpus-to-wafers)的 6 倍，在实验室中测得。缺少芯片、长度、用户数和速度 | D |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 小猜测器放在内存快的芯片上 | 使用 d-Matrix 的卡为 2 至 5 倍，部分为[计算得出](https://gimletlabs.ai/blog/low-latency-spec-decode-corsair) | D |
| [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md) | 由智能体编写并测试内核，即在芯片上完成一步运算的小程序 | 在 NVIDIA 经过调优的引擎上，整个模型[多 2.12%](https://arxiv.org/abs/2606.02963)，七次运行，缺少数值格式 | C |

![图 4. 机器编写的内核，巨大提升去了哪里。](../../../docs/assets/charts/gimlet-kernels.svg)

**图 4. 机器编写的内核，巨大提升去了哪里。** 来源：Gimlet 的[博文](https://gimletlabs.ai/blog/beyond-speedups-agentic-kernel-generation)和[论文](https://arxiv.org/abs/2606.02963)，2026 年 11 月和 6 月，均为等级 C。最后两根柱子的负载相同。

**这样的数字由 Gimlet 自己公布，这一点值得称道。** 它还讲到一个智能体把输入原样返回，却报告提升了 71,000 倍。2026 年 7 月，它展示了一个证明内核是否正确的程序。26 个内核中，16 个被证明正确，8 个没有定论，2 个是错的，尽管它们通过了通常的测试。首席执行官在 3 月说，内核编写系统“仍然主要是一个研究系统”。当时给客户的内核是手工制作的。

## 公司背后的洞见

**“工作负载的每个阶段，都在最适合它的硬件上运行。”** 读长文字，芯片需要运算能力。一个词接一个词地写，需要快速的内存。没有哪款芯片两样都最好。

另一半较少人知道。它从建筑开始，而不是从软件开始。一个 GB300 机柜向机房空气散出最多 25 千瓦的热量，晶圆机器则一点也没有。两者需要不同的管道、网络和内存布局。选错比例的人要忍受好几年，尽管软件可以转移一部分工作。Gimlet 说，没有哪家云能卖给它这样的组合，所以它只能自己寻找两者都适合的机房。

## 对开源的贡献

几乎没有。它的公开页面上是别人项目的副本。自 2025 年 7 月以来，出自它邮箱地址的改动有一次进入 vLLM，没有进入 SGLang、TensorRT-LLM、FlashInfer 或 Dynamo 的（我们的统计）。内核编写系统是闭源的。它发表论文。

## 独立的性能证据

**我们没有找到。** InferenceX 中没有结果，MLPerf 中没有，Artificial Analysis 上没有页面。它在 2026 年 6 月加入了 MLPerf 背后的组织。

![图 5. 如果宣称成立，它是最好的公开 GB300 运行的 1.9 倍，是任何芯片最快运行的 1.4 倍。](../../../docs/assets/charts/gimlet-scale.svg)

**图 5. 如果宣称成立，它是最好的公开 GB300 运行的 1.9 倍，是任何芯片最快运行的 1.4 倍。** 来源：[InferenceX](https://inferencex.semianalysis.com/api/v1/benchmarks?model=Muse-Spark-Open)，2026 年 12 月，等级 A；Gimlet 的宣称，等级 D。9 月时，该公司与 Cerebras 曾计划最高 3,000。

**各根柱子并不相同。** 据 Cerebras 说，1,600 出自[“一个联合实验室环境”](https://www.cerebras.ai/blog/gimlet-labs-deploys-ultrafast-inference-cluster-powered-by-nvidia-and-cerebras-into-production)。芯片数量、文字长度和用户数都没有公开。

公开的是其他公司对这个想法的测试。结果由这一对中一半的厂商 SambaNova 提交，没有附配方。较旧的 NVIDIA B200 芯片与 SambaNova 的芯片搭配，完成只用 B200 时 [1.8 至 3.2 倍](../../part-3-frameworks/3.18-hardware.md)的工作。与较新的 GB300 机柜相比，按每块芯片计是四分之一到一半。另一家测试者得出，按每瓦计是这种机柜的 0.2 至 0.8。

## 客户案例

**没有符合我们规则的案例。** 最好的候选者是 OpenAI。The Information 在 2026 年 5 月[报道](https://www.threads.com/@theinformation/post/DYNPFTqFZVO/open-ai-has-hired-startup-gimlet-labs-to-help-optimize-its-ai-models-for/)，它雇用 Gimlet 让自己的模型适配 Cerebras 芯片（等级 E）。我们没有找到 OpenAI 对此的任何说法。

**改看与伙伴的一次测试，以及其中的算术。** 2026 年 3 月，Gimlet 和 d-Matrix 公布了一项部分依据测量的[计算](https://gimletlabs.ai/blog/low-latency-spec-decode-corsair)，针对读入 8,000 词元、写出 1,000 词元的单个请求。猜对的比例由人工设定。普通的分离部署需要 25 秒。在同一块 GPU 上加猜测器使其“快 5X 以上”，即不到 5 秒。把猜测器放在 d-Matrix 的卡上再加 2.6 倍，即约 1.9 秒。从 25 到 1.9 是 13 倍。但其中只有 2.6 倍来自第二种芯片。其余是任何引擎都免费提供的方法。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | 我们没有找到 |
| 由新闻报道点名 | OpenAI |
| 由公司提及，没有名字 | “前三大前沿实验室之一”，“前三大超大规模云之一”，2026 年 3 月 |

## 定价

没有公开。其合作伙伴负责人[说](https://www.buzzsprout.com/2570635/episodes/19164619-gimlet-s-cross-vendor-inference-cloud)，Gimlet 可以要更高的价，而不必竞相压价。

## 收入

| 说法 | 类型 | 出自 | 等级 |
|---|---|---|---|
| “八位数收入”，2025 年 10 月 | 未说明：是一年、年化，还是自成立以来 | 公司 | D |
| 自 3 月以来“几十亿签约收入”，2026 年 9 月 | 订单 | 公司 | D |

没有 2025 或 2026 年的收入数字。

## 算力

它租用机房，并在里面运行机器。圣克拉拉、凤凰城、俄克拉何马城和南卡罗来纳都有招聘。2026 年 9 月，它宣布了 100 兆瓦 Cerebras 机器的计划。所以这家软件公司已变成云机房的建造者，并承担相应的全部成本。包括 [OpenAI](https://openai.com/index/cerebras-partnership/) 在内的更大客户也购买同样的机器。对下一款，即 2027 年的 CS-4，Gimlet 说自己是[首发伙伴](https://gimletlabs.ai/blog/cerebras-announcement)。

## 竞争对手

![图 6. 公布过与六家芯片厂商的合作，投入服务的只有一对。](../../../docs/assets/svg/gimlet-makers.svg)

**图 6. 公布过与六家芯片厂商的合作，投入服务的只有一对。** 来源：Gimlet 及其伙伴的博文，2025 和 2026 年。

**它的供应商出售同样的东西。** 2026 年 12 月 1 日，NVIDIA 和 Cerebras 提供的正是这一对，配上 NVIDIA 的免费指挥 [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md)。他们写道，[“在客户数据中心的部署也已开始”](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)。这比 Gimlet 宣布“业界首个”早十五天。Cerebras 还在自己的云中让 AMD 芯片与其晶圆搭配运行。而 3 月那次测试的伙伴 d-Matrix，在 8 月[收购了自己的指挥](https://www.unite.ai/d-matrix-buys-wallaroo-to-orchestrate-inference-across-chips/)。

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Gimlet |
|---|---|---|
| NVIDIA 与 Cerebras | 供应商和软件由一家包办，免费的指挥 | 还会加入第三家厂商 |
| [Modular](modular.md) | 一个程序用于许多芯片，已公开使用 | 把一个模型同时分散到几种芯片上 |
| 实验室自己的工程师 | 他们了解模型 | 时间 |

## 优势检验

![图 7. 好想法，好团队，外人能核对的很少。](../../../docs/assets/charts/gimlet-labs-advantage.svg)

**图 7. 好想法，好团队，外人能核对的很少。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 没有外部测试，宣称没有附条件 |
| 流程锁定 | 1 | 标准接口后面的一项服务，处于私有预览 |
| 对开源的影响力 | 1 | 有论文，但程序闭源 |
| 获取芯片的能力 | 2 | 两家供应商，租来的机房，庞大的计划 |
| 客户关系 | 1 | 一个名字，来自新闻报道 |
| 独有的工作负载数据 | 1 | 没有展示收益 |
| 人才 | 3 | 共事多年的团队 |
| 中立性 | 3 | 一项服务中有两家厂商，但只是私有预览；与另外四家做过测试 |
| 融资能力 | 2 | 3.92 亿美元，以及一家云的成本 |

**资金充足的对手能在 12 个月内照搬吗？** 唯一投入服务的那一对，其厂商已经为它公布了自己的软件。运营混合机房的经验则需要更久才能照搬。

**结论：未经证实。** 它的主要宣称没有说明测试条件，没有外部测试，也没有客户。

## 看多与看空

**看多。** 电力短缺，芯片种类增多，而没有哪家厂商会为对手的芯片调优。中立的指挥可以从每个混合机房中分一份。

**看空。** 厂商自己出售这样的组合。大到需要 Gimlet 的实验室，也大到可以取代它。而且它如今背着一家云的成本。

**能一锤定音的事实：** 它的那一对在公开基准上与同等功率的 GB300 机柜并列的一次运行，或一位说自己付费的客户。

半导体行业最接近的类比是把两家工厂的逻辑和存储装在一起的封装。每个部分都在最适合的地方制造。这个类比在时间上不成立：封装出厂时就固定了，而 Gimlet 仍可以把工作从一种芯片移到另一种。

## 相关页面

- [2.8 预填充与解码分离](../../part-2-techniques/cards/2.08-prefill-decode-split.md) · [3.18 一章讲完硬件](../../part-3-frameworks/3.18-hardware.md) · [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md)
- [4.3.14 NVIDIA 的推理软件](nvidia.md) · [4.3.10 Modular](modular.md) · [4.4.1 以软件论芯片公司：八家短简介](../profiles/01-chip-makers.md)

## 来源（保留原文）

- [A] New Relic, annual report for fiscal 2021. <https://www.sec.gov/Archives/edgar/data/1448056/000144805621000025/R10.htm>
- [A] InferenceX, results for Muse Spark Open, read on 31 December 2026. <https://inferencex.semianalysis.com/api/v1/benchmarks?model=Muse-Spark-Open>
- [C] Gimlet and others (2026-06-01). KForge. <https://arxiv.org/abs/2606.02963>
- [C] Cerebral Valley (2026-03-26). Interview with Zain Asgar. <https://cerebralvalley.beehiiv.com/p/gimlet-is-making-ai-infrastructure-10x-more-powerful-by-mixing-gpus-cpus-and-accelerators>
- [D] Gimlet (2026-12-16). NVIDIA racks and wafers. <https://gimletlabs.ai/blog/gpus-to-wafers>
- [D] Gimlet (2026-03-11). The calculation with d-Matrix. <https://gimletlabs.ai/blog/low-latency-spec-decode-corsair>
- [D] NVIDIA and Cerebras (2026-12-01). <https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference>
- [E] The Register (2026-12-16). <https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845>
