# Ready on the day, right after weeks: supporting a new model

**Type:** case study 3.19.5 · **Checked:** 2026-12-30 · **Main sources:** git histories and container registry, grade A; our reading of repairs, grade C; engine teams' posts, grade C · **Reading time:** 8 minutes

## The short version

- When a new open model appears, vLLM and SGLang often run it the same day. **"Day 0" means a special container, not a release.**
- For ten models the main code of vLLM followed after 2 days in the middle, SGLang after 7.5. A stable release took 16 and 17.5.
- **The first support is not yet correct support.** The last repair that changes answers reached a stable vLLM after about 60 days in the middle of six models.
- The work has grown. gpt-oss needed 1,900 new lines in vLLM, Kimi K3 needed 38,700. Half of those are kernels.
- **A maker's own code can be wrong, too.** One error in DeepSeek's demo code sat in three engines for weeks.
- *Conflict note.* Claude, made by Anthropic, is named as a co-author of SGLang's first support for DeepSeek V4 and Kimi K3 and of llama.cpp's for Kimi K3. Claude also wrote this page.

## The organization and its workload

The makers of open models want them to run everywhere on the first day. Sellers of tokens want to offer them within hours. Between the two stand the engine teams: volunteers, and staff of companies such as Inferact, RadixArk, NVIDIA, AMD and Red Hat.

We followed ten models from August 2025 to December 2026 through five engines.

## The constraint

A model is published as a file of numbers and a short program that shows how to use them. The program is slow and meant to be read. An engine must rebuild it so that thousands can use it at once, on several kinds of chips, with every trick from Part 2.

The date is set by the maker, and the design may change until the last moment.

## What they changed

![Eight steps: read the files, build the layers, write fast kernels, teach the memory, handle the prompt and the answer, test, pack containers, measure quality.](../../assets/svg/zero-steps.svg)

**Figure 1. "Supported" is eight jobs.** Source: vLLM's first support for Kimi K3, July 2026; the division is ours.

**How much it is depends on one question: are the parts known?** Qwen3.5 was built from parts that vLLM had, and needed 1,500 lines. Kimi K3 brought a new kind of attention and needed 25 times as much.

![Stacked bars. New lines in vLLM: gpt-oss 1,896, Qwen3.5 1,501, DeepSeek V4 16,313, Kimi K3 38,722. Of the last, kernels are 18,301, the model 7,896, tests 7,180 and formats 4,365.](../../assets/charts/zero-lines.svg)

**Figure 2. New ideas in a model become kernels in the engine.** Source: vLLM git history, 2025 and 2026, our count.

**Step 5 is the one that outsiders miss.** A chat is turned into one long text with special marks before the model sees it, and the answer must be cut apart again. DeepSeek V4 and Kimi K3 ship a program for this and no simple template. With an older Kimi model on vLLM only 218 tool calls worked, against 1,286 on the maker's own service. All of the arithmetic was right. The format was not.

**The makers now help early.** Moonshot shared the design of Kimi K3, wrote the first connection to vLLM and chose the test partners together with the vLLM team. And it announced the model eleven days before it published the weights. The vLLM team had [asked for this gap](https://vllm.ai/blog/2026-07-22-kimi-k3-preview): last-minute changes had made the engines chase a moving target.

## Techniques used

| Technique | What a new model asks of it |
|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | One new set for each chip maker |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | New kinds of notes, such as a running summary |
| [2.9 Expert models](../../part-2-techniques/cards/2.09-moe-serving.md) | New ways to spread experts |
| [2.15 Fixed formats and agents](../../part-2-techniques/cards/2.15-structured-output-agents.md) | A reader for the model's own marks |

## Results

![Table of days from release to main code for ten models and five engines. vLLM lies between 7 days before and 11 after, with 2 in the middle. SGLang 7.5, llama.cpp 10.5, MLX-LM 19 of seven models, TensorRT-LLM 22.](../../assets/svg/zero-table.svg)

**Figure 3. The big engines are quick with everything, the small ones with the simple models.** Source: git histories, 30 December 2026, our count.

**What a day-0 container is.** On 27 July 2026 Kimi K3's files appeared on Hugging Face at 13:31 UTC. The containers of vLLM and SGLang were uploaded between 15:16 and 15:18. The changes entered the main code 3 and 8 days later, and a stable release after 14 and 11.

![Two lanes for Kimi K3. vLLM: image on day 0, main code day 3, stable release day 14, last repair day 37, in a release day 56. SGLang: day 0, 8, 11, 12 and 24.](../../assets/svg/zero-lanes.svg)

**Figure 4. Five different meanings of "ready".** Source: Docker Hub and git, July to September 2026, our count.

| What was measured | Conditions | Result | Grade |
|---|---|---|---|
| Speed later against day 0 | [InferenceX](https://inferencex.semianalysis.com), DeepSeek V4 Pro on B200, SGLang, 20 tokens a second for each user | **5.1 times the output** after 68 days | A |
| The same with vLLM | From day 3 to day 132 | 2.4 times | A |
| Quality on day 0 | [vLLM's post](https://vllm.ai/blog/2026-07-22-kimi-k3-preview) and Moonshot's test, Kimi K3 | At the level of the maker's service in four tests | C |
| Repairs in the first 30 days | Titles that name the model, Kimi K3 | 22 in vLLM, 13 in SGLang | C |

## Checking the arithmetic

![Two lines. vLLM: main code after 2 days, stable release after 16, a stable release with the last repair after 59.5. SGLang: 7.5, 17.5 and 55.](../../assets/charts/zero-ladder.svg)

**Figure 5. The last step takes longest and is announced by nobody.** Source: git histories, 2025 and 2026, our reading.

For the last step we read the titles of all repairs that name one of six models, and opened the change that we chose. Three limits matter.

- "The last repair that we found" is not the last one that exists.
- Many repairs touch one chip or one number format. Most users may have had right answers earlier.
- Popular models get more repairs because more people look. A model without repairs may only be a model without users.

**The shares.** Of 38,722 lines for Kimi K3, 18,301 are kernels: 47%. With the model itself it is 68%, tests are 19% and formats 11%. Against gpt-oss the total is 20.4 times. Part of the work for K3 had been merged earlier and is not counted.

**What a repair looks like.** For two weeks DeepSeek V4 could give wrong answers on vLLM if the maximum length was not a round number. The cure was one word in two places:

```diff
-  const int64_t stride = logits.size(1);     // wrong: the width of the table
+  const int64_t stride = logits.stride(0);   // right: the distance between two rows
```

From [`csrc/topk.cu`](https://github.com/vllm-project/vllm/blob/986edc858a13d92aa9bd2731710bd95e9e5c672d/csrc/topk.cu#L23) in vLLM, change 42169 of May 2026, Apache 2.0, notes ours.

A table in memory may have unused space at the end of each row. The step that picks the best words assumed that it had none, and read from the wrong rows.

## What was not disclosed

- How long before the date the teams got a model, and who was refused.
- Hours and cost of one day-0 effort.
- Which sellers ran the faulty versions, and what their users saw.

## What others could and could not copy

![Bars for one error. DeepSeek's demo code was wrong for 49 days in 2025. The copies in SGLang, TensorRT-LLM and vLLM were wrong for 43, 25 and 50 days.](../../assets/svg/zero-demo.svg)

**Figure 6. Three engines copied the same error.** Source: DeepSeek's model card and git histories, 2025.

**They can copy the maker's code, with its errors.** DeepSeek [wrote on 17 November 2025](https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/README.md) that its demo code had handled positions wrongly. All three engines were repaired within two days.

**They can copy the tests.** Moonshot publishes the test that it uses for sellers. It needed about 15 hours on two servers with eight chips for an earlier model. When Kimi K3 ran on vLLM and SGLang, both matched the maker's service.

**Small teams cannot copy the breadth.** MLX-LM has no version of DeepSeek V4, Kimi K3.1 or Ergo. llama.cpp needed 242 days for the special attention of DeepSeek V3.2.

**And day 0 can be an empty promise.** On day 8 DeepSeek V4 ran on AMD's MI355X with one seventeenth of a B200's output ([case 3.19.6](06-rocm-amd.md)).

## The lesson

**Ask four questions when somebody says "supported".** In which version? On which chip? At what speed? And checked against what?

For a service that sells answers, the safe habit is dull. Offer the model on day 0 if you must, run the maker's test yourself, and run it again with every new version for two months.

The nearest semiconductor comparison is a new product at a foundry. If it uses cells from the library, it takes days. If it needs a new transistor, it needs a new process step. The comparison breaks after shipping. Software can go out with known faults and be repaired every week, and here it does.

## Related pages

- [2.9 Expert models](../../part-2-techniques/cards/2.09-moe-serving.md) and [2.15 Fixed formats and agents](../../part-2-techniques/cards/2.15-structured-output-agents.md)
- [3.1 vLLM](../deep-dives/3.01-vllm.md) and [3.2 SGLang](../deep-dives/3.02-sglang.md)
- [Case 3.19.6: AMD closes the gap](06-rocm-amd.md)

## Sources

- [A] Git histories of vLLM, SGLang, TensorRT-LLM, llama.cpp and MLX-LM; Docker Hub. Counts in `data/calc/zero_days.csv`, `zero_types.csv` and `zero_correct.csv`
- [C] vLLM (2026-07-22). Kimi K3 preview. <https://vllm.ai/blog/2026-07-22-kimi-k3-preview>
- [B] DeepSeek (2025-11-17). Note in the model card of V3.2-Exp. <https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/README.md>
- [A] InferenceX, results for DeepSeek V4 Pro (2026). <https://inferencex.semianalysis.com>
- [B] Moonshot AI (2026). Kimi Vendor Verifier. <https://raw.githubusercontent.com/MoonshotAI/Kimi-Vendor-Verifier/main/README.md>
