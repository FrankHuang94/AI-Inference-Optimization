"""Pictures for card 2.9, serving mixture-of-experts models."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def before_after():
    s = SVG(960, 440, "Experts copied on every chip, and experts spread over all chips",
            "Before: four chips each hold all eight experts, so each copy works on one token at a time. After: each chip holds two experts, tokens travel to their expert, and each expert works on four tokens at once.")
    s.heading("Spread the experts, and each one gets a full plate", "Four chips, eight experts, 32 tokens. Dots are the tokens that one expert works on at once")
    for row, (y, head, sub) in enumerate([(88, "Before: every chip holds all eight experts", "Each copy works on one token at a time. Most of the chip's speed is wasted."), (262, "After: each chip holds two experts", "Tokens travel to their expert. Each expert works on four tokens at once, and memory holds one copy instead of four.")]):
        s.text(28, y, head, 14, bold=True); s.text(28, y + 19, sub, 12.5, C.INK2)
        for c in range(4):
            x = 28 + c * 231
            s.rect(x, y + 32, 211, 92, C.PANEL); s.text(x + 10, y + 50, f"chip {c + 1}", 12, C.INK2)
            ids = range(8) if row == 0 else (2 * c, 2 * c + 1)
            for k, e in enumerate(ids):
                w = 22 if row == 0 else 88; ex = x + 9 + k * (24.5 if row == 0 else 98)
                s.rect(ex, y + 60, w, 54, C.TINT[C.COMPUTE], C.COMPUTE, 1.3, 5); s.text(ex + w / 2, y + 76, f"{e + 1}" if row == 0 else f"expert {e + 1}", 11.5 if row == 0 else 12, bold=True, anchor="middle")
                for d in range(1 if row == 0 else 4):
                    s.circle(ex + (w / 2 if row == 0 else 17 + d * 18), y + 98, 5.5, C.MEMORY)
    for c in range(3):
        s.line(28 + c * 231 + 212, 262 + 78, 28 + (c + 1) * 231 - 2, 262 + 78, C.NETWORK, 2.2)
    s.legend([(C.COMPUTE, "expert"), (C.MEMORY, "token waiting for it"), (C.NETWORK, "fast link that carries tokens")], 28, 412)
    s.source("Source: schematic, this repo, after the serving design of DeepSeek (March 2025). Real models use 4 to 16 experts for each token.")
    s.save("svg/moe-before-after.svg")


def animation():
    s = SVG(960, 420, "One busy expert holds up everyone, and a second copy fixes it",
            "Four chips hold two experts each. First the work is even. Then the topic of the traffic changes and expert 3 gets most tokens, so all chips wait for one. A copy of expert 3 is placed on the least busy chip and the work is even again.")
    s.heading("The slowest expert sets the pace, so popular experts get copies", "Bar height: tokens for each chip in one step. All chips must finish before the next step can start")
    names = [["1", "2"], ["3", "4"], ["5", "6"], ["7", "8"]]
    F = [([[4, 4], [4, 4], [4, 4], [4, 4]], names, "Even traffic. Every chip has 8 tokens, and all finish together."),
         ([[2, 3], [13, 2], [3, 4], [3, 2]], names, "Many users now ask about code, and expert 3 is the one that knows it."),
         ([[2, 3], [13, 2], [3, 4], [3, 2]], names, "Chip 2 needs 15 units of time. The other three wait for it."),
         ([[2, 3], [13, 2], [3, 4], [3, 2]], [["1", "2"], ["3", "4"], ["5", "6"], ["7", "8", "3 (copy)"]], "The balancer copies expert 3 to the least busy chip, in spare memory."),
         ([[2, 3], [6, 2], [3, 4], [3, 2, 7]], [["1", "2"], ["3", "4"], ["5", "6"], ["7", "8", "3 (copy)"]], "The two copies share the work. The step now takes 12 units, not 15.")]

    def draw(i):
        load, lab, msg = F[i]; top = max(map(sum, load))
        for c in range(4):
            x = 60 + c * 220; y = 318; s.line(x - 8, 319, x + 168, 319, C.INK2, 1.2)
            for k, n in enumerate(load[c]):
                hot = lab[c][k].startswith("3") and n > 5
                s.rect(x, y - n * 14 + 1, 160, n * 14 - 2, C.COMPUTE if hot else C.TINT[C.COMPUTE], C.COMPUTE, 1.2, 3)
                if n * 14 > 20:
                    s.text(x + 80, y - n * 7 + 5, f"expert {lab[c][k]}: {n}", 12, "#ffffff" if hot else C.INK, True, "middle")
                y -= n * 14
            if i in (2, 3, 4) and top - sum(load[c]) > 0:
                g = (top - sum(load[c])) * 14; s.rect(x, y - g + 1, 160, g - 2, "none", C.WAIT, 1.4, 3, "5 4")
                if g > 20:
                    s.text(x + 80, y - g / 2 + 5, "waiting", 12, C.INK2, anchor="middle")
            if i == 3 and c == 3:
                s.text(x + 80, 96, "+ copy of expert 3", 12.5, C.INK, True, "middle")
            s.text(x + 80, 337, f"chip {c + 1}", 12.5, C.INK2, anchor="middle")
        s.rect(28, 350, 904, 34, C.PANEL); s.text(42, 372, msg, 14)
    s.frames(draw, len(F), 2.2)
    s.source("Source: schematic of expert load balancing (EPLB) as published by DeepSeek, February 2025. Token counts are illustrative.")
    s.save("anim/moe-balance.svg")


if __name__ == "__main__":
    before_after(); animation()
