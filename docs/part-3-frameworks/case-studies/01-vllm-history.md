# 3.19.1 Replacing the engine in flight: vLLM

**Type:** case study 3.19.1 · **Checked:** 2026-12-30 · **Main sources:** vLLM's code at each version, grade A; its own posts and issues, grade B to D · **Reading time:** 10 minutes

## The short version

- In 2025 vLLM replaced its engine while thousands of projects used it. In 2026 it replaced the part that runs the model, in the same way.
- **The method:** build the new part beside the old one, make it the default, and let a function send back everyone who still needs a missing feature. Then delete the old one.
- Each round took about a year: 347 and 360 days.
- **The price was features.** One of them, guessing with a small model, was missing from every new version for 188 days.
- The gain in speed was smaller than the headlines. An outside test found 1.08 times between version 0.7.0, which still started the old engine, and 0.8.0, the first with the new one as default.

The history of the project is on [page 3.0](../3.00-history.md), and the engine itself on [page 3.1](../deep-dives/3.01-vllm.md). This page takes one decision apart.

## The organization and its workload

vLLM is a free project. Its users are public programs, clouds and chip makers, and most of them never talk to the team. In the summer of 2024 it had grown for a year by adding features. Each came from another group, for its own purpose.

So the workload of this case is not a stream of requests. It is a stream of changes: from about a hundred people a month then, and from 677 in November 2026.

## The constraint

In September 2024 the team measured its own engine on a fast chip. Only 38% of the time went into work on the chip. The rest was planning and web work on the ordinary processor.

The first repair was to plan several steps at once. It raised the output and made the text arrive in bursts. Worse, it did not work together with other features. The team later named the root of the trouble: features ["were often developed independently"](https://vllm.ai/blog/2025-01-27-v1-alpha-release), so they were hard to combine.

**Nobody could stop the engine for a rebuild.** In our reading users would have left for SGLang or for NVIDIA's engine, which were being rebuilt in the same months.

## What they changed

![Three bars on a calendar. The engine: first code in October 2024, announced as an option in January 2025, the default in March, the old one deleted in October 2025, 347 days. The model runner: November 2025 to November 2026, 360 days. The web server in Rust: proposed in April 2026 and still open.](../../assets/svg/rew-rounds.svg)

**Figure 1. The plan worked, so they used it again.** Source: vLLM git history and package index, 2024 to 2026.

1. **Draw a border.** The [plan of September 2024](https://github.com/vllm-project/vllm/issues/8779) covered the planner, the memory manager and the spread of work over chips. The web interface, the models and the kernels stayed as they were. In our reading this limit made a second engine affordable.
2. **Build beside the old one,** in the same package.
3. **Make it the default early,** with an automatic way back.
4. **Freeze the old one.** No new features there, and a public date for the end.
5. **Delete it.** About 71,000 lines of the package went, in 83 changes.

**The clever part is step 3.** At each start a function looks at the settings. If the new engine lacks something, it names the missing feature in the log and starts the old one. This is the version of 2026, for the second round:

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

From [`config/vllm.py`](https://github.com/vllm-project/vllm/blob/0b3ba88f165976e77ca5e6a7a3f5bba4562b80af/vllm/config/vllm.py#L493-L516) at version 0.22.0, Apache 2.0; shortened, notes are ours.

![Two falling step lines. For the second engine the reasons to fall back drop from 25 to 13 in the last version that still held the old one, 179 days after the start. For the second model runner from 16 to 5 after 157 days.](../../assets/charts/rew-fallback.svg)

**Figure 2. The list was public, and it was not empty when the old part went.** Source: vLLM's code, 2025 and 2026, our count.

The function did two jobs. It protected users, and it was the team's list of work. **The team did not wait for the end of the list.** The last version that could still go back had 13 of the 25 reasons left. In the next version the old engine was gone. Six conditions remained in the code, and they now ended in an error. The second time only five were left.

**Why delete at all?** The team [gave its reasons](https://github.com/vllm-project/vllm/issues/18571). A change in shared code often broke one of the two engines. People and AI assistants confused them. And testing two engines cost twice.

![Two lines. The old engine stays near 33,000 lines until version 0.9.2 and then falls to almost nothing by 0.12. The new one grows from 8,000 in version 0.7 to 62,000 in 0.12.](../../assets/charts/rew-lines.svg)

**Figure 3. Two engines in one package.** Source: vLLM's code at seven versions, 2024 and 2025, our count.

## Techniques used

| Technique | Role here |
|---|---|
| [2.1 Kernels and overhead](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | The aim of the first round: plan the next step while the chip works |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Built into the new engine from the start, and therefore on by default |
| [2.11 Scheduling](../../part-2-techniques/cards/2.11-scheduling-routing.md) | One simple rule for all work: how many tokens may each request have in this step? |
| [2.7 Speculation](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Lost at first, and back last |

## Results

| Claim | Conditions | Result | Grade |
|---|---|---|---|
| vLLM's post on the new engine | Against the old one *without* its option to plan several steps. The test is not named | "Up to 1.7" times | D |
| The same post, read at equal waiting time | 8 billion weights on one H100; a 70-billion model; a picture model | 1.43; 1.23 to 1.32; 1.53 to 1.66 | D |
| Red Hat | H100, random text, no reuse of notes | Up to 1.24 | D |
| [Two outside authors](https://sanchitahuja.com/blog/2026/vllm-change-log/) | Version 0.7 against 0.8, 7 billion weights, one A100. They tested releases, not the switch; all other changes are inside the number | **1.08**. The authors call it a plateau | C |
| [One user in the forum](https://discuss.vllm.ai/t/v1-has-lower-end-to-end-performance-than-v0-num-scheduler-steps-8/795) | Old engine *with* that option, on A100 | The new one was 5% to 10% slower. A developer replied that on newer chips he saw this only with one request at a time | E |
| New model runner | GLM-4.7 on four GB200 | 6.3% less time for each token | D |
| [A user of the new runner](https://github.com/vllm-project/vllm/issues/57680) | Inside an encrypted virtual machine, one H100 | **0.28**: 362 tokens a second in place of 1,295 with an older version. With the old runner of the same version 1,254, so 0.29 | D |

![Bars. The headline 1.7, the same post at equal waiting time 1.43, an outside test of releases 1.08. The Rust web server 5.16 times against four old processes and 1.06 against 32. The new runner on an encrypted machine 0.28.](../../assets/charts/rew-claims.svg)

**Figure 4. Ask against what, and on which test.** Source: vLLM posts and issues, and an outside test, 2025 and 2026.

**The other result is what users lost for a while.**

![Bars of days until eight features returned: 19 for add-ons, 41 for the split, 71 for two number formats, 112, 154, 179 for older chips, 200 for 8-bit notes, 317 for guessing with a small model.](../../assets/charts/rew-back.svg)

**Figure 5. Most features were back within 200 days.** Source: vLLM's code and release notes, 2025 and 2026, our count.

For most of them the old engine stood in. Guessing with a small model is the exception. The old way was removed in July 2025, and the new one came in January 2026. In between a user had to stay on an old version. At least five features never came back.

## Checking the arithmetic

**Dates.** From 22 October 2024 to 4 October 2025 are 347 days. From 21 November 2025 to 16 November 2026 are 360. Both deletions came later than planned, by about two months and by 29 days.

**The headline of the web server.** One test gives 837 requests a second for the new server written in Rust. Against four old processes with 162 that is 5.16 times. Against 32 old processes with 786 it is **1.06 times**. The same table supports both sentences. The author calls the setup unrealistic. It used a tiny model, so that only the web work counted.

**The new runner on a real model.** The [same post](https://vllm.ai/blog/2026-03-24-mrv2) that showed 1.56 times the output with a model of 0.6 billion weights showed 6.3% less time for each token with a large one, there with guessing switched on. Small models make work on the processor visible. Large models hide it.

## What was not disclosed

- How many hours the two rounds took, and how many people.
- How many users kept the old engine by means of the switch.
- What it cost to test two engines at once.
- Where and how "1.7" was measured.

## What others could and could not copy

**They could copy** the switch with its public list, the freeze of the old part, and the date of its end. The third round, the web server in Rust, already uses the same words. On the main code since 15 December, though in no release yet, it takes the new one when it can serve the settings, and otherwise the old one.

**They could not copy** the helpers. Chip makers and volunteers moved their own parts to the new engine. A company with a private engine has fewer users to protect, and nobody who tests for free.

**Machines helped in the second round.** The change that deleted the first model runner removed 40,769 lines. It names Claude Opus 5.5, made by Anthropic, as a co-author. (Anthropic also made the author of this page.)

## The lesson

**A core can be replaced under load if three things hold:** the new part becomes the default early, the way back is automatic and says why, and the old part has a public date of death.

**And it does not last.** The second round began 48 days after the new engine stood alone. In March 2026 the team explained it by ["technical debt"](https://vllm.ai/blog/2026-03-24-mrv2) in the part that runs the model. That part had grown from 1,089 lines to almost 7,000. In our reading a clean design buys less than a year.

The nearest semiconductor comparison is qualifying a second production line while the first still ships, product by product. The comparison breaks at the end. An old line is worth money and is sold. Old code is a burden and is deleted in an afternoon.

## Related pages

- [3.1 vLLM](../deep-dives/3.01-vllm.md) and [3.0 History of the engines](../3.00-history.md)
- [3.16 Measuring and debugging performance](../3.16-measuring-performance.md)
- [Case 3.19.2: SGLang](02-sglang-history.md)

## Sources

- [A] vLLM source code from version 0.6.3 to 0.36.0; counts in `data/calc/vllm_size.csv`, `vllm_fallbacks.csv`, `v0_removed.csv` and `v1_feature_return.csv`
- [B] vLLM, plan for the new engine (2024-09-24) and end of the old one (2025-05-22). <https://github.com/vllm-project/vllm/issues/8779>, <https://github.com/vllm-project/vllm/issues/18571>
- [C] vLLM (2025-01-27). V1 alpha release. <https://vllm.ai/blog/2025-01-27-v1-alpha-release>
- [C] vLLM (2026-03-24). Model Runner V2. <https://vllm.ai/blog/2026-03-24-mrv2>
- [C] Ahuja and Garg (2026-02). Ten versions of vLLM. <https://sanchitahuja.com/blog/2026/vllm-change-log/>
