# 2.19.9 When optimization goes wrong: three infrastructure bugs

**Type:** case study 2.19.9 · **Checked:** 2026-12-30 · **Main source:** the company's own review, grade C · **Reading time:** 11 minutes

> Anthropic made the author of this page. The main source is Anthropic's own account, and nobody outside has checked its numbers. The page treats it like any other company.

## The short version

- In August and September 2025 three bugs made Anthropic's Claude models give worse answers for weeks. All three came with ordinary work on serving: a change of routing, a speed setting, and a cleaner piece of code.
- **The tests missed them.** Users noticed first.
- In the worst hour 16% of requests to one model went to the wrong servers. About 30% of the users of its coding tool met the fault at least once.
- **Our model suggests why it was so confusing.** Routing that keeps a user on one server hid the fault from most people and hit the rest again and again.
- Other companies have told very similar stories. This is a class of failure, not one company's bad month.

## The organization and its workload

Anthropic serves Claude through its own service, Amazon Bedrock and Google's cloud platform (then called Vertex AI). It uses three families of chip: Amazon's Trainium, NVIDIA's GPUs and Google's TPUs. A large model is spread over ["tens of chips or more"](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues), its review says.

Changes for speed were routine. A note on its status page in July 2025 says that it often makes changes to improve [efficiency and throughput](https://status.claude.com/incidents/4q9qw2g0nlcb).

## The constraint

The customer buys one name, such as Claude Sonnet 4. Behind it stand three kinds of chip, each with its own code. Every change for speed must leave the answers equal on all of them. So one change needs three tests, and a fault can live on one platform while the other two look fine.

## What they changed

![Diagram of one request: router, then one of three kinds of chip, then the step that picks the next token, then the answer. Bug 1 points at the router, bug 2 at the TPU servers, bug 3 at the picking step.](../../assets/svg/bugs-path.svg)

**Figure 1. Three bugs in three places, and all of them came with work on serving.** Source: [Anthropic's review](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues), September 2025, simplified.

**Bug 1. The wrong servers.** Anthropic was preparing servers for prompts of up to a million tokens. From 5 August some *short* requests were sent there by mistake, and the answers were worse. The review does not say why. On 29 August a routine change to the balancing of load made it far worse. The routing is *sticky*: later messages of a talk tend to go to the same servers, because the cached notes are there ([card 2.11](../cards/2.11-scheduling-routing.md)). So one wrong turn lasted.

**Bug 2. Corrupted output.** On 25 August a setting meant to speed up the TPU servers went live. Now and then it gave a high chance to a token that should be rare. Thai or Chinese letters appeared in the middle of English answers.

**Bug 3. A search that lost the winner.** At each step a model rates every possible token, and the server searches for the best few. A quick, *approximate* search is faster than an exact one. On some setups it dropped the likeliest token.

This one had a history. In December 2024 engineers had met a related fault and added a workaround. In August 2025 they found the cause, fixed it cleanly and removed the workaround. But the workaround had also been hiding a second fault, in the compiler that Google's chips need. The bug changed its behavior when debugging tools were switched on.

![Calendar of August and September 2025. Wrong servers from 5 August to 4 September, at about 0.8% and then up to 16%. Corrupted output from 25 August to 2 September. Lossy search from 25 August to 12 September. All three overlap for eight days.](../../assets/svg/bugs-calendar.svg)

**Figure 2. For eight days all three ran at once.** Source: Anthropic's review, September 2025.

**The repair.** Routing was fixed on 4 September, and the rollout ended between 16 and 18 September. The other two changes were rolled back. For bug 3 Anthropic moved to an exact search and accepted a "minor efficiency impact". It gives no number.

## Techniques used

| Technique | Role here |
|---|---|
| [2.11 Scheduling and routing](../cards/2.11-scheduling-routing.md) | Sticky routing spread bug 1 unevenly |
| [2.1 Kernels and compilers](../cards/2.01-kernels-compilers-graph.md) | The quick search and the compiler behind bug 3 |
| [2.6 Quantization](../cards/2.06-quantization.md) | Bug 3 began with two number formats, 16 and 32 bits, that disagreed about which token was best |

## Results

| Claim | What it counts | Grade |
|---|---|---|
| About 0.8% at first, 16% in the worst hour, on 31 August | *Requests* to Sonnet 4 | C |
| About 30% | *Users* of Claude Code in "this period" with at least one wrong turn | C |
| 0.18% at the peak | Requests to Sonnet 4 on Amazon Bedrock | C |
| Below 0.0004% | Requests on Google Vertex | C |
| Not told | Share of requests hit by bugs 2 and 3 | |

Two of these figures are often mixed up in reports. The 0.0004% is Google's platform alone. On Amazon's the peak was at least 450 times higher.

**Why did the tests miss it?** The review gives its own reasons. Its tests did not capture the damage, partly because Claude often recovers from a single slip. Privacy rules limit when engineers may read conversations. And the symptoms differed between platforms, so they looked like random noise.

## Checking the arithmetic

**The dates fit.** Bug 1 ran 30 days until the fix and 42 until the rollout ended on Anthropic's own service. The first public statement about it came on day 35.

**The 30% cannot be checked.** It counts users over a period without dates, while the 16% counts requests in one hour. Neither can be derived from the other.

**But a model shows something surprising.** Without sticky routing, every request is a new draw. At 0.8% wrong, 30% of users would meet the fault after only 44 requests. An agent makes that many in a day. So 30% is not high. It is *low*. Stickiness is one likely reason. Another is that the bug hit only Sonnet 4, and many used other models. Our model assumes 840 requests for each user in 30 days.

![Two pairs of bars from a model. If each request can go anywhere, 100% of users meet a bad answer, 12 each. If a session stays on its server, 26% do, with 46 bad answers each.](../../assets/charts/bugs-users.svg)

**Figure 3. Fewer victims, each hurt more.** Source: `scripts/calc/quality_bugs.py`, December 2026, a model with equal users.

That fits the reports of the time. Some users said that nothing had changed. Others said that the tool had become unusable. Both could be right.

**And a normal test had no chance.** Suppose that a wrong turn costs half of the points on a test. At 0.8% of requests the average falls by 0.4 points.

![Bar chart. Answers needed on each side to notice the fault: 73,000 if it hits 0.8% of requests, 183 if it hits 16%.](../../assets/charts/bugs-blind.svg)

**Figure 4. A small share hides from a normal test.** Source: `scripts/calc/quality_bugs.py`, December 2026, a model with noise measured in [case 2.19.10](10-same-model-different-answers.md).

Even at 16%, a test sees the fault only if it goes through the real router. The review promises to run tests on the live service from then on.

## What was not disclosed

- How much worse an affected answer was. One [reader](https://news.ycombinator.com/item?id=45281139) asked whether it was "1% worse", and the review does not say.
- The share hit by bugs 2 and 3, and what the exact search costs in speed.
- Why the servers for long prompts hurt short ones.
- **An earlier case.** In July 2025 Sonnet 4 gave worse answers for 41 hours after a [rollout of the serving software](https://status.claude.com/incidents/4q9qw2g0nlcb). The review does not mention it.
- Any refund or credit.

## What others could and could not copy

**It happened again, in another form.** In April 2026 Anthropic published a [second review](https://www.anthropic.com/engineering/april-23-postmortem), this time of its coding tool. Three changes had made it worse. One of them was an optimization of the cache: old reasoning should have been cleared once after a long pause, and a bug cleared it at every turn. Again its tests had not shown the problem at first. That is a fair point of criticism, because better tests had been promised seven months before.

By then outsiders were measuring. A site called [MarginLab](https://marginlab.ai/methodology/) gives the same 50 coding tasks to the tool each day.

![Bar chart of tasks solved. Before 4 March 2026 56.0%, from 4 March to 7 April with two admitted faults 56.2%, from 21 April to 22 May with a newer model 65.4%, from 23 to 27 May 51.2%.](../../assets/charts/bugs-outside.svg)

**Figure 5. The daily test saw nothing during two admitted faults, and later a drop that nobody explained.** Source: MarginLab, 2026, grade B; pooled by us. The drop in May is 14.2 points, plus or minus 6.8.

From 17 April it ran a newer model, so the last two bars cannot be compared with the first two. The faulty cache rule needed an hour's pause, and this test never pauses. The other fault was a lower default for thinking. We do not know whether this test used the default. The drop in May may lie in the model, the tool or the test machine. We found no explanation.

**Other companies tell the same kind of story.**

![Table of three public reviews. OpenAI, February 2024: nonsense for about 16 hours, share not told. OpenAI Codex, October 2025: language switches in under 0.25% of sessions. Z.ai, April 2026: garbled answers in about 0.1% of requests, below 0.03% after a fix.](../../assets/svg/bugs-others.svg)

**Figure 6. A class of failure.** Source: [OpenAI](https://status.openai.com/incidents/ssg8fh7sfyz3), February 2024; OpenAI's public report on Codex, October 2025; [Z.ai](https://z.ai/blog/scaling-pain), April 2026. Grade C for the accounts, D for the shares.

Z.ai's account is the most useful, because it gives a rate before and after. Single tests, repeated hundreds of times, showed nothing. Only a replay of real traffic at full load did. A 2026 [study](https://arxiv.org/html/2606.04594) collected 70 silent errors in vLLM and SGLang. In 44% of them the only symptom was a lower test score.

**Others can copy** three cheap ideas:

- *Watch the guesser.* Z.ai noticed that garbled text makes almost every guess of [speculative decoding](../cards/2.07-speculative-decoding.md) fail. The acceptance rate became a free alarm.
- *Compare with a slow, exact copy* on a small share of live traffic.
- *Keep a list of workarounds,* with the reason for each.

**They cannot copy** the scale. A fault on one request in a thousand is visible only to someone who serves millions.

## The lesson

Speed work fails quietly. A crash shows itself. A slightly worse answer does not, and an average hides it. Complaints were right in August 2025 while the tests saw nothing. In November 2026 there was another wave of complaints. A small [outside test](https://github.com/ninjahawk/livenerf), run by one person, found no change. It would miss a loss of less than about 7 points. Neither signal is enough alone.

The nearest semiconductor comparison is a fault that passes wafer test and shows only at one corner of voltage and temperature. Removing the old workaround was like removing a guard band. The comparison breaks on place. A faulty chip stays faulty for its owner, while a user here can be moved to a good server without noticing.

**Ask a provider:** what share of my requests went to which setup? What do you compare live answers with? And who found the last quality fault, you or your users?

## Related pages

- [Same model, different answers](10-same-model-different-answers.md), on how large a test must be
- [2.11 Scheduling and cache-aware routing](../cards/2.11-scheduling-routing.md)
- [2.15 Structured output and agents](../cards/2.15-structured-output-agents.md), with the case of Kimi K2
- [0.2 The life of one request](../../part-0-start-here/0.2-life-of-one-request.md)

## Sources

- [C] Anthropic (2025-09-17). A postmortem of three recent issues. <https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues>
- [C] Anthropic status page (2025-07 to 2026-04). <https://status.claude.com/history>
- [C] Anthropic (2026-04-23). Review of three changes to Claude Code. <https://www.anthropic.com/engineering/april-23-postmortem>
- [B] MarginLab (2026). Daily test of Claude Code. <https://marginlab.ai/methodology/>
- [B] LiveNerf (2026-09-24 on). <https://github.com/ninjahawk/livenerf>
- [C] Z.ai (2026-04-30). Scaling Pain. <https://z.ai/blog/scaling-pain>
- [C] OpenAI (2024-02-21 and 2025-10-31). <https://status.openai.com/incidents/ssg8fh7sfyz3>
- [B] Ekka (2026-06). Silent errors in serving engines. <https://arxiv.org/html/2606.04594>
