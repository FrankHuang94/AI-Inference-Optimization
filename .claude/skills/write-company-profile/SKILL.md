---
name: write-company-profile
description: Write a company deep dive (docs/part-4-companies/deep-dives, about 1,800 words) or a short profile (about 300 words). Use for page types company_deep_dive and profiles.
---

# Write a company deep dive or short profile

Deep dive: 1,800 words (1,500 to 2,300), at least 5 pictures including a timeline. Short profile: 300 words, 1 picture. Sample: `docs/part-4-companies/deep-dives/baseten.md`.

## Research

- [ ] The company's own posts, docs, pricing page and press releases; investor posts; customers' own posts; then top-tier press.
- [ ] Funding: date, amount, pre or post, closed or reported, leads. Record conflicts in `notes`.
- [ ] Revenue: type, date, who said it. **Never derive revenue** from tokens or headcount.
- [ ] Customers by evidence level: customer's own words, joint case study, logo only.
- [ ] Owns or rents GPUs. "Not disclosed" is an answer.
- [ ] Independent performance evidence. If there is none, say that first. **Sellers of tokens get the same outside tests as their rivals**, good or bad: ranks from `calc/seller_ranks.csv`, the four tests in `calc/outside_tests.csv`, the status page in `calc/status_pages.csv`. Add the new company to these files.
- [ ] A test of the free engine or tool is not a test of the service that the company sells.
- [ ] Outages, departures and criticism, not only wins.

Rows go into `companies.csv`, `funding.csv`, `revenue.csv`, `deals.csv`, `prices.csv`, `milestones.csv` before prose. A new company also needs a row in `calc/company_life.csv`, which says what kind of firm it is and where its founding year comes from.

- [ ] **Read its code history** if it claims a part in an open project. Count by company address, then by the people who have used one, and print both. A robot can leave a company's name on the work of others.
- [ ] **Compare the same machine.** GPU prices differ in what they include. Add processor and memory (`calc/modal_same_machine.csv`).
- [ ] **Recount a published test** when the raw records are public, and say which rule gives which gain. If the requests came by a fixed schedule, the faster side may have run out of work: write "at least".
- [ ] **Before "first", "alone" or "the only one"** look at every rival on the same day.
- [ ] **Read a term of a contract in its definition.** A word can name something else there.

## Deep-dive sections

Use the headings in `data/templates.yml`.

- **Pictures:** `scripts/viz/company_kit.py` draws offers, stack, rounds, ranks, scores, price lists and merge rights in one style. One script per company, `scripts/viz/co_<name>.py`. Copy the closest one.
- **Software stack picture:** three zones: open source, private, rented. Only parts with a source.
- **Technical approach:** link each claim to its technique card.
- **Customer case study:** use the case with the best evidence and redo the arithmetic. Who gives the numbers, the customer or the seller? Is the customer also an investor? If no customer case exists, say so and call a test with partners a test.
- **Advantage test:** nine lines scored 0 to 5 by the written rule in `docs/reference/evidence-rules.md`, with the facts for and against in `data/calc/advantage_scores.csv`. Put like evidence of the other companies beside it before you finish: like evidence, like score (`tests/test_companies.py` compares page and table). Then answer: could a well-funded rival or an AI coding system copy this in 12 months? Verdict: **durable, temporary or unproven**.
- **Bull, bear, and the fact that would settle it:** the fact must be observable.

## Fairness

Put the conflict note under the snapshot: Anthropic made the author; name every tie between Anthropic and this company, with a source. Compare the investors in `data/funding.csv` with the releases of Anthropic's rounds (Series C, G and H, and the stock-market filing). So far every company shared at least one. Treat every company the same way. No insider framing, no guesses about undisclosed plans, no recommendation for a particular buyer. Label scores as this repo's judgment. For a chip maker, judge the software and the developer experience.

Finish with `make check`, look at every picture, update `PROGRESS.md`, commit.
