"""Pictures for case 2.19.5, prompt caching prices. Numbers come from scripts/calc/cache_prices.py and data/prices.csv."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import cache_prices as T
from svgkit import SVG


def three():
    s = SVG(960, 330, "Three prices for the same token", "A token can be new and thrown away, new and stored, or seen before. At 2.00 dollars for a million tokens in, storing costs 2.50 and reading from the store 0.10.")
    s.heading("One input token, three prices", "A million input tokens at the standard price of GPT-6.2 Sol and Claude Sonnet 5.6, December 2026")
    for x, t, p, b, c in ((28, "New", r"$2.00", "read once and thrown away", C.WAIT), (336, "New, and stored", r"$2.50", "read, and the notes are kept for 5 or 30 minutes", C.COMPUTE), (644, "Seen before", r"$0.10", "the notes are fetched, nothing is read", C.GOOD)):
        s.rect(x, 86, 288, 142, C.TINT[c], c, 1.6); s.text(x + 144, 116, t, 15, bold=True, anchor="middle"); s.text(x + 144, 160, p, 28, bold=True, anchor="middle"); s.text(x + 144, 192, b, 12.5, C.INK2, anchor="middle", maxw=260)
    s.line(626, 157, 641, 157, arrow=True); s.text(28, 262, "The surcharge of 50 cents is paid back by the first reuse, which saves $1.90. If the text never comes back, it is lost.", 12.5, C.INK2)
    s.text(28, 282, "OpenAI has charged for storing since July 2026, Anthropic since August 2024. Google starts in January 2027.", 12.5, C.INK2)
    s.source("Source: price pages of OpenAI and Anthropic, 29 and 30 December 2026; Google's notice of 11 December 2026.")
    s.save("svg/price-three.svg")


def steps():
    v = [(n, 100 * T.share(i)) for n, i, _ in T.OPENAI]; fig, ax = K.figure("At OpenAI the discount doubled, and the free ride ended", "Price of a cached token as a share of a new one, by model", h=4.0, left=.05, bottom=.19, right=.97, top=.80); lab = ("gpt-4o\nOct 2024", "gpt-4.1\nApril 2025", "gpt-5.1\nNov 2025", "gpt-5.6\nJuly 2026", "gpt-6.1 Sol\nSept 2026")
    for i, (_, x) in enumerate(v):
        ax.bar(i, x, width=.56, color=C.MONEY); ax.text(i, x + 1.2, f"{x:.0f}%", ha="center", fontweight="bold")
    ax.axvline(2.5, color=C.INK2, lw=1.4, ls=(0, (5, 4))); ax.text(2.6, 42, "from here on, storing\ncosts 1.25 times", fontsize=10.5, color=C.INK2)
    ax.set_xticks(range(5), lab); ax.set_ylim(0, 57); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/price-steps.svg", "Source: OpenAI's price page and launch posts, 2024 to 2026, in data/prices.csv.", "Cached price as a share of the input price", "; ".join(f"{n}: {x:.0f}%" for n, x in v))


def effective():
    H = [0, .5, .84, .95]; pick = ("GPT-6.2 Sol, Claude Sonnet 5.6", "GLM-5.4 at Z.ai", "Grok 4.7"); col = (C.COMPUTE, C.MONEY, C.WAIT)
    fig, ax = K.figure("The list price no longer tells who is cheaper", "Dollars for a million input tokens, by the share found in the cache", h=4.6, left=.06, bottom=.15, right=.97, top=.74); say = []
    for k, (n, c) in enumerate(zip(pick, col)):
        i, w = T.MENU[n]; y = [T.effective(i, w, h) for h in H]
        for j, q in enumerate(y):
            ax.bar(j + (k - 1) * .26, q, width=.24, color=c); ax.text(j + (k - 1) * .26, q + .04, f"{q:.2f}", ha="center", fontsize=10, fontweight="bold")
        say.append(f"{n}: " + ", ".join(f"{q:.2f}" for q in y))
    ax.set_xticks(range(4), ("nothing found", "half", "84%, the average\nagent session", "95%, all agent text")); ax.set_ylim(0, 2.8); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=f"{n} (list {float(T.P[T.MENU[n][0]]['input_usd_per_mtok']):.2f})") for n, c in zip(pick, col)], loc="upper left", bbox_to_anchor=(.02, .85), ncols=3, fontsize=10)
    K.save(fig, "charts/price-effective.svg", "Source: scripts/calc/cache_prices.py with list prices of 29 December 2026. All new text is stored where storing has a price.", "Dollars for a million input tokens", "; ".join(say))


def payback():
    CC.hbars("charts/price-payback.svg", "How often must the text come back?", "Reuses that pay for storing it", [(n, T.reads(w, r), C.MONEY) for n, w, r in T.PLANS], "Source: scripts/calc/cache_prices.py, price pages of December 2026. In whole numbers: one reuse for the first, two for the others.", fmt="{:.2f}", left=.29, h=3.3)


def host():
    fig, ax = K.figure("At full load, cached tokens alone would pay for the chips", "Dollars for a million tokens: our estimate of the machine, and the price asked for a cached one", h=4.3, left=.05, bottom=.15, right=.97, top=.73); say = []
    for i, (n, t, p) in enumerate(T.HOST):
        m = T.machine(t); top = p; ax.bar(i - .19, m / .28, width=.34, color=C.WAIT); ax.bar(i + .19, p / .28, width=.34, color=C.MONEY); ax.text(i - .19, m / .28 + .02, f"\\${m:.3f}", ha="center"); ax.text(i + .19, p / .28 + .02, f"\\${p:.3f}\n{p / m:.1f}×", ha="center", fontweight="bold"); say.append(f"{n}: machine {m:.4f}, asked {p}")
    ax.set_xticks(range(4), [q[0] for q in T.HOST]); ax.set_ylim(0, 1.16); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "whole machine, for a token of any kind"), (C.MONEY, "price of a cached token"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/price-host.svg", "Source: our estimate, grade E: InferenceX replays of coding agents, 96% to 97% cached, $4.52 for a chip-hour, always full. DeepSeek at off-peak prices.", "Cost of the machine against the asked price", "; ".join(say))


if __name__ == "__main__":
    three(); steps(); effective(); payback(); host()
