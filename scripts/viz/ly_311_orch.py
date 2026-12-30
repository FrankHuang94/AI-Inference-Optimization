"""Chapter 3.11: the way of a new copy from alarm to work, timeline, phases of a cold start, fast weights and slow starts, new servers that stay idle."""
import palette as C
import chartkit as K
import engine_kit as EK
from story_kit import two_panels
from svgkit import SVG, wrap
from timeline import column_timeline

W = {r["setup"][:12]: r for r in EK.calc("cold_weights.csv")}
RULES = EK.calc("scaleout_rules.csv")


def steps():
    B = [("1", "Notice", "15 to 300 s", "The meter is read only now and then", C.WAIT), ("2", "Machine", "1 to 1.5 min", "If one is free at all", C.INK), ("3", "Image", "1.5 to 10 min", "9 to 20 GB of programs", C.NETWORK), ("4", "Start", "25 to 65 s", "Python and its workers", C.INK),
         ("5", "Weights", "4 to 185 s", "76 minutes in the worst case", C.MEMORY), ("6", "Memory", "0.4 to 120 s", "Room for the notes is set aside", C.MEMORY), ("7", "Compile", "33 to 785 s", "And record the steps", C.COMPUTE), ("8", "Get work", "at once or never", "The router decides", C.GOOD)]
    s = SVG(960, 408, "Eight steps from the alarm to the first answer", "; ".join(f"{a}. {b}: {t}. {n}" for a, b, t, n, _ in B)); s.heading("Eight steps from the alarm to the first answer", "Times that different sources measured for one step each. They must not be added: no source times all eight for one setup"); w = 208
    for i, (n, a, t, b, c) in enumerate(B):
        x = 28 + (i % 4) * 232; y = 84 + (i // 4) * 134
        s.rect(x, y, w, 104, C.TINT[c], c, 1.6); s.circle(x + 22, y + 24, 12, c if c != C.WAIT else C.INK2); s.text(x + 22, y + 29, n, 13, "#ffffff", True, "middle")
        s.text(x + 44, y + 30, a, 15, bold=True); s.text(x + 14, y + 56, t, 14, bold=True); s.text(x + 14, y + 78, b, 12, C.INK2, maxw=w - 24)
        if i % 4:
            s.line(x - 22, y + 52, x - 3, y + 52, arrow=True)
    s.path("M828,190 C828,206 132,196 132,214", C.INK2, 1.5, arrow=True)
    s.rect(28, 338, 904, 28, C.PANEL); s.text(480, 357, "A snapshot, a frozen copy of a finished engine, replaces steps 4 to 7. Thawing it took 3.6 to 43 seconds", 13, bold=True, anchor="middle")
    s.source("Source: NVIDIA, Microsoft, Anyscale, Feedly and the default settings of KEDA, llm-d and SkyPilot, 2024 to 2026; rows l311-… in data/."); s.save("svg/orch-steps.svg")


def timeline():
    P, G, X, V = C.COMPUTE, C.GOOD, C.BAD, C.NETWORK
    column_timeline("svg/orch-timeline.svg", "From \"read faster\" to \"copy the finished thing\"", "Blue: a new tool or step. Green: taken over by a larger project. Red: dropped, or an attack. Violet: a deal", "Timeline of tools for starting and scaling model servers, 2018 to 2026.",
                    [("l311-ms-knative18", "Knative: zero copies while nobody asks", P), ("l311-ms-keda19", "KEDA: read a number, add copies", P), ("l311-ms-serverlessllm24", "ServerlessLLM, a paper on fast starts", P), ("l311-ms-cudackpt24", "NVIDIA can freeze a chip's memory", P), ("l311-ms-runai24", "A streamer for weights", P),
                     ("l311-ms-sleep25", "vLLM learns to sleep", G), ("l311-ms-modalgpu25", "Modal thaws frozen engines", P), ("l311-ms-litellm-mar26", "LiteLLM poisoned", X), ("l311-ms-dynsnap26", "NVIDIA shows snapshots for Dynamo", P), ("l311-ms-portkey26", "Palo Alto Networks owns Portkey", V),
                     ("f35-ms-wva-dead26", "llm-d gives up its own autoscaler", X), ("l311-ms-agentrouter26", "Envoy AI Gateway becomes Agent Router", G), ("l311-ms-vllmsnap26", "vLLM has its own snapshots", G), ("l311-ms-litellm-oct26", "LiteLLM poisoned again", X), ("l311-ms-nvsnap26", "NVIDIA Snapshot, with 22 tests", P)],
                    "Source: data/milestones.csv: release notes, git history and company posts, 2018 to 2026.")


def cold():
    q = [r for r in EK.calc("cold_phases.csv") if r["engine"] == "vLLM"][::-1]; P = [("start_s", "start of Python", C.WAIT), ("load_s", "weights", C.MEMORY), ("init_s", "memory", C.INK3), ("compile_s", "compile and record", C.COMPUTE)]
    fig, ax = K.figure("Compiling takes longer than reading the weights", "Seconds until vLLM is ready, on fast storage. Below each bar, the same engine thawed from a snapshot", h=5.3, left=.23, bottom=.13, top=.8, right=.93)
    for i, r in enumerate(q):
        x = 0
        for k, _, c in P:
            v = float(r[k]); ax.barh(i + .14, v, left=x, height=.38, color=c, edgecolor="white", lw=.8); x += v
        t = float(r["restore_s"]); ax.barh(i - .2, t, height=.2, color=C.GOOD); ax.text(x + 10, i + .14, f"{float(r['cold_s']):.0f} s", va="center", fontweight="bold", fontsize=10.5); ax.text(t + 10, i - .21, f"{t:.0f} s thawed", va="center", fontsize=9.5, color=C.INK2)
    ax.set_yticks(range(len(q)), [f"{r['model'].replace('-NVFP4', ', 4 bits')}\n{r['gpus']} chip{'s' if r['gpus'] != '1' else ''}, {float(r['weights_gb']):.0f} GB" for r in q], fontsize=10); ax.set_xlim(0, 1230); ax.set_xticks([0, 300, 600, 900, 1200], ["0", "5 min", "10 min", "15 min", "20 min"]); ax.grid(axis="y", visible=False)
    ax.legend([__import__("matplotlib.patches", fromlist=["Patch"]).Patch(color=c) for _, _, c in P], [n for _, n, _ in P], loc="lower right", bbox_to_anchor=(1.0, .56), frameon=False, fontsize=10.5)
    K.save(fig, "charts/orch-cold.svg", "Source: NVIDIA, 10 November 2026, B200, vLLM 0.31, grade C; data/calc/cold_phases.csv, the 8 vLLM setups among its 22. Without the machine and the container image.", "Phases of a cold start", "; ".join(f"{r['model']} on {r['gpus']}: {r['cold_s']} s, of which weights {r['load_s']} and compiling {r['compile_s']}, thawed {r['restore_s']}" for r in q[::-1]))


def weights():
    r = W["DeepSeek-V4-"]; a, b = float(r["weights_before_s"]), float(r["weights_after_s"]); t = [float(r[k]) for k in ("start_before_s", "start_after_weights_s", "start_after_weights_and_kernels_s")]
    fig, ax = K.figure("Weights six times faster, start 1.15 times sooner", "Seconds until DeepSeek V4 Pro is ready on eight B200", h=3.7, left=.33, bottom=.17, top=.76, right=.95)
    for i, (n, w, x) in enumerate((("Weights from a fast disk", a, t[0]), ("Weights from a neighbor's chip", b, t[1]), ("Compiled kernels from the neighbor, too", b, t[2]))):
        y = 2 - i; ax.barh(y, w, height=.55, color=C.MEMORY); ax.barh(y, x - w, left=w, height=.55, color=C.INK3); ax.text(x + 6, y, f"{x:.0f} s" + (f", {t[0] / x:.2f}× sooner" if i else ""), va="center", fontweight="bold", fontsize=11)
        ax.text(w + (x - w) / 2, y, "everything else" if x > 200 else "", ha="center", va="center", color="white", fontsize=10.5); ax.text(w / 2 if w > 30 else -4, y, f"{w:.0f} s" if w > 30 else "", ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
    ax.set_yticks([2, 1, 0], ["Weights from a fast disk", "Weights from a neighbor's chip", "Compiled kernels as well"]); ax.set_xlim(0, 590); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/orch-weights.svg", "Source: README of NVIDIA ModelExpress 0.9.0, December 2026, vLLM 0.23.0, company test, grade D; data/calc/cold_weights.csv. Green: weights.", "What faster weights bring", f"Start {t[0]:.0f} s with weights from disk in {a:.0f} s; {t[1]:.0f} s with weights from a neighbor in {b:.0f} s; {t[2]:.0f} s when compiled kernels come along.")


def idle():
    f = {r["rule"]: r for r in RULES}; a, b = f["follow the cache (default)"], f["ignore the cache, least load"]

    def fleet(share):
        def draw(s, x, y):
            old = 100 - share
            for i in range(8):
                new = i >= 2; v = share / 6 if new else old / 2; bx = x + (i % 4) * 108; by = y + 10 + (i // 4) * 98
                s.rect(bx, by, 98, 84, C.SURFACE, C.WAIT if v == 0 else C.COMPUTE, 1.6, dash="5 4" if v == 0 else ""); h = 80 * v / 50
                if h:
                    s.rect(bx + 2, by + 82 - h, 94, h, C.TINT[C.COMPUTE], r=5)
                s.text(bx + 49, by + 34, "new" if new else "old", 12.5, C.INK2, anchor="middle"); s.text(bx + 49, by + 56, f"{v:.1f}%".replace(".0%", "%"), 14.5, bold=True, anchor="middle")
        return draw
    two_panels("svg/orch-idle.svg", "Six new servers, and the router sends them nothing", "Share of 512 requests that each server got after growing from two copies to eight", f"Left: the default rule follows the cache. The two old servers get 50% each and six new ones nothing; the median first word takes {a['first_word_median_s']} seconds. Right: the router ignores the cache and all eight get 12.5%; the first word takes {b['first_word_median_s']} seconds.",
               ("Rule: go where the notes are", fleet(float(a["new_copies_share_pct"])), f"First word after {float(a['first_word_median_s']):.1f} seconds, in the middle", C.BAD), ("Rule: go where there is least to do", fleet(float(b["new_copies_share_pct"])), f"First word after {float(b['first_word_median_s']):.2f} seconds, in the middle", C.GOOD),
               "Source: llm-d documentation, version 1.1.0, A100, texts with eight shared openings, December 2026, grade D; data/calc/scaleout_rules.csv. Even shares assumed inside each group.", h=400)


if __name__ == "__main__":
    steps(); timeline(); cold(); weights(); idle()
