# 4.5.4 私有引擎对开源引擎

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/comparisons/04-private-vs-open-engines.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/comparisons/04-private-vs-open-engines.md sha256:d35fedbf7d2dfa91 -->

**类型：** 比较 4.5.4 · **核对日期：** 2026-12-31 · **问题：** 卖家说自己的引擎胜过免费的。胜多少，能维持多久，由谁测量？ · **阅读时间：** 8 分钟

## 要点

- **私有的一方几乎赢得每一次公布的测试，而测试几乎总是由它自己进行。** 自 2023 年以来的 42 项比较中，33 项由卖家或制作者单独进行。另有五项把这样的运行与公开的运行并列。
- **胜多少：** 在同样的芯片上，最高宣称的中间值在 2023 和 2024 年为 4 倍，此后为 2 倍。（去掉双方都使用 vLLM 的两次运行：2.2。）
- **只有两个闭源产品由中立方运行过。** TileRT 的读取芯片使用免费的 vLLM，在每用户每秒 300 词元以内与 SGLang 持平，在 350 至 442 时完成 1.2 至 2.4 倍的工作。在 NVIDIA 的 GB300 上，OpenAI 的内核完成的工作是最好的公开测试结果的 2 至 6.2 倍，在 AMD 的 MI355X 上为 1.4 至 2 倍，但没有代码，也没有运行记录。
- **经过审计的竞赛帮不上忙。** 其中唯一的付费产品，自己运行的就是 vLLM。
- **维持多久：** 有三次领先在 18 至 73 天后被追平。对另外四次，我们只能确定开源引擎何时有了同样的功能，在 107 至 347 天后。
- **大多数比较无法核对。** 42 项中只有 12 项写明了开源引擎的版本。

*私有*指外人无法用公开代码运行该引擎。*开源*指 vLLM、SGLang 或 TensorRT-LLM。

（利益冲突说明：Anthropic 是本页作者的开发者。Anthropic 运行私有引擎，没有公布过比较。42 项比较中的两项，即 µSmith 和 Together 的编译器，使用了 Claude Code 和 Claude Opus 5.5。这里的引擎制作者之一 OpenAI 是 Anthropic 的对手。µSmith 的合著者 NVIDIA [投资了 Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)。InferenceX 的编程会话录制自 Anthropic 的工具 Claude Code，Anthropic 为此[给它增加了两项功能](https://inferencex.semianalysis.com/blog/brief-overview-of-agentic-workloads)。在这里由其他模型作答。）

## 并列比较

|  | 私有引擎 | 开源引擎 |
|---|---|---|
| 谁拥有 | Fireworks、Together、FriendliAI、OpenAI、Google、Anthropic、Amazon 等 | 所有人 |
| 单用户速度 | 往往领先几个月 | 追赶上来 |
| 满载机器的工作量 | 在唯一的中立测试中，每用户每秒 300 词元以内持平，超过则领先 | 正常速度下持平 |
| 新模型 | 等所有者的团队准备好 | 往往在第一天（[案例 3.19.5](../../part-3-frameworks/case-studies/05-day-zero-support.md)） |
| 维护 | 全部由所有者付钱 | 与对手和芯片厂商分摊 |
| 外人能核对吗？ | 否 | 是 |

![图 1. 42 项比较中只有四项有裁判。](../../../docs/assets/charts/eng-forty.svg)

**图 1. 42 项比较中只有四项有裁判。** 在经过审计的两项中，付费产品里面就是 vLLM。来源：42 项已公布的比较，2023 年 10 月至 2026 年 12 月，按一条规则收集，`data/calc/engine_comparisons.csv` 中每项都有链接，等级 A 至 D。两个已消失的页面没有计入。

**我们如何挑选。** 一方是公司不公开的引擎，另一方是开源引擎。有一个数字，而且页面打得开。提升的种类不同：单用户速度、机器的工作量，或得到答案的时间。Modular 的引擎算作私有，因为其核心直到 2026 年 10 月都是闭源的。MangoBoost 的付费产品也算，尽管其核心是 vLLM。

## 测试怎么说

**最接近中立测试的，是 2026 年 12 月 22 日和 23 日的运行。** TileRT 是 Tile-AI 团队的闭源引擎。InferenceX 在一个 NVIDIA GB300 机柜上运行它，一天后在同样的机柜上运行 SGLang，使用同一个模型和同一个猜测器，即为后续词语提出建议的小模型。一部分芯片只读问题，其余只写答案。**在 TileRT 一方，只有写出芯片运行 TileRT。** 读取芯片运行的是[免费的 vLLM](https://raw.githubusercontent.com/SemiAnalysisAI/InferenceX/5b04a069bbdee96527a388b86caf3372f106d28b/inferencex-e2e/benchmarks/multi_node/srt-slurm-recipes/dsv41flash/tilert/gb300-fp4/agentx/disagg-dyn-variants.yaml)。所以这是对闭源的一半所做的测试。

![图 2. 正常速度下持平，高速度下工作量最高为 2.4 倍。](../../../docs/assets/charts/eng-tilert.svg)

**图 2. 正常速度下持平，高速度下工作量最高为 2.4 倍。** 来源：InferenceX，2026 年 12 月 22 日和 23 日，DeepSeek V4.1 Flash，4 位，录制的编程会话，用 InferenceX 的计算器在相同速度下比较双方，`data/calc/tilert_vs_open.csv`，等级 B。六个速度中没有一个是双方都有自己的运行的，所以数值位于各次运行之间的曲线上。双方都有 32 块写出芯片；读取芯片的数量不同，在 TileRT 一方它们运行 vLLM。

**图中没有显示的。** 在每秒 442 至 654 词元之间，SGLang 的 12 月版本没有测试过。它 11 月的旧版本在四块芯片上、没有分离部署的两次运行，在那里完成的工作少得多。与 vLLM 在那里的运行（11 月和 12 月，同样没有分离部署）相比，TileRT 完成 5 至 8 倍的工作。在每秒 229 词元以下，TileRT 没有测试过。在那里 SGLang 有四次 12 月的运行，每一次按每块芯片计的工作量都高于 TileRT 的任何一次。只有一个用户时，TileRT 在 28 块芯片上每秒写 1,724 词元，SGLang 在 8 块上写 1,370，即 1.26 倍。在 12 块芯片上是 1.11 倍。

| 测试 | 私有对开源 | 由谁运行 | 等级 |
|---|---|---|---|
| MLPerf [5.1](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json) 和 [6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv)，MangoBoost 内含 vLLM 的付费产品对 vLLM，八块 AMD 芯片 | 0.97 至 1.05。它说明不了闭源引擎的任何情况 | 双方各自运行，由对手核查 | A |
| MLPerf 6.1，AMD 自己的提交对同样芯片上最好的 vLLM 提交。不属于那 42 项：不知道其引擎是否闭源 | 1.03 | 相同 | A |
| 写出芯片用 TileRT、读取芯片用 vLLM，对一个机柜上的 SGLang | 0.97 至 2.40 | 中立网站 | B |
| OpenAI 的内核与最好的公开测试结果，GB300 / MI355X | 1.98 至 6.18 / 1.39 至 1.99 | 中立网站，但没有代码，也没有运行记录 | B |
| µSmith，由 Claude 编写的引擎 | 1.09 至 16；双方布局相同时为 1.09 至 5.2 | [作者自己](https://arxiv.org/abs/2612.02898)，NVIDIA 和多伦多大学 | C |
| Friendli 对 vLLM，2026 年 10 月 | 2.1 至 3.1 | 卖家 | D |

**对服务的测试不是对引擎的测试。** Fireworks 只有一个引擎。它最快的一档在 Artificial Analysis 上速度第 2 或第 3，标准档第 9 至第 19。有多少用户共用一台机器，对名次的影响大于引擎（我们的解读）。

![图 3. 有一次领先，在论文发表前四周就消失了。](../../../docs/assets/charts/eng-leads.svg)

**图 3. 有一次领先，在论文发表前四周就消失了。** 蓝色：开源引擎达到大致相同的结果，有一次用的是 4 位而不是 8 位。灰色：它有了同样的功能；是否同样快，没有人展示过。来源：论文、博文、发布日期和 InferenceX，2022 至 2026 年，`data/calc/engine_leads.csv`，等级 A 至 C。我们选择的是首尾都有日期的领先，所以很快被追平的可能偏多。

单是开源引擎自己，在同样的芯片和模型上，7 至 14 个月后就能完成 1.46 倍的工作。这是 InferenceX 上 [18 对](../../part-3-frameworks/3.15-comparison-guide.md)的中间值，全部使用两个较旧的模型。范围从 0.35 到 2.06，其中三对更少。所以 1.5 倍的领先，约值开源一方一年的正常进步（我们的解读）。

**速度不是一切。** 2026 年 10 月的一项[中立测试](../../part-2-techniques/case-studies/10-same-model-different-answers.md)中，LithosAI 最快的一档在 GLM-5.3 上得到参照值的 73.3%，它公开说明以 4 位出售。其普通档为 98.1%。在[月之暗面 2025 年 11 月的测试](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md)中，vLLM 和 SGLang 对 Kimi K2 0905 的工具调用格式正确率为 76% 和 73%，对较新的 Kimi K2 Thinking 为 87% 和 96%。

## 什么任务选哪一个

| 任务 | 我们的解读 |
|---|---|
| 许多用户，每人每秒约 300 词元以内 | 开源。在中立的那一对中双方持平 |
| 许多用户，每人每秒超过 400 词元 | 私有或专用。在中立的那一对中为 1.6 至 2.4 倍 |
| 单个用户，最高速度 | 要测试。在中立的那一对中为 1.1 至 1.3 倍，使用的芯片更多 |
| 很短的请求，例如搜索 | 要测试。[Perplexity](https://www.perplexity.ai/hub/blog/fast-embeddings-on-gpus) 自己的引擎在那里领先，在长负载或满载时则不然 |
| 刚出一周的模型 | 开源 |
| 购买词元 | 引擎不重要。比较服务档位、价格和质量 |

**2026 年一个私有引擎要花多少钱。** µSmith 的作者让智能体为一款芯片上的一个模型建造一个引擎。

![图 4. 从前是一个团队一年的工作，现在也许只要几天。](../../../docs/assets/svg/eng-cost.svg)

**图 4. 从前是一个团队一年的工作，现在也许只要几天。** 来源：[µSmith](https://arxiv.org/abs/2612.02898)，2026 年 12 月，等级 C；价格是我们的假设，没有给出智能体的成本。没有公开代码。

这对双方都有影响。实验室用小团队就能保持私有，而开源引擎也能更快地照搬。许多“私有”引擎是开源引擎的改动副本：MangoBoost 的里面是 vLLM，OpenAI 的预览使用了 vLLM 的副本。

## 什么会改变这个答案

- 使用 OpenAI 内核的一次运行的公开记录。
- 同一天运行 TileRT 和 SGLang 的一个已发布版本。
- 以自己的名义参加 InferenceX 或 MLPerf 的卖家。就我们所知，Fireworks、Together 和 Baseten 都没有。

## 相关页面

- [4.7 大公司的自有团队](../4.07-in-house-teams.md) · [4.3.2 Fireworks AI](../deep-dives/fireworks-ai.md) · [4.3.3 Together AI](../deep-dives/together-ai.md)
- [2.16 由 AI 编写的推理软件](../../part-2-techniques/cards/2.16-ai-written-inference.md) · [3.1 vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md)
- [4.5.3 vLLM 与 Inferact，SGLang 与 RadixArk](03-inferact-radixark.md)
- [6.2 由 AI 编写的优化会改变什么](../../part-6-synthesis/6.2-ai-written-optimization.md)

## 来源（保留原文）

- [A] MLCommons, MLPerf Inference 5.1 and 6.1. <https://github.com/mlcommons/inference_results_v6.1>
- [B] InferenceX, runs with DeepSeek V4.1 Flash, December 2026. <https://inferencex.semianalysis.com/api/v1/benchmarks?model=DeepSeek-V4.1-Flash>
- [C] NVIDIA and University of Toronto (2026-12-01). µSmith. <https://arxiv.org/abs/2612.02898>
- [D] FriendliAI (2023-10-30). The oldest comparison in the list. <https://friendli.ai/blog/comparing-friendli-engine-vllm>
- All 42 links: `data/calc/engine_comparisons.csv`
