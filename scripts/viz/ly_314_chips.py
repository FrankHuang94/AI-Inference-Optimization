"""Chapter 3.14: what a new chip must bring, timeline, age of the plug-ins, holes in the feature list, two chips against NVIDIA's rack."""
import re
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG
from timeline import column_timeline


def stack():
    EK.bands("svg/chips-stack.svg", "The plug is small. What the maker puts behind it is large", "How vLLM runs on a chip that its own code does not know", "Three rows. vLLM's own part: web server, planner, map of the notes. The plug: a platform class, a worker, an attention back end, a communication class. The maker's part: kernels, compiler, wires. A dummy plug has 85 lines, Huawei's part 688,000.",
             [("vLLM's own", "the same for every chip", C.COMPUTE, [("Web server", "requests in, words out"), ("Planner", "who runs in this step"), ("Map of the notes", "what is already known")], "a plan for one step", "new words"),
              ("The plug", "a complete dummy: 85 lines", C.INK, [("Platform", "names the chip, changes settings"), ("Worker", "starts the chip, runs a step"), ("Attention", "where is your code?"), ("Communication", "chip to chip")], "calls", "numbers"),
              ("The maker's own", "11,000 to 688,000 lines", C.NETWORK, [("Kernels", "the arithmetic, by hand"), ("Compiler or recorder", "for fixed shapes"), ("Models rewritten", "on some chips"), ("Movers", "notes between machines")])],
             "Source: vLLM 0.36.0 (tests/plugins and design guide) and the plug-ins' source code, December 2026; data/calc/plugin_age.csv.")


def timeline():
    P, G, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/chips-timeline.svg", "First into the engine, then out of it, then back as a plug", "Blue: a new part. Green: a chip gets support or a public result. Red: removed from the main code", "Timeline from July 2024 to December 2026.",
                    [("l314-ms-platform24", "vLLM: one class for each chip", P), ("vllm-m14", "vLLM: a plug for outside chips", P), ("l314-ms-openvino-out25", "Intel's OpenVINO leaves the main code", X), ("l314-ms-post25", "First users: Huawei and IBM", G), ("l314-ms-gaudi-out25", "Intel's Gaudi leaves", X), ("l314-ms-neuron-out25", "Amazon's Neuron leaves", X),
                     ("l314-ms-sglplug26", "SGLang gets a plug, too", P), ("l314-ms-tpuix26", "First public results for a TPU", G), ("vllm-m32", "Google changes its path to PyTorch", P), ("l314-ms-sglneuron26", "Trainium as a plug to SGLang", G), ("l314-ms-trn3ix26", "First public results for Trainium3", G)],
                    "Source: data/milestones.csv: git history, release notes and posts, 2024 to 2026.")


def age():
    q = sorted((r for r in EK.calc("plugin_age.csv") if r["minor_versions_behind"]), key=lambda r: int(r["minor_versions_behind"])); m = st.median(int(r["minor_versions_behind"]) for r in q)
    fig, ax = K.figure("The engine inside is months old", "Versions of vLLM behind the newest one, for 17 plug-ins. A new version comes about every two weeks", h=6.0, left=.3, bottom=.09, top=.85, right=.95)
    for i, r in enumerate(q[::-1]):
        v = int(r["minor_versions_behind"]); ax.barh(i, max(v, .12), height=.62, color=C.COMPUTE if v <= m else C.INK3); ax.text(max(v, .12) + .3, i, f"{v}" + (f"  ({r['age_of_engine_days']} days old)" if r["age_of_engine_days"] else ""), va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(range(len(q)), [f"{r['chip'].replace(' (PyTorch)', ', PyTorch').replace(' (JAX)', ', JAX').replace('many (FlagOS)', 'FlagOS, for 13 makers')}" for r in q[::-1]], fontsize=10); ax.set_xlim(0, 31); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/chips-age.svg", f"Source: tags and package index, 30 December 2026; data/calc/plugin_age.csv. Newest stable version of each plug-in; blue: up to the middle, which is {m:g}.", "Age of the plug-ins", "; ".join(f"{r['chip']}: {r['minor_versions_behind']} versions" for r in q))


F = [("prefix", "Prefix reuse"), ("guess", "Guessing ahead"), ("split", "Split"), ("experts", "Expert models"), ("4bit", "4-bit weights"), ("structured", "Fixed formats")]
LOOK = {"full": ("yes", C.INK, "#ffffff"), "part": ("partly", C.TINT[C.INK], C.INK), "untested": ("untested", C.SURFACE, C.INK2), "no": ("no", C.SURFACE, C.INK3)}


def holes():
    q = EK.calc("chip_features.csv"); chips = list(dict.fromkeys(r["chip"] for r in q)); g = {(r["chip"], r["feature"]): r["state"] for r in q}; x0, w, h, y0 = 260, 112, 28, 104
    n = {k: sum(g[c, f] == k for c in chips[1:] for f, _ in F) for k in LOOK}
    s = SVG(960, y0 + len(chips) * (h + 5) + 66, "Six features on eleven kinds of chip", "; ".join(f"{c}: " + ", ".join(f"{t} {LOOK[g[c, f]][0]}" for f, t in F) for c in chips))
    s.heading("\"Runs on\" has holes", f"Six features in the makers' own words. Without NVIDIA: {n['full']} full, {n['part']} partly, {n['no']} no, {n['untested']} untested")
    for i, (_, t) in enumerate(F):
        s.text(x0 + i * w + w / 2 - 3, 92, t, 12.5, bold=True, anchor="middle")
    for j, c in enumerate(chips):
        y = y0 + j * (h + 5); s.text(28, y + 19, c, 13)
        for i, (f, _) in enumerate(F):
            word, fill, ink = LOOK[g[c, f]]; s.rect(x0 + i * w, y, w - 6, h, fill, C.WAIT if fill == C.SURFACE else "none", 1.1, 5, "4 3" if g[c, f] == "untested" else ""); s.text(x0 + i * w + (w - 6) / 2, y + 19, word, 12, ink, g[c, f] == "full", "middle")
    s.source("Source: feature tables and code of vLLM 0.36.0, SGLang-Neuron 0.2.0 and the plug-ins, read on 30 December 2026; data/calc/chip_features.csv. A \"yes\" does not cover every model."); s.save("svg/chips-holes.svg")


def results():
    R = [("Google TPU v7, GLM-5.2", K.rows("benchmarks.csv"), "l314-bm-tpu7-glm52"), ("Amazon Trainium3, GLM-5.3", K.rows("benchmarks.csv"), "l314-bm-trn3-glm53")]; fig, ax = K.figure("Per chip, the TPU keeps up with NVIDIA's rack and Trainium3 does not", "Work of one chip divided by one GB300 at the same speed for each user, coding sessions", h=2.9, left=.28, bottom=.22, top=.72, right=.95); say = []
    for i, (n, rows, k) in enumerate(R[::-1]):
        g = next(r for r in rows if r["benchmark_id"] == k)["gain_x"]; a, b, m = map(float, re.match(r"([\d.]+) to ([\d.]+) against GB300[^(]*\(middle ([\d.]+)\)", g).groups())
        ax.plot([a, b], [i, i], color=C.TINT[C.COMPUTE], lw=14, solid_capstyle="round", zorder=1); ax.plot(m, i, "o", ms=13, color=C.COMPUTE if m > 1 else C.INK3, zorder=3)
        for x, t in ((a, "right"), (b, "left")):
            ax.text(x * (.93 if t == "right" else 1.08), i, f"{x:g}×", ha=t, va="center", fontsize=10.5)
        ax.text(m, i + .27, f"middle {m:g}×", ha="center", fontweight="bold", fontsize=11); say.append(f"{n}: {a} to {b}, middle {m}")
    ax.axvline(1, color=C.INK2, lw=1.5); ax.set_xscale("log"); ax.set_xlim(.12, 3.2); ax.set_ylim(-.6, 1.7); ax.set_xticks([.25, .5, 1, 2], ["0.25×", "0.5×", "1× GB300", "2×"]); ax.xaxis.minorticks_off(); ax.set_yticks([1, 0], [n for n, _, _ in R]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/chips-results.svg", "Source: InferenceX, 4 and 18 December 2026, grade B. The GB300 results for the TPU row are four to eight weeks older. Not a comparison of price.", "Two chips against GB300", "; ".join(say))


if __name__ == "__main__":
    stack(); timeline(); age(); holes(); results()
