# Progress

**Last session:** 1 (29 December 2026) · **State:** four sample pages finished, waiting for the owner's review · **Data refreshed:** 29 December 2026

## Exact next step

**Wait for the owner's feedback on the four sample pages.** Then start Session 2: apply the feedback, record lasting points in `CLAUDE.md` and the skills, and build Parts 0 and 1, the audit of the earlier repositories, and page 2.0 (history). Merge the Session 1 pull request into `main` first.

## Session log

| Session | Scope | Status |
|---|---|---|
| **1** | Foundation and four sample pages | Done; in review |
| 2 | Feedback; Parts 0 and 1; audit; 2.0 history | Not started |
| 3 | Cards 2.1 to 2.6, and 2.8 | Not started |
| 4 | Cards 2.9 to 2.16, and 2.17 | Not started |
| 5 | Breakthrough stories; remaining 2.19 cases; review Part 2 | Not started |
| 6 | 3.0; 3.2 to 3.7; 3.17 tiny engine | Not started |
| 7 | 3.8 to 3.16; 3.18; 3.19; review Part 3 | Not started |
| 8 | Company database; 4.0; 4.1; first eight deep dives | Not started |
| 9 | Remaining deep dives; 4.4 to 4.9; review Part 4 | Not started |
| 10 | Parts 5 and 6; reference; fast path; final checks | Not started |

## Sample pages against target

Words are visible prose and tables, without code, captions or the Sources list (`scripts/checks/common.py`).

| Page | Words | Target | Pictures | Minimum |
|---|---|---|---|---|
| 2.7 Speculative decoding | 2,636 | 2,800 | 13 | 8 |
| 2.19.2 DeepSeek case study | 1,431 | 1,500 | 8 | 5 |
| 3.1 vLLM | 2,599 | 3,000 | 14 | 8 |
| 4.3.1 Baseten | 2,068 | 1,800 | 8 | 5 |

Also done: 1 interactive page of 14, 2 animations of 24, 1 lab of 8.

## Independent review

Two reviewers who had not seen the drafting notes checked the four pages on 29 December 2026: one took 2.7 and vLLM, the other DeepSeek and Baseten. Their material findings were fixed in the same session. The largest changes:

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
| revenue.csv | 33 | 40 | |
| deals.csv | 25 | 50 | |
| benchmarks.csv | 178 | 200 | Speculative decoding, vLLM and Baseten only |
| milestones.csv | 109 | 120 | Same |
| frameworks.csv | 47 | 40 | 47 pinned commits |
| framework_features.csv | 84 | 250 | Complete for vLLM; six features for three other engines |
| prices.csv | 36 | 200 | Baseten and Fireworks |
| techniques.csv, case_studies.csv | 1, 3 | 16, 38 | Added as pages are written, so each range has a checked source |
| hardware_generations.csv | 0 | 20 | Session 7 |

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

## Decisions made

- Evidence grades were extended to facts that are not measurements ([evidence rules](docs/reference/evidence-rules.md)).
- A picture must be viewed again after any change, or `make check` fails.
- One script per page draws all its pictures. Pages and calculations are tied together by tests.
- Grade rule made mechanical: one or more missing test conditions drops a performance claim one grade, once.
- The Baseten rank chart uses one measure (minutes per task) and every endpoint that had it. Company pages should pick comparisons by a stated rule.

## Weak areas and open checks

See the [verification log](docs/reference/verify-log.md) for every caution, conflict and blocked source. The main ones:

1. Baseten's revenue rests on one unnamed press source. No margin figure exists.
2. Most Baseten performance claims are grade D, because conditions are missing.
3. In the vLLM support table, six techniques have no traced first version ("not checked").
4. 41% of recent vLLM commits have a known employer, so company shares are minimums.
5. Results previewed on 21 December for AI-written kernels cannot be repeated by outsiders yet.
