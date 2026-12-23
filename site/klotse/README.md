# Klotse website

A static user guide with screenshots. It is plain HTML and CSS with no build step.

- `index.html`: the guide.
- `developers.html`: plugins, versions and contributing.
- `../styles.css`, `../project.css` and `../prefs.js`: the styles, fonts and light/dark button that all project pages share.
- `assets/`: the Klotse logo.
- `screenshots/`: the pictures the guide uses. Their data is invented.

## Brand

The site follows the Kalium Software guidelines ([brand/guidelines.html](../../brand/guidelines.html)): lilac, cobalt, ink and mist as flat colours, Familjen Grotesk and Hanken Grotesk, and the spectrum strip above the footer. The Klotse logo keeps its own colours.

In the text, say what Klotse does and name its limits. Leave out superlatives and claims the source code cannot back.

## View it locally

Run `python3 -m http.server -d site 8000` in the repository root and open http://localhost:8000/klotse/. The page needs the shared files one folder up.

## Publish

The Kalium Software **Website** workflow publishes this folder at https://kaliumsoft.dev/klotse/.

## Regenerate the new screenshots

From a Klotse application checkout next to the `kaliumsoft` checkout, run:

```sh
PYTHONPATH=src python scripts/capture_guide_screenshots.py --output ../dot_github/site/klotse/screenshots
PYTHONPATH=src python scripts/capture_guide_screenshots.py --output ../dot_github/site/klotse/screenshots --theme Daylight
```

The script renders the main window, the Details YAML view, the Source… dialog, the Port forwards tab, the Metrics query window and the Add clusters from the cloud dialog, offscreen and with invented data. The cloud dialog uses a fake AWS CLI, so no cloud is contacted. The Daylight run writes to the `daylight/` subfolder. The older screenshots (`08`–`11`) are copies of the ones in the Klotse application checkout's `screens/` folder, which `scripts/capture_screenshots.py` produces.

Screenshots of a real cluster would show real names and data, so keep them out of the repository.
