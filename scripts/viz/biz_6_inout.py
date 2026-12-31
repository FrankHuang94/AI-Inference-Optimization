"""Pictures for business case 4.6.6 (one customer in, one out). Data: data/calc/fin_cost_study.csv; sums from scripts/calc/inhouse_cases.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1] / "calc"))
import palette as C
import chartkit as K
import mini_kit as Z
import inhouse_cases as I
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def times():
    rows = [("Fin (Intercom): in", [("2023", "on GPT-4, reserved machines, at a loss", C.WAIT), ("Sep 2025", "studies the cost of its own serving", C.WAIT), ("by early 2026", "one step on its own Qwen 3 14B", N), ("26 Mar 2026", "main step leaves Claude for its own model", N), ("10 Sep 2026", "sold to Salesforce", X), ("17 Dec 2026", "a model trained from scratch", N)]),
            ("Salesforce: out", [("before 2025", "own machines for each tuned model", N), ("Jul 2025", "some models on Bedrock, by the minute", M), ("Oct 2025", "joint post with AWS, with numbers", M), ("no date", "newer models on rented machines, vLLM (grade E)", N)])]
    Z.layers("svg/inout-times.svg", "Neither move was the last one", "Blue: on own rented machines. Orange: bought as a service. Violet: the two become one company", "; ".join(f"{n}: " + ", ".join(f"{a} {b}" for a, b, _ in p) for n, p in rows), rows, "Source: posts and talks of both firms, 2025 and 2026, grades C to E, most of them rows in data/milestones.csv.", first=140)


def size():
    q = calc("fin_cost_study.csv"); items = [(r["own_model"], float(r["cost_against_gpt_4_1"]), G if float(r["cost_against_gpt_4_1"]) < 1 else B, f"{float(r['cost_against_gpt_4_1']):.2f}") for r in q]
    Z.bars("charts/inout-size.svg", "Against GPT-4.1 small models are far cheaper at home, and large ones dearer", "Cost of own serving, the same job on GPT-4.1 = 1", items, "Source: Fin, 10 September 2025, reserved AWS machines sized for the peak of real traffic, grade C. Three sets of prompts by size of model: read each bar alone.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.2, mark=(1, "GPT-4.1 = 1"))


def fin():
    f = I.fin(); items = [("before: GPT-4.1", I.BILL, C.WAIT, f"about ${I.BILL:,.0f}"), ("after: Qwen 3 14B on own machines", f["after"], G, f"about ${f['after']:,.0f}, our arithmetic")]
    Z.bars("charts/inout-fin.svg", "A twentieth of the bill, if the study fits this step", "Dollars a month for one step of Fin, rewriting the question", items, "Source: interview of 26 February 2026 (grade D) times the ratio of the study of 10 September 2025 (grade C). The bill after the move is not public.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.34)


def even():
    s = I.salesforce(); fig, ax = K.figure("How the own machine is rented decides when buying pays", "Cost of an hour on the calendar, own machine rented by the hour = 1", h=3.9, left=.08, right=.95, top=.8, bottom=.2); x = [0, 1]; ax.plot(x, [1, 1], color=N, lw=2.6); ax.plot(x, [0, s["ratio"]], color=M, lw=2.6); be, b = s["break_even"], s["busy_at_cut"]
    ax.scatter([be, b], [1, b * s["ratio"]], s=95, color=[C.INK2, G], zorder=3, edgecolors="white"); ax.annotate(f"even at {100 * be:.0f}% busy", (be, 1), xytext=(-8, 12), textcoords="offset points", ha="right", fontsize=10.5, fontweight="bold"); ax.annotate(f"{100 * b:.0f}% busy: 40% cheaper", (b, b * s["ratio"]), xytext=(12, -5), textcoords="offset points", fontsize=10.5, fontweight="bold")
    r = s["even_reserved"]; ax.fill_between(x, 1 / 3, 1 / 2, color=C.TINT[N], lw=0); ax.scatter(r, [1 / 3, 1 / 2], s=70, color=C.INK2, zorder=3, edgecolors="white"); ax.text(.55, .405, f"reserved for years: even at {100 * r[0]:.0f}% to {100 * r[1]:.0f}% busy", fontsize=10.5, va="center", fontweight="bold")
    ax.text(.02, 1.04, "own machine, by the hour", fontsize=10.5, color=C.INK2); ax.text(.13, .09, "bought by the minute", fontsize=10.5, color=C.INK2); ax.set_xlim(0, 1); ax.set_ylim(0, 1.45); ax.set_xticks([0, .25, .5, .75, 1], ["never busy", "25%", "50%", "75%", "always busy"]); ax.set_yticks([0, .5, 1], ["0", "0.5", "1"])
    K.save(fig, "charts/inout-break-even.svg", f"Source: AWS price page and price list, December 2026: \\${I.UNIT:.2f} against \\${I.OWN:.2f} an hour on demand; reserved a third to a half of that by Fin's study; our arithmetic. Waking and keeping awake are not counted.", "Bought service against own machine by share of busy hours", f"Even at {100 * be:.0f} percent; 40 percent cheaper at {100 * b:.0f} percent")


def rule():
    rows = [("Traffic", "", [("large and steady", "", N), ("small, uneven, many models", "", M)]), ("Model", "", [("small, tuned, one task", "", N), ("tuned, but seldom called", "", M)]), ("Old bill", "", [("a closed model at list price", "", N), ("an own machine sized for the peak", "", M)]), ("Price of the move", "", [("a team, chips bought ahead", "", N), ("less control, slow waking, new designs late", "", M)])]
    Z.grid("svg/inout-rule.svg", "What comes in, what goes out", "A machine of your own is paid for the peak, a bought one for the use", "; ".join(f"{a}: in: {p[0][0]}, out: {p[1][0]}" for a, _, p in rows), ("Comes in", "Goes out"), rows, "Source: our reading of the cases Fin and Salesforce, December 2026.", first=170)


if __name__ == "__main__":
    times(); size(); fin(); even(); rule()
