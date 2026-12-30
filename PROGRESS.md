# Progress

**Last session:** 6 (30 December 2026) · **State:** Parts 0, 1 and 2, the audit and the first half of Part 3 are finished; the four samples are approved · **Data refreshed:** 30 December 2026

## Exact next step

**Merge the Session 6 pull request into `main`, then start Session 7:** pages 3.8 to 3.16, 3.18, the framework case studies 3.19.1 to 3.19.6, and a review of Part 3. Read "Ready for Session 7" below first.

## Session log

| Session | Scope | Status |
|---|---|---|
| **1** | Foundation and four sample pages | Done; approved by the owner on 29 December 2026 |
| **2** | Feedback; Parts 0 and 1; audit; 2.0 history | Done |
| **3** | Cards 2.1 to 2.6, and 2.8 | Done; merged on 30 December 2026 |
| **4** | Cards 2.9 to 2.16, and 2.17 | Done; merged on 30 December 2026 |
| **5** | Breakthrough stories; remaining 2.19 cases; review Part 2 | Done; merged on 30 December 2026 |
| **6** | 3.0; 3.2 to 3.7; 3.17 tiny engine | Done |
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
| 2.9 Serving expert models | 2,596 | 2,800 | 12 | 8 |
| 2.10 Parallelism and racks | 2,505 | 2,800 | 13 | 8 |
| 2.11 Scheduling and cache-aware routing | 2,641 | 2,800 | 11 | 8 |
| 2.12 Model routing and cascades | 2,525 | 2,800 | 12 | 8 |
| 2.13 Pruning and distillation | 2,575 | 2,800 | 13 | 8 |
| 2.14 Pictures, video and voice | 2,565 | 2,800 | 12 | 8 |
| 2.15 Structured output and agents | 2,611 | 2,800 | 11 | 8 |
| 2.16 AI-written inference code | 2,551 | 2,800 | 12 | 8 |
| 2.17 How techniques combine | 2,762 | 3,000 | 6 | 6 |
| 2.18.1 Shrinking attention memory | 1,112 | 1,200 | 5 | 5 |
| 2.18.2 Continuous batching | 1,073 | 1,200 | 6 | 5 |
| 2.18.3 FlashAttention | 1,109 | 1,200 | 6 | 5 |
| 2.18.4 PagedAttention and vLLM | 1,074 | 1,200 | 5 | 5 |
| 2.18.5 Speculative decoding | 1,021 | 1,200 | 5 | 5 |
| 2.18.6 Low-precision inference | 996 | 1,200 | 6 | 5 |
| 2.18.7 RadixAttention and cached prices | 1,043 | 1,200 | 5 | 5 |
| 2.18.8 Splitting prefill from decode | 1,035 | 1,200 | 5 | 5 |
| 2.18.9 The cache as the center | 1,115 | 1,200 | 5 | 5 |
| 2.18.10 Giant expert models on a rack | 1,094 | 1,200 | 6 | 5 |
| 2.18.11 Reasoning models and agents | 1,128 | 1,200 | 6 | 5 |
| 2.18.12 AI-written inference code | 1,140 | 1,200 | 6 | 5 |
| 2.19.1 Character.AI | 1,387 | 1,500 | 5 | 5 |
| 2.19.2 DeepSeek case study | 1,431 | 1,500 | 8 | 5 |
| 2.19.3 Moonshot and Mooncake | 1,570 | 1,500 | 6 | 5 |
| 2.19.4 Cursor and Fireworks | 1,354 | 1,500 | 5 | 5 |
| 2.19.5 Prompt caching prices | 1,392 | 1,500 | 5 | 5 |
| 2.19.6 Coding-agent traffic | 1,434 | 1,500 | 6 | 5 |
| 2.19.7 vLLM and SGLang on a rack | 1,534 | 1,500 | 6 | 5 |
| 2.19.8 Moving to another engine | 1,465 | 1,500 | 5 | 5 |
| 2.19.9 When optimization goes wrong | 1,579 | 1,500 | 6 | 5 |
| 2.19.10 Same model, different answers | 1,439 | 1,500 | 6 | 5 |
| 3.0 History of the engines | 3,773 | 4,000 | 10 | 8 |
| 3.1 vLLM | 2,599 | 3,000 | 14 | 8 |
| 3.2 SGLang | 2,747 | 3,000 | 11 | 8 |
| 3.3 TensorRT-LLM | 2,726 | 3,000 | 10 | 8 |
| 3.4 NVIDIA Dynamo | 2,874 | 3,000 | 10 | 8 |
| 3.5 llm-d and Kubernetes | 2,674 | 3,000 | 10 | 8 |
| 3.6 The cache layer | 2,674 | 3,000 | 9 | 8 |
| 3.7 llama.cpp and the local stack | 2,634 | 3,000 | 11 | 8 |
| 3.17 The tiny engine | 2,292 | 3,000 | 6 | 4 |
| 4.3.1 Baseten | 2,068 | 1,800 | 8 | 5 |

Most pages run a tenth to a fifth below their targets. The build spec calls the word count a ceiling, so they were not padded.

Also done: 9 interactive pages of 14, 24 animations of 24, 8 labs of 8.

## Independent reviews

**Session 6, the new pages.** Three reviewers who had not seen the drafting notes checked the eight pages on 30 December 2026. They reported 73 material errors: 24 on 3.0 and 3.17, 24 on 3.2, 3.3 and 3.6, and 25 on 3.4, 3.5 and 3.7. All were addressed in the same session, with most of the smaller ones. The largest changes:

- **3.17, the engine itself:** it let newcomers in without counting the pages promised to others. "Ten at once" was an artifact; it is eight. The gain of pages also depended on one generous guess, which the page now shows.
- **3.3, the core idea:** most of NVIDIA's closed programs are *not* chosen by timing them. 7,624 of 9,330 are for attention and follow written rules.
- **3.6, evidence:** only the one test with drives that LMCache wins had been shown. In two others vLLM's own offloading wins.
- **3.4, evidence:** three of four tests without a split had been left out, and the reason given for the planner's weak result was not the one in the paper.
- **3.2:** ratios now come from the benchmark's own curves, and all 31 pairs are shown, not eleven.
- **3.5:** a wrong sum in the example with points, IBM's benchmark run described as if nothing real ran there, and what happens when the router stops.
- **3.0:** "the unit of work became smaller in every era" was false for the last two, and vLLM's lead is a lead among engines for data centers.
- **Claude's part** in the main agent tests was not named on three pages.

**A second check of the fixes.** Two fresh reviewers then checked all 73 corrections. 60 were right, four were incomplete and nine had brought a new error. That is a worse rate than in Session 5. They also found 15 new material problems and 27 small ones, most of them inside the corrected sentences. All 15 and nearly all of the small ones were corrected before the merge, each checked at its source first. The largest: page 3.0 had printed five of 18 benchmark series, page 3.6 had left out the test that LMCache loses most clearly, page 3.4 had called a test with two NVIDIA authors independent, and page 3.17 gave a wrong reason for a result. While correcting, we found that a series compared by its first and last day can rest on one bad day; page 3.0 now gives both ways of counting. Nobody has checked this last round.

**Session 5, the new pages.** Three reviewers who had not seen the drafting notes checked the 21 pages on 30 December 2026, seven each. They reported 110 material errors: 29 on stories 1 to 7, 38 on stories 8 to 12 with cases 3 and 8, and 43 on the other cases. All were addressed in the same session. The largest changes:

- **2.19.6:** every call had been priced as one cheaper model, without saying so. At the prices of the models used, the cache saves 6.2 times, not 8.5, and cached text is still the largest part of the bill.
- **2.19.7:** "the answer changes with the speed" compared two ladders with different steps. Counted alike, SGLang's path and the outside test nearly agree (11 and 14 times).
- **2.19.8:** a project plan had been shown as measured traffic.
- **2.19.3:** the "sober" 75% had the same flaw that the page criticized in the 498%.
- **2.19.10:** the famous chart rests on 32 runs for each seller, not one.
- **2.18.11:** two numbers from two different models had been called "the same model".
- **2.18.2 and 2.18.5:** a wrong cause for the rival's weak result, and the better half of a table shown as the whole.
- **2.18.1:** most of the hundredfold shrinking does not come from the two ideas in the story, but from storing notes in fewer layers.

**A second check of the fixes.** A fourth reviewer then checked all 110. Of these, 99 were right, nine were incomplete and two had brought a new error. It also found three problems elsewhere, two of them in the README. All of these were corrected. Nobody has checked this last round.

**Session 5, Part 2 as a whole.** Two more reviewers read the pages from Sessions 2 to 4 again. One checked whether the 62 fixes of Session 4 were right: 53 were, five were partly right, three had brought a new error, and one had not been made. The other read Part 2 as one book and found 28 contradictions and errors between pages. All were corrected in this session.

**Session 4.** Three reviewers who had not seen the drafting notes checked the nine pages on 30 December 2026, three pages each. They reported 62 material errors: 20 on 2.9, 2.10 and 2.17, 19 on 2.11, 2.12 and 2.15, and 23 on 2.13, 2.14 and 2.16. All were fixed in the same session, with most of the smaller ones. The largest changes:

- **2.17, equal chips:** in most of the test setups the 4-bit runs used groups half as wide. The page had compared them as equals. It now says so, and shows the one clean setup apart.
- **2.17, coding agents:** the first version said that faster writing hardly helps an agent (4%). It rested on an unusually short answer. With average lengths and 97% of the text cached, faster writing saves 17%.
- **2.15, the Kimi K2 case:** the page blamed vLLM. Two of the three fixes were in Moonshot's own files, and the rest was the model's own mistake.
- **2.12:** a quote from LangChain was used against its meaning, and "learned routers rarely beat dull rules" had no support. Both are gone.
- **2.11:** a gain of 2.08 times was the best of ten loads. The middle is 1.33.
- **2.13:** teachers are common mostly because they merge skills, not because they shrink models. The count is now published in `data/model_teachers.csv`.
- **2.14:** "reusing steps does not help models with few steps" has an exception of 3.1 times, which is now shown.
- **2.16:** the ranking of coding agents, the meaning of "39.5% broken", and Anthropic's own part in the story were incomplete.

The author and the automatic checks verified the fixes. No second reviewer did.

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
| companies.csv | 63 | 140 | 93% software or services |
| funding.csv | 92 | 200 | Some rows are parts of others; `notes` says "do not sum" |
| revenue.csv | 39 | 40 | |
| deals.csv | 28 | 50 | |
| benchmarks.csv | 1,419 | 200 | Target passed |
| milestones.csv | 843 | 120 | Target passed |
| curves.csv | 1,008 | | Measured speed-against-throughput points, mostly InferenceX. Output is divided by all GPUs, also in split runs |
| workloads.csv | 261 | | Traffic shapes with population and period |
| models.csv | 11 | | Configurations and cache sizes of open models |
| attention_designs.csv, attention_quality.csv | 23, 34 | | New. Attention design of the most used open models; matched quality tests |
| precision_labels.csv | 12 | | New. What providers say about the number format they serve |
| technique_pairs.csv | 35 | | New. Every pair of techniques with public evidence, for page 2.17 |
| media_prices.csv | 24 | | New. Price and wait of picture, video and voice services |
| model_teachers.csv | 20 | | New. What the makers of the most used open models say about teachers and pruning |
| hardware_generations.csv | 22 | 20 | One chip for each row, dense figures |
| frameworks.csv | 58 | 40 | One pinned commit for each |
| framework_features.csv | 425 | 250 | Target passed. All sixteen techniques for the four main engines, and others where relevant |
| prices.csv | 154 | 200 | |
| techniques.csv, case_studies.csv | 16, 12 | 16, 38 | Added as pages are written |
| seller_quality.csv | 111 | | New. Epoch AI's test of one model at many sellers, counted again from the raw logs |
| native_formats.csv | 20 | | New. Number format in which the most used open models are published |
| citations.csv | 8 | | New. How often the 2018 paper on guessing ahead was cited, by year |
| audit_pages.csv, audit_findings.csv | 147, 445 | | Source of the audit page |

## Ready for Session 7

- **3.8 and 3.9, compilers and kernels:** card 2.1, page 3.3 (why NVIDIA's compiler lost) and the breakable graphs on page 3.2 hold most of the facts. `f33-…` rows show which kernels are closed.
- **3.11, orchestration:** pages 3.4 and 3.5 cover Dynamo and llm-d. The neighbors (KServe, AIBrix, Production Stack, Ray Serve, Grove, LeaderWorkerSet) have one line each on 3.5 and rows in `data/frameworks.csv`.
- **3.15, comparison:** the support tables of 3.1 to 3.7 use the same rows as `data/framework_features.csv`. `data/calc/engine_ideas.csv` has first and default dates for five engines. Pairs on equal chips are in `sglang_vllm_pairs.csv`, `trt_ratios.csv`, `dynamo_vs_plain.csv` and `llmd_vs_dynamo.csv`.
- **3.19.1 to 3.19.4:** the histories stand on 3.0 to 3.4. Do not retell them; take one decision apart in each. Good ones: vLLM's second engine, SGLang's language, TGI's license, NVIDIA's compiler and NIM.
- **`scripts/viz/engine_kit.py`** draws architecture bands, family pictures and step animations.
- **Check first:** LMCache 0.6.0 (the vLLM and SGLang name marks, `[VERIFY]` on 3.6), the next llm-d release (limit of 5 seconds), and whether GPT-Ada's kernels can be repeated.

## Findings that affect later sessions

- **NVIDIA signed to buy Hugging Face** (2 September 2026; not closed). Affects 3.0, 3.19.3 and 4.8.
- **Groq:** a non-exclusive license plus hiring, $17B in NVIDIA's filing. Not an acquisition. Affects 4.4 and 4.8.
- **Qualcomm closed its purchase of Modular** (July 2026; $3.9B announced, $3.1B at closing). Modular is no longer independent, so deep dive 4.3.10 needs a new angle.
- **Nscale dropped its purchase of Anyscale** (December 2026). Many sites still call it done.
- **AMD completed its purchase of Taalas** (November 2026, press).
- **Character.AI filed for bankruptcy** (October 2026). Its 2024 engineering post has moved to a new address on the same site, which is being sold. Case 2.19.1 links it. The link may die.
- **SGLang 1.0** came out on 30 November 2026. **Dynamo 1.8.0** is the newest and bundles SGLang 1.0.0, TensorRT-LLM 1.4.0rc5 and vLLM 0.35.0. **TGI** is archived.
- **vLLM moves every two weeks.** Page 3.1 is pinned to v0.36.0; the next release may switch on a new Rust front end.
- **InferenceX publishes pages that compare speculation on and off, and engine against engine.** Best independent source found so far for Parts 2 and 3.

- **OpenAI's GPT-Ada kernels** lead the best public software by 2 to 6 times on one site, by speed for each user. Nobody outside can repeat it yet. Check again before Part 3.
- **Makers of open models now shape how others serve them.** Moonshot tests the sellers of its Kimi models, and DeepSeek opened its serving software. Affects 3.0 and Part 4.
- **Few sellers publish both halves of a stack.** Of 120 pairs of techniques, nine have complete public numbers. Company pages should not repeat stacked totals without this warning.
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

- Registering a picture and marking it as viewed are two separate steps since Session 6. A helper script had done both at once.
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

1. **InferenceX carries much of the independent evidence** on cards 2.4 to 2.10 and on page 2.17. Most of its comparisons are single runs, and some pairs differ in more than one setting.
2. **Many motives are our reading.** The stories say "our reading" where no source gives a reason. First-person accounts exist for few of the twelve ideas.
3. **Case 2.19.8 rests on sellers.** Four of its five sources are hosted by suppliers. Case 2.19.9 rests on Anthropic's own account.
4. **The dollar figures of cases 2.19.5 and 2.19.6 are models** with list prices. What a cached token costs the seller is an estimate, grade E.
5. **Quality evidence is thin.** Most tests of cheaper formats and new attention designs come from their makers. Nobody has published a controlled test on long agent sessions.
6. **Page 2.17 is a map with many blanks.** Its marks are our reading, 12 of 35 pairs rest on grade D, and only one of five setups for 4-bit weights with speculation had equal chips. The machine-time figures are a model.
7. **Cards 2.11, 2.14 and 2.16 lean on the makers of the tools.** Nobody has published a neutral comparison of routers, picture quality is judged by scores or votes, and the largest claim for AI-written kernels cannot be repeated.
8. **The split model on card 2.8** matches unsplit runs because it was fitted to them. On split runs it has the right shape and underestimates both the gain and the loss.
9. **One headline number on card 2.1** (6.75 times) is marked `[VERIFY]`: GitHub refused the direct check.
10. **One machine carries much of Parts 0 and 1.** The time and cost examples rest on InferenceX runs of MiniMax-M2.5 on H200 and B200. They are independent and public, and still one model.
11. **The model-design gain on page 2.0** is a company test read from a chart (grade C). No independent test of the same change was found.
12. **OpenRouter is one marketplace.** Its agent share may not hold for the whole market.
13. **The audit is not a proof.** Readers checked the claims most likely to be repeated, not every sentence. Five of the seven repositories were only sampled.
14. Baseten's revenue rests on one unnamed press source, and most of its performance claims are grade D.
15. **Part 3 leans on source code and on one benchmark.** Independent tests of LMCache's new server, of llm-d against Dynamo with repeated prompts and equal engine builds, or of Dynamo on AMD chips do not exist as far as we found.
16. In the vLLM support table, four techniques have no traced first version.
17. Results previewed on 21 December for AI-written kernels cannot be repeated by outsiders yet.
