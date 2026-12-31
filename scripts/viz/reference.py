"""Pictures of the reference pages: glossary, key papers, master timeline, flashcards."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import esc
from svgkit import SVG, width


def t(d):
    y, m, g = (list(map(int, d.split("-"))) + [7, 15])[:3] if "-" in d else (int(d), 7, 1)
    return y + (m - 1) / 12 + (g - 1) / 365


# where the words of the glossary belong
W = K.rows("glossary.csv"); n = lambda *themes: sum(r["theme"] in themes for r in W)
Z.layers("svg/glossary-path.svg", "Six places where the words are used", f"The way of a request, with some of the {len(W)} words of the glossary",
         "Six rows from the entrance to the money. Entrance: token, prompt, gateway, agent. Engine: scheduler, continuous batching, speculative decoding, structured output. Notes: KV cache, prefix, cache tier. Kernels and chips: kernel, compiler, HBM, NVLink. Measures: time to first token, tokens per second per user, goodput. Money: token price, gross margin, run rate.",
         [("The text comes in", [("Token", "the unit of text and of the bill", C.INK), ("Prompt", "all that is sent", C.INK), ("Agent loop", "the same text again and again", C.INK), ("Gateway", "one door to many sellers", C.INK)]),
          ("The engine plans", [("Scheduler", "who is served next", C.COMPUTE), ("Continuous batching", "join and leave at any step", C.COMPUTE), ("Speculative decoding", "guess, then check", C.DRAFT), ("Structured output", "only allowed words", C.COMPUTE)]),
          ("Notes are kept", [("KV cache", "notes on all text read", C.MEMORY), ("Prefix caching", "share a common beginning", C.MEMORY), ("Quantization", "fewer bits for each number", C.MEMORY), ("Cache tier", "chip, server, drive, network", C.NETWORK)]),
          ("Chips calculate", [("Kernel", "a small program for one step", C.COMPUTE), ("Compiler", "writes such programs", C.COMPUTE), ("HBM", "fast memory beside the chip", C.MEMORY), ("NVLink", "joins many chips", C.NETWORK)]),
          ("The user waits", [("Time to first token", "until the first word", C.WAIT), ("Interactivity", "words a second for one user", C.WAIT), ("Goodput", "work that came in time", C.GOOD), ("Tail latency", "the unluckiest users", C.WAIT)]),
          ("Somebody pays", [("Token price", "new, cached, written", C.MONEY), ("Gross margin", "left after the rent of chips", C.MONEY), ("Run rate", "a month times twelve", C.MONEY), ("Break-even", "when owning pays", C.MONEY)])],
         "Source: this repo, data/glossary.csv, December 2026.", first=140)

# sixty papers by year and group
P = K.rows("key_papers.csv"); secs = list(dict.fromkeys(r["section"] for r in P)); fig, ax = K.figure("Most of today's engine was published within three years", f"{len(P)} key papers by group and date of first publication", h=5.6, left=.285, bottom=.13, top=.84)
ax.axvspan(2022, 2025, color=C.TINT[C.COMPUTE], zorder=0)
for i, s in enumerate(reversed(secs)):
    xs = [max(t(r["date"]), 2014.4) for r in P if r["section"] == s]; ax.scatter(xs, [i] * len(xs), s=62, color=C.COMPUTE, edgecolors="white", linewidths=1.1, zorder=3)
    ax.text(2027.75, i, str(len(xs)), va="center", ha="right", fontweight="bold", fontsize=10.5)
k = sum(2022 <= t(r["date"]) < 2025 for r in P); ax.text(2023.5, len(secs) - .42, f"{k} of {len(P)} papers, 2022 to 2024", ha="center", fontsize=10.5, color=C.INK2)
ax.annotate("Roofline, 2008", (2014.4, len(secs) - 1), xytext=(8, 8), textcoords="offset points", fontsize=9.5, color=C.INK2)
ax.set_yticks(range(len(secs)), list(reversed(secs))); ax.set_xlim(2014, 2027.8); ax.set_ylim(-.6, len(secs) - .05); ax.set_xticks(range(2015, 2027, 1)); ax.grid(axis="y", visible=False)
K.save(fig, "charts/key-papers-timeline.svg", "Source: arXiv, USENIX and ACM records, data/key_papers.csv, December 2026. The roofline paper of 2008 stands at the left edge.", "Most of today's engine was published within three years",
       f"Dots for {len(P)} papers in eleven groups along a time line from 2015 to 2026. {k} of them fall into 2022 to 2024.")

# six lanes
M = {r["milestone_id"]: r for r in K.rows("milestones.csv")}; L = [dict(r, t=t(M[r["milestone_id"]]["date"])) for r in K.rows("master_timeline.csv")]
SHORT = {"h-flashattention22": "FlashAttention", "h-orca22": "Orca", "ms-sd-lev22": "Guessing ahead", "vllm-m07": "PagedAttention", "h-splitwise23": "Split of the work", "h-radixattention23": "Shared beginnings", "h-mla24": "DeepSeek's small notes",
         "h-mooncake24": "Mooncake", "vllm-m36": "GPT-Ada kernels", "h-gpt3api20": "GPT-3 as a service", "t10-ms-chatgpt22": "ChatGPT", "h-o1-24": "o1 thinks first", "h-r1-25": "Open R1", "vllm-m05": "vLLM", "b01-ms-dsv2price": "China's price war",
         "h-groqnvidia25": "NVIDIA licenses Groq", "h8-ms-hfnvidia26": "NVIDIA to buy Hugging Face", "h-dsinfra25": "DeepSeek's plan", "h-agentcross26": "Agents ahead"}
lanes = [("technique", "Techniques", C.COMPUTE), ("engine", "Engines", C.MEMORY), ("model", "Models", C.INK2), ("price", "Prices", C.MONEY), ("company", "Companies", C.NETWORK), ("chip", "Chips", C.WAIT)]
x = lambda v: 140 + (max(v, 2015.2) - 2015) / 12 * 790; plan = []; y = 104
for key, name, col in lanes:
    rs = sorted((r for r in L if r["lane"] == key), key=lambda r: r["t"]); put = []                  # a label starts at its star; an earlier star gets a higher label, so that no stem crosses a word
    for r in sorted((r for r in rs if r["turning_point"] == "yes"), key=lambda r: (x(r["t"]) + width(SHORT[r["milestone_id"]], 12, True) > 925, -r["t"] if x(r["t"]) + width(SHORT[r["milestone_id"]], 12, True) <= 925 else r["t"])):
        s = SHORT[r["milestone_id"]]; w = width(s, 12, True); p = x(r["t"]); left = p + w > 925; a = p - w + 5 if left else p - 5
        put.append((r, s, a, w, 1 + max([q[4] for q in put if (a - 8 < x(q[0]["t"]) < a + w + 8) or (q[2] - 8 < a + w and a < q[2] + q[3] + 8)], default=-1)))
    lv = max([q[4] for q in put], default=-1) + 1; h = 34 + 19 * lv; plan.append((name, col, rs, put, y, h, lv)); y += h + 8
s = SVG(960, y + 58, "Ideas first, engines next, then prices and purchases", f"Six lanes with {len(L)} events from 1987 to 2026. {sum(r['turning_point'] == 'yes' for r in L)} turning points are named: " + ", ".join(SHORT[r["milestone_id"]] for r in sorted(L, key=lambda r: r["t"]) if r["turning_point"] == "yes") + ".")
s.heading("Ideas first, engines next, then prices and purchases", f"{len(L)} events in six lanes. Stars are turning points. Events before 2015 stand at the left edge.")
for yr in range(2015, 2027):
    s.line(x(yr + (.2 if yr == 2015 else 0)), 92, x(yr + (.2 if yr == 2015 else 0)), y + 4, C.GRID, 1); s.text(x(yr + .5), y + 22, str(yr), 12, C.INK2, anchor="middle")
for name, col, rs, put, top, h, lv in plan:
    s.rect(28, top, 902, h, "none", C.GRID, 1); base = top + h - 15; s.text(38, base + 4, name, 13, bold=True)
    for r in rs:
        s.circle(x(r["t"]), base, 4.5, col, C.SURFACE, 1.2, extra='fill-opacity=".85"')
    for r, lab, a, w, lev in put:
        yy = base - 16 - 19 * lev; px = x(r["t"]); s.line(px, base - 7, px, yy + 3, col, 1.1); s.rect(a - 3, yy - 11, w + 6, 16, C.SURFACE, r=3); s.text(a, yy + 1, lab, 12, bold=True)
        s.raw(f'<path transform="translate({px:.1f},{base:.1f})" d="M0,-8 L2.4,-2.6 L8,-2.4 L3.6,1.2 L5,7 L0,3.8 L-5,7 L-3.6,1.2 L-8,-2.4 L-2.4,-2.6 z" fill="{C.INK}"/>')
s.source("Source: data/master_timeline.csv and data/milestones.csv, December 2026. The choice of events and of turning points is ours."); s.save("charts/master-timeline.svg")

# flashcards
Z.flow("svg/flashcards-boxes.svg", "A right answer moves the card on, a wrong one sends it back", "Five boxes, or five folders on a phone",
       "Five boxes from left to right: new cards today, then after one day, three days, one week and one month. Right answers move a card one box to the right. A wrong answer sends it back to the first box.",
       [("Box 1", "new or missed: today", C.BAD, "right"), ("Box 2", "after 1 day", C.DRAFT, "right"), ("Box 3", "after 3 days", C.DRAFT, "right"), ("Box 4", "after 1 week", C.GOOD, "right"), ("Box 5", "after 1 month", C.GOOD)],
       "Source: this repo, after the box method of Sebastian Leitner (1972), December 2026. The intervals are our suggestion.", note="Wrong in any box: back to Box 1. That is the whole method.")

# conversation guide: three drawings for a napkin
s = SVG(960, 372, "Three drawings that carry most conversations", "Three drawings side by side. First a falling curve: the more users share a chip, the slower the text for each and the cheaper each answer. Second two boxes, reading and writing, with notes between them. Third five sellers in a chain and what is left to each of 100 dollars of its own sales: application not published, one case from near zero to 58 before research and sales, host not published, cloud 6, chip maker 67, memory maker 72 to 83.")
s.heading("Three drawings that carry most conversations", "They fit on a napkin")
for i, (head, foot) in enumerate([("1. Speed against cost", "Every seller picks a point on this curve."), ("2. Two jobs and the notes between them", "Most tricks spare a job or shrink the notes."), ("3. What is left of 100 dollars of sales", "Ask which costs are in each margin.")]):
    a = 28 + i * 306; s.rect(a, 80, 292, 236, C.SURFACE, C.GRID, 1.4); s.text(a + 14, 104, head, 13.5, bold=True); s.text(a + 14, 303, foot, 11.8, C.INK2, maxw=268)
s.line(58, 268, 300, 268, C.INK2, 1.6, arrow=True); s.line(58, 268, 58, 122, C.INK2, 1.6, arrow=True); s.path("M70,136 C92,214 150,246 286,254", C.MONEY, 3.2)
s.text(66, 128, "text for each user", 11.5, C.INK2); s.text(296, 284, "users on one chip", 11.5, C.INK2, anchor="end"); s.circle(80, 164, 5.5, C.MONEY); s.text(92, 168, "fast, for few, dear", 12, bold=True); s.circle(240, 251, 5.5, C.MONEY); s.text(296, 218, "slow, for many, cheap", 12, bold=True, anchor="end")
s.box(350, 128, 116, 62, "Reading", "needs arithmetic", C.COMPUTE, size=13, body_size=11.5); s.box(494, 128, 116, 62, "Writing", "needs memory", C.MEMORY, size=13, body_size=11.5); s.box(398, 226, 164, 48, "Notes on all text", "", C.MEMORY, size=13)
s.line(408, 192, 440, 223, C.INK2, 1.8, arrow=True); s.line(520, 223, 552, 192, C.INK2, 1.8, arrow=True); s.line(468, 159, 491, 159, C.INK2, 1.8, arrow=True)
for j, (nm, bd) in enumerate([("Application", "work: 0 to 58, one case *"), ("Host", "tokens: not published"), ("Cloud", "chip-hours: 6"), ("Chip maker", "chips: 67"), ("Memory maker", "memory: 72 to 83")]):
    yy = 112 + j * 36; s.box(664, yy, 116, 28, nm, "", C.MONEY, size=11.5); s.text(788, yy + 18, bd, 11.5, C.INK2)
    if j < 4:
        s.line(718, yy + 29, 718, yy + 35, C.INK2, 1.6)
s.source("Source: this repo, after pages 1.1, 1.4 and 5.3, December 2026. The curve is a sketch. Third drawing: operating margins of autumn 2026. * Gross margin of Base44, by its own count."); s.save("svg/talk-napkin.svg")

Z.grid("svg/talk-people.svg", "The same subject, five different openings", "What to open with, what to listen for, and what should worry you",
       "Grid with five rows. Engineer: open with the traffic, listen for a trade-off, worry if only one number comes. Founder: what would customers use instead, listen for what a free engine could copy, worry if the answer is a benchmark. Seller of machines: which hours are paid, listen for the length of contracts, worry if use is not defined. Buyer: what went wrong last time, listen for who noticed, worry if nobody checks the answers. Investor: which costs are in the margin, listen for a definition, worry if a run rate stands alone.",
       ["Open with", "Listen for", "Worry if"],
       [(who, "", [(x, "", C.COMPUTE), (y, "", C.GOOD), (z, "", C.BAD)]) for who, x, y, z in (
           ("An engineer", "What does your traffic look like?", "a trade-off", "only one number comes"), ("A founder", "What would customers use instead?", "what a free engine could copy", "the answer is a benchmark"),
           ("A seller of machines", "Which hours are paid?", "the length of contracts", "\"use\" is not defined"), ("A buyer", "What went wrong last time?", "who noticed, and when", "nobody checks the answers"), ("An investor", "Which costs are in the margin?", "a definition", "a run rate stands alone"))],
       "Source: this repo, our reading, December 2026.", first=190)

# fast path
R = {}
for r in K.rows("fast_path.csv"):
    R.setdefault(r["route"], []).append(r)
s = SVG(960, 40 + 118 * len(R) + 14, "Stop where your time ends", "Three lines with stops, each stop is a page. " + " ".join(f"{k}: {', '.join(r['page'] for r in v)}." for k, v in R.items()) + " Each line starts where the one before it ends.")
s.heading("Stop where your time ends", "Each stop is a page. Each line builds on the one above it.")
for i, ((k, v), c) in enumerate(zip(R.items(), (C.GOOD, C.COMPUTE, C.NETWORK))):
    y = 112 + i * 118; a, b = 190, 920; step = (b - a) / max(len(v) - 1, 1) if len(v) > 4 else 110; end = a + step * (len(v) - 1)
    s.text(28, y + 1, k, 14.5, bold=True); s.text(28, y + 19, f"{len(v)} pages", 12, C.INK2); s.line(a, y, end, y, c, 7)
    if i < len(R) - 1:
        s.path(f"M{end:.0f},{y + 13} L{end:.0f},{y + 56} L{a - 34},{y + 56} L{a - 34},{y + 118} L{a - 13},{y + 118}", C.INK3, 1.4, dash="4 4", arrow=True)
    for j, r in enumerate(v):
        x0 = a + j * step; s.circle(x0, y, 9, C.SURFACE, c, 3.2); s.text(x0, y - 18, r["page"], 12.5, bold=True, anchor="middle")
s.source("Source: data/fast_path.csv, December 2026. The choice is ours."); s.save("svg/fast-path-map.svg")
