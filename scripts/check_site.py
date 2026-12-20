#!/usr/bin/env python3
"""Check local href/src references and fragment targets in the static site."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse
import sys

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


class ReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[tuple[str, str]] = []
        self.identifiers: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for key in ("href", "src"):
            value = values.get(key)
            if value:
                self.references.append((tag, value.strip()))
        if values.get("id"):
            self.identifiers.add(values["id"] or "")


def main() -> int:
    index = PUBLIC / "index.html"
    if not index.is_file():
        print("FAIL: public/index.html is missing")
        return 1

    parser = ReferenceParser()
    parser.feed(index.read_text(encoding="utf-8"))
    failures: list[str] = []
    checked = 0

    for tag, raw in parser.references:
        parsed = urlparse(raw)
        if parsed.scheme or parsed.netloc or raw.startswith(("mailto:", "tel:", "data:", "javascript:")):
            continue
        path = unquote(parsed.path)
        target = index if path in {"", "/"} else (PUBLIC / path.lstrip("/") if path.startswith("/") else (index.parent / path).resolve())
        try:
            target.relative_to(PUBLIC.resolve())
        except ValueError:
            failures.append(f"{tag} {raw!r}: resolves outside public/")
            continue
        if not target.exists():
            failures.append(f"{tag} {raw!r}: missing {target}")
            continue
        checked += 1
        if parsed.fragment and target.resolve() == index.resolve():
            fragment = unquote(parsed.fragment)
            if fragment not in parser.identifiers:
                failures.append(f"{tag} {raw!r}: missing fragment id #{fragment}")

    required = [
        PUBLIC / "assets/css/site.css",
        PUBLIC / "assets/js/site.js",
        PUBLIC / "assets/visuals/mark.svg",
        PUBLIC / "research/CHARTER.md",
        PUBLIC / "research/studies/STUDY-01-OPERATIONAL-REALITY.md",
    ]
    for target in required:
        if not target.is_file():
            failures.append(f"required file missing: {target.relative_to(ROOT)}")

    if failures:
        print("FAIL: local reference checks found problems:")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print(f"PASS: {checked} local references checked; fragment targets and required files are present.")
    print("NOTE: This check does not replace browser, accessibility, security or content review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
