"""Pictures for page 4.8, Deals. Data: data/deals.csv, data/calc/deal_accounts.csv, deal_results.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, usd, esc
from svgkit import SVG

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
short = lambda m: f"\\${m / 1000:.1f}B" if m >= 1000 else f"\\${m:.0f}M"                 # one decimal is enough here
NAME = {"deal_nvidia_groq": "Groq (license), NVIDIA", "e01-deal-google-characterai-filing": "Character.AI (license), Google", "deal_nebius_clarifai": "Clarifai (license), Nebius", "deal_nebius_eigen": "Eigen AI, Nebius", "h8-deal-nebius-tavily26": "Tavily, Nebius", "deal_qualcomm_modular": "Modular, Qualcomm",
        "deal_cloudflare_replicate": "Replicate, Cloudflare", "deal_rubrik_predibase": "Predibase, Rubrik", "deal_coreweave_wandb": "Weights & Biases, CoreWeave", "md8-deal-digitalocean-paperspace": "Paperspace, DigitalOcean", "e04-deal-spacex-cursor": "Cursor, SpaceX", "c319-6-deal-silo": "Silo AI, AMD",
        "h8-deal-elastic-jina25": "Jina AI, Elastic", "l311-deal-panw-portkey": "Portkey, Palo Alto Networks", "tm8-deal-astera-pliops": "Pliops assets, Astera Labs"}


def accounts():
    f = lambda v: float(v or 0); q = []
    for r in calc("deal_accounts.csv"):
        t, o, g = f(r["technology_usd_m"]), f(r["other_intangibles_usd_m"]), f(r["goodwill_usd_m"])
        if r["deal_id"] not in NAME or not g:
            continue
        if r["deal_id"] in ("deal_qualcomm_modular", "c319-6-deal-silo", "e01-deal-google-characterai-filing"):
            t, o = o, 0                                                       # these filings print one sum for technology and all other intangible assets
        s = t + o + g; q.append((100 * t / s, 100 * o / s, 100 * g / s, NAME[r["deal_id"]], f(r["price_usd_m"])))
    q.sort(); n = len(q); H = 1.9 + .4 * n; fig, ax = K.figure("Buyers pay for people and hopes. Technology is the small part", "What the buyer's books show for the price: technology, other named assets, and goodwill, which is the rest", h=H, left=.34, bottom=.6 / H, right=.9, top=1 - 1.25 / H); alt = []
    for i, (t, o, g, name, p) in enumerate(q):
        ax.barh(i, t, height=.6, color=N); ax.barh(i, o, left=t, height=.6, color=C.TINT[N], edgecolor=N, lw=.6); ax.barh(i, g, left=t + o, height=.6, color=C.WAIT)
        ax.text(101, i, f"{t:.0f}%", va="center", fontweight="bold", fontsize=10.3, color=C.INK); alt.append(f"{name}: technology {t:.0f}%, goodwill {g:.0f}% of {short(p)}")
    ax.set_yticks(range(n), [f"{q_[3]}, {short(q_[4])}" for q_ in q], fontsize=9.8); ax.set_xticks([]); ax.set_xlim(0, 100); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]; ax.set_ylim(-.6, n - .4)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, fc=c, ec=e, lw=.6, label=t) for t, c, e in (("technology (share at the right)", N, N), ("customers, brand and other named assets", C.TINT[N], N), ("goodwill", C.WAIT, C.WAIT))], loc="upper left", bbox_to_anchor=(.02, 1 - .78 / H), ncols=3, fontsize=10, handlelength=1.1)
    K.save(fig, "charts/deals-accounts.svg", "Source: annual and quarterly reports of the buyers, 2023 to 2026, data/calc/deal_accounts.csv, grade A. For Modular, Silo AI and Character.AI the filing prints one sum for all named assets; it is shown as technology. Pay for staff who must stay is booked apart and is not in the picture.",
           "Technology and goodwill in fifteen deals", "; ".join(reversed(alt)))


if __name__ == "__main__":
    accounts()
