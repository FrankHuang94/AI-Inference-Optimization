# 2.19.4 Cursor and Fireworks: when the old file is the guess

**Type:** case study 2.19.4 · **Checked:** 2026-12-30 · **Main source:** posts by the two companies, grade D for speed · **Reading time:** 9 minutes

## The short version

- In May 2024 the code editor Cursor needed a model to rewrite a whole file whenever a small part changed. It did so at about **1,000 tokens a second**, 13 times as fast as the same model without the trick.
- The trick: most of a changed file is the old file. So let the old file be the guess, and check it in long pieces.
- **The numbers rebuild.** They also suggest something the company did not say. On average at least 92% of the tokens were copied, if checking a piece takes as long as writing one token.
- The method was not new. The same loop had been published in 2021, for correcting grammar.
- **A year later Cursor needed it less.** Better models learned to write only the changed lines. Others still sell the trick. OpenAI has said that its version ends in January 2027, together with the last models that support it.

## The organization and its workload

Cursor is a code editor with a model built in, made by the company Anysphere. A strong model proposes a change in a chat window. It often writes only a sketch: "add the count here, leave the rest". Someone must merge the sketch into the real file. Cursor calls this *fast apply*.

A second, smaller model did the merging by writing out the entire new file. **Fireworks**, a company that runs models for others, hosted it. The [test](https://cursor.com/blog/instant-apply) had about 450 edits of files with fewer than 400 lines.

SpaceX completed its [purchase of Cursor's maker](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm) on 14 August 2026.

## The constraint

A programmer waits in front of the screen. A file of 400 lines has about 4,000 tokens. At an ordinary speed the rewrite takes **52 seconds**.

Why not write only the changed lines? In 2024 most models were bad at it. They miscounted lines and lost their place. And merging by a plain program failed in at least 40% of cases with the tools of the day, a founder [said later](https://lexfridman.com/cursor-team-transcript).

## What they changed

![Diagram. The old file on the left is the guess. Three lines match and are kept in one pass. One line differs and is written word by word. After that the text matches again and copying resumes.](../../assets/svg/edit-loop.svg)

**Figure 1. The old file is the guess.** Source: schematic after Cursor's post, May 2024.

**Step 1. Train a merger.** Cursor trained Llama 3 with 70 billion weights to copy faithfully and to change only what the sketch asked for.

**Step 2. Guess with the file itself.** This is [speculative decoding](../cards/2.07-speculative-decoding.md) with one part removed.

| | Ordinary speculation | Speculative edits |
|---|---|---|
| Who guesses | A small model | Nobody. The old file is the guess |
| Cost of a guess | A run of the small model | Nothing |
| Length | About 1 to 8 tokens | Long pieces, length not stated |
| After a miss | Guess again at once | Write word by word until the text matches the file again |

**Step 3. Get it into the server.** Fireworks built an interface through which the caller sends the guess. The server keeps [the longest beginning](https://fireworks.ai/blog/cursor) that matches what the model would have written.

The output is the same as a full rewrite. Only the wait is shorter.

**It was not the first.** In June 2021 a team from Peking University and Microsoft [published the same loop](https://arxiv.org/abs/2106.04970): copy the input, stop at the first difference, write until the text matches again, resume. They used it for grammar, where corrected text is mostly the old text. Cursor does not mention it. Its own part was to bring the idea to code, with a large model trained for it.

## Techniques used

| Technique | Role here |
|---|---|
| [2.7 Speculative decoding](../cards/2.07-speculative-decoding.md) | The base of the trick |
| [2.13 Distillation](../cards/2.13-pruning-sparsity-distillation.md) | A smaller model trained for one job |
| [2.12 Smaller models](../cards/2.12-model-routing-cascades.md) | The strong model thinks, the small one types |

## Results

![Bar chart of characters a second: Llama with speculative edits 3,456, GPT-4o writing only the changes 2,476, Claude 3 Opus writing only the changes 772, GPT-4 Turbo with speculative edits 367, the same Llama without 268, GPT-4 Turbo without 64.](../../assets/charts/edit-speeds.svg)

**Figure 2. Thirteen times against itself, 1.4 times against the rival in a footnote.** Source: Cursor, May 2024, read from its charts, grade D.

| Claim | Rebuilt from the charts | Grade |
|---|---|---|
| About 1,000 tokens a second | 987 | D |
| About 13 times the same model without | 12.9 | D |
| About 9 times GPT-4 Turbo with the same trick | 9.4 | D |
| 4 to 5 times the next fastest model | 4.5 | D |

Chips, number format and load are not stated. That makes all four grade D.

**One bar is missing from the company's chart.** GPT-4o, asked to write only the changes, was just 1.4 times slower. Cursor left it out because its edits scored worse, and says so in a caption. So the claim is speed *at a given quality*. The scores come from a judge model, Claude 3 Opus, and Cursor warns that it may favor Claude's own answers. (Anthropic makes Claude and the author of this page.)

## Checking the arithmetic

**The ratios hold.** They come from one post, so this is consistency, not proof.

**What 13 times demands.** Suppose that checking a long piece takes as long as writing one token. Then each run must yield 12.9 tokens on average. So at most 1 ÷ 12.9 = 7.8% of the tokens can have been written singly. **On average at least 92% were copied.** Cursor never published this share.

![Bar chart of the speed-up by the share of new text: 35 times at 0%, 21 at 2%, 13 at 5%, 7.9 at 10%, 3.7 at 25%, 1.9 at 50%, 1 at 100%.](../../assets/charts/edit-changed.svg)

**Figure 3. The trick lives from the lines that do not change.** Source: `scripts/calc/speculative_edits.py`, December 2026, a model.

This is the input that carries the result. With a tenth of the file new, the gain falls to 8. With a quarter new, to less than 4.

**Was the slow version a fair rival?** Here we have a separate source. Ten months earlier the same author had published [measurements and a formula](https://cursor.com/blog/llama-inference) for a model of this size.

![Two bars of tokens a second: 74 by the formula for eight A100 chips, 77 for the version without the trick.](../../assets/charts/edit-baseline.svg)

**Figure 4. The slow version matches an older server.** Source: Cursor, July 2023 and May 2024.

The two agree within 3%. But the formula was measured on two chips and only projected to eight. For eight H100 chips, the usual server of May 2024, it gives 124. So the baseline was normal for an older server. We cannot tell whether a newer one would have been faster.

**Could it have been raw power?** No. Writing 1,000 tokens a second one at a time would need the full memory speed of some 40 H100 chips for one user.

## What was not disclosed

- Chips, number format, load and engine version.
- The length of a guess, and the rule for starting to copy again.
- The share of tokens that were copied.
- Cost, number of edits, and what Cursor paid.
- Complaints. In a user forum of 2025, people blamed the merging model for lost code and for long waits on files above 4,000 lines (grade E).

## What others could and could not copy

**It was copied at once.** Fireworks opened a simpler form six weeks later. By its description the server copied up to the first difference and then wrote normally. OpenAI offered *Predicted Outputs* in November 2024. It charges for wrong guesses. Zed, another editor, and two young companies, Relace and Morph, built their own. The open engines have a cousin of the method that copies from the prompt.

**Harder to copy,** by our reading, was the data: real edits from an editor in daily use, to train a model that copies without mistakes. Relace [solved it](https://relace.ai/blog/relace-apply-3) by working with companies that build apps from prompts. In October 2025 it claimed over 10,000 tokens a second (company claim, grade D).

**Then the need shrank.**

![Timeline: the loop for grammar in June 2021, Cursor in May 2024, Fireworks in June, OpenAI in November 2024, Zed in February 2025, GPT-4.1 in April 2025, Cursor's search and replace in May 2025, the purchase by SpaceX in August 2026, OpenAI's end notice in October 2026.](../../assets/svg/edit-life.svg)

**Figure 5. Invented, famous, copied, and less needed.** Source: `data/milestones.csv`, 2021 to 2026.

In April 2025 OpenAI released GPT-4.1, trained to write only changed lines. The same post still recommended Predicted Outputs for full rewrites. In May, a year and a day after the famous post, Cursor added a [search-and-replace tool](https://cursor.com/changelog/0-50) and called it nearly twice as fast on a sample file. It came first to Anthropic's models. In April 2026 it wrote that each model now gets the editing format it was trained on. OpenAI will close the last models with Predicted Outputs on 14 January 2027.

We could not confirm whether Cursor still runs the merging model. The last proof is from July 2025. Its own newer models use ordinary speculation. And the partnership is over: after a break-in at Fireworks, Cursor wrote in November 2026 that it had [moved all its traffic away](https://cursor.com/blog/security-incident-update).

## The lesson

The cheapest guesser is the document you already have. And a record speed can solve a problem that better training makes smaller a year later. Before paying for speed, ask what share of the output is new.

The nearest semiconductor comparison is a chip revision that changes only the metal layers. Most masks are reused, so it is quick and cheap. The gain dies as more layers change. The comparison breaks on checking. Reused masks are trusted. Here every copied word is still verified.

## Related pages

- [2.7 Speculative decoding](../cards/2.07-speculative-decoding.md)
- [Story: speculative decoding](../breakthroughs/05-speculative-decoding.md)
- [2.15 Structured output and agents](../cards/2.15-structured-output-agents.md)
- [Coding-agent traffic](06-coding-agent-traffic.md)

## Sources

- [D] Cursor (2024-05-14). Editing files at 1000 tokens per second. <https://cursor.com/blog/instant-apply>
- [D] Fireworks (2024-06-23). <https://fireworks.ai/blog/cursor>
- [C] Cursor (2023-07-20). Llama inference. <https://cursor.com/blog/llama-inference>
- [B] Sun et al. (2021-06-09). Shallow aggressive decoding. <https://arxiv.org/abs/2106.04970>
- [C] Cursor (2025-05-15). Version 0.50. <https://cursor.com/changelog/0-50>
- [A] SpaceX (2026-09-30). Quarterly report, note 20. <https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm>
