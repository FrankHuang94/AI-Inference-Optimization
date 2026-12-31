---
name: write-case-study
description: Write an engineering or framework case study (docs/part-2-techniques/case-studies, docs/part-3-frameworks/case-studies) or a business case study in Part 4. Use for page types case_study and business_case.
---

# Write a case study

Target 1,500 words (1,200 to 1,900), at least 5 pictures. Business cases in Part 4 run about 900 words (750 to 1,400), also with 5 pictures, and have their own headings in `data/templates.yml`: what happened, the numbers, checking the arithmetic, what was not disclosed, the lesson. Sample: `docs/part-2-techniques/case-studies/02-deepseek-inference-system.md`.

## Gate: is there a primary source?

A case needs the organization's own post, paper, filing or talk. If there is none, replace the case and record why in `PROGRESS.md`. If the vendor is the only source, say so in the header.

## Rebuild the arithmetic

1. List every stated input. Write `scripts/calc/<name>.py` and save `data/calc/<name>.json`.
2. Recompute each headline result. Report the gap, even when it is zero.
3. **Look for a second route to the same number, and ask whether it is truly separate.** In the DeepSeek case, tokens divided by average speed returned the machine count. That is a consistency check, not proof, because the average was built from the same totals. Say which kind of check it is.
4. Read values off charts when needed and say "read by eye".
5. Test the assumption that carries the result, such as GPU price or who pays. Draw that sensitivity.
6. If something does not reconcile, or an input is missing, say so plainly.
7. Add a test in `tests/` so the page and the calculation cannot drift apart.

## Business cases

- [ ] One question, one answer. The pages 4.0 and 4.1 tell the story of the whole field; a case takes one number apart.
- [ ] Divide only what has the same date, scope and kind. A run rate is not revenue, bookings are not sales, a target is not a round.
- [ ] Put the pairs you divided into `data/calc/` with the ids of the rows they come from.
- [ ] A model with round numbers may show what a price assumes. Call it a model, print the inputs beside it.
- [ ] Reasons: quote what the people said. Everything else is "our reading".

## Sections

Use the headings in `data/templates.yml`. "What was not disclosed" and "what others could and could not copy" are the parts readers cannot get elsewhere, so give them real content. End with a lesson that transfers, one semiconductor comparison, and where it fails.

## Pictures

Architecture · before and after · the result · the arithmetic check · the sensitivity. Add independent evidence if it exists.

Add a row to `data/case_studies.csv`. Finish with `make check`, look at every picture, update `PROGRESS.md`, commit.
