# Verification log

What we could not confirm, what conflicts, and what could not be opened. Newest session first.

## Session 1, 29 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| Baseten | $200M then $600M run rate in Q1 2026 | One unnamed source; the original article was blocked, so it was read through PYMNTS | Grade E, stated as relayed |
| Baseten | Exploring buying its own GPUs and data-center capacity | Bloomberg blocked; read through another site | Grade E, stated |
| Baseten | $1.5B Series F and $3B Series G | A filing shows $1.096B of the F sold by 29 June 2026; no filing found for the G | "Announced", with the filing figure |
| Baseten | 1st of 27 on GLM-5.3 Fast | Measured in seconds to the first answer token, not minutes per task, and with 4.8% errors | Left off the page; kept in `benchmarks.csv` (row `bt-bm-06`) |
| Baseten | 99.99% uptime | Company claim; the status page does not weight incidents by customer | Both shown, no verdict |
| Baseten | $200M, $825M and $2.15B valuations | Press reports, not company statements | Grade E in the figure |
| Baseten | $4.52 per GPU-hour | Our division of a filing's total; assumes every hour is billed | Labeled as derived |
| vLLM | Five of eleven core seats at Inferact, four at Red Hat | Employers come from project posts; one maintainer's employer is unconfirmed | "We count" |
| vLLM | 61% of November 2026 commits name an AI helper | Counts disclosure lines, not lines of code | Wording limited to "name an AI helper" |
| vLLM | GPT-Ada results on GB300 | Preview; no logs or code; SemiAnalysis's ratios (2.9 to 4.64) and our reading of its curves (2.6 at one point) differ | Both shown, grade B |
| 2.7 | Xia et al. renamed their method in September 2022 | Rests on the authors' note; OpenReview blocked the check | "They say" |
| 2.7 | Xiaomi UltraSpeed uses DFlash | Stated for version 2.5; the page for version 2.6 does not say | "Described an earlier version" |
| 2.7 | InferenceX gains and costs with the predictor on and off | Points are interpolated by the site; engine version not shown | Grade B |
| DeepSeek | Hourly machine counts | Read by eye from a chart; their average matches the stated 226.75 | "Read by eye" |

### Conflicts between sources

- **Contributors to vLLM:** 4,578 (GitHub's count), about 4,117 (our git count), "over 2000" (its own README).
- **Prefill and decode split in vLLM:** documentation says no throughput gain; the team's posts report large gains. Different measures, explained on the page.
- **vLLM's feature table** says speculation does not work with LoRA or overlapped output. Newer documents and code show partial support. The table looks out of date.
- **Baseten Series G:** company blog says $30B; company release says $26B and $30B.
- **DeepSeek predictor (MTP):** acceptance is 85% to 90% in one paper and 80% to 90% in another.
- **Speculation on mixture-of-experts models:** one paper finds up to 1.5 times slower; others find gains.
- **Groq and NVIDIA:** press says $20B; NVIDIA's annual report describes a non-exclusive license and $17B, with no equity bought. In `data/deals.csv`.
- **Modular and Qualcomm:** $3.9B when announced, $3.1B at closing in the filing. In `data/deals.csv`.

### Could not open

Bloomberg, The Information, Wall Street Journal, Forbes, Reuters, Business Wire originals, OpenReview, G2, Snowflake's engineering blog, and most github.com web pages. We used filings, mirrors named in `notes`, git clones, raw files and package indexes instead. SEC filings were partly read as extracts.

### Rows that need a better source

- `funding.csv`: rows with evidence `E`, above all Chinese companies and early Baseten rounds.
- `milestones.csv`: the September 2022 naming date (row `ms-sd-name22`).
- Companies with an empty `compute_ownership` were not checked for it.
