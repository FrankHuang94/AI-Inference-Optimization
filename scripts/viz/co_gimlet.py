"""Pictures for the Gimlet Labs deep dive. Data: milestones, funding, deals; data/calc/profile_facts.csv, muse_spark_fastest.csv, advantage_scores.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
from timeline import column_timeline

ME = "gimlet_labs"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def doors():
    Q.doors("svg/gimlet-doors.svg", "Three ways to buy, and no public price for any of them", "State of 31 December 2026", [
        ("An address for answers", "Models run in Gimlet's own halls", "On request", "The pair of NVIDIA and Cerebras is a private preview"),
        ("Software for your own hall", "Labs and clouds take this form, it says", "By contract", "No price printed"),
        ("Work for a lab", "Fitting models to a new kind of chip", "By contract", "OpenAI for Cerebras chips, by one press report")],
        "Source: company release of 23 March 2026; The Information, May 2026 (grade E); The Register, 16 December 2026.")


def stack():
    Q.stack("svg/gimlet-stack.svg", "Its own part is the conductor. The kernels are NVIDIA's", "Only parts that Gimlet or a supplier has documented", "Customers: labs and clouds, not named by the firm",
            [("Own, closed", "Gimlet's code", N, [("Splitter", "cuts a model, sizes two groups of chips"), ("Conductor", "moves work when the traffic changes"), ("kforge", "agents that write kernels")]),
             ("Open source", "written by others", C.INK2, [("TensorRT-LLM", "NVIDIA's engine kernels, in its own copy"), ("FlashInfer", "attention kernels"), ("MLIR, LLVM", "base of its compiler")]),
             ("Suppliers", "machines and halls", M, [("NVIDIA GB300", "racks that read"), ("Cerebras CS-3", "wafers that write"), ("Rented halls", "four places in job ads")])],
            "Source: github.com/gimletlabs/TensorRT-LLM (branch v1.3.0rc29); posts and job ads, October to December 2026.", "Own: splitter, conductor, kforge. Open source: TensorRT-LLM, FlashInfer, MLIR and LLVM. Suppliers: NVIDIA GB300, Cerebras CS-3, rented halls.")


def kernels():
    q = Z.facts(ME, "kernels"); col = [C.WAIT, N, N, N, G]; items = [(r["label"], float(r["value"]), c, f"{float(r['value']):g} times") for r, c in zip(q, col)]
    Z.bars("charts/gimlet-kernels.svg", "The fairer the comparison, the smaller the gain", "Speed of kernels written by AI, by what they are compared with", items, "Source: Gimlet, 19 November 2026 (first two); KForge paper, 1 June 2026 (last three, one NVIDIA B200, gpt-oss-20b), all grade C. Different kernels and chips above and below.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.45)


def scale():
    names = {"vr200": "NVIDIA Rubin (preview)", "jalapeno": "OpenAI Jalapeno", "gb300": "NVIDIA GB300", "mi355x": "AMD MI355X", "tpuv7": "Google TPU v7", "b200": "NVIDIA B200"}; q = [r for r in Q.calc("muse_spark_fastest.csv") if r["hardware"] in names]; claim = Z.num(ME, "claim", "Gimlet with Cerebras, its claim"); plan = Z.num(ME, "claim", "plan of September 2026")
    items = [("Gimlet with Cerebras, its claim", claim, C.TINT[M], f"up to {claim:,.0f}")] + [(names[r["hardware"]], float(r["median_tokens_s_user"]), N, f"{float(r['median_tokens_s_user']):,.0f}") for r in q]
    Z.bars("charts/gimlet-scale.svg", "The claim on the scale of a public benchmark", "Tokens a second for one user, model Muse Spark Open. Blue: measured in public. Pale: claimed", items, f"Source: InferenceX, fastest runs of December 2026, grade A; Cerebras and Gimlet, 16 December 2026, grade D, conditions not published. The plan of September was up to {plan:,.0f}.", "; ".join(f"{a} {t}" for a, _, _, t in items), left=.34, xmax=1750)


def makers():
    rows = [("NVIDIA", "GB300, B200", [("Service", "private preview", G), ("A manager is quoted", "", G)]), ("Cerebras", "CS-3", [("Service", "private preview", G), ("Praises it, sells the same itself", "", M)]), ("d-Matrix", "Corsair cards", [("Test", "partly calculated", None), ("Joint release, then silence", "", None)]),
            ("Intel", "Gaudi 3, Arc", [("Cost model; kernels", "", None), ("Nothing found", "", B)]), ("AMD", "MI350X", [("One kernel", "", None), ("Nothing found", "", B)]), ("Apple", "M4 Max", [("Kernels", "research", None), ("Nothing found", "", B)])]
    Z.grid("svg/gimlet-makers.svg", "Six makers in its papers, one pair in service", "What Gimlet has shown, and what the maker of the chip says itself", "; ".join(f"{a}: {p[0][0]} {p[0][1]}; {p[1][0]}" for a, _, p in rows), ("Shown by Gimlet", "Said by the maker"), rows, "Source: posts and papers of Gimlet; releases of the makers, August 2025 to December 2026.", legend=[(G, "in service or in its own words"), (M, "with a doubt"), (B, "nothing found")], first=170)


def advantage():
    Q.advantage("charts/gimlet-labs-advantage.svg", ME, "Gimlet Labs", "A good idea and a good team, and little that outsiders can check")


TIMELINE = [("gi9-deal-newrelic-pixie20", "The founders sell Pixie to New Relic", X), ("gi9-ms-pixie21", "Pixie goes to a foundation", C.INK2), ("gi9-ms-gimlet-edge24", "First product: AI on small devices", N), ("gi9-ms-gimlet-paper25", "Paper on mixing chips", N), ("gi9-ms-gimlet-launch25", "Launch, $12M", M), ("gi9-ms-gimlet-dmatrix26", "Test with d-Matrix", N),
            ("fund_gimlet_labs_2026-03-23_29", "Series A, $80M", M), ("gi9-ms-gimlet-openai26", "Reported work for OpenAI", X), ("gi9-ms-kforge26", "Paper: machine-written kernels add 2%", N), ("fund_gimlet_labs_2026-09-04_30", "Series B, $300M at $3B", M), ("gi9-ms-gimlet-cerebras26", "Plan: 100 megawatts of Cerebras", N), ("gi9-ms-gimlet-kjolstad26", "Stanford's Kjolstad becomes chief scientist", C.INK2), ("c28-ms-gimlet26", "NVIDIA racks and wafers in one service", N)]


def timeline():
    column_timeline("svg/gimlet-timeline.svg", "One team, two companies, three products", "Blue: product and research. Orange: money. Violet: another company. Gray: other.", "Timeline of Gimlet Labs and its predecessor from December 2020 to December 2026.", TIMELINE,
                    "Source: data/milestones.csv, data/funding.csv and data/deals.csv; annual report, company posts and press, 2020 to 2026.")


if __name__ == "__main__":
    doors(); stack(); kernels(); scale(); makers(); advantage(); timeline()
