# 3.19.3 守着大门，屋里已空：Hugging Face 的 TGI

> 仅供参考的中文译文，以[英文原文](../../../docs/part-3-frameworks/case-studies/03-tgi-maintenance.md)为准。图中文字为英文。

<!-- source: docs/part-3-frameworks/case-studies/03-tgi-maintenance.md sha256:4f6a7234864933ca -->

**类型：** 案例研究 3.19.3 · **核对日期：** 2026-12-30 · **主要来源：** TGI 的代码、许可证和历史，等级 A；Hugging Face 的陈述，等级 B 至 D · **阅读时间：** 9 分钟

## 要点

- *Text Generation Inference*，简称 TGI，是最早能服务许多用户的语言模型引擎之一。2023 年 7 月，Hugging Face 给它换上一份许可证，主要禁止一件事：把它作为托管服务出售。
- **八个月后，它收回了这份许可证。** 据它自己说，许可证没有带来任何生意。
- 我们看不出许可证期间有明显的贡献者流失，之后也没有增加。TGI 一直是一家公司的引擎。
- **2025 年，Hugging Face 的一位工程师对 vLLM 所做的改动，多于所有人对 TGI 改动的总和。** 2025 年 12 月，TGI 进入维护状态。
- 如今，在 Hugging Face 付费服务中 125 个现成的文字生成模型里，没有一个在 TGI 上运行。**按我们的解读，稀缺的是摆放模型的货架，而不是引擎。**

## 机构与负载

Hugging Face 运营着大多数开放模型发布的地方。它靠企业为私有存储、技术支持和运行模型付费来维生。TGI 是它自家付费服务背后的引擎。

它在 2022 年 10 月出现，比 vLLM 早八个月。有一段时间，人们拿它作为比较的标准。

## 约束

托管是靠规模的生意。大型云可以拿走免费的引擎，以更低的价格出售同样的服务。创始人之一 Julien Chaumond 后来[描述了这种担忧](https://simonwillison.net/2024/Apr/8/julien-chaumond/)：“实力比我们更强”的公司会提供一模一样的翻版。

还有第二个局限，当时没有人点明。**TGI 的全部 1,450 次改动中，83% 来自 Hugging Face 自己的员工。** 两个人做了其中一半。一个快速变化的领域，全部重量压在少数几名员工身上。

## 他们改了什么

**第一次改变：关上一扇门。** 2023 年 7 月 28 日，1.0 版带着[新许可证](https://github.com/huggingface/text-generation-inference/blob/bde25e62b33b05113519e5dbf75abda06a03328e/LICENSE)到来。几乎一切仍然允许，唯独不得“将本软件作为托管或代管的付费服务分发”。公司自己也说，这不是真正的开源。

**两周之内就有了回应。** TGI 的两家用户宣布了最后一个开源版本的免费分支：Scale AI 在六天后，DeepInfra 在十二天后。DeepInfra 的两个月后停止。Scale 的我们打不开。真正的对手是另一个项目：vLLM 早在五周前就以自由许可证出现了。

**第二次改变：重新打开，** 在 2024 年 4 月 8 日。Chaumond 公开说明了理由：这次实验[“并不成功”](https://simonwillison.net/2024/Apr/8/julien-chaumond/)。它没有带来额外的生意，法律上的疑虑也让贡献变得更难。该许可证生效了 255 天。

**第三次改变：重建。** 第 2 版带来了录制的启动步骤，2.3 版开启了对已知文字的记忆，2024 年 12 月的第 3 版带着一条著名的宣称到来，下文会拆解它。这一切都是少数几个人的工作，他们还得加入每一个新模型。2025 年 1 月，TGI 打算变成包在别家引擎外面的一层壳。针对 vLLM 的部分始终没有走出一个侧分支。

**第四次改变：搬进对手内部。** 自 2025 年 2 月的 0.7.2 版起，vLLM 可以用 Hugging Face 库中的代码运行兼容的模型。这让该库在已经超过 TGI 的引擎里有了用处。SGLang 也以[同样的代码](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/python/sglang/srt/arg_groups/fields/model.py#L155-L169)作为退路。

![图 1. 工作早已搬走。](../../../docs/assets/charts/tgi-moved.svg)

**图 1. 工作早已搬走。** 来源：各项目的 git 历史，2025 年，我们的统计。

2025 年 12 月 11 日，TGI 里的一则公告宣布只做维护。它点名 vLLM 和 SGLang，说 Hugging Face 为这些引擎做贡献并加以推荐。其付费服务的手册给新客户同样的建议。2026 年 3 月，该项目不再接受改动。

## 用到的技术

| 技术 | 在 TGI 中 |
|---|---|
| [连续批处理](../../part-2-techniques/breakthroughs/02-continuous-batching.md) | 从一开始就有；这是它的一大功绩 |
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 2023 年取自 vLLM，后来取自 FlashInfer |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 自 2024 年 9 月起开启 |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 是 |

## 结果

![图 2. 外部帮手的人数看不出明显的下降，也没有回升。](../../../docs/assets/charts/tgi-people.svg)

**图 2. 外部帮手的人数看不出明显的下降，也没有回升。** 来源：TGI 的 git 历史，我们的统计，2023 至 2025 年。

许可证期间，每月有零到九位外部人士参与 TGI。之后是二到十位。在同样那八个月里，vLLM 的人数从 26 增至 81。**这个数字并不表明没有人离开。** 贡献最多的外部帮手是 IBM 的一位工程师，有 13 次改动，最后一次在许可证之前三周，之后一次也没有。这是我们对一个小样本的解读。

![图 3. 对新模型，自家引擎已不再提供。](../../../docs/assets/charts/tgi-shelf.svg)

**图 3. 对新模型，自家引擎已不再提供。** 来源：Inference Endpoints 的目录，2026 年 12 月 30 日，我们的统计。

这一年余下的时间延续了这一走向。路由器在 2026 年 11 月交给 OpenRouter，NVIDIA 已同意收购 Hugging Face（[Hugging Face 简介](../../../docs/part-4-companies/profiles/03-platforms.md)）。

| 测试 | 条件 | TGI 的结果 | 等级 |
|---|---|---|---|
| [Hugging Face，TGI 3](https://github.com/huggingface/text-generation-inference/blob/v3.0.0/docs/source/conceptual/chunking.md) | 十二对，Llama 3.1，L4 和 H100；未说明 vLLM 的版本 | 为 vLLM 的 0.97 至 13.75 倍，**中间值 1.12** | D |
| [2025 年 11 月的研究](https://arxiv.org/abs/2511.17593) | TGI 2.3 对 vLLM 0.6.1 | vLLM 的产出为 2.1 至 3.7 倍。低负载时 TGI 的第一个词更快 | C |
| [InferenceBench](https://arxiv.org/html/2607.20468)，2026 年 | TGI 3.3.6 对 vLLM 0.11，双方都经过调优，一个较旧的 7B 模型 | 四项测试中 TGI 赢了两项：64 个用户时为普通 PyTorch 的 89.0 倍对 46.7 倍；四个用户、目标混合时 6.1 对 5.7，在误差之内。四项合计 vLLM 领先，11.5 对 9.7 | B |

**我们不能说 TGI 死于速度慢，也不能排除这一点。** 在制作者自己的表里，它与 vLLM 接近。在两项外部测试中，它总体落后。它在 64 个用户时领先，在一项混合测试中略微领先。按我们的解读，它最缺的是广度。2024 年夏天，vLLM 的活跃人数是它的五到十四倍，其中许多人带来了自己雇主需要的芯片、模型或功能。

## 复算

![图 4. “比 vLLM 快 13 倍”的标题，出自一个点。](../../../docs/assets/charts/tgi-dots.svg)

**图 4. “比 vLLM 快 13 倍”的标题，出自一个点。** 来源：TGI 3.0.0 文档，2024 年 12 月。

它背后的表有十二对。标题是其中一对：20 段长提示词，*第二次*发送给一个 700 亿权重的模型。TGI 记得它们，从 12.1 秒降到 2 秒。vLLM 只从 28.3 降到 27.5，尽管它对已知文字的记忆是开启的。在那种配置下它没有起作用，页面没有说明原因。在四张小卡上它起了作用。

所以这个数字说明的是，对手的一项功能在一种配置下失灵了。同样的提示词第一次运行得到 2.3 倍。全部十二对的中间值是 1.12。

## 未披露的内容

- 有没有哪家公司为许可证付过钱。
- 针对 vLLM 的部分为什么被放弃。
- 还有多少客户在运行 TGI，以及付费服务赚多少钱。
- 除那则简短公告之外，终止的理由。

## 别人能学什么，学不来什么

**退场的方式可以照搬。** Hugging Face 公开说自己停止了，并告诉用户该去哪里。[第 3.0 页](../3.00-history.md)上几个已经消亡的引擎没有给出任何理由。

**货架无法照搬。** 只有通用库的所有者才能把那个库搬进每个引擎，只有人们寻找模型的地方才能把人送往其中任何一个。

![图 5. 当初守护的东西，已成了大路货。](../../../docs/assets/svg/tgi-scarce.svg)

**图 5. 当初守护的东西，已成了大路货。** 来源：许可证、文档和申报文件，2023 和 2026 年；解读是我们的。

如今，Hugging Face 也把请求转给其他公司的服务器，用户按那些公司的价格付费，[“不加价”](https://huggingface.co/docs/inference-providers/pricing)。2023 年它守护的是托管这件事。2026 年它也出售别人的托管，而且不在价格上加任何东西。自 [11 月 16 日](https://openrouter.ai/blog/announcements/hugging-face-inference-providers/)起，转发由 OpenRouter 负责。NVIDIA 已同意以 119 亿美元收购 Hugging Face；交易尚未完成。

## 启示

**许可证可以阻止对手照搬你的引擎，却不能阻止客户选择另一个引擎。** 在守护某样东西之前，先问它是不是稀缺的那部分。

第二个教训与人有关。靠一家公司的员工维持的引擎，必须战胜有几百名帮手的项目。TGI 要么需要多得多的员工，要么需要许多朋友。它选择了别人的朋友。

半导体行业最接近的类比是一家厂商关闭自己的晶圆厂，向领先的代工厂购买晶圆，并保留自己的设计和客户。这个类比在价格上不成立：这个故事里的代工厂是免费的。

## 相关页面

- [3.0 推理软件的发展历程](../3.00-history.md)
- [3.19.1 飞行途中换引擎：vLLM](01-vllm-history.md) 与 [3.19.4 芯片公司为何把软件送出去：TensorRT-LLM 与 Dynamo](04-nvidia-opens-software.md)
- [3.16 性能的测量与调试](../3.16-measuring-performance.md)

## 来源（保留原文）

- [A] TGI source code, license and history; counts in `data/calc/tgi_people.csv`
- [B] Hugging Face (2023-07-28). The new license, and the answers of users. <https://github.com/huggingface/text-generation-inference/issues/726>
- [C] Julien Chaumond, quoted by Simon Willison (2024-04-08). <https://simonwillison.net/2024/Apr/8/julien-chaumond/>
- [D] TGI 3.0.0 documentation (2024-12-09), test against vLLM, `data/calc/tgi_v3.csv`
- [A] Catalog of Inference Endpoints, read on 2026-12-30, `data/calc/hf_catalog_engines.csv`
