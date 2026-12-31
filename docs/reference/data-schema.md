# Data guide

`data/` is the single source of truth. Charts and tables read from it. The exact rules are in [`data/schema.yml`](../../data/schema.yml), and `make data` checks every row.

## Columns on every row

| Column | Meaning |
|---|---|
| `source_url` | The page that was opened, as deep a link as possible |
| `source_type` | filing, paper, official_docs, release_notes, source_code, repo_metadata, package_index, company_post, press_release, benchmark, press or estimate |
| `as_of` | The date the fact was true or published |
| `retrieved` | The date we opened the source |
| `evidence` | A to E, see [evidence rules](evidence-rules.md) |
| `notes` | Conflicts, missing conditions, exact wording. A file named here must exist in this repository |

Dates are ISO: `2026-12-29`, or `2026-12` or `2026` when the source gives no more. An empty cell means unknown. Never guess.

## Files

| File | One row is | Watch for |
|---|---|---|
| `companies.csv` | a company, or one business of a group with two in this field | at least 70% software or services; `techniques` only where the company documents them; `ended` is the day on which it was sold, closed or lost its team. `founded` is the year of the firm. For one business of a large group `calc/company_life.csv` also says since when that business exists. The same file names the source of a year that does not stand on the page of the row, and says where sources disagree |
| `funding.csv` | a round | pre-money or post-money; closed, announced or reported |
| `revenue.csv` | one public figure | type, period and who said it |
| `deals.csv` | a deal | license, license-and-hire and acquisition are different structures |
| `techniques.csv` | one of the 16 techniques | gain range always with its conditions |
| `benchmarks.csv` | one measurement | write "not stated" for missing conditions |
| `technique_pairs.csv` | two techniques used together | `gain_both` is measured, never a product; the verdicts are defined on page 2.17 |
| `milestones.csv` | a dated event | the source must prove the date |
| `frameworks.csv` | a framework | `pinned_commit` is the commit all code links use |
| `framework_features.csv` | one feature in one framework | `since_version` only when a release note or the code history proves it |
| `prices.csv`, `gpu_prices.csv`, `media_prices.csv` | one price on one day | list price, not a negotiated price |
| `case_studies.csv` | a case | must have a primary source |
| `hardware_generations.csv` | one chip | dense arithmetic only; vendors often print figures "with sparsity", which double it |
| `attention_designs.csv` | one of the 20 most used open models | its attention design and how many numbers it stores for each token |
| `attention_quality.csv` | a pair of models that differ in their attention | test scores of both |
| `citations.csv` | one year | how often the 2018 paper on checking several guesses at once was cited, in two databases |
| `native_formats.csv` | one of the 20 most used open models | the number format in which its maker ships the experts or main weights; not the format that a host computes in |
| `seller_quality.csv` | one endpoint of one open model in Epoch AI's test of December 2025 | right answers in percent, counted by us from the raw logs with every refused request as wrong; Epoch's own figure; share of missing answers |
| `model_teachers.csv` | one of the 20 most used open models | whether its maker says that it learned from a teacher model, and why; `not_found` is not a denial |
| `precision_labels.csv` | an open model on OpenRouter | how many hosts state 4, 8 or 16 bits, and how many say nothing |
| `models.csv` | an open model | cache size for each token, computed from the published configuration; `simple_formula` says whether the textbook formula holds |
| `curves.csv` | one measured point on a speed-against-throughput curve | total tokens include input, and cached input for agent runs |
| `workloads.csv` | one measured fact about traffic | median and mean differ widely; `population` says whose traffic |
| `audit_pages.csv`, `audit_findings.csv` | a page of an earlier repo; one wrong, outdated or unsourced statement | the audit page is built from these by `make audit` |
| `visuals.csv` | a picture | `viewed` is the date someone looked at the rendered result |
| `glossary.csv`, `key_papers.csv`, `master_timeline.csv`, `diligence.csv`, `fast_path.csv`, `flashcards.csv` | one line of a reference page, or one of the hundred questions of page 6.4 | the pages are built from them by `make reference`; never edit those pages by hand |
| `calc/cost_inputs.csv`, `calc/work_points.csv`, `calc/chat_points.csv` | one input of the cost model with its source; one measured machine | `scripts/calc/token_cost.py` turns them into `cost_*.csv`, `breakeven*.csv` and `one_customer.csv`, for pages 5.1, 5.4 and 5.6 |
| `calc/price_history.csv` | one list price of one model from its first to its last day | 150 rows come from two public price files kept by volunteers (grade D); no end date can mean that the end is not known |
| `calc/price_index.csv`, `calc/price_decomposition.csv`, `calc/price_rises.csv`, `calc/same_ability.csv`, `calc/best_answer.csv` | one year of one line; one step of one chain of prices; one rise; one model that reached a level of ability for less than any before it; one record holder | page 5.2 says what each line holds fixed |
| `calc/chain_margins.csv`, `calc/margin_conflicts.csv`, `calc/value_capture.csv`, `calc/tolls.csv` | one margin; two figures for one firm that differ; one firm's value and sales; one fee as a share of something | read `definition` before you compare |
| `calc/tokens_over_time.csv`, `calc/spending_over_time.csv`, `calc/price_volume.csv` | one public count of tokens; one sum of money; one period with price, tokens and money | no two counts follow the same rule |
| `calc/model_successors.csv`, `calc/price_moves.csv`, `calc/discount_kinds.csv` | one new model and the one that it follows; cuts and rises of a year; one kind of discount at one seller | the pairs are ours, by the rule in `scripts/calc/price_moves.py` |
| `calc/usual_gains.csv` | the usual gain of one technique card, and where it loses | `source_row` names the row of `benchmarks.csv` or the file behind it; empty means that we have no usual value |
| `calc/ai_code_evidence.csv`, `calc/signposts.csv`, `calc/forecasts.csv` | one fact about machine-written code; one dated event or threshold to watch; one forecast, checked where possible | the thresholds are ours |
| `calc/advantage_scores.csv` | one factor for one company | nine rows for each company deep dive; the score printed on the page is this one; the rule is in [evidence rules](evidence-rules.md#the-advantage-test-on-company-pages) |
| `calc/outside_tests.csv`, `calc/seller_ranks.csv`, `calc/status_pages.csv`, `calc/company_commits.csv` | one seller in one outside test; one offer of a model; one status page; one company in one project | counted by one rule for all companies, so that the company pages can be compared |
| `calc/profile_facts.csv` | one fact of one company behind a small picture | `key` groups the rows of one picture; every row has its own link, date and grade |
| `calc/short_profiles.csv` | one of the 35 firms with a short profile | how the index sorts them: engine, outside test, security case in 2026 with a link |
| `calc/short_tests.csv` | one of the 13 of them that sell tokens | the same outside tests for all, made by `scripts/calc/short_tests.py` |
| `calc/hosts_trust.csv` | one of three hosts | what happened to keys and customers' data in 2026, page 4.5.1 |
| `calc/deal_results.csv`, `calc/deal_accounts.csv` | what became of one product after a sale; how a listed buyer booked one price | the rule for "kept", "folded in" and "closed" stands in `scripts/calc/deal_results.py` |
| `calc/people_origins.csv`, `calc/company_origins.csv`, `calc/origin_edges.csv`, `calc/breakthrough_people.csv`, `calc/steering_seats.csv` | one public role of one person; one firm with its origin; one line of the network; one inventor then and now; one seat in a project | names and public roles only; the rules stand in `scripts/calc/origins.py` |
| `calc/engine_comparisons.csv`, `calc/engine_leads.csv` | one published comparison of a private with an open engine; one lead with two dates | `tester` says who ran it |
| `calc/support_prices.csv`, `calc/vllm_by_company.csv`, `calc/lab_commits.csv`, `calc/project_share_by_year.csv` | one offer of paid care; one company in one half-year of vLLM; one firm in one project; one firm in one older project and year | by address and by person are two rules: a person counts for the last company address used |
| `calc/serverless_*.csv`, `calc/host_security.csv` | one seller of machines on demand | the bill is recalculated by `scripts/calc/serverless_bill.py` |
| `calc/*.csv` | one count or reading behind a single page, for example lines counted in source code or points of a public benchmark | no common columns; the page, or the source line of its picture, names the file and says how it was made |
| `calc/*.json` | output of a calculation script | rebuilt by `make calc`, never edited by hand |
| `outline.yml` | the page list | `status` drives the navigation and the checks |
| `templates.yml` | what each page type must contain | headings, pictures, word range |
