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
| `notes` | Conflicts, missing conditions, exact wording |

Dates are ISO: `2026-12-29`, or `2026-12` or `2026` when the source gives no more. An empty cell means unknown. Never guess.

## Files

| File | One row is | Watch for |
|---|---|---|
| `companies.csv` | a company | at least 70% software or services; `techniques` only where the company documents them |
| `funding.csv` | a round | pre-money or post-money; closed, announced or reported |
| `revenue.csv` | one public figure | type, period and who said it |
| `deals.csv` | a deal | license, license-and-hire and acquisition are different structures |
| `techniques.csv` | one of the 16 techniques | gain range always with its conditions |
| `benchmarks.csv` | one measurement | write "not stated" for missing conditions |
| `milestones.csv` | a dated event | the source must prove the date |
| `frameworks.csv` | a framework | `pinned_commit` is the commit all code links use |
| `framework_features.csv` | one feature in one framework | `since_version` only when a release note or the code history proves it |
| `prices.csv`, `gpu_prices.csv` | one price on one day | list price, not a negotiated price |
| `case_studies.csv` | a case | must have a primary source |
| `hardware_generations.csv` | a chip or system | only what explains software |
| `visuals.csv` | a picture | `viewed` is the date someone looked at the rendered result |
| `calc/*.json` | output of a calculation script | rebuilt by `make calc`, never edited by hand |
| `outline.yml` | the page list | `status` drives the navigation and the checks |
| `templates.yml` | what each page type must contain | headings, pictures, word range |
