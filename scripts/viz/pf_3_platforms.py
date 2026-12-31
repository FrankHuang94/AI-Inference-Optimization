"""Pictures for short profiles 4.4.3: FriendliAI, Novita AI, Cloudflare, Hugging Face, Runpod, Vercel. Data: data/calc/profile_facts.csv, openrouter_sellers.csv."""
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
day = lambda d: f"{date.fromisoformat(d).day} {date.fromisoformat(d):%b %Y}"
two = lambda s: [float(x) for x in s.split(";")]


def friendli():
    a, b = two(Z.facts("friendliai", "engine")[0]["value"]); items = [("vLLM", a, C.WAIT, f"{a:.0f}"), ("Friendli's own engine", b, N, f"{b:.0f}")]
    Z.bars("charts/plat-friendli.svg", "The inventor's engine against the free one, in the inventor's own test", "Tokens a second for each request at the same total output, model GLM-5.3-Flash, agents, four B200 each", items, "Source: FriendliAI, 29 October 2026, own test, grade D. Version and settings of vLLM, number format and lengths are not named.", "; ".join(f"{x}: {t}" for x, _, _, t in items), left=.24)


def novita():
    r = next(q for q in calc("openrouter_sellers.csv") if q["seller"] == "Novita"); items = [("last 90 days", float(r["tokens_t_90d"]), N, f"{float(r['tokens_t_90d']):.1f} trillion"), ("last 30 days", float(r["tokens_t_30d"]), N, f"{float(r['tokens_t_30d']):.2f} trillion"), ("last 7 days", float(r["tokens_t_7d_to_2026-12-29"]), N, "none")]
    Z.bars("charts/plat-novita.svg", "From one of the large sellers to none", "Tokens that Novita sold on the marketplace OpenRouter, counted back from 29 December 2026", items, "Source: OpenRouter, daily figures of all sellers, our sums, grade A. Its own shop and other marketplaces are not in the count.", "; ".join(f"{x}: {t}" for x, _, _, t in items), left=.18)


def cloudflare():
    text = [("Own engine Infire replaces vLLM", "for one model", N), ("GLM 5.3 runs on SGLang", "a leak of 155 answers is told", B), ("Infire is given away", "new models will not run on it", G), ("DeepSeek V4.1 Flash runs on vLLM", "with traffic control of its own", N)]
    items = [(day(r["value"]), f"{a}: {b}", c) for r, (a, b, c) in zip(Z.facts("cloudflare", "engines"), text)]
    Z.strip("svg/plat-cloudflare.svg", "Sixteen months with an engine of its own", "What ran the models on Cloudflare's network. Blue: engine. Green: opened to all. Red: trouble", "; ".join(f"{d}: {a}" for d, a, _ in items), items, "Source: posts on Cloudflare's blog, 27 August 2025 to 23 December 2026.")


def huggingface():
    text = [("Own engine TGI gets only repairs", "users are sent to vLLM", B), ("Team of llama.cpp joins", "an engine for small machines", X), ("Break-in is told", "by agents of an OpenAI test", B), ("Sale to NVIDIA is signed", "not closed", X), ("Router goes to OpenRouter", "", X), ("Brussels takes the case", "must allow the sale first", C.WAIT)]
    items = [(day(r["value"]), f"{a}: {b}" if b else a, c) for r, (a, b, c) in zip(Z.facts("hugging_face", "year"), text)]
    Z.strip("svg/plat-huggingface.svg", "A year of letting go", "Hugging Face, December 2025 to December 2026. Red: dropped or trouble. Violet: another party", "; ".join(f"{d}: {a}" for d, a, _ in items), items, "Source: rows in data/milestones.csv and data/calc/profile_facts.csv, with a link for each date.")


def runpod():
    q = {r["label"]: r["value"] for r in Z.facts("runpod", "starts")}; lo, hi = two(q["First start of a new endpoint, small chip"]); got, of = two(q["Requests that got such a start"])
    items = [("advertised: a paused program wakes up", float(q["Advertised: a paused program wakes up"]), G, "0.2"), ("full start, model on a network disk", float(q["Full start, weights on a network disk"]), N, "68"), ("full start, model downloaded", float(q["Full start, weights downloaded"]), N, "98"), ("new address, small chip", hi, N, f"{lo:.0f} to {hi:.0f}"), ("new address, H100", float(q["First start of a new endpoint, H100"]), N, "591")]
    Z.dots("charts/plat-runpod.svg", f"Five ways to start, one advertised. {got:.0f} of {of:.0f} requests got it", "Seconds until a program answers. Each line to the right is ten times as long", [(a, ([(lo, c, "o", "")] if v == hi else []) + [(v, c, "o", t)]) for a, v, c, t in items], "Source: Runpod, price page of 31 December 2026 and own tests of 24 November 2026 (Qwen2.5-7B, vLLM 0.33.0, RTX 4090 unless noted), grade C.", "; ".join(f"{x}: {t}" for x, _, _, t in items), left=.36, log=True, ticks=[1, 10, 100], fmt="{:g} s")


def vercel():
    lab = {"Open-weight models, share of tokens": "open models, of the words", "Anthropic, share of spending": "Anthropic, of the money", "OpenAI, share of spending": "OpenAI, of the money", "Google, share of spending": "Google, of the money", "Z.ai and Moonshot, share of spending": "Z.ai and Moonshot, of the money"}; lines = []
    for r in Z.facts("vercel", "shares"):
        a, b = two(r["value"]); lines.append((lab[r["label"]], [(a, C.WAIT, "o", f"{'under ' if 'Z.ai' in r['label'] else ''}{a:.0f}%"), (b, N if b > a else B, "s", f"{b:.0f}%")]))
    Z.dots("charts/plat-vercel.svg", "In eleven months open models went from 7% to 62% of the words", "Vercel's gateway: share of tokens (first line) and of spending (the others)", lines, "Source: Vercel, The state of production AI in 2026, December 2026, its own gateway, grade C.", "; ".join(f"{a}: {p[0][3]} to {p[1][3]}" for a, p in lines), left=.3, ticks=[0, 20, 40, 60, 80], fmt="{:g}%", legend=[(C.WAIT, "o", "December 2025"), (N, "s", "November 2026, more"), (B, "s", "November 2026, less")])


if __name__ == "__main__":
    friendli(); novita(); cloudflare(); huggingface(); runpod(); vercel()
