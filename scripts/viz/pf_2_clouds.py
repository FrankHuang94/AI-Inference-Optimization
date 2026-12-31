"""Pictures for short profiles 4.4.2, large clouds and GPU clouds. Data: data/calc/profile_facts.csv, h200_hour.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def hour():
    q = [r for r in calc("h200_hour.csv") if r["usd_per_h200_hour"]]; items = [(r["seller"].replace("Google Gemini platform", "Google Cloud"), float(r["usd_per_h200_hour"]), M, f"${float(r['usd_per_h200_hour']):.2f}") for r in q]
    Z.bars("charts/clouds-hour.svg", "One chip-hour with serving software costs from $4.47 to $12.00", "One NVIDIA H200 for one hour, model server run by the seller, list prices", items,
           "Source: price pages of the sellers, 29 to 31 December 2026, grade B; Nebius from the press, grade E. Without discounts. Processor and memory of the machines differ.", "; ".join(f"{a} {v:.2f} dollars" for a, v, *_ in items), left=.3)


def aws():
    q = Z.facts("aws", "lag"); items = [(r["label"], float(r["value"]), B if "still not" in r["unit"] else G, f"not there after {r['value']} days" if "still not" in r["unit"] else f"{r['value']} days") for r in q]
    Z.bars("charts/clouds-aws.svg", "Some open models reach Bedrock in days, others never", "Days from the first sale at the marketplace OpenRouter to Amazon Bedrock, in the order of release", items,
           "Source: AWS announcements and model cards; first listing at OpenRouter; our count on 31 December 2026, grade B. GLM 5.1, 5.2 and 5.3-Flash and Kimi K2.6 and K2.7 never came either.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.33, xmax=310)


def google():
    r = next(r for r in Z.facts("google_cloud", "gateway") if "cache" in r["label"]); a, b = r["value"].split(";")
    Z.columns("charts/clouds-google.svg", "Twice as much text is found again", "Part of each prompt already in the cache on Google's own model platform, percent", [("before the open router", float(a), C.WAIT, f"{a}%"), ("with the open router", float(b), G, f"{b}%")],
              "Source: Google Cloud, 20 October 2026, about its own service, grade D. Model, chip and period are not stated.", f"Before {a} percent, after {b} percent", h=3.1)


def microsoft():
    q = Z.facts("microsoft", "outages"); items = [(r["label"][0].upper() + r["label"][1:], float(r["value"]), B, f"{float(r['value']):g} hours") for r in q]
    Z.bars("charts/clouds-microsoft.svg", "Software settings, not chips, stopped the service", "Length of the three outages of Azure's model service in 2026 that have a public review", items,
           "Source: Microsoft, post-incident reviews 8GCS-858, LYXT-C1Z and 7QL5-Z50, grade A.", "; ".join(f"{a}: {v:g} hours" for a, v, *_ in items), left=.52)


def nebius():
    q = [r for r in Z.facts("nebius", "deals") if "all three" not in r["label"]]; H = 3.5; fig, ax = K.figure("Nebius paid for people and hopes, not for programs", "Two purchases and one license with a team (Clarifai), 2026, million dollars. Orange: price. Blue: technology in it", h=H, left=.05, right=.97, top=.75, bottom=.17); alt = []
    for i, r in enumerate(q):
        a, b = (float(x) for x in r["value"].split(";")); ax.bar(i - .2, a, width=.36, color=M); ax.bar(i + .2, b, width=.36, color=N); ax.text(i - .2, a + 6, f"{a:g}", ha="center", fontweight="bold"); ax.text(i + .2, b + 6, f"{b:g}", ha="center", fontweight="bold"); alt.append(f"{r['label'].split(':')[0]}: price {a:g}, technology {b:g}")
    ax.set_xticks(range(len(q)), [r["label"].split(":")[0] for r in q]); ax.set_yticks([]); ax.set_ylim(0, 390); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/clouds-nebius.svg", "Source: Nebius, accounts to 30 September 2026, note 3, grade A. Most of the rest is goodwill. Another $549 million for Eigen AI counts as pay for staff who stay.", "Price and technology in three deals by Nebius", "; ".join(alt))


def coreweave():
    d = {r["label"]: r["value"] for r in Z.facts("coreweave", "tools")}; day = lambda k: K.MONTH(d[k][:7])
    Z.strip("svg/clouds-coreweave.svg", "Two bought tools, one door", "How CoreWeave put software in front of its chips. Violet: purchase. Red: ended. Blue: product", "; ".join(f"{k}: {v}" for k, v in d.items()),
            [(day("Weights & Biases bought"), "Buys Weights & Biases, the workbench of many model builders", X), (day("OpenPipe announced"), "Buys OpenPipe, a tool for tuning models", X), (day("OpenPipe stops serving models"), "OpenPipe's own service ends", B), (day("one name for all: CoreWeave Forge"), "One name for all tools and the service for models: Forge", N)],
            "Source: CoreWeave, annual report for 2025 and posts, May 2025 to September 2026.")


def digitalocean():
    q = Z.facts("digitalocean", "spill"); items = [(r["label"].replace(" (1 to 30)", "").replace(" (24 to 30 December)", ", December"), float(r["value"]), N, f"{float(r['value']):.3f}") for r in q]
    Z.columns("charts/clouds-digitalocean.svg", "Since November less spills over to the marketplace", "Trillion tokens a day that DigitalOcean answered for OpenRouter in 2026", items,
              "Source: OpenRouter, page of the seller, read on 31 December 2026, grade B.", "; ".join(f"{a} {t}" for a, _, _, t in items), h=3.3)


if __name__ == "__main__":
    hour(); aws(); google(); microsoft(); nebius(); coreweave(); digitalocean()
