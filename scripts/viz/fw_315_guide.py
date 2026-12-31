"""Page 3.15: map of what may be compared, feature matrix, sizes of the gaps, how a winner flips, and the ladder of questions."""
import json
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG, wrap

D = json.loads((K.ROOT / "data/calc/engine_gaps.json").read_text(encoding="utf-8"))


def layers():
    EK.bands("svg/guide-map.svg", "Compare inside one row, never across rows", "Each row does another job. Asking whether Dynamo is faster than vLLM is asking whether a conductor plays louder than a violin",
             "Three rows. Conductors: Dynamo, llm-d, Ray Serve and KServe. Engines: vLLM, SGLang, TensorRT-LLM and llama.cpp. Shared notes: each engine's own store, LMCache and Mooncake Store.",
             [("Conductors", "many servers", C.NETWORK, [("NVIDIA Dynamo", "routes, plans, splits"), ("llm-d", "the same for Kubernetes"), ("Ray Serve, KServe", "start, watch and scale any model")], "requests", "load, notes held"),
              ("Engines", "one server, or one group of chips", C.COMPUTE, [("vLLM", "widest choice of chips and models"), ("SGLang", "very large models, training"), ("TensorRT-LLM", "NVIDIA's chips only"), ("llama.cpp", "one person's computer")], "old notes", "notes that return"),
              ("Shared notes", "memory outside the chip", C.MEMORY, [("The engine's own", "the first thing to try"), ("LMCache", "between engines and disks"), ("Mooncake Store", "one pool for a cluster")])],
             "Source: pages 3.1 to 3.7 of this repo, December 2026. Simplified: some engines can also split and route by themselves.")


LOOK = {"default": ("on", C.INK, "#ffffff"), "model": ("by model", C.INK2, "#ffffff"), "option": ("switch", C.TINT[C.INK], C.INK), "early": ("early", C.SURFACE, C.INK), "engine": ("engine", C.SURFACE, C.INK3), "no": ("no", C.SURFACE, C.INK3)}
SYSTEMS = [("vllm", "vLLM"), ("sglang", "SGLang"), ("tensorrt-llm", "TensorRT-LLM"), ("llama-cpp", "llama.cpp"), ("dynamo", "Dynamo"), ("llm-d", "llm-d")]


def matrix():
    q = EK.calc("engine_matrix.csv"); x0, w, h, y0 = 322, 98, 27, 122
    s = SVG(960, y0 + len(q) * (h + 4) + 86, "What six systems offer", "; ".join(f"{r['short_name']}: " + ", ".join(f"{n} {LOOK[r[k]][0]}" for k, n in SYSTEMS) for r in q))
    s.heading("The engines offer nearly the same. They differ in what is switched on", "Fifteen techniques at the versions read for pages 3.1 to 3.7")
    s.text(x0 + 2 * w - 4, 88, "engines", 12.5, C.INK2, anchor="middle"); s.text(x0 + 5 * w, 88, "conductors", 12.5, C.INK2, anchor="middle")
    for i, (_, n) in enumerate(SYSTEMS):
        s.text(x0 + i * w + w / 2 - 3, 110, n, 13, bold=True, anchor="middle")
    for j, r in enumerate(q):
        y = y0 + j * (h + 4); s.text(28, y + 18, f"{r['technique_id']}  {r['short_name']}", 13)
        for i, (k, _) in enumerate(SYSTEMS):
            word, fill, ink = LOOK[r[k]]; x = x0 + i * w
            s.rect(x, y, w - 6, h, fill, C.WAIT if fill == C.SURFACE else "none", 1.1, 5, "4 3" if r[k] == "early" else "")
            s.text(x + (w - 6) / 2, y + 18, word, 12, ink, r[k] == "default", "middle")
    y = y0 + len(q) * (h + 4) + 18
    s.text(28, y, "on: works from the start. by model: the model file decides. switch: off until set. early: called experimental, prototype or beta. engine: left to the engine below.", 12, C.INK2, maxw=904)
    s.source("Source: support tables of pages 3.1 to 3.5 and 3.7; data/calc/engine_matrix.csv, December 2026."); s.save("svg/guide-matrix.svg")


def gaps():
    L = [("SGLang or vLLM, one server", "SGLang divided by vLLM,\non one server", C.INK), ("SGLang or vLLM, split", "SGLang divided by vLLM,\nreading split from writing", C.INK), ("TensorRT-LLM or a rival", "TensorRT-LLM divided by\na rival", C.INK), ("The same engine, 7 to 14 months later", "One engine divided by itself,\n7 to 14 months earlier", C.COMPUTE), ("Split with Dynamo or one server, slowest users", "Split divided by one server,\nmany users for each chip", C.NETWORK), ("Split with Dynamo or one server, fastest users", "Split divided by one server,\nhighest speed for each user", C.NETWORK)]
    fig, ax = K.figure("The engine, its version and the layout each move the result by about half", "First system divided by the second, same chip, same speed for each user. One dot for each pair", h=6.0, left=.29, bottom=.14, top=.84, right=.84); say = []
    for i, (n, t, c) in enumerate(L):
        g = D["gaps"][n]; y = len(L) - 1 - i; v = sorted(g["ratios"])
        for k, x in enumerate(v):
            ax.plot(x, y + (.1 if k % 2 else -.1), "o", ms=6.5, color=c, alpha=.45, mec="none")
        ax.plot([g["middle"]] * 2, [y - .27, y + .27], color=C.INK, lw=3); ax.text(g["middle"], y + .31, f"{g['middle']:.2f}×", ha="center", fontweight="bold", fontsize=10.5); ax.text(1.03, y, f"typical gap\n{g['typical_gap']:.2g}×" if g["typical_gap"] != 1.15 else "typical gap\n1.15×", transform=ax.get_yaxis_transform(), va="center", fontsize=10.5, fontweight="bold"); say.append(f"{t.replace(chr(10), ' ')}: middle {g['middle']}, typical gap {g['typical_gap']} times, {g['pairs']} pairs")
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks(range(len(L)), [f"{t}  ({D['gaps'][n]['pairs']})" for n, t, _ in L][::-1], fontsize=10); ax.set_xscale("log"); ax.set_xlim(.14, 3.4); ax.set_ylim(-.5, len(L) - .35)
    ax.set_xticks([.2, .33, .5, 1, 2, 3], ["0.2×", "0.33×", "0.5×", "1×\nlevel", "2×", "3×"]); ax.xaxis.minorticks_off(); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/guide-gaps.svg", "Source: InferenceX, 2025 and 2026; scripts/calc/engine_gaps.py. Black bar: middle. Typical gap: larger divided by smaller, whoever won. The rows use different models and dates, so compare them only roughly.", "Sizes of the gaps", "; ".join(say))


def flips():
    q = D["flips"]; fig, ax = K.figure("The winner changes with the test", "Output of the first engine divided by the second, same chip, same speed for each user", h=5.1, left=.34, bottom=.16, top=.8, right=.97)
    for i, r in enumerate(q):
        y = len(q) - 1 - i; ax.plot([r["ra"], r["rb"]], [y, y], color=C.GRID, lw=7, zorder=1, solid_capstyle="round")
        for x, t in ((r["ra"], r["a"]), (r["rb"], r["b"])):
            ax.plot(x, y, "o", ms=11, color=C.COMPUTE if x > 1 else C.INK3, zorder=3); ax.text(x, y + .2, f"{t}: {x:.2f}×", ha="center" if .3 < x < 1.6 else ("left" if x < 1 else "right"), fontsize=10, fontweight="bold", zorder=4, bbox=dict(fc="white", ec="none", pad=1.2))
        ax.text(-.02, y + .1, r["change"], transform=ax.get_yaxis_transform(), ha="right", fontweight="bold"); a, _, b = r["who"].partition(", ")
        ax.text(-.02, y - .13, a, transform=ax.get_yaxis_transform(), ha="right", fontsize=9.5, color=C.INK2); ax.text(-.02, y - .33, b, transform=ax.get_yaxis_transform(), ha="right", fontsize=9.5, color=C.INK2); ax.text(-.02, y - .53, f"(changed: {r['also']})" if r["also"] else "", transform=ax.get_yaxis_transform(), ha="right", fontsize=9.5, color=C.BAD)
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_xscale("log"); ax.set_xlim(.22, 2.3); ax.set_ylim(-.75, len(q) - .45); ax.set_yticks([]); ax.xaxis.minorticks_off(); ax.set_xticks([.25, .5, 1, 2], ["0.25×", "0.5×", "1× equal", "2×"])
    K.save(fig, "charts/guide-flips.svg", "Source: InferenceX, May to December 2026; data/calc/engine_gaps.json. Middle reading of each pair, except the last row, which shows the two ends of one pair. Dates inside a row differ by up to four months.", "How a winner flips", "; ".join(f"{r['change']}: {r['who']}, {r['a']} {r['ra']:.2f}, {r['b']} {r['rb']:.2f}" for r in q))


STEPS = [("Is it for one person, on one computer?", "llama.cpp, or a program built on it", "Page 3.7"),
         ("Which chips do you have?", "NVIDIA only: every engine is open to you. AMD: vLLM or SGLang. Google or Amazon: a version made for that chip", "Page 3.14"),
         ("Is the model new, or rare?", "The engine that the model's maker names, if it names one, at that version", "Case 3.19.5"),
         ("Does one server carry the load?", "Test vLLM first, then SGLang with the same settings. No conductor", "Pages 3.1 and 3.2"),
         ("Does it need many servers?", "Add a conductor: llm-d if you run Kubernetes, Dynamo for NVIDIA racks. Start with routing alone", "Pages 3.4 and 3.5"),
         ("Do users come back after minutes or hours?", "First the engine's own store, then LMCache or Mooncake", "Page 3.6"),
         ("Is it one fixed model at a large scale?", "Now test TensorRT-LLM, too, and splitting reading from writing", "Page 3.3, card 2.8")]


def ladder():
    h = 66; s = SVG(960, 84 + len(STEPS) * h + 34, "Seven questions in order", "; ".join(f"{a} {b}." for a, b, _ in STEPS)); s.heading("Seven questions, in this order", "Speed comes late in the list, because the first four questions usually leave one or two engines")
    for i, (a, b, c) in enumerate(STEPS):
        y = 80 + i * h
        if i:
            s.line(50, y - 16, 50, y + 5, C.WAIT, 2, arrow=True)
        s.circle(50, y + 26, 16, C.INK); s.text(50, y + 31, str(i + 1), 14, "#ffffff", True, "middle"); n = len(wrap(a, 14, 240, True)); s.text(80, y + 31 - (n - 1) * 9, a, 14, bold=True, maxw=240)
        s.rect(336, y, 430, 52, C.TINT[C.GOOD]); n = len(wrap(b, 13, 406)); s.text(348, y + 31 - (n - 1) * 8.5, b, 13, maxw=406); s.text(782, y + 31, c, 12.5, C.INK2, maxw=150)
    s.source("Source: our reading of pages 3.1 to 3.7, December 2026. Not advice for a particular buyer."); s.save("svg/guide-ladder.svg")


if __name__ == "__main__":
    layers(); matrix(); gaps(); flips(); ladder()
