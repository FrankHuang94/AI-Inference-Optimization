"""Pictures for case 2.19.9, three bugs that made a service worse. Numbers come from scripts/calc/quality_bugs.py and data/."""
import sys
from datetime import date
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import quality_bugs as Q
from story_kit import near_misses
from svgkit import SVG

REV = "Anthropic's review, 17 September 2025"


def path():
    s = SVG(960, 372, "Where the three bugs sat", "A request passes a router, then one of three kinds of chip, then the step that picks the next token. Bug 1 sat in the router. Bug 2 was a wrong setting on TPU servers. Bug 3 sat in the step that picks the token, also on TPUs.")
    s.heading("Three bugs in three places, and all of them came with work on serving", "One request on its way through the service, simplified")
    s.box(28, 146, 120, 68, "Request", "to one model name", C.INK, size=13.5, body_size=12)
    s.box(204, 142, 150, 76, "Router", "picks a group of servers", C.INK, size=14, body_size=12)
    for i, (t, b) in enumerate((("AWS Trainium", ""), ("NVIDIA GPU", ""), ("Google TPU", ""))):
        s.box(414, 92 + i * 62, 170, 50, t, b, C.COMPUTE, size=13.5)
        s.line(356, 180, 411, 117 + i * 62, arrow=True); s.line(586, 117 + i * 62, 644, 180, arrow=True)
    s.box(646, 142, 160, 76, "Pick the next token", "from a list of chances", C.INK, size=13.5, body_size=12)
    s.box(850, 150, 82, 60, "Answer", "", C.GOOD, size=13.5); s.line(808, 180, 847, 180, arrow=True); s.line(150, 180, 201, 180, arrow=True)
    for x, w, t, b, px, py in ((150, 238, "Bug 1", "Short requests went to servers prepared for very long ones", 279, 220), (404, 222, "Bug 2", "A speed setting gave rare letters a high chance", 499, 268), (642, 290, "Bug 3", "A quick search for the likeliest token sometimes lost it", 726, 220)):
        s.box(x, 288, w, 48, "", f"{t}: {b}", C.BAD, body_size=12.5); s.line(px, 286, px, py, C.BAD, 1.8, "5 4", arrow=True)
    s.source(f"Source: {REV}, grade C; drawing simplified. Bugs 2 and 3 hit TPU servers.")
    s.save("svg/bugs-path.svg")


def calendar():
    d0, d1 = date(2025, 8, 1), date(2025, 9, 21); X = lambda d: 214 + (d - d0).days / (d1 - d0).days * 700
    s = SVG(960, 342, "Calendar of the three bugs, August and September 2025", "Bug 1 ran from 5 August to 4 September, at 0.8% of requests first and at up to 16% after 29 August. Bug 2 ran from 25 August to 2 September. Bug 3 ran from 25 August to 12 September. All three overlapped for eight days.")
    s.heading("For eight days all three ran at once, on different models and at different rates", "August and September 2025. The number is the share of requests that went wrong, where it is known")
    for d, t in ((date(2025, 8, 1), "1 Aug"), (date(2025, 8, 15), "15 Aug"), (date(2025, 9, 1), "1 Sep"), (date(2025, 9, 15), "15 Sep")):
        s.line(X(d), 84, X(d), 258, C.GRID, 1.2); s.text(X(d) + 4, 96, t, 12, C.INK2)
    s.rect(X(date(2025, 8, 26)), 100, X(date(2025, 9, 3)) - X(date(2025, 8, 26)), 158, C.TINT[C.WAIT], r=2)
    lb = [("Wrong servers", "Sonnet 4"), ("Corrupted output", "Opus 4 and 4.1, Sonnet 4"), ("Lossy token search", "Haiku 3.5, others likely")]
    seg = [[(date(2025, 8, 5), date(2025, 8, 29), "about 0.8%", C.TINT[C.BAD]), (date(2025, 8, 29), date(2025, 9, 4), "≤ 16%", C.BAD)], [(date(2025, 8, 25), date(2025, 9, 2), "not told", C.TINT[C.BAD])], [(date(2025, 8, 25), date(2025, 9, 12), "share not told", C.TINT[C.BAD])]]
    for i, ((a, b), q) in enumerate(zip(lb, seg)):
        y = 110 + i * 50; s.text(28, y + 15, a, 13.5, bold=True); s.text(28, y + 32, b, 12, C.INK2)
        for u, v, t, c in q:
            s.rect(X(u), y, X(v) - X(u), 36, c, C.BAD, 1.3, 4); s.text((X(u) + X(v)) / 2, y + 23, t, 12, "#ffffff" if c == C.BAD else C.INK, True, "middle")
    for d, t, a, dx in ((date(2025, 8, 29), "29 Aug: a routine change to balancing makes bug 1 far worse", "middle", -90), (date(2025, 9, 17), "17 Sep: review", "end", 40)):
        s.line(X(d), 258, X(d), 272, C.INK2, 1.4); s.text(X(d) + dx, 288, t, 12.5, anchor=a)
    s.source(f"Source: {REV}, grade C. The start of bug 3 is given as 25 August in one place and 26 August in another. Gray: all three live.")
    s.save("svg/bugs-calendar.svg")


def users():
    a, b = Q.simulate(False, 3000), Q.simulate(True, 20000)
    fig, ax = K.plt.subplots(1, 2, figsize=(9.6, 3.9)); fig.subplots_adjust(left=.05, right=.97, top=.70, bottom=.17, wspace=.16)
    fig.text(.03, .955, "Sticky routing hides a fault from most users and hammers the rest", fontsize=14.5, fontweight="bold", va="top"); fig.text(.03, .885, "Model: 1.4% of all requests go wrong in both cases, 840 requests for each user in 30 days", fontsize=10.5, color=C.INK2, va="top")
    for x, t, v, f in ((ax[0], "Users who meet a bad answer", (a[0] * 100, b[0] * 100), "{:.0f}%"), (ax[1], "Bad answers for each of them", (a[2], b[2]), "{:.0f}")):
        x.set_title(t, loc="left", fontsize=11, fontweight="bold")
        for i, (q, c) in enumerate(zip(v, (C.WAIT, C.BAD))):
            x.bar(i, q, width=.55, color=c); x.text(i, q + max(v) * .03, f.format(q), ha="center", fontweight="bold")
        x.set_xticks((0, 1), ("Each request\nsent anywhere", "A session stays\non its server")); x.set_ylim(0, max(v) * 1.2); x.set_yticks([]); x.grid(False); x.spines["left"].set_visible(False)
    K.save(fig, "charts/bugs-users.svg", "Source: scripts/calc/quality_bugs.py, a model of this repo, December 2026. Equal users, 21 sessions of 40 requests; 0.8% of draws bad at first and 4% at the end.", "Users touched and bad answers for each, with and without sticky sessions", f"each request anywhere: {a[0]:.0%} of users, {a[2]:.0f} bad answers each; sticky: {b[0]:.0%}, {b[2]:.0f} each")


def blind():
    it = [("Fault on 0.8% of requests", Q.answers_needed(Q.SHARE_START, 50), C.BAD), ("Fault on 16% of requests", Q.answers_needed(Q.SHARE_PEAK, 50), C.GOOD)]
    fig, ax = K.figure("A small share hides from a normal test", "Answers needed on each side to notice a fault that costs half of the points when it strikes", h=3.0, left=.26, bottom=.14, right=.93, top=.68)
    for i, (n, v, c) in enumerate(it[::-1]):
        ax.barh(i, v, height=.5, color=c); ax.text(v + 1400, i, f"{v:,.0f}" if v < 1000 else f"{v / 1000:.0f},000", va="center", fontweight="bold")
    ax.set_yticks((0, 1), [q[0] for q in it[::-1]]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 90000); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/bugs-blind.svg", "Source: scripts/calc/quality_bugs.py, December 2026, a model. Noise as measured in Epoch AI's logs; 95% confidence, 80% power. A common test has 200 to 1,000 answers.", "Answers needed to notice a fault", "; ".join(f"{n}: {v:,.0f}" for n, v, _ in it))


def outside():
    b = lambda k: K.bench("e09-bm-ml-" + k); p2 = Q.MAY[0][0] / Q.MAY[0][1] * 100
    P = [("Before\n4 March", b("before"), Q.SPRING[0][1], C.WAIT), ("4 March to 7 April\ntwo admitted faults", b("lowered"), Q.SPRING[1][1], C.WAIT), ("21 April\nto 22 May", p2, Q.MAY[0][1], C.WAIT), ("23 to 27 May\nnobody explained it", b("may"), Q.MAY[1][1], C.BAD)]
    fig, ax = K.figure("The daily test saw nothing in two faults, then an unexplained drop", "Share of coding tasks solved by Claude Code, 2026. Lines: 95% range", h=4.3, left=.07, bottom=.2, right=.97, top=.77)
    for i, (n, v, m, c) in enumerate(P):
        x = i + (.35 if i > 1 else 0); e = 196 * (v / 100 * (1 - v / 100) / m) ** .5
        ax.bar(x, v, width=.6, color=c); ax.plot([x, x], [v - e, v + e], color=C.INK, lw=1.6); ax.text(x + .07, v + e + 1.5, f"{v:.1f}%", ha="center", fontweight="bold")
    ax.set_xticks((0, 1, 2.35, 3.35), [q[0] for q in P]); ax.set_ylim(0, 82); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.axvline(1.67, color=C.GRID, lw=1.5)
    ax.text(.5, 73, "Opus 4.6", ha="center", color=C.INK2); ax.text(2.85, 78, "Opus 4.7", ha="center", color=C.INK2)
    K.save(fig, "charts/bugs-outside.svg", "Source: MarginLab's published daily counts, 50 tasks a day, grade B; pooled by this repo. The May cause is unknown and may lie in the test itself.", "Pass rates by period", "; ".join(f"{n.replace(chr(10), ' ')}: {v:.1f}%" for n, v, _, _ in P))


def others():
    near_misses("svg/bugs-others.svg", "The same kind of failure, told by other companies", "Public reviews of faults that came with work on speed or serving. The shares count different things, so they cannot be ranked",
                "Table. OpenAI, February 2024: nonsense for about 16 hours, share not told. OpenAI Codex, October 2025: language switches in under 0.25% of sessions. Z.ai, April 2026: garbled answers in about 0.1% of requests, below 0.03% after the fix.",
                [("Feb 2024", "OpenAI, ChatGPT", "Nonsense for about 16 hours after a change for users. Kernels gave wrong numbers on some GPU setups", "Not told"),
                 ("Oct 2025", "OpenAI, Codex", "Weeks of complaints. No single large cause found; one bug switched the language in mid-answer", "Under 0.25% of sessions"),
                 ("Apr 2026", "Z.ai, GLM-5", "Two machines wrote to the same notes when reading and writing were split. Another request used notes before they had arrived", "About 0.1% of requests, then under 0.03%")],
                "Source: OpenAI status page and public report; Z.ai, 30 April 2026. Company accounts, grade C; the shares, grade D.", heads=("When", "Who", "What happened", "Share hit"), cols=(92, 160, 432, 220), last=False)


if __name__ == "__main__":
    path(); calendar(); users(); blind(); outside(); others()
