# 4.3.8 RadixArk（SGLang）

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/radixark.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/radixark.md sha256:bd7362fb0b3b8a53 -->

**类型：** 公司深度解析 4.3.8 · **核对日期：** 2026-12-31 · **类别：** 引擎公司 · **来源：** 公司博文和条款、对首席执行官的一次长篇访谈、SGLang 的维护者名单和 git 历史、一家慈善机构的税务数据 · **阅读时间：** 13 分钟

## 概况

| | |
|---|---|
| 作用 | 为主导免费引擎 SGLang 的人中约一半发工资，并在其上建造用于服务和训练模型的付费平台 |
| 成立 | 2025 年 8 月宣布，帕洛阿尔托（新闻报道，等级 E） |
| 最近一轮融资 | 种子轮，1 亿美元，投后估值 4 亿美元，[2026 年 5 月](https://www.radixark.com/blog/radixark-launches-100m-seed)（等级 D） |
| 收入 | 我们没找到数字 |
| 芯片 | 租用 |
| 结论 | **未经证实。** 领导两个主要引擎之一。没有公开价格，也没有客户说自己在付费 |

（利益冲突说明：Anthropic 是本页作者的开发者。Spark Capital 领投过 Anthropic 的一轮融资，[一位合伙人加入了其董事会](https://www.anthropic.com/news/anthropic-series-c)。Spark、[Accel 和 NVIDIA](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) 以及 [AMD](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) 持有两家公司的一部分。自 2026 年 7 月以来，出自 RadixArk 地址的 SGLang 改动中，49% 把 Claude 列为共同作者，最常见的是 Claude Opus 5.5 或 5。）

本页讲的是公司。引擎有[自己的一页](../../part-3-frameworks/deep-dives/3.02-sglang.md)和[自己的历史](../../part-3-frameworks/case-studies/02-sglang-history.md)。

## 创立故事

2023 年 10 月，Ying Sheng 与其他学生和研究者一起写下 SGLang 的第一行。他们利用夜晚和周末维持它。到 2025 年，它已在非常庞大的机队上运行，业余时间不再够用。Sheng 在一次[长篇访谈](https://eu.36kr.com/zh/p/3926152549029761)中讲述了这个故事：只有成为某些人的全职工作，这个项目才能长大。自 2024 年 10 月起，Sheng 与一位同事一起在 xAI 领导推理，十个月后离开，创办了公司。

联合创始人 Banghua Zhu 曾创办 Nexusflow，NVIDIA 在 2025 年收购了它。这里同样少了一个名字：[SGLang 论文](../../part-2-techniques/breakthroughs/07-radixattention.md)的第一作者、至今仍是项目领导者的 Lianmin Zheng [在 Meta 工作](https://lmzheng.net/)。

## 时间线

![图 1. 公司比引擎年轻近两年。](../../../docs/assets/svg/radixark-timeline.svg)

**图 1. 公司比引擎年轻近两年。** 来源：`data/milestones.csv`和`data/funding.csv`，2023 至 2026 年。

## 客户买的是什么

![图 2. 起步十六个月后，仍没有价目表。](../../../docs/assets/svg/radixark-doors.svg)

**图 2. 起步十六个月后，仍没有价目表。** 来源：[RadixArk 的主页](https://www.radixark.com/)和[条款](https://www.radixark.com/tos)，2026 年 12 月。

它的三个空缺职位中，有一个要找人搭建计费、限额和控制层。我们的解读：付费平台仍在建设中。

## 软件栈

![图 3. RadixArk 留给自己的是训练软件，而不是引擎。](../../../docs/assets/svg/radixark-stack.svg)

**图 3. RadixArk 留给自己的是训练软件，而不是引擎。** 来源：RadixArk、DigitalOcean 和 ScitiX，2026 年。

## 技术路线

新的工作关于训练，而不是服务。模型从试错中学习时，大部分时间都在作答，所以快速的引擎在那里也有帮助。它为此提供的开源工具是 [Miles](https://github.com/radixark/miles)。

![图 4. 它自己的数字说，私有的训练软件把账单减半。](../../../docs/assets/charts/radixark-training.svg)

**图 4. 它自己的数字说，私有的训练软件把账单减半。** 来源：[RadixArk](https://www.radixark.com/blog/daisyrose-27b)，2026 年 11 月，等级 D。

**核对算术。** 16 ÷ 37 是 0.43，所以同样的工作少用 57% 的 GPU 时间，与所述一致。那是学习步骤，在 144 块芯片中的 16 块上运行。对整个循环，8,300 ÷ 16,800 得出少 51%。144 块芯片用 18 天是 62,208 GPU 小时；博文说是 63,000。两次运行是“可比的”，并不相同。训练后的模型解出了一项难题测试的 12%，此前是 5.6%。

| 技术 | 自称做什么 | 证据 | 等级 |
|---|---|---|---|
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | SGLang 的创始想法，对所有人开放 | [第 3.2 页](../../part-3-frameworks/deep-dives/3.02-sglang.md)有对该引擎的测试 | B |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md)、[2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 发布 4 位模型和猜测器，即写草稿供大模型检查的小模型 | Hugging Face 上有 [37 个模型](https://huggingface.co/RadixArk)；最受欢迎的一个月下载约 500,000 次 | A |

## 公司背后的洞见

**让引擎保持免费，在别处赚钱。** 被问到对手时，首席执行官说，公司没有 SGLang 的私有副本，其生命线也不在那里。（访谈为中文。）推理只是起点。终点是什么，首席执行官不愿说。

![图 5. vLLM 和 SGLang 的制作者押注不同的东西。](../../../docs/assets/svg/radixark-opposite.svg)

**图 5. vLLM 和 SGLang 的制作者押注不同的东西。** 来源：合同、价格页和一次访谈，2026 年 8 月至 12 月。

## 对开源的贡献

![图 6. SGLang 不属于 RadixArk。](../../../docs/assets/svg/radixark-owner.svg)

**图 6. SGLang 不属于 RadixArk。** 来源：[LMSYS](https://www.lmsys.org/about)、2025 年的税务数据，以及[联盟的博文](https://www.lmsys.org/blog/2026-11-12-sglang-consortium)，2026 年 11 月。

![图 7. 18 席中的九席，以及双重钥匙的一半。](../../../docs/assets/charts/radixark-seats.svg)

**图 7. 18 席中的九席，以及双重钥匙的一半。** 来源：SGLang 的[维护者名单](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/.github/MAINTAINER.md)，2026 年 12 月；`data/calc/maintainers_by_employer.csv`。这 18 人可以接受改动并跳过检查。其他有写入权限的人可以在检查之后接受改动；有多少人没有公开。文件没有提到投票。新人经由两个人挑选，一位在 Meta，另一位是 RadixArk 的负责人。

**这样的事以前发生过。** LMSYS 在 2023 年由几所大学的人组成。它的另一个著名项目 Chatbot Arena 离开后成了一家公司。2026 年 1 月，该公司[价值 17 亿美元](https://siliconangle.com/2026/01/06/ai-evaluation-startup-lmarena-raises-150m-1-7b-valuation/)（等级 E）。LMSYS 把这样的项目称为“毕业”。SGLang 留在慈善机构，公司则在它旁边成长。

**它写了多少代码？** 答案取决于规则。2026 年 7 月至 12 月，SGLang 的改动有 2% 以 RadixArk 的地址为作者，即 11,923 次中的 275 次，包含机器人的改动。如果把曾经用过这类地址的人的每次改动都算上，是 24%。再加上只从博文得知其工作单位的人，是 34%。单是其中四人就写了 22%。

vLLM 的规则说，席位属于个人，而不是公司。SGLang 没有这样的文字。自 2026 年 11 月起，由包括 RadixArk 在内的九家公司组成的联盟提供建议，每年就计划开两次会。用它自己的话说，维护者对技术决定[“保留责任”](https://www.lmsys.org/blog/2026-11-12-sglang-consortium)。

## 独立的性能证据

我们没有找到对其服务的外部速度测试，因为没有公开的服务可测。月之暗面核查每一家提供其 Kimi 模型的卖家，在 Kimi K3 上把 RadixArk 列为 [SGLang 的参考](https://github.com/MoonshotAI/Kimi-Vendor-Verifier)。它的答案与厂商相符（等级 C）。对较新的 Kimi K3.1 Pro，它不在名单上。

唯一的速度数字出自一家供应商。DigitalOcean 刊出，DeepSeek V4 在每块 AMD 芯片上[每秒超过 3,500 词元](https://www.digitalocean.com/customers/radixark)。这个数字取自公开基准 [InferenceX](https://inferencex.semianalysis.com/api/v1/benchmarks/history?model=DeepSeek-V4-Pro&isl=8192&osl=1024)，2026 年 6 月，把读入和写出的文字合在一起计算。6 月 11 日，每块芯片每秒读约 3,200 词元，写约 400 词元。每个用户每秒得到 4 个，比大多数人的阅读速度还慢，并且要等 48 秒才有第一个词。它测量的是 AMD 芯片上的 SGLang，不是 RadixArk 的服务（等级 C）。

## 客户案例

**Periodic Labs，2026 年 8 月。** 该实验室用 Miles 在“几千块 GPU”上训练用于科学的超大模型。RadixArk 在自己的博文中[写道](https://www.radixark.com/blog/announcing-miles-v0-1)，模型的练习运行快了 3 倍，权重复制快了 10 倍，权重转换快了 30 倍。Periodic Labs 自己只有赞扬，没有数字（等级 D）。

**核对算术。** 无法核对。缺少基线、芯片、模型和成本。三个步骤的三个倍数，不等于整体的倍数。

**另一个教训。** 代表 Periodic Labs 被引用的人，也有权把代码合并进 SGLang。而且 Periodic Labs 的一位联合创始人是 [RadixArk 的投资者](https://theaiinsider.tech/2026/05/06/radixark-launches-with-100m-in-seed-funding-led-by-accel-to-grow-sglang-and-democratize-frontier-ai-infrastructure/)。这是朋友之间关于一个免费工具的故事。它是我们找到的最好的案例，也说明公司还处在多么早的阶段。

## 客户

| 证据水平 | 谁 |
|---|---|
| 说自己付费的 | 我们没有找到。首席执行官[说](https://eu.36kr.com/zh/p/3926152549029761)，训练或服务自有模型的 AI 公司是客户，没有给出名字（等级 C） |
| 在其网站上具名引用 | Cognition、Reflection AI、AWS Kiro、Modal、Nebius、Cerebras、Periodic Labs、Palo Alto Networks |
| 被 RadixArk 称为免费引擎的用户 | Google、Microsoft、NVIDIA、AMD、LinkedIn 等 |

每段引语赞扬的都是 SGLang、Miles 或共同完成的工作，没有一段提到付费平台。xAI 曾是 SGLang 最有名的用户，据报道在 2026 年 11 月[离开了它](../../part-3-frameworks/deep-dives/3.02-sglang.md)（等级 E）。

## 定价

未公布。2026 年 1 月，TechCrunch 依据一位未具名人士的说法写道，它已开始对托管收费（等级 E）。

在别处，对引擎的支持有已知的价格。NVIDIA 对每块芯片[每年收 4,500 美元](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md)，如果芯片从不休息，约合每小时 0.51 美元。

## 收入

我们没有找到数字。一个数据库印出了由类似公司推算的估计。我们不使用它。

## 算力

RadixArk 是租用的。DigitalOcean [称它为](https://www.digitalocean.com/customers/radixark) AMD 芯片的客户。云公司 ScitiX 说，RadixArk 在那里用 NVIDIA 芯片[“运行其最繁重的场景”](https://en.prnasia.com/releases/global/scitix-introduces-production-ready-inference-platform-bringing-enterprise-grade-control-to-multi-model-ai-deployments-544200.shtml)。没有说明规模。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 RadixArk |
|---|---|---|
| 免费的引擎和 Miles | 没有价格，没有合同 | 编写它们的人 |
| [Inferact](inferact.md) | 价目表和今天就在运行的服务 | 训练和服务由一家包办 |
| NVIDIA | 按公布的费用，为两个主要引擎提供支持 | 不受限于一家芯片厂商 |
| Fireworks、Thinking Machines Lab | 现在就能买到的训练 | 没有锁定的开源工具 |

**自己的股东帮助建造的对手。** RadixArk 亮相后一天，一个对手引擎出现了，即 [TokenSpeed](https://lightseek.org/blog/lightseek-tokenspeed)。它自称中立，因为归一家慈善机构所有。它具名的十二位创作者中，六位在 RadixArk 的两家股东 NVIDIA 和 AMD 工作。十二人之一、现在 Together AI 的 Yineng Zhang，到 2025 年 8 月为止写的 SGLang 代码多于除 Zheng 之外的任何人。说 TokenSpeed 是对 RadixArk 的回应，是我们的解读。

**安全来得很晚。** 直到 2026 年 12 月 15 日，SGLang [没有](../../part-3-frameworks/deep-dives/3.02-sglang.md)报告漏洞的政策。两周后，RadixArk 仍在寻找第一位安全工程师。

## 优势检验

![图 8. 强的都在项目里，生意里还什么都没有。](../../../docs/assets/charts/radixark-advantage.svg)

**图 8. 强的都在项目里，生意里还什么都没有。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 没有外人可以测试的服务。免费引擎的好成绩对每个对手都开放 |
| 流程锁定 | 1 | 免费工具；付费平台增加了什么，没有公开描述 |
| 对开源的影响力 | 4 | 推动 SGLang 合并的人中的一半 |
| 获取芯片的能力 | 2 | 从两家云租用，对方都这样说 |
| 客户关系 | 2 | 有具名的赞扬，没有付费者；唯一的案例只有它自己的数字 |
| 独有的负载数据 | 1 | 自己的流量很少 |
| 人才 | 4 | SGLang 最活跃作者中的四位 |
| 中立性 | 3 | 免费引擎在五家厂商的芯片上运行。付费平台在哪些芯片上运行没有公开 |
| 融资能力 | 2 | 一轮 1 亿美元 |

**资金充足的对手能在 12 个月内照搬吗？** 在 SGLang 中的地位不行。付费的部分大概可以：大型实验室都编写自己的训练软件。

**结论：未经证实。** 公司领导两个主要开源引擎之一，但还没有公开展示打算如何靠它维生。

## 看多与看空

**看多。** 企业开始用自己的工作成果训练开放模型。RadixArk 掌握着这方面的整个链条，而且不必打赢词元价格战。

**看空。** 它的大多数用户什么都不付。它的引擎属于一家小型慈善机构。该机构的八位负责人中，两位创办了 RadixArk；第三位从代码历史中的一个地址看，很可能在那里工作；一位在 Meta；另外四位我们没有找到雇主。它的投资者出售的正是它应当保持中立的芯片：NVIDIA、AMD 和联发科，以及 Intel 和 Broadcom 的负责人。

**能一锤定音的事实：** 公开的价目表，或一位为平台付费的具名客户。

半导体行业最接近的类比是一家设计公司，它免费送出最有名的模块，以赢得整颗芯片的合同。这个类比在证明上不成立：设计公司可以拿出成品芯片，RadixArk 到目前为止只有一个训练好的模型可以展示。

## 相关页面

- [3.2 SGLang](../../part-3-frameworks/deep-dives/3.02-sglang.md) 与 [3.19.2 造出引擎又退居幕后的语言：SGLang](../../part-3-frameworks/case-studies/02-sglang-history.md)
- [2.18.7 RadixAttention 与缓存词元的价格](../../part-2-techniques/breakthroughs/07-radixattention.md), the idea in its name
- [4.3.7 Inferact（vLLM）](inferact.md), the same question for vLLM

## 来源（保留原文）

- [D] RadixArk (2026-05-05). Launch. <https://www.radixark.com/blog/radixark-launches-100m-seed>
- [C] Ying Sheng, interview (2026-08-05), in Chinese. <https://eu.36kr.com/zh/p/3926152549029761>
- [D] RadixArk (2026-11-18). DaisyRose-27B. <https://www.radixark.com/blog/daisyrose-27b>
- [D] RadixArk (2026-08-21). Miles 0.1. <https://www.radixark.com/blog/announcing-miles-v0-1>
- [A] SGLang, list of maintainers and git history, 2026-12-30. <https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/.github/MAINTAINER.md>
- [B] LMSYS (2026-11-12). SGLang Consortium. <https://www.lmsys.org/blog/2026-11-12-sglang-consortium>
- [A] LMSYS Corp., tax data for 2025. <https://projects.propublica.org/nonprofits/organizations/994817542>
- [E] TechCrunch (2026-01-21), copy. <https://finance.yahoo.com/news/sources-project-sglang-spins-radixark-232414161.html>
