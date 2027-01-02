# Kalium Software: brand and website

- `site/`: the static web root for kaliumsoft.dev. The company site is in English (`index.html`) and Spanish (`es/index.html`). Project sites live in the subfolders below. No build step is required.
- `profile/README.md`: the public profile page of the organization on GitHub.
- `brand/guidelines.html`: logo, colour, type and voice rules.
- `brand/logo`, `brand/stationery`, `brand/social`: finished files.
- `brand/themes/`: Windows personalization, Chrome and Windows Terminal themes, ZIP downloads and installation instructions.
- `brand/build.py`: regenerates those files and the images and fonts in `site/assets`.

Preview the site:

```sh
python3 -m http.server -d site 8000
```

Each push to `master` that changes `site/` publishes it to GitHub Pages at https://kaliumsoft.dev/. To publish by hand, run the **Website** workflow.

| Project | Website | Source |
| --- | --- | --- |
| DVB Bridge | [kaliumsoft.dev/dvbbridge/](https://kaliumsoft.dev/dvbbridge/) | [`site/dvbbridge/`](site/dvbbridge/) |
| KaliumStorage | [kaliumsoft.dev/kaliumstorage/](https://kaliumsoft.dev/kaliumstorage/) | [`site/kaliumstorage/`](site/kaliumstorage/) |
| KaliumDrive | [kaliumsoft.dev/kaliumdrive/](https://kaliumsoft.dev/kaliumdrive/) | [`site/kaliumdrive/`](site/kaliumdrive/) |
| Klotse | [kaliumsoft.dev/klotse/](https://kaliumsoft.dev/klotse/) | [`site/klotse/`](site/klotse/) |
| KaliumTerm | [kaliumsoft.dev/kaliumterm/](https://kaliumsoft.dev/kaliumterm/) | [`site/kaliumterm/`](site/kaliumterm/) |
| plex2ceol | [kaliumsoft.dev/plex2ceol/](https://kaliumsoft.dev/plex2ceol/) | [`site/plex2ceol/`](site/plex2ceol/) |
| Tagalong | [kaliumsoft.dev/tagalong/](https://kaliumsoft.dev/tagalong/) | [`site/tagalong/`](site/tagalong/) |

All project pages share `site/styles.css` (colours, type, header, footer), `site/project.css` (hero, sections, cards, steps, code) and `site/prefs.js` (theme button, page up and page down buttons, copy buttons, current section in long guides). Add `data-copy` to an inline `<code>` command to give it a copy button. Pages with screenshots also load `site/zoom.js`, which enlarges them. Keep only page-specific rules, such as drawn app windows, with a page.

Each project page has a preview card, `site/assets/og-<folder>.png`, for shared links. Its text is in `PROJECTS` in `brand/build.py`. GitHub Pages serves `site/404.html` for missing addresses.

Edit the project websites here. The **Website** workflow publishes them together.

Spanish project pages live in `site/es/<project>/` and must be edited together with the English ones.

Rebuild the brand files after changing a colour, the mark or the contact address in `brand/build.py`:

```sh
pip install fonttools brotli pillow
python3 brand/build.py
```

The company site text is written by hand. When you edit one language, edit the other.
