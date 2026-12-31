# 4.6.4 芯片公司为何收购推理软件公司

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/04-chip-makers-buy-software.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/04-chip-makers-buy-software.md sha256:2f14cea5e919ce8d -->

**类型：** 商业案例 4.6.4 · **核对日期：** 2026-12-31 · **问题：** 自 2018 年以来，芯片厂商买下约四十家软件公司。它们说自己想要什么，软件后来怎样了？ · **阅读时间：** 7 分钟

## 要点

- **自 2018 年以来，我们数出 40 项收购、许可和雇用，** 其中 31 项涉及的公司以运行、缩小或编译模型为主业。NVIDIA 做了十一项，AMD 六项。
- **有些买家说得很直白：** 软件应当让自己的芯片更容易使用。“我想卖 CPU，这会帮助我们做到”，其中一位说。在我们找到的 20 份说明中，6 份提到买家自己的芯片，4 份承诺开放，10 份两者都没有说。
- **大多数产品终止了。** 在我们能看到去向的 26 个中，6 个继续存在，20 个已终止或并入买家自己的产品。团队后来怎样，我们只能追踪到一部分。
- **对竞争对手芯片的支持很少保留下来。** 有八例留有文件：四例终止，一例受限，两例保留，还有一个产品从来没有过。
- **收购只是一条路。** AMD 派往开源引擎的人多于任何对手。这些引擎谁也买不走。

（利益冲突说明：Anthropic 是本页作者的开发者。NVIDIA 和 AMD 投资了 Anthropic。Anthropic 在 NVIDIA、Google 和 Amazon 的芯片上运行其模型，自 2027 年起还有 AMD 的。）

## 事情经过

![图 1. 一半以上的收购发生在最近两年半。](../../../docs/assets/charts/buys-years.svg)

**图 1. 一半以上的收购发生在最近两年半。** 来源：我们的统计，`data/calc/chipmaker_buys.csv`，2018 年至 2026 年 12 月。Apple 算作芯片厂商。

**规则。** 我们计入其软件用于运行、缩小、编译、服务或调度模型的公司。没有计入对其他芯片、模型实验室，以及存储和网络硬件的收购。有九行处于边缘，已作标记。我们又检索了 Arm、三星和 Broadcom 等更多买家，没有找到。

**谁在出售？** 大多是小团队。它们一波一波地来。2018 至 2022 年主要是面向小设备和专用芯片的工具，2023 至 2025 年是编译器和托管商，2026 年则是 [Modular](../deep-dives/modular.md) 和 Hugging Face 这样的整个平台。

## 数字

![图 2. 两类理由。](../../../docs/assets/svg/buys-words.svg)

**图 2. 两类理由。** 在我们的清单中，6 位买家给出第一类，4 位给出第二类。十份说明两者都不符合，另有 20 笔交易我们没有找到说明。来源：新闻稿和访谈，2021 至 2026 年，引文见 `data/calc/chipmaker_buys.csv`，等级 C 至 E。

| 价格 | 交易 | 等级 |
|---|---|---|
| 见于申报文件 | NVIDIA 取得 Groq 的许可 170 亿美元；Hugging Face 约 119 亿美元（尚未完成）；Qualcomm 收购 Modular 账面 26 亿美元；Astera Labs 收购 Pliops 的一部分 7,400 万美元 | A |
| 仅见于新闻报道 | Run:ai 约 7 亿美元；CentML 3 亿至 4 亿美元；Deci 约 3 亿美元；OctoAI 1.65 亿至 2.5 亿美元 | E |
| 未披露 | 其余大多数 |  |

对 OctoAI、Deci、CentML、Lepton 和 OmniML，NVIDIA 没有公开说明理由，其中有几项从未宣布。

## 复算

**为什么芯片厂商付得起高于软件公司所赚的价钱？** 以收购 CentML 和报道中的最高价格 4 亿美元为例。NVIDIA 2026 财年对数据中心的销售额为 1,937 亿美元。4 亿美元是其中的 0.2%。如果更好的软件能让五百位客户中的一位不转向别的芯片，它带来的销售额就与成本相当。销售额不是利润，也没有人能证明有这样的效果。但这个数量级解释了价格。同一家公司作为独立业务，则需要许多年。

对小厂商来说，这笔账不一样。Ampere、Nordic 或 d-Matrix 的销售额小得多。对它们来说，收购买到的是时间：一个现成的工具，代替两年的工作。这是我们对其新闻稿的解读。

## 产品后来怎样了

![图 3. 八家中有两家让门开着。](../../../docs/assets/charts/buys-fate.svg)

**图 3. 八家中有两家让门开着。** 来源：`data/calc/chipmaker_buys.csv`，2026 年 12 月的状态，31 个核心案例。原有服务的终止算作终止，即使买家继续使用其名称（Lepton）或把程序免费送出（CentML）。网址转到买家的，算作并入。[第 4.8 页](../4.08-deals.md)有同一笔交易的，标注相同。

![图 4. 七个工具中，四个失去了其他厂商的芯片，一个加以限制，两个到目前为止保留着。](../../../docs/assets/svg/buys-neutral.svg)

**图 4. 七个工具中，四个失去了其他厂商的芯片，一个加以限制，两个到目前为止保留着。** 来源：代码、文档和新闻稿，2024 至 2026 年，等级 A 至 E。

- **终止。** Codeplay 让为 Intel 工具编写的程序能在 NVIDIA 和 AMD 的芯片上运行。Intel 于 2022 年收购了它。2026 年 12 月，Intel 的一个项目写道：[“这些插件不再受支持”](https://github.com/IntelPython/dpctl/commit/4a5c43e5892b40fc8f4c97cd30218e9e2c0fccde)。Nexa AI 在 2026 年 1 月承诺“在任何硬件上”都有速度。归入 Qualcomm 之后，它的引擎[“只在 Qualcomm Snapdragon 上运行”](https://raw.githubusercontent.com/qualcomm/GenieX/d4369e786bb2a33d193b93ecca639ec48c69ee9f/README.md)。
- **到目前为止保留着。** 同样被 Qualcomm 收购的 [Edge Impulse](https://docs.edgeimpulse.com/hardware)，仍列出十几家厂商的板卡，Modular 仍支持 NVIDIA 和 AMD。在这八例之外，规划程序 Slurm 从 NVIDIA 自己的人那里得到了一个用于 AMD 芯片的新插件。

## 通往同一目标的其他道路

![图 5. 最便宜的办法，也许是派出工程师。](../../../docs/assets/svg/buys-ways.svg)

**图 5. 最便宜的办法，也许是派出工程师。** 来源：`data/calc/chipmakers_in_projects.csv`，交易和融资轮次，2025 和 2026 年。

2026 年下半年，AMD 的人对 vLLM 做了 1,343 处改动，对 SGLang 做了 791 处，多于任何其他芯片厂商（按作者的地址统计）。结果是一个能在其芯片上运行的免费引擎，而它的每个用户都是可能的客户。

**“开放”也可以意味着对别人关闭。** 华为自 2025 年以来公布了大量软件。它的[许可证](https://raw.gitcode.com/cann/ops-nn/raw/master/LICENSE)禁止把代码用于任何其他厂商的处理器。

## 未披露的内容

- 大多数交易的价格，以及 NVIDIA 各项交易的理由。
- Intel 为什么停掉 Codeplay 的插件。
- Nordic、Rebellions 和 d-Matrix 会为使用其他芯片的用户做什么。

## 启示

按我们的解读，芯片厂商很少是在买一项软件业务。它买的是一支知道如何从芯片中挤出最后十分之一的团队。对团队来说，这往往是最好的出价，[编译器创业公司](03-compiler-startups.md)就是例子。对客户来说，这是风险。依靠中立工具的人应当问两个问题：谁会收购这家公司？有没有一个离开它也能继续的免费版本？

半导体行业最接近的类比是一家芯片工厂收购设计软件公司。工具会越来越适合那家工厂的工艺，对其他所有工厂则慢慢变差。这就是这个行业让工具厂商保持独立的原因。这个类比在开源引擎上不成立：它们是谁也买不走的工具厂商，虽然围绕它们的公司可以买走。

## 相关页面

- [4.3.14 NVIDIA 的推理软件](../deep-dives/nvidia.md) · [4.3.10 Modular](../deep-dives/modular.md) · [4.6.3 编译器创业公司](03-compiler-startups.md) · [4.8 交易](../4.08-deals.md)
- [3.19.4 芯片公司为何把软件送出去：TensorRT-LLM 与 Dynamo](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md) · [3.19.6 每出一个新模型就重新拉开的差距：AMD 的软件](../../part-3-frameworks/case-studies/06-rocm-amd.md)
- [6.1 哪一层拿走价值？](../../../docs/part-6-synthesis/6.1-value-capture.md)

## 来源（保留原文）

- [A] Filings of NVIDIA, Qualcomm and Astera Labs, 2026. Rows in `data/deals.csv`.
- [A] Intel, project dpctl (2026-12-04). <https://github.com/IntelPython/dpctl/commit/4a5c43e5892b40fc8f4c97cd30218e9e2c0fccde>
- [A] Huawei, CANN license. <https://raw.gitcode.com/cann/ops-nn/raw/master/LICENSE>
- [B] Qualcomm, GenieX. <https://raw.githubusercontent.com/qualcomm/GenieX/d4369e786bb2a33d193b93ecca639ec48c69ee9f/README.md>
- [E] The Next Platform (2021-08-03). Ampere and OnSpecta. <https://www.nextplatform.com/ai/2021/08/03/ampere-computing-buys-an-ai-inference-performance-leap/1640774>
