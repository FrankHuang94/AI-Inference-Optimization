# 2.18.2 连续批处理

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/02-continuous-batching.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/02-continuous-batching.md sha256:bf4d0113f46e2aeb -->

**类型：** 突破故事 2.18.2 · **核对日期：** 2026-12-30 · **Mechanism：** [第 1.4 页](../../part-1-foundations/1.4-batching-speed-cost.md)和[卡片 2.11](../cards/2.11-scheduling-routing.md) · **阅读时间：** 8 分钟

> **一句话概括：** 2022 年 7 月，一个韩国团队让请求在每一个词之后都可以加入和离开机器，空座位的浪费就此消失。

## 此前的问题

芯片只有同时服务许多请求才有效率。所以服务器把请求收集成*批*，即并排运行的一组。对照片来说这行得通，因为每张照片花的时间一样。

文字答案长短不一。需要十个词的请求，与需要五百个词的坐在同一组。它已经写完，却不能离开。新的请求站在外面，直到最慢的写完。

数字很难看。在一次测试中，一个 GPT-3 大小的模型运行在 16 块 A100 芯片上。在每个词 0.19 秒的限制下，当时使用的最好软件**每五秒处理一个请求**。

## 谁解决了它

这个系统叫 **Orca**。2022 年 7 月的[论文](https://www.usenix.org/system/files/osdi22-yu.pdf)由 Gyeong-In Yu、Joo Seong Jeong、Geon-Woo Kim、Soojeong Kim 和 Byung-Gon Chun 撰写。他们在首尔国立大学和 **FriendliAI** 工作；后者由该校教授 Chun 在 2021 年创立。

在 2026 年的一次[采访](https://cerebralvalley.beehiiv.com/p/friendliai-the-inference-engine-behind-vllm)中，Chun 说是论文的成功催生了公司。记录显示的次序相反。公司、首笔融资和专利申请都在 2021 年。

## 洞见

![图 1. 每个词之后都重新问一次，而不是每组之后。](../../../docs/assets/svg/orca-before-after.svg)

**图 1. 每个词之后都重新问一次，而不是每组之后。** 来源：示意图，依据 Orca，2022 年 7 月。

**调度一步，而不是一个请求。** 模型本来就一次写一个词元。每一步之后，调度器可以重新查看：谁写完了，谁在等，谁装得下？

让它成为可能的还有第二个想法，很少有人提到。处在不同位置的请求不能共用*注意力*这一步，因为它们的历史长度不同。模型中的其他一切都可以共用。Orca 逐个运行注意力，把其余部分合在一起。论文称之为*选择性批处理*。

## 别人为何没想到

![图 2. 以前有人做过，只是用在一类正在消亡的模型上。](../../../docs/assets/svg/orca-near-misses.svg)

**图 2. 以前有人做过，只是用在一类正在消亡的模型上。** 来源：论文，2016 至 2022 年；解读由我们做出。

**软件切在了错误的地方。** 一个程序收集请求，另一个运行模型。前者交出一整组，然后等它全部完成。两者都无法在中途采取行动。

**想法来得太早。** 清华大学和纽约大学的 BatchMaker 在 2018 年 4 月就让新请求加入运行中的一组。但它是为*循环网络*设计的，而那时 Transformer 的论文已发表十个月，即将取代它们。Orca 解释了旧方法为何不能照搬：在 Transformer 中，每个位置都是一种不同的步骤。

我们没有找到使用 BatchMaker 的产品。

## 最初的结果

**最著名的数字是 36.9 倍。** 它是真的，但需要附上条件。

![图 3. 著名的 36.9 倍里面有什么。](../../../docs/assets/charts/orca-steps.svg)

**图 3. 著名的 36.9 倍里面有什么。** 来源：Orca，2022 年 7 月，从其图中读取，等级 C。

对手可以把最多八个请求编成一组。在这个点上，它**根本没有编组**，最好的设置是一次一个请求。论文解释了原因：组更大时，长度不同的请求互相拖累。而这正是 Orca 消除的浪费。

约 2.9 倍在编组之前就有了。让两台服务器都保持忙碌最多带来 2 倍，而 Orca 自己的引擎最多快 1.5 倍。约 13 倍来自每一步服务更多请求。

![图 4. 从 42 倍降到 2 倍，随模型、负载和测试者而变。](../../../docs/assets/charts/orca-sizes.svg)

**图 4. 从 42 倍降到 2 倍，随模型、负载和测试者而变。** 来源：Orca，2022 年 7 月，以及 PagedAttention 论文，2023 年 9 月，两者均为等级 C。

- **较小的模型收益较小。** 1,010 亿权重时收益是 13 倍。使用者很少时，旧系统反而更快。
- **答案等长时收益较小。** 那时没有人需要提前离开。
- **另一个团队以三种版本重建了 Orca。** 事先知道每个长度的版本，在六项测试的中间值上提升约 8 倍。为最长可能答案预留内存的版本提升 2.2 倍。所以只要内存还在浪费，好的调度就没有多大价值。[PagedAttention 的故事](04-pagedattention.md)从这里开始。

## 如何传播开来

![图 5. 在大多数人知道它的名字之前，开源引擎就已经有了它。](../../../docs/assets/svg/orca-timeline.svg)

**图 5. 在大多数人知道它的名字之前，开源引擎就已经有了它。** 来源：`data/milestones.csv`，2018 至 2025 年。

Orca 自己的代码从未公布。论文发表三个月后，Hugging Face 提交了一个已经允许请求中途加入的服务器。它的代码和最初的博文没有提到 Orca。2023 年 5 月，它的文档用了 **“continuous batching”**（连续批处理）这个词。这是我们找到的最早用法。Orca 论文从未这样说过。

2023 年 6 月，Anyscale 公司写到[“23 倍吞吐量”](https://www.anyscale.com/blog/continuous-batching-llm-inference)，这个词由此传遍世界。那次测试把 vLLM 与 Hugging Face 的基础代码相比，在一块芯片上，答案长短极不均匀。单是连续批处理带来 8 倍。博文说明它没有把各个原因分开。

## 它淘汰了什么

**按请求编批的服务器**，就文字而言。还有 NVIDIA 自己的 FasterTransformer，即测试中的对手。NVIDIA 在 2023 年 10 月终止了它，并在后继产品中以 *in-flight batching* 之名提供这种新方法。

## 谁赚到了钱

![图 6. 发明者融到的钱，是开源引擎的十分之一。](../../../docs/assets/svg/orca-money.svg)

**图 6. 发明者融到的钱，是开源引擎的十分之一。** 来源：公司声明和新闻报道，2021 至 2026 年，见 `data/funding.csv`。

FriendliAI 出售模型的使用权，融资约 2,600 万美元。2025 年 8 月，它有 25 至 30 个大客户，尚未盈利（新闻报道，等级 E）。vLLM 和 SGLang 背后的公司合计融资 2.5 亿美元。两个引擎都使用这种方法。

**为它还打过一场官司。** FriendliAI 持有一项美国专利，内容是在步骤之间加入和移除请求。2023 年 7 月，它起诉了 Hugging Face。一年后，Hugging Face 请求专利局撤销该专利。其申请中列出的第一份更早的工作只写着 “Gao”。我们认为那就是 BatchMaker 论文，其第一作者是 Pin Gao。2025 年 1 月，双方以保密条款结案。专利局未作决定就终止了自己的案件。所以还没有人检验过这项专利，它仍然有效。我们没有找到其他诉讼，也没有找到公开的许可。

## 后来被什么取代或改进

没有什么取代它。后来的想法修补了它的副作用。

- **一段长提示词仍会让所有人**卡住一步。*切块*把它切成片（[卡片 2.8](../cards/2.08-prefill-decode-split.md)）。
- 许多请求都能入座之后，**内存不够用了**。*分页*腾出了空间。
- **在今天的 vLLM 里，批作为一个单位已经消失。** 调度器在每一步分发若干词元，谁需要就给谁（[第 3.1 页](../../../docs/part-3-frameworks/deep-dives/3.01-vllm.md)）。

## 与半导体的类比

老式的批式炉管要等整舟晶圆里最后一片完成。集群设备则在一片晶圆离开后，立刻把腔室补满。

它在“是否知道”上不成立。晶圆厂知道每片晶圆需要多长时间，而在答案结束之前，没有人知道它会有多长。

## 相关页面

- [3.17 自己动手写一个微型推理引擎](../../../docs/part-3-frameworks/3.17-tiny-engine.md): the idea in code, with measured steps
- [1.4 批处理与速度—成本曲线](../../part-1-foundations/1.4-batching-speed-cost.md)
- [2.18.4 PagedAttention 与 vLLM 的诞生](04-pagedattention.md)
- [2.11 调度与缓存感知路由](../cards/2.11-scheduling-routing.md)
- [2.0 推理是如何变快的：一部历史](../2.00-history.md)

## 来源（保留原文）

- [B] Yu et al. (2022-07-11). Orca. <https://www.usenix.org/system/files/osdi22-yu.pdf>
- [B] Gao et al. (2018-04-23). BatchMaker, in `data/milestones.csv`, row `h-batchmaker18`
- [D] Anyscale (2023-06-22). <https://www.anyscale.com/blog/continuous-batching-llm-inference>
- [B] Kwon et al. (2023-09-12). <https://arxiv.org/abs/2309.06180>
- [C] Chun, interview (2026-02-12). <https://cerebralvalley.beehiiv.com/p/friendliai-the-inference-engine-behind-vllm>
- [A] Court and patent office records, rows `b02-ms-patent21` to `b02-ms-settle25` in `data/milestones.csv`
