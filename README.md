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
lines do more: a missing `show:` hides its whole block, and a quoted or misspelled `true` / `false` in the
History rows changes a dot. The preview below catches a missing line, so run it before committing.

## Preview on your computer (optional)

    pip install "python-liquid>=3,<4" pyyaml
    python tools/preview.py
    python -m http.server 8972 --directory _preview

Then open http://localhost:8972.

The example phone plays its four screens by itself. If your computer is set to reduce motion (Windows:
Settings > Accessibility > Visual effects > Animation effects off), the phone stays still and shows a
"Play animation" box instead. Visitors with that setting see the same.

## What is where

| File | Purpose |
|---|---|
| `_data/content.yaml` | All wording, picture paths and on/off switches |
| `index.html`, `404.html` | Page layout (templates) |
| `assets/site.css` | Styling, including the example phone's animation and its Pause / Play box |
| `assets/img/` | Pictures |
| `favicon.ico`, `icon-192.png`, `apple-touch-icon.png` | Site icons. `icon-192.png` is also the app icon on the example phone and in the example notification; it is set in `index.html`, not in the content file |
| `tools/preview.py` | Builds the local preview into `_preview/` (never committed) |
| `CNAME` | Connects the site to its domain. Do not delete or rename it. |

Do not rename this repository or make it private: the website would go offline.

© 2026 ViaDose, Inc. All rights reserved. Contact: ammar@viadose.health
