# 2.18.4 PagedAttention 与 vLLM 的诞生

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/04-pagedattention.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/04-pagedattention.md sha256:ae1ecc2caa1b8ebc -->

**类型：** 突破故事 2.18.4 · **核对日期：** 2026-12-30 · **Mechanism：** [vLLM 深度解析](../../../docs/part-3-frameworks/deep-dives/3.01-vllm.md) · **阅读时间：** 8 分钟

> **一句话概括：** 2023 年，一个伯克利团队像操作系统管理内存那样管理模型的笔记；从一次尴尬的演示开始，最终成了使用最广的开源引擎。

## 此前的问题

2022 年夏天，伯克利的一个实验室把一个巨型开放模型放到网上，让所有人试用。“慢得离谱。”团队成员 Zhuohan Li [后来](https://sequoiacap.com/article/building-the-future-meet-the-2024-sequoia-open-source-fellows)说。

芯片并不忙，它是*满了*。模型为每个请求保留笔记，即 [KV 缓存](../../part-1-foundations/1.3-kv-cache.md)。没有人知道答案会有多长，所以软件为可能的最长答案预留一整段连续空间。在当时的系统里，这些空间只有 **20% 至 38%** 真正存着笔记。

## 谁解决了它

**Woosuk Kwon** 和 **Zhuohan Li** 主持了这项工作，同伴有 Siyuan Zhuang、Ying Sheng、Lianmin Zheng、Cody Hao Yu、Joseph Gonzalez、Hao Zhang 和 Ion Stoica。多数人在伯克利的 Sky Computing Lab。

![图 1. 首尔一篇论文的两位作者，站在两项突破的背后。](../../../docs/assets/svg/paged-people.svg)

**图 1. 首尔一篇论文的两位作者，站在两项突破的背后。** 来源：论文和幻灯片，2020 至 2024 年。

有一层联系几乎从没有人提过。2020 年，Kwon 和 Gyeong-In Yu 是首尔国立大学一篇[论文](https://arxiv.org/abs/2012.02732)的共同第一作者。Yu 后来做出了 [Orca](02-continuous-batching.md)。Kwon 去了伯克利，解决了 Orca 留下的问题。项目的第一个版本叫 CacheFlow，在发布前三天改名为 vLLM。

## 洞见

![图 2. 像操作系统那样，把内存分成小页发放。](../../../docs/assets/svg/paged-before-after.svg)

**图 2. 像操作系统那样，把内存分成小页发放。** 来源：示意图；比例取自论文，2023 年 9 月。

计算机在 1960 年代就解决了这个问题。程序以为自己拥有一长段内存，其实得到的是散布各处的小*页*，由一张表来记录。论文作了这个类比：[“块如页，词元如字节，请求如进程”](https://arxiv.org/abs/2309.06180)。

只有当答案变长时才发放块。所以能容纳更多请求，而每一步请求越多，产出越多。两个想法互相需要。[连续批处理](02-continuous-batching.md)提供座位，分页为它们腾出地方。

## 别人为何没想到

**工具是为固定形状而造的。** AI 程序期望每张数字表都连成一片，而且大小已知。对训练来说确实如此。

**之前最好的系统不觉得这有问题。** Orca 事先预留空间，还称赞其效果：请求永远不会耗尽内存。

**它看起来还像是倒退。** 通过一张表来读取笔记，让注意力这一步慢了 20% 至 26%。单看这一步的专家会说不行。收益只有在整个系统里才看得到。

## 最初的结果

![图 3. 24 倍，对比的是并非为服务而写的代码。](../../../docs/assets/charts/paged-numbers.svg)

**图 3. 24 倍，对比的是并非为服务而写的代码。** 来源：vLLM 发布博文，2023 年 6 月，等级 D；论文，2023 年 9 月，等级 C。

**“最高 24 倍”** 出自[发布博文](https://vllm.ai/blog/2023-06-20-vllm)。对手是 Hugging Face 的基础库，请求按固定的组处理。所以这个数字包含了连续批处理，而那并不是 vLLM 的发明。与当时最好的开源服务器 TGI 相比，同一篇博文给出 **2.2 至 2.5 倍**。

**“2 至 4 倍”** 出自论文。Orca 的代码没有公开，作者自己写了它的三个版本。最强的一个事先知道每个答案的长度，这是真实系统做不到的。与它相比，提升是 1.05 至 2.3 倍，六项测试的**中间值为 1.6**。最弱的情形是文字短、内存充裕。内存充裕时，分页毫无作用。

博文和论文用的都是较旧的开放模型。发布博文在一块 A10G 芯片上测试了 70 亿权重，在一块 A100 上测试了 130 亿。论文在八块 A100 上最高测到 1,750 亿。

Anyscale 公司在发布两天后的一次测试与较小的数字一致：在同样的芯片上是 TGI 的 2.0 至 2.9 倍。它并非完全独立，因为论文的一位作者是该公司的联合创始人。

## 如何传播开来

![图 4. 十一天就被模仿。三年后，它自己的内核被删除。](../../../docs/assets/svg/paged-timeline.svg)

**图 4. 十一天就被模仿。三年后，它自己的内核被删除。** 来源：`data/milestones.csv`，2022 至 2026 年。

它先有用户，后有论文。从 2023 年 4 月起，它运行着让人比较模型的公开网站 Chatbot Arena。据团队说，它每天处理 30,000 个请求，高峰时 60,000 个，只用一半的芯片。机器很少的实验室必须精打细算，而这证明了精打细算是值得的。

发布十一天后，Hugging Face 把它做进了自己的服务器。到 10 月，NVIDIA 的引擎里也有了这个想法。

## 它淘汰了什么

**为最长的答案预留一整段连续空间的做法。** 如今主要引擎都发放小块。NVIDIA 的引擎有一个[设置](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/tensorrt_llm/llmapi/llm_args.py)，仍会为每个请求的最大长度留足块数。自 1.3 版起，它对 81 类模型中的 30 类（其中有 Llama 和 DeepSeek）[忽略该设置](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/tensorrt_llm/_torch/pyexecutor/scheduler/scheduler_v2.py#L201-L206)。

## 谁赚到了钱

三年里，项目中几乎没有人赚到钱。第一笔钱是投资机构 a16z 在 2023 年 8 月给的资助，明确说明不是投资。代码在 2024 年 7 月开始移交给基金会，并在 2025 年 5 月加入 PyTorch 基金会，所以没有公司拥有它。Red Hat 在 2025 年 1 月收购了拥有许多 vLLM 开发者的 Neural Magic。

几位创建者在 2025 年 11 月创立了 **Inferact**。2026 年 1 月，它融资 1.5 亿美元，领投方中有 a16z。[第 3.1 页](../../../docs/part-3-frameworks/deep-dives/3.01-vllm.md)说明今天由谁控制这个项目。

## 后来被什么取代或改进

![图 5. 内核没了，想法却在其他每个内核之下运行。](../../../docs/assets/svg/paged-survive.svg)

**图 5. 内核没了，想法却在其他每个内核之下运行。** 来源：vLLM 代码和文档，2026 年。

2026 年 7 月 2 日，该项目合并了一项名为“删除 PagedAttention”的改动，删掉 1,472 行。[设计页面](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/paged_attention.md)现在开头写着“这是一份历史文档”。

去掉的是项目自己的*内核*，即在芯片上完成注意力步骤的小程序。[FlashAttention](03-flashattention.md) 和 NVIDIA 的库学会了读取分块，而且更快。留下来的是那张块表。它才是要紧的部分。

有两个对手检验了这个想法本身。

- **让芯片来分页。** [vAttention](https://arxiv.org/abs/2405.04437)（2024 年 5 月）使用 GPU 的内存硬件，让笔记连成一片。它在长文档上快 1.1 至 1.2 倍，写出时持平。它需要改动 NVIDIA 的驱动程序。
- **使用几种大小的页。** 较新的模型为不同的层保留不同种类的笔记，单一的页大小会浪费空间。部分作者相同的 Jenga 在这类模型上提升了 1.8 倍。

## 与半导体的类比

它像从整批晶圆改为单片载具。小单位能填满产线上的每个空隙。

它在“谁必须知道”上不成立。操作系统发放页，程序从不察觉。在这里，每个内核都得重写，才能通过那张表去查找。这就是旧内核死去、而表活下来的原因。

## 相关页面

- [3.1 vLLM](../../../docs/part-3-frameworks/deep-dives/3.01-vllm.md)
- [1.3 KV 缓存](../../part-1-foundations/1.3-kv-cache.md)
- [2.18.2 连续批处理](02-continuous-batching.md)
- [2.18.7 RadixAttention 与缓存词元的价格](07-radixattention.md), which came from the same laboratory

## 来源（保留原文）

- [B] Kwon et al. (2023-09-12). PagedAttention. <https://arxiv.org/abs/2309.06180>
- [D] vLLM (2023-06-20). Launch post. <https://vllm.ai/blog/2023-06-20-vllm>
- [C] Sequoia (2024-11-11). <https://sequoiacap.com/article/building-the-future-meet-the-2024-sequoia-open-source-fellows>
- [B] Kwon and Yu et al. (2020-12-04). Nimble. <https://arxiv.org/abs/2012.02732>
- [B] Prabhu et al. (2024-05-07). vAttention. <https://arxiv.org/abs/2405.04437>
- [A] vLLM source history, rows `b04-ms-…` in `data/milestones.csv`
