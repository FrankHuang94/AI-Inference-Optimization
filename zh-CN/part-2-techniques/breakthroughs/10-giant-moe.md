# 2.18.10 跨多台机器部署巨型专家模型

> 仅供参考的中文译文，以[英文原文](../../../docs/part-2-techniques/breakthroughs/10-giant-moe.md)为准。图中文字为英文。

<!-- source: docs/part-2-techniques/breakthroughs/10-giant-moe.md sha256:db9e778f1a486bc0 -->

**类型：** 突破故事 2.18.10 · **核对日期：** 2026-12-30 · **原理：** [卡片 2.9](../cards/2.09-moe-serving.md) · **阅读时间：** 9 分钟

> **一句话概括：** 2025 年初，DeepSeek 证明，只要有足够的用户分摊，一个非常大的模型铺到更多机器上，运行起来反而*更便宜*。

## 此前的问题

*专家模型*被切成许多模块，每个*词元*（词的一小块）只用其中几个。DeepSeek V3 在大多数层里有 256 个这样的专家，每个词元用 8 个。这节省了运算。

它带来另一种成本。每一步，芯片都必须从内存取出专家。如果 32 个词元分摊一步，每个专家平均只得到**一个词元**。这就像翻开 256 本厚书，每本只读一行。

对普通模型，人人都知道诀窍：同时服务更多用户。但一台服务器很快就没有空间了，因为专家占满了它的内存。

## 谁解决了它

没有单一的发明者。以 **Noam Shazeer** 为核心的 Google 团队在 [2017 年 1 月](https://arxiv.org/abs/1701.06538)描述了这个麻烦，并给出了用于*训练*的药方：让许多机器把词元汇到一起。Microsoft 的 **Samyam Rajbhandari** 和 DeepSpeed 团队在 [2022 年 1 月](https://arxiv.org/abs/2201.05596)把它带到*服务*中。

杭州的实验室 **DeepSeek** 让它在众人眼前奏效。它公开的传输库列出九位作者，Chenggang Zhao 居首。我们无法断言它是第一个这样做的。Google 和 OpenAI 都没有说过自己如何服务专家模型。

## 洞见

![图 1. 不要让模型去适应服务器，让所有用户在同样的专家那里相遇。](../../../docs/assets/svg/experts-before-after.svg)

**图 1. 不要让模型去适应服务器，让所有用户在同样的专家那里相遇。** 来源：示意图，使用 DeepSeek V3 的数字，2024 年 12 月。

**模型不必装进一台服务器。** 把十八台服务器当作一台机器。每块芯片只存少数专家。所有用户的词元在每一步都经由网络去找它们。这样从内存取一次，就能服务几百个词元。

对普通模型，每份副本用更多芯片，意味着更多交流和更少的每芯片产出。在这里可能恰好相反。

![图 2. 同样的专家，用得更好。](../../../docs/assets/charts/experts-tokens.svg)

**图 2. 同样的专家，用得更好。** 来源：我们的计算，2026 年 12 月，假设所有专家同样热门。

## 别人为何没想到

就公开的情况而言，他们并没有忽略它，而是用不上它。

![图 3. 药方在 2017 年就已印出。八年里没有公开的服务展示过它奏效。](../../../docs/assets/svg/experts-near-misses.svg)

**图 3. 药方在 2017 年就已印出。八年里没有公开的服务展示过它奏效。** 来源：论文和带标签的代码，2017 至 2025 年；解读由我们做出。

**Google 的论文走了另一条路。** 2021 年的 Switch 论文称服务这类模型不方便。它的对策是把专家模型缩成一个小的普通模型。Google 的 [GLaM](https://arxiv.org/abs/2112.06905) 论文补充了理由：机器更多，成本就更高，尤其是在使用者很少时。[2024 年 2 月](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/)，Google 宣布了自己的专家模型 Gemini 1.5，起初只面向有限的客户。它没有说明如何提供服务。

**当时没有多少可服务的模型。** 第一个流行的开放专家模型 Mixtral 在 2023 年 12 月出现，而它装得进一台服务器。

**开源引擎走错了方向。** 2023 年 12 月，vLLM 把完整的专家放到不同芯片上，却让每个词元经过每个专家。这什么也没有省下。七周后，它改为把每个专家切分到所有芯片上。正确的方法在 2025 年 3 月的 0.8 版中回归。

**专家错估了成本。** 2025 年 2 月，中国卖家潞晨科技（Luchen）的创始人[估计](https://m.huxiu.com/article/4082898.html)，每天写出 1,000 亿词元需要 4,000 至 5,000 台服务器。

![图 4. 一位专家的估计还不到实际的三十分之一。](../../../docs/assets/charts/experts-misjudged.svg)

**图 4. 一位专家的估计还不到实际的三十分之一。** 来源：新闻报道，2025 年 2 月和 3 月，等级 E；DeepSeek，2025 年 3 月，等级 C。

这位创始人关于备用产能的说法有道理：稳定的服务不可能整天满负荷运行。DeepSeek 的布局、代码和流量全都不同，没有来源把差距在它们之间拆开。

## 最初的结果

五个月内出现了三份公开的证明。

- **2024 年 12 月。** [V3 报告](https://arxiv.org/abs/2412.19437)说，DeepSeek 用 320 块芯片一组来写出。它没有给出速度。
- **2025 年 3 月 1 日。** DeepSeek 公布了其服务完整的一天，每个写出组有 144 块芯片。[案例 2.19.2](../case-studies/02-deepseek-inference-system.md) 对它做了重建。
- **2025 年 5 月 5 日。** SGLang 团队在 96 块借来的 H100 芯片上[复制了这个设计](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/)。它的九台写出服务器每台每秒达到 22,282 词元，是该团队旧布局（专家切分到 16 块芯片）的 5.2 倍。

最后这个数字附有条件。写出是单独测试的，仿佛读取在别处免费完成。基线是团队自己的，没有分离部署、没有新内核，也没有*均衡器*，即复制最忙专家的程序。所以 5.2 并不只是宽组的收益（等级 D）。

**它也可能失败。** 一个用户时，一项独立测试发现速度只剩一半（等级 A）。在普通网络上，Perplexity 用一个模型测得十二分之一（等级 D，[卡片 2.9](../cards/2.09-moe-serving.md)）。

## 如何传播开来

![图 5. 八年的论文，然后十周就被复制。](../../../docs/assets/svg/experts-timeline.svg)

**图 5. 八年的论文，然后十周就被复制。** 来源：`data/milestones.csv`，2017 至 2026 年。

DeepSeek 在 2025 年 2 月 25 日公开了[传输代码](https://github.com/deepseek-ai/DeepEP)。三周后 vLLM 有了分散专家的开关。SGLang 的复制用了十周。到 6 月，同一个团队让它在 NVIDIA 的机柜上运行，72 块芯片连在一个高速网络里。

## 它淘汰了什么

- **为了便于服务，把专家模型缩成普通模型**的做法。
- 对最大的模型来说，**以服务器为单位**的做法。单位变成了组。

把每个专家切分到所有芯片上并*没有*过时。当分摊机器的用户很少时，它仍然获胜。

## 谁赚到了钱

![图 6. 买家最先受益。NVIDIA 受益多少没有公开。](../../../docs/assets/svg/experts-money.svg)

**图 6. 买家最先受益。NVIDIA 受益多少没有公开。** 来源：新闻报道和公司声明，2024 和 2025 年，等级 D 和 E。

**买家**最先受益。2024 年 5 月，DeepSeek 以每百万词元读入 1 元的价格出售 V2。十五天后，[阿里云把一项价格下调 97%](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray)。那时 V2 还运行在单台服务器上，所以那场价格战不是由宽布局引发的。

**NVIDIA** 把这种设计变成了卖点。2025 年 12 月，它告诉买家，专家模型在它的机柜上比在八芯片服务器上[“快 10 倍”](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/)（公司自称，等级 D：芯片、数值格式和软件也都变了）。它没有说自己的销售额有多少来自这类模型。

**一家卖家离场。** 潞晨科技在 2025 年 3 月 1 日宣布终止其 DeepSeek 服务，正是 DeepSeek 公布利润率的那一天（[新闻报道](https://www.gamersky.com/tech/202503/1892217.shtml)，等级 E）。它只告诉客户业务正在调整。接近该公司的人士说原因是成本。

## 后来被什么取代或改进

组又变小了，然后变得更灵活。DeepSeek 现在建议写出用 [64 至 128 块芯片](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/cdd32f0ce5827ccdb817745d961d27c5353ec61e/doc/inference_deployment_qa.md)，读取用 2 至 8 块。新软件在一个程序里同时传送词元和完成运算。另一类软件在模型写出时复制繁忙的专家。而 4 位专家取起来更快，所以宽度的帮助不如从前。

## 与半导体的类比

它像多项目晶圆。许多小客户分摊一套昂贵的光罩，每家的成本随人数增加而下降。

这个类比在耐心上不成立。一次晶圆投片可以等到凑满。在这里，约每 20 毫秒就发车一次，不管满不满。所以这种设计属于每个小时都有许多用户的服务。

## 相关页面

- [2.9 部署专家模型（混合专家）](../cards/2.09-moe-serving.md)
- [2.10 并行与机柜级服务](../cards/2.10-parallelism-rack-scale.md)
- [2.19.2 DeepSeek：V3/R1 推理系统及其账目复算](../case-studies/02-deepseek-inference-system.md)
- [2.19.7 机柜上的 vLLM 与 SGLang：每一步贡献了多少](../case-studies/07-rack-scale-vllm-sglang.md)

## 来源（保留原文）

- [B] Shazeer et al. (2017-01-23). <https://arxiv.org/abs/1701.06538>
- [B] Rajbhandari et al. (2022-01-14). DeepSpeed-MoE. <https://arxiv.org/abs/2201.05596>
- [B] Du et al. (2021-12-13). GLaM. <https://arxiv.org/abs/2112.06905>
- [B] DeepSeek-AI (2024-12-27). DeepSeek-V3. <https://arxiv.org/abs/2412.19437>
- [D] LMSYS Org (2025-05-05). <https://www.lmsys.org/blog/2025-05-05-large-scale-ep/>
- [E] KrASIA (2024-05). Prices in China. <https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray>
