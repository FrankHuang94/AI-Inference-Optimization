"""A small SVG builder. Text is measured before it is placed, so labels cannot silently overflow their boxes."""
from __future__ import annotations
from functools import lru_cache
from html import escape
import os
from pathlib import Path
import sys

from matplotlib.font_manager import FontProperties, findfont
from matplotlib.ft2font import FT2Font

sys.path.insert(0, str(Path(__file__).parent))
from palette import *  # noqa: F401,F403
import palette as C

ROOT = Path(__file__).resolve().parents[2]
FONT = "Inter, 'Segoe UI', Helvetica, Arial, 'DejaVu Sans', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"


@lru_cache(None)
def _font(bold, mono):
    fam = "DejaVu Sans Mono" if mono else "DejaVu Sans"
    return FT2Font(findfont(FontProperties(family=fam, weight="bold" if bold else "normal")))


@lru_cache(20000)
def width(s: str, size: float, bold=False, mono=False) -> float:
    """Width in px. DejaVu is about 10% wider than Inter or Helvetica, so this errs on the safe side."""
    f = _font(bold, mono)
    f.set_size(100, 72)
    f.set_text(s, 0)
    return f.get_width_height()[0] / 64 * size / 100 * (1.0 if mono else 0.95)


def wrap(s: str, size: float, maxw: float, bold=False, mono=False) -> list[str]:
    out = []
    for para in s.split("\n"):
        line = ""
        for w in para.split(" "):
            t = f"{line} {w}".strip()
            if width(t, size, bold, mono) <= maxw or not line:
                line = t
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


class SVG:
    def __init__(self, w: int, h: int, title: str, desc: str):
        self.w, self.h, self.title, self.desc = w, h, title, desc
        self.b: list[str] = []
        self.markers: dict[str, str] = {}
        self.problems: list[str] = []
        self.style = ""

    def raw(self, s): self.b.append(s); return self

    def rect(self, x, y, w, h, fill=C.PANEL, stroke="none", sw=1.5, r=8, dash="", extra="", inner=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" '
                      f'stroke="{stroke}" stroke-width="{sw}"{d} {extra}>{inner}</rect>')
        return self

    def circle(self, x, y, r, fill, stroke="none", sw=1.5, extra="", inner=""):
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}>{inner}</circle>')
        return self

    def line(self, x1, y1, x2, y2, color=C.INK2, sw=1.5, dash="", arrow=False, extra=""):
        return self.path(f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", color, sw, dash, arrow, extra)

    def path(self, d, color=C.INK2, sw=1.5, dash="", arrow=False, extra=""):
        m = ""
        if arrow:
            mid = "a" + color.strip("#")
            self.markers[mid] = (f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                                 f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')
            m = f' marker-end="url(#{mid})"'
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.b.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"{ds}{m} {extra}/>')
        return self

    def text(self, x, y, s, size=14, color=C.INK, bold=False, anchor="start", mono=False, maxw=None, lh=1.32, extra="", italic=False):
        """Draw text with (x, y) as the first baseline; wraps at maxw. Returns the y of the next baseline."""
        lines = wrap(s, size, maxw, bold, mono) if maxw else s.split("\n")
        for i, ln in enumerate(lines):
            lw = width(ln, size, bold, mono)
            x0 = x - (lw if anchor == "end" else lw / 2 if anchor == "middle" else 0)
            yy = y + i * size * lh
            if x0 < 2 or x0 + lw > self.w - 2 or yy > self.h - 2 or yy - size < 0:
                self.problems.append(f"text outside canvas: '{ln}' x={x0:.0f}..{x0+lw:.0f} y={yy:.0f}")
            if maxw and lw > maxw + 1:
                self.problems.append(f"text wider than its box: '{ln}' {lw:.0f}>{maxw:.0f}")
            self.b.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}"'
                          f'{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}'
                          f'{" font-style=" + chr(34) + "italic" + chr(34) if italic else ""}'
                          f'{" font-family=" + chr(34) + MONO + chr(34) if mono else ""} {extra}>{escape(ln)}</text>')
        return y + len(lines) * size * lh

    def box(self, x, y, w, h, title, body="", color=C.INK, size=14, body_size=12.5, fill=None, dash="", align="middle", stroke=None, mono_body=False):
        """A labeled box. Title and body are wrapped and vertically centered; overflow is reported."""
        self.rect(x, y, w, h, fill or C.TINT.get(color, C.PANEL), stroke or color, 1.6, 8, dash)
        pad = 10
        tl = wrap(title, size, w - 2 * pad, True) if title else []
        bl = wrap(body, body_size, w - 2 * pad, mono=mono_body) if body else []
        gap = 4 if tl and bl else 0
        th = len(tl) * size * 1.25 + gap + len(bl) * body_size * 1.32
        if th > h - 8:
            self.problems.append(f"box '{title}' needs {th:.0f}px, has {h - 8:.0f}px")
        yy = y + (h - th) / 2 + size * 0.95
        xx = {"middle": x + w / 2, "start": x + pad}[align]
        for ln in tl:
            self.text(xx, yy, ln, size, C.INK, True, align)
            if width(ln, size, True) > w - 2 * pad + 1:
                self.problems.append(f"box title too wide: '{ln}'")
            yy += size * 1.25
        yy += gap - (size - body_size) * 0.95
        for ln in bl:
            self.text(xx, yy, ln, body_size, C.INK2, False, align, mono=mono_body)
            yy += body_size * 1.32
        return self

    def frames(self, draw, n, secs=1.2):
        """Flip-book animation. draw(i) adds the shapes of frame i. Without animation support, frame 0 stays visible."""
        total = n * secs
        for i in range(n):
            vals = ";".join("1" if j == i else "0" for j in range(n))
            times = ";".join(f"{j / n:.5f}" for j in range(n))
            self.raw(f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" calcMode="discrete" dur="{total:g}s" '
                     f'repeatCount="indefinite" values="{vals}" keyTimes="{times}"/>')
            draw(i)
            self.raw("</g>")
        return self

    def heading(self, title, sub=""):
        self.text(28, 36, title, 19, C.INK, True, maxw=self.w - 56)
        if sub:
            self.text(28, 58, sub, 13.5, C.INK2, maxw=self.w - 56)
        return self

    def source(self, s):
        """Source line on the picture itself, so it survives being copied out of the page."""
        lines = wrap(s, 11, self.w - 56)
        for i, ln in enumerate(lines):
            self.text(28, self.h - 12 - (len(lines) - 1 - i) * 14, ln, 11, C.INK3)
        return self

    def legend(self, items, x, y, size=12.5):
        for color, label in items:
            self.rect(x, y - 10, 12, 12, color, r=3)
            self.text(x + 18, y, label, size, C.INK2)
            x += 18 + width(label, size) + 20
        return self

    def render(self) -> str:
        st = f"<style>{self.style}</style>" if self.style else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'role="img" aria-labelledby="t d" font-family="{FONT}">\n<title id="t">{escape(self.title)}</title>\n'
                f'<desc id="d">{escape(self.desc)}</desc>\n{st}<defs>{"".join(self.markers.values())}</defs>\n'
                f'<rect width="{self.w}" height="{self.h}" fill="{C.SURFACE}"/>\n' + "\n".join(self.b) + "\n</svg>\n")

    def save(self, rel: str):
        if self.problems:
            raise SystemExit(f"{rel}: layout problems:\n  " + "\n  ".join(self.problems))
        p = Path(os.environ.get("VIZ_OUT", ROOT / "docs" / "assets")) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(self.render(), encoding="utf-8")
        print("wrote", p)
