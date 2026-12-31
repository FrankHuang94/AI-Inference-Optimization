# AI 推理优化

> 仅供参考的中文译文，以[英文原文](../README.md)为准。图中文字为英文。

<!-- source: README.md sha256:04703cec9180d1dc -->

## 关于这份译文

- 译者是 Claude（Anthropic 的 AI 模型），没有经过人工审校，仅供参考。与英文有出入时，以英文为准。
- 依据 2026 年 12 月 31 日的英文版本。英文页面更新后，译文不会自动跟着更新。每页开头的隐藏注释记录了所依据原文的指纹，运行 `make zh-status` 可以列出已经过时的译文。
- 没有翻译的有：图中的文字、可以动手操作的页面、每页末尾的来源列表、代码本身（我们加在代码旁边的说明已经翻译）、数据表，以及工作文件（核实日志、数据指南、图表规范、对早期各库的审查、进度文件和构建规范）。
- 引号“”里的外文引语是我们的译文，不是说话人的原话。原话见英文页面。
- 公司、产品和人名大多保留原文。中国公司用通行的中文名。
- [按问题列出的所有页面](contents.md)是这份译文的目录。

**AI 推理如何变得更快、更便宜，哪些公司在做这件事，利润又留在了谁手里。**

*推理*是指运行一个训练好的 AI 模型来得到答案。每次有人提问，它就发生一次。这是一本图文并茂、注明来源的书：131 页，873 张图，14 个可以动手操作的页面，一个可检索的公司数据库，以及背后的全部数据表。以软件为先，芯片只在它改变软件时出现。

**写给谁：** 你懂商业、金融或芯片，但不写软件。代码先用大白话讲清楚，再给出来看。本文件夹是[全书的简体中文译本](README.md)，仅供参考。

> **状态：2026 年 12 月 31 日完成。** 价格、版本和交易几周之内就会过时。每一页都写明核对日期，[这份清单](../PROGRESS.md#what-ages-first)说明哪些内容会最先出错。

![图](../docs/assets/svg/na-dials.svg)

*一页看完全库：[九个答案](part-6-synthesis/6.5-nine-answers.md)。*

## 从哪里开始

| 你有 | 阅读 |
|---|---|
| 一刻钟 | [一页纸上的九个答案](part-6-synthesis/6.5-nine-answers.md) |
| 半小时、一个晚上或一个周末 | [快速通道](reference/fast-path.md)：三条逐级加深的路线 |
| 一个问题 | [按问题列出的所有页面](contents.md)，附阅读时间 |
| 明天有个会 | [对话指南](reference/conversation-guide.md)，以及可以向一家公司提的[一百个问题](part-6-synthesis/6.4-diligence-questions.md) |
| 一个不认识的词 | [术语表](reference/glossary.md) |

刚接触这个主题？先读[一页总图](part-0-start-here/0.1-one-page-map.md)和[一个请求的一生](part-0-start-here/0.2-life-of-one-request.md)，再读九个答案。

![图](../docs/assets/svg/map-layers.svg)

*各部分所处的位置，从最上面的应用到最下面的芯片。取自[一页总图](part-0-start-here/0.1-one-page-map.md)。*

## 能信到什么程度？

**凡是关于性能或金钱的说法，都在给出证据的那一页标有等级。** 抽认卡之类的简短列表会链接到那一页。公司自己的说法大多只得 D。

| 等级 | 含义 |
|---|---|
| A | 独立基准测试、公开记录，或已被他人复现 |
| B | 附代码或详细方法的论文；官方页面 |
| C | 内容详实的公司工程博文 |
| D | 细节不足的公司自称 |
| E | 新闻报道或估计 |

- **作者是 AI。** 本库由 Anthropic 的模型 Claude 撰写，并由没有看过草稿的同一 AI 的其他实例检查。没有人类专家通审过全库。
- **利益冲突说明。** Anthropic 是 AI 推理的大用户，也出现在本库的页面里。它与其他公司适用同样的规则，凡是涉及它的页面都会写明。在有专页的十六家公司里，有十五家与它有关联，多数是有共同的投资方。它们的页面都写出了这一点。
- **薄弱之处**列在[进度文件](../PROGRESS.md#weak-areas-and-open-checks)的末尾。未能证实的内容列在[核实日志](../docs/reference/verify-log.md)里。
- 只使用公开来源。不构成投资建议，也不针对任何特定买方给建议。评分和结论都是本库自己的判断。

完整规则见[这里](reference/evidence-rules.md)。

## 内容构成

<!-- nav:start -->
| 部分 | 重点 | 页数 | 英文词数 |
|---|---|---|---|
| 0 | 从这里开始 | 3 | 5,000 |
| 1 | 基础 | 5 | 8,000 |
| 2 | 优化技术 ★ | 40 | 78,000 |
| 3 | 框架与软件系统 ★ | 25 | 56,000 |
| 4 | 公司版图 ★ | 41 | 76,000 |
| 5 | 经济账 | 6 | 12,000 |
| 6 | 综合 | 5 | 12,000 |
| 参考 | 术语表、论文、时间线、对话指南、抽认卡 | 6 | 19,000 |
<!-- nav:end -->

★ 标出三个主要部分。[按问题列出的所有页面](contents.md)。

## 可以动手操作的页面

下载页面后用浏览器打开即可，全部可以离线使用（页面为英文）。

| 想弄懂 | 打开 |
|---|---|
| 一个请求 | [请求生命周期探索器](../docs/interactive/request-lifecycle-explorer.html) · [屋顶线探索器](../docs/interactive/roofline-explorer.html) · [KV 缓存计算器](../docs/interactive/kv-cache-calculator.html) |
| 许多用户 | [批处理模拟器](../docs/interactive/batching-simulator.html) · [前缀缓存模拟器](../docs/interactive/prefix-cache-simulator.html) · [预填充与解码分离模拟器](../docs/interactive/prefill-decode-split-simulator.html) |
| 各种技巧及其叠加 | [推测解码模拟器](../docs/interactive/speculative-decoding-simulator.html) · [技术叠加计算器](../docs/interactive/technique-stacking-calculator.html) · [框架比较探索器](../docs/interactive/framework-comparison-explorer.html) |
| 钱 | [每词元成本模型](../docs/interactive/cost-per-token-model.html) · [价格历史探索器](../docs/interactive/price-history-explorer.html) · [自建还是购买计算器](../docs/interactive/build-against-buy-calculator.html) |
| 谁，何时 | [公司数据库](../docs/database.html) · [公司市场地图](../docs/interactive/company-market-map.html) · [突破时间线](../docs/interactive/breakthrough-timeline.html) |

十个 Python 小[实验](../labs)可以在笔记本电脑的处理器上运行。[微型引擎](../labs/tiny-engine/README.md)用大约 500 行代码运行一个真实的开放模型。

## 数据

`data/` 里存放着各页面背后的事实：278 家公司、381 轮融资、204 个收入数字、186 笔交易、1,981 项测量、454 个词元价格、1,478 个有日期的事件，以及 113 个程序及其版本。每一行都有来源、日期和等级。请从[数据指南](../docs/reference/data-schema.md)看起。

## 给参与者

`CLAUDE.md` 是工作规则，[PROGRESS.md](../PROGRESS.md) 记录工作状态和每月更新。`make check` 会运行所有测试。

```bash
make setup
make check
```
