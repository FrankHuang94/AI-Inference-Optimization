"""Pictures for the Red Hat deep dive. Data: milestones, deals; data/calc/profile_facts.csv, support_prices.csv, vllm_holes_redhat.csv, vllm_by_company.csv, mlperf_redhat_rivals.csv, advantage_scores.csv."""
import sys
from pathlib import Path
from statistics import median
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
from timeline import column_timeline

ME = "red_hat"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
price = lambda offer, way: next(float(r["usd_per_chip_hour"]) for r in Q.calc("support_prices.csv") if r["offer"].startswith(offer) and r["way"] == way)


def doors():
    Q.doors("svg/redhat-doors.svg", "Care by the chip, by the server or by the token", "Prices of resellers and clouds, December 2026", [
        ("Red Hat AI Inference", "vLLM and llm-d as tested containers", "$2,506 a chip and year", "Linux or Kubernetes extra"),
        ("RHEL AI", "Linux with the engine inside", "$0.40 an hour", "Server with 8 chips, at AWS"),
        ("Red Hat AI Enterprise", "The whole platform for one server", "$5.94 an hour", "Server with 8 chips, at AWS"),
        ("On IBM Cloud", "Eight chat models by the token", "$0.10 and $0.45", "Gpt-oss-120b, read and written")],
        "Source: Red Hat guide of 13 July 2026; CDW, AWS Marketplace and IBM Cloud, 30 and 31 December 2026.")


def stack():
    Q.stack("svg/redhat-stack.svg", "Nothing closed was found in Red Hat's own layers", "Parts of Red Hat AI 3.6, December 2026", "The customer's own data center, or a cloud",
            [("Platform", "around the engine", X, [("OpenShift AI", "models, users, quotas"), ("Gateway", "one door for all models"), ("OpenShell", "cage for agents, preview")]),
             ("Fleet", "many servers", N, [("llm-d", "with Google, IBM, NVIDIA"), ("KServe", "starts and changes models")]),
             ("Engine", "computes", G, [("vLLM", "tested, repaired, frozen"), ("LLM Compressor", "fewer bits"), ("Speculators", "guessers")]),
             ("Base", "sold by subscription", M, [("Red Hat Linux", "or another Linux"), ("OpenShift", "Red Hat's Kubernetes"), ("NVIDIA, AMD programs", "partly closed")])],
            "Source: Red Hat documentation, slides of the third quarter of 2026 and package index, December 2026.", "Platform: OpenShift AI, gateway, OpenShell. Fleet: llm-d, KServe. Engine: vLLM, LLM Compressor, Speculators. Base: Red Hat Linux, OpenShift, programs of the chip makers.")


def time():
    t = {"Free vLLM": "14 days", "Red Hat, a normal version": "7 months", "NVIDIA, production branch": "9 months", "Red Hat, a chosen version": "18 months"}; items = [(r["label"], float(r["value"]), C.WAIT if "Free" in r["label"] else G if "NVIDIA" in r["label"] else N, t[r["label"]]) for r in Z.facts(ME, "life")]
    Z.bars("charts/redhat-time.svg", "What Red Hat sells is time", "How long one version of vLLM gets repairs", items, "Source: rules of Red Hat and NVIDIA; release dates of vLLM in 2026 (middle, our count). For free vLLM: until the next version. We found no repair of an old one after that.", "; ".join(f"{a}: {b}" for a, _, _, b in items), left=.28)


def repairs():
    d = sorted(int(r["days_public_to_red_hat"]) for r in Q.calc("vllm_holes_redhat.csv") if r["days_public_to_red_hat"]); m = median(d); H = 3.0; fig, ax = K.figure("Forty days in the middle, from the publication of a hole to the repair", "Each dot is one security hole in vLLM that Red Hat rates as important or critical", h=H, left=.04, right=.97, top=.72, bottom=.26); seen = {}
    for x in d:
        b = round(x / 2.4); j = seen.get(b, 0); seen[b] = j + 1; ax.scatter([x], [j], s=70, color=N if x <= m else B, edgecolors="white", linewidths=1, zorder=3)
    ax.axvline(m, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(m + 1.2, max(seen.values()) - .1, f"middle: {m:.0f} days", fontsize=10.5, fontweight="bold"); ax.set_ylim(-.6, max(seen.values()) + .4); ax.set_xlim(0, 115); ax.set_yticks([]); ax.set_xticks([0, 20, 40, 60, 80, 100], ["0 days"] + [str(x) for x in (20, 40, 60, 80, 100)]); ax.spines["left"].set_visible(False); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/redhat-repairs.svg", f"Source: Red Hat's security database and container catalog, August 2025 to December 2026, {len(d)} repaired holes of 52, our count, grade A.", "Days until Red Hat repaired security holes in vLLM", f"{len(d)} holes, {d[0]} to {d[-1]} days, middle {m:.0f}")


def share():
    q = [r for r in Q.calc("vllm_by_company.csv") if r["half"] in ("2025 H1", "2025 H2", "2026 H1", "2026 H2")]; halves = ["2025 H1", "2025 H2", "2026 H1", "2026 H2"]; fig, ax = K.figure("From the most changes in vLLM to the fourth place", "Share of all changes, by person, in percent", h=3.9, left=.06, right=.82, top=.8, bottom=.17); desc = []
    for co, col in (("Red Hat", B), ("Inferact", X), ("AMD", M), ("NVIDIA", G)):
        v = [float(next(r["by_person_pct"] for r in q if r["half"] == h and r["company"] == co)) for h in halves]; ax.plot(range(4), v, color=col, lw=2.6, marker="o", ms=7, mec="white"); ax.text(3.08, v[-1], f"{co} {v[-1]:.1f}%", va="center", fontsize=10.5, fontweight="bold"); desc.append(f"{co}: " + ", ".join(f"{x:.1f}" for x in v))
        if co == "Red Hat": ax.text(0, v[0] + .9, f"{v[0]:.1f}%", ha="center", fontsize=10.5, fontweight="bold")
    for a, b in (("Red Hat 5", "NVIDIA"), ("Inferact", "AMD")):             # names at the right end must not touch
        lab = sorted((t for t in ax.texts if t.get_text().startswith((a, b))), key=lambda t: t.get_position()[1])
        if abs(lab[0].get_position()[1] - lab[1].get_position()[1]) < 1.6:
            lab[0].set_y(lab[0].get_position()[1] - .6); lab[1].set_y(lab[1].get_position()[1] + .6)
    ax.set_xticks(range(4), ["first half of 2025", "second half", "first half of 2026", "second half"]); ax.set_ylim(0, 21); ax.set_yticks([0, 5, 10, 15, 20], ["0%", "5%", "10%", "15%", "20%"]); ax.set_xlim(-.25, 3.05)
    K.save(fig, "charts/redhat-share.svg", "Source: history of vLLM, 1 January 2025 to 31 December 2026, merges and robots left out, our count, grade A. Intel, third with 5.6%, is not drawn.", "Share of changes to vLLM by company", "; ".join(desc))


def duels():
    q = [r for r in Q.calc("mlperf_redhat_rivals.csv") if r["test"] == "gpt-oss-120b" and r["same_card"] == "yes"]; lab = {"Offline": "all questions ready", "Server": "with time limits"}; H = 3.3; fig, ax = K.figure("Ahead when all questions lie ready, behind or level when people wait", "Work of each chip with Red Hat's vLLM, NVIDIA's engine = 1, model gpt-oss-120b", h=H, left=.33, right=.95, top=.76, bottom=.21); names = []
    for i, r in enumerate(reversed(q)):
        x = float(r["ratio"]); ax.plot([1, x], [i, i], color=C.GRID, lw=5, zorder=1); ax.scatter([x], [i], s=110, color=G if x > 1.02 else B if x < .98 else C.WAIT, zorder=3, edgecolors="white"); ax.text(x + (.012 if x >= 1 else -.012), i, f"{x:.2f}", va="center", ha="left" if x >= 1 else "right", fontweight="bold", fontsize=11); names.append(f"{'B200' if 'B200' in r['card'] and 'GB200' not in r['card'] else 'GB200'}, {lab[r['scenario']]}")
    ax.axvline(1, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.set_yticks(range(len(q)), names); ax.set_xlim(.74, 1.28); ax.set_ylim(-.6, len(q) - .4); ax.set_xticks([.8, .9, 1, 1.1, 1.2]); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}"); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/redhat-duels.svg", "Source: MLPerf Inference 6.0 and 6.1, 2026, Red Hat against Nebius and Crusoe with TensorRT-LLM, our division, grade A. Number formats differ.", "Red Hat's vLLM against NVIDIA's engine in MLPerf", "; ".join(f"{n}: {float(r['ratio']):.2f}" for n, r in zip(names, reversed(q))))


def prices():
    items = [("Red Hat Linux with the engine, by the hour", price("RHEL AI", "by the hour"), N), ("Red Hat AI Inference, by the year", price("Red Hat AI Inference, Premium", "by the year"), N), ("Red Hat AI Enterprise, by the hour", price("Red Hat AI Enterprise", "by the hour"), N), ("NVIDIA AI Enterprise, by the year", price("NVIDIA AI Enterprise", "by the year"), G), ("NVIDIA AI Enterprise, by the hour", price("NVIDIA AI Enterprise", "by the hour"), G)]; items = [(a, v, c, f"${v:.2f}") for a, v, c in items]
    Z.bars("charts/redhat-price.svg", "Care for one chip and one hour costs 5 cents to a dollar", "Dollars for each chip and hour, a year counted as 8,760 hours", items, "Source: AWS Marketplace, CDW and NVIDIA's price list, December 2026, our division, data/calc/support_prices.csv.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.4)


def advantage():
    Q.advantage("charts/red-hat-advantage.svg", ME, "Red Hat", "Trust, money and a voice in open source, but no lead in speed")


TIMELINE = [("rh9-ms-nm-found18", "Neural Magic starts at MIT", N), ("rh9-ms-deepsparse21", "Closed engine for processors", N), ("rh9-ms-nmvllm24", "Closed version of vLLM", N), ("vllm-m15", "Red Hat buys Neural Magic", X), ("vllm-m20", "Inference server on sale; llm-d starts", N), ("c213-ms-deepsparse-eol25", "Old engine ends", B),
            ("rt9-ms-rhgitlab25", "Tells of a break-in at its consulting arm", B), ("rh9-ms-factory26", "One package with NVIDIA", X), ("f35-ms-cncf26", "llm-d goes to a foundation", X), ("rh9-ms-ibmcloud26", "By the token on IBM Cloud", M), ("rt9-ms-rhnpm26", "Malicious code in its public packages", B), ("rh9-ms-eus26", "First version with 18 months of care", N), ("c211-ms-llmd1", "llm-d 1.0", N), ("rh9-ms-rhai36", "Red Hat AI 3.6", N)]


def timeline():
    column_timeline("svg/redhat-timeline.svg", "From a closed engine for processors to care for an open one", "Blue: product. Orange: money or a sale. Violet: another company or a foundation. Red: trouble or an end.", "Timeline of Neural Magic and Red Hat's inference business from 2018 to December 2026.", TIMELINE, "Source: data/milestones.csv, with a link for each date, 2018 to 2026.")


if __name__ == "__main__":
    doors(); stack(); time(); repairs(); share(); duels(); prices(); advantage(); timeline()
