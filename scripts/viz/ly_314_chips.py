"""Chapter 3.14: what a new chip must bring, timeline, age of the plug-ins, holes in the feature list, two chips against NVIDIA's rack."""
import re
import statistics as st

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG
from timeline import column_timeline

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import cloud_chips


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
    s = SVG(960, y0 + len(chips) * (h + 5) + 66, "Six features in eleven rows: NVIDIA and eight other chips", "; ".join(f"{c}: " + ", ".join(f"{t} {LOOK[g[c, f]][0]}" for f, t in F) for c in chips))
    s.heading("\"Runs on\" has holes", f"Six features in the makers' own words. Without NVIDIA: {n['full']} full, {n['part']} partly, {n['no']} no, {n['untested']} untested")
    for i, (_, t) in enumerate(F):
        s.text(x0 + i * w + w / 2 - 3, 92, t, 12.5, bold=True, anchor="middle")
    for j, c in enumerate(chips):
        y = y0 + j * (h + 5); s.text(28, y + 19, c, 13)
        for i, (f, _) in enumerate(F):
            word, fill, ink = LOOK[g[c, f]]; s.rect(x0 + i * w, y, w - 6, h, fill, C.WAIT if fill == C.SURFACE else "none", 1.1, 5, "4 3" if g[c, f] == "untested" else ""); s.text(x0 + i * w + (w - 6) / 2, y + 19, word, 12, ink, g[c, f] == "full", "middle")
    s.source("Source: feature tables and code of vLLM 0.36.0, SGLang-Neuron 0.2.0 and the plug-ins, read on 30 December 2026; data/calc/chip_features.csv. A \"yes\" does not cover every model."); s.save("svg/chips-holes.svg")


def results():
    R = [("TPU v7, GLM-5.2, 18 Dec\nagainst runs of Oct and Nov", cloud_chips.OLD, C.INK3), ("The same TPU runs\nagainst runs of 16 and 19 Dec", cloud_chips.NEW, C.COMPUTE), ("TPU v7, Kimi K3.1 Pro, 4 Dec\nagainst runs of 16 and 21 Dec", cloud_chips.KIMI, C.COMPUTE),
         ("Trainium3, GLM-5.3, 25 Nov\nagainst runs of Oct and Nov", cloud_chips.TRN_OLD, C.INK3), ("Trainium3, GLM-5.3, 4 Dec\nagainst runs of 16 and 19 Dec", cloud_chips.TRN, C.COMPUTE)]
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 5.2), sharey=True); fig.subplots_adjust(top=.78, bottom=.17, left=.25, right=.97, wspace=.06); say = []
    fig.text(.03, 1 - .32 / 5.2, "Against new runs of NVIDIA's rack both cloud chips fall back", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 5.2, "Work divided by that of one GB300, coding sessions. One dot for each speed from 100 to 450 tokens a second for one user", fontsize=10.5, color=C.INK2, va="center")
    for ax, dollar, t in ((axs[0], False, "For each chip"), (axs[1], True, "For each dollar of the site's estimate")):
        for i, (n, c, col) in enumerate(R[::-1]):
            v = [r for _, r in cloud_chips.against_gb300(c, dollar)]; ax.plot(v, [i] * len(v), "o", ms=9, color=col, alpha=.7, mec="white")
            for x, side in ((min(v), "right"), (max(v), "left")):
                ax.text(x * (.88 if side == "right" else 1.14), i, f"{x:.2f}" if x < 1 else f"{x:.1f}", ha=side, va="center", fontsize=10, fontweight="bold")
            say.append(f"{n.replace(chr(10), ' ')}, {t.lower()}: {min(v):.2f} to {max(v):.2f}")
        ax.axvline(1, color=C.INK2, lw=1.5, zorder=0); ax.set_xscale("log"); ax.set_xlim(.085, 16); ax.set_ylim(-.5, 4.5); ax.set_xticks([.25, .5, 1, 2, 4, 8], ["0.25×", "0.5×", "1×", "2×", "4×", "8×"]); ax.xaxis.minorticks_off(); ax.grid(axis="y", visible=False); ax.set_title(t, fontsize=11, loc="left", fontweight="bold")
    axs[0].set_yticks(range(5), [n for n, _, _ in R[::-1]], fontsize=10)
    K.save(fig, "charts/chips-results.svg", "Source: InferenceX's own calculator, read on 30 December 2026, grade B; data/calc/cloud_chips_at_speed.csv. Gray: the rival's runs were three to eight weeks older. The GB300 with the best public engine at each speed. Costs are the site's estimate: $1.21 an hour for a TPU v7, $1.05 for Trainium3, $2.31 for a GB300.", "Cloud chips against GB300", "; ".join(say))


if __name__ == "__main__":
    stack(); timeline(); age(); holes(); results()
