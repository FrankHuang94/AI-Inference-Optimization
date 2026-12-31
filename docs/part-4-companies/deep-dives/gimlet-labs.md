# 4.3.11 Gimlet Labs

**Type:** company deep dive 4.3.11 · **Checked:** 2026-12-31 · **Group:** software that splits one model over chips of several makers · **Sources:** company posts, papers and job ads, its public code copies, statements of its suppliers, a public benchmark for scale, press on money and customers · **Reading time:** 12 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs one model on chips of different makers at once, each stage where it is fastest. Sells answers from its own halls, and software for the customer's halls |
| Founded | 2023, San Francisco |
| Latest round | Series B, [$300M](https://gimletlabs.ai/blog/announcing-series-b), September 2026, at $3 billion (value by the press, grade E) |
| Revenue | "Eight-figure" at its launch in October 2025, period not stated. Since March 2026 "billions in contracted revenue", which means orders (both its own words, grade D) |
| Chips | Rents halls. Whether it owns the machines is not public |
| Verdict | **Unproven.** The idea is plausible. But in the public tests a mixed pair of other firms did less than a good NVIDIA rack. Nobody outside has measured Gimlet, and no customer speaks for itself |

(Conflict note: Anthropic made the author of this page. Menlo Ventures, which led Gimlet's Series A, has invested in [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), and so have Microsoft and [Samsung](https://www.anthropic.com/news/series-h), whose funds hold shares of Gimlet. NVIDIA, supplier and first rival on this page, has invested in Anthropic, too. Claude Opus 4.6 wrote the kernels of Gimlet's paper of June 2026; its post of November 2026 names no model. OpenAI, reported as its customer, is a rival of Anthropic.)

## Founding story

All five founders had worked together before. Their firm Pixie watched running programs without changing them. Two months after its launch, in December 2020, New Relic agreed to buy it. The price was [$107.9 million](https://www.sec.gov/Archives/edgar/data/1448056/000144805621000025/R10.htm) (annual report, grade A). New Relic gave the code to a foundation. There it lies today at the lowest stage. In 2026 it got 26 changes, after 3,600 in 2020 (our count).

"The team got back together and we started Gimlet", chief executive Zain Asgar [says](https://cerebralvalley.beehiiv.com/p/gimlet-is-making-ai-infrastructure-10x-more-powerful-by-mixing-gpus-cpus-and-accelerators). The interview leaves out a turn. The first product, in 2024, was [AI on small devices](https://www.edge-ai-vision.com/2024/09/gimlet-labs-demonstration-of-instant-deployment-of-custom-ai-to-a-device/): a camera that checks hard hats. The paper with today's idea came in July 2025. We found no founder who explains the change.

## Timeline

![Timeline from December 2020 to December 2026: Pixie sold, a first product for small devices, the paper on mixed chips, launch, tests with several chip makers, the reported work for OpenAI, two large rounds, a plan for 100 megawatts, the first service on two makers' chips.](../../assets/svg/gimlet-timeline.svg)

**Figure 1. From a box for cameras to halls full of wafers in two years.** Source: `data/milestones.csv`, `data/funding.csv` and `data/deals.csv`, 2020 to 2026.

## What customers buy

![Three offers: an API on request, software in the customer's own halls, and work for a lab. No price is public.](../../assets/svg/gimlet-doors.svg)

**Figure 2. Everything on request, nothing with a price.** Source: company release, March 2026; The Information, May 2026 (grade E); The Register, December 2026.

There is no sign-up, and the documentation needs a password. The newest service, NVIDIA racks together with Cerebras wafers, was in [private preview](https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845) at the end of 2026. The firm planned general sale for early 2027.

## Software stack

![Three layers. Own and closed: the splitter and conductor, the kernel writer kforge. Open code of others: NVIDIA's TensorRT-LLM kernels, FlashInfer, MLIR and LLVM. Suppliers: NVIDIA GB300 racks, Cerebras CS-3, rented halls.](../../assets/svg/gimlet-stack.svg)

**Figure 3. On NVIDIA chips it runs NVIDIA's own open kernels.** Source: its [public copy](https://github.com/gimletlabs/TensorRT-LLM) of TensorRT-LLM, job ads and posts, October to December 2026.

## Technical approach

| Technique | What it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | NVIDIA racks read, Cerebras wafers write | Up to 6 times the work of [wafers alone](https://gimletlabs.ai/blog/gpus-to-wafers) for each megawatt, in a laboratory. Chips, lengths, users and speed are missing | D |
| [2.7 Guessing ahead](../../part-2-techniques/cards/2.07-speculative-decoding.md) | The small guesser sits on a chip with fast memory | 2 to 5 times with cards of d-Matrix, partly [calculated](https://gimletlabs.ai/blog/low-latency-spec-decode-corsair) | D |
| [2.16 Kernels by AI](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents write and test kernels, the small programs that do one step of arithmetic on the chip | [2.12% more](https://arxiv.org/abs/2606.02963) for a whole model on NVIDIA's tuned engine, seven runs, number format missing | C |

![Bar chart of the same kind of gain counted five ways. Six kernels against the original code 10.3 times, against a fair baseline 2.24 times. On NVIDIA's tuned engine the best single kernel 1.43 times with 128 answers at once and 1.13 times with 8, the whole model with 8 answers at once 1.02 times.](../../assets/charts/gimlet-kernels.svg)

**Figure 4. Where the great gains of machine-written kernels go.** Source: Gimlet's [post](https://gimletlabs.ai/blog/beyond-speedups-agentic-kernel-generation) and [paper](https://arxiv.org/abs/2606.02963), November and June 2026, both grade C. The last two bars have the same load.

**Gimlet publishes such numbers itself, and that speaks for it.** It also tells of an agent that returned its input unchanged and reported a gain of 71,000 times. In July 2026 it showed a program that proves whether a kernel is right. Of 26 kernels 16 were proven right, 8 stayed open, and 2 were wrong although they had passed the usual tests. The chief executive called the kernel writer "still very much a research system" in March. Kernels for customers were then made by hand.

## The insight behind the company

**"Each phase of a workload runs on the hardware best suited to it."** To read a long text a chip needs arithmetic. To write word after word it needs fast memory. No chip is best at both.

The second half is less known. It begins with the building, not with the software. A GB300 rack gives up to 25 kilowatts of heat to the air of the room, a wafer machine gives none. The two need different pipes, networks and layouts of memory. Whoever chooses the wrong mix must live with it for years, though software can shift some of the work. Gimlet says that no cloud could sell it such a mix, so it had to find halls that suit both.

## Contributions to open source

Hardly any. Its public pages hold copies of others' projects. Since July 2025 one change from its address went into vLLM, and none into SGLang, TensorRT-LLM, FlashInfer or Dynamo (our count). The kernel writer is closed. It publishes papers.

## Independent performance evidence

**We found none.** No result in InferenceX, none in MLPerf, no page at Artificial Analysis. It joined the group behind MLPerf in June 2026.

![Bar chart of the fastest public speeds for one user with the model Muse Spark Open: NVIDIA Rubin 1,149, OpenAI's Jalapeno 1,087, GB300 862, AMD MI355X 725, TPU v7 602, B200 562. Gimlet claims up to 1,600. Its plan of September was 3,000.](../../assets/charts/gimlet-scale.svg)

**Figure 5. If the claim holds, it is 1.9 times the best public GB300 run and 1.4 times the fastest run of any chip.** Source: [InferenceX](https://inferencex.semianalysis.com/api/v1/benchmarks?model=Muse-Spark-Open), December 2026, grade A; Gimlet's claim, grade D. In September the firm and Cerebras had planned up to 3,000.

**The bars are not alike.** By the words of Cerebras the 1,600 come from ["a joint lab environment"](https://www.cerebras.ai/blog/gimlet-labs-deploys-ultrafast-inference-cluster-powered-by-nvidia-and-cerebras-into-production). The number of chips, the lengths of the texts and the number of users are not public.

What is public is a test of the idea with other firms. SambaNova, the maker of one half of the pair, handed the results in, without a recipe. Older NVIDIA B200 chips with those of SambaNova did [1.8 to 3.2 times](../../part-3-frameworks/3.18-hardware.md) the work of the B200 alone. Against a rack of the newer GB300 they did a quarter to a half for each chip. A second tester has them at 0.2 to 0.8 of such a rack for each watt.

## Customer case study

**There is none that meets our rule.** The best candidate is OpenAI. The Information [reported](https://www.threads.com/@theinformation/post/DYNPFTqFZVO/open-ai-has-hired-startup-gimlet-labs-to-help-optimize-its-ai-models-for/) in May 2026 that it hired Gimlet to fit its models to Cerebras chips (grade E). OpenAI has said nothing about it that we found.

**A test with a partner instead, and its arithmetic.** In March 2026 Gimlet and d-Matrix published a [calculation](https://gimletlabs.ai/blog/low-latency-spec-decode-corsair), partly from measurements, for one request with 8,000 tokens read and 1,000 written. The share of right guesses was set by hand. A plain split needs 25 seconds. A guesser on the same GPU makes it "more than 5X faster", so under 5 seconds. A guesser on d-Matrix cards adds another 2.6 times, so about 1.9 seconds. From 25 to 1.9 is 13 times. But only 2.6 of them come from the second kind of chip. The rest is a method that any engine offers free.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | Nobody that we found |
| Named by the press | OpenAI |
| Without names, by the company | "One of the top three frontier labs", "one of the top three hyperscalers", March 2026 |

## Pricing

None public. Its head of partnerships [says](https://www.buzzsprout.com/2570635/episodes/19164619-gimlet-s-cross-vendor-inference-cloud) that Gimlet can ask for more instead of racing to the bottom.

## Revenue

| Statement | Type | Said by | Grade |
|---|---|---|---|
| "Eight-figure revenues", October 2025 | Not stated: a year, a rate or since the start | Company | D |
| "Billions in contracted revenue" since March, September 2026 | Orders | Company | D |

There is no figure for income in 2025 or 2026.

## Compute

It rents halls and runs machines in them. Jobs are open in Santa Clara, Phoenix, Oklahoma City and South Carolina. In September 2026 it announced a plan for 100 megawatts of Cerebras machines. So the software firm has become a builder of cloud halls, with all the cost of one. Larger customers, among them [OpenAI](https://openai.com/index/cerebras-partnership/), buy the same machines. For the next one, the CS-4 of 2027, Gimlet says that it is a [launch partner](https://gimletlabs.ai/blog/cerebras-announcement).

## Competitors

![Table of chip makers. NVIDIA: a service in private preview, quoted together with Gimlet. Cerebras: the same, and it sells the same pair itself. d-Matrix: a test. Intel: a cost model. AMD: one kernel. Apple: research on kernels. Of the last three nothing was found in their own words.](../../assets/svg/gimlet-makers.svg)

**Figure 6. Published work with six makers of chips, one pair in service.** Source: posts of Gimlet and its partners, 2025 and 2026.

**Its suppliers sell the same thing.** On 1 December 2026 NVIDIA and Cerebras offered this very pair, with NVIDIA's free conductor [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md). ["Deployments in customers' data centers have also begun"](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference), they wrote. That was fifteen days before Gimlet announced "the industry's first". Cerebras also runs AMD chips with its wafers in its own cloud. And d-Matrix, the partner of the test in March, [bought a conductor of its own](https://www.unite.ai/d-matrix-buys-wallaroo-to-orchestrate-inference-across-chips/) in August.

| Rival | Why a customer might choose it | Why a customer might choose Gimlet |
|---|---|---|
| NVIDIA with Cerebras | Supplier and software from one hand, free conductor | Would also add a third maker |
| [Modular](modular.md) | One program for many chips, in public use | Splits one model over several kinds at once |
| A lab's own engineers | They know the model | Time |

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality and talent score 3. Capital and chips score 2. Lock-in, data, customers, open source and speed score 1.](../../assets/charts/gimlet-labs-advantage.svg)

**Figure 7. A good idea, a good team, and little that outsiders can check.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | No outside test, and a claim without conditions |
| Workflow lock-in | 1 | One service behind a standard interface, in private preview |
| Influence over open source | 1 | Papers, but closed programs |
| Access to chips | 2 | Two suppliers, rented halls, a large plan |
| Customer relationships | 1 | One name, from the press |
| Proprietary workload data | 1 | No gain shown |
| Talent | 3 | A team that has worked together for years |
| Neutrality | 3 | Two makers in one service, but only as a private preview; tests with four more |
| Access to capital | 2 | $392M, and the costs of a cloud |

**Could a well-funded rival copy this in 12 months?** The makers of the only pair in service have already published their own software for it. The experience with mixed halls takes longer to copy.

**Verdict: unproven.** Its main claim has no conditions, no outside test and no customer.

## Bull case, bear case

**Bull.** Electricity is short, the kinds of chips multiply, and no maker tunes the chips of its rivals. A neutral conductor could earn a share of every mixed hall.

**Bear.** The makers sell the pair themselves. Labs that are large enough to need Gimlet are large enough to replace it. And it now carries the costs of a cloud.

**The fact that would settle it:** a run of its pair on a public benchmark beside a GB300 rack of equal power, or a customer who says that it pays.

The nearest semiconductor comparison is a package that holds logic and memory from two factories. Each part is made where that is best. The comparison breaks on time. A package is fixed when it leaves the factory. Gimlet can still move work from one kind of chip to the other.

## Related pages

- [Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md) · [where the hardware matters](../../part-3-frameworks/3.18-hardware.md) · [inference software written by AI](../../part-2-techniques/cards/2.16-ai-written-inference.md)
- [NVIDIA](nvidia.md) · [Modular](modular.md) · [Cerebras, d-Matrix and SambaNova in short](../profiles/01-chip-makers.md)

## Sources

- [A] New Relic, annual report for fiscal 2021. <https://www.sec.gov/Archives/edgar/data/1448056/000144805621000025/R10.htm>
- [A] InferenceX, results for Muse Spark Open, read on 31 December 2026. <https://inferencex.semianalysis.com/api/v1/benchmarks?model=Muse-Spark-Open>
- [C] Gimlet and others (2026-06-01). KForge. <https://arxiv.org/abs/2606.02963>
- [C] Cerebral Valley (2026-03-26). Interview with Zain Asgar. <https://cerebralvalley.beehiiv.com/p/gimlet-is-making-ai-infrastructure-10x-more-powerful-by-mixing-gpus-cpus-and-accelerators>
- [D] Gimlet (2026-12-16). NVIDIA racks and wafers. <https://gimletlabs.ai/blog/gpus-to-wafers>
- [D] Gimlet (2026-03-11). The calculation with d-Matrix. <https://gimletlabs.ai/blog/low-latency-spec-decode-corsair>
- [D] NVIDIA and Cerebras (2026-12-01). <https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference>
- [E] The Register (2026-12-16). <https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845>
