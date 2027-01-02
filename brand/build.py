#!/usr/bin/env python3
"""Rebuild every logo, stationery and social file from the one mark defined here.

Needs: pip install fonttools brotli pillow, and a Chromium (set CHROME if it is not Playwright's).
"""
import glob, os, subprocess, tempfile
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.subset import Options, Subsetter
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site" / "assets"
INK, COBALT, LILAC, WHITE = "#17122B", "#2233A6", "#C9A4F4", "#FFFFFF"
CONTACT, DOMAIN = "github.com/kaliumsoft", "kaliumsoft.dev"

MARK = "M10 60C8 42 9 26 20 14C19 24 21 30 22 36V60z M22 40C23 24 44 22 46 2C60 20 55 34 39 39L56 60H40L22 40z"

# Potassium emission lines: wavelength in nm, drawn width in nm. The wide ones are the strong ones.
LINES = [(404.4, 5), (509, 1), (534, 1.5), (580.2, 2), (693, 1.5), (766.5, 2.6), (769.9, 5)]

# The preview card of each project website, shown where its link is shared.
PROJECTS = {
    "dvbbridge": ("DVB Bridge", "Broadcast TV, on your network"),
    "kaliumstorage": ("KaliumStorage", "Self-hosted file server"),
    "kaliumdrive": ("KaliumDrive", "Your KaliumStorage folders, on your computer"),
    "klotse": ("Klotse", "Manage Kubernetes clusters from your desktop"),
    "kaliumterm": ("KaliumTerm", "All your servers in one window"),
    "plex2ceol": ("plex2ceol", "Plex music on your Denon CEOL"),
    "tagalong": ("Tagalong", "GPS, clock sync and photos for the Nikon D780"),
}


def chrome():
    found = os.environ.get("CHROME") or next(iter(sorted(glob.glob(
        str(Path.home() / ".cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")), reverse=True)), None)
    if not found:
        raise SystemExit("No Chromium found. Set CHROME=/path/to/chrome.")
    return found


def render(html, out, w=None, h=None, scale=1):
    """PNG when a size is given, otherwise PDF using the page's own @page size."""
    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=HERE, delete=False) as f:
        f.write(html)
    args = [chrome(), "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=2000"]
    args += ([f"--window-size={w},{h}", f"--force-device-scale-factor={scale}",
              "--default-background-color=00000000", f"--screenshot={out}"] if w
             else ["--no-pdf-header-footer", f"--print-to-pdf={out}"])
    try:
        subprocess.run([*args, f"file://{f.name}"], check=True, stderr=subprocess.DEVNULL)
    finally:
        os.unlink(f.name)


def wordmark(text="Kalium Software", size=46, x=74, baseline=48):
    font = instantiateVariableFont(TTFont(HERE / "fonts/FamiljenGrotesk.ttf"), {"wght": 600})
    glyphs, cmap, s = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    d = ""
    for ch in text:
        g, pen = cmap[ord(ch)], SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        glyphs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        d += pen.getCommands()
        x += glyphs[g].width * s - 0.35  # slight tightening for display size
    return d, x


def svg(path, w, fill, h=64, bg=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h}" role="img" aria-label="Kalium Software">'
            f'{bg}<path fill="{fill}" d="{path}"/></svg>\n')


def spectrum(colour, height="100%", style=""):
    bars = "".join(f'<rect x="{nm - 395:g}" width="{w}" height="10"/>' for nm, w in LINES)
    return (f'<svg viewBox="0 0 400 10" preserveAspectRatio="none" fill="{colour}" '
            f'style="display:block;width:100%;height:{height};{style}">{bars}</svg>')


CSS = f"""<meta charset="utf-8"><style>
@font-face{{font-family:Familjen;src:url(fonts/FamiljenGrotesk.ttf);font-weight:400 700}}
@font-face{{font-family:Hanken;src:url(fonts/HankenGrotesk.ttf);font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}html,body{{height:100%}}
body{{font-family:Hanken,sans-serif;color:{INK};background:#fff;-webkit-print-color-adjust:exact;position:relative;overflow:hidden}}
b,h1{{font-family:Familjen,sans-serif;font-weight:600}}h1{{line-height:1.02;letter-spacing:-.02em}}
.abs{{position:absolute}}</style>"""


def mark(colour, style):
    return f'<svg class="abs" viewBox="8 2 50 58" fill="{colour}" style="{style}"><path d="{MARK}"/></svg>'


def main():
    word, end = wordmark()
    width = round(end + 1)
    lockup = MARK + word
    for name, colour in dict(ink=INK, cobalt=COBALT, lilac=LILAC, white=WHITE).items():
        (HERE / f"logo/mark-{name}.svg").write_text(svg(MARK, 64, colour))
        (HERE / f"logo/logo-{name}.svg").write_text(svg(lockup, width, colour))
        render(f'<style>*{{margin:0}}svg{{display:block;width:100vw}}</style>{svg(lockup, width, colour)}',
               HERE / f"logo/logo-{name}.png", width * 4, 256)
    # Square icon: the mark sits optically centred on cobalt.
    icon = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path fill="{0}" d="M0 0h100v100H0z"/>'
            '<path fill="{1}" transform="translate(17.500 19)" d="{2}"/></svg>\n').format(COBALT, LILAC, MARK)
    (HERE / "logo/icon.svg").write_text(icon)
    (SITE / "favicon.svg").write_text(icon)
    render(f"<style>*{{margin:0}}svg{{display:block;width:100vw}}</style>{icon}", HERE / "logo/icon-1024.png", 1024, 1024)
    big = Image.open(HERE / "logo/icon-1024.png").convert("RGB")
    big.resize((180, 180), Image.LANCZOS).save(SITE / "apple-touch-icon.png")
    big.resize((256, 256), Image.LANCZOS).save(HERE.parent / "site/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    (SITE / "logo.svg").write_text(svg(lockup, width, INK))
    (SITE / "logo-lilac.svg").write_text(svg(lockup, width, LILAC))
    Image.open(HERE / "logo/logo-ink.png").resize((width, 64), Image.LANCZOS).save(SITE / "logo-email.png")

    for name in ("FamiljenGrotesk", "HankenGrotesk"):
        font, opts = TTFont(HERE / f"fonts/{name}.ttf"), Options()
        opts.flavor, opts.layout_features = "woff2", ["*"]
        sub = Subsetter(opts)
        sub.populate(unicodes=[*range(0x20, 0x7F), *range(0xA0, 0x180), 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026])
        sub.subset(font)
        font.flavor = "woff2"
        font.save(SITE / f"{name}.woff2")

    # Business card: 85 x 55 mm with 3 mm bleed, so the page is 91 x 61 mm.
    page = "<style>@page{size:91mm 61mm;margin:0}section{position:relative;width:91mm;height:61mm;overflow:hidden;break-after:page}section:last-child{break-after:auto}</style>"
    front = f'<section style="background:{COBALT}">{mark(LILAC, "height:74mm;left:33mm;top:-4mm")}<b class="abs" style="left:9mm;bottom:9mm;color:#fff;font-size:12pt;line-height:1.1">Kalium<br>Software</b></section>'
    back = f'''<section style="background:#fff"><div class="abs" style="left:9mm;top:9mm"><b style="font-size:14pt">Your Name</b><div style="font-size:8.5pt;margin-top:.6mm">Role</div></div>
<div class="abs" style="left:9mm;bottom:17mm;font-size:8.5pt;line-height:1.5">{CONTACT}<br>{DOMAIN}</div>
<div class="abs" style="left:0;right:0;bottom:0;height:11mm;background:{COBALT}">{spectrum(LILAC)}</div></section>'''
    card = CSS + page + "<style>html,body{height:auto;overflow:visible}</style>" + front + back
    render(card, HERE / "stationery/business-card.pdf")
    render(card, HERE / "stationery/business-card.png", 344, 461, 3)

    letter = CSS + f'''<style>@page{{size:A4;margin:0}}body{{width:210mm;height:297mm}}p{{margin-bottom:4mm}}</style>
<div class="abs" style="left:25mm;top:18mm;width:62mm">{svg(lockup, width, INK)}</div>
<div class="abs" style="left:25mm;top:52mm;width:150mm;font-size:10.5pt;line-height:1.55"><p>Date</p><p>Recipient<br>Company<br>Address</p><p style="margin-top:10mm"><b style="font-size:13pt">Subject</b></p><p>Letter text starts here. Set it in Hanken Grotesk at 10.5 pt, or in Arial where the font is not installed.</p><p style="margin-top:10mm">Your Name<br>Role</p></div>
<div class="abs" style="left:25mm;bottom:20mm;font-size:8.5pt">{CONTACT} &nbsp; {DOMAIN}</div>
<div class="abs" style="left:0;right:0;bottom:0;height:9mm;background:{COBALT}">{spectrum(LILAC)}</div>'''
    render(letter, HERE / "stationery/letterhead.pdf")
    render(letter, HERE / "stationery/letterhead.png", 794, 1123, 1.5)

    (HERE / "stationery/email-signature.html").write_text(f'''<!DOCTYPE html><meta charset="utf-8"><title>Email signature</title>
<table cellpadding="0" cellspacing="0" style="font-family:Arial,sans-serif;font-size:14px;line-height:20px;color:{INK}">
<tr><td style="padding-bottom:10px"><strong>Your Name</strong><br>Role</td></tr>
<tr><td style="padding-bottom:8px"><img src="https://{DOMAIN}/assets/logo-email.png" width="{width // 2}" height="32" alt="Kalium Software" style="display:block;border:0"></td></tr>
<tr><td><a href="https://{CONTACT}" style="color:{COBALT}">{CONTACT}</a><br><a href="https://{DOMAIN}" style="color:{COBALT}">{DOMAIN}</a></td></tr></table>
''')

    def banner(out, w, h, title, size, mark_h, right, top):
        render(CSS + f'''<body style="background:{COBALT}">{mark(LILAC, f"height:{mark_h}px;right:{right}px;top:{top}px")}
<div class="abs" style="left:{w * .06:g}px;top:50%;transform:translateY(-50%);color:#fff"><h1 style="font-size:{size}px;max-width:{w * .5:g}px">{title}</h1></div>''', out, w, h)

    line = "Software that runs on your own machines"
    banner(SITE / "og.png", 1200, 630, f'Kalium Software<div style="color:{LILAC};margin-top:.35em;font-size:.62em;line-height:1.15">{line}</div>', 74, 700, -110, -30)
    for slug, (name, what) in PROJECTS.items():
        banner(SITE / f"og-{slug}.png", 1200, 630, f'{name}<div style="color:{LILAC};margin-top:.35em;font-size:.5em;line-height:1.15">{what}</div>'
               '<div style="margin-top:1.6em;font:400 .36em Hanken;letter-spacing:0">Kalium Software</div>', 92, 700, -110, -30)
    banner(HERE / "social/x-header-1500x500.png", 1500, 500, line, 66, 640, 40, -60)
    banner(HERE / "social/linkedin-cover-1128x191.png", 1128, 191, line, 36, 300, 60, -50)
    big.resize((800, 800), Image.LANCZOS).save(HERE / "social/avatar-800.png")


if __name__ == "__main__":
    main()
