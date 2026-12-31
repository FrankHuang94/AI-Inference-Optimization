"""List the Chinese reference pages in zh-CN/ whose English page has changed since they were translated.

    python scripts/checks/zh_status.py

Each translated page names its English page and that page's fingerprint in a comment near the top. The list is
information only: a stale translation does not stop `make check`, because the English pages are the source.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MARK = re.compile(r"<!-- source: (\S+) sha256:([0-9a-f]{16}) -->")


def fingerprint(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def scan(root=ROOT):
    """(current, stale, broken): paths of translated pages; broken ones have no mark or no English page."""
    current, stale, broken = [], [], []
    for page in sorted((root / "zh-CN").rglob("*.md")):
        name = page.relative_to(root).as_posix(); mark = MARK.search(page.read_text(encoding="utf-8"))
        source = root / mark.group(1) if mark else None
        if source is None or not source.exists():
            broken.append(name)
        elif fingerprint(source.read_text(encoding="utf-8")) == mark.group(2):
            current.append(name)
        else:
            stale.append(name)
    return current, stale, broken


if __name__ == "__main__":
    current, stale, broken = scan()
    print(f"Chinese pages: {len(current)} current, {len(stale)} older than their English page, {len(broken)} without a source")
    for name in stale:
        print("  older:", name)
    for name in broken:
        print("  no source:", name)
    sys.exit(1 if broken else 0)
