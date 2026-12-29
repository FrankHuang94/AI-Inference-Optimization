# Progress

**Last session:** 2 (29 December 2026) · **State:** Parts 0 and 1, page 2.0 and the audit are finished; the four samples are approved · **Data refreshed:** 29 December 2026

## Exact next step

**Merge the Session 2 pull request into `main`, then start Session 3:** technique cards 2.1 to 2.6, and 2.8. Read card 2.7 first; it is the pattern. Facts already collected for these cards are listed under "Ready for Session 3" below.

## Session log

| Session | Scope | Status |
|---|---|---|
| **1** | Foundation and four sample pages | Done; approved by the owner on 29 December 2026 |
| **2** | Feedback; Parts 0 and 1; audit; 2.0 history | Done |
| 3 | Cards 2.1 to 2.6, and 2.8 | Not started |
| 4 | Cards 2.9 to 2.16, and 2.17 | Not started |
| 5 | Breakthrough stories; remaining 2.19 cases; review Part 2 | Not started |
| 6 | 3.0; 3.2 to 3.7; 3.17 tiny engine | Not started |
| 7 | 3.8 to 3.16; 3.18; 3.19; review Part 3 | Not started |
| 8 | Company database; 4.0; 4.1; first eight deep dives | Not started |
| 9 | Remaining deep dives; 4.4 to 4.9; review Part 4 | Not started |
| 10 | Parts 5 and 6; reference; fast path; final checks | Not started |

## Pages against target

Words are visible prose and tables, without code, captions or the Sources list (`scripts/checks/common.py`).

| Page | Words | Target | Pictures | Minimum |
|---|---|---|---|---|
| 0.1 One-page map | 1,263 | 1,500 | 4 | 4 |
| 0.2 Life of one request | 1,573 | 2,000 | 4 | 4 |
| 0.3 Reading a performance claim | 1,734 | 2,000 | 5 | 4 |
| 1.1 Prefill and decode | 1,572 | 1,900 | 5 | 4 |
| 1.2 Roofline | 1,643 | 1,900 | 4 | 4 |
| 1.3 KV cache | 1,519 | 1,900 | 6 | 4 |
| 1.4 Batching | 1,431 | 1,900 | 5 | 4 |
| 1.5 Workloads | 1,409 | 1,900 | 5 | 4 |
| 2.0 History | 4,210 | 4,500 | 8 | 8 |
| 2.7 Speculative decoding | 2,636 | 2,800 | 13 | 8 |
| 2.19.2 DeepSeek case study | 1,431 | 1,500 | 8 | 5 |
| 3.1 vLLM | 2,599 | 3,000 | 14 | 8 |
| 4.3.1 Baseten | 2,068 | 1,800 | 8 | 5 |

Session 2 pages run about a fifth below their targets. The build spec calls the word count a ceiling, so they were not padded.

Also done: 6 interactive pages of 14, 3 animations of 24, 4 labs of 8.

## Independent reviews

**Session 2.** Two reviewers who had not seen the drafting notes checked the new pages on 29 December 2026: one took Parts 0 and 1 with the offline pages and labs, the other page 2.0 and a random sample of the audit. They reported 25 material errors. All were fixed in the same session. The largest changes:

- **0.3:** the "3 times and 81 times" example compared the new rack only with the headline's own software. Against the best public software on the old rack, the ratios at the two fastest speeds are 14.5 and 21, not 59 and 81. The page now shows both.
- **0.2 and its explorer:** reading a long uncached prompt was priced as if many users could share it. The step now costs about seven times more without the cache, not one and a half.
- **1.1:** a fixed start-up time was missing, so short prompts looked too cheap. Code completion spends about half its time reading, not a fifth.
- **2.0:** the claim that software ideas spread in months and model ideas in years was withdrawn. Four of its six data points broke the chart's own rule. The new chart has ten ideas and no such rule.
- **2.0:** "money followed whoever ran the service" was withdrawn, because our own deal data contradicts it.
- **Audit:** none of 64 rechecked corrections was wrong; five were unfair to the older page and were fixed or removed.

The author and the automatic checks verified the fixes. No second reviewer did.

**Session 1.** Two reviewers who had not seen the drafting notes checked the four pages on 29 December 2026: one took 2.7 and vLLM, the other DeepSeek and Baseten. Their material findings were fixed in the same session. The largest changes:

- **2.7:** the worked example now uses the paper's own draft cost, and the cost section compares like with like.
- **vLLM:** the scheduler animation follows the engine's real rule for reusing freed memory blocks.
- **DeepSeek:** the machine-count match is described as a consistency check, not proof.
- **Baseten:** the rank chart no longer mixes two measures, money is described as announced, and access to capital scores 3 instead of 4.

The fixes themselves were checked by the author and by `make check`, not by a second reviewer.

## Data files

| File | Rows | Final target | Note |
|---|---|---|---|
| companies.csv | 59 | 140 | 93% software or services |
| funding.csv | 84 | 200 | Some rows are parts of others; `notes` says "do not sum" |
| revenue.csv | 34 | 40 | |
| deals.csv | 25 | 50 | |
| benchmarks.csv | 331 | 200 | Target passed; still thin on 2.1 to 2.6 and 2.8 to 2.16 |
| milestones.csv | 185 | 120 | Target passed |
| curves.csv | 147 | | New. Measured speed-against-throughput points, mostly InferenceX |
| workloads.csv | 162 | | New. Traffic shapes with population and period |
| models.csv | 11 | | New. Configurations and cache sizes of open models |
| hardware_generations.csv | 22 | 20 | New. One chip for each row, dense figures |
| frameworks.csv | 47 | 40 | 47 pinned commits |
| framework_features.csv | 84 | 250 | Complete for vLLM; six features for three other engines |
| prices.csv | 92 | 200 | 12 sellers |
| techniques.csv, case_studies.csv | 1, 3 | 16, 38 | Added as pages are written |
| audit_pages.csv, audit_findings.csv | 147, 445 | | New. Source of the audit page |

## Ready for Session 3

- **Milestones** for every card's timeline: `data/milestones.csv`, filter by `technique_id`.
- **2.2 and 2.4:** cache formulas and sizes for 11 models, with the 890-byte derivation (page 1.3, `tests/test_foundations.py`).
- **2.3 and 2.5:** reuse rates, pauses and cache prices for each workload (page 1.5, `workloads.csv`, `prices.csv`); the overflow case on H200 (`curves.csv`, curve `f-cv-v41-h200`).
- **2.6:** MLPerf rounds with their number formats (`benchmarks.csv`, rows `h-bm-*`); audited links in `model_quantization_claude`.
- **2.8:** Sarathi, Splitwise, DistServe and Mooncake results with their real conditions; InferenceX mixes of reading and writing machines (curve `f-cv-m25-gb300`).
- **Interactive pages** still to build with these cards: prefix-cache simulator (2.3) and prefill/decode split simulator (2.8). Put sources in `scripts/interactive/`.

## Findings that affect later sessions

- **NVIDIA signed to buy Hugging Face** (2 September 2026; not closed). Affects 3.0, 3.19.3 and 4.8.
- **Groq:** a non-exclusive license plus hiring, $17B in NVIDIA's filing. Not an acquisition. Affects 4.4 and 4.8.
- **Qualcomm closed its purchase of Modular** (July 2026; $3.9B announced, $3.1B at closing). Modular is no longer independent, so deep dive 4.3.10 needs a new angle.
- **Nscale dropped its purchase of Anyscale** (December 2026). Many sites still call it done.
- **AMD completed its purchase of Taalas** (November 2026, press).
- **Character.AI filed for bankruptcy** (October 2026), and its 2024 engineering post now redirects. Case 2.19.1 may need an archive copy or a replacement.
- **SGLang 1.0** came out on 30 November 2026. **Dynamo 1.8.0** is the newest and bundles SGLang 1.0.0, TensorRT-LLM 1.4.0rc5 and vLLM 0.35.0. **TGI** is archived.
- **vLLM moves every two weeks.** Page 3.1 is pinned to v0.36.0; the next release may switch on a new Rust front end.
- **InferenceX publishes pages that compare speculation on and off, and engine against engine.** Best independent source found so far for Parts 2 and 3.

- **Agents change what matters.** 79% of tokens on one marketplace, with nine tenths reused. Cards 2.3, 2.5 and 2.11 should lead with agents.
- **TensorRT-LLM removed its compiler** (1.3, November 2026). Affects 2.1, 3.3 and 3.8.
- **Cursor belongs to SpaceX** and **OpenRouter to Stripe** since the second half of 2026. Affects Part 4.
- **vLLM reserves two to three times the published cache size** for DeepSeek V4.1 Flash. Worth explaining in 3.1 or 3.6.

## Decisions made

- The owner did not answer three questions from Session 1, so these defaults stand until told otherwise: strict grading stays; the Modular deep dive (4.3.10) will treat it as part of Qualcomm; code excerpts keep the depth of page 3.1.
- Offline pages are now built from `scripts/interactive/` with data from `data/`.

- Evidence grades were extended to facts that are not measurements ([evidence rules](docs/reference/evidence-rules.md)).
- A picture must be viewed again after any change, or `make check` fails.
- The overlap and clipping checks measure the saved shapes, not screen text, because screen text is wider on some machines. `tests/test_chart_checks.py` proves that they catch both faults.
- One script per page draws all its pictures. Pages and calculations are tied together by tests.
- Grade rule made mechanical: one or more missing test conditions drops a performance claim one grade, once.
- The Baseten rank chart uses one measure (minutes per task) and every endpoint that had it. Company pages should pick comparisons by a stated rule.

## Weak areas and open checks

See the [verification log](docs/reference/verify-log.md) for every caution, conflict and blocked source. The main ones:

1. **One machine carries much of Parts 0 and 1.** The time and cost examples rest on InferenceX runs of MiniMax-M2.5 on H200 and B200. They are independent and public, and still one model.
2. **The model-design gain on page 2.0** is a company test read from a chart (grade C). No independent test of the same change was found.
3. **OpenRouter is one marketplace.** Its agent share may not hold for the whole market.
4. **The audit is not a proof.** Readers checked the claims most likely to be repeated, not every sentence. Five of the seven repositories were only sampled.
5. Baseten's revenue rests on one unnamed press source, and most of its performance claims are grade D.
6. In the vLLM support table, six techniques have no traced first version.
7. Results previewed on 21 December for AI-written kernels cannot be repeated by outsiders yet.
