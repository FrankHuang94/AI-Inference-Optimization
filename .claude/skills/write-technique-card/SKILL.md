---
name: write-technique-card
description: Write or revise one of the 16 technique cards in Part 2 (docs/part-2-techniques/cards). Use for any page of type technique_card in data/outline.yml.
---

# Write a technique card

Target 2,800 words (2,300 to 3,500), at least 8 pictures, one animation, one interactive page, one lab. Sample: `docs/part-2-techniques/cards/2.07-speculative-decoding.md`.

## 1. Research, before any prose

- [ ] Original papers: open the full text, not the abstract. Record first-version date, authors, employer, model, hardware, batch size, baseline and the exact table number.
- [ ] Who published **first**. Popular accounts often credit the wrong team. Check the related-work section of each paper.
- [ ] Latest work: search the last six months by name. Newest methods are often only in engine docs.
- [ ] Engines: read the docs **and** the code at the commit pinned in `data/frameworks.csv`. Record since which version, the switch that turns it on, and stated limits.
- [ ] One production use with a primary source and numbers.
- [ ] Evidence that it fails or stops helping. Every technique has some.
- [ ] Audit any earlier-repo page you plan to link.

Write rows into `benchmarks.csv`, `milestones.csv`, `framework_features.csv` and `techniques.csv` before writing the page.

## 2. The 14 sections

Use the exact headings in `data/templates.yml`. What makes each one good:

| Section | Good means |
|---|---|
| 1 Idea in 30 seconds | One everyday comparison, and the sentence where it breaks |
| 2 Before and after | Two pictures: static before/after, then the animation |
| 3 Development history | Drawn timeline plus family tree. Name dead ends, with evidence that they died |
| 4 Breakthrough | One insight, one picture, what changed because of it |
| 5 How it works | Numbered steps, then pseudocode under 25 lines |
| 6 Variants | A table: how each differs, best use, maturity |
| 7 Bottleneck | Say which resource it saves **and which one it spends** |
| 8 Worked example | Real numbers a reader can redo with a calculator; reuse the lab's formula |
| 9 Evidence | Table with all conditions and a Grade column. Include a negative result |
| 10 Mini case | One named production use, about 300 words, with what was not disclosed |
| 11 Helps, fails, costs | Quality, memory, complexity, reliability |
| 12 Framework support | Version, switch, limits; then inventor and sellers |
| 13 Commodity test | Dates for paper, open source, standard feature; the gap in months |
| 14 Last six months | Dated items only, then open problems |

## 3. Pictures

One script `scripts/viz/<slug>.py`. Usual set: before/after, animation, timeline, family tree, the insight, variants, formula chart, evidence chart, bottleneck. Every number comes from `data/` or a script in `scripts/calc/` or `labs/`.

## 4. Lab and simulator

Same formulas in Python and JavaScript, compared by a test in `tests/`. State what is simplified. Check against a formula or a published table.

## 5. Finish

`make check`, look at every picture, update `PROGRESS.md`, commit.
