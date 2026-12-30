# A gap that starts anew with every model: AMD's software

**Type:** case study 3.19.6 · **Checked:** 2026-12-30 · **Main sources:** public daily tests (InferenceX), grade B; source code, grade A; SemiAnalysis and AMD, grade C to D · **Reading time:** 8 minutes

## The short version

- AMD's chips have had enough memory and arithmetic for years. The missing part was software: *ROCm*, its answer to NVIDIA's CUDA, and the kernels above it.
- **In December 2026 one server of MI355X does 0.96 of the work of one server of B200,** in the middle of twelve pairs. They run from 0.25 to 2.10.
- **The gap does not close once. It opens with every new model and closes again.** In April 2026 it took 52 days to reach nine tenths of a B200. In October and December it took 15.
- On old models the gap stayed or grew. Against NVIDIA's rack AMD still does less than half.
- **Tests, not chips, were the bottleneck,** by the word of AMD's best-known critic.
- *Conflict note.* Anthropic, which makes Claude, agreed in July 2026 to buy up to two gigawatts of AMD chips. AMD may invest up to $5 billion in Anthropic, and Claude helps to write AMD's software. Claude wrote this page.

## The organization and its workload

AMD sells accelerators against NVIDIA. Its large customers can afford to write their own kernels. Everybody else expects the open engines to work.

So AMD's workload is other people's software. An MI355X is worth what vLLM and SGLang can get out of it.

## The constraint

**Every fast path must exist twice.** An engine calls hundreds of small programs that were written for NVIDIA's chips. Where the twin for AMD is missing, the engine falls back to a slow general one. It still works, and it is five or ten times slower.

In December 2024 the analysts of SemiAnalysis [published five months of tests](https://newsletter.semianalysis.com/p/mi300x-vs-h100-vs-h200-benchmark-part-1-training). They could not get normal training speed out of AMD's published software. They blamed weak quality control and a hard start for users. AMD's chief executive, Lisa Su, called them within hours.

## What they changed

| Year | Change |
|---|---|
| 2023 to 2025 | AMD buys teams: Nod.ai, Silo AI (about $665 million), Brium and MK1 |
| 2025 | Its chips enter PyTorch's automatic tests; ROCm 7.0 in September |
| 2025 | It starts an engine of its own, ATOM |
| January 2026 | vLLM 0.14 brings ready-made packages for AMD |
| 2026 | Whole racks of AMD chips test vLLM; ROCm 10.0 in August |
| December 2026 | One central software group under Anush Elangovan |

**The dullest change mattered most, in our reading.** A test that runs with every change to vLLM shows at once when something breaks on AMD.

![Bars. Test steps on the MI355X in vLLM: 0 in October 2025 and January 2026, 44 in April, 39 in July, 125 in October and 158 in December 2026.](../../assets/charts/amdgap-tests.svg)

**Figure 1. A chip without tests is a chip that breaks every week.** Source: vLLM test settings, 2025 and 2026, our count.

By AMD's count 37% of its test groups in vLLM passed in November 2025, and 93% in January 2026.

**One repair, step by step.** Kimi K2.5 splits its attention into 64 *heads*, which are parts that work side by side. On eight chips that leaves eight for each. AMD's fast kernel took 16 or 128. vLLM checked this, refused, and used the slow one.

![Before, eight heads go to a slow general kernel with 348 tokens a second for each chip. After, each head is copied twice, the fast kernel runs with sixteen, and the copies are thrown away: 2,687 tokens a second.](../../assets/svg/amdgap-shim.svg)

**Figure 2. A shim instead of a new tool.** Source: vLLM, March 2026, and InferenceX, April 2026.

```python
        self._needs_head_repeat = num_heads < 16
        self._head_repeat_factor = 16 // num_heads if num_heads < 16 else 1
        # ... before the kernel runs:
        if self._needs_head_repeat:
            q = q.repeat_interleave(self._head_repeat_factor, dim=1)   # each head twice
            kernel_num_heads = 16
        # ... after it:
        if self._needs_head_repeat:
            o = o[:, :: self._head_repeat_factor, :]                   # keep every second one
```

Shortened from [`rocm_aiter_mla.py`](https://github.com/vllm-project/vllm/blob/c188749bcdaa2c72cc3c8a4a28e722af2abc4bb8/vllm/v1/attention/backends/mla/rocm_aiter_mla.py#L233) in vLLM, change 35850 of 6 March 2026, Apache 2.0, notes ours. The code has changed since.

## Techniques used

| Technique | State on AMD |
|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Library AITER; hand-tuned folders for 18 models in vLLM, NVIDIA has 21 |
| [2.6 Four-bit formats](../../part-2-techniques/cards/2.06-quantization.md) | AMD's own format MXFP4 on the MI355X |
| [2.8 Splitting reading from writing](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Works, late, and is less tested |
| [2.9 Expert models](../../part-2-techniques/cards/2.09-moe-serving.md) | Weakest across many servers |

## Results

![Lines by days after release. DeepSeek V4 of April starts at 0.06 on day 8 and reaches 0.93 on day 52. DeepSeek V4.1 of September reaches 0.94 on day 33, Muse Spark of October 1.10 on day 15, Ergo of December 1.85 on day 15.](../../assets/charts/amdgap-restart.svg)

**Figure 3. The same climb, each time steeper.** Source: InferenceX, 2026, our reading of the middle of the speeds that both chips reach.

![Bars. Days until nine tenths of a B200: 52, 27, 33, 20, 15 and 15.](../../assets/charts/amdgap-ninety.svg)

**Figure 4. The climb got shorter, where it succeeded.** Source: InferenceX, 2026, our reading. Six cases never reached the mark while they were tested.

| Test | Conditions | MI355X against | Grade |
|---|---|---|---|
| [InferenceX](https://inferencex.semianalysis.com), December 2026 | 12 pairs, one server, same engine, coding agents | B200: **0.96** (0.25 to 2.10) | B |
| The same | 16 pairs | B300: **0.70** (0.29 to 1.96) | B |
| The same, best setup of each | 16 models and formats | GB300 rack: **0.46** (0.08 to 1.08) | B |
| [MLPerf 6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/main/summary.csv), September 2026 | gpt-oss-120b, AMD's own entry against the best eight-chip entry for NVIDIA's chips, no time limit | B300: 1.06. GB300: 0.92 | B |

![Three rows of dots. Against one server of B200 the middle is 0.96, against a B300 0.70, against a GB300 rack 0.46.](../../assets/charts/amdgap-december.svg)

**Figure 5. The answer depends on what stands on the other side.** Source: InferenceX, results up to 24 December 2026, our reading.

**The B200 is the older rival.** The MI355X and NVIDIA's B300 are the closer pair by date, and there the middle is 0.70.

**MLPerf looks kinder, and has since 2024.** There a maker tunes one old model for months. InferenceX runs public recipes on new models. Both are right about different questions.

## Checking the arithmetic

**How we read a pair.** Same model, engine and number format. We take the last full curve of each chip and read the output in the middle of the speeds that both reach. For six pairs we compared this with InferenceX's own reading. The differences were at most 0.11.

**What the months hide.** In October 2025 the middle was 0.60 from seven pairs, all with older models at fixed lengths. In December 2026 it was 0.96 from twelve, all with coding agents. That is another set of tests. So we do not say that the gap fell from 0.60 to 0.96. On the *same* tests it did not:

![Two lines. DeepSeek R1 on MI325X against H200: 0.59 in October 2025 and 0.58 in October 2026. gpt-oss on MI355X against B200: 0.88 in October 2025 and 0.38 in May 2026.](../../assets/charts/amdgap-old.svg)

**Figure 6. Nobody goes back to tune last year's model.** Source: InferenceX, 2025 and 2026, our reading.

With gpt-oss two things happened. NVIDIA's result rose by 45%. And AMD's fell when it moved from a private image to the public one. Until about January 2026 AMD's results came from [images that users could not easily get](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs).

**The repair above.** 2,687 against 348.5 tokens a second for each chip is 7.7 times. A B200 did 4,021, so AMD reached 67%. The tester warns that a newer vLLM and other changes came in the same test.

**Per dollar.** The tester counts $1.50 an hour to own an MI355X and $1.73 for a B200. Then 0.96 for each chip is 1.11 for each dollar. Against a GB300 at $2.31 it is 0.71. These are the tester's cost estimates, not prices that somebody paid.

## What was not disclosed

- How much AMD spends on this software and how many people work on it.
- What its largest customers run. They have not published their kernels.
- Any public inference result for the new MI455X, which AMD says has shipped in volume.
- Who uses ATOM in production. In February 2026 SemiAnalysis wrote "zero customers". In August it named one small unit of Alibaba.

## What others could and could not copy

**They could copy the method:** public engines, public tests, and engineers inside the projects. Intel, Huawei and others work on it ([chapter 3.14](../layers/3.14-one-framework-many-chips.md)).

**They could not copy the pressure.** A public test shows every day where AMD stands. It names the faults, and customers read it.

**A new kind of help.** AMD says that coding agents, Claude Code and Codex, moved 127 programs from CUDA to ROCm between May and November 2026. That is AMD's count, and we know of no outside check. If agents write kernels well, the twin of every fast path gets cheaper. NVIDIA can use them, too.

## The lesson

**A software gap is a rate, not a distance.** NVIDIA's kernels arrive with the model. AMD's arrive weeks later. Whoever wants to judge a chip should ask how many days it runs behind, and not only how far.

**Then match it to the use.** A service that keeps one model for a year can wait for the climb. A seller who must offer each new model in its first week cannot.

The nearest semiconductor comparison is yield. Each new product starts low, and what counts is how fast the curve rises. The comparison breaks on the neighbor. A fab learns on its own wafers. AMD must catch a rival who keeps improving.

## Related pages

- [3.14 One framework, many chips](../layers/3.14-one-framework-many-chips.md)
- [3.9 Kernels and kernel languages](../layers/3.09-kernels.md)
- [Case 3.19.4: why NVIDIA opened its software](04-nvidia-opens-software.md)

## Sources

- [B] InferenceX, results from September 2025 to December 2026, read by us; `data/calc/amd_*.csv`. <https://inferencex.semianalysis.com>
- [A] vLLM source code and test settings; counts in `data/calc/amd_tests.csv`
- [C] SemiAnalysis (2024-12-22, 2025-04-23, 2026-02-16, 2026-07-25). <https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing>
- [D] AMD (2026-07-22). Agreement with Anthropic. <https://ir.amd.com/news-events/press-releases/detail/1292>
