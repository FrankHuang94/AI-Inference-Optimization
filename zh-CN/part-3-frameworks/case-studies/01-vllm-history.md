# 3.19.1 飞行途中换引擎：vLLM

> 仅供参考的中文译文，以[英文原文](../../../docs/part-3-frameworks/case-studies/01-vllm-history.md)为准。图中文字为英文。

<!-- source: docs/part-3-frameworks/case-studies/01-vllm-history.md sha256:859ef93e77b047df -->

**类型：** 案例研究 3.19.1 · **核对日期：** 2026-12-30 · **主要来源：** vLLM 各版本的代码，等级 A；它自己的博文和问题单，等级 B 至 D · **阅读时间：** 10 分钟

## 要点

- 2025 年，vLLM 在几千个项目正在使用它的同时更换了引擎。2026 年，它以同样的方式更换了运行模型的部分。
- **方法：** 在旧的旁边建造新的，把它设为默认，并让一个函数把仍需要某项缺失功能的人送回去。然后删除旧的。
- 每一轮约用一年：347 天和 360 天。
- **代价是功能。** 其中一项，即用小模型猜测，在 188 天里的每个新版本中都没有。
- 速度的提升比标题小。一项外部测试发现，仍然启动旧引擎的 0.7.0 版与首个默认使用新引擎的 0.8.0 版之间是 1.08 倍。

项目的历史见[第 3.0 页](../3.00-history.md)，引擎本身见[第 3.1 页](../deep-dives/3.01-vllm.md)。本页拆解一项决定。

## 机构与负载

vLLM 是一个免费项目。它的用户是公开的程序、云和芯片厂商，大多从不与团队交谈。到 2024 年夏天，它已经靠增加功能成长了一年。每项功能来自不同的小组，各有各的目的。

所以本案例的工作负载不是一连串请求，而是一连串改动：当时每月来自约一百人，2026 年 11 月来自 677 人。

## 约束

2024 年 9 月，团队在一块快速芯片上测量了自己的引擎。只有 38% 的时间用于芯片上的工作。其余是普通处理器上的规划和网络工作。

第一次修补是一次规划几步。它提高了产出，却让文字一阵一阵地到来。更糟的是，它不能与其他功能一起工作。团队后来点明了问题的根源：各项功能[“往往是各自独立开发的”](https://vllm.ai/blog/2025-01-27-v1-alpha-release)，所以很难组合。

**谁也不能为了重建而让引擎停下来。** 按我们的解读，否则用户会转向 SGLang 或 NVIDIA 的引擎，而它们也在同样那几个月里重建。

## 他们改了什么

![图 1. 这个方案奏效了，于是他们又用了一次。](../../../docs/assets/svg/rew-rounds.svg)

**图 1. 这个方案奏效了，于是他们又用了一次。** 来源：vLLM 的 git 历史和软件包索引，2024 至 2026 年。

1. **划一条界线。** [2024 年 9 月的方案](https://github.com/vllm-project/vllm/issues/8779)涵盖规划者、内存管理器和工作在各芯片间的分配。网络接口、模型和内核保持原样。按我们的解读，正是这个界限让第二个引擎变得负担得起。
2. **在旧的旁边建造，** 放在同一个软件包里。
3. **及早设为默认，** 并带有自动退路。
4. **冻结旧的。** 不再加新功能，并公布终止日期。
5. **删除它。** 软件包里约 71,000 行消失了，分 83 次改动。

**巧妙之处在第 3 步。** 每次启动时，一个函数查看设置。如果新引擎缺少什么，它就在日志里写明缺少的功能，并启动旧的。以下是 2026 年用于第二轮的版本：

```python
def use_v2_model_runner(self) -> bool:
    use_v2_model_runner = envs.VLLM_USE_V2_MODEL_RUNNER
    if use_v2_model_runner is not None:
        return use_v2_model_runner                       # did the user choose? Obey
    if not self._is_default_v2_model_runner_model():
        return False                                     # not yet a model that we trust
    ...
    unsupported = self._get_v2_model_runner_unsupported_features()
    if unsupported:                                      # something missing? Say what, and go back
        logger.warning_once(
            "Model runner v2 does not yet support %s; using the v1 model "
            "runner instead.",
            ", ".join(unsupported),
        )
        return False
    return True                                          # otherwise: the new one
```

取自 0.22.0 版的 [`config/vllm.py`](https://github.com/vllm-project/vllm/blob/0b3ba88f165976e77ca5e6a7a3f5bba4562b80af/vllm/config/vllm.py#L493-L516)，Apache 2.0；有删减，注释为我们所加。

![图 2. 清单是公开的，旧部分离开时它还没有清空。](../../../docs/assets/charts/rew-fallback.svg)

**图 2. 清单是公开的，旧部分离开时它还没有清空。** 来源：vLLM 的代码，2025 和 2026 年，我们的统计。

这个函数做两件事。它保护用户，同时也是团队的工作清单。**团队没有等到清单清空。** 最后一个还能退回去的版本，25 条理由中还剩 13 条。到下一个版本，旧引擎就没有了。代码里还留着六个条件，如今它们以报错收场。第二次只剩五条。

**到底为什么要删除？** 团队[说明了理由](https://github.com/vllm-project/vllm/issues/18571)。共享代码的一处改动常常弄坏两个引擎中的一个。人和 AI 助手会把它们搞混。而且测试两个引擎要花双倍的代价。

![图 3. 一个软件包里的两个引擎。](../../../docs/assets/charts/rew-lines.svg)

**图 3. 一个软件包里的两个引擎。** 来源：vLLM 七个版本的代码，2024 和 2025 年，我们的统计。

## 用到的技术

| 技术 | 在这里的角色 |
|---|---|
| [2.1 内核、编译器与图优化](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 第一轮的目标：在芯片工作时规划下一步 |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 一开始就建在新引擎里，因此默认开启 |
| [2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 所有工作用一条简单的规则：这一步里每个请求可以有多少词元？ |
| [2.7 推测解码与多词元预测](../../part-2-techniques/cards/2.07-speculative-decoding.md) | 最先失去，最后回来 |

## 结果

| 说法 | 条件 | 结果 | 等级 |
|---|---|---|---|
| vLLM 关于新引擎的博文 | 对比*没有*使用“一次规划几步”选项的旧引擎。没有说明是什么测试 | “最高 1.7” 倍 | D |
| 同一博文，在等待时间相同时读取 | 一块 H100 上 80 亿权重；一个 700 亿权重的模型；一个图片模型 | 1.43；1.23 至 1.32；1.53 至 1.66 | D |
| Red Hat | H100，随机文字，不复用笔记 | 最多 1.24 | D |
| [两位外部作者](https://sanchitahuja.com/blog/2026/vllm-change-log/) | 0.7 版对 0.8 版，70 亿权重，一块 A100。他们测试的是发布版本，而不是那个开关；其他所有改动都包含在这个数字里 | **1.08**。作者称之为平台期 | C |
| [论坛里的一位用户](https://discuss.vllm.ai/t/v1-has-lower-end-to-end-performance-than-v0-num-scheduler-steps-8/795) | *使用*该选项的旧引擎，在 A100 上 | 新引擎慢 5% 至 10%。一位开发者回复说，在较新的芯片上，只有一次处理一个请求时才会看到这种情况 | E |
| 新的模型运行器 | 四块 GB200 上的 GLM-4.7 | 每个词元的时间少 6.3% | D |
| [新运行器的一位用户](https://github.com/vllm-project/vllm/issues/57680) | 在加密的虚拟机里，一块 H100 | **0.28**：每秒 362 词元，而较旧版本为 1,295。同一版本用旧运行器为 1,254，即 0.29 | D |

![图 4. 要问与什么相比，用的是哪项测试。](../../../docs/assets/charts/rew-claims.svg)

**图 4. 要问与什么相比，用的是哪项测试。** 来源：vLLM 的博文和问题单，以及一项外部测试，2025 和 2026 年。

**另一个结果是用户暂时失去了什么。**

![图 5. 大多数功能在 200 天内回来了。](../../../docs/assets/charts/rew-back.svg)

**图 5. 大多数功能在 200 天内回来了。** 来源：vLLM 的代码和发布说明，2025 和 2026 年，我们的统计。

对其中大多数，旧引擎可以顶替。用小模型猜测是例外。旧的方式在 2025 年 7 月移除，新的到 2026 年 1 月才来。其间用户只能留在旧版本上。至少有五项功能再也没有回来。

## 复算

**日期。** 从 2024 年 10 月 22 日到 2025 年 10 月 4 日是 347 天。从 2025 年 11 月 21 日到 2026 年 11 月 16 日是 360 天。两次删除都比计划晚，分别约晚两个月和 29 天。

**网络服务器的标题数字。** 在一项测试中，用 Rust 编写的新服务器每秒处理 837 个请求。与四个旧进程的 162 相比是 5.16 倍。与 32 个旧进程的 786 相比是 **1.06 倍**。同一张表支持这两句话。作者说这种配置不现实：它用了极小的模型，使得只有网络工作计入。

**真实模型上的新运行器。** [同一篇博文](https://vllm.ai/blog/2026-03-24-mrv2)在 6 亿权重的模型上展示了 1.56 倍的产出，在一个大模型上则是每个词元的时间少 6.3%，后者开启了猜测。小模型让处理器上的工作显露出来，大模型把它掩盖。

## 未披露的内容

- 两轮花了多少工时，用了多少人。
- 有多少用户靠那个开关留在旧引擎上。
- 同时测试两个引擎花了多少代价。
- “1.7” 是在哪里、如何测得的。

## 别人能学什么，学不来什么

**对手可以照搬**带公开清单的开关、对旧部分的冻结，以及终止日期。第三轮，即用 Rust 编写的网络服务器，已经使用同样的说法。自 12 月 15 日起，在主代码中（还没有进入任何发布版本），只要新的能满足设置就用新的，否则用旧的。

**对手无法照搬**的是帮手。芯片厂商和志愿者自己把各自的部分搬到了新引擎。拥有私有引擎的公司需要保护的用户较少，也没有人免费替它测试。

**机器在第二轮中帮了忙。** 删除第一个模型运行器的那次改动去掉了 40,769 行。它把 Anthropic 开发的 Claude Opus 5.5 列为共同作者。（Anthropic 也是本页作者的开发者。）

## 启示

**满足三个条件，就能在负载之下更换核心：** 新部分及早成为默认，退路是自动的并说明原因，旧部分有公开的终止日期。

**而且它不会持久。** 新引擎独当一面后 48 天，第二轮就开始了。2026 年 3 月，团队把原因归于运行模型那部分的[“技术债”](https://vllm.ai/blog/2026-03-24-mrv2)。那部分已从 1,089 行长到近 7,000 行。按我们的解读，干净的设计能换来的时间不到一年。

半导体行业最接近的类比是在第一条产线仍在出货时，逐个产品地认证第二条产线。这个类比在结尾处不成立：旧产线值钱，可以卖掉；旧代码是负担，一个下午就删掉了。

## 相关页面

- [3.1 vLLM](../deep-dives/3.01-vllm.md) 与 [3.0 推理软件的发展历程](../3.00-history.md)
- [3.16 性能的测量与调试](../3.16-measuring-performance.md)
- [3.19.2 造出引擎又退居幕后的语言：SGLang](02-sglang-history.md)

## 来源（保留原文）

- [A] vLLM source code from version 0.6.3 to 0.36.0; counts in `data/calc/vllm_size.csv`, `vllm_fallbacks.csv`, `v0_removed.csv` and `v1_feature_return.csv`
- [B] vLLM, plan for the new engine (2024-09-24) and end of the old one (2025-05-22). <https://github.com/vllm-project/vllm/issues/8779>, <https://github.com/vllm-project/vllm/issues/18571>
- [C] vLLM (2025-01-27). V1 alpha release. <https://vllm.ai/blog/2025-01-27-v1-alpha-release>
- [C] vLLM (2026-03-24). Model Runner V2. <https://vllm.ai/blog/2026-03-24-mrv2>
- [C] Ahuja and Garg (2026-02). Ten versions of vLLM. <https://sanchitahuja.com/blog/2026/vllm-change-log/>
