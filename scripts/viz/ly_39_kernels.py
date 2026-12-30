"""Chapter 3.9: who wrote the attention kernel, timeline, ladder of languages, months until the first kernel, growth of FlashInfer."""
from datetime import date

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG, wrap
from timeline import column_timeline


def owners():
    q = {(r["engine"].split()[0], r["chip"]): r for r in EK.calc("default_kernels.csv") if r["step"] in ("attention", "all")}
    N = {("vLLM", "H100"): ("FlashAttention-3", "Colfax, Meta, NVIDIA, Princeton, Together AI", 1), ("SGLang", "H100"): ("FlashAttention-3", "the same", 1), ("TensorRT-LLM", "H100"): ("Own older kernels", "NVIDIA, partly closed", 2),
         ("vLLM", "B200"): ("NVIDIA's programs", "closed, through FlashInfer", 3), ("SGLang", "B200"): ("NVIDIA's programs", "closed, through FlashInfer", 3), ("TensorRT-LLM", "B200"): ("NVIDIA's programs", "closed, through FlashInfer, too", 3),
         ("vLLM", "MI350X"): ("A kernel in vLLM itself", "written by AMD, open", 1), ("SGLang", "MI350X"): ("AITER", "AMD, partly closed", 2), ("TensorRT-LLM", "MI350X"): ("Does not run", "", 0)}
    for k in N:
        assert k in q, k
    s = SVG(960, 344, "Who wrote the attention kernel that runs by default?", "; ".join(f"{e} on {c}: {n}, {w}" for (e, c), (n, w, _) in N.items())); s.heading("On NVIDIA's newer chip all three engines run the same closed programs", "The kernel for attention that each engine picks by itself")
    look = {0: (C.SURFACE, C.WAIT, C.INK3), 1: (C.TINT[C.GOOD], C.GOOD, C.INK), 2: (C.PANEL, C.INK3, C.INK), 3: (C.INK, C.INK, "#ffffff")}
    for i, c in enumerate(("H100", "B200", "MI350X")):
        s.text(170 + i * 256 + 122, 92, {"H100": "NVIDIA H100, 2022", "B200": "NVIDIA B200, 2024", "MI350X": "AMD MI350X, 2025"}[c], 13.5, bold=True, anchor="middle")
    for j, e in enumerate(("vLLM", "SGLang", "TensorRT-LLM")):
        y = 104 + j * 62; s.text(28, y + 32, e, 14, bold=True)
        for i, c in enumerate(("H100", "B200", "MI350X")):
            n, w, k = N[e, c]; f, st, ink = look[k]; x = 170 + i * 256; s.rect(x, y, 246, 54, f, st, 1.4, dash="4 3" if k == 0 else ""); s.text(x + 123, y + (24 if w else 32), n, 13.5, ink, k > 0, "middle")
            if w:
                s.text(x + 123, y + 42, w, 11, ink if k == 3 else C.INK2, anchor="middle")
    s.legend([(C.INK, "closed"), (C.INK3, "partly closed"), (C.GOOD, "open")], 170, 304)
    s.source("Source: selection code of vLLM 0.36.0, SGLang 1.0.1 and TensorRT-LLM 1.3.0; data/calc/default_kernels.csv, December 2026."); s.save("svg/klang-owners.svg")


def timeline():
    P, G, A = C.COMPUTE, C.GOOD, C.COMPUTE
    column_timeline("svg/klang-timeline.svg", "From one language to a dozen, and then to machines that write them", "Blue: a language, a library or a technical step. Green: kernels given to the open engines", "Timeline from CUDA in November 2006 to ten million lines in FlashInfer in November 2026.",
                    [("l39-ms-cuda06", "NVIDIA shows CUDA", P), ("l39-ms-cutlass17", "CUTLASS, building blocks", P), ("h-tritonlang21", "Triton, by OpenAI", P), ("h-flashattention22", "FlashAttention", P), ("l39-ms-pallas23", "Pallas: handwriting for the TPU", P), ("l39-ms-amdvllm24", "AMD writes a kernel for vLLM", G),
                     ("l39-ms-aiter24", "AITER, AMD's library", P), ("f33-ms-flashinfer25", "NVIDIA gives its programs to FlashInfer", G), ("l39-ms-cutedsl25", "CUTLASS in Python", P), ("l39-ms-cutile25", "CUDA Tile, NVIDIA's answer to Triton", P), ("l39-ms-flydsl26", "FlyDSL, by AMD", P), ("l39-ms-cake26", "CAKE, a language for AI agents", A),
                     ("l39-ms-rubin26", "First open kernels for Rubin", G), ("l39-ms-humming26", "Humming, built from parts", P), ("l39-ms-fi10m26", "FlashInfer passes ten million lines", A)],
                    "Source: data/milestones.csv: git history, papers and posts, 2006 to 2026.")


STEPS = [("One line", "PyTorch", "a * b", "Nothing. A library decides", 1), ("A loop", "Helion, Humming", "for each row", "What is computed. A search finds the rest", 2), ("Tiles", "Triton, CUDA Tile, TileLang, Pallas", "blocks of 32 by 64 numbers", "Size and order of the blocks", 3),
         ("Layout and schedule", "CUTLASS, CuTe, FlyDSL", "who fetches what, and when", "Also where every number lies", 4), ("Every thread", "CUDA C++, HIP, Metal", "thread 0 to 1,023", "Everything", 5)]


def ladder():
    s = SVG(960, 372, "Five heights at which one can write a kernel", "; ".join(f"{a}: {b}. You control: {d}." for a, b, _, d, _ in STEPS)); s.heading("The lower you go, the more you control, and the more you must write", "Five heights at which one can write a kernel")
    for i, (a, b, c, d, n) in enumerate(STEPS):
        y = 84 + i * 50; w = 150 + n * 26; s.rect(28, y, w, 42, C.COMPUTE if n > 3 else C.TINT[C.COMPUTE], C.COMPUTE, 1.4); s.text(42, y + 26, a, 13.5, "#ffffff" if n > 3 else C.INK, True)
        s.text(330, y + 26, b, 13); s.text(610, y + 26, d, 13, C.INK2)
    s.text(330, 78, "Languages", 12.5, C.INK2, True); s.text(610, 78, "What you decide yourself", 12.5, C.INK2, True)
    s.source("Source: documentation of the languages, December 2026; our grouping. Length of the blue bar: how much you must write, not to scale."); s.save("svg/klang-ladder.svg")


def lag():
    pick = [("H100", "maker"), ("H100", "outside"), ("H100", "engine"), ("MI300X", "engine: AMD"), ("MI300X", "maker"), ("MI300X", "engine: AITER in SGLang"), ("MI355X", "maker"), ("MI455X", "maker")]
    name = {("H100", "maker"): "H100 (2022): NVIDIA's first public programs", ("H100", "outside"): "H100: FlashAttention-3", ("H100", "engine"): "H100: FlashAttention-3 in vLLM", ("MI300X", "engine: AMD"): "MI300X (2023): AMD's kernel in vLLM", ("MI300X", "maker"): "MI300X: first code of AMD's library AITER", ("MI300X", "engine: AITER in SGLang"): "MI300X: AITER in SGLang", ("MI355X", "maker"): "MI355X (2025): first programs in AITER", ("MI455X", "maker"): "MI455X (2026): first kernels in AITER"}
    q = EK.calc("kernel_lag.csv"); fig, ax = K.figure("Kernels used to come a year or two late. First files now come before the chip", "Months from the chip's first shipment to the first public kernel made for it", h=4.6, left=.42, bottom=.14, top=.8, right=.95); say = []
    for i, k in enumerate(pick[::-1]):
        r = next(r for r in q if r["chip"] == k[0] and r["what"].startswith(k[1])); v = float(r["months_after_shipping"]); ax.barh(i, v, height=.6, color=C.GOOD if v < 0 else C.INK2); ax.text(v + .5 if v > 0 else .5, i, f"{v:.0f} months" if v > 0 else f"{-v:.0f} month{'s' if -v >= 1.5 else ''} before", va="center", fontweight="bold", fontsize=10.5); say.append(f"{name[k]}: {v} months")
    ax.axvline(0, color=C.INK, lw=1.4); ax.set_yticks(range(len(pick)), [name[k] for k in pick[::-1]], fontsize=10.5); ax.set_xlim(-6, 34); ax.set_xticks([0, 12, 24], ["shipment", "1 year", "2 years"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/klang-lag.svg", "Source: git history and package index, our count; data/calc/kernel_lag.csv. A first file is not a finished kernel. The B200 is missing: we found no shipping date.", "Months until the first kernel", "; ".join(say[::-1]))


def growth():
    q = EK.calc("flashinfer_growth.csv"); D = [date.fromisoformat(r["date"]) for r in q]; t = [int(r["lines_total"]) for r in q]; m = [int(r["lines_total"]) - int(r["lines_path_names_cake_or_alphamoe"]) for r in q]
    fig, ax = K.figure("A library grew a hundredfold in a year, and machines wrote most of it", "Lines of source code in the open library FlashInfer", h=4.5, left=.12, bottom=.14, top=.8, right=.8)
    ax.plot(D, t, "o-", color=C.INK, lw=2.4, ms=6); ax.plot(D, m, "o--", color=C.COMPUTE, lw=2, ms=5); ax.set_yscale("log"); ax.set_ylim(1e4, 3e7); ax.set_yticks([1e4, 1e5, 1e6, 1e7], ["10,000", "100,000", "1 million", "10 million"]); ax.yaxis.minorticks_off(); ax.set_xticks([date(2024, 7, 1), date(2025, 1, 1), date(2025, 7, 1), date(2026, 1, 1), date(2026, 7, 1), date(2027, 1, 1)], ["Jul 2024", "Jan 2025", "Jul 2025", "Jan 2026", "Jul 2026", "Jan 2027"])
    ax.text(D[-1], t[-1] * 1.0, f"  {t[-1] / 1e6:.1f} million", va="center", fontweight="bold"); ax.text(D[-1], m[-1] * .9, f"  {m[-1] / 1e6:.1f} million without\n  the two largest\n  AI projects", va="center", color=C.INK2, fontsize=10.5); ax.text(D[0], t[0] * .62, f"{t[0]:,}", ha="left", fontsize=10.5, color=C.INK2)
    K.save(fig, "charts/klang-growth.svg", "Source: FlashInfer at nine tagged versions, July 2024 to December 2026, our count; data/calc/flashinfer_growth.csv. Most of the growth is compiler output, repeated for many shapes.", "Lines in FlashInfer", "; ".join(f"{r['date']}: {int(r['lines_total']):,}" for r in q))


if __name__ == "__main__":
    owners(); timeline(); ladder(); lag(); growth()
