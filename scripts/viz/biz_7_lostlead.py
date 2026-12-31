"""Pictures for business case 4.6.7 (Replicate and fal). Data: data/calc/npm_downloads.csv, profile_facts.csv (replicate), data/gpu_prices.csv, milestones.csv, deals.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc
from timeline import column_timeline

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
TIMELINE = [("de9-ms-replicate20", "First tool: versions of experiments", C.WAIT), ("de9-ms-replicatehello22", "Private test of the service", N), ("h8-ms-stablediffusion22", "Stable Diffusion: the breakout", G), ("h8-ms-replicate23", "$17.8 million announced", M), ("de9-ms-replicateb23", "Last round begins, $40 million", M), ("de9-ms-replicateprice23", "Chip prices cut by half", N), ("h8-ms-replicateb23", "2 million sign-ups", G),
            ("de9-ms-replicateofficial25", "Models that are always on", N), ("de9-ms-replicateh10025", "H100 for everybody", N), ("deal_cloudflare_replicate", "Sold to Cloudflare, $57.4 million", M), ("de9-ms-falpass26", "fal is loaded more often", B), ("de9-ms-replicatequiet26", "Last entry in the change log", B)]


def timeline():
    column_timeline("svg/lost-timeline.svg", "Three good years, then two quiet ones", "Green: growth. Blue: product. Orange: money. Red: the lead is gone.", "Timeline of Replicate from November 2020 to April 2026.", TIMELINE, "Source: data/milestones.csv and data/deals.csv, with a link for each date, 2020 to 2026, grades A to E.")


def downloads():
    q = [r for r in calc("npm_downloads.csv") if "2023-01" <= r["month"] <= "2026-12"]; x = [int(r["month"][:4]) + (int(r["month"][5:]) - 1) / 12 for r in q]; a = [int(r["replicate_client"]) / 1e6 for r in q]; b = [int(r["fal_clients"]) / 1e6 for r in q]; cross = next(i for i in range(len(q)) if b[i] > a[i])
    fig, ax = K.figure("fal passed four months after the sale, and Replicate kept growing", "Monthly downloads of the client programs, in millions. Each step up multiplies", h=4.1, left=.11, right=.87, top=.82, bottom=.15); ax.plot(x, a, color=N, lw=2.6); ax.plot(x, b, color=M, lw=2.6); ax.set_yscale("log"); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_yticks([.01, .1, 1, 10], ["10,000", "100,000", "1 million", "10 million"]); ax.set_ylim(.003, 20)
    ax.text(x[-1] + .05, a[-1], f"Replicate\n{a[-1]:.1f} million", va="center", fontsize=10.5, fontweight="bold"); ax.text(x[-1] + .05, b[-1], f"fal\n{b[-1]:.1f} million", va="center", fontsize=10.5, fontweight="bold"); sale = 2025 + 11 / 12
    ax.axvline(sale, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.text(sale - .04, .0045, "Replicate is sold", ha="right", fontsize=10, color=C.INK2); ax.scatter([x[cross]], [b[cross]], s=95, color=B, zorder=4, edgecolors="white"); ax.annotate("March 2026", (x[cross], b[cross]), xytext=(10, -16), textcoords="offset points", fontsize=10.5, fontweight="bold")
    if q[cross]["month"] != "2026-03": raise SystemExit("npm_downloads.csv: the lines cross in another month")
    ax.set_xticks([2023, 2024, 2025, 2026], ["2023", "2024", "2025", "2026"]); ax.set_xlim(2023, 2027)
    K.save(fig, "charts/lost-downloads.svg", "Source: npm, the package store for JavaScript, January 2023 to December 2026, data/calc/npm_downloads.csv, grade A. Machines count as well as people.", "Monthly downloads of the client programs of Replicate and fal", f"December 2023: {a[11]:.3f} and {b[11]:.3f} million; December 2026: {a[-1]:.2f} and {b[-1]:.2f} million")


def price():
    q = {r["provider"]: float(r["usd_per_gpu_hour"]) for r in K.rows("gpu_prices.csv") if r["gpu"].replace("NVIDIA ", "") == "A100 80GB" and r["gpu_price_id"] in ("di8-gpu-a100", "md8-gpu-modal-a100-80gb", "md8-gpu-replicate-a100", "fal8-gpu-rw-05")}; items = [(k + (", since August 2023" if k == "Replicate" else ""), v, M if k == "Replicate" else N, f"${v:.2f}") for k, v in sorted(q.items(), key=lambda t: -t[1])]
    Z.bars("charts/lost-price.svg", "One price has not moved for forty months", "Dollars for an hour of one A100 with 80 gigabytes, December 2026", items, "Source: price lists of 30 and 31 December 2026, data/gpu_prices.csv, grade B. Modal charges the processor on top. Replicate asked $11.52 before August 2023.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.29)


def sale():
    items = [(r["label"], float(r["value"]), c, f"${float(r['value']):g}M") for r, c in zip(Z.facts("replicate", "sale"), (C.WAIT, N, M))]
    Z.bars("charts/lost-sale.svg", "Sold for what had been put in", "Millions of dollars, Replicate, 2021 to 2025", items, "Source: Form D of July 2023 and Cloudflare's annual report for 2025 (grade A); first rounds and last value by press (grade E).", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.2)


def models():
    rows = [("What is sold", "", [("every model from anybody", "", N), ("chosen models for pictures and clips", "", M)]), ("Who tunes it", "", [("whoever packed the model", "", N), ("fal's own engineers", "", M)]), ("When nobody calls", "", [("packed models sleep", "official models stay awake since 2025", N), ("not stated for each model", "", None)]), ("Engine", "", [("none of its own", "", N), ("one of its own, private", "", M)]), ("Text models", "", [("sold them, tuned them until 2024", "", N), ("refused them", "", M)])]
    Z.grid("svg/lost-models.svg", "Breadth against depth", "Two answers to the same boom", "; ".join(f"{a}: Replicate {p[0][0]}, fal {p[1][0]}" for a, _, p in rows), ("Replicate", "fal"), rows, "Source: our reading of both firms' posts, documents and talks, 2023 to 2026.", first=170)


if __name__ == "__main__":
    timeline(); downloads(); price(); sale(); models()
