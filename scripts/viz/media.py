"""Pictures for card 2.14, multimodal and media generation."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
import chartkit as K
import card_charts as CC
from card_trees import tree
from svgkit import SVG
from timeline import column_timeline

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import media_steps as T

W, H = 18, 12


def scene(c, r):
    """A small landscape: sky, sun, hill. Returns red, green, blue from 0 to 255."""
    if (c - 13) ** 2 + (r - 3) ** 2 <= 4:
        return (244, 178, 60)
    top = 7.2 - 2.6 * (1 - ((c - 6) / 7) ** 2) if abs(c - 6) < 7 else 7.6
    if r >= top + 1.2:
        return (52, 140, 82)
    if r >= top:
        return (96, 176, 110)
    return (150 + r * 8, 196 + r * 5, 236)


NOISE = random.Random(3)
NOISE = [[(NOISE.randrange(40, 230),) * 3 for _ in range(W)] for _ in range(H)]


def picture(s, x, y, clean, px=8):
    """clean: 0 is pure noise, 1 the finished picture."""
    s.rect(x - 2, y - 2, W * px + 4, H * px + 4, "#ffffff", C.INK3, 1, 3)
    for r in range(H):
        for c in range(W):
            v = [round(a * clean + b * (1 - clean)) for a, b in zip(scene(c, r), NOISE[r][c])]
            s.raw(f'<path d="M{x + c * px:g},{y + r * px:g}h{px + .3:g}v{px + .3:g}h-{px + .3:g}" fill="#{v[0]:02x}{v[1]:02x}{v[2]:02x}"/>')


def before_after():
    s = SVG(960, 396, "Fifty small steps, and four large ones", "Both rows start from the same noise and end with the same kind of picture. Before: fifty passes of the whole network, each removing a little noise. After: a model trained to take larger steps needs four passes.")
    s.heading("An image model runs its whole network at every step. Train it to take fewer", "Each blue block is one pass of the whole network")
    for y, t, n, marks in ((86, "Before: 50 steps", 50, [0, .35, .7, 1]), (232, "After: 4 steps", 4, [0, .35, .7, 1])):
        s.text(28, y, t, 14.5, bold=True)
        xs = [28, 281, 534, 787]
        for k, (x, m) in enumerate(zip(xs, marks)):
            picture(s, x + 1, y + 14, m)
            if k < 3:
                a = x + W * 8 + 12; b = xs[k + 1] - 10; per = 17 if n == 50 else [1, 1, 2][k]; per = [17, 17, 16][k] if n == 50 else per
                for q in range(per):
                    s.rect(a + q * (b - a) / per if n == 50 else (a + b) / 2 - per * 12 + 2 + q * 24, y + 50, 3.6 if n == 50 else 20, 24, C.COMPUTE, r=1.5 if n == 50 else 4)
                s.text((a + b) / 2, y + 94, f"{per} passes" if per > 1 else "1 pass", 12.5, C.INK2, anchor="middle")
    s.source("Source: schematic, this repo, December 2026. A blurred drawing, not the output of a model. Step counts are typical of image models before and after step distillation.")
    s.save("svg/media-before-after.svg")


def animation():
    s = SVG(960, 330, "The same clock, fifty steps against four", "Two pictures form out of noise at the same time. The left one takes fifty passes and changes slowly. The right one takes four passes and is finished after a fraction of the time.")
    s.heading("Same clock, same network, fewer passes", "Time runs in passes of the network")
    T = [0, 1, 2, 3, 4, 15, 30, 50]

    def draw(i):
        t = T[i]
        for x, name, n in ((120, "50-step model", 50), (590, "4-step model", 4)):
            d = min(t, n); s.text(x, 90, name, 14.5, bold=True); picture(s, x, 102, d / n, 11)
            s.text(x, 256, f"pass {d} of {n}" + ("   ✓ done" if d == n else ""), 13.5, C.INK, True); s.rect(x, 266, 198, 12, C.PANEL, r=4); s.rect(x, 266, max(1, 198 * d / n), 12, C.GOOD if d == n else C.COMPUTE, r=4)
    s.frames(draw, len(T), 1.2)
    s.source("Source: schematic, this repo, December 2026. A blurred drawing, not the output of a model.")
    s.save("anim/media-steps.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/media-timeline.svg", "From a thousand steps to four, and then to video while you watch", "Blue: paper. Green: software or open model. Orange: product. Red: closed or a security hole.",
                    "Timeline of image and video generation from 2020 to December 2026.",
                    [("c214-ms-ddpm", "Sharp pictures in 1,000 steps", P), ("c214-ms-luhman", "First student that needs one step", P), ("c214-ms-progdist", "Google halves the steps, repeatedly", P), ("c214-ms-lcm", "Good pictures in 2 to 4 steps", P), ("c214-ms-deepcache", "DeepCache reuses the last step", P),
                     ("c214-ms-teacache", "TeaCache decides when to skip", P), ("c214-ms-epd", "The encoder gets its own server", P), ("c214-ms-selfforcing", "Video as fast as it plays, one H100", P), ("c214-ms-sgld", "SGLang makes pictures and video", E), ("c214-ms-mlperf-video", "MLPerf adds text to video", E),
                     ("c214-ms-cve-sglang", "Two holes in SGLang's media code", X), ("c214-ms-h3", "MiniMax H3, open video model", E), ("c214-ms-h3max", "fal: 5-second clip in 3 seconds", O), ("c214-ms-sora-off", "OpenAI closes its video service", X), ("c214-ms-trt-visual", "TensorRT-LLM makes video", E)],
                    "Source: data/milestones.csv: papers, tagged code and company notices, 2020 to 2026.")


def family():
    tree("svg/media-family-tree.svg", "Five ways to make a picture sooner", "Each row is one idea. The last box says where it stands in December 2026",
         "Five branches. Better steps: standard. Teach a student: standard for popular models. Reuse a step: common and always off by default. Write video in order: emerging. Split the encoder: for models that read pictures.",
         [("Better steps", [("Oct 2020", "DDIM"), ("June 2022", "DPM-Solver")], "good", "standard, needs no training"),
          ("Teach a student", [("Jan 2021", "First student"), ("Feb 2022", "Halve, repeat"), ("Nov 2023", "SDXL Turbo"), ("Sept 2026", "FastH3")], "good", "standard for popular models"),
          ("Reuse a step", [("Dec 2023", "DeepCache"), ("Nov 2024", "TeaCache"), ("Dec 2026", "ForecastCache")], "wait", "common, off by default everywhere"),
          ("Video in order", [("Dec 2024", "CausVid"), ("June 2025", "Self Forcing")], "new", "new; for live video"),
          ("Split the encoder", [("Dec 2024", "EPD"), ("Nov 2025", "vLLM")], "new", "for models that read pictures")],
         "Source: papers and tagged code in data/milestones.csv and data/framework_features.csv, rows c214.")


def insight():
    b = lambda k: K.bench("c214-bm-pd-" + k); fig, ax = K.figure("A student with 4 steps beats the plain method with 100", "Picture error, lower is better. Small test pictures (CIFAR-10), 2022", h=4.4, left=.08, bottom=.18, right=.95)
    for x, y, c, n, at in (((1, 2, 4, 8), [b("s1"), b("s2"), b("s4"), b("s8")], C.GOOD, "taught by a teacher", (1.15, 9.6)), ((10, 50, 100), [b("d10"), b("d50"), b("d100")], C.WAIT, "plain method", (12, 12.9))):
        ax.plot(x, y, color=c, marker="o", ms=9, mec="white", lw=2.6); ax.text(*at, n, fontweight="bold")
        for p, q in zip(x, y): ax.text(p, q - 1.15 if p > 1 else q - 1.3, f"{q:.2f}", ha="center", fontsize=10.5)
    ax.set_xscale("log"); ax.set_xticks([1, 2, 4, 8, 10, 50, 100], ["1", "2", "4", "8", " 10", "50", "100"]); ax.minorticks_off(); ax.set_ylim(0, 15.5); ax.set_xlim(.85, 125); ax.set_xlabel("Steps for each picture")
    K.save(fig, "charts/media-insight.svg", "Source: Salimans and Ho (arXiv 2202.00512), table 2, February 2022, grade C.", "Picture error against number of steps", "student: 1 step 9.12, 2 steps 4.51, 4 steps 3.00, 8 steps 2.57; plain method: 10 steps 13.36, 50 steps 4.67, 100 steps 4.16")


def worked():
    fig, ax = K.figure("The wait is the number of steps. Then it is everything else", "Seconds for a 5-second clip. MiniMax H3 on four H200", h=4.2, left=.27, bottom=.1, top=.75, right=.95); say = []
    rows = [("50 steps", 50 * T.STEP, T.v("h3-h200-base")), ("24 of 50 steps, rest reused", 24 * T.CACHE_STEP, T.v("h3-h200-cache")), ("Student with 8 steps", None, T.v("h3-h200-fast-dense")), ("Same, with sparse attention", None, T.v("h3-h200-fast-vsa"))]
    for k, (n, st, tot) in enumerate(rows[::-1]):
        st = tot - T.ENDS if st is None else min(st, tot)
        ax.barh(k, st, height=.56, color=C.COMPUTE); ax.barh(k, tot - st, left=st, height=.56, color=C.WAIT); ax.text(tot + 1, k, f"{tot:.1f} s", va="center", fontweight="bold"); say.append(f"{n}: {tot:g} seconds")
    ax.set_yticks(range(4), [r[0] for r in rows[::-1]]); ax.set_xlim(0, 84); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=C.COMPUTE, label="steps"), K.plt.Rectangle((0, 0), 1, 1, color=C.WAIT, label="reading the prompt, decoding, writing the file")], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/media-worked.svg", "Source: SGLang cookbook, December 2026, grade D: engine commit and prompts partly stated. The gray part, 2.7 s, is taken from the first row.", "Seconds for one clip by method", "; ".join(say[::-1]))


def evidence():
    CC.evidence("charts/media-evidence.svg", "Fewer steps win big. Reusing steps mostly needs many of them", "Speed against the same model without the change. Letter is the evidence grade.",
                [("", [("c214-bm-h3-gb300-fast", "8-step student and sparse attention"), ("c214-bm-teacache-maker", "Reuse steps, 30-step model, makers' test"), ("c214-bm-h3-h200-cache", "Reuse steps, 50-step model"), ("c214-bm-wan-module-cache", "Reuse parts, 50 steps, half the motion")]),
                 ("", [("c214-bm-teacache-fewstep", "Reuse steps, 4-step model"), ("c214-bm-zimage-edit", "Reuse steps, 9-step model, editing"), ("c214-bm-zimage-cache", "Reuse steps, 9-step model, new pictures"), ("c214-bm-flux3-batch", "Two pictures at once"), ("c214-bm-svg2-fewstep", "Sparse attention, not trained in, 4 steps")])],
                "Source: data/benchmarks.csv, 2024 to 2026. Models differ; conditions are in the table on the page.", left=.38, log=True)


def retest():
    b = lambda k: K.bench("c214-bm-retest-" + k)
    CC.hbars("charts/media-retest.svg", "At high speed, a clever cache lost to simply doing fewer steps", "Score that predicts which picture people prefer, higher is better. FLUX.1 dev", [("All 50 steps, 25.8 s", b("all"), C.WAIT), ("Step cache, fast setting, 6.1 s", b("cache"), C.BAD), ("22% of the steps, no cache, 6.0 s", b("cut"), C.COMPUTE)],
             "Source: a re-test by authors of a rival method (arXiv 2508.16211), August 2025, grade C: chip not stated.", fmt="{:.2f}", left=.33, h=3.3)


def encoder():
    x = ("4", "9", "27"); y = [K.bench("c214-bm-epd-" + k, "gain_x") for k in x]
    CC.hbars("charts/media-encoder.svg", "A separate program for looking helps small models", "Requests served in time, against one program that does everything. Same chips, picture questions", [(f"Qwen3.5 with {k} billion weights", v, C.GOOD if v >= 1 else C.BAD) for k, v in zip(x, y)],
             "Source: NVIDIA, 9 September 2026, GB200, grade D: engine version not stated.", fmt="{:.2f}×", left=.33, h=3.3)


def case():
    p = {r["price_id"]: r for r in K.rows("media_prices.csv")}; g = lambda k: float(p["c214-pr-" + k]["usd"])
    CC.hbars("charts/media-price.svg", "The same seller, the same family of models, fewer steps", "Price at fal in cents: a million pixels for the pictures, a 5-second clip for the video", [("FLUX.1 dev, many steps", g("fal-fluxdev") * 100, C.WAIT), ("FLUX.1 schnell, 4 steps", g("fal-schnell") * 100, C.GOOD), ("Wan 2.2, full", g("fal-wan22") * 500, C.WAIT), ("Wan 2.2 Turbo, few steps", g("fal-wan22t") * 100, C.GOOD)],
             "Source: fal price pages, 30 December 2026, grade B. Rows c214-pr in data/media_prices.csv.", fmt="{:g}¢", left=.27)


def hosts():
    b = lambda k: K.bench("c214-bm-aa-h3-" + k)
    CC.hbars("charts/media-hosts.svg", "One open model, and waits from 4 seconds to 3 minutes", "Seconds for a 5-second clip. MiniMax H3, by seller", [("Nunchux, Turbo version", b("nunchux-turbo"), C.GOOD), ("MachGen", b("machgen"), C.GOOD), ("MiniMax, the maker", b("minimax"), C.WAIT), ("fal, its H3, listed as shortened", b("fal"), C.BAD)],
             "Source: Artificial Analysis, medians of three days, 30 December 2026, grade B: chips not known. Nunchux and fal are listed as shortened versions. Quality of each is not tested.", fmt="{:.0f} s", left=.31, h=3.6)


def adoption():
    CC.adoption("charts/media-adoption.svg", "Step caches took two years to reach a main engine", "Months after the first step cache, DeepCache, 1 December 2023",
                [("c214-ms-deepcache", "DeepCache"), ("c214-ms-teacache", "TeaCache"), ("c214-ms-sgld", "SGLang"), ("c214-ms-trt-visual", "TensorRT-LLM")], "Source: data/milestones.csv: papers and tagged code, 2023 to 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); insight(); worked(); evidence(); retest(); encoder(); case(); hosts(); adoption()
