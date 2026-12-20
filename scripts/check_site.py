#!/usr/bin/env python3
"""Static-site health check: every local href/src in every page must resolve to a real file.

Run from the repo root: python3 scripts/check_site.py
Exits non-zero and lists each broken reference if anything is missing.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
ATTRS = {"href", "src", "data-src", "poster"}
SKIP_SCHEMES = {"http", "https", "mailto", "tel", "javascript", "data"}


class RefCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ATTRS and value:
                self.refs.append((self.getpos()[0], value.strip()))


def local_target(page: Path, ref: str):
    parts = urlsplit(ref)
    if parts.scheme in SKIP_SCHEMES or ref.startswith(("#", "//")) or not parts.path:
        return None
    path = unquote(parts.path)
    base = ROOT if path.startswith("/") else page.parent
    return (base / path.lstrip("/")).resolve()


def main() -> int:
    pages = sorted(ROOT.glob("*.html"))
    if not pages:
        print("no HTML pages found", file=sys.stderr)
        return 1
    broken, checked = [], 0
    for page in pages:
        collector = RefCollector()
        collector.feed(page.read_text(encoding="utf-8"))
        for line, ref in collector.refs:
            target = local_target(page, ref)
            if target is None:
                continue
            checked += 1
            if not target.exists():
                broken.append(f"{page.name}:{line}: {ref}")
    for b in broken:
        print(f"BROKEN  {b}")
    print(f"{len(pages)} pages, {checked} local references checked, {len(broken)} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
