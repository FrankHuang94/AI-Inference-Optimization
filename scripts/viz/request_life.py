"""Pictures for page 0.2. One measured request: InferenceX, MiniMax-M2.5 on four H200 chips, about 7,400 tokens in and 920 out."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K

R = sorted((q for q in K.rows("curves.csv") if q["curve_id"] == "f-cv-m25-h200"), key=lambda q: int(q["concurrency"]))
IN, OUT = .9 * 8192, .9 * 1024          # each request draws 80% to 100% of the nominal lengths


def life(q):
    """Seconds to the first token, seconds to the last, and US dollars of chip time for one request at this load."""
    first = float(q["ttft_median_s"])
    return first, first + OUT / float(q["speed_per_user_tps"]), float(q["cost_usd_per_mtok_total"]) * (IN + OUT) / 1e6


def path():
    s = SVG(960, 470, "Eight stops of one request", "Send, check and route, tokenize, wait in line, read the prompt, write the answer, turn tokens back into text, and bill. Reading takes a quarter of a second and writing takes seven.")
    s.heading("Eight stops from the question to the bill", "A question with a 7,400-token document, answered in 920 tokens by an idle server. Times are measured unless marked.")
    st = [("1  Send", "the question crosses the network", "about 70 ms", "coast to coast in the US", C.NETWORK), ("2  Check and route", "who is asking, which model, which machine", "not published", "", C.INK2), ("3  Tokenize", "text becomes numbered pieces", "about 30 ms", "our own test, one processor", C.COMPUTE), ("4  Wait in line", "for a free seat on the chip", "near zero", "until the server fills", C.WAIT),
          ("5  Read (prefill)", "all of the prompt, in one go", "0.23 s", "ends with the first token", C.COMPUTE), ("6  Write (decode)", "one token at each step", "7.0 s", "7.6 ms a token", C.MEMORY), ("7  Back to text", "pieces become words and stream out", "about 1 ms in all", "our own test", C.COMPUTE), ("8  Bill", "tokens in, tokens out, tokens reused", "1 cent of chip time", "a twentieth of that when busy", C.MONEY)]
    for i, (t, b, v, n, c) in enumerate(st):
        r, k = divmod(i, 4); x = 28 + (k if r == 0 else 3 - k) * 231; y = 92 + r * 178
        s.rect(x, y, 211, 132, C.TINT.get(c, C.PANEL), c, 1.6); s.text(x + 14, y + 26, t, 14.5, bold=True); s.text(x + 14, y + 47, b, 12, C.INK2, maxw=186)
        s.text(x + 14, y + 98, v, 17, bold=True); s.text(x + 14, y + 117, n, 11.5, C.INK2)
        if i < 7:
            if k == 3 and r == 0:
                s.line(x + 105, y + 134, x + 105, y + 174, C.INK2, 2, arrow=True)
            elif r == 0:
                s.line(x + 212, y + 66, x + 229, y + 66, C.INK2, 2, arrow=True)
            else:
                s.line(x - 1, y + 66, x - 18, y + 66, C.INK2, 2, arrow=True)
    s.source("Source: InferenceX, 5 June 2026 (stops 4, 5, 6, 8); Azure network latency page, July 2026 (stop 1); this repo's rough test (stops 3, 7). Model: MiniMax-M2.5 on four H200 chips.")
    s.save("svg/life-path.svg")


def clock():
    f, e, _ = life(R[0]); steps = [("Network, there and back", .07, C.NETWORK), ("Tokenize", .03, C.COMPUTE), ("Read the prompt", f, C.COMPUTE), ("Write 920 tokens", e - f, C.MEMORY)]
    tot = sum(q[1] for q in steps)
    fig, ax = K.figure(f"Writing the answer took {100 * (e - f) / tot:.0f}% of the time", "Seconds for one request on an idle server", h=3.9, left=.24, bottom=.2, right=.95)
    x = 0
    for i, (n, v, c) in enumerate(steps):
        ax.barh(len(steps) - 1 - i, max(v, .015), left=x, height=.55, color=c); ax.text(x + v + .08 if v < 5 else x + v / 2, len(steps) - 1 - i, f"{v:.2f} s" if v < 5 else f"{v:.1f} s, one token every 7.6 thousandths of a second", va="center", ha="left" if v < 5 else "center", fontweight="bold", color=C.INK if v < 5 else "white", fontsize=10.5); x += v
    ax.set_yticks(range(len(steps)), [q[0] for q in steps[::-1]]); ax.set_xlim(0, 7.8); ax.set_xticks(range(0, 8)); ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f} s" if v else "0"); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/life-clock.svg", "Source: reading and writing from InferenceX, 5 June 2026 (MiniMax-M2.5, four H200 chips, vLLM 0.22.0, 8-bit); network from Azure's latency page, July 2026; tokenizing from this repo's rough test.",
           "Time of each stop for one request", "; ".join(f"{n}: {v:.2f} seconds" for n, v, _ in steps))


def crowd():
    pick = [q for q in R if q["concurrency"] in ("1", "8", "64", "256")]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.2)); fig.subplots_adjust(top=.7, bottom=.2, left=.07, right=.97, wspace=.16)
    a, b = life(pick[0]), life(pick[-1])
    fig.text(.03, 1 - .32 / 4.2, f"The same answer: {b[1] / a[1]:.0f} times slower and {a[2] / b[2]:.0f} times cheaper in a crowd", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 4.2, "The same request and machine, with 1, 8, 64 or 256 requests served at once", fontsize=10.5, color=C.INK2, va="center")
    for ax, k, t, c, f in [(axs[0], 1, "Seconds until the last word", C.MEMORY, lambda v: f"{v:.0f} s"), (axs[1], 2, "Chip time, US cents", C.MONEY, lambda v: f"{100 * v:.2f}¢")]:
        v = [life(q)[k] for q in pick]
        for i, z in enumerate(v):
            ax.bar(i, z, width=.58, color=c); ax.text(i, z + max(v) * .02, f(z), ha="center", fontweight="bold")
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_xticks(range(4), ["alone", "8 at once", "64 at once", "256 at once"]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(v) * 1.15)
    K.save(fig, "charts/life-crowd.svg", "Source: this repo's calculation from InferenceX, 5 June 2026, data/curves.csv. Chip time uses the site's estimate of $1.22 to own an H200 for an hour. It leaves out profit, staff and idle time.".replace("$", "\\$"),
           "Time and cost of one request at four loads", "; ".join(f"{q['concurrency']} at once: {life(q)[1]:.0f} seconds, {100 * life(q)[2]:.3f} cents" for q in pick))


def thinking():
    items = [(n, K.bench(f"aa-ttfa-{i:02d}")) for i, n in enumerate(["Llama 3.3 70B, no thinking", "gpt-oss-120b", "GLM-5.4", "DeepSeek V4.1 Flash", "Gemini 4 Carbon", "Claude Sonnet 5.6", "GPT-6.3 Astra", "Claude Opus 5.6"], 1)]
    fig, ax = K.figure("At maximum effort, the first word can take two to three minutes", "Seconds until the first word of the real answer. Each model at the setting shown on its page.", h=4.9, left=.27, bottom=.15, right=.94)
    for i, (n, v) in enumerate(items[::-1]):
        ax.barh(i, v, height=.56, color=C.WAIT); ax.text(v + 2, i, f"{v:.0f} s" if v > 9.5 else f"{v:.1f} s", va="center", fontweight="bold")
    ax.set_yticks(range(len(items)), [q[0] for q in items[::-1]]); ax.set_xlim(0, 182); ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f} s" if v else "0"); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/life-thinking.svg", "Source: Artificial Analysis model pages, opened 29 December 2026: mixed prompt lengths, five-day average, mostly at maximum thinking effort. Chips and load are not stated, so grade B. Rows in data/benchmarks.csv.",
           "Time to the first answer token for eight models", "; ".join(f"{n}: {v:.0f} seconds" for n, v in items))


if __name__ == "__main__":
    path(); clock(); crowd(); thinking()
