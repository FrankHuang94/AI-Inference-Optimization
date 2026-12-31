"""Pictures for page 5.2: prices over time."""
from datetime import date
import sys
from pathlib import Path
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import price_moves as M  # noqa: E402

iso = lambda s: date(*(list(map(int, s.split("-"))) + [7, 1])[:3]) if s.count("-") == 2 else date(int(s[:4]), int(s[5:7]) if len(s) > 4 else 7, 1)

# 1 five prices from one start
X = calc("price_index.csv"); L = [("best model of the day, chat mix", "Best model, a token", C.INK, (8, 0)), ("rent of an H100, mostly without contract", "Rent of the chip", C.MONEY, (8, 5)), ("best model of the day, one call of an agent", "Best model, a call of an agent", C.NETWORK, (8, -7)), ("same size: dense model of 70 billion weights at DeepInfra", "Same size of model", C.COMPUTE, (8, 4)), ("same ability: MMLU of about 69% at DeepInfra", "Same ability", C.MEMORY, (8, 0))]
fig, ax = K.figure("Five prices from the same start, five directions", "End of 2023 = 100, on a scale that multiplies", h=5.2, left=.08, right=.67, bottom=.11, top=.84)
for key, n, c, off in L:
    v = [(int(r["date"][:4]), float(r["index_first_100"])) for r in X if r["line"] == key]; assert len(v) == 4, key
    ax.plot(*zip(*v), color=c, marker="o", ms=6); ax.annotate(f"{n}: {v[-1][1]:.0f}" if v[-1][1] >= 10 else f"{n}: {v[-1][1]:.1f}", v[-1], xytext=off, textcoords="offset points", va="center", fontweight="bold", fontsize=10.8)
ax.set_yscale("log"); ax.yaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([3, 10, 30, 100, 300])); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}"); ax.set_ylim(2.3, 330); ax.set_xticks([2023, 2024, 2025, 2026], [f"end of {y}" for y in (2023, 2024, 2025, 2026)]); ax.set_xlim(2022.9, 2026.05)
K.save(fig, "charts/price-index.svg", "Source: list prices of OpenAI, Anthropic and DeepInfra; H100 index of SemiAnalysis (E); data/calc/price_index.csv, grades B to E. Best model: geometric mean of the top models of OpenAI and Anthropic. A call reads 94,000 tokens, 91% of them stored. DeepInfra's points for 2024 are from June.", "Five prices from the same start, five directions",
       "Line chart from the end of 2023 to the end of 2026, start 100. " + "; ".join(f"{n}: {[r['index_first_100'] for r in X if r['line'] == key][-1]}" for key, n, *_ in L) + ".")

# 2 one chain of prices
D = [r for r in calc("price_decomposition.csv") if r["chain"].startswith("A") and r["step"] != "0"]; st = [("o3 at its first price", float(D[0]["before"]), "", C.WAIT)] + [(t, float(r["after"]), f"{float(r['times_cheaper']):.2g} times", c) for (t, c), r in zip((("price cut, same model", C.MONEY), ("another model writes a tenth", C.COMPUTE), ("its token costs less", C.COMPUTE), ("price cut, same model", C.MONEY)), D)]
O = M.one_score(); Z.dots("charts/price-chain.svg", f"OpenAI's price for one score fell {O['openai_times']:.0f} times, the market's {O['market_times']:.0f} times", "Cents for one hard question answered as well as by OpenAI's o3, April 2025 to July 2026. A scale that multiplies", [(("" if i == 0 else f"{i}. ") + a, [(100 * v, c, "o", f"{100 * v:.3g} cents" + (f" ({t})" if t else ""))]) for i, (a, v, t, c) in enumerate(st)][:1] + [("Google's model, same score, same day", [(100 * O["market_then"], C.INK, "D", f"{100 * O['market_then']:.3g} cents")])] + [((f"{i}. ") + a, [(100 * v, c, "o", f"{100 * v:.3g} cents ({t})")]) for i, (a, v, t, c) in enumerate(st) if i],
       "Source: list prices of OpenAI and token counts of Epoch AI (81% right on the test GPQA), data/calc/price_decomposition.csv, 2025 and 2026, grade B. Orange: the same model at a lower list price. Diamond: Gemini 2.5 Pro, on sale with the same score when o3 opened.", "Dots on a multiplying scale. " + "; ".join(f"{a} {100 * v:.3g} cents {t}" for a, v, t, _ in st) + ".", left=.36, log=True, ticks=[.03, .1, .3, 1, 3, 10, 30], fmt=lambda v: f"{v:g}¢", xlim=(.022, 75))

# 3 the top line of four labs
F = calc("frontier_prices.csv"); fig, ax = K.figure("The best token is no cheaper than three years ago", "Top model of each lab, dollars for a million tokens, three read to one written. A scale that multiplies", h=5.2, left=.08, right=.82, bottom=.11, top=.84)
for lab, c, dy in (("OpenAI", C.INK, 7), ("Anthropic", C.NETWORK, -8), ("Google", C.COMPUTE, 0), ("DeepSeek", C.MONEY, 0)):
    q = [(iso(r["date_from"]), float(r["mix_3_read_1_written"])) for r in F if r["lab"] == lab]; q.append((date(2026, 12, 31), q[-1][1])); ax.step(*zip(*q), where="post", color=c, lw=2.1); ax.annotate(f"{lab} ${q[-1][1]:g}".replace("$", "\\$") + (",\nin busy hours" if lab == "DeepSeek" else ""), q[-1], xytext=(7, dy), textcoords="offset points", va="center", fontweight="bold", fontsize=10.8)
ax.set_yscale("log"); ax.yaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.3, 1, 3, 10, 30, 100])); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.yaxis.set_major_formatter(lambda v, _: f"\\${v:g}"); ax.set_xlim(date(2021, 10, 1), date(2027, 1, 10)); ax.set_ylim(.12, 160)
K.save(fig, "charts/price-top.svg", "Source: price lists, posts and archived pages of the four labs, November 2021 to December 2026, data/calc/frontier_prices.csv, grades B to E. The choice of the top model is ours; slow and extra-dear versions are left out.", "The best token is no cheaper than three years ago",
       "Step lines. OpenAI starts at 60 dollars in 2021, falls to 3.4 in August 2025 and stands at 16. Anthropic moves between 6 and 30 and stands at 16. Google rises from 1.25 to 8. DeepSeek from 0.18 to 1.98 in its busy hours, half of that at all others.")

# 4 the best answer
B = [r for r in calc("best_answer.csv") if r["test"] == "GPQA Diamond"]; fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.72, bottom=.17, left=.075, right=.98, wspace=.2); fig.text(.03, 1 - .32 / 4.3, "The best answer got longer faster than its tokens got cheaper", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.3, "One question of the test GPQA to the best model of the day. Scales that multiply", fontsize=10.5, color=C.INK2, va="center")
for ax, k, f, t, c in ((axs[0], "cost", 100, "cents for one question", C.MONEY), (axs[1], "tokens_written", 1, "tokens written for one question", C.COMPUTE)):
    q = [(iso(r["release_date"]), f * float(r[k])) for r in B]; ax.plot(*zip(*q), color=c, marker="o", ms=5, lw=1.4); ax.set_yscale("log"); ax.set_title(t, fontsize=11, loc="left", color=C.INK2); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,g}"); ax.set_xlim(date(2023, 1, 1), date(2026, 8, 1)); ax.set_xticks([date(y, 1, 1) for y in range(2023, 2027)], range(2023, 2027))
    for i in (0, -1):
        ax.annotate(f"{q[i][1]:,.2g}" if f == 100 else f"{q[i][1]:,.0f}", q[i], xytext=(0, 9 if i == 0 or f == 100 else -17), textcoords="offset points", ha="center", fontweight="bold", fontsize=11)
K.save(fig, "charts/price-answer.svg", f"Source: Epoch AI, September 2026, data/calc/best_answer.csv, {len(B)} models that held the record, grade B. The share of right answers rose from 36% to 95%.", "The best answer got longer faster than its tokens got cheaper", f"Two panels from 2023 to 2026. Cost of one question {100 * float(B[0]['cost']):.2g} cents at the start and {100 * float(B[-1]['cost']):.2g} at the end, with peaks near 39. Tokens written {float(B[0]['tokens_written']):,.0f} at the start and {float(B[-1]['tokens_written']):,.0f} at the end.")

# 5 published rates
R = {r["rate_id"]: r for r in calc("price_fall_rates.csv")}; NAMES = {"fmtier4v2": "Research mathematics, hardest, version 2", "frontiermathtiers1to3": "Research mathematics (FrontierMath) *", "mathlevel5": "Mathematics, level 5", "aimeotismock": "School contest mathematics (AIME) *", "gpqadiamond": "Hard science questions (GPQA) *", "mysterygamepuzzles": "Puzzles of a secret game *", "fm2025": "Research mathematics, February 2025", "chesspuzzles": "Chess puzzles *", "simpleqaverified": "Facts from memory (SimpleQA)", "swebenchverified": "Real software bugs (SWE-bench Verified)", "fmtier4": "Research mathematics, hardest, July 2025"}
Q = sorted(((n, float(R["epoch26-" + k]["times_cheaper_per_year"]), C.MONEY if k == "swebenchverified" else C.COMPUTE) for k, n in NAMES.items()), key=lambda x: -x[1])
Z.bars("charts/price-rates.svg", f"From {Q[-1][1]:.0f} to {Q[0][1]:.0f} times cheaper a year: it depends on the test", "How many times cheaper one question got in a year, at the same share of right answers. * the five main tests", Q, "Source: Epoch AI, 22 September 2026, all eleven tests of its Table 1, data/calc/price_fall_rates.csv, grade B. Cost of a whole question with all its tokens. Stored text is not counted.", "Bars: " + "; ".join(f"{a.replace(' *', '')} {v:g} times" for a, v, _ in Q) + ".", fmt="{:g} times", left=.42)

# 6 rises
P = calc("price_rises.csv"); kinds = [("same model, dearer", "Same model, dearer", C.BAD), ("new model dearer than the one it follows", "New model dearer than the last", C.MONEY), ("opening or promotional price ended", "Opening price ended", C.DRAFT), ("customers moved to a dearer model", "Customers moved", C.NETWORK), ("same price for a token, more tokens for the same text", "More tokens for the same text", C.INK2)]
fig, ax = K.figure("2026 brought many price rises, and more cuts", f"{len(P)} rises since 2025: how many times as much written text cost afterwards", h=5.3, left=.07, right=.96, bottom=.11, top=.76)
for k, n, c in kinds:
    q = [(iso(r["date"]), float(r["output_times"])) for r in P if r["kind"] == k]; ax.scatter(*zip(*q), s=80, color=c, edgecolors="white", label=f"{n} ({len(q)})", zorder=3)
for who, key, off in (("DeepSeek V4-Flash", "s10-rise-16", (8, 0)), ("xAI", "s10-rise-12", (-8, 0)), ("Gemini 2.5 Flash", "s10-rise-02", (8, 0)), ("DeepInfra, Llama 3.3", "s10-rise-04", (8, 0)), ("Claude Fable 5", "s10-rise-29", (3, 12)), ("Kimi K3, Mistral Medium 3.5", "s10-rise-35", (8, 7))):
    r = next(x for x in P if x["rise_id"] == key); ax.annotate(who, (iso(r["date"]), float(r["output_times"])), xytext=off, textcoords="offset points", ha="right" if off[0] < 0 else "left", va="center", fontsize=10)
ax.axhline(1, color=C.INK2, lw=1); ax.set_ylim(.7, 5.5); ax.set_xlim(date(2025, 1, 1), date(2027, 2, 1)); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}×"); fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(.02, .875), ncols=3, fontsize=9.8, handletextpad=.3, columnspacing=1.3)
K.save(fig, "charts/price-rises.svg", "Source: price pages and dated public price files, February 2025 to 1 January 2027, data/calc/price_rises.csv, grades B and D. " + (lambda y: f"For one and the same model we count {y['cuts']} cuts and {y['rises']} rises in 2026")(next(y for y in M.same_model()[0] if y["year"] == "2026")) + ". We looked harder at 2026 than at earlier years.", "2026 brought many price rises, and more cuts", f"Dots by date. " + "; ".join(f"{n}: {sum(r['kind'] == k for r in P)}" for k, n, _ in kinds) + f". {sum(r['date'] >= '2026' for r in P)} of {len(P)} lie in 2026 or on 1 January 2027.")
