# 2.19.7 vLLM and SGLang on racks: what each step contributed

**Type:** case study 2.19.7 · **Checked:** 2026-12-30 · **Main sources:** posts by both projects, mostly grade D, checked against an independent benchmark, grades A and B · **Reading time:** 11 minutes

## The short version

- In eighteen months, SGLang reported gains of 2.7, 4.8 and 25 times on NVIDIA's racks. vLLM reported 4.6, 7.9 and 58. The first five of these six ratios rebuild from published numbers. The 58 compares NVIDIA's next rack with an old result. Against vLLM's own newer one we get 8.4 ([page 3.1](../../part-3-frameworks/deep-dives/3.01-vllm.md)).
- None of them says what the *rack* gave. Each mixes a faster chip, smaller numbers, new code and a new way to share the work.
- **Taken apart, the answer depends on where you cut.** SGLang had already spread the model over 72 chips in ordinary servers. After that the rack added nothing visible beyond a faster, larger chip. An outside test has no such step. There the rack step gives 7.8 times, and it contains the split and the spreading, too.
- **It also changes with the speed and the rival.** In the outside test the step falls from 7.8 times at 45 tokens a second to less than 1 at 90. Against servers that already use every trick, with another engine, it is 1.1.
- So "what does a rack give?" has no answer without two more facts: the speed that was promised, and what the servers were doing before.

## The organization and its workload

Two open projects tell this story. SGLang came out of the LMSYS community and is now backed by the company RadixArk. vLLM's posts come from engineers at Meta, NVIDIA and Inferact. **NVIDIA staff appear among the authors or in the thanks of every post about a rack.** The maker had a part in those numbers.

The model is DeepSeek R1 at first, and later its successors. It is an *expert model*: each token uses only a few of many blocks of weights ([card 2.9](../cards/2.09-moe-serving.md)).

The check comes from InferenceX, an open benchmark by the analysts SemiAnalysis. It runs recipes that the projects hand in. So it is independent for the measurement, and not for the setup.

## The constraint

A chip that writes must fetch the experts from its memory in every step. With few users, that is much reading for few tokens. Experts spread over many chips fix this, but then the chips must talk in every step. That needs a fast network. A rack has one between 72 chips. Eight-chip servers have one only inside the box.

## What they changed

![Left: a server with eight chips. Right: a rack with a reading group and a larger writing group on one fast network. Below: five changes, namely a faster chip, a split, spread experts, smaller numbers and new code.](../../assets/svg/rack-layout.svg)

**Figure 1. Moving to a rack changes five things at once.** Source: schematic after posts by both projects, 2025 and 2026.

**SGLang's path** is the best documented, in three posts of [May](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/), [June](https://www.lmsys.org/blog/2025-06-16-gb200-part-1/) and [September 2025](https://www.lmsys.org/blog/2025-09-25-gb200-part-2/).

![Bars of written tokens a second for each writing chip: 536, 2,785, 6,067, 7,583, 9,087 and 13,386. Steps: 5.20, 2.18, 1.25, 1.20 and 1.47 times. Users for each chip rise from 64 to 1,408.](../../assets/charts/rack-path.svg)

**Figure 2. The largest step came before the rack.** Source: SGLang, May to September 2025, grade D.

Three things are easy to miss.

- **The first step, 5.2 times, happened on the old chip.** It came from splitting reading from writing and spreading the experts over 72 chips in ordinary servers.
- **At equal numbers of users the rack gave about 2 times.** Its chip has memory that is 2.4 times as fast. By our reading the network added nothing visible here. SGLang's post counts it among the reasons, without a separate number.
- **The path is about more users, not faster answers.** Output rose 25 times, users for each chip 22 times, and the speed for each user 1.14 times. Everyone still read along at about 10 tokens a second.

**vLLM** took a shorter road. On the older H200 it went from about 1,500 to 2,200 tokens a second with [code and wide groups](https://vllm.ai/blog/2025-12-17-large-scale-serving). Its [first result on the new chip](https://vllm.ai/blog/2026-02-03-dsr1-gb200-part1) was 10,108, or 4.6 times more. That test used only 8 writing chips, not a rack. At SGLang's text lengths it reached 84% of SGLang's figure with 48. **At slow speeds a small group is enough.**

**Ordinary software was once the biggest step.** On a later rack, vLLM found that its writers stood still while notes arrived from the readers. [Removing that pause](https://vllm.ai/blog/2026-10-23-deepseek-v41-flash-pd-wide-ep) gave 3.1 times, more than any kernel in the same post.

## Techniques used

| Technique | Role here |
|---|---|
| [2.8 Splitting reading from writing](../cards/2.08-prefill-decode-split.md) | On servers 1.01 times alone at 45 tokens a second. It pays together with wide groups |
| [2.9 Expert serving](../cards/2.09-moe-serving.md) and [2.10 Racks](../cards/2.10-parallelism-rack-scale.md) | Wide groups for writing |
| [2.6 Quantization](../cards/2.06-quantization.md) | 1.5 to 1.7 times on the rack, 3.5 on servers |
| [2.1 Kernels](../cards/2.01-kernels-compilers-graph.md) | 1.0 to 1.2 times in three months |
| [2.7 Speculation](../cards/2.07-speculative-decoding.md) | Off in most of these posts. It changes the picture when switched on |

## Results

**The outside ladder.** InferenceX tested the same model and engine at 45 tokens a second for each user, four times as fast as in SGLang's own test. It counts all chips, not only the writers.

![Bars of all tokens a second for each chip: H200 server 271, B200 server 491, GB200 rack 3,850, the same in 4 bits 6,712, GB300 rack 6,951. Steps 1.8, 7.8, 1.7 and 1.0 times.](../../assets/charts/rack-ladder.svg)

**Figure 3. Here the rack step was the largest, because it also contains the split and the spreading.** Source: InferenceX, January to March 2026, grades A and B.

**Counted the same way, the two ladders nearly agree.** For chip, split, spreading and rack together SGLang's path gives 5.2 × 2.18 = 11 times, and the outside test 1.8 × 7.8 = 14.

The product is 25.6. SGLang and NVIDIA [published "25x"](https://www.lmsys.org/blog/2026-02-20-gb300-inferencex) from the same data. That number sits at the top of the range. At 60 tokens a second the whole ladder gives 20, and at 75 only 6.

![Bars for the gain of the rack step alone: 7.8 times at 45 tokens a second, 7.2 at 50, 4.1 at 60, 1.2 to 2.0 at 75, and 0.6 at 90.](../../assets/charts/rack-speeds.svg)

**Figure 4. The gain depends on the speed that was promised.** Source: InferenceX, January to March 2026, grade B.

![Bars for the gain of the rack at 45 tokens a second: 7.8 times against servers in 8 bits, 3.9 against servers in 4 bits, both with SGLang. With TensorRT-LLM 1.8 in 4 bits, and 1.1 when both sides also guess ahead.](../../assets/charts/rack-credit.svg)

**Figure 5. It also depends on the engine, and on what the server was already doing.** Source: InferenceX, January to March 2026, grade B.

This corrects an impression from [card 2.10](../cards/2.10-parallelism-rack-scale.md). There, SGLang's 4.8 times came apart into a faster chip, better code and smaller numbers, with nothing left for the network. That is right for slow users, and for a path on which the experts had been spread before. It is not a rule.

| Claim | Conditions | Rebuilt | Grade |
|---|---|---|---|
| 4.8×, SGLang, September 2025 | GB200 against H100, 2,000 in, 100 out, about 10 tokens/s for each user, writing chips only | 4.81 | D |
| 25×, SGLang and NVIDIA, February 2026 | GB300 against H200, 1,024 in and out, 50 tokens/s by the post's text | 25.8 at 50, 25.6 at 45 | D; data A and B |
| 4.6×, vLLM, February 2026 | 8 GB200 chips against H200 | 4.59 | D |
| 58×, vLLM, November 2026 | Vera Rubin rack against an October result on a GB300 rack, 387 tokens/s | Not rebuilt; 8.4 against a newer run | D |
| 7.9×, vLLM, October 2026 | GB300 rack against one server, coding sessions; engine version not stated | 7.91 | D |

vLLM's 7.9 compares the rack with a slower point of the server's curve. At equal speed the same comparison gives 10. But the server code moved fast. Against vLLM's server result of November the rack gives 3.4 times. The post's own table also shows a cost. The slowest tenth of users waited 8 seconds for the first word, against 0.3 on the server.

## Checking the arithmetic

**Most rebuild. That proves little.** A chain of steps along one path always multiplies to its end point, because each step is divided by the one before. It becomes evidence only when single steps are measured apart and still fit. We found one such case. Three reading kernels, added one at a time, gave 1.199 × 1.028 × 1.156 = **1.425**, exactly as published.

**The same tests can say 1.3 or 3.2.** InferenceX ran two versions of vLLM, three months apart, on the same rack with the same layouts.

![Two falling curves of output against speed for vLLM 0.20.0 and 0.25.1. At 256 users output rises 1.3 times. At 30 tokens a second for each user it rises 3.2 times.](../../assets/charts/rack-curves.svg)

**Figure 6. Equal users or equal speed: two right answers.** Source: InferenceX, April and July 2026, grade A.

At equal users the new version makes 4% to 35% more. At equal speed it makes 3.2 times as much, because the curve is steep there. The new version also *lengthened* the wait for the first word at every load tested.

**A second trap is which chips are counted.** SGLang and vLLM divide by the writing chips. With 2,000 tokens in and 100 out, one writer needs about ten readers beside it. For the whole system the gain over H100 is about 4, not 4.8.

**And a curve can stand still.** On one fixed setup, SGLang's result on the GB200 rack did not move for nine weeks in autumn 2025. Then it rose 28% in a day. The benchmark does not say why.

## What was not disclosed

- The effect of the network alone. No post switches it off.
- Engine versions in most posts by the projects, and the number of users in some steps.
- Power and price.
- A result for servers with experts spread over *several* servers on the newer chip. Nobody handed one in. So the 7.8 times is against what was submitted, not against the best possible.
- Any customer's own figures.

## What others could and could not copy

**Could copy.** Nearly all of it. The code is open, and the recipes are public. The two projects copied each other: vLLM says that it took one memory trick from SGLang. Choosing 48 chips instead of 72 cost nothing and gave 32% more for each chip.

**Could not copy.** Two things. The first is early access to racks, with NVIDIA's engineers at hand. The second is the load. A path that rests on 1,408 users for each chip gives nothing to a service with 30.

## The lesson

Ask four questions about any rack-scale claim. At what speed for each user? With how many users? Counting which chips? Against servers that do what? Then ask for the steps.

The nearest semiconductor comparison is a new process node, where engineers split a gain into device, design and packaging. They can, because the same product is measured before and after each change. The comparison breaks here. Nobody publishes that full test, and the layout changes at every step.

## Related pages

- [2.10 Parallelism and rack-scale serving](../cards/2.10-parallelism-rack-scale.md)
- [2.9 Serving expert models](../cards/2.09-moe-serving.md)
- [2.17 How techniques combine](../2.17-how-techniques-combine.md)
- [DeepSeek's inference system](02-deepseek-inference-system.md), where the wide layout comes from

## Sources

- [D] SGLang (2025-05-05, 2025-06-16, 2025-09-25). <https://www.lmsys.org/blog/2025-09-25-gb200-part-2/>
- [D] SGLang and NVIDIA (2026-02-20). <https://www.lmsys.org/blog/2026-02-20-gb300-inferencex>
- [D] vLLM (2025-12-17 and 2026-02-03). <https://vllm.ai/blog/2026-02-03-dsr1-gb200-part1>
- [D] vLLM (2026-10-23). <https://vllm.ai/blog/2026-10-23-deepseek-v41-flash-pd-wide-ep>
- [A, B] InferenceX (2025-09 to 2026-11). Rows `e07-cv-…` in `data/curves.csv`; arithmetic in `scripts/calc/rack_ladder.py`
