"""Pictures for technique card 2.2. Data: models.csv, benchmarks.csv, milestones.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K

M = {r["model_id"]: r for r in K.rows("models.csv")}
kv = lambda m: float(M[m]["kv_bytes_per_token"])


def before_after():
    s = SVG(960, 392, "Four ways to store what attention needs",
            "Eight reading heads. In the original design each head has its own notes. In grouped-query attention four heads share one set. In multi-query attention all eight share one. In latent attention one small compressed note is stored and unpacked for every head when needed.")
    s.heading("Fewer notes for the same number of readers", "One layer, one token. Blue: heads that look things up. Aqua: notes kept in memory.")
    cols = [("Every head keeps its own", "original design, 2017", 8), ("Groups share", "grouped-query, 2023", 2), ("All share one", "multi-query, 2019", 1), ("One compressed note", "latent, 2024", 0)]
    for i, (t, sub, g) in enumerate(cols):
        x = 28 + i * 231; w = 211
        s.rect(x, 80, w, 246, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, 122, sub, 12, C.INK2, anchor="middle")
        hx = [x + 22 + j * 24 for j in range(8)]
        for h in hx:
            s.circle(h, 156, 9, C.COMPUTE)
        if g:
            for j, h in enumerate(hx):
                k = j * g // 8; nx = x + 22 + (k + .5) * (168 / g) + (12 - 84 / g if g == 8 else -12 + 12)
                nx = hx[j] if g == 8 else x + 22 + 168 * (k + .5) / g
                s.line(h, 167, nx, 214, C.WAIT, 1.2)
            for k in range(g):
                nx = hx[k] if g == 8 else x + 22 + 168 * (k + .5) / g
                bw = 18 if g == 8 else 30
                s.rect(nx - bw / 2, 216, bw, 42, C.MEMORY, r=3)
        else:
            for h in hx:
                s.line(h, 167, h, 184, C.WAIT, 1.2)
            s.rect(x + 14, 186, w - 28, 24, "#ffffff", C.COMPUTE, 1.4, 4, "4 3"); s.text(x + w / 2, 203, "unpacked when needed", 11.5, C.INK2, anchor="middle")
            s.line(x + w / 2, 228, x + w / 2, 213, C.COMPUTE, 1.5, arrow=True); s.rect(x + w / 2 - 21, 232, 42, 26, C.MEMORY, r=3)
        s.text(x + w / 2, 284, ["8 notes", "2 notes", "1 note", "1 small note"][i], 14.5, bold=True, anchor="middle")
        s.text(x + w / 2, 306, ["largest cache", "the usual choice today", "smallest, some quality lost", "costs extra arithmetic"][i], 12, C.INK2, anchor="middle")
    s.text(28, 352, "Real models have more heads and dozens of layers. The ratio is what matters.", 13, C.INK2)
    s.source("Source: schematic after arXiv 1911.02150 (2019), 2305.13245 (2023) and 2405.04434 (2024).")
    s.save("svg/attn-before-after.svg")


def animation():
    rows = [("Llama 3.1 70B", "llama-3.1-70b", "groups of 8 heads share, 2024"), ("DeepSeek-V3", "deepseek-v3", "compressed notes, 2024"), ("DeepSeek V4.1 Flash", "deepseek-v4.1-flash", "compressed, in 4 of 40 layers, 2026")]
    s = SVG(960, 330, "The cache of three models as a conversation grows",
            "A conversation grows from 10,000 to 100,000 tokens. " + " ".join(f"{n} ends at {kv(m) * 1e5 / 1e9:.2g} gigabytes." for n, m, _ in rows))
    s.heading("The same conversation, three designs", "Memory for one user's notes as the conversation grows to 100,000 tokens. Computed from published configuration files.")
    x0, W, top = 262, 560, 35.0

    def draw(i):
        t = 10_000 * (i + 1)
        s.text(28, 98, f"{t:,} tokens", 18, bold=True)
        for j, (n, m, sub) in enumerate(rows):
            y = 122 + j * 52; gb = kv(m) * t / 1e9
            s.text(28, y + 15, n, 14, bold=True); s.text(28, y + 32, sub, 11.5, C.INK2)
            s.rect(x0, y, W, 30, C.PANEL, r=4); s.rect(x0, y, max(2, W * gb / top), 30, C.MEMORY, r=4)
            s.text(x0 + max(2, W * gb / top) + 10, y + 20, f"{gb:.1f} GB" if gb >= 1 else f"{gb * 1000:.0f} MB", 14, bold=True)
    s.frames(draw, 10, .9)
    s.source("Source: data/models.csv, December 2026. Each maker's own number format: 16-bit for Llama and DeepSeek-V3, 4-bit for V4.1 Flash.")
    s.save("anim/attention-cache-growth.svg")


if __name__ == "__main__":
    before_after(); animation()
