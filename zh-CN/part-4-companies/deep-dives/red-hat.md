# 4.3.13 Red Hat

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/red-hat.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/red-hat.md sha256:b06141d4e493d8f2 -->

**类型：** 公司深度解析 4.3.13 · **核对日期：** 2026-12-31 · **类别：** 为免费引擎提供付费照料 · **来源：** IBM 的报告、生命周期规则、经销商和云的价目表、Red Hat 自己的安全数据库、代码历史、MLPerf 表格、公司博文 · **阅读时间：** 13 分钟

## 概况

| | |
|---|---|
| 作用 | 出售对免费程序的照料：引擎 vLLM 以及把请求分散到许多机器的 llm-d 的一个经过测试、变化缓慢的版本。附带修复，以及可以打电话找的人 |
| 成立 | 1993 年。推理业务随 Neural Magic（2018 年，出自麻省理工学院）而来，2025 年 1 月收购 |
| 所有者 | IBM，自 2019 年起，价格 [340 亿美元](https://www.redhat.com/en/about/press-releases/ibm-closes-landmark-acquisition-red-hat-34-billion-defines-open-hybrid-cloud-future) |
| 收入 | 没有 AI 的数字。整个 Red Hat：2025 年 [73.27 亿美元](https://www.ibm.com/downloads/documents/us-en/15db52348fc203a4)（已确认收入，等级 A） |
| 芯片 | 客户的 |
| 结论 | **暂时的优势。** 可被照搬的产品，由值得信赖的名字出售。引擎就是免费的那个。它出售的是时间 |

（利益冲突说明：Anthropic 是本页作者的开发者。Red Hat 的所有者 IBM 自 2025 年 10 月起是 [Anthropic 的合作伙伴](https://newsroom.ibm.com/2025-10-07-2025-ibm-and-anthropic-partner-to-advance-enterprise-software-development-with-proven-security-and-governance)。在下面的价格和测试中作为对手的 NVIDIA [投资了 Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)。Red Hat 的工程师购买 Claude，自 2026 年 7 月以来他们对 vLLM 的改动有 40% 把 Claude 列为共同作者。）

## 创立故事

麻省理工学院教授 Nir Shavit 当时在绘制小鼠的大脑图谱，不会为 GPU 编程，只能用普通处理器。由此得到的教训是：只要编程得当，[“GPU 能做的，CPU 也能做”](https://www.technologyreview.com/2020/06/18/1003989/ai-deep-learning-startup-neural-magic-uses-cpu-not-gpu/)。Neural Magic 就从这里生长出来，它有一个闭源引擎，能跳过稀疏模型中的零。

ChatGPT 终结了那个计划。大语言模型需要 GPU。首席执行官 Brian Stevens [说](https://www.redhat.com/en/technically-speaking/scaling-AI-inference)：“那很艰难。”公司有 42 人，没有使用 NVIDIA 芯片的经验。它押注当时才两个月大的 vLLM。2024 年有八个月，它试图出售其闭源版本（[软件包](https://pypi.org/project/nm-vllm/)）。然后 Red Hat 收购了该公司，价格从未公布。Stevens 以前曾是 Red Hat 的技术主管。

**Red Hat 为什么收购：** 它有两个产品已经在 vLLM 上运行。我们的解读：它买下的是自家产品所依赖的人。

## 时间线

![图 1. 从用于处理器的闭源引擎，到照料一个开源引擎。](../../../docs/assets/svg/redhat-timeline.svg)

**图 1. 从用于处理器的闭源引擎，到照料一个开源引擎。** 来源：`data/milestones.csv` 和 `data/deals.csv`，2018 至 2026 年。

## 客户买的是什么

![图 2. 按芯片、按服务器或按词元。](../../../docs/assets/svg/redhat-doors.svg)

**图 2. 按芯片、按服务器或按词元。** 来源：Red Hat，[2026 年 7 月的指南](https://www.redhat.com/en/resources/ai-subscription-guide-detail)；CDW、AWS Marketplace 和 IBM Cloud，2026 年 12 月。

## 软件栈

![图 3. 在 Red Hat 自己的各层中，我们没有找到闭源的东西。](../../../docs/assets/svg/redhat-stack.svg)

**图 3. 在 Red Hat 自己的各层中，我们没有找到闭源的东西。** 来源：文档、代码和软件包，2026 年 12 月。我们只比较了 Python 文件，没有比较编译后的文件。

**我们核对了“开源”这个词。** Red Hat 构建的 vLLM 不必登录就能下载。我们把它全部 Python 文件的校验和与同号的免费版作了比较。在四个版本中，97% 至 99% 完全相同（`data/calc/redhat_build_diff.csv`）。在 3.6 版中是 [2,772 个文件的 97.3%](https://packages.redhat.com/api/pypi/public-rhai/rhoai/3.6/cuda13.0-ubi9/simple/vllm/)。那里增加的代码行大多也出现在后来的免费版本中，所以是提前采用的。

## 技术路线

| 技术 | 作用 | 它给的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 供自家工程师使用的服务 | 一周里读入的文字有 [96%](https://www.redhat.com/en/blog/serving-trillions-tokens-week-red-hat-ai) 来自缓存。一次重启之后，最慢的十分之一等了 18 秒，而不是 1.4 秒 | D |
| [2.5 KV 缓存卸载与存储分层](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | 一台服务器在普通内存中保存 2,000 万词元，在芯片上保存 275 万 | 同一博文，缺少引擎版本 | D |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 838 个带测试的现成模型 | 只有 1.1% 的下载是带零的模型，即 2018 年的想法 | A |

**有一句话要小心阅读。** IBM 的首席执行官说，llm-d 运行大模型的[“成本低 5 至 10 倍”](https://www.fool.com/earnings/call-transcripts/2026/10/21/ibm-ibm-q3-2026-earnings-call-transcript/)，没有说明以什么为标准。在 [IBM 研究院 2026 年 9 月的一篇博文](https://research.ibm.com/blog/running-open-models-on-h100-gpus-with-llmd)中，标准是购买词元的价格，而不是另一个引擎。

## 公司背后的洞见

**一层覆盖所有芯片，就像 Linux 曾是覆盖所有电脑的一层。** 这是它的宣传。Red Hat 真正出售的是时间（我们的解读）。

![图 4. 免费版本只活两周。银行不能那么频繁地更换引擎。](../../../docs/assets/charts/redhat-time.svg)

**图 4. 免费版本只活两周。银行不能那么频繁地更换引擎。** 来源：[Red Hat 的规则](https://access.redhat.com/support/policy/updates/rhaii)、[NVIDIA 的规则](https://docs.nvidia.com/ai-enterprise/lifecycle/latest/application-software.html)，以及 vLLM 2026 年的发布日期（中间值，我们的统计）。

平静的代价是陈旧。在八个版本首次发售时，里面的 vLLM 已有 25 至 67 天历史（`data/calc/redhat_lag.csv`）。2026 年 12 月 31 日，它的普通线使用 vLLM 0.31.0，快速线使用 0.33.0，而免费版已是 0.36.0。

**而且平静不等于安全。** Red Hat 把 vLLM 自身代码中的 52 个安全漏洞评为重要或严重（`data/calc/vllm_holes_redhat.csv`）。其中 42 个有修复版本。同一软件包中其他程序的漏洞没有计入。

![图 5. 一半的修复用了 40 天或更久。](../../../docs/assets/charts/redhat-repairs.svg)

**图 5. 一半的修复用了 40 天或更久。** 来源：Red Hat 的[安全数据库](https://access.redhat.com/hydra/rest/securitydata/cve.json?package=vllm&per_page=1000)（链接只显示最新条目）和容器目录，2025 年 8 月至 2026 年 12 月，我们的统计，等级 A。

免费项目通常在漏洞公开之前，就已在新版本中包含修复。对十个已修复的、能让陌生人运行程序的漏洞，中间值是 23 天。

## 对开源的贡献

它在 vLLM 中占 62 个席位中的 12 个，11 位负责人中的 4 位，以及裁决争端的五个席位中的一个。它还有 llm-d 三位负责人中的一位。LLM Compressor 和 KServe 的改动约有一半由它编写。

![图 6. 到 2026 年 6 月为止，它的人对 vLLM 的改动最多。此后排第四。](../../../docs/assets/charts/redhat-share.svg)

**图 6. 到 2026 年 6 月为止，它的人对 vLLM 的改动最多。此后排第四。** 来源：vLLM 的历史，2025 年 1 月至 2026 年 12 月，凡最后一个公司邮箱地址属于该公司的人，其全部改动都计入，我们的统计，等级 A。

它的开发者页面仍称 Red Hat 是[“最大的企业贡献者”](https://developers.redhat.com/articles/2026/10/14/vllm-vs-sglang-choosing-the-right-inference-engine-for-your-workload)。按我们对改动的统计，到夏天为止都是如此。按人数则只在 2025 年上半年成立。一位知名工程师 Nick Hill 去了 [Inferact](inferact.md)。

## 独立的性能证据

**对实际出售的产品，我们没有找到。** Red Hat 以 vLLM 参加公开竞赛 MLPerf，在那里由对手核查结果。两轮中的第一轮，用的是我们在任何产品中都没有找到的版本。第二轮用的是 vLLM 0.24.0，与产品 3.5 版相同。

![图 7. 所有问题都已备好时领先，有人在等时落后或持平。](../../../docs/assets/charts/redhat-duels.svg)

**图 7. 所有问题都已备好时领先，有人在等时落后或持平。** 来源：MLPerf Inference [6.0](https://raw.githubusercontent.com/mlcommons/inference_results_v6.0/main/summary_results.json) 和 [6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv)，2026 年，gpt-oss-120b，按每块芯片计，由我们相除，等级 A。数值格式不同。另外四对使用其他模型的结果在 0.99 至 1.02 之间，对手都是 vLLM 或未写明的引擎。

它[自己的博文](https://www.redhat.com/en/blog/red-hat-ai-tops-mlperf-inference-v60-vllm-qwen3-vl-whisper-and-gpt-oss-120b)把 0.82 背后的测试称为“强劲的结果”，却没有说有一个对手多做了 22%。[产品页面](https://www.redhat.com/en/products/ai/inference)仍承诺“吞吐量比竞争对手高 24x”。脚注指向 vLLM 在 2023 年 6 月的第一篇博文。

## 客户案例

**Ziraat Teknoloji，一家土耳其银行的计算机公司。** 其经理在 Red Hat 的新闻稿中[说](https://www.redhat.com/en/about/press-releases/red-hat-brings-autonomous-ai-agents-under-enterprise-control-red-hat-ai-36)，它在自有机房中“从每天 3 亿词元增至超过 70 亿”，并且“推理快 1.5x”。1,200 名开发者和分析师在使用。该银行每天有 2,500 万用户（等级 D）。

- 7,000 / 300 = 23 倍。
- 70 亿 / 1,200 = 每人每天 580 万词元，如果全部出自这些人。原文没有这样说。
- 70 亿 / 86,400 秒 = 每秒 81,000 词元，平摊到全天。

**580 万说得通吗？** 只有在编程智能体一再发送同样文字的情况下才说得通（我们的解读）。在 Red Hat 自己那里，96% 的文字来自缓存。缺少模型、芯片、缓存比例、1.5 倍的比较标准和账单。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | Ziraat Teknoloji、空中客车直升机公司、土耳其航空、阿根廷的 ARSAT，全部出自 Red Hat 自己的材料 |
| 免费 llm-d 的用户，不是客户 | Cohere、DigitalOcean、JetBrains、Mistral |

我们没有找到任何人提到该推理产品、其价格或其芯片。

## 定价

Red Hat 不公布价格。经销商和云会公布。

![图 8. 比 NVIDIA 便宜：按年只要其 1.8 分之一，按小时只要其 1.3 至 20 分之一，套餐各不相同。](../../../docs/assets/charts/redhat-price.svg)

**图 8. 比 NVIDIA 便宜：按年只要其 1.8 分之一，按小时只要其 1.3 至 20 分之一，套餐各不相同。** 来源：AWS Marketplace、[CDW](https://www.cdw.com/product/red-hat-ai-inference-server-premium-subscription-1-year-1-physical-vi/8441002) 和 [NVIDIA 的价目表](https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing/)，2026 年 12 月，由我们相除，`data/calc/support_prices.csv`。

在 Amazon 带八块 H100 的机器上，每芯片每小时 6.88 美元，这种照料另加 1% 至 11%。价目表也在引导买家。按一家[日本经销商](https://redhat.sios.jp/price_list)的价格，照料八块芯片，在 Red Hat 的 Linux 上每年 320 万日元，在它的 Kubernetes 上 890 万日元，包含一切的完整套餐则是 600 万日元（`data/calc/redhat_server_of_8.csv`，2026 年 12 月，等级 A）。所以想要 Kubernetes 的人最终会选完整套餐。在 IBM Cloud 上，同样的软件用来出售词元：gpt-oss-120b 读取 0.10 美元，写出 0.45 美元。

## 收入

| 说法，整个 Red Hat | 类型 | 出自 | 等级 |
|---|---|---|---|
| 2023、2024 和 2025 年分别为 58.27 亿、64.9 亿、73.27 亿美元 | 已确认 | IBM 年度报告 | A |
| 2026 年第三季度 20.86 亿美元 | 已确认 | [IBM 季度报告](https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000095/ibm-20260930.htm) | A |

AI 方面没有数字，也没有客户数和员工数。

## 算力

芯片由客户带来。承诺是“任何模型，任何加速器”。[目录](https://catalog.redhat.com/api/containers/v1/repositories?filter=repository=regex=.*rhaii.*)更谨慎：正式出售的有 NVIDIA、AMD、普通处理器和 IBM 的芯片。Google、Intel 和 Amazon 的芯片是预览，Amazon 的构建里是 2026 年 2 月的 vLLM（`data/calc/redhat_chips.csv`）。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Red Hat |
|---|---|---|
| 免费的项目 | 一切都有，而且更新 | 有人可以打电话找，以及一个固定不动的版本 |
| [NVIDIA](nvidia.md) | 同样的 vLLM 0.31.0，冻结九个月 | 其他厂商的芯片，价格更低 |
| [Inferact](inferact.md) | 领导引擎的人 | Linux、平台和合同由一家包办 |

**麻烦。** 这个值得信赖的名字遭遇过两次入侵。2025 年 9 月，陌生人从其咨询部门存放客户项目文件的一台服务器上[复制了数据](https://www.redhat.com/en/blog/security-update-incident-related-red-hat-consulting-gitlab-instance)。Red Hat 在 10 月 2 日告知公众。日产后来说，其中有[约 21,000 名自家客户](https://www.theregister.com/2025/12/23/21k_nissan_customers_data_stolen/)的数据（新闻报道，等级 E）。2026 年 5 月，攻击者利用一位开发者的账户，把[恶意代码](https://access.redhat.com/security/vulnerabilities/RHSB-2026-006)放进其网页控制台的公开软件包。Red Hat 说，其中没有一个属于产品。

它的平台 OpenShift AI 也有满分 10 分中 9.9 分的漏洞：[2025 年 9 月一个](https://access.redhat.com/security/cve/CVE-2025-10725)，[2026 年 12 月两个](https://access.redhat.com/security/cve/CVE-2026-134857)。凭借它们，任何有登录权限的用户都可能成为机器的主人。

## 优势检验

![图 9. 有信任、资金和在开源中的发言权，但速度上没有领先。](../../../docs/assets/charts/red-hat-advantage.svg)

**图 9. 有信任、资金和在开源中的发言权，但速度上没有领先。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 与 NVIDIA 的引擎持平，比免费版更旧 |
| 流程锁定 | 2 | 18 个月的平静，与其平台绑定；离开时不必重写代码 |
| 对开源的影响力 | 3 | 席位多，五票中的一票，份额在缩小 |
| 获取芯片的能力 | 1 | 只有客户的芯片 |
| 客户关系 | 3 | 大公司在 Red Hat 自己的材料中发言；一家给出数字 |
| 独有的工作负载数据 | 1 | 只有自己的工程师 |
| 人才 | 3 | vLLM 的四位负责人；失去了一位知名人物 |
| 中立性 | 4 | 四种芯片正式出售，三种为预览 |
| 融资能力 | 4 | IBM 付钱并做决定 |

**资金充足的对手能在 12 个月内照搬吗？** NVIDIA 已经在为同一版本出售同样的照料。银行和航空公司的信任则需要更久。

**结论：暂时的优势。** 可被照搬的产品，由值得信赖的名字出售。它不需要速度上的领先。它需要的是害怕变化甚于害怕旧软件的客户。

## 看多与看空

**看多。** 又一个 Linux。不能把数据送出去的人，需要一个固定不动的引擎、修理它的人，以及合同上的一个名字。

**看空。** 没有人非付钱不可。引擎就是免费的那个，主要开发者可以离开，修复比免费版晚几周。

**能一锤定音的事实：** IBM 像对 OpenShift 那样，公布 Red Hat AI 的年度数字。或者 vLLM 自己开始照料旧版本，那样 Red Hat 出售的主要东西就成了免费的。

半导体行业最接近的类比是车用芯片：冻结、经过测试、承诺供应多年，而手机用的是新的。这个类比不成立之处在于，装在车上的芯片无法修复，而它可以。

## 相关页面

- [3.1 vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) · [3.5 llm-d 与基于 Kubernetes 的服务](../../part-3-frameworks/deep-dives/3.05-llm-d.md)
- [4.3.7 Inferact（vLLM）](inferact.md) · [4.5.3 vLLM 与 Inferact，SGLang 与 RadixArk](../comparisons/03-inferact-radixark.md)
- [4.6.2 把开源引擎变成一家公司](../case-studies/02-open-source-to-company.md)

## 来源（保留原文）

- [A] IBM, annual report for 2025. <https://www.ibm.com/downloads/documents/us-en/15db52348fc203a4>
- [A] Red Hat, security data for vLLM, 31 December 2026. <https://access.redhat.com/hydra/rest/securitydata/cve.json?package=vllm&per_page=1000>
- [A] MLCommons, MLPerf Inference 6.0 and 6.1. <https://github.com/mlcommons/inference_results_v6.1>
- [C] Red Hat, bulletins on the break-ins (2025-10-02 and 2026-06-01). <https://www.redhat.com/en/blog/security-update-incident-related-red-hat-consulting-gitlab-instance>, <https://access.redhat.com/security/vulnerabilities/RHSB-2026-006>
- [B] Red Hat, life cycle of its inference product. <https://access.redhat.com/support/policy/updates/rhaii>
- [C] MIT Technology Review (2020-06-18). Neural Magic. <https://www.technologyreview.com/2020/06/18/1003989/ai-deep-learning-startup-neural-magic-uses-cpu-not-gpu/>
- [D] Red Hat (2026-12-22). Its own service. <https://www.redhat.com/en/blog/serving-trillions-tokens-week-red-hat-ai>
