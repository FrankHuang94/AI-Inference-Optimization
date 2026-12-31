"""Pictures for page 6.5: the nine answers on one page."""
import json
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

G, Y, B, N = C.GOOD, C.DRAFT, C.BAD, None; T = {r["technique_id"]: r for r in K.rows("techniques.csv")}

# 1 nine answers and how sure we are
Q = [("1. Time and money", "Writing for a person, reading for an agent. Then empty hours", "high", "the share of paid hours is secret"), ("2. Techniques", "Shared batches, stored text, smaller numbers", "high", "few tests on agents of many hours"), ("3. Combinations", "Never multiply. Most pairs overlap", "medium", "85 of 120 pairs untested in public"),
     ("4. Which layer", "New model: the engine. Over years: the model's design", "medium", "no test changes one layer at a time"), ("5. Companies", "None has a lead that lasts", "medium", "hosts publish no accounts"), ("6. Prices", "Smaller models and price cuts, more than cheaper chips", "medium", "closed models hide their size"),
     ("7. History", "Batches by the token, open plans, then agents", "high", "why people did it is seldom written"), ("8. Frameworks", "Alike inside. Chips, layout and owner decide", "high", "one public benchmark carries most of it"), ("9. AI-written code", "Speed alone stops being a product", "medium", "the strongest claims have no code")]
Z.grid("svg/na-dials.svg", "Nine questions, nine short answers, and how sure we are", "Confidence is ours: high means that a new source would hardly turn the answer round", "Grid of the nine questions of this repo with a short answer, the confidence and the weakest spot. " + " ".join(f"{a}: {b}. Confidence {c}. Weak spot: {d}." for a, b, c, d in Q),
       ["The answer in one line", "How sure", "The weakest spot"], [(a, "", [(b, "", None), (c, "", {"high": G, "medium": Y, "low": B}[c]), (d, "", None)]) for a, b, c, d in Q], "Source: this repo, 31 December 2026. The long answers with links stand below.", first=150, rowh=47)

# 2 what each technique has done, from its worst to its best
L = [(n, i) for n, i in (("More chips for one answer", "2.10"), ("Steps of a picture model", "2.14"), ("Loading stored notes", "2.5"), ("Efficient attention", "2.2"), ("Kernels and compilers", "2.1"), ("Reusing known text", "2.3"), ("AI-written kernels", "2.16"), ("Routing by stored text", "2.11"), ("Guessing ahead", "2.7"), ("Smaller weights", "2.6"), ("Spread experts", "2.9"), ("Smaller notes", "2.4"), ("Forced form", "2.15"), ("A smaller, cut model", "2.13"), ("A small model first", "2.12"), ("Reading split off", "2.8"))]
L.sort(key=lambda t: -float(T[t[1]]["gain_high_x"])); fig, ax = K.figure("Eleven of sixteen techniques have made things worse somewhere", "Lowest and highest gain that we found with its conditions. 1 means no change", h=6.9, left=.27, right=.95, bottom=.09, top=.885); n = len(L); worse = 0
for i, (name, t) in enumerate(L):
    a, b = float(T[t]["gain_low_x"]), float(T[t]["gain_high_x"]); y = n - 1 - i; worse += a < 1; ax.plot([a, b], [y, y], color=C.GRID, lw=6, zorder=1, solid_capstyle="round")
    ax.scatter([a], [y], s=70, color=C.BAD if a < 1 else C.WAIT, zorder=3, edgecolors="white"); ax.scatter([b], [y], s=70, color=C.GOOD, zorder=3, edgecolors="white"); ax.annotate(f"{a:.2g}", (a, y), xytext=(-9, 0), textcoords="offset points", ha="right", va="center", fontsize=10.5); ax.annotate(f"{b:.2g}", (b, y), xytext=(9, 0), textcoords="offset points", ha="left", va="center", fontsize=10.5, fontweight="bold")
assert worse == 11 and n == 16
ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks(range(n), [f"{name}" for name, _ in L][::-1], fontsize=11); ax.set_xscale("log"); ax.set_xlim(.1, 45); ax.set_ylim(-.7, n - .3); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.2, .5, 1, 2, 5, 10, 20])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}×"); ax.grid(axis="y", visible=False)
K.save(fig, "charts/na-gains.svg", "Source: data/techniques.csv, tests of 2024 to 2026 with their conditions, grades A to C. Each row has a measure of its own: speed for one user, work for each chip, time to the first word or cost. Do not compare or multiply the rows.", "Eleven of sixteen techniques have made things worse somewhere", "Ranges on a multiplying scale. " + "; ".join(f"{name} {float(T[t]['gain_low_x']):.2g} to {float(T[t]['gain_high_x']):.2g}" for name, t in L) + ".")

# 3 layers
soft = {r["date"]: float(r["tokens_s_chip_at_150"]) for r in calc("software_gain.csv") if r["chip"] == "B200" and r["engine"] == "vLLM"}; new = soft["2026-12-17"] / soft["2026-09-15"]; S = {r["change"]: float(r["index"]) for r in calc("cost_sensitivity.csv")}; gaps = json.loads((K.ROOT / "data/calc/engine_gaps.json").read_text())["gaps"]
rack = 100 / S["GB300 rack, reading split off"]; E = {r["evidence_id"].replace("fu10-ev-", ""): r for r in calc("ai_code_evidence.csv")}; kern = float(E["nv-sglang"]["value"]) / 962
R = [("Model design", "attention that keeps few notes, long texts", float(T["2.2"]["gain_low_x"]), float(T["2.2"]["gain_high_x"]), C.NETWORK), ("Engine, new model", "vLLM, same chip, three months apart", None, new, C.COMPUTE), ("Engine, older models", "same chip, 7 to 14 months apart, middle of 18", None, gaps["The same engine, 7 to 14 months later"]["middle"], C.COMPUTE), ("Choice of engine", "vLLM or SGLang, one server, typical gap", None, gaps["SGLang or vLLM, one server"]["typical_gap"], C.COMPUTE),
     ("Kernels", "NVIDIA's fast path in SGLang, one user", None, kern, C.INK2), ("Cluster", "routing by stored text", float(T["2.11"]["gain_low_x"]), float(T["2.11"]["gain_high_x"]), C.MEMORY), ("Chip", "GB300 rack against B200, cost of a call", None, rack, C.MONEY)]
fig, ax = K.figure("No layer always wins. It depends on the age of the model and on the text", "One example for each layer: how many times better. 1 means no change", h=5.0, left=.36, right=.95, bottom=.11, top=.85); n = len(R)
for i, (a, b, lo, hi, c) in enumerate(R):
    y = n - 1 - i
    if lo:
        ax.plot([lo, hi], [y, y], color=C.GRID, lw=6, zorder=1, solid_capstyle="round"); ax.scatter([lo], [y], s=90, color=c, zorder=3, edgecolors="white"); ax.annotate(f"{lo:.2g}", (lo, y), xytext=(-10, 0), textcoords="offset points", ha="right", va="center", fontsize=10.5)
    ax.scatter([hi], [y], s=90, color=c, zorder=3, edgecolors="white"); ax.annotate(f"{hi:.2g}", (hi, y), xytext=(10, 0), textcoords="offset points", va="center", fontweight="bold", fontsize=11)
    ax.text(-.015, y + .13, a, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11.3, fontweight="bold"); ax.text(-.015, y - .24, b, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9.8, color=C.INK2)
ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks([]); ax.set_xscale("log"); ax.set_xlim(.35, 13); ax.set_ylim(-.6, n - .3); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.5, 1, 2, 5, 10])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}×"); ax.grid(axis="y", visible=False)
K.save(fig, "charts/na-layers.svg", "Source: InferenceX, DeepSeek, Meta and our calculation, 2025 and 2026; data/techniques.csv, calc/software_gain.csv, engine_gaps.json, cost_sensitivity.csv and ai_code_evidence.csv, grades A to C. The engine's 7.5 includes a wider layout. Do not multiply the rows.", "No layer always wins. It depends on the age of the model and on the text", "Dots on a multiplying scale. " + "; ".join(f"{a} ({b}): {f'{lo:.2g} to ' if lo else ''}{hi:.2g}" for a, b, lo, hi, _ in R) + ".")

# 4 history in six dates
from timeline import when
M = {r["milestone_id"]: r for r in K.rows("milestones.csv")}; H = [("h-orca22", "Orca plans one word at a time", C.COMPUTE), ("vllm-m05", "vLLM keeps notes in small pages, open to all", C.MEMORY), ("h-radixattention23", "SGLang reuses text that it knows", C.MEMORY), ("h-dsinfra25", "DeepSeek opens the plan of a whole service", C.NETWORK), (None, "Agents send 79% of the tokens at one marketplace", C.MONEY), ("vllm-m36", "Kernels written by a model lead a public test, unrepeated so far", C.INK2)]
Z.strip("svg/na-strip.svg", "Four years in six steps", "Each one moved the bottleneck somewhere else", "Six dated events. " + "; ".join(f"{when(M[i]['date']) if i else 'November 2026'}: {t}" for i, t, _ in H) + ".", [((when(M[i]["date"][:7]) if i else "Nov 2026"), t, c) for i, t, c in H],
        "Source: data/milestones.csv, OpenRouter for the share of agents, 2022 to 2026, grades A to C.")
