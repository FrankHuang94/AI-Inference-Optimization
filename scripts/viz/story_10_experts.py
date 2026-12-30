"""Pictures for story 2.18.10, serving giant expert models. Dates come from data/milestones.csv, results from data/benchmarks.csv."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline

EXPERTS, USED = 256, 8                       # DeepSeek V3, for each layer


def each(tokens):
    return tokens * USED / EXPERTS


def before_after():
    def crowd(s, x, y, n, per, w, label):
        for i in range(n):
            a, b = x + (i % 8) * 54, y + (i // 8) * 62
            s.rect(a, b, 46, 50, C.TINT[C.COMPUTE], C.COMPUTE, 1.2, 5)
            for k in range(per):
                s.circle(a + 8 + (k % 5) * 7.6, b + 9 + (k // 5) * 8, 2.6, C.GOOD)
        s.text(x, y + 142, label, 12.5, C.INK2, maxw=432)
    two_panels("svg/experts-before-after.svg", "Do not fit the model to the server. Let all users meet at the same experts", "Each blue box is one expert. Green dots are the tokens it gets in one step; on the right one dot stands for about ten", "Before: on one server with few users each expert gets one token in a step. After: with experts spread over many servers and all users together, each expert gets hundreds.",
               ("Before: one server, 32 tokens in a step", lambda s, x, y: crowd(s, x, y + 8, 16, 1, 0, "All 256 experts must be fetched from memory. Each one works on about one token."), "Much fetching, little work", C.BAD),
               ("After: many servers as one, 8,192 tokens", lambda s, x, y: crowd(s, x, y + 8, 16, 25, 0, "Each chip holds only a few experts. Each expert gets about 256 tokens."), "One fetch serves hundreds of tokens", C.GOOD), "Source: schematic, this repo; numbers for DeepSeek V3, 256 experts in a layer, 8 used for each token.", h=370)


def tokens():
    fig, ax = K.figure("The same experts, better used", "Tokens for each expert in one step, by the number of tokens that share the step. DeepSeek V3", h=3.8, left=.07, bottom=.16, right=.96, top=.80); T = (32, 256, 2048, 8192)
    for i, t in enumerate(T):
        ax.bar(i, each(t), width=.55, color=C.COMPUTE); ax.text(i, each(t) + 6, f"{each(t):.0f}", ha="center", fontweight="bold")
    ax.set_xticks(range(4), [f"{t:,} tokens" for t in T]); ax.set_ylim(0, 300); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/experts-tokens.svg", "Source: our calculation, tokens × 8 ÷ 256, December 2026. If all experts are equally popular, which they are not.", "Tokens for each expert", "; ".join(f"{t}: {each(t):.0f}" for t in T))


def misses():
    near_misses("svg/experts-near-misses.svg", "The cure was printed in 2017. No public service showed it at work for eight years", "Who had the idea, and what they wrote about using it", "Table: Google 2017, GLaM 2021, Switch, DeepSpeed-MoE 2022, vLLM December 2023, DeepSeek 2025.",
                [("Jan 2017", "Google, Shazeer and others", "Names the problem of the shrinking batch and pools tokens in training", "Written text comes one token at a time"), ("Jan 2021", "Google, Switch", "One expert for each token", "Advises to shrink the model before use"), ("Dec 2021", "Google, GLaM", "Serving with experts over many devices", "Costs more when the traffic is low"),
                 ("Jan 2022", "Microsoft, DeepSpeed-MoE", "Shows that output for each chip can rise with more chips. Code opened in ten weeks", "Hardly any large open expert model to serve"), ("Dec 2023", "vLLM", "Puts whole experts on different chips for Mixtral", "Runs every token through every expert; dropped after seven weeks"), ("March 2025", "DeepSeek", "Shows 144 chips writing as one, in a live service", "A model, the traffic and the code together")],
                "Source: papers and tagged code in data/milestones.csv, rows b10 and c29. The last column is our reading.")


def spread():
    P, E, M = C.COMPUTE, C.GOOD, C.MONEY
    column_timeline("svg/experts-timeline.svg", "Eight years of papers, then ten weeks to copy", "Blue: paper. Green: open code. Orange: price or sale.", "Timeline of serving expert models from 2017 to October 2026.",
                    [("c29-shazeer17", "Google pools tokens for each expert", P), ("h-gshard20", "GShard: experts at scale", P), ("c29-dsmoe22", "DeepSpeed-MoE: made for serving", P), ("h-mixtral23", "Mixtral, a popular open model", E), ("b10-ms-dsv2price24", "DeepSeek-V2 at 1 and 2 yuan", M), ("c29-dsv3-plan24", "DeepSeek V3: 320 chips to write", P),
                     ("c29-deepep25", "DeepSeek opens its transfer code", E), ("h-dsinfra25", "One day of its service in numbers", P), ("c29-vllm-ep25", "vLLM spreads experts again", E), ("h-lmsysep25", "SGLang copies it on 96 chips", E), ("b10-ms-nvmoe25", "NVIDIA sells its rack with experts", M), ("c29-deepinfer-ep64", "DeepSeek advises 64 to 128 chips", E)],
                    "Source: data/milestones.csv: papers, tagged code, press and company posts, 2017 to 2026.")


def misjudged():
    CC.hbars("charts/experts-misjudged.svg", "A specialist was at least thirty times too low", "Written tokens a second for one server with eight H800", [("A seller's estimate, February 2025", 100e9 / 4000 / 86400, C.BAD), ("DeepSeek's average day, March 2025", 168e9 / 226.75 / 86400, C.GOOD)], "Source: press reports on Luchen's founder, grade E; DeepSeek Day 6, grade C. Our division: 100 billion tokens on 4,000 servers, the lower number in the estimate; 168 billion on 226.75.", fmt="{:,.0f}", left=.36, h=2.6)


def money():
    steps("svg/experts-money.svg", "Buyers gained first. How much NVIDIA gained is not public", "Who gained from expert models", "Three boxes: buyers, NVIDIA, one seller that left.",
          [("Buyers", "fifteen days after DeepSeek-V2 went on sale, a rival cut one price by 97%", C.GOOD), ("NVIDIA", "sells 72-chip racks with expert models as the reason", C.MONEY), ("One seller", "Luchen ended its DeepSeek service on the day the margin was published", C.BAD)],
          "Source: press and company statements, May 2024 to December 2025, grades D and E.", h=236, arrows=False)


if __name__ == "__main__":
    before_after(); tokens(); misses(); spread(); misjudged(); money()
