# 4.5.2 Modal 与其他无服务器平台

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/comparisons/02-serverless-platforms.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/comparisons/02-serverless-platforms.md sha256:08b66a7d3ed1c7c9 -->

**类型：** 比较 4.5.2 · **核对日期：** 2026-12-31 · **问题：** 有些卖家只在你的程序运行时才出租芯片。实际要花多少钱，启动有多快？ · **阅读时间：** 8 分钟

## 要点

- **决定账单的，更多是等待规则，而不是芯片价格。** 同样的小活，每月从 12 美元到 770 美元不等。
- **大多数很快的数字都不是模型的启动。** 六家卖家计时的是空容器。Runpod 唤醒的是从未离开芯片的程序。在外部测试和 Runpod 自己的测试中，真正的启动要一到十分钟。Google 在 2025 年 6 月说，一个小模型是 19 秒。
- **自 2026 年 11 月起，三大云也有了。** 但没有一家以这种方式提供 H100、H200 或 B200。
- **这群创业公司正在解散。** 七家中有两家被收购，第三家的出售已达成协议。
- **十家中有四家在 2026 年下半年出过安全事件，** 另有两家的母公司也是如此。

*无服务器*的意思是：客户带来程序，卖家找到机器，在第一个请求时启动，之后停止。没有人按月租服务器。下面十家中有八家默认这样工作，AWS 要改设置之后才行。在 Northflank，我们没有找到按请求启动的功能。把它列在表里是为了比较。

（利益冲突说明：Anthropic 是本页作者的开发者。Google、Amazon 和 Microsoft 持有 Anthropic 的一部分，并向它出租算力。Anthropic 的 Managed Agents 和 Claude Science 的用户可以在 [Modal](https://claude.com/docs/claude-science/compute-providers.md) 的房间里运行自己的工作，并为此向 Modal 付费。[三位投资者](../deep-dives/modal.md)同时持有两家的股份。据新闻报道，Cerebrium 的所有者 Akamai 与 Anthropic 有合同。在 Northflank 行窃的人，寻找的东西包括客户的 Anthropic 密钥。）

## 并列比较

| 卖家 | 独立吗？ | 默认计费的等待 | 一块芯片一小时，小型和大型 | 最长的任务 |
|---|---|---|---|---|
| [Modal](../deep-dives/modal.md) | 是 | 60 秒 | L4 $0.96, H100 $5.61 | 默认 5 分钟，最长 24 小时 |
| [Runpod](../profiles/03-platforms.md) | 是 | 5 秒 | 24 GB 级 0.75 美元，H100 5.89 美元 | 默认 10 分钟，最长 7 天 |
| Beam | 是 | 180 秒 | RTX 4090 1.77 美元，H100 8.87 美元 | 无（网络请求为 10 分钟） |
| Northflank | 是 | 运行到被停止为止 | L4 $1.00, H100 $3.99 | 无 |
| Koyeb | 已同意出售给 Mistral | 300 秒 | L4 $0.70, H100 $2.50 | 无 |
| Cerebrium | 被 Akamai 收购；服务正在终止 | 10 秒 | L4 $1.02, H100 $4.72 | 12 小时 |
| Replicate | Cloudflare | 未说明 | T4 $0.81, H100 $5.49 | 30 分钟 |
| Google Cloud Run | Google | 最多 600 秒 | L4 1.42 美元（不在第二个区域预留时 1.05 美元），没有 H100 | 默认 10 分钟，带芯片时在测试版中最长 12 小时（网络请求为 60 分钟） |
| AWS Lambda | Amazon | 一台机器保持开启 | L4 1.07 美元，没有 H100 | 90 分钟（网络请求为 15 分钟） |
| Azure Container Apps | Microsoft | 300 秒 | T4 1.56 美元，没有 H100 | 由客户设定 |

价格包含大小相近的机器的处理器和内存，2026 年 12 月 31 日，`data/calc/serverless_same_machine.csv`，等级 B。T4 是更旧、更慢的芯片。规则见 `data/calc/serverless_rules.csv`，每行都有链接。

![图 1. 同样五小时的工作，十二美元或 770 美元。](../../../docs/assets/charts/sls-bill.svg)

**图 1. 同样五小时的工作，十二美元或 770 美元。** 来源：2026 年 12 月 31 日的标价和默认规则，由我们计算，`scripts/calc/serverless_bill.py`，输入为等级 B。任务：每天 20 次调用，每次加载 60 秒（假设）、工作 30 秒，使用小型芯片。

**要读小字。** Modal 的价格页写着“你永远不必为闲置资源付费”。它自己的问答则说，机器在最后一个请求之后保留 60 秒，[“这段时间我们也计费”](https://modal.com/pricing)。在大多数卖家那里，客户可以改变等待时间。在 AWS，最低值可以设为零，那样[第一个请求会被拒绝](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html)，直到机器就绪。

![图 2. 对全天运行的程序，由每小时价格决定。](../../../docs/assets/charts/sls-h100.svg)

**图 2. 对全天运行的程序，由每小时价格决定。** 来源：2026 年 12 月 31 日的价目表，大小相近的机器，`data/calc/serverless_same_machine.csv`，等级 B。Runpod 的文档写的是 4.18 美元。

## 测试怎么说

**就我们所知，没有一项外部测试涵盖全部十家，连 Modal 带芯片的启动也没有。**

![图 3. 宣传的启动与真实的启动相差几分钟。](../../../docs/assets/charts/sls-starts.svg)

**图 3. 宣传的启动与真实的启动相差几分钟。** 来源：公司页面和自己的测试（等级 C 和 D），两位外部人士的单次运行（等级 C 和 E），2025 和 2026 年，`data/calc/serverless_starts.csv`。模型和芯片各不相同。

| 什么 | 结果 | 条件 | 等级 |
|---|---|---|---|
| Runpod 的快速启动 | 对 [8 个请求中的 3 个](https://www.runpod.io/blog/benchmark-serverless-endpoint-choose-gpu)有效 | 自己的测试，小模型，距上一个请求七分钟 | C |
| Modal，从内存副本唤醒模型 | 13.8 秒，而不是 95.7 秒 | 自己的测试，超过 10,000 次启动，缺少芯片 | D |
| 供智能体使用的房间，[同时 100 个](https://www.computesdk.com/benchmarks/sandboxes/burst-tti) | Modal 0.65 秒，55 家中第 15；Beam 0.69 秒，第 17；Google 2.51 秒 | ComputeSDK 的测试，2026 年 12 月 25 日，不带芯片。它出售通往这些卖家的路由器，Google 的服务赞助其网站 | C |
| 供智能体使用的房间，[一次一个](https://aimultiple.com/ai-agent-sandbox) | Modal 0.67 秒，11 家中第 8；Northflank 6.61 秒，最后。随后同样的任务在 Modal 用了 132 秒，是所有卖家中最长的，在 Northflank 用了 73 秒 | 外部测试，2026 年 12 月 28 日 | B |

有一个流行的测试页面给出 1.8、4.2 和 6.5 秒，没有提供记录。它从 Runpod 赚取佣金。我们不使用它。

![图 4. 运行陌生人程序的人，需要坚固的墙。](../../../docs/assets/svg/sls-security.svg)

**图 4. 运行陌生人程序的人，需要坚固的墙。** 来源：卖家的通知和公开的漏洞清单，2026 年 7 月至 12 月，`data/calc/host_security.csv`。

**两家母公司也有自己的事件。** Replicate 的所有者 Cloudflare 在 9 月有一起。在 Google，有人在 [12 月 24 日和 25 日](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)从测试环境中复制了两个 Gemini 模型的代码。两份通知都没有提到 Replicate 或 Cloud Run。

## 什么任务选哪一个

| 任务 | 先看 | 因为 |
|---|---|---|
| 调用很少，小模型 | Runpod、Modal | 等待短，账单小 |
| 全天都有调用 | Koyeb，或租来的机器 | 每小时价格最低。启动快慢不重要 |
| 按秒出租的最新芯片 | Modal、Runpod、Beam | 无需合同的 B300 |
| 既需要房间又需要芯片的智能体 | Modal、Beam | 它们的房间启动速度在 55 家中排在前三分之一。但在另一项测试中，Modal 房间里的工作是十一家中最慢的 |
| 必须留在已有的云账户中 | Cloud Run、Lambda、Container Apps | 权限、网络和账单都已就位 |
| 演示一个知名的公开模型 | Replicate | 什么都不必搭建，而且公开模型的等待不计费 |

这张表是我们的解读，不是测试。单是房间的价格差别更大，每小时从 0.03 到 0.25 美元（`data/calc/serverless_sandbox_price.csv`）。有多少公司把各卖家列为供应商见 `serverless_customers.csv`：Modal 72 家，Replicate 11 家，Runpod 9 家，其余更少。

**各有一个弱点。** Modal 可能随时中断带芯片的任务。机房没有空闲芯片时，Runpod 的机器就得等。在 Beam，芯片周围的机器比芯片还贵。Koyeb 在 Mistral 旗下的前途未定。客户要为等待付多久的钱，由 Google 决定。

## 什么会改变这个答案

- 由中立方在各处用同一个模型对真实启动所做的测试。
- 三大云中有一家提供 H100、H200 或 B200。
- Koyeb 的出售完成。
- Modal 的芯片内存副本功能走出测试阶段。

## 相关页面

- [4.3.4 Modal](../deep-dives/modal.md) · [4.3.12 Anyscale](../deep-dives/anyscale.md) · [4.4.3 平台与词元卖家：六家短简介](../profiles/03-platforms.md)
- [3.11 编排与路由](../../part-3-frameworks/layers/3.11-orchestration-routing.md) · [3.12 结构化输出与智能体运行时](../../part-3-frameworks/layers/3.12-structured-output-runtimes.md)
- [4.6.7 丢掉的领先](../case-studies/07-lost-lead.md), the story of Replicate

## 来源（保留原文）

- [B] Modal, prices and questions, 31 December 2026. <https://modal.com/pricing>
- [B] AWS, how Lambda grows and shrinks with chips. <https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html>
- [C] AWS (2026-11-18). Lambda with GPUs. <https://aws.amazon.com/blogs/aws/aws-lambda-now-supports-gpu-instances-for-event-functions-on-lambda-managed-instances/>
- [C] Runpod (2026-11-24). Which chip for a serverless endpoint. <https://www.runpod.io/blog/benchmark-serverless-endpoint-choose-gpu>
- [C] Northflank (2026-10-30). Report on the break-in. <https://northflank.com/blog/incident-report-october-30-security-incident>
- [B] The public list of holes, CVE-2026-120308 in beta9. <https://api.osv.dev/v1/vulns/CVE-2026-120308>
