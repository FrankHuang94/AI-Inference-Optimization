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
- `zh-CN/`: every page in Simplified Chinese, for reference only. **English is the source; write there first.** `make zh-status` lists the Chinese pages whose English page has changed. Bring the Chinese text up to date, then run `python scripts/checks/zh_status.py --stamp <page>`.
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

The four samples of Session 1 were approved as the pattern on 29 December 2026: copy their depth, tone, grading and picture density. Add lasting feedback here after each review.

**Numbers**

- Charts read results with `K.bench(id)` or `K.rows(file)`. A number typed into a chart script is a bug unless it is a labeled model.
- **Never type a link, a version number or a unit from memory.** Copy it from the row in `data/`.
- Print the same digits in text, picture, table and flashcard.
- **Say where in the range a number sits:** the middle and the ends, not the best load of ten. If a paper prints twelve settings, do not print the best six.
- Before you print one middle, look for two groups inside. When a few long jobs carry the sum, give the typical case as well. Use average lengths for cost sums, not a sample request.
- A series compared by its first and last day rests on two runs. Give the middle of three days at each end.
- **Every count needs its rule beside it:** which folders, dates and words, by address or by person. List what you left out. Two counts of one thing that disagree are a finding: open the items one by one.
- **"How many rose, how many fell" needs a list that a script builds from one written rule.** A list of examples counts what was looked for.
- Counts of our own tables go stale. Tie them to the files in a test. After a change search for the old number in pages, captions, cards and pictures.
- "Most" means more than half. **"Nobody", "never", "no engine", "the first" need a search and a source, or "that we found".**
- When a claim has no newer figure, print the date beside it. Look up a missing value before you draw a conclusion around it.
- No bars on a scale that multiplies. Use dots with an axis.
- **Name the margin at every number:** gross, operating, or after interest, and of which period. Pieces of one dollar must add up; let the script assert it.

**Comparisons**

- **Check that both sides used the same chips, model, date and set of changes** before you compare or explain a difference.
- Compare two curves at the same speed for each user, by the benchmark's own calculator on every page (`scripts/calc/pairing.py`), and only where both sides have runs. Take the best public run of each rival. A line between two runs is not a run.
- Read the name in each row: one address of InferenceX can return two models. A result can be public while the software behind it is not; check the image name.
- **Ask who runs the thing that was measured, and which program ran on which chips.** In one "private" engine both sides ran vLLM. A test of a free engine is no test of the service that its makers sell.
- Read what the test text is: random text changes cache, expert and guesser results. A test with a fixed schedule has a ceiling, so write "at least".
- **Rivals get the same tests,** in one table, both halves of a test, the bad results as well.
- Compare like prices: by the hour with by the hour. State the price behind every dollar figure, and that it is the price of the thing used. A maker's list price is not the market price.
- Before you call one number "sober" and another "famous", check that both are the same kind of number. Say a share *of what*: of a firm's own sales, of all profit, or of one customer's dollar.

**Sources and words**

- **"Since version" means the tagged code, not the release title.** Check the default in the code at both tags. Read release dates from the package index.
- Check every link into source code by script: the file must exist at the pinned commit, and the line must show what the page says. Only programs with a row in `frameworks.csv` are checked, so give each one a row.
- Read the author list before calling a test independent. Say which model and set-up stand behind a best value.
- When a source has been updated, read its newest chart as well as its old text.
- Reread a quote in its paragraph, and who wants what in it. Do not cut the half that weakens the claim.
- **A reason for what people did or missed is our reading unless they said it.**
- A reviewer's wording needs the source, too. A corrected sentence is a new sentence.
- **Read a site's terms before the first scripted request.** Artificial Analysis, Yahoo Finance and StockAnalysis forbid scripts: send them none. From the first keep only places, counts and a few ratios, with its name.
- When two pages touch the same fact, compare them before the review.

**Companies**

- Strict grading stays, even when it leaves most company claims at D. Like evidence, like score: lay the facts for all side by side first.
- **A license with hiring is not a purchase, and a hire without a license is neither.** Count the three apart, only what is closed, from one table.
- A grid of marks needs its rule printed on the page, and every cell must follow it. "Durable" needs rivals who tried and failed. No case study without a customer. The margin of one line of business is not that of the firm.
- Security: search every firm by name, also in the public databases, and keep a link for each case. Count a hole for all or for nobody. Name the scale of a score.
- Private people stay out of the data, also when a court paper names them.
- **When Anthropic or its models took part in something on the page, say so there and name the model.** Search for every tie first: purchases, ended talks, bans, reports of holes, authors on leave.

**Work**

- Mark a picture as viewed only after opening its final form, and check first that its script ended without an error. Give each script its own prefix for picture names.
- **Have the fixes checked, too.** Wherever they were checked again, at least one in ten was incomplete or wrong.
- Read the result of the tests before you commit, and check that a failing test really stops `make`. When a test says "failed", read the failures: the test itself may be wrong.
