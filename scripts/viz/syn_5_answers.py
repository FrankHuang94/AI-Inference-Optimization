"""Pictures for page 6.5: the nine answers on one page."""
import json
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

G, Y, B, N = C.GOOD, C.DRAFT, C.BAD, None; T = {r["technique_id"]: r for r in K.rows("techniques.csv")}

# 1 nine answers and how sure we are
Q = [("1. Time and money", "People mostly wait for writing. An agent's machine reads", "high", "low for empty hours", "the share of paid hours is secret"), ("2. Techniques", "Shared batches, stored text, smaller numbers", "high", "medium for any one figure", "few tests on agents of many hours"), ("3. Combinations", "Never multiply. It depends on the load", "medium", "", "85 of 120 pairs without public evidence"),
     ("4. Which layer", "New model: the engine. Over years: the model's design", "medium", "", "no test changes each layer in turn"), ("5. Companies", "We found no lead that lasts", "medium", "", "hosts publish no accounts"), ("6. Prices", "Smaller models and price cuts, more than cheaper chips", "medium", "low for who will earn", "closed models hide their size"),
     ("7. History", "Batches by the token, open plans, then agents", "high", "medium for motives", "why people did it is seldom written"), ("8. Frameworks", "Alike inside. Chips, defaults and owner differ", "high", "medium for speed and fit", "one public benchmark carries most of it"), ("9. AI-written code", "Speed alone stops being a product", "medium", "", "the largest claim has no code")]
Z.grid("svg/na-dials.svg", "Nine questions, nine short answers, and how sure we are", "Confidence is ours: high means that a new source would hardly turn the answer round", "Grid of the nine questions of this repo with a short answer, the confidence and the weakest spot. " + " ".join(f"{a}: {b}. Confidence {c}{', ' + e if e else ''}. Weak spot: {d}." for a, b, c, e, d in Q),
       ["The answer in one line", "How sure", "The weakest spot"], [(a, "", [(b, "", None), (c, e, {"high": G, "medium": Y, "low": B}[c]), (d, "", None)]) for a, b, c, e, d in Q], "Source: this repo, 31 December 2026. The long answers with links stand below.", first=150, rowh=47)

# 2 what each technique has done, from its worst to its best, with the usual case
U = {r["technique_id"]: r for r in calc("usual_gains.csv")}; f = lambda x: float(x) if x else None
L = sorted(((U[t]["name"], t) for t in U), key=lambda t: -float(T[t[1]]["gain_high_x"])); worse = sum(float(T[t]["gain_low_x"]) < 1 or bool(U[t]["loss_elsewhere"]) for _, t in L); n = len(L); assert worse == 14 and n == 16
TITLE = "Fourteen of sixteen techniques have made things worse somewhere"; fig, ax = K.figure(TITLE, "Lowest and highest gain in one chosen measure each. 1 means no change. The cards have more tests", h=7.6, left=.335, right=.955, bottom=.095, top=.845)
for i, (name, t) in enumerate(L):
    a, b = float(T[t]["gain_low_x"]), float(T[t]["gain_high_x"]); y = n - 1 - i; lo, hi, bad = f(U[t]["usual_low"]), f(U[t]["usual_high"]), f(U[t]["loss_elsewhere"]); ax.plot([a, b], [y, y], color=C.GRID, lw=6, zorder=1, solid_capstyle="round")
    if lo:
        ax.plot([lo, hi], [y, y], color=C.COMPUTE, lw=6, zorder=2, solid_capstyle="round")
    if bad:
        ax.scatter([bad], [y], s=60, facecolors=C.SURFACE, edgecolors=C.BAD, linewidths=1.8, zorder=4); ax.annotate(f"{bad:.2g}", (bad, y), xytext=(9, 0) if bad < .2 else (-9, 0), textcoords="offset points", ha="left" if bad < .2 else "right", va="center", fontsize=10.5)
    ax.scatter([a], [y], s=70, color=C.BAD if a < 1 else C.WAIT, zorder=3, edgecolors="white"); ax.scatter([b], [y], s=70, color=C.GOOD, zorder=3, edgecolors="white")
    if not (bad and a - bad < .2):
        up = bad and a > 1; ax.annotate(f"{a:.2g}", (a, y), xytext=(0, 9) if up else (-9, 0), textcoords="offset points", ha="center" if up else "right", va="center" if not up else "bottom", fontsize=10.5)
    ax.annotate(f"{b:.2g}", (b, y), xytext=(9, 0), textcoords="offset points", ha="left", va="center", fontsize=10.5, fontweight="bold")
ax.axvline(1, color=C.INK2, lw=1.4, zorder=0); ax.set_yticks(range(n), [f"{name}  {t}" for name, t in L][::-1], fontsize=11); ax.set_xscale("log"); ax.set_xlim(.1, 45); ax.set_ylim(-.7, n - .3); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.2, .5, 1, 2, 5, 10, 20])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}×"); ax.grid(axis="y", visible=False)
fig.legend(handles=[K.plt.Line2D([], [], color=C.COMPUTE, lw=6, label="the usual case, in the five rows where we have one"), K.plt.Line2D([], [], marker="o", ls="", ms=8, mfc=C.SURFACE, mec=C.BAD, mew=1.8, label="a loss in another test on the card")], loc="upper left", bbox_to_anchor=(.02, .905), ncols=2, fontsize=10)
K.save(fig, "charts/na-gains.svg", "Source: data/techniques.csv and calc/usual_gains.csv, tests of 2024 to 2026 with their conditions, grades A to C. The number behind each name is its card. Each row has a measure of its own: speed for one user, work for each chip, time to the first word or cost. Do not compare or multiply the rows.", TITLE, "Ranges on a multiplying scale. " + "; ".join(f"{name} {float(T[t]['gain_low_x']):.2g} to {float(T[t]['gain_high_x']):.2g}" + ((f", usually about {float(U[t]['usual_low']):g}" if U[t]["usual_low"] == U[t]["usual_high"] else f", usually {U[t]['usual_low']} to {U[t]['usual_high']}") if U[t]["usual_low"] else "") + (f", {U[t]['loss_elsewhere']} in another test" if U[t]["loss_elsewhere"] else "") for name, t in L) + ".")

# 3 layers
soft = {r["date"]: float(r["tokens_s_chip_at_150"]) for r in calc("software_gain.csv") if r["chip"] == "B200" and r["engine"] == "vLLM"}; new = soft["2026-12-17"] / soft["2026-09-15"]; gaps = json.loads((K.ROOT / "data/calc/engine_gaps.json").read_text())["gaps"]
chip = next(float(r["gain_x"]) for r in K.rows("benchmarks.csv") if r["benchmark_id"] == "h-bm-hw-l33-b200-ix"); E = {r["evidence_id"].replace("fu10-ev-", ""): r for r in calc("ai_code_evidence.csv")}; kern = float(E["nv-sglang"]["value"]) / 962
R = [("Model design", "attention that reads part of the notes", float(T["2.2"]["gain_low_x"]), float(T["2.2"]["gain_high_x"]), C.NETWORK), ("Engine, new model", "vLLM, same chip, three months apart", None, new, C.COMPUTE), ("Engine, older models", "same chip, 7 to 14 months apart, middle of 18", None, gaps["The same engine, 7 to 14 months later"]["middle"], C.COMPUTE), ("Choice of engine", "vLLM or SGLang, one server, typical gap", None, gaps["SGLang or vLLM, one server"]["typical_gap"], C.COMPUTE),
     ("Kernels", "NVIDIA's fast path in SGLang, one user", None, kern, C.INK2), ("Cluster", "routing by stored text", float(T["2.11"]["gain_low_x"]), float(T["2.11"]["gain_high_x"]), C.MEMORY), ("Chip", "B200 against H100, same model and engine", None, chip, C.MONEY)]
fig, ax = K.figure("No layer always wins. It depends on the age of the model and on the text", "One example for each layer: how many times better. 1 means no change", h=5.0, left=.36, right=.95, bottom=.11, top=.85); n = len(R)
for i, (a, b, lo, hi, c) in enumerate(R):
    y = n - 1 - i
    if lo:
        ax.plot([lo, hi], [y, y], color=C.GRID, lw=6, zorder=1, solid_capstyle="round"); ax.scatter([lo], [y], s=90, color=c, zorder=3, edgecolors="white"); ax.annotate(f"{lo:.2g}", (lo, y), xytext=(-10, 0), textcoords="offset points", ha="right", va="center", fontsize=10.5)
    ax.scatter([hi], [y], s=90, color=c, zorder=3, edgecolors="white"); ax.annotate(f"{hi:.2g}", (hi, y), xytext=(10, 0), textcoords="offset points", va="center", fontweight="bold", fontsize=11)
    ax.text(-.015, y + .13, a, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11.3, fontweight="bold"); ax.text(-.015, y - .24, b, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9.8, color=C.INK2)
ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks([]); ax.set_xscale("log"); ax.set_xlim(.35, 13); ax.set_ylim(-.6, n - .3); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.5, 1, 2, 5, 10])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}×"); ax.grid(axis="y", visible=False)
K.save(fig, "charts/na-layers.svg", "Source: InferenceX, DeepSeek, Meta and our calculation, 2025 and 2026; data/techniques.csv, calc/software_gain.csv, engine_gaps.json, benchmarks.csv and ai_code_evidence.csv, grades A to C. The engine's 7.5 includes a wider layout. Do not multiply the rows.", "No layer always wins. It depends on the age of the model and on the text", "Dots on a multiplying scale. " + "; ".join(f"{a} ({b}): {f'{lo:.2g} to ' if lo else ''}{hi:.2g}" for a, b, lo, hi, _ in R) + ".")

# 4 history in six dates
from timeline import when
M = {r["milestone_id"]: r for r in K.rows("milestones.csv")}; H = [("h-orca22", "Orca plans one word at a time", C.COMPUTE), ("vllm-m05", "vLLM keeps notes in small pages, open to all", C.MEMORY), ("h-radixattention23", "SGLang reuses text that it knows", C.MEMORY), ("h-dsinfra25", "DeepSeek opens the plan of a whole service", C.NETWORK), ("h-agentcross26", "Agents send more tokens than people at one marketplace", C.MONEY), ("vllm-m36", "Kernels written by a model lead a public test, unrepeated so far", C.INK2)]
Z.strip("svg/na-strip.svg", "Four years in six dates", "Six that we would keep. The last one still waits for a repeat", "Six dated events. " + "; ".join(f"{when(M[i]['date']) if i else 'November 2026'}: {t}" for i, t, _ in H) + ".", [((when(M[i]["date"][:7]) if i else "Nov 2026"), t, c) for i, t, c in H],
        "Source: data/milestones.csv, OpenRouter for the share of agents, 2022 to 2026, grades B and C.")
