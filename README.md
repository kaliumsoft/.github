# Kalium Software: brand and website

- `site/`: the static website for kaliumsoft.dev, in English (`index.html`) and Spanish (`es/index.html`). It has no build step. Deploy this folder as the web root.
- `brand/guidelines.html`: logo, colour, type and voice rules.
- `brand/logo`, `brand/stationery`, `brand/social`: finished files.
- `brand/build.py`: regenerates those files and the images and fonts in `site/assets`.

Preview the site:

```sh
python3 -m http.server -d site 8000
```

Each push to `main` that changes `site/` publishes it to GitHub Pages at https://kaliumsoft.github.io/website/. To publish by hand, run the **Website** workflow.

Rebuild the brand files after changing a colour, the mark or the contact address in `brand/build.py`:

```sh
pip install fonttools brotli pillow
python3 brand/build.py
```

The site text is written by hand. When you edit one language, edit the other.
