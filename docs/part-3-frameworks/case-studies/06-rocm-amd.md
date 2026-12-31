# 3.19.6 A gap that starts anew with every model: AMD's software

**Type:** case study 3.19.6 · **Checked:** 2026-12-30 · **Main sources:** public daily tests (InferenceX), grade B; source code, grade A; SemiAnalysis and AMD, grade C to D · **Reading time:** 12 minutes

## The short version

- AMD's chips have had enough memory and arithmetic for years. The missing part was software: *ROCm*, its answer to NVIDIA's CUDA, and the kernels above it.
- **In December 2026 one server of MI355X does 0.96 of the work of one server of B200,** in the middle of twelve pairs. They run from 0.25 to 2.10.
- **The answer depends on NVIDIA's year.** Against the B300 of 2025 it is 0.70, and against the rack of 2025 it is 0.46 for each chip. Against the rack of 2026 it is 0.07. The tester calls those results a preview, and for only two of the nine models can others get NVIDIA's software.
- **The gap opens with every new model. In seven of the fourteen cases that we followed it closed again.** The first took 52 days in April 2026, the quickest 15 in October and December. The other seven never got there while they were tested.
- **Machines for testing were too few.** AMD's best-known critic calls this one of the major risks for its software, and does not blame the engineers.
- *Conflict note.* Anthropic, which makes Claude, already runs on the MI355X that this page measures. In July 2026 it agreed to deploy up to two gigawatts of AMD's next chips. AMD committed to invest up to $5 billion in Anthropic. In November it was one of seven companies that together [bought $26.0 billion](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) of Anthropic's shares, and so was NVIDIA. Claude helps to write AMD's software. The coding sessions in the tests are recorded from Claude Code. Claude also wrote this page.

## The organization and its workload

AMD sells accelerators against NVIDIA. Its large customers can afford to write their own kernels. Everybody else expects the open engines to work.

So AMD's workload is other people's software. An MI355X is worth what vLLM and SGLang can get out of it.

## The constraint

**Every fast path must exist twice.** An engine calls hundreds of small programs that were written for NVIDIA's chips. Where the twin for AMD is missing, the engine falls back to a slow general one. It still works, and it can be several times slower.

In December 2024 the analysts of SemiAnalysis [published five months of tests](https://newsletter.semianalysis.com/p/mi300x-vs-h100-vs-h200-benchmark-part-1-training). They could not get normal training speed out of AMD's published software. They blamed weak quality control and a hard start for users. AMD's chief executive, Lisa Su, called them within hours.

## What they changed

| Year | Change |
|---|---|
| 2023 to 2025 | AMD buys teams: Nod.ai, Silo AI (about $665 million), Brium and MK1 |
| 2025 | Its chips enter PyTorch's automatic tests; ROCm 7.0 in September |
| 2025 | It starts an engine of its own, ATOM |
| January 2026 | vLLM 0.14 brings ready-made packages for AMD |
| August 2026 | Tests on two and four linked AMD servers join vLLM's checks; ROCm 10.0 |
| December 2026 | One central software group under Anush Elangovan |

**The dullest change mattered most, in our reading.** A test that runs with every change to vLLM shows at once when something breaks on AMD. In July 2026 SemiAnalysis wrote that engineers were ["blocked by lack of investment"](https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing) in machines for such tests.

![Bars. Test steps on the MI355X in vLLM: 0 in October 2025 and January 2026, 44 in April, 39 in July, 125 in October and 158 in December 2026.](../../assets/charts/amdgap-tests.svg)

**Figure 1. A chip without tests is a chip that breaks every week.** Source: vLLM test settings, 2025 and 2026, our count.

By AMD's count 37% of its test groups in vLLM passed in November 2025, and 93% in January 2026. In July SemiAnalysis wrote that the tests which can stop a change had ["massively regressed"](https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing), because AMD's test machines were unstable.

**One repair, step by step.** Kimi K2.5 splits its attention into 64 *heads*, which are parts that work side by side. On eight chips that leaves eight for each. AMD's fast kernel took 16 or 128. vLLM checked this, refused, and used the slow one.

![Before, eight heads go to a slow general kernel with 348 tokens a second for each chip. After, each head is copied twice, the fast kernel runs with sixteen, and the copies are thrown away: 1,647 tokens a second.](../../assets/svg/amdgap-shim.svg)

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

![Two panels of lines by days after release. Left, seven cases that reached nine tenths of a B200: DeepSeek V4 of April starts at 0.06 on day 8 and reaches 0.93 on day 52, Muse Spark of October 1.10 on day 15, Ergo of December 1.85 on day 15. Right, seven that did not, among them DeepSeek V4 on vLLM with 0.59 on day 138 and GLM-5.2, which climbed to 0.86 and fell back to 0.58 by day 182.](../../assets/charts/amdgap-restart.svg)

**Figure 3. Most lines start low. Half of them arrive.** Source: InferenceX, 2026, our reading of the middle of the speeds that both chips reach.

![Table of fourteen cases by month. Reached: DeepSeek V4 in 52 days, Qwen3.8 in 69, DeepSeek V4.1 in 27 and 33, Muse Spark in 15, MiniMax M3.1 in 20, Ergo in 15. Not reached: GLM-5, Qwen3.5, MiniMax M2.5, DeepSeek V4 on vLLM, MiniMax M3, GLM-5.2 and MiniMax M3.1 on SGLang.](../../assets/charts/amdgap-ninety.svg)

**Figure 4. Where the climb succeeded, it became shorter.** Source: InferenceX, 2026, our reading.

**Two models are left out.** GLM-5.3-Flash had its first 4-bit test only on day 116, and Kimi K2.5's results on the B200 jump. Both did more than nine tenths at some point.

**Two warnings about these days.** They mark the first time above nine tenths, against the last run of the B200 at that moment, which was sometimes weeks old. And the gap can open again. With DeepSeek V4.1 and Qwen3.8 it did, when NVIDIA's side was tested anew.

| Test | Conditions | MI355X against | Grade |
|---|---|---|---|
| [InferenceX](https://inferencex.semianalysis.com), December 2026 | 12 pairs, one server, same engine, coding agents | B200: **0.96** (0.25 to 2.10) | B |
| The same | 16 pairs | B300: **0.70** (0.29 to 1.96) | B |
| The same, best public setup of each | 16 models and formats | GB300 rack of 2025: **0.46** (0.08 to 1.08) | B |
| The same | 9 models and formats. A preview; NVIDIA's software is public for two of them | Rubin rack of 2026: **0.07** (0.04 to 0.21). For those two 0.16 and 0.21 | B |
| [MLPerf 6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv), September 2026 | gpt-oss-120b, AMD's own entry against the best eight-chip entry for NVIDIA's chips, no time limit | B300: 1.06. GB300: 0.92 | B |

![Five rows of dots. Against a server with B200 the middle is 0.96, with B300 0.70. Against a rack with GB200 it is 0.94, with GB300 0.46, with Rubin 0.07.](../../assets/charts/amdgap-december.svg)

**Figure 5. The rival's year decides.** Source: InferenceX, results up to 24 December 2026, our reading.

**The B200 is the older rival.** The MI355X and NVIDIA's B300 are the closer pair by date. AMD's own chip for racks, the MI455X, has no public result yet.

**No single pair lies near 0.96.** Six lie between 0.25 and 0.89, and six between 1.04 and 2.10. All three with 8-bit weights are below one half.

**MLPerf looks kinder, and has since 2024.** There a maker tunes one old model for months. InferenceX runs public recipes on new models. Both are right about different questions.

## Checking the arithmetic

**How we read a pair.** Same model, engine (vLLM or SGLang) and number format. The speed for each user is the middle one with fixed lengths, and with coding agents the one that nine of ten users reach. We take the last full curve of each chip and read the output in the middle of the speeds that both reach. For six pairs we compared this with InferenceX's own reading. The differences were at most 0.11.

**What the months hide.** In October 2025 the middle was 0.60 from seven pairs, all with older models at fixed lengths. In December 2026 it was 0.96 from twelve, all with coding agents. That is another set of tests. So we do not say that the gap fell from 0.60 to 0.96. On the *same* tests the answer depends on the model:

![Three lines. DeepSeek R1 on MI355X against B200: 0.57 in October 2025, 0.97 in January, 0.68 in March and 0.93 in October 2026. gpt-oss on the same chips: 0.87, then 0.34 in February and 0.63 in June 2026. DeepSeek R1 on MI325X against H200: 0.59 and 0.58, with 0.42 between.](../../assets/charts/amdgap-old.svg)

**Figure 6. One climbed, one fell and half recovered, one stood still.** Source: InferenceX, 2025 and 2026, our reading.

**The lines jump, because the two sides take turns.** Each new version of the software on one side moves the ratio until the other side is tested again. With gpt-oss two things happened up to May. NVIDIA's result rose by 53% at one speed. And AMD's fell when it moved from a private image to the public one. Until about January 2026 AMD's results came from [images that users could not easily get](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs).

**Two of the jumps are not AMD's doing alone.** The last point of DeepSeek R1 sets AMD's software of October against NVIDIA's of May. With both of May it was 0.75. And gpt-oss recovered in June with the same vLLM: the tester had [exchanged AMD's version of the weights](https://inferencex.semianalysis.com/api/v1/workflow-info?date=2026-06-05) for OpenAI's.

**The repair above.** On eight chips with 64 users, 1,647 against 348.5 tokens a second for each chip is 4.7 times. The best result of the new version, 2,687, came from *four* chips. There each chip has sixteen heads, and nothing has to be copied. It is 67% of a B200's best, 4,021. The tester warns that a newer vLLM and other changes came in the same test.

**Per dollar.** The tester counts $1.50 an hour to own an MI355X and $1.73 for a B200. Then 0.96 for each chip is 1.11 for each dollar. Against a GB300 at $2.31 it is 0.71, and against Rubin at $3.61 0.18. These are [the tester's cost estimates](https://inferencex.semianalysis.com/api/v1/views/options), not prices that somebody paid.

## What was not disclosed

- How much AMD spends on this software and how many people work on it.
- What its largest customers run. They have not published their kernels.
- Any public inference result for the new MI455X, which AMD says has shipped in volume.
- Who uses ATOM in production. In February 2026 SemiAnalysis wrote ["zero customers"](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs). In August it named [one small unit](https://inferencex.semianalysis.com/blog/agentx-inferencexv3-does-cuda-moat) of Alibaba.

## What others could and could not copy

**They could copy the method:** public engines, public tests, and engineers inside the projects. Intel, Huawei and others work on it ([chapter 3.14](../layers/3.14-one-framework-many-chips.md)).

**They could not copy the pressure.** A public test shows every day where AMD stands. It names the faults, and customers read it.

**A new kind of help.** AMD says that coding agents, Claude Code and Codex, [moved 127 programs](https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html) from CUDA to ROCm between May and November 2026. By the same count 38 of the changes had been accepted by the projects they were meant for. That is AMD's own count, and we know of no outside check. If agents write kernels well, the twin of every fast path gets cheaper. NVIDIA can use them, too.

## The lesson

**A software gap is a rate, not a distance.** NVIDIA's kernels arrive with the model. AMD's arrive weeks later. In half of our cases the climb stopped early, and the last test stood between 0.55 and 0.87. Whoever wants to judge a chip should ask how many days it runs behind, and not only how far.

**Then match it to the use.** A service that keeps one model for a year can wait for the climb, if it comes. A seller who must offer each new model in its first week cannot.

The nearest semiconductor comparison is yield. Each new product starts low, and what counts is how fast the curve rises. The comparison breaks on the neighbor. A fab learns on its own wafers. AMD must catch a rival who keeps improving.

## Related pages

- [3.14 One framework, many chips](../layers/3.14-one-framework-many-chips.md)
- [3.9 Kernels and kernel languages](../layers/3.09-kernels.md)
- [Case 3.19.4: why NVIDIA opened its software](04-nvidia-opens-software.md)

## Sources

- [B] InferenceX, results from September 2025 to December 2026, read by us; `data/calc/amd_*.csv`, the middle for each month in `amd_median.csv`. <https://inferencex.semianalysis.com>
- [A] vLLM source code and test settings; counts in `data/calc/amd_tests.csv`
- [C] SemiAnalysis (2024-12-22, 2025-04-23, 2026-02-16, 2026-07-25). <https://newsletter.semianalysis.com/p/can-amd-break-the-cuda-moat-amd-advancing>
- [D] AMD (2026-07-22). Agreement with Anthropic. <https://ir.amd.com/news-events/press-releases/detail/1292>
