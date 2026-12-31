# 2.19.9 当优化出错：三个基础设施故障

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/case-studies/09-when-optimization-goes-wrong.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/case-studies/09-when-optimization-goes-wrong.md sha256:fcaaeb7588f18fe3 -->

**类型：** 案例研究 2.19.9 · **核对日期：** 2026-12-30 · **Main source：** 主要来源：该公司自己的复盘，等级 C · **阅读时间：** 11 分钟

> Anthropic 是本页作者的开发者。主要来源是 Anthropic 自己的说明，外部没有人核对过其中的数字。本页对它与对其他公司一视同仁。

## 要点

- 2025 年 8 月和 9 月，三个故障让 Anthropic 的 Claude 模型在几周里答得更差。三个都是随日常的服务工作而来：一次路由改动、一项速度设置，以及一段更整洁的代码。
- **测试没有发现它们。** 最先察觉的是用户。
- 在最糟的一小时，一个模型 16% 的请求被送到错误的服务器。其编程工具的用户中，约 30% 至少遇到一次故障。
- **我们的模型说明了它为何如此令人困惑。** 把用户固定在一台服务器上的路由，让大多数人看不到故障，却一次又一次地击中其余的人。
- 其他公司讲过非常相似的故事。这是一类故障，而不是一家公司倒霉的一个月。

## 机构与负载

Anthropic 通过自己的服务、Amazon Bedrock 和 Google 的云平台（当时叫 Vertex AI）提供 Claude。它使用三个家族的芯片：Amazon 的 Trainium、NVIDIA 的 GPU 和 Google 的 TPU。其复盘说，一个大模型分布在[“几十块或更多芯片”](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues)上。

为了速度而做的改动是家常便饭。2025 年 7 月其状态页上的一条说明写道，它经常做改动来提高[效率和吞吐量](https://status.claude.com/incidents/4q9qw2g0nlcb)。

## 约束

客户购买的是一个名字，例如 Claude Sonnet 4。它背后是三种芯片，各有自己的代码。每一次为速度做的改动，都必须让所有芯片上的答案保持相同。所以一次改动需要三次测试，而一个故障可能只存在于一个平台，另外两个看起来一切正常。

## 他们改了什么

![图 1. 三个地方的三个故障，全都随服务工作而来。](../../../docs/assets/svg/bugs-path.svg)

**图 1. 三个地方的三个故障，全都随服务工作而来。** 来源：[Anthropic 的复盘](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues)，2025 年 9 月，经简化。

**故障 1：错误的服务器。** Anthropic 当时在为最长一百万词元的提示词准备服务器。从 8 月 5 日起，一些*短*请求被误送到那里，答案变差。复盘没有说明为什么会变差。8 月 29 日，负载均衡的一次例行改动让情况严重得多。路由是*粘性*的：同一段谈话后面的消息往往去同样的服务器，因为缓存的笔记在那里（[卡片 2.11](../cards/2.11-scheduling-routing.md)）。所以走错一次就会持续下去。

**故障 2：损坏的输出。** 8 月 25 日，一项本来要加快 TPU 服务器的设置上线。它偶尔会给本该罕见的词元很高的概率。英文答案中间出现了泰文或中文字符。

**故障 3：一次弄丢了冠军的搜索。** 每一步，模型给每个可能的词元打分，服务器则搜索最好的几个。快速的*近似*搜索比精确搜索快。在某些配置上，它漏掉了可能性最大的词元。

这个故障有来历。2024 年 12 月，工程师遇到过一个相关的缺陷，加了一个变通办法。2025 年 8 月，他们找到了原因，干净地修好，并移除了变通办法。但那个变通办法还一直掩盖着第二个缺陷，位于 Google 芯片所需的编译器中。打开调试工具时，这个故障会改变表现。

![图 2. 有八天时间，三个故障同时存在。](../../../docs/assets/svg/bugs-calendar.svg)

**图 2. 有八天时间，三个故障同时存在。** 来源：Anthropic 的复盘，2025 年 9 月。

**修复。** 路由在 9 月 4 日修好，部署在 9 月 16 日至 18 日之间完成。另外两项改动被回滚。对故障 3，Anthropic 改用精确搜索，并接受了“轻微的效率影响”。它没有给出数字。

## 用到的技术

| 技术 | 在这里的角色 |
|---|---|
| [2.11 调度与缓存感知路由](../cards/2.11-scheduling-routing.md) | 粘性路由让故障 1 分布不均 |
| [2.1 内核、编译器与图优化](../cards/2.01-kernels-compilers-graph.md) | 故障 3 背后的快速搜索和编译器 |
| [2.6 量化与数值格式](../cards/2.06-quantization.md) | 故障 3 始于两种数值格式，16 位和 32 位，它们对哪个词元最好意见不一 |

## 结果

| 说法 | 它统计的是什么 | 等级 |
|---|---|---|
| 起初约 0.8%，8 月 31 日最糟的一小时为 16% | 发给 Sonnet 4 的*请求* | C |
| 约 30% | 在“这段时期”至少走错一次的 Claude Code *用户* | C |
| 峰值 0.18% | Amazon Bedrock 上发给 Sonnet 4 的请求 | C |
| 低于 0.0004% | Google Vertex 上的请求 | C |
| 未告知 | 受故障 2 和 3 影响的请求比例 |  |

其中两个数字常在报道中混淆。0.0004% 只是 Google 平台的。在 Amazon 的平台上，峰值至少高 450 倍。

**测试为什么没有发现？** 复盘给出了自己的理由。测试没有捕捉到损害，部分原因是 Claude 常常能从单次失误中恢复。隐私规则限制工程师何时可以阅读对话。而且各平台的症状不同，看起来像随机噪声。

## 复算

**日期对得上。** 故障 1 到修复为止持续了 30 天，到 Anthropic 自己服务上的部署完成为 42 天。关于它的第一份公开声明在第 35 天。

**30% 无法核对。** 它统计的是一段没有日期的时期内的用户，而 16% 统计的是一小时内的请求。两者都无法由另一个推导出来。

**但模型显示出一件令人意外的事。** 如果没有粘性路由，每个请求都是一次新的抽签。在错误率 0.8% 时，只要 44 个请求，30% 的用户就会遇到故障。智能体一天就能发出这么多。所以 30% 并不高，而是*低*。粘性是一个可能的原因。另一个是故障只影响 Sonnet 4，而许多人使用其他模型。我们的模型假设每个用户 30 天内有 840 个请求。

![图 3. 受害者更少，每个人伤得更重。](../../../docs/assets/charts/bugs-users.svg)

**图 3. 受害者更少，每个人伤得更重。** 来源：`scripts/calc/quality_bugs.py`，2026 年 12 月，假设用户相同的模型。

这与当时的反映相符。有些用户说什么也没变，另一些说工具已经没法用了。两者可以都对。

**而普通测试毫无机会。** 假设走错一次会丢掉测试中一半的分数。在 0.8% 的请求出错时，平均分只降 0.4 分。

![图 4. 很小的比例能躲过普通测试。](../../../docs/assets/charts/bugs-blind.svg)

**图 4. 很小的比例能躲过普通测试。** 来源：`scripts/calc/quality_bugs.py`，2026 年 12 月，使用[案例 2.19.10](10-same-model-different-answers.md)所测噪声的模型。

即使在 16% 时，也只有经过真实路由器的测试才能看到故障。复盘承诺，从此在线上服务上运行测试。

## 未披露的内容

- 受影响的答案差了多少。一位[读者](https://news.ycombinator.com/item?id=45281139)问是不是“差 1%”，复盘没有说。
- 受故障 2 和 3 影响的比例，以及精确搜索让速度损失多少。
- 为什么为长提示词准备的服务器会损害短提示词。
- **更早的一个案例。** 2025 年 7 月，在一次[服务软件的部署](https://status.claude.com/incidents/4q9qw2g0nlcb)之后，Sonnet 4 有 41 小时答得更差。复盘没有提到它。
- 任何退款或补偿。

## 别人能学什么，学不来什么

**它以另一种形式再次发生。** 2026 年 4 月，Anthropic 发表了[第二份复盘](https://www.anthropic.com/engineering/april-23-postmortem)，这次是关于它的编程工具。三项改动让它变差。其中一项是对缓存的优化：旧的推理内容本应在长停顿之后清除一次，而一个缺陷让它每一轮都被清除。它的测试起初仍然没有显示问题。这是一条公允的批评，因为七个月前就承诺过更好的测试。

那时外部人士已经在测量。一个名为 [MarginLab](https://marginlab.ai/methodology/) 的网站每天给该工具同样的 50 道编程任务。

![图 5. 每日测试在两次已承认的故障期间毫无发现，后来却出现了一次无人解释的下降。](../../../docs/assets/charts/bugs-outside.svg)

**图 5. 每日测试在两次已承认的故障期间毫无发现，后来却出现了一次无人解释的下降。** 来源：MarginLab，2026 年，等级 B；由我们合并。5 月的下降为 14.2 分，误差正负 6.8。

从 4 月 17 日起它运行的是更新的模型，所以最后两根柱子不能与前两根比较。有问题的缓存规则需要一小时的停顿，而这项测试从不停顿。另一个故障是思考的默认强度调低了。我们不知道这项测试是否使用默认值。5 月的下降可能出在模型、工具或测试机器上。我们没有找到解释。

**其他公司讲着同样的故事。**

![图 6. 一类故障。](../../../docs/assets/svg/bugs-others.svg)

**图 6. 一类故障。** 来源：[OpenAI](https://status.openai.com/incidents/ssg8fh7sfyz3)，2024 年 2 月；OpenAI 关于 Codex 的公开报告，2025 年 10 月；[Z.ai](https://z.ai/blog/scaling-pain)，2026 年 4 月。说明为等级 C，比例为等级 D。

Z.ai 的说明最有用，因为它给出了前后的比率。单项测试重复几百次，什么也没有显示。只有在满负载下回放真实流量才显示出来。2026 年的一项[研究](https://arxiv.org/html/2606.04594)收集了 vLLM 和 SGLang 中的 70 个无声错误。其中 44% 的唯一症状是测试得分变低。

**别人可以照搬**三个便宜的办法：

- *盯住猜测器。* Z.ai 注意到，乱码会让[推测解码](../cards/2.07-speculative-decoding.md)的几乎每个猜测都失败。接受率于是成了免费的警报。
- 在一小部分线上流量上，*与一个慢而精确的副本比较*。
- *保留一份变通办法的清单，* 写明每一条的理由。

**他们无法照搬**的是规模。千分之一请求上的故障，只有服务几百万请求的人才看得到。

## 启示

与速度有关的工作失败时悄无声息。崩溃会自己显露出来，稍差的答案不会，而平均值把它藏了起来。2025 年 8 月，抱怨是对的，而测试什么也没看到。2026 年 11 月又有一波抱怨。一项由一个人进行的小型[外部测试](https://github.com/ninjahawk/livenerf)没有发现变化。它会漏掉小于约 7 分的损失。单靠任何一个信号都不够。

半导体行业最接近的类比是通过了晶圆测试、只在某个电压和温度角才出现的缺陷。移除旧的变通办法，就像去掉一道保护裕量。这个类比在位置上不成立：坏芯片对它的主人始终是坏的，而在这里，用户可以在不知不觉中被移到好的服务器上。

**问供应商：** 我的请求有多大比例去了哪种配置？你们拿什么与线上答案作比较？上一次质量故障是谁发现的，你们还是你们的用户？

## 相关页面

- [2.19.10 同一个模型，不同的答案](10-same-model-different-answers.md), on how large a test must be
- [2.11 调度与缓存感知路由](../cards/2.11-scheduling-routing.md)
- [2.15 结构化输出、工具调用与智能体](../cards/2.15-structured-output-agents.md), with the case of Kimi K2
- [0.2 一个请求的一生](../../part-0-start-here/0.2-life-of-one-request.md)

## 来源（保留原文）

- [C] Anthropic (2025-09-17). A postmortem of three recent issues. <https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues>
- [C] Anthropic status page (2025-07 to 2026-04). <https://status.claude.com/history>
- [C] Anthropic (2026-04-23). Review of three changes to Claude Code. <https://www.anthropic.com/engineering/april-23-postmortem>
- [B] MarginLab (2026). Daily test of Claude Code. <https://marginlab.ai/methodology/>
- [B] LiveNerf (2026-09-24 on). <https://github.com/ninjahawk/livenerf>
- [C] Z.ai (2026-04-30). Scaling Pain. <https://z.ai/blog/scaling-pain>
- [C] OpenAI (2024-02-21 and 2025-10-31). <https://status.openai.com/incidents/ssg8fh7sfyz3>
- [B] Ekka (2026-06). Silent errors in serving engines. <https://arxiv.org/html/2606.04594>
