# 4.6.2 把开源引擎变成一家公司

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/02-open-source-to-company.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/02-open-source-to-company.md sha256:99f6e515ce982e73 -->

**类型：** 商业案例 4.6.2 · **核对日期：** 2026-12-31 · **问题：** 较老的公司怎样用免费程序赚钱？vLLM 和 SGLang 背后的公司能做到同样的事吗？ · **阅读时间：** 8 分钟

## 要点

- **五家中只有一家曾靠出售免费程序本身为生。** Red Hat 把它装在盒子里卖，直到 2001 年，然后放弃这种做法，改做订阅。四家较年轻的公司从未以此为生。它们出售旁边的东西：额外功能、托管服务，或多年的修复。
- **这需要时间。** 从首次发布到成立公司 2 至 4 年，再到收入为人所知又要 4 至 6 年。
- **托管来得晚，后来胜出。** 在 Elastic 和 Confluent，它如今带来约一半的钱，首次申报时为 10% 至 16%。
- **五家中有三家把许可证的一部分封闭起来。** 第四家 Red Hat 保留了许可证，但自 2023 年 6 月起，只把[确切的源代码](https://www.redhat.com/en/blog/furthering-evolution-centos-stream)给客户。三家中有两家把出售其成果的云称为原因。新的引擎公司很难这样做：名称归基金会所有，代码又由许多外部人士编写。
- **三家新公司中有两家，起步时的资金是前辈的 14 倍和 15 倍。** 三家编写的代码所占比例，都小于多数前辈当年的比例。没有一家给出收入数字。

（利益冲突说明：Anthropic 是本页作者的开发者。IBM 收购了五家较老公司中的三家，自 2025 年 10 月起是 [Anthropic 的合作伙伴](https://newsroom.ibm.com/2025-10-07-2025-ibm-and-anthropic-partner-to-advance-enterprise-software-development-with-proven-security-and-governance)。五家中的另一家 Databricks，自 2025 年 3 月起依据[一份五年合同](https://www.databricks.com/company/newsroom/press-releases/databricks-and-anthropic-sign-landmark-deal-bring-claude-models)出售 Claude，它还投资了 Inferact 和 RadixArk。新公司的几位投资者持有 Anthropic 的股份，见 [Inferact](../deep-dives/inferact.md) 和 [RadixArk](../deep-dives/radixark.md) 的页面。）

**参照对象：** Elastic（搜索）、Confluent（数据流）、HashiCorp（云工具）、Databricks（数据处理）和 Red Hat（Linux）。其中三家多年提交经过审计的数字。Databricks 与 vLLM 出自伯克利同一系列的实验室。Red Hat 是唯一单靠支持服务做大的公司。

## 事情经过

![图 1. 新公司成立得更快。收入还没有到来。](../../../docs/assets/charts/oss-years.svg)

**图 1. 新公司成立得更快。收入还没有到来。** 来源：招股书、代码历史和公司博文，2010 至 2026 年，`data/calc/open_source_companies.csv`，等级 A 至 D。

**它们先把程序送出去，然后寻找可以出售的东西。** Elastic 从支持和培训起步。第一个小的付费程序出现在 2014 年，重要的付费功能在 2015 年。Databricks 从一开始就出售托管服务。“我们不单独出售支持”，Elastic 在[招股书](https://www.stifel.com/prospectusfiles/PD_3793.pdf)中写道。它认为纯支持的模式是错的，因为卖家会“从低劣的软件质量中”获益。

**然后云来了。** Amazon 把这些免费程序作为自己的服务出售。

![图 2. 每一次封闭，要么招来一个分支版本，要么核心仍然开放。](../../../docs/assets/svg/oss-licenses.svg)

**图 2. 每一次封闭，要么招来一个分支版本，要么核心仍然开放。** Red Hat 的举措不是更改许可证。来源：各公司、Amazon 和 Linux 基金会的博文，2018 至 2024 年，`data/calc/open_source_events.csv`。

Confluent 的 Jay Kreps [写道](https://www.confluent.io/blog/license-changes-confluent-platform/)，小社区不应成为“科技巨头免费而不可持续的研发”。Kafka 本身他无法封闭，因为它属于一个基金会。Elastic 的 Shay Banon 在 2024 年[回顾](https://www.elastic.co/blog/elasticsearch-is-open-source-again)说：“虽然痛苦，但它奏效了。”

## 数字

![图 3. 三家中有两家，托管服务胜出。](../../../docs/assets/charts/oss-mix.svg)

**图 3. 三家中有两家，托管服务胜出。** 来源：招股书和年报，2018 至 2026 年，`data/calc/open_source_mix.csv`，等级 A。Confluent 2019 年的比例由我们相除得出。

| 公司 | 首个已知收入 | 最近的已知收入 | 后来如何 |
|---|---|---|---|
| Elastic | 8,820 万美元，截至 2017 年 4 月的一年 | [17.39 亿美元](https://s206.q4cdn.com/471820867/files/doc_events/2026/Oct/15/Elastic-N-V-Annual-Report-2026.pdf)，截至 2026 年 4 月的一年 | 上市，独立 |
| Confluent | 6,520 万美元，2018 年 | [11.67 亿美元](https://www.sec.gov/Archives/edgar/data/1699838/000169983826000006/cflt-20251231.htm)，2025 年 | IBM，2026 年 3 月，110 亿美元 |
| HashiCorp | 5,390 万美元，截至 2019 年 1 月的一年 | 5.83 亿美元，截至 2024 年 1 月的一年 | IBM，2025 年 2 月，64 亿美元 |
| Databricks | 2 亿美元，年化收入，2019 年 10 月 | 超过 80 亿美元，年化收入，2026 年 12 月（公司自称，等级 D） | 未上市 |
| Red Hat | [520 万美元](https://www.linuxtoday.com/infrastructure/cnet-news-com-red-hat-files-to-go-public/)，截至 1998 年 2 月的一年，次年 1,080 万美元；2012 年超过 10 亿美元 | 73.27 亿美元，2025 年 | IBM，2019 年 7 月，340 亿美元 |

**免费程序由谁编写？** 这决定了谁能掌舵。

![图 4. 年轻公司编写自家引擎的比例，低于较老的公司。](../../../docs/assets/charts/oss-share.svg)

**图 4. 年轻公司编写自家引擎的比例，低于较老的公司。** 来源：2026 年的代码历史，计入最近一个公司邮箱地址属于该公司者的全部改动，我们的统计，等级 A。从未使用公司邮箱地址的人没有计入，所以所有比例至少有这么大。

在第一个完整年度，HashiCorp 为 16%，因为有人使用私人邮箱地址，可能偏低；Confluent 为 33%，Elastic 为 35%，Databricks 为 42%。不属于这五家的 Anyscale 为 16%。三家新公司在 14% 至 23% 之间。这低于 Confluent、Elastic 和 Databricks，与 HashiCorp 和 Anyscale 大致持平或更高。2026 年下半年，按人统计，单是 AMD 就编写了 vLLM 的 15%。

## 复算

全部算式见 `scripts/calc/open_source_companies.py`。

- **年数。** Elasticsearch 于 2010 年 2 月问世，公司成立于 2012 年：约 2 年。Kafka：2011 年 1 月至 2014 年 9 月，3.7 年。我们按整月计算，月份不明时按整年。vLLM：2023 年 6 月至 2025 年 11 月，2.4 年。
- **增长。** Confluent 1,166.7 / 65.2 = 七年 18 倍。Elastic 1,739 / 88.2 = 九年 20 倍。
- **IBM 为最近一个完整年度的每一美元销售额付了多少：** Confluent 9.4 美元，HashiCorp 11 美元，Red Hat 10 美元。
- **首轮融资。** Inferact 1.5 亿美元，对 Elastic 的 1,000 万美元：15 倍。RadixArk 1 亿美元，对 Confluent 的 [690 万美元](https://globalventuring.com/blog/2014/11/12/linkedin-makes-first-venture-investment-backing-confluent/)：14 倍。两者相隔十一至十三年，其间价格上涨。第三家新公司不符合这一规律：Tensormesh 起步时为 450 万美元。

![图 5. 五家中有三家如今归 IBM 所有。](../../../docs/assets/svg/oss-ends.svg)

**图 5. 五家中有三家如今归 IBM 所有。** 来源：公司新闻稿和申报文件，2019 至 2026 年，见 `data/deals.csv` 中的各行。

**参照，不是预测。** 如果 Inferact 同样要四到六年才有首个已知收入 5,400 万至 8,800 万美元，那将是 2029 至 2031 年。

## 未披露的内容

- Inferact、RadixArk 或 Tensormesh 的任何收入。
- Inferact 部署在客户那里的引擎，比免费版多了什么。
- 较老公司三到四年的收入，即从首次销售到首次申报之间。
- Databricks 的利润。

## 启示

**免费程序是广告，不是产品。** 五家中曾一度出售它的那一家，即 Red Hat，在停止出售之后才做大。

**有一道防线已经没有了。** 封闭许可证曾在一段时间里保护了其中三家。对 vLLM 和 SGLang，名称归基金会或慈善机构所有，数百名外部人士保有自己的权利。不过许可证确实允许任何人出售闭源版本，包括制作者自己。所以剩下的是 Databricks 的路：托管它，把更好的部件留给自己（我们的解读）。Inferact 和 RadixArk 说，它们把自己对引擎所做的工作[都送出去](../comparisons/03-inferact-radixark.md)。

**对手不同。** 对 Elastic 来说是一家云。对 vLLM 来说是每一家词元卖家，而且芯片厂商自己也在编写代码。

**什么能一锤定音：** 附有日期和发言人的首个收入数字，或三家中有一家把引擎的某个部件留给自己。

## 相关页面

- [4.3.7 Inferact（vLLM）](../deep-dives/inferact.md) · [4.3.8 RadixArk（SGLang）](../deep-dives/radixark.md) · [4.3.9 Tensormesh（LMCache）](../deep-dives/tensormesh.md) · [4.3.12 Anyscale](../deep-dives/anyscale.md) · [4.3.13 Red Hat](../deep-dives/red-hat.md)
- [4.6.3 编译器创业公司](03-compiler-startups.md)，走了另一条路的一群公司
- [3.0 推理软件的发展历程](../../part-3-frameworks/3.00-history.md)

## 来源（保留原文）

- [A] Elastic, prospectus of October 2018. <https://www.stifel.com/prospectusfiles/PD_3793.pdf>
- [A] Confluent, prospectus. <https://www.sec.gov/Archives/edgar/data/1699838/000119312521178773/d63025ds1.htm>
- [A] HashiCorp, prospectus. <https://www.sec.gov/Archives/edgar/data/1720671/000119312521319849/d205906ds1.htm>
- [C] Confluent (2018-12-14). License changes. <https://www.confluent.io/blog/license-changes-confluent-platform/>
- [C] Elastic (2024-08-29). Open source again. <https://www.elastic.co/blog/elasticsearch-is-open-source-again>
- [D] The Linux Foundation (2023-09-20). OpenTofu. <https://www.linuxfoundation.org/press/announcing-opentofu>
