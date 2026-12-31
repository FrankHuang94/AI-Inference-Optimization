# CLAUDE.md: working rules

Read this first, then `PROGRESS.md`. `BUILD_SPEC_inference.md` is the source of truth for scope. All ten sessions of its table are done. What is left is the **monthly refresh**: the prompt in its Appendix A, then "What ages first" in `PROGRESS.md`. One refresh for each session, then stop and report.

## What this is

A visual, sourced knowledge base on how AI inference is made faster and cheaper, who does it, and who keeps the profit. **Software first:** at least 90% of Parts 2 to 4. Mention a chip only when it changes the software or which framework wins.

**Reader:** understands business and chips, does not write software. Explain code in plain English first, then a short annotated excerpt. Never write anything about the reader in this repo. Public sources only. No advice written for a particular buyer.

## Before writing any page

1. Load the matching skill in `.claude/skills/`: `write-technique-card`, `write-framework-deep-dive`, `write-layer-chapter`, `write-breakthrough-story`, `write-case-study`, `write-company-profile`.
2. Read one finished page of the same type (list below) to match quality and voice.
3. Search live. Open primary sources. Read the framework's docs **and code at the pinned commit**.
4. Put the numbers in `data/` first, then write from the data.

| Type | Finished sample |
|---|---|
| Technique card | `docs/part-2-techniques/cards/2.07-speculative-decoding.md` |
| Case study | `docs/part-2-techniques/case-studies/02-deepseek-inference-system.md` |
| Breakthrough story | `docs/part-2-techniques/breakthroughs/02-continuous-batching.md` |
| Framework deep dive | `docs/part-3-frameworks/deep-dives/3.01-vllm.md` |
| Layer chapter (not one of the approved samples) | `docs/part-3-frameworks/layers/3.14-one-framework-many-chips.md` |
| Company deep dive | `docs/part-4-companies/deep-dives/baseten.md` |

## Voice

- Plain English. Short sentences. Active verbs. Define a term the first time, in the sentence where it appears.
- Lead with the answer. Then the evidence. Then the doubt.
- Concrete numbers with units. Name the baseline. Say "company claim" when it is one.
- No hype, no filler, no em dashes. US spelling.
- Use a semiconductor comparison where it helps, and say where it breaks.
- Address no one by name or job. Do not write "as you know from chips".

## Accuracy (details in `docs/reference/evidence-rules.md`)

- Grade every performance claim A to E. State all conditions; write "not stated" for gaps.
- Never multiply separate gains. Never fill a gap. Mark `[VERIFY]` and add it to `docs/reference/verify-log.md`.
- Revenue: type, date, speaker. Deals: reported is not closed; a license is not an acquisition.
- History: first publication, proven by a dated primary source.
- Recalculate every case study. Put the arithmetic in `scripts/calc/`.
- Quotes under 15 words with a link. Code excerpts under 25 lines with link, license and notes.
- A snippet from a search page is not an opened source.

## Visuals (details in `docs/reference/visual-style.md`)

- Minimums: technique card and framework 8, breakthrough, case study and company 5, other pages 4, short profile 1. A timeline or family tree on every card, framework and company page. One animation per technique card.
- One color, one meaning. Use `scripts/viz/svgkit.py` and `chartkit.py`; never hand-write an SVG file.
- Render it, **look at it**, fix it, then register it in `data/visuals.csv`.
- Captions: `**Figure N. Takeaway.** … Source: …, date.`

## Files

- `data/outline.yml`: page list and status (`planned`, `draft`, `sample`, `final`). `make nav` rebuilds the contents tables.
- `data/templates.yml`: required headings, pictures and word range per page type.
- `data/*.csv`: facts. Schema in `data/schema.yml`, guide in `docs/reference/data-schema.md`.
- `docs/reference/` lists (glossary, papers, timeline, fast path, flashcards) and page 6.4 are built from `data/` by `make reference`; never edit them by hand.
- `scripts/viz/<page>.py`: one script per page draws all its pictures. `make visuals` runs them all.
- `scripts/interactive/`: sources of the offline pages (shared style, small chart library, data markers). `make interactive` writes `docs/interactive/*.html`; never edit the built files, except the older speculative-decoding simulator. `labs/`: CPU labs. `tests/`: tests for labs, simulators and calculations.
- Links to the earlier repos: `https://github.com/FrankHuang94/<repo>/blob/HEAD/<path>`. **Check its verdict in `data/audit_pages.csv` before linking it**; audit it first if it has none. Never modify those repos.

## Commands

```bash
make setup            # Python and Node packages for the checks
make check            # everything that must pass before a push
make visuals          # redraw every picture
make nav              # rebuild contents tables from data/outline.yml
make interactive      # rebuild the offline pages after changing data/ or scripts/interactive
make audit            # rebuild the audit tables from data/audit_*.csv
make reference        # rebuild glossary, papers, timeline, fast path, flashcards and page 6.4 from data/
make check-external   # open every outside link (slow, needs the network)
```

Shell tip: github.com HTML and several news sites refuse automated fetches. Use `git ls-remote`, `raw.githubusercontent.com`, PyPI JSON and arXiv directly.

## After each page

`make check` → look at every picture → update `PROGRESS.md` with the exact next step → commit → push. Fix findings before moving on. After each part, a fresh reviewer who has not seen the drafting notes checks explanations, grades, arithmetic, sources and pictures.

Subagents are for parallel fact-finding and independent review only. One author writes the prose.

## Pull requests and branches

Finished work belongs on `main`. If a session can push only to another branch, open **one pull request per session** (build spec, section 8) and tell the owner to merge it before the next session.

## Conflict note

This repo was written by Claude, made by Anthropic, a large inference user that appears in it. Treat Anthropic like any other company, and keep the note in the README.

## Lessons from reviews

- **Session 1 (29 December 2026): the four samples are approved as the pattern.** Copy their depth, tone, grading and picture density. No changes were asked for.
- Strict grading stays, even when it leaves most company claims at D.
- Charts read results with `K.bench(id)` or `K.rows(file)`. A number typed into a chart script is a bug unless it is a labeled model.
- **Never type a link, a version number or a unit from memory.** Copy it from the row in `data/`. In Session 3 several typed from memory were wrong.
- **"Since version" means the tagged code, not the release title.** A feature can be supported in one version and become the default two versions later. Check the default in the code at both tags.
- When two cards touch the same fact, compare them before the review.
- **Before comparing "on" with "off", check that both runs used the same chips.** In Session 4 most 4-bit runs used half as many.
- **Say where in the range a number sits.** One load out of ten is not the result. Give the middle and the ends.
- **Read what the test text is.** Random or artificial text changes cache, expert and guesser results.
- **Use average lengths for cost sums, not a sample request.**
- **Reread a quote in its paragraph.** One was used against its author's meaning.
- **When Anthropic or its models took part in something on the page, say so there.** Name the model, too. "One model of December" hid that it was Claude.
- **State the price behind every dollar figure, and check that it is the price of the thing used.** In Session 5 a whole case was priced as another model.
- **Before you call one number "sober" and another "famous", check that both are the same kind of number.**
- **Compare steps only if they contain the same changes.** Two ladders to one rack disagreed because they were cut in different places.
- **"Nobody", "never", "no engine", "the first" need a search and a source, or the words "that we found".**
- **A reason for what people did or missed is our reading unless they said it.** Say so in the sentence.
- **Show the whole table.** If a paper prints twelve settings, do not print the best six.
- **Have the fixes checked, too.** Nine of the 62 fixes of Session 4 were incomplete or wrong.
- **Mark a picture as viewed only after opening its final form.** In Session 6 a helper script marked redrawn pictures on its own. Registering and viewing are two separate steps.
- **When a test says "failed", read the failures.** The tiny engine's form test counted a capital letter as an error that the question had never ruled out.
- **Two counts of the same thing that disagree are a finding.** Open the items one by one before printing either number.
- **Check every link into source code by script:** the file must exist at the pinned commit, and the line must show what the page says.
- **Read the author list before calling a test independent or outside.** Session 6 had printed two tests as neutral that came from authors with a rival system or from the maker of the tool.
- **A series compared by its first and last day rests on two runs.** Give the middle of three days at each end as well.
- **A corrected sentence is a new sentence.** Nine of 73 corrections in Session 6 were wrong again. Check the new wording at the source, not only the old one.
- **One address of a benchmark can return two models.** InferenceX's address for GLM-5.2 also holds GLM-5.3. Read the name in each row.
- **Give each script its own prefix for picture names.** In Session 7 a new picture overwrote an older one. `make visuals-check` now stops this.
- **Read the result of the tests before you commit, and check that a failing test really stops `make`.** Until Session 7 a pipe in the Makefile hid failures.
- **When a claim has no newer figure, print the date beside it.** NVIDIA's last software figure is two years old.
- **Compare two curves at the same speed for each user, and take the best public run of each rival, whatever its engine or date.** "The best result at this speed or faster" is a different speed for each side. In Session 7 that shortcut, and a rival run picked without a reason, had flattered a chip on three pages. InferenceX's own calculator reads all runs at one speed (`scripts/calc/pairing.py`, `cloud_chips.py`).
- **Before you print one middle, look for two groups inside.** "vLLM and SGLang differ by 1.2 times" hid 1.5 on one server and 1.15 on a split.
- **When a few long jobs carry the sum, give the typical case as well.** Tools take 60% of an agent's hours and almost nothing of its typical request.
- **Read release dates from the package index, not from a tag.** One vLLM tag had been moved by three weeks.
- **Every count needs its rule beside it:** which folders, which dates, which words. Three counts of one thing had three rules.
- **Before you explain a difference between two results, look at the date and the model on both sides.** Trainium3 did not fall behind through its price. Its rival had new runs with a newer model.
- **List what you left out.** A count such as "seven of thirteen" needs the rule and the cases that did not fit it.
- **"Public" has two meanings.** A result can be public while the software behind it is not. Check the image name.
- **Rivals get the same tests.** In Session 8 each company page had shown the outside test that suited its story. Print the same tests, ranks and counts on every page that compares firms, the bad results as well (`data/calc/outside_tests.csv`, `seller_ranks.csv`, `status_pages.csv`).
- **Like evidence, like score.** Lay the facts for all companies side by side before you print a score.
- **A reviewer's wording needs the source, too.** Several wrong sentences of Session 8 were word for word the proposals of the first review.
- **Look up a missing value before you draw a conclusion around it.** 41 of 172 founding years were missing. With them 2023 became by far the largest class.
- **Ask who runs the thing that was measured.** Five of the six fal offers in a neutral test were passed on to partners. And a test of a free engine is no test of the service that its makers sell.
- **Give one seller's whole range.** "Once 72 points behind" had hidden 21 and 11.
- **"Most" means more than half.** The largest group may be a quarter.
- **A test with a fixed schedule has a ceiling.** If the faster side ran out of work, write "at least".
- **No case study without a customer.** A test with a partner is a test.
- **Private people stay out of the data,** also when a public court paper names them.
- **Counts of our own tables go stale.** Tie them to the files in a test (`tests/test_companies.py`).
- **Read a data site's terms before the first scripted request.** The terms of Artificial Analysis forbid scripts and the republishing of its tables. Send it no request. Keep only places, counts and a few ratios, with its name.
- **One table for the same tests.** In Session 9 each short profile had told the test that suited it. Now all sellers of tokens stand in one table (`profiles/README.md`), with "not in it" where a test is missing.
- **Look inside the "private" engine.** In one comparison both sides ran vLLM.
- **Read who wants what in a customer's quote.** One page had said the opposite of its customer. And do not cut the half of a quote that weakens the claim.
- **Compare like prices:** by the hour with by the hour, by the year with by the year. The maker's list price is not the market price.
- **Say "by address" or "by person"** beside every count of code changes. The order can turn round.
- **A license with hiring is not a purchase, and a hire without a license is neither.** Count the three apart, count only what is closed, and check that every page sorts a deal the same way. Two pages that sort the same things must read one table.
- **Search for every tie of Anthropic first:** its purchases, talks that ended, bans, reports of holes, authors on leave.
- **"Durable" needs rivals who tried and failed.** A rival that grows has not failed.
- **No bars on a scale that multiplies.** Use dots with an axis.
- **Check that a drawing script ended without an error before you look at its picture.** Otherwise you look at the old one.
- **When a security count is made, search every firm by name, in the public databases, too.** Seven of 35 had been missed in two rounds. Keep the case and a link in the table, so that others can count again.
- **A line between two runs is not a run.** Compare two sides only where both have results.
- **Ask which program ran on which chips.** In the one neutral test of a closed engine the free vLLM ran on the reading chips.
- **Read two curves in the same way on every page.** One page had used straight lines where the others use the benchmark's own calculator, and an engine looked ahead that is level.
- **Count a hole for all or for nobody.** A hole in Linux itself hit nearly every firm.
- **Name the scale of a score.** One hole has 6.3 on the older scale and 2.1 on the newer.
- **Print both halves of a test.** Three sellers had failed the half that no page told.
- **The margin of one line of business is not that of the firm.** Say which line.
- Add lasting feedback here after each review.
