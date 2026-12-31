# 4.6.3 编译器创业公司

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/03-compiler-startups.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/03-compiler-startups.md sha256:0341dc946ec6b35e -->

**类型：** 商业案例 4.6.3 · **核对日期：** 2026-12-31 · **问题：** 四家由编译器专家组成的公司出售速度。为什么四家最后都归了芯片厂商？ · **阅读时间：** 9 分钟

## 要点

- **四家公司，一个结局，一个例外。** OctoAI、Deci 和 CentML 归了 NVIDIA，Modular 归了 Qualcomm。例外在于买家：Neural Magic 归了一家软件卖家 [Red Hat](../deep-dives/red-hat.md)。它自己的引擎和较旧的压缩工具同样在那里终止，时间是 2025 年 6 月。较新的工具 LLM Compressor 仍在继续，面向几家厂商的芯片。我们没有找到靠自己做大的此类公司。
- **四家都改变了所卖的东西，** 从让模型更快的工具，变成运行模型。
- **速度很难卖。** 创始人的话指向几个原因：客户很晚才感觉到成本，而每个客户都需要手工工作。最大的客户自己开发这类软件。
- **NVIDIA 自己的账目给那些有名的价格设了上限。** 对 OctoAI，新闻报道给出最高 2.5 亿美元。在那个季度，NVIDIA 为全部收购合计支付现金 1.47 亿美元。
- **人在买家的软件中继续发挥作用。** 这些服务在几周或几个月内关闭，到目前为止 Modular 是例外。

（利益冲突说明：Anthropic 是本页作者的开发者。四家中三家的买主 NVIDIA 投资了 Anthropic。Deci 的投资者 Insight Partners 和 Modular 的投资者 General Catalyst 也是如此。持有 Anthropic 一部分的 Google，通过其基金支持过四家中的两家。GV 是 Modular 股份的最大出售方，Gradient [领投了](https://betakit.com/nvidia-acquires-canadian-ai-efficiency-startup-centml/) CentML 的一轮融资。）

*编译器*把做好的模型变成一款芯片上的快速指令。[第 3.8 页](../../part-3-frameworks/layers/3.08-compilers.md)解释其原理。

**这四家是如何挑选的。** 它们以让模型更快为主要产品，融资至少 3,000 万美元，自 2020 年以来被芯片厂商收购，并且从申报文件或新闻报道中可知价格。所以本页的问题是从结局出发的。第五家有同样的结局，但我们没有找到价格：*Nod.ai* 融资约 [3,650 万美元](https://cyprus-mail.com/2023/10/15/amd-to-acquire-ai-software-startup-in-effort-to-catch-nvidia)，2023 年 10 月归了 AMD。Neural Magic 凭借用于普通处理器的快速引擎融资 5,000 万美元。

## 事情经过

![图 1. 从工具到服务，四次都是如此。](../../../docs/assets/svg/speed-turns.svg)

**图 1. 从工具到服务，四次都是如此。** 来源：公司博文、软件包日期和新闻报道，2020 至 2026 年，`data/milestones.csv`。

**OctoAI，原名 OctoML，西雅图，2019 年。** 其创始人编写了 TVM，一个广泛使用的免费编译器。计划是“把 TVM 做成服务”。客户送来模型，取回更快的文件。两年后，其首席执行官 Luis Ceze 说，“AI/ML 部署仍然太难”。客户缺的不是更快的文件。2023 年 6 月，公司开始自己运行模型。十五个月后它被出售。

**Deci，特拉维夫，2019 年。** 它的软件寻找适合客户芯片的模型形状。2024 年 3 月，它开设了语言模型服务。七周后，NVIDIA 确认了收购。

**CentML，多伦多，2022 年。** 它起步于一个工具，用来显示是什么拖慢了训练。后来它为客户运行模型。早期投资者 NVIDIA 于 2025 年 6 月把它接手。

**Modular，加利福尼亚，2022 年，** 有[自己的一页](../deep-dives/modular.md)。它建造的东西最多：一种语言、一个内核库和一个引擎。2026 年 7 月，它以换股方式归了 Qualcomm。

## 数字

|  | OctoAI | Deci | CentML | Modular |
|---|---|---|---|---|
| 从起步到出售的年数 | 5.2 | 约 4.4 | 约 3 至 3.5 | 4.5 |
| 融资额 | 1.319 亿美元（由我们加总） | 5,510 万美元 | 3,050 万美元（新闻报道） | 3.8 亿美元 |
| 此前最近一次估值 | 9 亿美元，2021 年（新闻报道） | 2 亿美元，2022 年（新闻报道的估计） | 未找到 | 16 亿美元，2025 年 |
| 价格 | 1.65 亿至 2.5 亿美元（新闻报道） | 约 3 亿美元（新闻报道的估计） | 3 亿至 4 亿美元（新闻报道） | 完成时 31 亿美元，账面 26.15 亿美元（申报文件） |
| 价格除以融资额 | 1.3 至 1.9 | 5.4 | 9.8 至 13.1 | 6.9 至 8.2 |
| 价格的等级 | E | E | E | A |
| 首次消息之后的服务 | 36 天后关闭 | 已消失 | 20 天后关闭 | 仍在继续 |

![图 2. 融资少的公司每一美元赚得最多，2021 年估值达到顶峰的那家赚得最少。](../../../docs/assets/charts/speed-prices.svg)

**图 2. 融资少的公司每一美元赚得最多，2021 年估值达到顶峰的那家赚得最少。** 来源：`data/calc/raised_vs_sold.csv`，2024 至 2026 年。

## 复算

**第一项核对：新闻报道的价格可能正确吗？** NVIDIA 从未说出价格。但它的财报中有一行，写明一个季度为全部收购支付的现金。

![图 3. 这一行没有给更高的价格留出余地，除非一部分以别的方式支付。](../../../docs/assets/charts/speed-cash.svg)

**图 3. 这一行没有给更高的价格留出余地，除非一部分以别的方式支付。** 来源：NVIDIA 的季度业绩，2024 至 2026 年，等级 A，`data/calc/nvidia_purchase_cash.csv`。

- *OctoAI。* 这是我们所知的该季度唯一一项收购。如果公司自己还有一些现金，1.47 亿美元与较低的报道 1.65 亿美元相符。
- *Deci。* 同一季度还有另外两项收购，据新闻报道其中一项约 1 亿美元。如果这个数字正确，留给 Deci 的现金不到 2 亿美元，而不是 3 亿。
- *CentML。* 2.94 亿美元接近较低的报道。

这一行不包含股份、留任报酬或以后的付款。所以新闻报道如果把这些也算进总额，就可能是对的。

**第二项核对：对客户来说，速度值多少钱？** 用我们自己的整数举例（`scripts/calc/speed_sale.py`）。一个工具节省 30% 的机器时间，客户付出节省额的三分之一。卖家必须派一名工程师工作四周。我们按一名工程师每年 300,000 美元计，所以四周 23,000 美元，一个六人团队每年 180 万美元。

| 客户的机器账单 | 每月 10,000 美元 | 每月 200,000 美元 | 每月 500 万美元 |
|---|---|---|---|
| 一年节省的钱 | $36,000 | $720,000 | 1,800 万美元 |
| 卖家的收费 | $12,000 | $240,000 | 600 万美元 |
| 收回工程师成本所需的月数 | 23 | 1.2 | 几天 |
| 自己养一个六名工程师的团队会更便宜吗？ | 否 | 否 | **是** |

对小客户，这项工作头两年的花费高于带来的收入。大客户可以自己雇团队。只有中间的才是好客户。从 2020 到 2024 年，运行模型的账单有这么大的公司大概很少。就我们所知，没有人统计过。

## 为什么难卖？

![图 4. 四句话，读作同一堵墙的几个部分。](../../../docs/assets/svg/speed-quotes.svg)

**图 4. 四句话，读作同一堵墙的几个部分。** 归类由我们作出。来源：访谈，2021 至 2025 年，等级 C 和 E；链接见“来源”部分。

每一句说的是不同的部分。客户[很晚](https://practicalai.show/148)才注意到账单（Deci）。更快的文件解决不了客户的问题（OctoML）。每个客户都需要人手（CentML）。而 Modular 在 NVIDIA 的芯片上把工具白送，因为芯片厂商的软件也是[免费](https://www.latent.space/p/modular-2025)的。

一位统计过这类出售的投资者发现，17 家中有 15 家归了芯片厂商或与之关系密切的公司。它对原因的说法是：[“这些供应商中，没有一家先以独立软件公司的身份做大”](https://activantcapital.com/research/pytorch-runs-everywhere-who-gets-paid)（等级 E）。

**我们加上第二个原因，这是我们的解读。** 省下的一块芯片，对其厂商的价值大于对其用户的价值。如果软件让一款芯片多做 30% 的工作，厂商就把一件更好的产品卖出一百万次。

## 它们后来怎样了

![图 5. 客户失去了服务，买家保住了方法。](../../../docs/assets/svg/speed-after.svg)

**图 5. 客户失去了服务，买家保住了方法。** 来源：论文、代码和员工页面，2024 至 2026 年。CCluster 就是 CentML 的平台，这是我们对一个改名程序的解读。

## 未披露的内容

- NVIDIA 为三家各付了多少，其中多少是留任报酬。
- 销售额。对 OctoAI，新闻报道说 2023 年有几百万美元。其余各家没有给出。
- 有多少客户不得不搬走，为此花了多少钱。

## 启示

出售速度的公司，要与芯片厂商的免费编译器、免费引擎，以及客户自己的工程师竞争。只有连运行一起接过来，它才能胜出。那样它就是托管商，需要芯片和资金。[Fireworks](../deep-dives/fireworks-ai.md) 同样起步于引擎技术。自 2023 年起它出售模型的运行，按最近一轮融资，它的价值是上面四个价格之和的好几倍。

半导体行业最接近的类比是设计软件公司，它的工具让每一款芯片都更好。有两家这样的公司做大了，并保持独立。类比到此为止：芯片设计者得不到免费的这类工具，AI 模型的工程师却可以。

## 相关页面

- [4.3.10 Modular](../deep-dives/modular.md) · [4.6.4 芯片公司为何收购推理软件公司](04-chip-makers-buy-software.md) · [4.3.14 NVIDIA 的推理软件](../deep-dives/nvidia.md)
- [3.8 编译器与图优化](../../part-3-frameworks/layers/3.08-compilers.md) · [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md)

## 来源（保留原文）

- [A] NVIDIA, results of eight quarters, 2024 to 2026. Links in `data/calc/nvidia_purchase_cash.csv`.
- [A] Qualcomm, annual report for the year to September 2026. <https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf>
- [C] Yonatan Geifman (2021-09-07). <https://practicalai.show/148>
- [C] Chris Lattner (2025-06). <https://www.latent.space/p/modular-2025>
- [C] Gennady Pekhimenko (2024-11-13), between 1:17:37 and 1:22:32, by the machine-made transcript of the show. <https://podcasts.apple.com/us/podcast/why-your-gpus-are-underutilised-for-ai-centml-ceo-explains/id1510472996?i=1000676823065>
- [E] Luis Ceze (June 2022). <https://www.yahoo.com/news/octoml-makes-easier-put-ai-203004191.html>
- [E] Activant Capital (2026-11-10). <https://activantcapital.com/research/pytorch-runs-everywhere-who-gets-paid>
- [E] BetaKit (2025-06-30). CentML. <https://betakit.com/nvidia-acquires-canadian-ai-efficiency-startup-centml/>
