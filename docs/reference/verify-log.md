# Verification log

What we could not confirm, what conflicts, and what could not be opened. Newest session first.

## Session 2, 29 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 0.2 | About 30 ms to tokenize and 1 ms to turn tokens back into text | Our own rough test on one processor thread; we found no published figure for the second | Marked as ours |
| 0.2 | Time and cost of five kinds of request | A model stretched from one measured machine | Labeled as a model |
| 0.3 | Ratios at 200, 330, 387 and 500 tokens a second | Our arithmetic from preview data; the site interpolates between points | Grade B, stated |
| 1.2 | Rubin memory speed, 19.2 TB/s | Another NVIDIA page says 22 | Both given |
| 1.3 | vLLM reserves 1,697 to 3,004 bytes for each token of DeepSeek V4.1 Flash | Our division of figures in public logs; causes not separated | Grade C, stated |
| 1.3 | Cache sizes for GLM-5.4, Kimi K3.1 Pro, Qwen3.5 and gpt-oss | Computed from configuration files; no maker publishes them | Stated |
| 1.5, 2.0 | Agents sent 79% of tokens | One marketplace, its own classifier | Stated |
| 2.0 | Google priced cached tokens first, on 14 May 2024 | The price rests on a same-day post by a third party | Grade E, stated |
| 2.0 | Model design made writing 3.5 to 8.6 times cheaper | Company test, read from its chart | Grade C, stated |
| 2.0 | Rubin CPX, a chip for reading only | Off NVIDIA's 2026 roadmap by press accounts; an NVIDIA vice president said in March 2026 that the idea may return | Quoted through The Register |
| 2.0 | Who earned the money | The page compares NVIDIA's data center revenue, which mixes training and inference, with run rates that services state themselves. NVIDIA does not publish an inference figure | Both limits stated |

### `[VERIFY]` later

Founding dates of OctoML, Neural Magic, RadixArk and FriendliAI. Who first ran separate reading and writing machines in production. Whether TPU 8i and NVIDIA's Groq 3 rack have shipped. Active parameters of GLM-5.4 (32 or about 42 billion; left empty). Why vLLM reserves two to three times the published cache size.

### Conflicts between sources

- **DistServe's gain:** 4.48 times in the first version, 7.4 in the third, against a different baseline.
- **Blackwell against H100:** SemiAnalysis simulated about 18 times in 2024 and measured up to 98 in 2026. Page 0.3 prints both.
- **OpenAI energy:** a 2025 blog post calls 0.34 watt-hours the average; the December 2026 paper gives 0.33 as the median and 2.9 as the average.
- **GB300's gain in MLPerf 6.0:** 2.7 times in NVIDIA's post, against another company's 8-chip entry; 1.91 like for like.
- **Stanford's "18 months"** for a 280-fold price fall is 23 months.

### Could not open

Meta's own Llama configuration files (gated; two agreeing copies used), Google's 2024 price page, several SEC and MLCommons pages, and the usual press sites.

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
