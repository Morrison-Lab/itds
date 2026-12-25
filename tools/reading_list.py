#!/usr/bin/env python3
# check-one-function-per-file: allow-multiple
"""Write each topic page's Read box from data/resources.yml (itds#188).

Writes one fragment per page, _subfiles/_read-<page>.qmd, so the reading
lists have one source. The same tool in Morrison-Lab/acc also writes a home
page list.
Run from the repository root: python3 tools/reading_list.py
"""

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "resources.yml"
SUBFILES = ROOT / "_subfiles"
HEADER = (
    "<!-- Written by tools/reading_list.py from data/resources.yml;"
    " edit that file and rerun the script. -->\n"
)


def braced(locator):
    """Brace a locator with "and" in it, or Pandoc labels it as one section."""
    return "{" + locator + "}" if " and " in locator else locator


def read_item(resource, entry):
    """One bullet of a page's Read box."""
    cite = f"@{resource['cite']}"
    if "locator" in entry:
        cite += f" [{braced(entry['locator'])}]"
    item = f"- {cite}: {entry['covers']}"
    free = resource.get("free")
    if free:
        item += f"\n  A free copy is on [{free['text']}]({free['url']})."
    return item


def main():
    pages = {}
    for resource in yaml.safe_load(DATA.read_text(encoding="utf-8"))["resources"]:
        for page, entry in resource["pages"].items():
            if not (ROOT / f"{page}.qmd").exists():
                sys.exit(f"{resource['cite']}: no page {page}.qmd")
            pages.setdefault(page, []).append(read_item(resource, entry))
    # Drop the fragment of a page that has left the YAML file.
    for old in SUBFILES.glob("_read-*.qmd"):
        old.unlink()
    for page, items in sorted(pages.items()):
        text = HEADER + "\n::: {.reading}\n" + "\n".join(items) + "\n:::\n"
        (SUBFILES / f"_read-{page}.qmd").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
