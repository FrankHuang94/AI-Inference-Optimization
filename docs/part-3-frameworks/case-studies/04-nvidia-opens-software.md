# Why the chip maker gave its software away: TensorRT-LLM and Dynamo

**Type:** case study 3.19.4 · **Checked:** 2026-12-30 · **Main sources:** source code and release notes, grade A to B; NVIDIA's filings, calls and posts, grade A to D · **Reading time:** 8 minutes

## The short version

- Within five days of March 2025 NVIDIA published Dynamo, a free conductor that also runs rivals' engines, and opened the closed core of its own engine.
- **It opened the rules and kept the arithmetic.** The planner can be read. The compiled programs for the chip cannot.
- A year later its paid container dropped NVIDIA's engine and took vLLM.
- In the second half of 2026 NVIDIA's people made 760 changes to vLLM and SGLang. In all of 2024 it was seven.
- **The arithmetic explains more than the statements.** One percent more data center sales is worth $1.9 billion. In November 2024 all of NVIDIA's software, service and support ran at about $1.5 billion a year.
- We found no stated reason for opening the engine's core. Every motive on this page is marked as said or as our reading.

The products are on [page 3.3](../deep-dives/3.03-tensorrt-llm.md) and [page 3.4](../deep-dives/3.04-nvidia-dynamo.md).

## The organization and its workload

NVIDIA sells chips, and more and more it sells whole racks. In the year to January 2026 its data center business brought in $193.7 billion. Every one of these chips needs software before it earns anything for its buyer.

So the workload here is indirect. NVIDIA's software must keep millions of chips busy that belong to others.

## The constraint

In 2023 NVIDIA had the fastest engine and kept its core closed. Two years later three things worked against it.

1. **Users wanted to read and change their engine.** Of public Python projects 1,821 used vLLM and 15 TensorRT-LLM.
2. **New models ran elsewhere first.** When DeepSeek R1 shook the market in January 2025, NVIDIA's own paid product added SGLang in the version that brought this model.
3. **Every model had to be compiled** for each chip and size, which took minutes to hours.

## What they changed

**March 2025: open the core.**

![Four panels. Version 0.5.0 of October 2023 has 4 closed files, version 0.18.2 of April 2025 has 16, version 0.19.0 of May 2025 has none, version 1.3.0 of November 2026 has 4 again. Beside them stand 9,330 compiled programs.](../../assets/svg/gift-closed.svg)

**Figure 1. What can be read, and what cannot.** Source: TensorRT-LLM at four versions, 2023 to 2026, our count.

**The same month: move up a floor.** Dynamo spreads work over many servers. It was free from the first day, and it named vLLM and SGLang as engines beside NVIDIA's.

**May and June 2025: feed the rivals.** NVIDIA put its attention programs into the open library FlashInfer. Its engineers [wrote why](https://developer.nvidia.com/blog/run-high-performance-llm-inference-kernels-from-nvidia-using-flashinfer/): other engines should take them up without waiting for new libraries.

![Bars by half-year. Changes to vLLM and SGLang from NVIDIA addresses: 0 and 7 in 2024, 40 and 176 in 2025, 248 and 760 in 2026.](../../assets/charts/gift-people.svg)

**Figure 2. From guests to regulars.** Source: git histories, 30 December 2026, a lower limit.

**March 2026: drop the own engine from the product.** NIM is a container that customers rent with support, for $4,500 for each chip and year.

![Table of versions and engines. Until version 1.15 the container holds TensorRT-LLM and vLLM, from 1.7 also SGLang. Version 2.0 of 30 March 2026 holds vLLM only. Version 2.1 comes with vLLM or SGLang.](../../assets/svg/gift-nim.svg)

**Figure 3. The bundle stayed, and its engine changed.** Source: release notes of NIM, 2024 to 2026.

The notes of version 2.0.1 name a design rule, "one-container, one-backend". They do not say why the one was vLLM. An older note is telling. For one model NVIDIA wrote in 2024 that its own tuned engine was slower than the open vLLM. For another model it was the other way round.

## Techniques used

| Technique | Who gets it now |
|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Every engine, as compiled programs |
| [2.6 The 4-bit format NVFP4](../../part-2-techniques/cards/2.06-quantization.md) | Every engine; the tools for it are free |
| [2.8 Splitting reading from writing](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Free, with Dynamo and the library NIXL |
| [2.11 Routing](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Free, with Dynamo |

## Results

| Question | Evidence | Answer | Grade |
|---|---|---|---|
| Did users come back to TensorRT-LLM? | Reports opened by users: 1,372 in 2024, 714 in 2025, 279 in 2026 | **No** | B |
| Do rivals' engines run NVIDIA's kernels? | On a B200 vLLM and SGLang use them by default ([chapter 3.9](../layers/3.09-kernels.md)) | Yes | A |
| Is Dynamo used? | "Every major cloud service provider", says NVIDIA. No revenue figure | Perhaps | D |
| Does the software earn money? | $1.5 billion a year in November 2024. We found no newer figure in six later calls | Little | C |

**Opening the engine did not save the engine.** It may not have been meant to.

## Checking the arithmetic

![Three bars. Data center sales in one year $193.7 billion. One percent of that $1.9 billion. The yearly rate of all software, service and support in November 2024 about $1.5 billion.](../../assets/charts/gift-scale.svg)

**Figure 4. The gift is small beside what it helps to sell.** Source: NVIDIA, annual report for the year to January 2026 and call of November 2024.

**First route.** In November 2024 the finance chief, Colette Kress, said that software, service and support ran at a yearly rate of $1.5 billion and expected more than $2 billion by January 2025. Against sales of $35.1 billion in that quarter, times four, $1.5 billion is 1.1%.

**A second look, from the filing.** The annual report shows how much income passed through prepaid contracts: about $0.9 billion in fiscal 2025 and $1.5 billion in 2026, 0.7% of sales both times. This holds support for hardware as well, and it leaves out software booked at once. It is another quantity of a similar size, and no proof of the first.

**The sentence that follows is ours.** If free software keeps the chips busier and sells one percent more of them, it earns as much as the whole software business. We found nobody at NVIDIA who says so in public.

The filing is modest about the other path. As a risk it names that NVIDIA "may fail to sell any meaningful standalone software or services".

## What was not disclosed

- Software revenue since November 2024, and how much of it comes from inference.
- How many paid licenses exist.
- Why the core was opened in March 2025. The code came with one line and without a reason.
- Why vLLM was chosen over the own engine.

![Three columns. Said about this decision: others can develop and optimize with it, rivals' engines get kernels without waiting, easier use. Said about something else: use and feedback from open models, fear of models on competitors' chips. Our reading: users had left, new models ran elsewhere, the money is in the chip.](../../assets/svg/gift-motives.svg)

**Figure 5. Keep the three columns apart.** Source: NVIDIA's releases, posts, annual report and calls, 2025 and 2026; the grouping is ours.

The clearest public sentence about the logic concerns models and not engines. In May 2025 Jensen Huang, then chief executive, told investors that popular models tuned on US platforms bring use, feedback and improvement. The annual report describes the opposite case as a danger: open models that run best on competitors' chips could reduce demand.

## What others could and could not copy

**AMD can, and does,** with fewer people. It is the largest identified contributor to vLLM ([case 3.19.6](06-rocm-amd.md)).

**A cloud can do it in part.** Google and Amazon give away the software for their own chips, because it helps them to rent those chips. But few people outside can buy the chips, so the gift reaches fewer programs.

**A software company cannot.** It has no chip that earns the money back. That is why Inferact and RadixArk, the companies around vLLM and SGLang, must keep something to sell.

**Moving up a floor was the free choice,** in our reading. An engine fills one server, and three good free ones existed. The cluster had no owner. And a program that spreads one model over a rack makes racks useful, which are NVIDIA's dearest product. There is a counterpoint: since autumn 2026 Dynamo also works with chips of Cerebras.

## The lesson

**Ask what a giver sells.** Free software from a chip maker is honest as long as it runs best on that maker's chips. And it can be dropped when it no longer helps to sell them. The compiler of TensorRT-LLM and the cache manager of Dynamo both were, within months.

For a user that means: take the gift, and check how hard it would be to leave. Kernels behind an open interface are easy to leave. A whole engine is not.

The nearest semiconductor comparison is a foundry that gives away its design kit to win wafers. The comparison breaks on reach. A design kit fits one foundry. These kernels now sit inside engines that also run on AMD's chips.

## Related pages

- [3.3 TensorRT-LLM](../deep-dives/3.03-tensorrt-llm.md) and [3.4 NVIDIA Dynamo](../deep-dives/3.04-nvidia-dynamo.md)
- [3.9 Kernels and kernel languages](../layers/3.09-kernels.md)
- [Case 3.19.3: Hugging Face's engine](03-tgi-maintenance.md)

## Sources

- [A] TensorRT-LLM source code at versions 0.5.0, 0.18.2, 0.19.0 and 1.3.0; counts in `data/calc/case_counts.csv` and `nvidia_people.csv`
- [A] NVIDIA, annual report (10-K) for the year to 25 January 2026
- [B] NVIDIA, release notes of NIM for language models, versions 1.0 to 2.1
- [C] NVIDIA, earnings call (2024-11-20). <https://www.fool.com/earnings/call-transcripts/2024/11/20/nvidia-nvda-q3-2025-earnings-call-transcript/>
- [C] NVIDIA (2025-06-13). Kernels in FlashInfer. <https://developer.nvidia.com/blog/run-high-performance-llm-inference-kernels-from-nvidia-using-flashinfer/>
