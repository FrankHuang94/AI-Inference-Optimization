# Progress

**Last session:** 3 (30 December 2026) · **State:** Parts 0 and 1, page 2.0, cards 2.1 to 2.8 and the audit are finished; the four samples are approved · **Data refreshed:** 30 December 2026

## Exact next step

**Merge the Session 3 pull request into `main`, then start Session 4:** technique cards 2.9 to 2.16, and page 2.17 on combining techniques. Read cards 2.7 and 2.8 first; they are the pattern. Facts already collected are listed under "Ready for Session 4" below.

## Session log

| Session | Scope | Status |
|---|---|---|
| **1** | Foundation and four sample pages | Done; approved by the owner on 29 December 2026 |
| **2** | Feedback; Parts 0 and 1; audit; 2.0 history | Done |
| **3** | Cards 2.1 to 2.6, and 2.8 | Done |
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
| 2.1 Kernels and compilers | 2,523 | 2,800 | 11 | 8 |
| 2.2 Efficient attention | 2,455 | 2,800 | 12 | 8 |
| 2.3 Prefix caching | 2,597 | 2,800 | 10 | 8 |
| 2.4 KV cache compression | 2,474 | 2,800 | 12 | 8 |
| 2.5 KV cache offloading | 2,641 | 2,800 | 9 | 8 |
| 2.6 Quantization | 2,480 | 2,800 | 12 | 8 |
| 2.7 Speculative decoding | 2,636 | 2,800 | 13 | 8 |
| 2.8 Splitting prefill from decode | 2,706 | 2,800 | 10 | 8 |
| 2.19.2 DeepSeek case study | 1,431 | 1,500 | 8 | 5 |
| 3.1 vLLM | 2,599 | 3,000 | 14 | 8 |
| 4.3.1 Baseten | 2,068 | 1,800 | 8 | 5 |

Most pages run a tenth to a fifth below their targets. The build spec calls the word count a ceiling, so they were not padded.

Also done: 8 interactive pages of 14, 10 animations of 24, 6 labs of 8.

## Independent reviews

**Session 3.** Two reviewers who had not seen the drafting notes checked the seven cards, the two simulators and their labs on 30 December 2026. One took 2.1 to 2.4, the other 2.5, 2.6 and 2.8. They reported 39 material errors, one of which the author had already found. All were fixed in the same session. The largest changes:

- **2.8, the model behind the simulator:** a start-up delay was charged as work to the split fleet and not to the mixed one, so splitting looked worse than it is. Public runs show that it is a delay. The corrected model gains 16% to 25% for a large fleet, not up to 17%, and has the same shape as a public test that it was not fitted to.
- **2.8, evidence:** results from Meta's simulator were described as measured. One university test and NVIDIA's agent recipes were shown only where the split lost. Both sides are now on the page.
- **2.6:** "4 bits help reading only on chips with 4-bit units" was wrong for one of the two formats.
- **2.5:** total tokens were called output, and one grade A became B.
- **2.4:** the claim that compression never speeds up a user was wrong for 8 bits and long texts. The weak spots of 4-bit formats were understated.
- **2.2:** the speed at which rivals copy a design was understated: about a year, not months.
- **2.1:** a grade, a sandbox setting and one motive were wrong.

The author and the automatic checks verified the fixes. No second reviewer did.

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
| benchmarks.csv | 636 | 200 | Target passed; thin on 2.9 to 2.16 |
| milestones.csv | 343 | 120 | Target passed |
| curves.csv | 272 | | Measured speed-against-throughput points, mostly InferenceX. Output is divided by all GPUs, also in split runs |
| workloads.csv | 186 | | Traffic shapes with population and period |
| models.csv | 11 | | Configurations and cache sizes of open models |
| attention_designs.csv, attention_quality.csv | 23, 34 | | New. Attention design of the most used open models; matched quality tests |
| precision_labels.csv | 12 | | New. What providers say about the number format they serve |
| hardware_generations.csv | 22 | 20 | One chip for each row, dense figures |
| frameworks.csv | 47 | 40 | 47 pinned commits |
| framework_features.csv | 208 | 250 | Cards 2.1 to 2.8 done for the four main engines, LMCache, Dynamo and others |
| prices.csv | 111 | 200 | |
| techniques.csv, case_studies.csv | 8, 3 | 16, 38 | Added as pages are written |
| audit_pages.csv, audit_findings.csv | 147, 445 | | Source of the audit page |

## Ready for Session 4

- **2.9 and 2.10:** expert models and racks. Large share of the best InferenceX points; the split simulator (2.8) shows why small fleets lose.
- **2.11:** cache-aware routing. Card 2.3 has the reuse arithmetic, and `labs/prefix-cache` can be extended to several servers.
- **2.12 and 2.13:** page 1.5 has the task mix; `precision_labels.csv` and card 2.6 show how providers describe what they serve.
- **2.16:** AI-written kernels, previewed on 21 December 2026 (page 3.1, card 2.1). Outsiders cannot repeat the result yet.
- **2.17:** pairs with evidence so far: quantization with speculation (2.6, 2.7), compression with splitting (2.4, Cloudflare), offloading with small notes (2.5, 2.2), reuse with hybrid models (2.2, 2.3).
- **Shared chart helpers:** `scripts/viz/card_charts.py` draws the evidence, adoption and simple bar charts of a card.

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
- **The same compiler retreat happened in all three main engines within ten weeks** (October to December 2026): SGLang, TensorRT-LLM, vLLM. Affects 3.2, 3.3 and 3.8.
- **The model's maker now sets the cache format** (DeepSeek, Moonshot, Mistral). Cards 2.2, 2.4 and 2.5 share this theme; 2.17 and Part 3 should too.
- **Cloudflare opened its engine, Infire, and will not use it for new models** (December 2026). Useful for 3.0 and Part 4.
- **DeepSeek opened its serving software, DeepInfer** (October 2026). Affects 3.0 and possibly 3.16.
- **InferenceX has a public interface** that returns results with settings and dates. It is the best source for matched pairs; `lab.gain_at` in `labs/prefill-decode-split` reads two curves at equal speed.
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

1. **InferenceX carries much of the independent evidence** on cards 2.4 to 2.8. Most of its comparisons are single runs, and some pairs differ in more than one setting.
2. **Quality evidence is thin.** Most tests of cheaper formats and new attention designs come from their makers. Nobody has published a controlled test on long agent sessions.
3. **The split model on card 2.8** matches unsplit runs because it was fitted to them. On split runs it has the right shape and underestimates both the gain and the loss.
4. **One headline number on card 2.1** (6.75 times) is marked `[VERIFY]`: GitHub refused the direct check.
5. **One machine carries much of Parts 0 and 1.** The time and cost examples rest on InferenceX runs of MiniMax-M2.5 on H200 and B200. They are independent and public, and still one model.
6. **The model-design gain on page 2.0** is a company test read from a chart (grade C). No independent test of the same change was found.
7. **OpenRouter is one marketplace.** Its agent share may not hold for the whole market.
8. **The audit is not a proof.** Readers checked the claims most likely to be repeated, not every sentence. Five of the seven repositories were only sampled.
9. Baseten's revenue rests on one unnamed press source, and most of its performance claims are grade D.
10. In the vLLM support table, four techniques have no traced first version.
11. Results previewed on 21 December for AI-written kernels cannot be repeated by outsiders yet.
