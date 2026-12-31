# 2.19.10 Same model, different answers

**Type:** case study 2.19.10 · **Checked:** 2026-12-30 · **Main sources:** two independent testers, grade A; we recounted the raw logs of one · **Reading time:** 10 minutes

## The short version

- Many companies sell access to the same open model. In one test, the same model scored between 9% and 81%, depending on the seller.
- **Most of the gap is not a worse model.** It is refused requests, answers cut off in the middle, and settings that were ignored.
- Fewer bits, the usual suspect, explain little. Five of six 4-bit sellers of one large model matched its 8-bit reference.
- Many published differences are chance. To notice a loss of 1 point, a test needs about **12,000 answers from each seller**. For 5 points it needs 500.
- A useful test costs about $10 for each seller. The first hour of it finds most faults.

## The organization and its workload

Two independent testers carry this case.

- **Epoch AI**, a research group, tested up to 18 sellers for each of five open models in [December 2025](https://epoch.ai/gradient-updates/why-benchmarking-is-hard). It asked 198 hard science questions four times, and published every answer. OpenRouter, a marketplace that resells many of these sellers, paid for the requests. Epoch kept control of the text.
- **Artificial Analysis**, a benchmark company, compares sellers with its own reference server. It has published an [index](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1) since August 2026.

## The constraint

A buyer sees a model's name, a price and perhaps a label such as "FP8". The label is the seller's own statement. In our [list of labels](../../../data/precision_labels.csv), 10 of 29 hosts of one model state no number format at all. Nothing on the menu tells how long an answer may be, or which version of the chat template is installed.

![Six boxes between weights and answer: number format, template, settings, limits, reader of tool calls, engine and batch, each with a real case.](../../assets/svg/seller-layers.svg)

**Figure 1. The file is the same. Six other things are not.** Source: the tests named on this page, 2025 and 2026.

## What they changed

This story has no single company that changed something. The testers changed the *question*, in four steps.

**1. Is it the same model at all?** In October 2024 a Stanford team showed how to test it with [a few hundred answers](https://arxiv.org/abs/2410.20247), for less than a dollar. Of 31 services selling Llama models, 11 did not match the original weights. "Different" is not "worse", and the team said so.

**2. How far apart are they?** OpenAI released gpt-oss-120b in August 2025. Six days later Artificial Analysis published a chart of its sellers on a mathematics test. The best had 93.3%, Groq 86.7%, Microsoft Azure 80.0% and one small seller 36.7% ([values listed](https://simonwillison.net/2025/Aug/15/inconsistent-performance/) by Simon Willison, grade B).

Some read the chart as proof that sellers cut corners. A Microsoft engineer gave a duller reason. The model can be told how hard to think, and Azure's older version of vLLM ignored that setting. Nine days after the first chart, Azure and Groq both stood at 93.3%.

**3. Why do they differ?** Epoch published raw answers, so everyone can look. That is the core of this page.

**4. Can the difference be watched?** The index of 2026 repeats three tests and names a cause where it finds one.

## Techniques used

| Technique | Role here |
|---|---|
| [2.6 Quantization](../cards/2.06-quantization.md) | The usual suspect, and rarely the cause |
| [2.15 Structured output](../cards/2.15-structured-output-agents.md) | Templates and readers of tool calls. The card tells how Kimi's maker tests its own sellers |
| [2.7 Speculative decoding](../cards/2.07-speculative-decoding.md) | Should not change answers. One fast tier with "a different serving stack" scored slightly lower |
| [2.11 Scheduling](../cards/2.11-scheduling-routing.md) | Who shares a step with you can change your answer |

## Results

**Where the model thinks briefly, this test finds no difference.**

![Dot chart of 18 endpoints for gpt-oss-120b at medium effort, from 68.2% to 71.8%. A gray band shows the spread that chance alone would give, from about 67.7% to 71.5%. All but one dot lie inside.](../../assets/charts/seller-spread.svg)

**Figure 2. Eighteen endpoints, and no difference that this test can see.** Source: Epoch AI's raw logs, December 2025, grade B; our count. Some sellers do not state the number format.

The scores vary by 0.94 points around their average. Chance alone would give 0.99. So the order of this list means nothing. The test would miss a loss of less than about 4 points.

**Where the model thinks for long, the sellers differ a great deal.** GLM-4.6 often writes thousands of tokens before it answers.

![Stacked bars for 15 endpoints of GLM-4.6. Right answers run from 81% to 9%. At the lower half, 32% to 88% of the answers are missing.](../../assets/charts/seller-missing.svg)

**Figure 3. The missing answers decide.** Source: Epoch AI's raw logs, December 2025, grade B; our count, with every refused request as wrong.

Look where the missing answers stop. At FriendliAI, 321 of 323 end at exactly 8,000 tokens. At Cerebras, 310 of 311 end at 8,192. The tester had allowed 32,000. These are limits set by the seller, and the user is not told.

The same seller can appear twice. Fireworks scored 79% through its own service. Through OpenRouter it scored 9%, because most requests were refused. (Epoch counts only runs that came back and prints 23%.)

**Precision and quality are not the same thing.** Novita declares 16 bits for GLM-4.6, the highest format on the list, and scored 62%. Its answers were short, about 600 tokens against 4,900 at the maker. By our reading the thinking step was switched off. DeepInfra declares 4 bits and scored 74%, level with the best seller that declares 8 bits.

**A year later the picture holds.** On 30 December 2026, 24 of 151 endpoints fell clearly below Artificial Analysis's reference. Its pages name a cause for 22 of them.

![Bar chart of causes for 24 weak endpoints: answers cut off 10, form of tool calls 8, less thinking 2, a faster stack 1, endless loops 1, no cause given 2, number format 0.](../../assets/charts/seller-causes.svg)

**Figure 4. When a seller falls behind, it is rarely the number format.** Source: Artificial Analysis, 30 December 2026, grade B; sorted by us. A tester outside cannot see the format directly.

| Claim | Conditions | Grade |
|---|---|---|
| Five of six 4-bit sellers of GLM-5.3 match the 8-bit reference | Three tests, own reference server, October 2026 | A |
| 4 against 8 bits at real sellers, GLM-4.6: −0.6 points, give or take 2.3 | 792 answers each | A |
| 10 of 45 endpoints changed from pass to fail or back within weeks | Two versions of the index; number formats vary | B |

The second row shows the limit of such tests. "No loss found" still allows a loss of 2 to 3 points. And all of these tests are short. [Card 2.6](../cards/2.06-quantization.md) tells of users who disliked a 4-bit model only after hours of work.

**Even one server does not agree with itself.** Thinking Machines, a young AI lab, asked one model the same question [1,000 times](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) with all randomness switched off. It got 80 different answers. The reason is the batch. The rounding depends on how many other users share the step. Special kernels removed the effect. With a smaller model they took about 60% more time (its own test, grade D).

## Checking the arithmetic

**Epoch's logs reproduce.** For all 97 endpoints without refused requests, our count equals Epoch's figure.

**The famous chart of August 2025 rests on 30 questions, asked 32 times.** The scores are whole thirtieths, so 93.3% is 28 right in a typical run and 86.7% is 26. With 960 answers for each seller, a gap of 6.7 points is more than chance. But 30 questions say little about other kinds of work.

**How large must a test be?** It depends on how often a model disagrees with itself. In Epoch's logs, two runs of the same model on the same question differ in 15% of cases.

![Bar chart of answers needed from each seller: 11,695 to notice a loss of 1 point, 2,924 for 2 points, 468 for 5 points.](../../assets/charts/seller-need.svg)

**Figure 5. A small loss needs a very large test.** Source: `scripts/calc/same_model.py`, December 2026. Both sellers get the same questions.

A test with 30 questions, asked once, can see a loss of about 20 points. With 198 questions it is about 8. Any claim of a 1-point loss from such a test is noise.

## What was not disclosed

- Each seller's engine, template, cache format and load.
- Why Groq's score rose in August 2025.
- The answers behind Artificial Analysis's index. It publishes scores and notes.
- Whether any seller changed its setup on purpose, for cost.

## What others could and could not copy

**A test that anyone can order:**

![Five steps: check settings, choose a reference, ask the same questions, record four numbers, repeat small tests.](../../assets/svg/seller-recipe.svg)

**Figure 6. Cheap checks first.** Source: this repo's summary of published methods, 2025 and 2026.

1. **Settings, in one hour.** Ask twenty questions at low and at high effort. The high answers must be much longer. Ask for one very long answer and note where it stops. Send twenty tool calls. This step alone would have caught Azure, FriendliAI and Cerebras.
2. **A reference on the same day.** Use the maker's own service, or a rented server set up by the maker's recipe. Switch off any automatic change of seller.
3. **The same questions to both,** mixed over the day, with a busy hour among them.
4. **Four numbers:** refused, cut off, words written, right.
5. **Repeat small tests** through the live address. Watch the length of the answers, too. It moves before the score does.

With 800 answers this costs about $10 for each seller at common prices. The work costs more than the tokens. Add 100 to 200 real tasks of your own, because general tests miss faults that hit only one kind of work.

**What nobody can copy** is a view inside. An outsider can prove that two services differ. An outsider cannot prove why.

## The lesson

Buy a model *as served*. Ask first where the answer stops and which settings are honored. Ask about bits after that.

The nearest semiconductor comparison is one design made at two foundries. Buyers qualify each fab with test wafers, not with the name of the design. It breaks on change control. A foundry must announce a change of process. A seller can change the setup tonight and tell nobody.

## Related pages

- [When optimization goes wrong](09-when-optimization-goes-wrong.md), the same problem from inside one company
- [2.6 Quantization](../cards/2.06-quantization.md), with one model, two 4-bit files and two verdicts
- [2.15 Structured output and agents](../cards/2.15-structured-output-agents.md)
- [0.3 How to read a performance claim](../../part-0-start-here/0.3-reading-performance-claims.md)

## Sources

- [A] Epoch AI (2025-12-23). Why benchmarking is hard. <https://epoch.ai/gradient-updates/why-benchmarking-is-hard>; raw logs: <https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep>
- [A] Artificial Analysis (2026-11-09). Endpoint accuracy index 1.1. <https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1>
- [B] Willison (2025-08-15). Inconsistent performance. <https://simonwillison.net/2025/Aug/15/inconsistent-performance/>
- [B] Gao, Liang and Guestrin (2024-10-26). Model equality testing. <https://arxiv.org/abs/2410.20247>
- [D] Thinking Machines (2025-09-10). <https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/>
- [B] Karvonen (2025-11-28). DiFR. <https://adamkarvonen.github.io/machine_learning/2025/11/28/difr.html>
- Data: `data/seller_quality.csv`, 111 endpoint runs
