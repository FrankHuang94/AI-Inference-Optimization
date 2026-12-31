"""Pictures for short profiles 4.4.5: Runware, WaveSpeedAI, Decart, Deepgram, ElevenLabs. Data: data/calc/profile_facts.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import esc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def runware():
    q = {r["label"]: float(r["value"]) for r in Z.facts("runware", "pods")}; items = [("Goal for 2027", q["goal for 2027"], C.WAIT, "1,000"), ("Sites in talks", q["sites in talks"], C.WAIT), ("To be assembled by the end of 2026", q["built by the end of 2026"], N)]
    Z.bars("charts/voice-runware.svg", "The goal for 2027 is 24 times the plan for 2026", "Computing centers in containers, one megawatt each, in megawatts", items, "Source: Runware, posts of 4 August and 30 October 2026, grade D. On 31 December one of seven regions on its map was live.", "; ".join(f"{a} {v:g}" for a, v, *_ in items), left=.32)


def wavespeed():
    q = Z.facts("wavespeedai", "h3_price"); lab = {"passed on to the maker": "Passed on to the maker", "own engine, list price": "On its own engine, list price", "own engine, standing sale": "On its own engine, on sale"}; items = [(lab[r["label"]], float(r["value"]), C.WAIT if "passed" in r["label"] else M, f"{r['value']} cents") for r in q]
    Z.bars("charts/voice-wavespeed.svg", "One model, three prices in one shop", "One second of video by MiniMax H3, 768 lines, at WaveSpeedAI", items, "Source: WaveSpeedAI, 31 December 2026, grade B.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.32)


def decart():
    q = Z.facts("decart", "sale"); items = [(r["label"][0].upper() + r["label"][1:], float(r["value"]), C.WAIT if "whole" in r["label"] else M, f"about ${float(r['value']):g} billion") for r in q]
    Z.bars("charts/voice-decart.svg", "The part is to cost more than the whole", "Value of Decart in 2026, by the press", items, "Source: Bloomberg and others, May and November 2026, relayed, grade E. The sale to Amazon is not closed. A part of the price is pay for people who stay five years.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.4, xmax=9.5)


def deepgram():
    q = Z.facts("deepgram", "call_minute"); tot = sum(float(r["value"]) for r in q); col = {"language models": C.INK2, "machines and phone line": C.WAIT, "voice (ElevenLabs)": "#8a8a8a", "listening (Deepgram)": M, "second transcript for checks (AssemblyAI)": C.TINT[M]}
    Z.share("charts/voice-deepgram.svg", "A machine on the phone: listening is 1.5% of the bill", f"Cents for one minute of a call, {tot:.0f} in all", [("One minute", [(r["label"].replace("second transcript for checks (AssemblyAI)", "check").replace("machines and", "machines,") + (f": {r['value']}" if float(r["value"]) < 1 else ""), float(r["value"]), col[r["label"]]) for r in q])],
            "Source: Meduzzen, a software firm, about an agent that it built for a client, 13 April 2026, grade C.", "; ".join(f"{r['label']} {r['value']} cents" for r in q), left=.12)


def elevenlabs():
    q = Z.facts("elevenlabs", "delay"); lines = []
    for r in q:
        a, b, c = (float(x) for x in r["value"].split(";")); lines.append((r["label"], [(a, N, "o", f"{a:g}")] + ([(b, N, "o", f"{b:g}")] if b != a else []) + [(c, B, "D", f"{c:g}")]))
    Z.dots("charts/voice-elevenlabs.svg", "Measured from outside, the first sound takes longer than advertised", "Milliseconds until the first sound", lines, "Source: ElevenLabs, price page and documentation of December 2026; Artificial Analysis, 31 December 2026, grade B, mean of 12 requests a day for 7 days. The firm's own figures leave out the network.",
           "; ".join(f"{r['label']}: own figures {r['value'].split(';')[0]} to {r['value'].split(';')[1]}, measured {r['value'].split(';')[2]} milliseconds" for r in q), left=.2, legend=[(N, "o", "the firm's own figure"), (B, "D", "measured from outside")])


if __name__ == "__main__":
    runware(); wavespeed(); decart(); deepgram(); elevenlabs()
