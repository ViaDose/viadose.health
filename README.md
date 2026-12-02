# viadose.health

Source of the ViaDose website. Every file in this repository is public.

## Change the wording or a picture

1. Open `_data/content.yaml`.
2. Change the text between the quotes. The notes at the top of that file explain how.
3. Commit. GitHub rebuilds the page, and the change is live within a few minutes.

To replace a picture, add the new file to `assets/img/` and change its path in `_data/content.yaml`.

If a change does not appear, open this repository's **Actions** tab. A red run means the content file is not
valid, usually a missing quote, and the page does not update until it is fixed.

A misspelled or deleted line name does not turn the run red. Usually it leaves a blank on the page, but some
lines do more: a missing `show:` hides its whole block. The preview below catches a missing line, so run it
before committing.

## Preview on your computer (optional)

    pip install "python-liquid>=3,<4" pyyaml
    python tools/preview.py
    python -m http.server 8972 --directory _preview

Then open http://localhost:8972.

On a wide window (at least 1024 x 600) in a browser that supports scroll-driven animation (current Chrome,
Edge and Safari), the page tells its story as you scroll: How it works, the design, Who it's for, the pilot,
the milestones and the team pin in place and change as you go. Everywhere else (phones, tablets, older
browsers) every section is a plain, stacked page with nothing hidden. The story plays even when a computer is
set to reduce motion: nothing in it moves on its own, every change follows the visitor's own scrolling. (The
supporters strip, which does move on its own, still stays still for those visitors, with a Play box.)

## What is where

| File | Purpose |
|---|---|
| `_data/content.yaml` | All wording, picture paths and on/off switches |
| `index.html`, `404.html` | Page layout (templates) |
| `assets/site.css` | Styling: the page as everyone can read it, plus the supporters strip and its Pause / Play box |
| `assets/story.css` | The scroll story. Filled in from the content file (it counts the stations, milestones, cards and people), so it changes by itself when a list grows or shrinks |
| `assets/img/` | Pictures. The landing picture is `assets/img/hero.jpg` (its path is `hero > image` in the content file) |
| `favicon.ico`, `icon-192.png`, `apple-touch-icon.png` | Site icons. `icon-192.png` is also the app icon in the drawn phones and notices; it is set in `index.html` and `assets/site.css`, not in the content file |
| `tools/preview.py` | Builds the local preview into `_preview/` (never committed), including `assets/story.css` |
| `CNAME` | Connects the site to its domain. Do not delete or rename it. |

Do not rename this repository or make it private: the website would go offline.

© 2026 ViaDose, Inc. All rights reserved. Contact: ammar@viadose.health
