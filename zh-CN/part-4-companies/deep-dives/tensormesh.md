# 4.3.9 Tensormesh（LMCache）

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/tensormesh.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/tensormesh.md sha256:36d080f68e3cd171 -->

**类型：** 公司深度解析 4.3.9 · **核对日期：** 2026-12-31 · **类别：** 缓存与内存软件 · **来源：** 公司博文、手册和价目表、对首席执行官的一期播客、我们重新统计过的一项测试的原始记录、三项大学测试 · **阅读时间：** 13 分钟

## 概况

| | |
|---|---|
| 作用 | 出售保存模型读取时所记笔记（即 *KV 缓存*）的软件，使芯片不必把同样的文字读两遍 |
| 成立 | 2025 年，由芝加哥大学的研究者创立。总部在加利福尼亚 |
| 最近一轮融资 | 三星的资金，[2026 年 12 月](https://www.01net.it/tensormesh-expands-its-platform-with-enhanced-kv-cache-features-integrations-with-red-hat-openshift-suse-rancher-prime-and-datadog/)，未给出金额。共 2,850 万美元（等级 D） |
| 收入 | 我们没找到数字 |
| 芯片 | 没有。由客户带来 |
| 结论 | **未经证实。** 作者实力强，有一家云说自己在用该软件。引擎、芯片厂商和存储厂商都想占据同一个位置 |

（利益冲突说明：Anthropic 是本页作者的开发者。[NVIDIA 和 AMD](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) 以及[三星](https://www.anthropic.com/news/series-h)对两家公司都有投资。Tensormesh [展示过](https://tensormesh.ai/blog/run-open-weight-llms-claude-code/)如何用它的词元服务在 Anthropic 的 Claude Code 里运行开放模型。）

免费项目有[自己的一页](../../part-3-frameworks/deep-dives/3.06-cache-layer.md)。本页讲的是围绕它的公司。

## 创立故事

Junchen Jiang 在芝加哥的研究组原本研究通过互联网传送视频。学生把它拉向语言模型。他们的问题似曾相识：如何搬运大量数据，又能省掉什么？

由此产生了两篇论文。[CacheGen](../../part-2-techniques/cards/2.04-kv-cache-compression.md)（2023 年）压缩模型的笔记并发送它们。CacheBlend（2024 年）复用在另一段文字中间记下的笔记。公司两者都用不了，因为它们的引擎把所有笔记都留在芯片上。于是在 2024 年 5 月，Yihua Cheng 开始了 LMCache，即把笔记搬进搬出的免费程序。

Jiang 说，起初[“反应不冷不热”](https://tensormesh.ai/blog/building-tensormesh-ceo-interview/)。2025 年，Jiang、Cheng 和编写了 vLLM 外部存储插口的 Kuntai Du 创立了公司。Databricks 和 Anyscale 的 Ion Stoica 是顾问。

## 时间线

![图 1. 研究方向稳定，产品一直在变。](../../../docs/assets/svg/tensormesh-timeline.svg)

**图 1. 研究方向稳定，产品一直在变。** 来源：`data/milestones.csv`，2023 至 2026 年。

## 客户买的是什么

![图 2. 十一个月里的第三个主要产品。](../../../docs/assets/svg/tensormesh-doors.svg)

**图 2. 十一个月里的第三个主要产品。** 来源：tensormesh.ai，2026 年 12 月。

我们没有找到解释从词元转向软件的博文。我们的解读：词元服务需要租用许多芯片，而 2,850 万美元租不了多少。而且，会成为词元服务对手的云，可以成为软件的客户。

## 软件栈

![图 3. 要付费的是：安装、监控、限额、支持，以及 CacheBlend 方法。](../../../docs/assets/svg/tensormesh-stack.svg)

**图 3. 要付费的是：安装、监控、限额、支持，以及 CacheBlend 方法。** 来源：[手册](https://docs.tensormesh.ai/llms.txt)，1.1 版，2026 年 12 月。

主页说“任何加速器”。手册更谨慎。对 [AMD 芯片](https://docs.tensormesh.ai/v1.1.0/installation/amd-gpu.md)，由客户自己构建软件包并应当测试，因为自动测试不在 AMD 硬件上运行。

## 技术路线

| 技术 | 自称做什么 | 它自报的数字，以及缺了什么 | 等级 |
|---|---|---|---|
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md)，跨服务器 | 一台服务器从邻居那里取笔记 | [第一个词早到 2.5 至 6.7 倍](https://tensormesh.ai/blog/p2p-kv-cache-sharing/)，三个模型。一次一个请求，每段文字都已读过 | D |
| CacheBlend | 在提示词的任何位置重新找到一段文字，并修复其中一部分：查找文档时为 15% 的词元，搜索智能体约为 60%（一个模型） | [按工作类型](https://tensormesh.ai/blog/cacheblend-measured-how-much-non-prefix-caching-speeds-up-agentic-workloads/)为 0.9 至 3.4 倍。“最高 3.65” 是其中一个数据集 | D |
| [2.5 KV 缓存卸载与存储分层](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | 把笔记放在硬盘上，而不是昂贵的内存里 | [IBM](https://community.ibm.com/community/user/blogs/vincent-hsu/2026/10/15/to-cut-infrastructure-costs-put-ai-context-on-storage)：用六分之一的内存完成 94% 的工作。缺少价格 | D |

**修复要付出什么。** 据公司自己的测试，CacheBlend 的答案在 66.0% 的情形中正确，不用它时是 67.3%。不做修复时，一项测试损失 17 分。2026 年 10 月的一篇[论文](https://arxiv.org/abs/2610.18014)考察了一种困难的情形：两个智能体共享一段文字，但任务相互冲突。在三项公开任务中最差的一项上，完整读取有 86% 的情形正确，按已发表的 CacheBlend 方法仿制的版本只有 7%。先给思考时间时为 90% 对 72%，另外两项任务为 100% 对 93% 和 93% 对 88%。（等级 C：小模型；仿制版出自对手的代码，而不是 Tensormesh。）

**一个无声的缺陷，由公司自己讲述。** 有一项设置保持默认值时，gpt-oss 的一部分答案是错的，而没有任何日志显示这一点。96 道题中有 27 道失败，设置正确时为 4 道（[发布说明](https://docs.tensormesh.ai/v1.1.0/release-notes.md)，2026 年 10 月）。此后默认值已更改。

## 公司背后的洞见

**笔记应当有自己的架子。** Jiang 说，存储必须是[“一个层，自成一体的独立层”](https://www.heavybit.com/library/podcasts/lab-notes/ep-4-the-new-big-data-of-inference-with-junchen-jiang)。它不应属于任何引擎、芯片或云，就像数据库不属于任何程序。

在同一次访谈中，Jiang 解释了项目为什么免费。“管道本身并不是价值所在”，因为每个优秀的工程师最终都会造出一条。管道就是 LMCache。Jiang 说，目标是围绕这类笔记的生态系统。客户在其中为什么付钱，没有说明。

## 对开源的贡献

Tensormesh 领导 LMCache。[18 位维护者](https://github.com/LMCache/LMCache/blob/c6a810d74f9aac7ba56dbb90516e5e32f5b61c73/MAINTAINERS.md)中有七位出自那里，六个月的改动中至少 36% 也是，按其人员的名字统计。按邮箱地址则占全年改动的 8%。其他人在 Intel、IBM、三星、AMD、NVIDIA、字节跳动和 RadixArk 等公司工作。

![图 4. 名气很大，在公开基准中却很少使用。](../../../docs/assets/charts/tensormesh-runs.svg)

**图 4. 名气很大，在公开基准中却很少使用。** 来源：InferenceX，2026 年 12 月 30 日，我们的统计；详见[第 3.6 页](../../part-3-frameworks/deep-dives/3.06-cache-layer.md)。

## 独立的性能证据

![图 5. 把用户送回同一台服务器，共享的架子就无事可做。](../../../docs/assets/charts/tensormesh-move.svg)

**图 5. 把用户送回同一台服务器，共享的架子就无事可做。** 来源：[Frank Li，悉尼新南威尔士大学](https://arxiv.org/abs/2609.15021)，2026 年 9 月，等级 B。搬动之后，第一个词在 0.6 秒后到来，而不是 31.7 秒。

- **起初它是错的。** 在同一项研究中，LMCache 起初报告成功，却返回了损坏的文字。它需要两次修复。
- **小块很慢。** 2026 年 12 月的一项[北得克萨斯大学研究](https://arxiv.org/abs/2610.21241)发现，LMCache 0.5.9 对每个存储块所需的工作，是它所取代的设计的两倍（等级 B）。
- 阿姆斯特丹和阿贡的**早先测试**在第 3.6 页。结果不等：最好的把等待缩短到 33 分之一，最差的比没有存储还慢。

我们没有找到对付费软件的外部测试。

## 客户案例

**我们没有找到客户案例。** 最接近的是 2026 年 11 月由 Tensormesh 和 Momento 所做的测试，后者出售其底下的快速存储。他们以真实速度的十倍，回放 300 个编程智能体在同一个共享代码库上的 900 个已录制请求，使四块芯片过载。他们公布了[原始记录](https://github.com/Tensormesh-Collaboration/momento-cacheblend)，我们得以重新统计。

![图 6. 提升取决于用户可以等多久，而且只在快速网络上成立。](../../../docs/assets/charts/tensormesh-limits.svg)

**图 6. 提升取决于用户可以等多久，而且只在快速网络上成立。** 来源：Momento 和 Tensormesh 的记录，2026 年 11 月，我们的统计，等级 C。

**核对算术。** [博文](https://tensormesh.ai/blog/cacheblend-valkey-agent-swarms/)说是 3.4 倍。那是五轮中的一轮，数字是对的。全部各轮（`data/calc/tensormesh_swarm_rounds.csv`）的中间值是 3.7。两者都针对 2 秒内开始的答案。对有耐心的用户，提升至少是 1.10。测试无法显示更多：请求按固定的时间表到来，新方法已经没有请求可答了。

| 快速网络上的共享存储 | 普通前缀缓存 | CacheBlend |
|---|---|---|
| 重新找到的文字 | 70% | 82% |
| 第一个词，中间值 | 5.0 s | 0.8 s |
| 2 秒内的 1,000 个答案，按每芯片小时 4 美元 | $4.47 | $1.20 |

博文说，对两秒内得到服务的每个请求“支出约少 70%”，这是对的。

**博文自己写明了一个条件：存储只在快速网络上才划算。** 在普通网络上，第一个词比只用每台服务器自己的内存来得*更晚*：61 秒对 33 秒，使用 CacheBlend 时为 48 秒对 20 秒。在那里，存储还用完了内存，丢掉了一些文字。

**还有三个写在[记录](https://raw.githubusercontent.com/Tensormesh-Collaboration/momento-cacheblend/8005d2c0d52b9d8af4703379c49f9577cc5bcb8c/README.md)里，却没有写在博文里。** 所有运行都关闭了芯片自身的缓存。对照组使用了 CacheBlend 所需的设置。没有人核对答案是否同样好。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自述 | [GMI Cloud](https://www.gmicloud.ai/en/blog/dedicated-inference-replies-that-start-at-once-and-stay-fast-a-look-inside-the-engine)：“来自 Tensormesh 的专用 KV 缓存层”。那里没有数字。（GMI Cloud 在 2026 年 11 月报告遭到入侵，并[从 OpenRouter 消失](../4.01-market-map.md#1-inference-clouds)。）2025 年 12 月用人造聊天所做的[联合测试](https://www.gmicloud.ai/en/blog/gmi-cloud-achieves-4x-llm-performance-boost-with-tensormesh)得出，使用硬盘时第一个词早到 4 倍，只用内存时为 1.4 倍（等级 D） |
| 联合测试，合作伙伴 | IBM、Momento、AMD、Red Hat、SUSE、Datadog |
| 以自己的话说明在使用免费 LMCache 的用户 | Cohere、Amazon、Google、VAST Data |

网站展示了合作伙伴和投资者，没有点名客户。

## 定价

平台按报价出售。词元服务以一句话出名：缓存文字不要钱。

![图 7. DeepSeek 几乎送出了同样的礼物，其他公司没有。](../../../docs/assets/charts/tensormesh-gift.svg)

**图 7. DeepSeek 几乎送出了同样的礼物，其他公司没有。** 来源：由我们根据 `data/prices.csv` 和 `data/calc/fixed_model_gpt_oss_120b.csv` 计算，2026 年 4 月和 12 月。

Tensormesh 在 2026 年 4 月 15 日让缓存文字免费。4 月 24 日 V4 Flash 出现时，DeepSeek 对缓存文字的要价是正常价格的五分之一，三天后又降到[其十分之一](https://thenextweb.com/news/deepseek-v4-pro-price-cut-75-percent)：即五十分之一，今天仍是如此。在我们 12 月的整张价格表中，中间值是十分之一。对这一计算所用的模型 gpt-oss-120b，17 家卖家中有 12 家根本没有列出折扣。

## 收入

我们没有找到数字、增长率或客户数量。

## 算力

就我们所知，Tensormesh 没有芯片。词元服务由谁供应从未公布。CoreWeave 是投资者。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 Tensormesh |
|---|---|---|
| vLLM 和 SGLang 内部的存储 | 免费，不需要添加任何东西 | 服务器之间的共享 |
| Mooncake | 免费，月之暗面和阿里巴巴在使用 | 一家会接电话的公司 |
| NVIDIA | 随芯片提供。它也是投资者 | 不受限于一家厂商 |
| WEKA、VAST、DDN、MinIO | 架子和软件由一家包办 | 适用于许多架子 |

**安全。** 2026 年 10 月公开了一个[漏洞](https://osv.dev/vulnerability/CVE-2026-105192)，一条消息就能在缓存服务器上运行任何程序。LMCache 约一周后关闭了它（10 月 14 日或 15 日，各来源不一），付费平台则在 11 天后。

## 优势检验

![图 8. 十六家中钱最少的公司，身处拥挤的位置。](../../../docs/assets/charts/tensormesh-advantage.svg)

**图 8. 十六家中钱最少的公司，身处拥挤的位置。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 没有对付费软件的外部测试。免费 LMCache 的好成绩对每个对手都开放 |
| 流程锁定 | 2 | 位于集群之中；笔记本身不持久 |
| 对开源的影响力 | 3 | 领导一个有名的工具，但它不是引擎 |
| 获取芯片的能力 | 1 | 由客户带来 |
| 客户关系 | 2 | 一家云自己的说法；数字只来自使用人造聊天的测试 |
| 独有的工作负载数据 | 1 | 看不到任何数据 |
| 人才 | 3 | 知名的作者，小团队 |
| 中立性 | 3 | 许多引擎和架子，实际上是 NVIDIA |
| 融资能力 | 1 | 2,850 万美元 |

**资金充足的对手能在 12 个月内照搬吗？** 容易的一半已经被照搬：引擎自己就能把笔记搬到普通内存。困难的一半，即供许多机器使用、从不返回错误文字的架子，对任何付得起这项工作的人都开放。

**结论：未经证实。** 现在说更多还太早。付费软件还不到四个月大。

## 看多与看空

**看多。** 智能体一遍又一遍地发送同样的长文字。机器之间的架子成为独立的产品，买家想要一个不属于任何人的。共享存储给出的错误答案，使他们愿意付钱请人照料它。

**看空。** 引擎拿走容易的一半，NVIDIA 和存储厂商拿走困难的一半。新模型的笔记更小，要存储的就更少。

**能一锤定音的事实：** 到 2027 年 9 月，有一位大用户说 Tensormesh 是自己在正式业务中付费使用的产品。

半导体行业最接近的类比是为别人的存储芯片编写控制器软件的公司。只要没有芯片厂商自己做，它就能活下去。这个类比在丢失数据上不成立：丢失数据的闪存控制器就没有生意了，而缓存可以丢掉一切，模型只要重读就行。只有错误的数据，在两处同样致命。

## 相关页面

- [3.6 LMCache、Mooncake Store 与缓存层](../../part-3-frameworks/deep-dives/3.06-cache-layer.md)
- [2.5 KV 缓存卸载与存储分层](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) 与 [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md)
- [2.18.9 以缓存为系统的中心](../../part-2-techniques/breakthroughs/09-mooncake.md)，免费的对手

## 来源（保留原文）

- [D] Tensormesh (2026-05-27). $20M. <https://tensormesh.ai/newsroom/tensormesh-raises-20m/>
- [C] Junchen Jiang, podcast (2026-08-20). <https://www.heavybit.com/library/podcasts/lab-notes/ep-4-the-new-big-data-of-inference-with-junchen-jiang>
- [B] Tensormesh, manual and release notes, version 1.1.0, December 2026. <https://docs.tensormesh.ai/v1.1.0/release-notes.md>
- [C] Momento and Tensormesh (2026-11-23), post and records. <https://tensormesh.ai/blog/cacheblend-valkey-agent-swarms/>
- [B] Frank Li, UNSW Sydney (2026-09-14). <https://arxiv.org/abs/2609.15021>
- [C] Hong Kong University of Science and Technology (Guangzhou) and others (2026-10-13). LatentRemedy. <https://arxiv.org/abs/2610.18014>
- [B] University of North Texas and SageShield (2026-12-21). <https://arxiv.org/abs/2610.21241>
- [D] IBM (2026-10-15). <https://community.ibm.com/community/user/blogs/vincent-hsu/2026/10/15/to-cut-infrastructure-costs-put-ai-context-on-storage>
- [C] GMI Cloud (2026-12-10). <https://www.gmicloud.ai/en/blog/dedicated-inference-replies-that-start-at-once-and-stay-fast-a-look-inside-the-engine>
- [A] Tensormesh, public price list, 2026-12-30. <https://serverless.tensormesh.ai/v1/models/openrouter>
