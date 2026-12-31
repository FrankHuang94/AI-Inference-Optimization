# 4.3.2 Fireworks AI

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/fireworks-ai.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/fireworks-ai.md sha256:1d2c30278a263680 -->

**类型：** 公司深度解析 4.3.2 · **核对日期：** 2026-12-31 · **类别：** 推理云 · **来源：** 公司博文和文档、客户自己的博文、供应商的 SEC 申报文件、一份法庭档案、五项外部测试 · **阅读时间：** 16 分钟

## 概况

| | |
|---|---|
| 作用 | 在租来的芯片上为企业运行开放 AI 模型，并用客户自己的数据训练它们 |
| 成立 | 2022 年 9 月，由七位来自 Meta 和 Google 的人创立 |
| 最近一轮融资 | D 轮，15.05 亿美元，投后估值 175 亿美元，[2026 年 7 月完成](https://www.orrick.com/News/2026/07/Fireworks-AI-Closes-Over-1-5-Billion-in-Series-D-Funding)（等级 D） |
| 收入 | 年化收入超过 10 亿美元，2026 年 7 月，据其自述。没有更新的数字。见[收入](#revenue) |
| 芯片 | 到 2026 年底为租用；计划自 2027 年 1 月起自有一部分 |
| 结论 | **暂时的优势。** 引擎快，团队少见。一个月内发现两次入侵，两家知名客户离开 |

（利益冲突说明：Anthropic 是本页作者的开发者。Fireworks 把开放模型作为比 Anthropic 的 Claude 更便宜的选择来出售，并把一部分工作转给 Claude。Lightspeed、Sequoia、Insight、Menlo、Bessemer 和 NVIDIA [对两家都有投资](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，[T. Rowe Price](https://www.anthropic.com/news/series-h)、[安大略省教师退休金计划](https://www.anthropic.com/news/anthropic-raises-series-f-at-usd183b-post-money-valuation)和 [AMD](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) 也是如此。图 8 所述的入侵中，有一个假冒的 Anthropic Claude Code 插件。）

## 创立故事

Lin Qiao 曾在 Meta 领导[超过 300 名工程师](https://twimlai.com/network/lin-qiao)开发 PyTorch，即编写大多数 AI 模型所用的免费工具包。三位联合创始人 Dmytro Dzhulgakov、James Reed 和 Dmytro Ivchenko 在[其维护者名单](https://raw.githubusercontent.com/pytorch/pytorch/v2.0.0/docs/source/community/persons_of_interest.rst)上。Reed 是 [torch.fx](https://arxiv.org/abs/2112.08429) 的第一作者，它把模型变成工具可以修改的图。公司喜欢用“PyTorch 背后的团队”这个说法。他们运营并维护过它。七人中没有一位是[首次介绍它的论文](https://arxiv.org/abs/1912.01703)的作者。

据 Qiao 说，[最初的计划](https://www.latent.space/p/fireworks)是面向各类模型的“PyTorch 云”。起步两个月后，ChatGPT 问世。客户要的是语言模型，创始人就从那里开始。七人至今都还在。

## 时间线

![图 1. 四年上升，一个糟糕的秋天。](../../../docs/assets/svg/fireworks-timeline.svg)

**图 1. 四年上升，一个糟糕的秋天。** 来源：公司博文、其律师事务所和客户的博文，2022 至 2026 年，见 `data/milestones.csv`。

![图 2. 两个夏天之间，估值涨到 32 倍。](../../../docs/assets/charts/fireworks-value.svg)

**图 2. 两个夏天之间，估值涨到 32 倍。** 来源：`data/funding.csv`，2024 至 2026 年。[2026 年 12 月有报道](https://augment.market/pulse/fireworks-tender-175b-talks-32b)称，在入侵之后，正以约 320 亿美元的估值洽谈（等级 E）。我们没有找到完成的消息。

## 客户买的是什么

![图 3. 店铺从引擎扩展到路由软件。](../../../docs/assets/svg/fireworks-doors.svg)

**图 3. 店铺从引擎扩展到路由软件。** 来源：Fireworks 价格页和文档，2026 年 12 月。

Fireworks 像航空公司那样，按耐心给客户分类：

![图 4. 同一个答案，现在要 4.80 美元，晚点要 0.30 美元。](../../../docs/assets/charts/fireworks-tiers.svg)

**图 4. 同一个答案，现在要 4.80 美元，晚点要 0.30 美元。** 来源：Fireworks 文档，2026 年 12 月 30 日。

少了一种产品，即便宜的[批量服务](https://docs.fireworks.ai/guides/batch-inference)。Fireworks 称它已暂停。它不再接受新任务，文档把用户引向另一种产品。

## 软件栈

![图 5. 与 Baseten 不同，Fireworks 的引擎是自己写的。](../../../docs/assets/svg/fireworks-stack.svg)

**图 5. 与 Baseten 不同，Fireworks 的引擎是自己写的。** 来源：Fireworks 的博文，2024 至 2026 年；IREN 的申报文件；CNBC，2026 年 7 月。

它的主页把自己的引擎与“包装 vLLM 的供应商”相对照。我们没有找到其共享服务使用开源引擎的说法。

## 技术路线

| 技术 | 自称做什么 | 自报数字 | 等级 |
|---|---|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 自己编写注意力内核，即在芯片上完成运算的小程序 | 2024 年 1 月为 [vLLM 的 4 倍](https://fireworks.ai/research/fireattention-fp8-llm-quantization)。其中一半来自更小的数字格式 | D |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 复用以前读过的文字 | [95% 的提示词词元](https://fireworks.ai/blog/ultra-fast-now-generally-available)，2026 年 12 月 | D |
| [2.6 量化与数值格式](../../part-2-techniques/cards/2.06-quantization.md) | 为每个模型混合使用 4、8 和 16 位 | [一项检查答案是否改变的测试](https://docs.fireworks.ai/models/model-quality.md)；没有列出每个模型的格式 | B |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 用客户的文字训练猜测器，即为后续词语写草稿的小模型 | 一位客户：猜对 76% 时速度为 [2 倍](https://fireworks.ai/blog/fireoptimizer-adaptive-speculative-decoding)，猜对 29% 时反而*慢* 1.5 倍 | D |
| [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md) | 由智能体提出、测试并交付引擎改动 | 没有给出 | D |

描述得最清楚的结果是超快模式：每秒约 1,200 词元对 250，价格是四倍。在智能体的循环中，收益缩小了。等待模型的时间从 14.8 分钟降到 6.0 分钟，即 2.5 倍。智能体得到的是许多短答案，而每个答案第一个词之前的等待只缩短到 1.4 分之一（公司测试，等级 D）。

## 公司背后的洞见

**一种尺寸只适合一个人。** 数值格式、芯片布局和猜测器的最佳组合，因客户而异。Fireworks 出售的就是对它的搜索。商业的那一半较新：公司应当拥有一个用自己数据训练的小模型，而不是租用通用的模型。Qiao 说，AI 账单增长快过收入的初创公司，可能会[“一路扩张到破产”](https://fortune.com/2026/12/09/fireworks-ai-lin-qiao-scale-into-bankruptcy-hacked-twice-notion-cursor/)。

## 对开源的贡献

引擎是闭源的。2026 年，出自它邮箱地址的提交，在 vLLM、SGLang、TensorRT-LLM 和 Dynamo 中合计五次（`data/calc/company_commits.csv`）。它的公开成果是一本示例集、一个测试库，以及自 2026 年 7 月起针对一个模型的[一个内核](https://github.com/fw-ai/minimax-kernels)。博文感谢 Claude Code 和 Cursor 的帮助。

## 独立的性能证据

![图 6. 快速档的速度排第二或第三。三个中有两个是所有报价里最贵的。](../../../docs/assets/charts/fireworks-ranks.svg)

**图 6. 快速档的速度排第二或第三。三个中有两个是所有报价里最贵的。** 来源：[Artificial Analysis](https://artificialanalysis.ai/providers/fireworks)，2026 年 12 月 30 日；名次由我们统计，等级 B。

另外四项外部测试，在全部五家托管商的页面上以同样方式列出（`data/calc/outside_tests.csv`）：

| 测试 | Fireworks | 本库另外四家托管商（有测试时） |
|---|---|---|
| [Openbenchmarks](https://openbenchmarks.com/inference)，2026 年 9 月：向 GLM-5.3-Flash 的十家卖家提出 600 个简单问题（B；该网站也向供应商出售测试） | 典型答案 1.95 秒，十家中最后；最慢的 1% 为 10.5 秒，第六；99.5% 正确，没有失败 | 0.33 至 1.83 秒和 3.2 至 17 秒；95.5% 至 99.3% 正确，最多 4% 失败 |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep)，2025 年 12 月：难题，四个模型上的六项测试（B） | 自家服务：落后最好的卖家 0.4 至 3.5 分。通过市场平台，三项测试中落后 1.8 至 5.4 分，另外三项落后 **11、21 和 72** 分，主要是因为答案根本没有返回 | 0 至 6.8 分；没有 Modal。约 4 分以下的差别[意义不大](../../part-2-techniques/case-studies/10-same-model-different-answers.md) |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md)，2025 年 11 月：以正确格式向工具发出指令，两个 Kimi 模型（C；原样下载的免费引擎 SGLang 和 vLLM：在较旧的模型上 73% 和 76%，在较新的上 96% 和 87%） | 100% 和 100% | 72% 至 100%；没有 Modal |
| [月之暗面](https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/28399351e21dfb5ed94d509c7fb1874b1fea7d20/README.md)，2026 年底，Kimi K3.1 Pro：工具，以及 113 项编程任务（C；厂商自己：97.2% 和 75.5%） | 98.6%，以及 75.4% | 98.0% 至 100%，以及 73.5% 至 76.4%；没有 DeepInfra |

月之暗面是这些模型的厂商。它提前把 Kimi K3 的权重交给 [Baseten](https://www.baseten.co/blog/how-to-build-a-day-zero-api-for-kimi-k3/)，[Fireworks](https://fireworks.ai/models/kimi.md)、[Together](https://www.together.ai/blog/together-ai-announces-strategic-partnership-with-moonshot-ai-to-natively-serve-kimi-models) 和 [Modal](https://modal.com/blog/kimi-k3-by-moonshot-now-available-on-modal) 自称是它的伙伴。在它的编程测试中，全部十一个结果相差约在三项任务以内，所以次序说明不了什么。

**可靠性。** [状态页](https://status.fireworks.ai/history)显示，2026 年 10 月至 12 月 30 日有 189 条故障通知，大多是某一个模型变慢约 14 分钟。对手按别的规则发布，所以这个数字不能比较（`data/calc/status_pages.csv`）。

## 客户案例

**Faros AI，2026 年 7 月。** Faros 出售衡量软件团队的工具。它有五天把自家工程师的 Claude Code 请求发给 Fireworks 上的开放模型 GLM 5.2。它[公布了](https://www.faros.ai/blog/glm-5-2-claude-code-routing-pilot)金额和次数，没有公布词元数，并事先定下规则：至少便宜 40%。

![图 7. 单是两份价目表的差距，就会带来这样的节省。](../../../docs/assets/charts/fireworks-faros.svg)

**图 7. 单是两份价目表的差距，就会带来这样的节省。** 来源：Faros AI，2026 年 8 月 11 日，等级 C；`data/prices.csv`。

**核对算术。** 225.04 美元 ÷ 7,015 个请求是 0.032 美元。1,572.52 美元 ÷ 10,756 是 0.146 美元。即少 78%。单看标价，预测是 3.6 至 5.7 倍。实测的 4.6 介于其间。但这两周并不相同。Opus 是三周前测量的，人和任务都不同，Faros 自己也说这个比较只能看个方向。

**另一个教训。** GLM 5.2 不能读图片。所以 13% 的答案仍来自 Opus，4% 的会话在衔接处中断。28 人中有十六人回答了调查，其中十二人确定用过 GLM。他们对质量打分的中间值是 7 分中的 4 分，与平时相比不好也不坏。Faros 还是暂停了推广。八周后，Fireworks 把 GLM 5.2 从共享服务中下架。它的后继者价格相同，只有缓存文字贵 86%。

<a id="customers"></a>

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [GitHub](https://docs.github.com/en/copilot/reference/ai-models/model-hosting)、[GitLab](https://runbooks.gitlab.com/ai-gateway/code-suggestions/)、[Harvey](https://www.harvey.ai/blog/post-training-update-harvey-tenet)、[Vercel](https://vercel.com/blog/v0-composite-model-family) |
| 列在客户法律文件所附的供应商名单中 | 在[一份索引](https://thirdpartyindex.com/vendors/fireworks)中有 85 家公司，2026 年 12 月 30 日，其中有 GitHub、GitLab、Harvey 和 Shopify |
| 自己的说法，已离开或存疑 | [Cursor](https://cursor.com/blog/security-incident-update)、[Notion](https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor)；[Ramp](https://trust.ramp.com) 暂停了一部分。Uber [切断了 Fireworks 对其数据的访问](https://www.theregister.com/security/2026/11/17/hackers-smash-n-grab-ai-vendor-take-off-with-license-data-of-uber-drivers/5310464)；是否仍是客户不清楚 |
| 有数字的联合案例 | [Juicebox、Genspark、Heidi](https://fireworks.ai/customers) 等 |
| 仅其网站上的标志 | [三星、DoorDash](https://fireworks.ai/) |

**2026 年秋天发生了什么：**

![图 8. 约两周内，两家知名客户离开。](../../../docs/assets/svg/fireworks-breakins.svg)

**图 8. 约两周内，两家知名客户离开。** 来源：[Fireworks 的公告](https://fireworks.ai/security/bulletins)、Cursor、Notion、The Register 和一份[法庭档案](https://www.classaction.org/media/uber-complaint.pdf)，2026 年 10 月和 11 月。

据它自己的[公告](https://fireworks.ai/security/bulletins)，在第二次入侵中，所有客户的账户和账单数据被取走，少数客户的数据集、模型或密钥也被取走。客户 Uber 报告说，149,346 人的数据被取走，其中有驾照图像。Fireworks 称两起事件都已得到控制。它在 11 月 9 日写道，到目前为止没有发现对推理本身的影响。它的第一份公告说没有看到模型或数据集被访问的迹象，后两份不得不更正这一点。

Notion 一夜之间切断了连接。Cursor 到 11 月 13 日已全部搬走，没有说明是哪一天。它称搬走是预防措施。入侵可能不是唯一的原因（我们的解读）：自 8 月起，Cursor 属于 SpaceX，它[写道](https://thenextweb.com/news/spacex-cursor-acquisition-completed-gpu-fleet)可以使用“世界上最大的 GPU 机群”。CNBC 在 7 月写道，截至 2025 年，Fireworks [约一半](https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html)的收入来自 Cursor（等级 E）。Qiao 在那里说，公司到那时已经多元化得多。12 月被问到失去的客户时，Qiao [没有给出数字](https://fortune.com/2026/12/09/fireworks-ai-lin-qiao-scale-into-bankruptcy-hacked-twice-notion-cursor/)，并说有些客户此后与它一起增长。

## 定价

在我们比较的四家卖家中，它的专用芯片最贵，B300 与 Baseten 持平。一块 H100 每小时 8.00 美元，Baseten 为 6.50 美元，Together 为 5.49 美元，Modal 为 4.29 美元（处理器和内存另外计费）。2026 年 9 月 1 日，Fireworks 把 [GPU 价格提高了](https://www.usagepricing.com/blueprint/activity/fireworks-ai-2026-08-12-gpu-price-increase) 11% 至 30%（等级 E）。如今一小时 H100 比 2024 年 6 月还贵。

词元价格大多与模型厂商相同。对智能体来说，有一栏起决定作用，因为它们的输入有十分之九是缓存的：

| GLM-5.3，每百万词元 | 输入 | 缓存输入 | 输出 |
|---|---|---|---|
| Fireworks | $1.40 | $0.26 | $4.40 |
| Baseten | $1.40 | $0.14 | $4.40 |

| DeepSeek V4.1 Flash 1214（12 月 14 日版本），每百万词元 | 输入 | 缓存输入 | 输出 |
|---|---|---|---|
| Fireworks | $0.15 | $0.003 | $0.60 |
| Baseten | $0.25 | $0.005 | $1.00 |

所以取决于模型。90% 为缓存时，GLM-5.3 的一百万输入词元在 Fireworks 要 0.37 美元，在 Baseten 要 0.27 美元。DeepSeek 的则是 1.8 和 3.0 美分（`data/prices.csv`，2026 年 12 月 30 日）。

<a id="revenue"></a>

## 收入

![图 9. 最后一个数字早于入侵的消息。](../../../docs/assets/charts/fireworks-revenue.svg)

**图 9. 最后一个数字早于入侵的消息。** 来源：`data/revenue.csv`，2024 至 2026 年。

每个数字都是年化收入，即把最近一个月放大。没有一个经过审计。7 月的新闻稿说自上一轮以来“增长 5 倍”。从那一轮的 2.8 亿美元到 10 亿美元是 3.6 倍；五倍则与 2025 年 7 月的一个[新闻报道数字](https://latent.space/wiki/companies/fireworks/)相符。利润率和利润没有披露。

## 算力

Fireworks 从[超过 20 家供应商](https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html)租用。[IREN](https://www.sec.gov/Archives/edgar/data/1878848/000187884825000079/q1fy26resultspressreleas.htm) 在申报文件中提到它（等级 A），没有写金额。它的 27 个地区中有 4 个运行 AMD 芯片。

**一份合同说明了市场有多紧张。** 2026 年 10 月，达拉斯的一家供应商[宣布](https://www.sec.gov/Archives/edgar/data/1690080/000121390026112303/ea030957801ex99-1.htm)提供 96 台服务器，为期 36 个月，价值约 9,440 万美元。按每台服务器八块芯片计，B300 每小时是 4.68 美元，接近 Baseten 的 4.52 美元。十六天后，双方同意取消交易。该供应商[写道](https://ir.forum-markets.com/financials/sec-filings/content/0001213900-26-119911/ea0311819-10q_forum.htm)，回报已不再足够（等级 A）。它在那里没有点名 Fireworks；我们是按金额和日期把两份文件对上的。

**下一步：自有。** 12 月 24 日的一则[招聘启事](https://jobs.ashbyhq.com/fireworks/b04aeb44-a1f4-4851-8637-f84c95f3b744)说，自 2027 年 1 月起“我们将拥有 GPU”。贷款方接受芯片作为抵押，而 Fireworks 如今用自有资金预付每份合同的约 30%。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Fireworks |
|---|---|---|
| [Baseten](baseten.md) | GLM 模型的缓存文字更便宜；H100 和 B200 更便宜；亲自动手的工程师 | 自己的引擎；训练和路由在一处 |
| [Together AI](together-ai.md) | 芯片更便宜；自己的研究 | 在几个模型上有更快的档位 |
| [DeepInfra](deepinfra.md) | 输出词元最多便宜 75%，视模型而定 | 多种速度档位；协助训练 |
| 大型云 | 已有的合同和数据 | 开放模型更多。它也[在 Microsoft Foundry 中](https://fireworks.ai/blog/fireworks-microsoft-foundry)出售 |

**离开很容易。** Fireworks 宣传说，加入只需一个新地址和一把新密钥。离开也是如此。GitLab 已经把代码补全按 75 比 25 分给 Fireworks 和 Google。

## 优势检验

![图 10. 人才强，芯片厂商不止一家，但没有锁。](../../../docs/assets/charts/fireworks-advantage.svg)

**图 10. 人才强，芯片厂商不止一家，但没有锁。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 2 | 快速档靠近前列，标准档落后 |
| 流程锁定 | 2 | 主要产品使用标准接口。Notion 一夜之间离开，Cursor 在几周内离开 |
| 对开源的影响力 | 2 | 有自己的小工具；没有主要引擎 |
| 获取芯片的能力 | 3 | 供应商多、合同长，全部是租的 |
| 客户关系 | 3 | Harvey 和 Vercel 描述了共同的工作，GitHub 和 GitLab 称它为托管商。因 Cursor 和 Notion 在入侵后离开，少一分 |
| 独有的工作负载数据 | 2 | 从客户的文字中学习，默认不存储 |
| 人才 | 4 | 三位 PyTorch 维护者，其中一位是 torch.fx 的第一作者；没有创始人离开 |
| 中立性 | 4 | 自 2024 年起正式使用 AMD 的芯片 |
| 融资能力 | 3 | 15 亿美元已到位；对手的融资同样多 |

**资金充足的对手能在 12 个月内照搬吗？** 引擎大体上可以。开源引擎已很接近，AI 系统也在编写内核，Fireworks 也不例外。团队和 20 份供应合同则需要更久。

**结论：暂时的。** Fireworks 做得好的，别人做得几乎一样好。信任破裂时，客户有别处可去。

## 看多与看空

**看多。** 企业把通用的闭源模型换成自己的小模型。Fireworks 训练、服务并路由它们，每一步都赚钱。GitHub、GitLab 和 Harvey 仍在提到它。

**看空。** 客户交出数据和模型，所以信任是产品的一部分。它破裂了两次。词元价格下跌，而 Fireworks 正开始以高价赊购芯片。

**能一锤定音的事实：** 下一个不含 Cursor 的收入数字。

半导体行业最接近的类比是也为客户做设计的代工厂。别人把设计托付给它的信任，是它的经营许可。这个类比在时间上不成立：把芯片搬到新的代工厂要一年以上，搬一个模型只要几天。

## 相关页面

- [4.3.1 Baseten](baseten.md), [4.3.3 Together AI](together-ai.md), [4.3.6 DeepInfra](deepinfra.md)
- [2.19.4 Cursor 与 Fireworks：旧文件就是猜测](../../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md)
- [2.19.10 同一个模型，不同的答案](../../part-2-techniques/case-studies/10-same-model-different-answers.md)，对各卖家的一项测试

## 来源（保留原文）

- [C] Fireworks AI. Security bulletins of October and of 9 and 17 November 2026. <https://fireworks.ai/security/bulletins>
- [C] Cursor (2026-11-13). <https://cursor.com/blog/security-incident-update>
- [C] Notion (November 2026). <https://www.notion.com/security/advisories/security-incident-involving-a-third-party-ai-vendor>
- [D] Fireworks AI (2026-07-16). Series D. <https://fireworks.ai/news/fireworks-raises-1-5-billion-series-d>
- [D] Orrick (2026-07-23). Closing of the Series D. <https://www.orrick.com/News/2026/07/Fireworks-AI-Closes-Over-1-5-Billion-in-Series-D-Funding>
- [A] Forum Markets, exhibit of October and 10-Q of 13 November 2026. <https://ir.forum-markets.com/financials/sec-filings/content/0001213900-26-119911/ea0311819-10q_forum.htm>
- [C] Faros AI (2026-08-11). <https://www.faros.ai/blog/glm-5-2-claude-code-routing-pilot>
- [B] Artificial Analysis and Openbenchmarks, opened 2026-12-30. <https://artificialanalysis.ai/providers/fireworks>
- [B] Fireworks AI documentation and price tables, opened 2026-12-30. <https://docs.fireworks.ai/serverless/pricing.md>
- [E] CNBC (2026-07-16). <https://www.cnbc.com/2026/07/16/fireworks-nvidia-cloud-ai-startup-value.html>
- [A] Court file 3:26-cv-13917, Northern District of California (2026-11-17), a complaint and not a finding. <https://www.classaction.org/media/uber-complaint.pdf>
- [E] The Register (2026-11-17). <https://www.theregister.com/security/2026/11/17/hackers-smash-n-grab-ai-vendor-take-off-with-license-data-of-uber-drivers/5310464>
