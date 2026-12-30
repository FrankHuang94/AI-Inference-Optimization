# Verification log

What we could not confirm, what conflicts, and what could not be opened. Newest session first.

## Session 4, 30 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 2.9 | Load of the busiest chip, 1.7 to 6.1 times the average | Our sums from one model and 31 minutes of a benchmark whose text is artificial; the balanced case was planned on the same traffic | Said on the page; "a best case" |
| 2.9 | One division explains the measured step time | Assumes each expert is fetched once a step at full rated speed; two errors partly cancel | Said below the sum |
| 2.9, 2.10 | Perplexity's speeds by group size | Read from its charts; load and lengths not stated | Grade D |
| 2.10 | A rack against servers, 4.39 times at most | The two curves were measured on different days, and the article gives another date | Grade B, both dates in the figure |
| 2.10 | 7,600 sessions stop with one tray | Our reading of two published results with different software and dates, not a measured failure | "The risk, not a fair race" |
| 2.10 | Mistral's experience with racks | A listener's notes of a talk | Grade D, stated |
| 2.11 | Blind routing finds 11% | The room for 19 openings on each server is our fit | "One fitted number" |
| 2.11 | A wrong turn costs an agent 3.3 seconds | A model that joins three numbers from different sources | "A model" |
| 2.12 | Losing the cache costs 29% more | A model with list prices; assumes that the small model needs as many steps | "A model" |
| 2.13 | vLLM 0.36.0 refuses files pruned by toolkit version 0.16.0 | Read from the code, not run | `[VERIFY]` |
| 2.13 | None of the 20 most used models says that it was pruned | Our reading of model cards and reports; silence is not a denial | One row for each model in `data/model_teachers.csv` |
| 2.14 | 12.6 and 10.0 seconds for the fast student | The page does not repeat the clip length for these two rows | `[VERIFY]`, with a second pair that states it |
| 2.14 | fal: under 3 seconds and 35 times | Company claim; steps, chips and format not disclosed | Grade D, checked against an outside timing of the original |
| 2.16 | Together's gain of 12% to 20% over its own tuned code | Only in press reports, not in its paper | `[VERIFY]` |
| 2.16 | GPT-Ada, 2 to 6 times on GB300 | Preview; no code, logs or correctness report; the site removed its reproduce option | "Cannot be repeated yet", grade B |
| 2.16 | 25% to 61% of commits name an AI helper | Counts who says so. TensorRT-LLM tells agents not to | Said in the figure |
| 2.17 | Share of machine time by workload | Average lengths with one service's speeds from 2025, at a slow pace for each user; no reuse assumed for reasoning | "A model" |
| 2.17 | 45 readings of 4-bit weights with speculation | In three of five setups the 4-bit runs use half as many chips for each copy, and in a fourth the number changes from point to point | Said before the figure; the clean setup is shown apart |
| 2.17, 2.9 | Speculation with spread experts, 1.46 times | With speculation alone the server was full, so part of the loss is a queue | Said below the figure |

### Conflicts between sources

- **Gains from balancing experts:** 0.95 to 2.54 times. The largest used a plan made from the test data; the loss had spare copies that cost more than they saved.
- **Do caches help models with few steps?** On one 9-step model, 1.02 times for new pictures and 3.1 for editing. The makers cannot explain it.
- **Do wide expert groups work across ordinary servers?** Perplexity: 0.08 to 0.17 times with Qwen3 235B, and level or better with DeepSeek V3. DeepSeek ran 144 chips that way.
- **Does deleting experts speed up vLLM?** A 2025 paper with 16 prompts at once says hardly; a test with 128 says 1.22 to 1.47 times. Not settled.
- **Tokens in a 5-second video step:** 19,320 (MLCommons) or about 72,000 (NVIDIA). NVIDIA's fits the larger model.
- **fal's claim to first place in quality** against the same ranking in December: 13th, level with the original within the error.
- **Notes from human experts:** they made agents worse at Together and Databricks, and better at Baseten and Meta.
- **One giant kernel for a whole model:** abandoned at Together, shipped by vLLM and SGLang for AMD chips.
- **Servers against racks on MiniMax-M3:** SemiAnalysis writes that servers win clearly; its own data shows the newer rack about level.
- **llm-d's 2.9 times on coding work** compares 60 conversations with 30. At equal load its own table gives 0.91 to 2.08.

### Could not open

Z.ai and Qwen blogs (script-only pages), a Red Hat page on sparse weights (figures not used), OpenReview, several press sites, Baseten's page on multi-node serving, and most github.com web pages.

### Not found

A public failure rate or repair time for a serving rack. A test with blind routing at InferenceX. An independent quality test of each host's fast video model. The compute and correctness tests behind GPT-Ada. A public test of 4-bit weights together with a compressed cache, of prefix caching with speculation, or of speculation with an offloaded cache.

## Session 3, 30 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 1.2, 2.1 | Recorded launches save 21% of a step | One paper, one user, 7-billion-weight model on an H100; the gain falls to 3% on a slower chip | Conditions given |
| 2.2 | 93.3% smaller notes in DeepSeek-V2 | The split into 82% design and the rest from 6-bit storage is our arithmetic | Stated as ours |
| 2.2 | 14 of the 20 most used open models use learned selection | One week on one marketplace; configuration files read by us | Population stated |
| 2.2 | V4.1 rebuilds the last 128 tokens approximately | The maker says quality is barely affected and gives no number | Stated |
| 2.3 | Savings of one agent task | Our calculation at list prices for one recorded session | `scripts/calc/agent_session.py` |
| 2.4 | Conversations that fit at each number format | An upper bound: working memory is ignored | Stated |
| 2.4 | 0.84 times in a burst with a 4-bit cache | Read off the study's chart | Grade C |
| 2.4 | Cloudflare's 41% | Number of chips, engine version and text lengths not stated | Grade D |
| 2.5 | Load or read again | One link speed for each tier; real links are shared | Stated |
| 2.6 | What short tests hide | Matched pairs differ in model and format | Each row keeps its own conditions |
| 2.8 | Where splitting wins or loses | Our model has two constants fitted to 18 public runs of machines that do both jobs. The split side was only compared with one public test on other chips: same shape, smaller gain | Labeled as a model; both shown in one chart |
| 2.1 | One user's 6.75 times with recording and compiling on | GitHub refused the direct check; read through a summary tool | `[VERIFY]` on the page |
| 2.5 | Offloading gains of 1.32, 4.33 and 5.59 | Single runs. A newer engine build without the tier beat the older build with it at 32 agents | Stated |

### `[VERIFY]` later

- LMCache with hybrid models on vLLM 0.36.0. Its documentation covers one platform only.
- Whether llama.cpp stored compressed latent notes in its first DeepSeek-V2 release.
- The list of models that CacheGen was tested on.
- A Bloomberg report that memory-chip shares recovered after the TurboQuant post (search snippet only, not used).
- The Marin project's report behind the 6.75 times on card 2.1.
- Whether 900 GB/s for NVIDIA's processor-to-GPU link counts one direction or both.

### Conflicts between sources

- **vLLM on hybrid models:** `docs/usage/v1_guide.md` says prompt reuse is not supported. The code and another page say that it is. The option came in 0.26.0 and became the default in 0.28.0. The tagged code settles it.
- **vLLM's fingerprint:** the documentation says SHA-256 since 0.11. The tagged code has it as the default in 0.10.2.
- **Kimi Linear's speed at a million tokens:** about 6 times in the abstract, 2.2 measured with one user in the same paper.
- **Multi-step questions with learned selection:** better than full attention in DeepSeek's 2025 test, slightly worse in Z.ai's and MiniMax's of 2026.
- **Four-bit cache on hard reasoning:** from 40 points lost (SGLang's documentation, one model) to within 2 points (AMD). Formats and models differ.
- **NVIDIA's "about 50%" smaller cache:** 44% by the format, 1.7 times the capacity in one user's test.
- **Do fewer bits make reasoning longer?** One paper says no for 8 bits and for 4-bit weights, and yes at 3 bits. Another finds 4% to 14% more tokens with 4-bit weights.
- **vLLM's first NVFP4 version:** the notes of 0.7.3 list it; the loader first has it at 0.8.0. We use 0.8.0.
- **SGLang 1.0.0:** 30 November in the repository, 1 December on PyPI, 4 December on the release mirror.
- **InferenceX divides output by writing GPUs only** in split runs. Our `curves.csv` divides by all GPUs, so that split and unsplit rows compare.
- **Rule of thumb for splitting:** NVIDIA's guide favors shared machines between 2:1 and 10:1 input to output. An InferenceX test at 8:1 favors the split.

### Could not open

Character.AI's June 2024 post in full, Perplexity's article on splitting, Oracle's blog, TrendForce, Intel's newsroom, OpenReview, most github.com pages (tagged code and a mirror of the release notes were used), and one gated model configuration.

### Not found after a search

- An outside test of a leading model with only its attention changed.
- A quality figure for DeepSeek's 4-bit cache, or evidence that Google serves with TurboQuant.
- An independent test of a disk tier or of a commercial storage product for notes.
- A controlled test of 8 against 4 bits on live agent traffic.
- A price that any provider charges for splitting reading from writing.
- An independent test of cached-input speed at API sellers.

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
