# 3.19.2 The language that built an engine and stepped aside: SGLang

**Type:** case study 3.19.2 · **Checked:** 2026-12-30 · **Main sources:** SGLang's code and README at each date, grade A; its own posts, grade C to D · **Reading time:** 9 minutes

## The short version

- SGLang began in January 2024 as a *language* for programs that ask a model many times. On 19 July 2024 one line of its README turned it into a *server*.
- **The language showed the team a pattern that few engines used fully:** programs repeat the same text all the time. The engine learned to keep the notes.
- **Then the language was no longer needed.** The engine found repeated text by itself, for every client.
- Reports by users already named the server's start command more often than the language, 89 against 30. That is a weak sign, and we say why.
- The team's own test of the new server had the famous idea switched off. And its "3.1 times" is the best of 24 results; the middle is 1.7.

What SGLang is today stands on [page 3.2](../deep-dives/3.02-sglang.md). This page follows one decision.

## The organization and its workload

A group of researchers at Stanford, Berkeley and Shanghai wrote programs that use a model as a part: agents, judges that compare answers, searches that try several ways at once. Such a program calls the model dozens of times. Each call starts with almost the same text.

## The constraint

Most engines of 2023 read every prompt from the start. A few reused text for a single user, or when it was declared in advance, and TensorRT-LLM offered it as an option since December 2023 ([card 2.3](../../part-2-techniques/cards/2.03-prefix-caching.md) lists them). For a chat that was fine. For these programs most of the work was repetition.

The team also had a second problem that it could not know yet. A new language must be learned. Every program in it is a bet on the people who maintain it.

## What they changed

**Step 1. A language that makes repetition visible.** This is the example from the first version:

```python
@sgl.function
def tip_suggestion(s):
    s += (
        "Here are two tips for staying healthy: "
        "1. Balanced Diet. 2. Regular Exercise.\n\n"
    )
    forks = s.fork(2)                                    # two branches with the same beginning
    for i, f in enumerate(forks):
        f += f"Now, expand tip {i+1} into a paragraph:\n"
        f += sgl.gen(f"detailed_tip", max_tokens=256, stop="\n\n")

    s += "Tip 1:" + forks[0]["detailed_tip"] + "\n"
    s += "Tip 2:" + forks[1]["detailed_tip"] + "\n"
    s += "In summary" + sgl.gen("summary")
```

From the [README](https://github.com/sgl-project/sglang/blob/2ccd9fd8c5331ee5bd53185772d7ed615a3a8c30/README.md) at version 0.1.3, Apache 2.0; one note is ours.

`fork` says it plainly: two branches begin alike, so read the beginning once. An engine that sees this must keep its notes in a tree.

**Step 2. An engine that does not need the hint.** From the first version the engine compared texts by itself. The [launch post](https://www.lmsys.org/blog/2024-01-17-sglang/) said that it does "automatic" matching. So a program in any language got the same reuse of text. The post credits part of the speed to the language itself, which runs branches side by side. In our reading the automatic reuse is why the language could go later.

**Step 3. A door that everybody knows.** The server spoke OpenAI's format from the first release. The format for chat came a day after the launch post. From then on nobody had to learn anything.

**Step 4. One line.**

![Two panels. Before 19 July 2024: a language for programs, "a structured generation language", and a server that runs it. After: a server, "a fast serving framework", and a language for those who want it.](../../assets/svg/lang-swap.svg)

**Figure 1. The same two parts, in the other order.** Source: README of SGLang, 2024.

On 19 July 2024 Ying Sheng changed the first sentence of the README. Six days later came the post on version 0.2. It used the name SGLang for the server alone.

![Bars. Changes that touch the language: 30.6% in the first half of 2024, 7.6% in the second, 2.3% and 0.5% in 2025, 0.3% in both halves of 2026.](../../assets/charts/lang-work.svg)

**Figure 2. The team's work left the language within a year.** Source: SGLang git history, 2024 to 2026, our count.

**It was a turn without an announcement.** Two days before, on 17 July, the plan for the next quarter still held four tasks for the language. One of them, more work on the compiler for prompt programs, was marked as delayed. The small compiler of the first version was deleted as unused in November 2025. In December 2025 an engineer from Ant Group asked for a small addition to the language. The request was closed after two months without an answer.

At the same time the work on the engine exploded, from 30 changes in June 2024 to 124 in July. The people had not left. They had moved to the other half of the same project. In our reading that is why the turn hurt nobody.

## Techniques used

| Technique | What the language had to do with it |
|---|---|
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | `fork` made the pattern visible |
| [2.15 Fixed formats](../../part-2-techniques/cards/2.15-structured-output-agents.md) | The language could demand a pattern for an answer |
| [2.11 Scheduling](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Waiting requests were sorted by known text, until March 2025 |

![Six ideas of the language. Forking became the tree of shared text, patterns became fixed formats, many calls became parallel requests. Selecting among answers is half there. Guessing for closed services and the compiler ended.](../../assets/svg/lang-remains.svg)

**Figure 3. Three ideas live in the server, one is half there, and two are gone.** Source: SGLang at versions 0.1.3 and 1.0.1, 2024 and 2026.

## Results

**What did users ask about?**

![Bars. Before 19 July 2024 30 reports name the language and 89 the server. Since then 26 and 3,603.](../../assets/charts/lang-questions.svg)

**Figure 4. Reports name the server, before and after.** Each half has its own scale. Source: search of GitHub issues, 30 December 2026.

**This is a weak sign, for three reasons.** Programs in the language need the server, too, so a report that names the server is no vote against the language. Two days before the turn the project got a form for reports that asks for the start command. And the search misses programs that call the language by a shorter name.

| Test | Conditions | Result | Grade |
|---|---|---|---|
| [SGLang's post of July 2024](https://www.lmsys.org/blog/2024-07-25-sglang-llama3/), against vLLM 0.5.2 | Llama 3 with 8, 70 and 405 billion weights, A100 and H100, vLLM with default settings | 1.03 to 3.14 times, **1.71 in the middle** | D |
| The same post, against TensorRT-LLM 0.10 | 18 pairs, A100 and H100 | 0.76 to 1.47, **0.99 in the middle**. Behind with long prompts | D |

![Dots for all pairs of the test. Against vLLM 24 dots from 1.03 to 3.14 with 1.71 in the middle. Against TensorRT-LLM 18 dots around 1.](../../assets/charts/lang-dots.svg)

**Figure 5. The headline is the last dot.** Source: SGLang's post, July 2024, bars measured by us.

**The famous idea was off.** The post says that the reuse of text was switched off for all engines. It explains its lead by ["excellent system engineering"](https://www.lmsys.org/blog/2024-07-25-sglang-llama3/). So SGLang won its name as a server without the tree that had made it.

## Checking the arithmetic

We measured the bars in the post's own drawing. The headline "up to 3.1x" is one pair: the model with 70 billion weights in 8 bits and short prompts, 3.14 times. On the largest model the range is 1.03 to 1.48. A day after publication the authors corrected the post, because the artificial prompts had been much shorter than stated.

The two counts of reports have a further limit. They count texts that contain a word, and not people.

## What was not disclosed

- How many people ever wrote programs in the language.
- Why it was given up. It left the list of features in April 2026, and in August a note called it no longer maintained. We found no reason in either place.
- What the users of the server gained in their own services.

**A user who came and went.** In August 2024 xAI said that two people had rebuilt its serving on SGLang in three days. One of them was Lianmin Zheng, who leads the project. In November 2026 Elon Musk reportedly wrote that xAI had dropped it for its own code (press reports only, grade E; we could not open the post).

## What others could and could not copy

**The idea spread quickly.** vLLM offered automatic reuse of text as an option within four months. Whether it took the idea from SGLang is not proven, and its first work on it may be older than SGLang's paper ([page 3.0](../3.00-history.md)).

**They could not copy the reason to look for it.** The team saw the pattern because it wrote the programs that caused it. Makers of a pure server see requests, and a request does not say that it is one of forty.

**Were languages for prompts a mistake?** Three others give no clear answer. LMQL's last release dates from October 2023. Guidance had one in February 2026. DSPy, which describes tasks and not prompts, is alive.

## The lesson

**Build the demanding customer yourself, and keep what it teaches you when it leaves.** The language was the customer. It asked for things that no ordinary client would have asked for in 2023. Two years later every coding agent asks for them, without knowing the language.

**And the interface that everybody already speaks wins against a better one,** in our reading. The team gave its server OpenAI's format from the first release.

The nearest semiconductor comparison is a test chip. It exists to stress a new process, and nobody mourns it when the process ships. The comparison breaks on the label. This test chip was sold as the product.

## Related pages

- [3.2 SGLang](../deep-dives/3.02-sglang.md)
- [The story of RadixAttention](../../part-2-techniques/breakthroughs/07-radixattention.md)
- [Case 3.19.1: vLLM](01-vllm-history.md) and [case 3.19.3: Hugging Face's engine](03-tgi-maintenance.md)

## Sources

- [A] SGLang source code and README at versions 0.1.3 and 1.0.1; counts in `data/calc/sglang_language_commits.csv`
- [C] LMSYS (2024-01-17). SGLang launch post. <https://www.lmsys.org/blog/2024-01-17-sglang/>
- [D] LMSYS (2024-07-25). SGLang 0.2 on Llama 3. <https://www.lmsys.org/blog/2024-07-25-sglang-llama3/>
- [B] GitHub issue search (2026-12-30), counts in `data/calc/case_counts.csv`
