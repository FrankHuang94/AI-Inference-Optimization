---
name: write-layer-chapter
description: Write one of the seven software-layer chapters in Part 3 (docs/part-3-frameworks/layers). Use for any page of type layer_chapter in data/outline.yml.
---

# Write a layer chapter

Target 2,000 words (1,700 to 2,600), at least 5 pictures. A layer chapter explains one slice of the software stack across many projects. It is not a list of tools and not a small deep dive.

## Before writing

1. Read the technique cards and deep dives that touch the layer. **Link to them; do not retell them.** If the new facts contradict an older page, correct the older page in the same session.
2. Decide the one question that the chapter answers, for example "why do engines still use handwritten kernels?" Lead with the answer.
3. Read the real code of one tool at a pinned commit, for the mechanism.

## Sections

Use the headings in `data/templates.yml`.

- **What this layer does:** where it sits, in plain English, with one picture of the stack.
- **How it developed:** a dated picture. Include what failed.
- **The players:** one table. Name, maker, what is different, license, state today. State the version and the date read. "In use at" needs the user's own word.
- **One mechanism, step by step:** follow one piece of work through real code. One excerpt under 25 lines, with link, license and notes.
- **What the evidence says:** a table with grades. At least one result where the idea loses. Show the whole range.
- **What the engines use:** defaults read from the code at the commits in `data/frameworks.csv`.
- **When it matters, and when not.**

## Pictures

Stack or map · timeline · the mechanism · the evidence · who uses what.

Finish with `make check`, open every picture, update `PROGRESS.md`, commit.
