# 2.18.11 Reasoning models and agents

**Type:** breakthrough story 2.18.11 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.15](../cards/2.15-structured-output-agents.md) and [page 1.5](../../part-1-foundations/1.5-workloads.md) · **Reading time:** 9 minutes

> **In one sentence:** in 2024 models learned to think before they answer, in 2025 they learned to act, and each step moved the bottleneck of serving to the other side.

> Anthropic, which made the author of this page, sells products and models that appear in this story. The agent traffic in Figure 4 is from its Claude Code.

## The problem before

A chat model answered at once. In Microsoft's traffic of 2023, the middle reply had 129 tokens. How good the reply was had been settled on the day the model was trained. The usual way to better answers was a bigger model.

And bigger models did not reason much better. On a mathematics contest for schools, GPT-4o solved **12%** of the problems.

## Who solved it

**Writing down the steps.** Jason Wei, Denny Zhou and colleagues at Google showed in [January 2022](https://arxiv.org/abs/2201.11903) that a large model solves more if the prompt contains worked examples. They called it *chain of thought*. Two months earlier Maxwell Nye and others at Google and MIT had trained models to use a [scratchpad](https://arxiv.org/abs/2112.00114).

**Training on the steps.** A Stanford team let a model learn from its own correct solutions in March 2022. OpenAI's o1 carried the idea to a product. Three of its leaders had worked on an earlier OpenAI paper that let a model write many answers and choose the best.

**Letting it act.** ReAct, from Princeton and Google in October 2022, joined thinking with tools. SWE-agent, from Princeton in May 2024, gave a model a workbench for repairing software.

## The insight

![Before: a question goes to the model once and a short answer returns. After: the model thinks, uses a tool, thinks again, many times, and then answers.](../../assets/svg/think-before-after.svg)

**Figure 1. From one reply to a loop.** Source: schematic; traffic of 2023.

**Quality can be bought at the moment of the answer.** Let the model write longer before it commits, and it gets better. Computing moves from a one-time cost, the training, to a cost for every question.

The second insight belongs to agents. **A model need not know. It can look.** It opens a file, runs a test, reads the error, and tries again.

## Why others had missed it

**On the models of the day it did harm.** The 2022 paper reports that writing out steps made most models with fewer than 10 billion weights worse. The gain came only near 100 billion. Few people could try such a model.

**The published tests were discouraging.** Five weeks before o1, a paper from Berkeley and Google DeepMind noted that earlier work had mostly found [negative results](https://arxiv.org/abs/2408.03314).

**One try was the habit,** in our reading. Users and developers asked once and took what came.

**Even inside OpenAI it was disputed.** Noam Brown, who had built poker programs that think before each move, [says](https://www.latent.space/p/noam-brown) that there were clear signs of life in late 2023. Putting resources there was controversial.

## The original result

![Bar chart of problems solved in AIME 2024: GPT-4o 12%, o1 with one try 74%, with 64 tries 83%, with 1,000 tries 93%.](../../assets/charts/think-tries.svg)

**Figure 2. A great leap, and then a thousand times the work for the rest.** Source: [OpenAI](https://openai.com/index/learning-to-reason-with-llms/), September 2024, grade D.

The leap from 12% to 74% changed the field. OpenAI did not say how many hidden tokens it took, how long, or what it cost. The last 19 points needed a thousand tries.

**The limits were printed five weeks earlier.** The paper by Snell and colleagues found that more thinking can beat a model 14 times larger, on easy and medium questions. On the hardest it helped little. And a busy service that writes very much is often better off with the bigger model.

**DeepSeek showed the recipe.** Its trial model R1-Zero, of [January 2025](https://arxiv.org/abs/2501.12948v1), grew from 16% to 71% on the same contest while it was trained. A later version of the paper prints 78%. Its answers grew longer without being asked. The weights were free.

## How it spread

![Timeline: scratchpads in November 2021, chain of thought in January 2022, ReAct in October 2022, SWE-agent in May 2024, o1 in September 2024, Alibaba's QwQ in November 2024, R1 and NVIDIA's fall in January 2025, Claude Code in February 2025, Codex CLI in April 2025, agents passing people on OpenRouter in February 2026.](../../assets/svg/think-timeline.svg)

**Figure 3. Four years from a prompt trick to most of the tokens on one marketplace.** Source: `data/milestones.csv`, 2021 to 2026.

**Alibaba was first with open weights**, 53 days before R1. R1 got the headlines. On 27 January 2025 NVIDIA lost 17% of its value in one day, about $590 billion.

The figure that frightened investors was a training cost of $5.6 million. It is not in the R1 paper. It stands in the report on [V3](https://arxiv.org/abs/2412.19437), which had been public for a month. It covers the last training run only, and says so.

**Agents came from tools for programmers.** Claude Code began as a toy in a terminal that could say which music was playing, its creator [recalls](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built). Given access to files, it started to explore the code by itself.

**The bottleneck moved twice.**

![Two bar charts for each call. Tokens read: chat 1,020, reasoning 3,680, agents 142,016. Tokens written: chat 129, reasoning 1,666, agents 444.](../../assets/charts/think-lengths.svg)

**Figure 4. Reasoning made answers long. Agents made prompts long.** Source: three traffic studies, 2023 to 2026, in `data/workloads.csv`. The agent figure is the highest of five studies. The largest one, of GitHub Copilot, found 68,000 in and 247 out.

First, *writing* became the problem. In these two studies a reasoning model writes about 13 times as much as a chat model. Then agents cut the long answer into many short ones, with a tool call between them. Each call sends the whole history again. So the problem went back to *reading*, and to storing what was read.

## What it made obsolete

![Table of techniques. Prefix caching gained most, guessing ahead gained, routing by cache depends. Switching models in a session, fetching files in advance, and tests with random text lost.](../../assets/svg/think-winners.svg)

**Figure 5. Some techniques became vital, and some lost their point.** Source: cards 2.3, 2.7, 2.11 and 2.12; SWE-agent, May 2024.

**Fetching the right files in advance** was the standard way to give a model code. With GPT-4 Turbo it solved 1.3% of [real software bugs](https://arxiv.org/abs/2405.15793), and 12.5% with a workbench. With Claude 3 Opus, a model by Anthropic, the figures were 3.8% and 10.5%. The workbench cost more for each bug.

**Sizing a service by the average chat** is over as well.

Big models are *not* obsolete. The limit from 2024 still holds: more thinking does not replace knowledge that a model lacks.

## Who made money

![Four boxes. OpenAI sold o1 at 60 dollars for a million written tokens, hidden steps included. NVIDIA sold the extra computing. Claude Code passed 2.5 billion dollars a year in run rate in February 2026. Cursor passed 1 billion in November 2025.](../../assets/svg/think-money.svg)

**Figure 6. Thinking is sold by the token, and hidden thoughts are on the bill.** Source: price page and company statements, 2024 to 2026, grades C and D.

OpenAI charged $60 for a million tokens of o1, and the hidden thoughts counted. DeepSeek asked $2.19 for R1, 27 times less.

**NVIDIA** turned the shock into an argument. Seven weeks after its worst day, its chief said that the world needs "easily 100 times more" computing than expected. The sum given with it was 10 times the tokens at 10 times the speed. It is a seller's round number (grade D).

**The makers of coding tools** followed with the fastest growth. [Claude Code](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) and [Cursor](https://cursor.com/blog/series-d) give run rates, that is, a short period scaled up to a year, by the companies' own word. Nobody earned directly from chain of thought. It was a paper.

## What replaced or improved it

- **Thinking by the dose.** Buyers now choose an effort level. For Claude Opus 5.6, made by Anthropic, the first word of the answer came after 10 seconds at low effort and after 163 at the highest ([independent test](https://artificialanalysis.ai/models/claude-opus-5-6), 29 December 2026).
- **Agents as the main case.** They make 79% of the tokens on one large marketplace.
- **Scheduling whole sessions.** Engines now begin to plan for the pause while a tool runs.

## The semiconductor comparison

A small arithmetic unit, used for many clock cycles, can do the work of a large one used once. Designers call it trading area for time. o1 is the small unit used many times.

It breaks on certainty. The slow circuit gives exactly the same result. A model that thinks for longer may still be wrong, and each further step helps less.

## Related pages

- [1.5 Workloads](../../part-1-foundations/1.5-workloads.md)
- [Coding-agent traffic](../case-studies/06-coding-agent-traffic.md)
- [2.15 Structured output and agents](../cards/2.15-structured-output-agents.md)
- [2.3 Prefix caching](../cards/2.03-prefix-caching.md)

## Sources

- [B] Wei et al. (2022-01-28). Chain of thought. <https://arxiv.org/abs/2201.11903>
- [D] OpenAI (2024-09-12). Learning to reason. <https://openai.com/index/learning-to-reason-with-llms/>
- [B] Snell et al. (2024-08-06). Test-time compute. <https://arxiv.org/abs/2408.03314>
- [B] DeepSeek-AI (2025-01-22). DeepSeek-R1. <https://arxiv.org/abs/2501.12948>
- [B] Yang et al. (2024-05-06). SWE-agent. <https://arxiv.org/abs/2405.15793>
- [C] The Pragmatic Engineer. How Claude Code is built. <https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built>
