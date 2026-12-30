"""Case 2.19.5: what do cached tokens really cost the buyer, and when does paying to store them pay back? List prices from data/prices.csv."""
import csv
from pathlib import Path

P = {r["price_id"]: r for r in csv.DictReader((Path(__file__).resolve().parents[2] / "data/prices.csv").open())}
MENU = {"GPT-6.2 Sol, Claude Sonnet 5.6": ("w-pr-oa-02", 1.25), "GLM-5.4 at Z.ai": ("w-pr-zp-01", 1), "Grok 4.7": ("w-pr-xa-01", 1), "Kimi K3.1 Pro": ("w-pr-ms-01", 1), "DeepSeek V4.1 Flash, peak": ("w-pr-ds-01", 1)}      # price row; what new text costs when it is stored, as a multiple of the input price
OPENAI = [("gpt-4o, October 2024", "e05-pr-oa-4o", 1), ("gpt-4.1, April 2025", "e05-pr-oa-41", 1), ("gpt-5.1, November 2025", "e05-pr-oa-51", 1), ("gpt-5.6, July 2026", "e05-pr-oa-56sol", 1.25), ("gpt-6.1 and 6.2 Sol, September 2026 on", "w-pr-oa-02", 1.25)]
PLANS = [("Stored for 5 or 30 minutes", 1.25, .05), ("Anthropic, one hour", 2.0, .05), ("Moonshot, one hour", 2.0, .10), ("OpenAI, 12 hours", 2.5, .05)]      # write and read price as multiples of the input price
HOST = [("DeepSeek V4.1 Flash", 1_313_954, .003), ("DeepSeek V4 Pro", 143_775, .022), ("GLM-5.4", 24_339, .26), ("Kimi K3.1 Pro", 87_079, .20)]      # tokens a second for each chip in replays of coding agents, 96% to 97% cached (InferenceX); asked price of a cached million
CHIP_HOUR = 4.52                                                                       # dollars, a 36-month contract price from a filing


def share(i):
    return float(P[i]["cached_input_usd_per_mtok"]) / float(P[i]["input_usd_per_mtok"])


def effective(i, write, hit):
    """Dollars for a million input tokens if a share `hit` comes from the cache and the rest is new and stored."""
    a, c = float(P[i]["input_usd_per_mtok"]), float(P[i]["cached_input_usd_per_mtok"])
    return hit * c + (1 - hit) * a * write


def reads(write, read):
    """Uses after the first that pay back the surcharge for storing."""
    return (write - 1) / (1 - read)


def machine(tokens, hour=CHIP_HOUR):
    return hour / (tokens * 3600 / 1e6)


if __name__ == "__main__":
    for n, (i, w) in MENU.items():
        print(n, f"{share(i):.1%}", [round(effective(i, w, h), 2) for h in (0, .5, .84, .95, .98)])
    for n, i, w in OPENAI:
        a = float(P[i]["input_usd_per_mtok"]); print(n, f"cached at {share(i):.0%}; at 95% hits {effective(i, w, .95) / a:.1%} of the input price; with no hits {w:.0%}")
    for n, w, r in PLANS:
        print(n, round(reads(w, r), 2))
    for n, t, p in HOST:
        print(n, f"machine ${machine(t):.4f} a million, asked ${p}, {p / machine(t):.1f} times; at $15.79 an hour ${machine(t, 15.79):.4f}")
    a, b = .015 / 69_120, .20 / 16_896      # cached price of a million tokens, divided by gigabytes at one byte for each stored number; data/attention_designs.csv
    print(f"for each gigabyte: MiniMax M3.1 Flash ${1000 * a:.5f}, Kimi K3.1 Pro ${1000 * b:.4f}, {b / a:.0f} times apart")
    print("one hour against five minutes, both stored: a longer pause must be survived", round((2 - 1.25) / (1.25 - .05), 2), "times")
