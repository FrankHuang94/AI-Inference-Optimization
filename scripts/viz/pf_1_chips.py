"""Pictures for short profiles 4.4.1: eight chip makers judged by their software. Data: data/calc/profile_facts.csv (rows of groq, cerebras, sambanova, etched, amd, tenstorrent, d_matrix, huawei)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
F = lambda c, k: [(r["label"], float(r["value"])) for r in Z.facts(c, k)]


def table():
    y = lambda a, b="": (a, b, G); n = lambda a, b="": (a, b, B); m = lambda a, b="": (a, b, C.WAIT); w = lambda a, b="": (a, b, None)
    rows = [("Groq", "", [n("Groq alone"), n("none found"), y("yes")]), ("Cerebras", "", [n("Cerebras alone"), m("for reading only", "on GPUs of others"), y("yes")]), ("SambaNova", "", [n("SambaNova alone"), m("private plug-in", "vllm-rdu"), y("yes")]), ("Etched", "", [n("Etched alone"), n("none found"), n("none")]),
            ("AMD", "", [y("the engine projects", "with AMD"), y("in the main code", "of both"), y("yes, many")]), ("Tenstorrent", "", [y("anybody", "the code is open"), m("own open plug-ins", "for both"), m("one press test")]), ("d-Matrix", "", [n("d-Matrix", "and one partner"), n("none found"), n("none")]), ("Huawei", "", [y("the engine projects", "with Huawei"), y("plug-in for vLLM", "main code of SGLang"), m("only by a rival", "and by DeepSeek")])]
    Z.grid("svg/chips-table.svg", "Who does the work when a new model comes out", "Eight chip makers, state of 31 December 2026", "; ".join(f"{a}: {'; '.join((q[0] + ' ' + q[1]).strip() for q in p)}" for a, _, p in rows), ("Who fits a new model", "In vLLM or SGLang", "Outside speed test"), rows, "Source: code of vLLM and SGLang, December 2026; model lists and documentation of the firms; data/calc/outside_tests.csv.", legend=[(G, "open to outsiders"), (C.WAIT, "partly"), (B, "closed or missing")], first=120)


def shelf(cid, rel, title, labels, source, colors):
    q = F(cid, "shelf"); items = [(n, v, c, f"{v:.0f}") for n, (_, v), c in zip(labels, q, colors)]
    Z.bars(rel, title, "Number of models, 31 December 2026", items, source, "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.42)


def sambanova():
    q = F("sambanova", "stack"); parts = q[:3]; H = 2.6; fig, ax = K.figure("Thirty-four models on the old chip, one on the new", "Models that SambaNova's own software serves, version 3.0.3 of 21 December 2026", h=H, left=.16, right=.96, top=.66, bottom=.2); x = 0
    for (lab, v), c, t in zip(parts, (G, N, C.WAIT), ("stable", "preview", "end in March 2027")):
        ax.barh(1, v, left=x, height=.56, color=c, edgecolor="white", linewidth=2); ax.text(x + v / 2, 1, f"{v:.0f} {t}", ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontsize=10.5, fontweight="bold"); x += v
    new = q[4][1]; ax.barh(0, new, height=.56, color=N); ax.text(new + .4, 0, f"{new:.0f}, a preview", va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks([1, 0], ["old chip SN40L", "new chip SN50"]); ax.set_xlim(0, 35); ax.set_ylim(-.5, 1.5); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/chips-sambanova.svg", "Source: SambaNova, list of supported models and bundles, read on 31 December 2026, our count, grade B.", "SambaNova: models on the old and the new chip", "; ".join(f"{a}: {b:.0f}" for a, b in q))


def etched():
    names = ["Kimi K3, reading", "Kimi K3, one kernel for writing", "DeepSeek-V3.1, writing for 1 user", "the same, 16 users", "the same, 256 users"]; items = [(n, v, N, f"+{v:.0f}%") for n, (_, v) in zip(names, F("etched", "ai_gains"))]
    Z.bars("charts/chips-etched.svg", "What AI still found in code that engineers had tuned", "Gain from kernels that OpenAI's models wrote for the chip of Etched", items, "Source: OpenAI and Etched, 18 December 2026, own test, grade D. No speed in tokens a second is given.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.36)


def amd():
    q = F("amd", "agent_changes"); names = ["accepted: faster", "accepted: works at all", "accepted: other", "closed, not accepted", "still open"]; cols = [G, N, C.INK2, B, C.WAIT]; order = [0, 1, 2, 4, 3]; total = sum(v for _, v in q)
    items = [(names[i], q[i][1], cols[i], f"{q[i][1]:.0f}") for i in order]
    Z.bars("charts/chips-amd.svg", f"What became of {total:.0f} changes that AMD's agents wrote for vLLM and SGLang", "Number of changes until 2 December 2026", items, "Source: AMD, Hyperloom list of upstream results, and the histories of vLLM and SGLang, our count, grade A.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.3)


def tenstorrent():
    q = F("tenstorrent", "own_marks"); mean = ["no promise", "at least a tenth of the possible speed", "at least half of it", "the full target"]; items = [(a, v, c, f"{v:.0f}") for (a, v), c in zip(q, (C.WAIT, N, N, G))]
    fig, ax = K.figure("It grades itself: most language models stand on the second of four steps", "Pairs of language model and machine in its release list, by its own mark", h=3.6, left=.05, right=.97, top=.74, bottom=.25); top = max(v for _, v in q)
    for i, ((a, v, c, t), s) in enumerate(zip(items, mean)):
        ax.bar(i, v, width=.6, color=c); ax.text(i, v + top * .03, t, ha="center", fontweight="bold", fontsize=11.5)
    ax.set_xticks(range(4), [f"{a}\n{s}" for (a, *_), s in zip(items, mean)], fontsize=10); ax.set_yticks([]); ax.set_ylim(0, top * 1.2); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/chips-tenstorrent.svg", "Source: Tenstorrent, tt-inference-server 0.29.0, 30 December 2026, 116 pairs, our count, grade A.", "Tenstorrent's own marks for its language models", "; ".join(f"{a}: {t}" for a, _, _, t in items))


def dmatrix():
    q = F("d_matrix", "chips_for_speed"); items = [(a, v, X if "d-Matrix" in a else N, f"{v:.0f}") for a, v in q]
    Z.bars("charts/chips-dmatrix.svg", "What one fast answer takes", "Tokens a second for one user, model gpt-oss-120b", items, "Source: d-Matrix, 17 December 2026, own test, grade D; the other three from InferenceX, grade B. A d-Matrix card holds two chips. The last bar is for each of four users at once.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.33)


def huawei():
    q = F("huawei", "changes_2026"); items = [(a, v, X if "vLLM" in a or "SGLang" in a else N, f"{v:,.0f}") for a, v in q]
    Z.bars("charts/chips-huawei.svg", "The plug-in for vLLM gets more work than Huawei's own engine", "Changes in 2026. Violet: for the open engines of others. Blue: Huawei's own", items, "Source: main branches on GitHub, 1 January to 31 December 2026, our count, grade A. MindIE's home is another site, so its count may be too low.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.36)


if __name__ == "__main__":
    table()
    shelf("groq", "charts/chips-groq.svg", "Groq's shelf: ten models for all, and four of them write text", ["for everybody, with a price", "by contract only", "shut since the license of December 2025"], "Source: Groq, lists of models and deprecations, 31 December 2026, our count, grade B. Four of the ten write text; the others do speech or safety checks.", (G, N, C.WAIT))
    shelf("cerebras", "charts/chips-cerebras.svg", "Cerebras: three models for everybody, 55 by contract", ["for everybody, with a price", "by contract (sets of weights)", "withdrawn from the shelf in 2026"], "Source: Cerebras, lists of public and dedicated models, 31 December 2026, our count, grade B.", (G, N, C.WAIT))
    sambanova(); etched(); amd(); tenstorrent(); dmatrix(); huawei()
