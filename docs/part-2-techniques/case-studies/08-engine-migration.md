# 2.19.8 A production team changes its engine: Superhuman

**Type:** case study 2.19.8 · **Checked:** 2026-12-30 · **Main sources:** the customer's own post and two talks, grade C; speed claims from sellers, grade D · **Reading time:** 10 minutes

## The short version

- Superhuman, the company behind Grammarly, moved its busiest model from its own vLLM servers to an engine run by Databricks. The plan was to move half of the traffic within four weeks. By June 2026 the new engine carried over 80%.
- **More speed was not on its list of demands.** It wanted capacity, fewer servers to run, and one platform for data, training and serving.
- Two different engines gave different answers to about 6% of the same requests. One engine against itself differed in 0.3%.
- Four things went wrong, and **the customer found all four**.
- Less than a year later the model also ran on vLLM again, at another supplier. The engine changed. The company's own gateway did not. That is the lesson.

## The organization and its workload

Grammarly underlines mistakes while people type. Nobody asks for it, so the model runs all the time. The company states [40 million daily users](https://blog.superhuman.com/scaling-gec-inference/) and about 100 billion requests a week.

The model is small, a Llama with one to four billion weights, trained further on corrections. A request has about 50 tokens in and 50 out. At the peak there are [over 200,000 requests a second](https://www.databricks.com/blog/how-superhuman-and-databricks-built-200k-qps-inference-platform-together), by one source, and the whole answer must arrive within a second in 99 of 100 cases.

This is the opposite of [agent traffic](06-coding-agent-traffic.md). There is no long prompt and hardly anything to reuse. There is a flood of tiny, equal requests.

## The constraint

The team had built its own servers. It chose vLLM because nothing else ["matched vLLM's serving efficiency"](https://blog.superhuman.com/scaling-gec-inference/). It had already switched on 8-bit numbers and a form of guessing ahead.

The trouble was elsewhere. All chips sat in one region of one cloud, and sometimes there were none to rent. Each new model took months of tuning. The engineers wanted to stop planning capacity. The first reason on their slide was broader: a "unified data platform", with data, training and serving in one place. The supplier's post adds that the old chips, NVIDIA's L40S, were at their limit.

So a new supplier had to pass four tests: the same answers, a comparable cost, the promised delay, and good support. The [slide with these tests](https://microsites.databricks.com/sites/default/files/dais/2026/D26B2924.pdf) does not mention more speed.

## What they changed

![Diagram. The app sends requests to the company's own gateway. The gateway sends each one to the old engine, whose answer goes to the user, and a copy to the new engine, whose answer is compared and thrown away.](../../assets/svg/move-switch.svg)

**Figure 1. The company kept one thing for itself: the door.** Source: Superhuman, June and September 2026, simplified.

1. **Keep the gateway.** All requests pass through the company's own software, which can send each one either way.
2. **Copy the traffic.** The new engine gets a copy of real requests. Users never see its answers.
3. **Compare the answers**, to the letter.
4. **Compare the score** on a public set of grammar tasks.
5. **Test on real users with a reversed goal.** The aim was to show that *no* business number changed.
6. **Measure the cost over a full week** on 10% to 30% of the traffic. One percent was too little to judge.
7. **Rehearse a failure** together with the supplier.

![Table of equal answers. New engine against itself 99.85%, vLLM against itself 99.62%, one against the other 94.21% and 93.98%.](../../assets/svg/move-equal.svg)

**Figure 2. First measure how often an engine disagrees with itself.** Source: talk slides, June 2026, grade D: number of requests not stated.

This table is the best idea in the case. Without the diagonal, 94% looks alarming. With it, the team could see the normal level of noise, and then judge the other 6%. The speaker said that most of those were other valid corrections. [Case 2.19.10](10-same-model-different-answers.md) explains why even one engine varies.

![Line chart of the planned share of traffic on the new engine: 10% by 21 November 2025, a pause over Thanksgiving, 20% by 5 December, 50% by mid December, then a pause over the holidays.](../../assets/charts/move-rollout.svg)

**Figure 3. The plan: half of the traffic in four weeks, with two pauses.** Source: project plan on a talk slide, June 2026, read by eye. The plan does not show whether each date was kept.

## Techniques used

| Technique | Role here |
|---|---|
| [2.1 Kernels and overhead](../cards/2.01-kernels-compilers-graph.md) | With tiny requests the processor falls behind. Several processes now feed one chip |
| [2.6 Quantization](../cards/2.06-quantization.md) | 8-bit weights, on both engines |
| [2.7 Speculation](../cards/2.07-speculative-decoding.md) | Copying from the prompt, on the old engine. Corrected text is mostly a copy of the input |
| [2.11 Routing](../cards/2.11-scheduling-routing.md) | Each request goes to the less busy of two servers picked at random |

## Results

| Claim | Conditions | Grade |
|---|---|---|
| Over 80% of the service on the new engine, 99.99% available | June 2026, the user's own slides | C |
| 60% more requests for each H100, from 750 to 1,200 a second | About 50 tokens in and out, 8 bits; load, version and starting point not explained | D |
| Wait for the first word halved, from about 1.05 to 0.52 seconds, for the slowest one in a hundred | After one change to automatic scaling, read by eye | D |
| Cost within the expected range | No numbers | D |

**What went wrong**

- **A silent update.** Everything had passed. Then a new *container*, the package in which the software is shipped, left out the invisible token that marks the start of a text. The model still worked, only worse. "I likes turtles" became "He likes turtles", not "I like turtles". A researcher noticed one morning that the number of suggestions looked odd. The proof was a simple count: 5 tokens in the prompt, not 6.
- **Scaling by the wrong signal.** The system added chips when many requests were *in progress*. That came too late. By the talk it now follows requests a second. The supplier's post of May still describes the old signal.
- **The login service.** At 5% of the target all was well. Above that, checking who was calling took longer than the model. The supplier's charts looked perfect, because the model was fast.
- **The rehearsal failed first.** The supplier's ticket system had no category for this kind of service.

At least twice the gateway moved the traffic back while people looked for the fault.

## Checking the arithmetic

**The 60% is real and says little.** 1,200 ÷ 750 is 1.60. Two steps are given: up to 30% from 8-bit numbers and 20% from more processes. Together that is 1.56, and small changes explain the rest.

![Bars of requests a second for each H100: 750 at the start, 975 with 8-bit numbers, 1,170 with more processes, 1,200 at the end. The 8-bit step was already in use on the old engine.](../../assets/charts/move-sixty.svg)

**Figure 4. The famous 60% is not a gain over the old engine.** Source: Databricks and Superhuman, May 2026, grade D; `scripts/calc/engine_move.py`.

The start of 750 is on the *new* engine. The old one ran on another chip, and already used 8-bit numbers. So nothing here compares the two engines. No source claims a gain over vLLM.

**The volumes do not fit each other.** 100 billion requests a week is 165,000 a second on average. That is 83% of the stated peak. Yet the curve on one slide has an average of about 38% of its peak. The sources also differ on what they count. The joint post gives the 200,000 for this model. The slides and the [session page](https://www.databricks.com/dataaisummit/session/running-llama-scale-production-inference-databricks-model-serving) give it for all of the team's models. In a later talk the 100 billion stands for the whole company.

**Is 6% a lot?** Two engines differ about 22 times as often as one engine differs from itself. There is a second, separate figure. At its next supplier the same team accepted [about 2%](https://www.coreweave.com/resources/videos/how-grammarly-scales-real-time-inference-with-vllm-on-coreweave), where vLLM ran on both sides.

## What was not disclosed

- Speed, cost and number of chips on the old servers.
- The real cost on either side. One slide shows a table and calls it an example.
- The number of requests behind the 94%.
- How long the faulty answers were live, and how many people saw them.
- How the traffic is divided today.

Four of the five sources are hosted by sellers. The customer's own post confirms the method and the problems. It does not repeat the 60%.

## What others could and could not copy

**Could copy:** almost everything that mattered. A gateway of your own. Copied traffic. The table with each engine against itself. A count of prompt tokens as an alarm. Clocks on the customer's side, because the supplier's charts missed two of the four faults.

**Could not copy:** engineers of a supplier on call, and enough traffic to make an engine team tune for one model. The service is also unusually simple. All requests are short and alike, so counting them is enough to plan capacity.

**The twist.** By October 2026 the same engineer, Christoph Stuber, reported the model at [100,000 requests a second on vLLM](https://www.coreweave.com/resources/videos/how-grammarly-scales-real-time-inference-with-vllm-on-coreweave), run by CoreWeave on reserved chips. The reasons given were a shortage of chips, more than one cloud, and price. The company's own vLLM servers kept running beside it. The talk does not mention Databricks.

![Four boxes: own framework, own vLLM servers, Databricks' engine from November 2025, vLLM at CoreWeave by October 2026.](../../assets/svg/move-engines.svg)

**Figure 5. The engine changed three times. The door stayed.** Source: Superhuman, June to October 2026.

**Others changed for other reasons.** Meta wanted speed. It compared its in-house engine with [vLLM](https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/) in September 2025 and found vLLM ahead after two months of joint work (grade C, charts without printed values). [Card 2.1](../cards/2.01-kernels-compilers-graph.md) tells how Cloudflare went the other way, from vLLM to its own engine, and then stopped developing it.

## The lesson

Changing the engine is a quality project, not a speed project. Test the new one against the old one, and each against itself. And own the door: whoever controls where requests go can change everything behind it.

The nearest semiconductor comparison is qualifying a second source for a part. The buyer tests both against the same limits and then keeps both. It breaks on change control. A chip supplier must announce a change of process. Here a new container went live overnight.

## Related pages

- [Same model, different answers](10-same-model-different-answers.md)
- [When optimization goes wrong](09-when-optimization-goes-wrong.md)
- [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md)
- [2.7 Speculative decoding](../cards/2.07-speculative-decoding.md)

## Sources

- [C] Superhuman (2026-09-16). Scaling grammar inference. <https://blog.superhuman.com/scaling-gec-inference/>
- [D] Databricks and Superhuman (2026-05-08). <https://www.databricks.com/blog/how-superhuman-and-databricks-built-200k-qps-inference-platform-together>
- [C] Slides, Data + AI Summit (2026-06). <https://microsites.databricks.com/sites/default/files/dais/2026/D26B2924.pdf>
- [D] CoreWeave talk (2026-10-20). <https://www.coreweave.com/resources/videos/how-grammarly-scales-real-time-inference-with-vllm-on-coreweave>
- [C] PyTorch blog, Meta and vLLM (2025-09-12). <https://pytorch.org/blog/disaggregated-inference-at-scale-with-pytorch-vllm/>
