# viadose.health

Source of the ViaDose website. Every file in this repository is public.

## Change the wording or a picture

1. Open `_data/content.yaml`.
2. Change the text between the quotes. The notes at the top of that file explain how.
3. Commit. GitHub rebuilds the page, and the change is live within a few minutes.

To replace a picture, add the new file to `assets/img/` and change its path in `_data/content.yaml`.

If a change does not appear, open this repository's **Actions** tab. A red run means the content file is not
valid, usually a missing quote, and the page does not update until it is fixed. A misspelled or deleted line
name does not turn the run red: it leaves a blank on the page. The preview below catches both.

## Preview on your computer (optional)

    pip install "python-liquid>=3,<4" pyyaml
    python tools/preview.py
    python -m http.server 8972 --directory _preview

Then open http://localhost:8972.

## What is where

| File | Purpose |
|---|---|
| `_data/content.yaml` | All wording, picture paths and on/off switches |
| `index.html`, `404.html` | Page layout (templates) |
| `assets/site.css` | Styling |
| `assets/img/` | Pictures |
| `CNAME` | Added by GitHub when the custom domain is connected. Do not delete or rename it once it exists. |

Do not rename this repository or make it private: the website would go offline.

© 2026 ViaDose, Inc. All rights reserved. Contact: ammar@viadose.health
