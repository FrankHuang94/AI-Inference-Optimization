"""Case 3.19.3: Hugging Face guards its engine with a license, gives it back, and ends by running the engines of others."""
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG


def people():
    q = [r for r in EK.calc("tgi_people.csv") if "2023-01" <= r["month"] <= "2025-06"]; x = range(len(q)); fig, ax = K.figure("No clear dent under the license, and no recovery after it", "People from outside Hugging Face who changed TGI in each month", h=4.2, left=.06, bottom=.16, top=.79, right=.97)
    a, b = next(i for i, r in enumerate(q) if r["month"] == "2023-08"), next(i for i, r in enumerate(q) if r["month"] == "2024-04"); ax.axvspan(a - .9, b - .75, color=C.TINT[C.BAD], zorder=0); ax.text((a + b) / 2 - .8, 11.6, "restricted license", ha="center", fontweight="bold", fontsize=11)
    for i, r in zip(x, q):
        v = int(r["outside_people"]); ax.bar(i, v, width=.7, color=C.INK2); ax.text(i, v + .15, str(v), ha="center", fontsize=9.5)
    t = [i for i, r in enumerate(q) if r["month"][5:] in ("01", "07")]; ax.set_xticks(t, [K.MONTH(q[i]["month"]) for i in t]); ax.set_ylim(0, 12.8); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/tgi-people.svg", "Source: TGI git history, our count by address and name; data/calc/tgi_people.csv. The license was in force from 28 July 2023 to 8 April 2024.", "Outside contributors by month", "; ".join(f"{r['month']}: {r['outside_people']}" for r in q))


def dots():
    q = EK.calc("tgi_v3.csv"); fig, ax = K.figure("\"13 times faster\" is one dot of twelve", "Time of vLLM divided by the time of TGI 3, in Hugging Face's own table, December 2024", h=3.5, left=.23, bottom=.2, top=.75, right=.95); say = []
    for i, k in enumerate(("second run", "first run")[::-1]):
        v = sorted(float(r["ratio"]) for r in q if r["run"].startswith(k)); ax.scatter(v, [i + (.09 if j % 2 else -.09) for j in range(len(v))], s=70, color=C.COMPUTE if k == "first run" else C.INK2, alpha=.65, edgecolors="none"); say.append(f"{k}: " + ", ".join(map(str, v)))
    m = st.median(float(r["ratio"]) for r in q); ax.axvline(1, color=C.INK2, lw=1.4); ax.text(13.75, 1.2, "the headline: 13.75×", ha="right", fontsize=11, fontweight="bold"); ax.text(m * 1.03, 1.55, f"middle of all twelve: {m:.2f}×", fontsize=11, fontweight="bold")
    ax.set_xscale("log"); ax.set_xlim(.85, 18); ax.set_ylim(-.5, 1.85); ax.set_yticks([0, 1], ["First run,\nnew prompts", "Second run,\nthe same prompts"]); ax.set_xticks([1, 2, 4, 8, 14], ["1× equal", "2×", "4×", "8×", "14×"]); ax.xaxis.minorticks_off(); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/tgi-dots.svg", "Source: TGI 3.0.0 documentation, 9 December 2024, grade D; version of vLLM not stated; data/calc/tgi_v3.csv. Llama 3.1 with 8 and 70 billion weights on L4 and H100.", "All pairs of the TGI 3 test", "; ".join(say))


def moved():
    N = {r["name"]: int(float(r["value"])) for r in EK.calc("case_counts.csv")}; one = N["hf_engineer_vllm_2025"]; all_ = sum(int(r["hf_commits"]) + int(r["outside_commits"]) for r in EK.calc("tgi_people.csv") if r["month"].startswith("2025"))
    fig, ax = K.figure("In 2025 one employee did more for the rival than all did for TGI", "Changes to the code in 2025", h=2.9, left=.36, bottom=.13, top=.7, right=.93)
    for i, (n, v, c) in enumerate((("TGI, by everybody together", all_, C.INK3), ("vLLM, by one engineer of Hugging Face", one, C.COMPUTE))):
        ax.barh(i, v, height=.56, color=c); ax.text(v + 5, i, str(v), va="center", fontweight="bold", fontsize=13)
    ax.set_yticks([0, 1], ["TGI, by everybody together", "vLLM, by one engineer\nof Hugging Face"]); ax.set_xlim(0, 410); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/tgi-moved.svg", "Source: git histories of TGI and vLLM, December 2026, our count.", "Changes in 2025", f"vLLM, by one engineer of Hugging Face: {one}; TGI, by everybody together: {all_}")


def shelf():
    q = [r["engines"].split(";") for r in EK.calc("hf_catalog_engines.csv") if r["task"] in ("Text Generation", "Image-Text-to-Text", "Any-to-Any")]; assert len(q) == 125; f = lambda k: sum(k in e for e in q)
    N = [("vLLM", f("vllm"), C.COMPUTE), ("llama.cpp", f("llamacpp"), C.INK2), ("SGLang", f("sglang"), C.INK2), ("TGI, its own engine", f("tgi"), C.BAD)]; fig, ax = K.figure("Its paid service runs the engines of others", "125 ready-made text models in the catalog of Hugging Face's Inference Endpoints, by engine", h=3.3, left=.24, bottom=.1, top=.74, right=.93)
    for i, (n, v, c) in enumerate(N[::-1]):
        ax.barh(i, max(v, .6), height=.56, color=c); ax.text(v + 1.5, i, str(v), va="center", fontweight="bold", fontsize=13)
    ax.set_yticks(range(4), [n for n, _, _ in N[::-1]]); ax.set_xlim(0, 110); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/tgi-shelf.svg", "Source: catalog of Inference Endpoints, read on 30 December 2026, our count; data/calc/hf_catalog_engines.csv. One model is offered with two engines, one with a special image.", "Engines in the catalog", "; ".join(f"{n}: {v}" for n, v, _ in N))


def scarce():
    s = SVG(960, 326, "What was guarded and what was scarce", "2023: guarded was the act of hosting a model, because TGI was part of the paid service. 2026: the hosting of others is passed on at cost, and the shelf of models is part of what NVIDIA has agreed to buy."); s.heading("It guarded the engine. The scarce thing was the shelf", "Hugging Face's position in two years")
    for i, (y, a, at, b, bt) in enumerate((("July 2023", "Guarded: the engine", "\"You may not\" sell it as a hosted service", "Open: the shelf", "Anyone may fetch the models"), ("December 2026", "Passed on at cost: hosting by others", "Other companies' servers, \"with no markup\"", "Wanted: the shelf", "NVIDIA has agreed to pay $11.9 billion for the company; not closed"))):
        x = 28 + i * 460; s.text(x, 92, y, 15, bold=True)
        for j, (h, t, c) in enumerate(((a, at, C.BAD if i == 0 else C.WAIT), (b, bt, C.WAIT if i == 0 else C.GOOD))):
            s.rect(x, 106 + j * 88, 444, 76, C.TINT[c], c, 1.6); s.text(x + 16, 136 + j * 88, h, 14.5, bold=True); s.text(x + 16, 160 + j * 88, t, 12.5, C.INK2, maxw=412)
    s.source("Source: TGI license 1.0 (2023), documentation of Inference Providers and filings on the purchase (2026); the reading is ours."); s.save("svg/tgi-scarce.svg")


if __name__ == "__main__":
    people(); dots(); moved(); shelf(); scarce()
