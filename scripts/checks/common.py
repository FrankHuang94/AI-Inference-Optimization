"""Shared helpers for the checks."""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
DOCS = ROOT / "docs"


class Report:
    def __init__(self, name: str):
        self.name, self.errors, self.warnings, self.info = name, [], [], []

    def err(self, msg): self.errors.append(msg)
    def warn(self, msg): self.warnings.append(msg)
    def note(self, msg): self.info.append(msg)

    def finish(self):
        for m in self.info:
            print(f"  {m}")
        for m in self.warnings:
            print(f"  warning: {m}")
        for m in self.errors:
            print(f"  ERROR: {m}")
        print(f"[{'FAIL' if self.errors else 'ok'}] {self.name}: {len(self.errors)} errors, {len(self.warnings)} warnings")
        sys.exit(1 if self.errors else 0)


def rows(name: str) -> list[dict]:
    p = DATA / name
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def outline() -> list[dict]:
    return yaml.safe_load((DATA / "outline.yml").read_text())["pages"]


def built_pages() -> list[dict]:
    return [p for p in outline() if p["status"] != "planned"]


FENCE = re.compile(r"^(```|~~~).*?^\1\s*$", re.S | re.M)


def prose(text: str) -> str:
    """Visible words: no code, comments, URLs, image markup, captions or the Sources section."""
    text = re.split(r"^## Sources\b", text, flags=re.M)[0]
    text = FENCE.sub(" ", text)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"^\*\*Figure .*$", " ", text, flags=re.M)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"[|*_`#>\[\]]", " ", text)


def words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9$€¥%][A-Za-z0-9$%.,'’×/+-]*", prose(text)))


def pictures(text: str) -> int:
    return len(re.findall(r"!\[[^\]]*\]\([^)]*\)", text)) + sum(b[0].startswith("```mermaid") for b in FENCE.finditer(text))


def minutes(text: str) -> int:
    """Reading time as printed in the head of a page: 200 words a minute and half a minute for each picture."""
    return max(1, round(words(text) / 200 + pictures(text) / 2))


def slug(heading: str) -> str:
    """GitHub heading anchor."""
    h = re.sub(r"[`*]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)).strip().lower()
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")
