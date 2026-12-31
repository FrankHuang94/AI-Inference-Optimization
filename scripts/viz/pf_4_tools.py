"""Pictures for short profiles 4.4.4: E2B, Daytona, LiteLLM, Ollama, LM Studio. Data: data/calc/profile_facts.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from timeline import when

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def e2b():
    num = lambda v: sum(float(x) for x in v.split(" to ")) / len(v.split(" to ")); q = Z.facts("e2b", "billions"); items = [(r["label"].replace(" rooms", ""), num(r["value"]), N, f"{r['value']} month{'s' if r['value'] != '1' else ''}") for r in q]
    Z.columns("charts/tools-e2b.svg", "The first billion took three years, the third a month", "Months for each billion rooms that E2B started", items, "Source: E2B's posts and release, June to November 2026, grade D; the last count from the press, grade E. Rooms started, not rooms paid for.", "; ".join(f"{a}: {t}" for a, _, _, t in items), h=3.3)


def daytona():
    lab = {"flaw in Linux (Copy Fail) reachable from a room; machines patched in 12 hours": ("Linux flaw reachable from a room; repaired in 12 hours", B), "source closed": ("Source code closed", C.INK2), "virtual machines on request": ("Virtual machines on request", N), "outside testers get full rights on eight machines": ("Testers get full rights on eight machines", B),
           "version 2: a kernel for each Linux room": ("An operating system of its own for each Linux room", G), "break-in: data of about 600 organizations read": ("Break-in: data of about 600 customers read", B)}
    q = Z.facts("daytona", "wall"); Z.strip("svg/tools-daytona.svg", "Seven months in which the wall had to change", "Daytona in 2026. Red: trouble. Blue and green: steps to the new wall. Dark: the source code.", "; ".join(f"{r['value']}: {r['label']}" for r in q), [(when(r["value"]).replace(" 2026", ""), *lab[r["label"]]) for r in q],
                "Source: Daytona's posts and notices of trouble; CodeAnt AI, December 2026.", note="No source connects the test of September with the break-in of November.")


def litellm():
    q = {r["label"]: r["value"] for r in Z.facts("litellm", "october_attack")}; t = lambda k: when(q[k][:10]).replace(" 2026", ""); c = lambda k: q[k][11:]
    a, b, p, r, o = "Administrator's key in a public file", "Key used by the attacker", "Poisoned package 1.107.0 on PyPI", "An outsider reports it", "Off PyPI"
    Z.strip("svg/tools-litellm.svg", "One forgotten key, 136 days later", "The attack on LiteLLM of October 2026. Red: trouble. Green: solved", "; ".join(f"{k}: {v}" for k, v in q.items()), [(t(a), "A key with full rights lands in a public file. Noticed after hours, not withdrawn", B), (t(b), "An attacker uses the key", B), (f"{t(p)}, {c(p)}", "The official package carries malware", B), (f"{t(r)}, {c(r)}", "An outsider reports it", C.WAIT), (f"{t(o)}, {c(o)}", "Package removed after 103 minutes", G)],
            "Source: LiteLLM, report of 23 October 2026, grade C. Times in UTC.")


def ollama():
    q = Z.facts("ollama", "borrowed_engine"); items = [(K.MONTH(r["label"][-7:]).split()[0], float(r["value"]), N) for r in q]
    Z.columns("charts/tools-ollama.svg", "Ollama takes a new version of llama.cpp several times a month", "Changes of the version of the borrowed engine, by month of 2026", items, "Source: git history of Ollama, file with the version of llama.cpp, 29 May to 23 December 2026, our count, grade A.", "; ".join(f"{a} {v:g}" for a, v, _ in items), h=3.3)


def lmstudio():
    q = [r for r in Z.facts("lm_studio", "wrapper") if "percent" in r["unit"]]; items = [("llama.cpp alone", 100, C.WAIT, "100%")] + [(r["label"].replace(" on a server chip", "").replace("small", "LM Studio, small").replace("middle", "LM Studio, middle").replace("large", "LM Studio, large").replace(", guessing ahead,", ", guessing ahead"), float(r["value"]), N, f"{r['value']}%") for r in q]
    Z.bars("charts/tools-lmstudio.svg", "The comfortable program is slower than the bare engine", "Writing speed on one NVIDIA L40S, same model file, llama.cpp alone = 100%", items, "Source: Mozilla.ai, 17 September 2026, grade B: 2,048 tokens read, 64 written, one user. The testers make a rival program.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.42)


if __name__ == "__main__":
    e2b(); daytona(); litellm(); ollama(); lmstudio()
