# 4.4.4 智能体、网关与本地程序：五家短简介

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/profiles/04-agents-gateways-local.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/profiles/04-agents-gateways-local.md sha256:a06407d3f180feaf -->

**类型：** 短简介 4.4.4 · **核对日期：** 2026-12-31 · **问题：** 谁出售模型周围的部件：智能体工作的房间、通往许多模型的门、你自己电脑上的程序？ · **阅读时间：** 11 分钟

## 如何阅读这些简介

本页涵盖 E2B、Daytona、LiteLLM、Ollama 和 LM Studio。它们都不制作模型或芯片。每篇简介次序相同：公司、供应与价格、软件、外部证据、麻烦、我们的判断。

- *房间*（或沙箱）是一台封闭的电脑，智能体可以在里面运行代码而不伤及外部。
- *网关*是一个地址，后面站着许多模型卖家，只有一张账单和一套规则。
- *外壳*是让引擎易于使用、自己增加很少东西的程序。
- *墙*把一个房间里的程序与机器以及其他房间隔开。常用的最强一种，给每个房间自己的操作系统。这样的墙也有漏洞。2026 年，Amazon 在其免费程序 Firecracker 中关闭了三个，分别在 [1 月](https://aws.amazon.com/security/security-bulletins/2026-003-AWS/)、[4 月](https://aws.amazon.com/security/security-bulletins/2026-015-aws)和 [11 月](https://aws.amazon.com/security/security-bulletins/rss/2026-169-aws/)。据其公告，Amazon 自己的服务没有受到影响。4 月的那个由 Anthropic 报告。E2B、Daytona、Vercel 和 Cloudflare 都建立在 Firecracker 之上。对每一家各作一次检索，我们没有找到其房间是否曾受这些漏洞影响的说法。

同行中较大的公司有自己的页面：房间见 [Modal](../deep-dives/modal.md)，网关见 [OpenRouter](../deep-dives/openrouter.md)，两者兼有见 [Vercel 和 Cloudflare](03-platforms.md)。

（利益冲突说明：Anthropic 是本页作者的开发者。Insight Partners 投资了 E2B 和 [Anthropic](https://www.anthropic.com/news/series-h)。E2B 和 Daytona 为 Anthropic 的 Managed Agents 提供房间。LiteLLM、Ollama 和 LM Studio 都可以与 Claude Code 搭配使用，LM Studio 在其一个套餐中转售 Claude。）

<a id="e2b"></a>

## E2B

**公司。** 2023 年成立，位于旧金山和布拉格，独立。据其自述融资 3,800 万美元。2026 年 11 月，它的[新闻稿](https://www.financialcontent.com/article/bizwire-2026-11-5-e2b-which-gives-ai-agents-their-own-cloud-computers-passes-120-million-in-annual-recurring-revenue-with-100-inbound)标题说年化收入 1.2 亿美元，正文说 1 亿美元。据同一新闻稿，一年前是 800 万美元（等级 D）。

**供应与价格。** 为智能体的每次会话提供一台小电脑，按秒计费。两个处理器加 4 GB 内存[每小时 0.166 美元](https://docs.e2b.dev/faq/calculate-sandbox-price.md)。睡眠中的房间免费。没有 GPU。开发者用一行命令安装后，写一个调用即可。

**软件。** 每个房间都是一台有自己操作系统的虚拟机，用 Amazon 的开源程序 Firecracker 制作。代码是开源的。但自 2026 年 9 月起，现成的免费版[只能在一台机器上](https://raw.githubusercontent.com/e2b-dev/runtime/8ee0df39650f13925b7c083310c1f463324c3602/self-host.md)工作。要用更多机器，就得签合同，或由自己的团队搭建。

![图 1. 第三个十亿只用了一个月。](../../../docs/assets/charts/tools-e2b.svg)

**图 1. 第三个十亿只用了一个月。** 来源：E2B 的博文和一份新闻稿，2026 年，等级 D 和 E。指启动的房间，而不是付费的房间。

**外部证据。** 2026 年 12 月的一项[中立测试](https://aimultiple.com/ai-agent-sandbox)：典型情况下房间在 0.48 秒内启动，一项构建任务用了 97 秒，十一家卖家中第八。同时要求 100 个房间时，每个用 1.33 秒，是 Modal 的两倍（[ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti)，等级 C）。一项[对墙的研究](https://arxiv.org/abs/2606.08433)发现，28 次探测没有一次让房客得知关于主机的任何信息。

**麻烦。** 2026 年 6 月 24 日，整个服务[中断 29 分钟](https://status.e2b.dev/incidents/01KVYDD98RNPD48XQ9RREZFPN3/write-up)。1 月，一次失败的更新使新房间停止 23 分钟。其 [Python 软件包中的一个漏洞](https://intel.aikido.dev/cve/AIKIDO-2026-11070)在 4 月关闭、6 月公开，精心准备的文字可借此在房间内运行命令。

**判断。** 我们找到的房间数量最多者，使用一道对所有人免费的墙。**2027 年留意：** 现成的免费版是否重新支持第二台机器。

<a id="daytona"></a>

## Daytona

**公司。** 2023 年成立，位于旧金山，独立，约 30 人。2026 年 10 月以 10 亿美元的估值融资 6,000 万美元。创始人报告年化收入 [1 亿美元](https://www.daytona.com/blog/1m-to-100m-run-rate-in-4-quarters)，由十天的数据推算（等级 D）。据创始人自己说，60% 至 70% 来自模型训练，而不是工作中的智能体。

**供应与价格。** 使用 Linux、Windows 或 macOS 的房间，带或不带 GPU。同样的小房间，客户不指定地区时每小时 0.166 美元，[在美国 0.190 美元](https://www.daytona.com/docs/regions)，指定城市时 0.331 美元。

**软件。** 自 2026 年 11 月起，每个 Linux 房间都像 E2B 那样是一台 [Firecracker 机器](https://www.daytona.com/docs/en/sandboxes/)。在此之前，以及在较旧的平台上至今，房间是共用一个操作系统的容器。Daytona 在 2026 年 6 月[关闭了源代码](https://www.daytona.com/blog/updates/daytona-is-going-closed-source)，理由是 AI 能在公开代码中找到漏洞。它引用了 Anthropic 和 Google 的研究。

![图 2. 墙不得不更换的一年。](../../../docs/assets/svg/tools-daytona.svg)

**图 2. 墙不得不更换的一年。** 来源：Daytona 的博文和通知；CodeAnt AI，2026 年，等级 B 和 C。

**外部证据。** 在同一项中立测试中，它在 0.64 秒内启动，在 50 秒内完成构建任务，十一家中第二。同时 100 个房间时用了 1.47 秒（ComputeSDK，等级 C）。按标价，该任务在 Daytona 要 0.27 美分，在 E2B 要 0.45 美分，在 Modal 要 0.87 美分（由我们计算）。

**麻烦。** 本页最长的一份清单。一家安全公司用一个付费账户在八台机器上取得了[全部权限](https://codeant.ai/security-research/syncjack-daytona-sysbox-container-escape)。Daytona 在报告后三天内修复。11 月，一名外部人士读取了[约 600 名客户](https://status.app.daytona.io/)的存储数据，其中不到 100 例含有可用的密钥。同一页面显示，10 月至 12 月有十一条故障通知。

**判断。** 对训练运行来说又快又便宜，而这样的客户改一个词就能离开。**2027 年留意：** 对新墙的首次外部测试。

<a id="litellm"></a>

## LiteLLM

**公司。** 2023 年成立，位于旧金山，约 20 人。2026 年 12 月融资 [2,470 万美元](https://runtimewire.com/article/litellm-raises-24-7m-led-by-kleiner-perkins-to-govern-enterprise-ai-spend)，报告年化收入超过 2,500 万美元（经转述，等级 E）。

**供应与价格。** 企业在自己的服务器上运行的免费网关：一个地址，为 140 家模型卖家设置预算和规则。统一登录、记录和支持包含在年度合同中，[按请求数量](https://www.litellm.ai/pricing)定价，“从不按词元”。

**软件。** 开源，用 Python 编写，更快的 Rust 版本正在测试。开发者改一行就能更换模型。软件包三十天下载 1.326 亿次，包含机器下载。

![图 3. 一把钥匙公开放了 136 天，才有人使用它。](../../../docs/assets/svg/tools-litellm.svg)

**图 3. 一把钥匙公开放了 136 天，才有人使用它。** 来源：[LiteLLM](https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain)，2026 年 10 月，等级 C。时间为 UTC。

**外部证据。** 我们没有找到对其速度的中立测试。Okta 在自己的网站上写道，它的网关[“由 LiteLLM 驱动”](https://www.okta.com/blog/ai/okta-ai-security-unified-gateway/)。

**麻烦。** 2026 年，陌生人两次把投毒的版本放进官方软件包。3 月，一个会窃取密钥的版本在线时间，据 LiteLLM 说[约 40 分钟](https://docs.litellm.ai/blog/security-update-march-2026)，据安全公司 Snyk 说[约三小时](https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm)。10 月的事件见图 3。第一次是通过另一家公司的工具，第二次是因为自己的失误。它自己的程序也受到攻击。其中四个漏洞在美国的[已被攻击者利用的漏洞清单](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)上，于 2026 年 5 月至 11 月列入（等级 A）。第一个使人能接触到存储的密钥。

**判断。** 企业网络内部的免费标准。它的弱点就在这个想法本身，因为网关握有公司所用每个模型的钥匙。**2027 年留意：** 攻击者会不会再次进入。

<a id="ollama"></a>

## Ollama

**公司。** 出自创业孵化器 Y Combinator，2021 年，独立，约 16 人。[据其自己的博文](https://ollama.com/blog/all-aboard-open-models)融资 8,800 万美元。它宣称有超过 1,000 万名开发者，没有给出收入。

**供应与价格。** 用一条命令加载并运行开放模型的免费程序。收费的是在租来的芯片上运行同样的模型，[自 2026 年 8 月起](https://ollama.com/blog/transparent-pricing)按词元计费。其中五个的价格与厂商自己的一分不差。

**软件。** 免费且开源。Ollama 曾用一年编写自己的引擎。自 2026 年 5 月起，大多数模型又在 [llama.cpp](../../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) 上运行，即它最初使用的引擎。属于它自己的工作是模型仓库、那条命令，以及一个用于 Apple 电脑的引擎。使用 OpenAI 接口的程序只需换一个地址。

![图 4. Ollama 每四到五天跟进一次它所借用的引擎。](../../../docs/assets/charts/tools-ollama.svg)

**图 4. Ollama 每四到五天跟进一次它所借用的引擎。** 来源：Ollama 的代码历史，2026 年 5 月至 12 月，我们的统计，等级 A。5 月从 29 日算起。

**外部证据。** [Mozilla.ai](https://blog.mozilla.ai/benchmarking-local-llm-servers-llama-cpp-llamafile-lm-studio-and-ollama/)（2026 年 9 月，是一款竞争产品的制作者）在几台机器上运行同样的模型文件。在服务器芯片上的小模型，Ollama 每秒写 225 词元，原样的 llama.cpp 为 364。在大模型上两者持平。外壳给每个词增加几乎固定的时间，只有快的模型才感觉得到。

**麻烦。** 美国的缺陷数据库中有 32 条关于 Ollama 的记录，其中 16 条在 2026 年（我们的统计，等级 B）。[最严重的新缺陷](https://nvd.nist.gov/vuln/detail/CVE-2026-103663)可让精心准备的模型植入程序。

**判断。** 通往本地模型的常用之门。门后的一切在别处都是免费的。**2027 年留意：** 收入数字。

<a id="lm-studio"></a>

## LM Studio

**公司。** Element Labs，位于纽约，2022 年注册，独立。2025 年出售了 1,930 万美元的股份（申报文件，等级 A）。2025 年 7 月有九人，没有更新的数字。

**供应与价格。** 运行本地模型的桌面程序，[工作中使用也免费](https://lmstudio.ai/blog/free-for-work)。自 2026 年 7 月起有名为 Bionic 的智能体，配托管的开放模型每月 20 美元，若还包含闭源模型（其中有 Claude Opus 5.5）则为 100 美元。

**软件。** 程序是闭源的。底下运行 llama.cpp、Apple 的 MLX，以及试验中的第三个引擎 Splash。它围绕 MLX 的那一层是开源的。用户从 Hugging Face 挑选模型并聊天，或打开本地服务器。

![图 5. 舒适要付出什么代价。](../../../docs/assets/charts/tools-lmstudio.svg)

**图 5. 舒适要付出什么代价。** 来源：Mozilla.ai，2026 年 9 月，等级 B；一个用户。在 Mac 上差别是百分之几。

**外部证据。** 除图 5 外：在 Hugging Face 的[智能体测试](https://huggingface.co/spaces/harness-hub/harness-leaderboard/raw/main/CHANGELOG.md)中，它的智能体与另外四个并列第一，评分综合了结果和成本。在那里思考的是托管模型，而不是家里的电脑。

**麻烦。** 自 2026 年 10 月以来记录了六个缺陷。借助[最严重的一个](https://www.zerodayinitiative.com/advisories/ZDI-26-1121/)，陌生人不用密码就能通过网络运行程序。它已修复。

**判断。** 同类程序中最完善的，使用属于别人的引擎。**2027 年留意：** Splash 是否取代两个借来的引擎。

## 相关页面

- [4.4 三十五家公司短简介](README.md) · [4.3.16 OpenRouter（外卡）](../deep-dives/openrouter.md) · [4.3.4 Modal](../deep-dives/modal.md)
- [3.12 结构化输出与智能体运行时](../../part-3-frameworks/layers/3.12-structured-output-runtimes.md) with the comparison of eleven sellers of rooms
- [3.7 llama.cpp、ggml 与本地软件栈](../../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)

## 来源（保留原文）

- [B] AIMultiple, test of rooms for agents, December 2026. <https://aimultiple.com/ai-agent-sandbox>
- [B] Andronchik and Lokhmakov (2026-06-07). Walls of five programs. <https://arxiv.org/abs/2606.08433>
- [B] Mozilla.ai (2026-09-17). Four local programs. <https://blog.mozilla.ai/benchmarking-local-llm-servers-llama-cpp-llamafile-lm-studio-and-ollama/>
- [C] CodeAnt AI (2026-12-20). SyncJack. <https://codeant.ai/security-research/syncjack-daytona-sysbox-container-escape>
- [C] LiteLLM (2026-10-23). The attack of 21 October. <https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain>
- [D] E2B, prices and self-hosting, opened 2026-12-31. <https://docs.e2b.dev/faq/calculate-sandbox-price.md>
- Money and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
