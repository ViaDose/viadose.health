"""Render the ViaDose page locally, the same way GitHub Pages builds it, for a look before pushing.

Usage, from the repository folder:

    python tools/preview.py
    python -m http.server 8972 --directory _preview      # then open http://localhost:8972

Needs:  pip install "python-liquid>=3,<4" pyyaml

It fills index.html, 404.html and assets/story.css (the scroll story's timings, worked out from
how many stations, milestones and people the content file lists) from _data/content.yaml and
writes the result to _preview/ (which is never committed). Unlike GitHub's build, it stops with an
error if the page asks for a line that is missing or misspelled in the content file.
"""

from __future__ import annotations

import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

import yaml
from liquid import Environment, StrictUndefined

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_preview"
PAGES = ["index.html", "404.html", "assets/story.css"]   # Files with front matter: Jekyll runs them through Liquid.
# Left out of the published site, as on GitHub Pages: dot and underscore names, plus _config.yml's exclude list.
NOT_PUBLISHED = {"README.md", "tools"}
BUILT = datetime.now()   # Like Jekyll's site.time: stamped on the style sheet links so browsers fetch fresh styles.


def strip_front_matter(text: str) -> str:
    """Remove the leading '---' block that tells Jekyll to process the file."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[text.find("\n", end + 1) + 1 :]
    return text


def main() -> int:
    content = yaml.safe_load((ROOT / "_data" / "content.yaml").read_text(encoding="utf-8"))

    env = Environment(undefined=StrictUndefined)
    env.filters["jsonify"] = lambda _context, value: json.dumps(value, ensure_ascii=False)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    # Copy everything that is published as is, then write the rendered files over their templates.
    for item in sorted(ROOT.iterdir()):
        if item.name.startswith((".", "_")) or item.name in NOT_PUBLISHED or item.name in PAGES:
            continue
        if item.is_dir():
            shutil.copytree(item, OUT / item.name)
        else:
            shutil.copy2(item, OUT / item.name)

    for name in PAGES:
        source = strip_front_matter((ROOT / name).read_text(encoding="utf-8"))
        html = env.parse(source).render({"site": {"time": BUILT, "data": {"content": content}}})
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(html, encoding="utf-8", newline="\n")

    print(f"Rendered {len(PAGES)} pages into {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
