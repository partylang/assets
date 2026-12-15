#!/usr/bin/env python3
"""Draws the Party logo set.

    python3 build.py

Writes the SVGs under logo/ and, if Google Chrome is installed, PNG versions
of them and the social preview. The mark is the party popper in
icon/party-popper.svg (see icon/ATTRIBUTION.txt). The letters are drawn as
strokes, not set in a font, so the logo looks the same everywhere.
"""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# The brand colours: all of them are the party popper's own (icon/party-popper.svg).
PURPLE, DEEP, VIOLET = "#9f00e8", "#7000a3", "#e100ff"
MAGENTA, PINK = "#e81ca2", "#ff40bf"
GOLD, CREAM, ORANGE = "#ffcb4b", "#fbe07a", "#ff9214"
BLUE, SKY = "#008ee6", "#80dafe"
# ... and the two neutrals: the popper's darkest purple, taken almost to black, and white.
INK, PAPER = "#150a1f", "#ffffff"

STROKE = 58
# P, on a 512 grid: cap height from y=150 to y=372.
P = "M118,372 V150 H190 a62,62 0 0 1 0,124 H118"
# a, r, t and y for the wordmark, in lower case, continuing to the right of the P.
ARTY = ("M436,236 V372 M436,304 a61,68 0 1 0 -122,0 a61,68 0 1 0 122,0  "
        "M530,372 V236 M530,300 a58,58 0 0 1 58,-58  M700,170 V372 M664,240 H744  M816,236 L876,372 M936,236 L846,440")


def popper(x, y, size):
    """The party popper, drawn in a square of `size` at (x, y). The file is
    used as it is: its own paths and gradients, on its 24 by 24 grid."""
    with open(os.path.join(HERE, "icon", "party-popper.svg"), encoding="utf-8") as f:
        inner = re.search(r"<svg[^>]*>(.*)</svg>", f.read(), re.S).group(1).strip()
    return f'<g transform="translate({x},{y}) scale({size / 24:.5f})">{inner}</g>'


def gradient(light=False):
    """Bottom-left to top-right across the letter P: violet, pink, gold on
    dark; the deeper purple, magenta and orange where the ground is light."""
    stops = [(0, VIOLET), (0.5, PINK), (1, GOLD)] if not light else [(0, DEEP), (0.55, MAGENTA), (1, ORANGE)]
    inner = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="party" gradientUnits="userSpaceOnUse" x1="90" y1="400" x2="290" y2="120">{inner}</linearGradient>'


def strokes(d, colour, width=STROKE):
    return (f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def backdrop(width, height, light=False):
    if light:
        return f'<rect width="{width}" height="{height}" fill="{PAPER}"/>'
    return (f'<rect width="{width}" height="{height}" fill="url(#bg)"/>'
            f'<ellipse cx="{width * 0.8:.0f}" cy="{height * 0.16:.0f}" rx="{width * 0.62:.0f}" ry="{height * 0.5:.0f}" fill="url(#glow)"/>')


DEFS_DARK = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a0f3f"/>'
             f'<stop offset="1" stop-color="{INK}"/></linearGradient>'
             f'<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{PURPLE}" stop-opacity="0.42"/>'
             f'<stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>')


def mark(background):
    """The square mark: the party popper. background: "dark", "light" or None for transparent."""
    light = background == "light"
    body = backdrop(512, 512, light) if background else ""
    # on a background the popper keeps a margin; on its own it fills the square, as the favicon does
    art = popper(56, 56, 400) if background else popper(26, 26, 460)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" '
            f'aria-label="Party"><defs>{DEFS_DARK if background == "dark" else ""}</defs>{body}{art}</svg>\n')


def wordmark(background):
    """The popper, then Party spelled out. background: "dark", "light", or None for transparent with dark letters."""
    light = background != "dark"
    ink = PAPER if background == "dark" else INK
    body = backdrop(1060, 560, background == "light") if background else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 560" width="1060" height="560" role="img" '
            f'aria-label="Party"><defs>{gradient(light)}{DEFS_DARK if background == "dark" else ""}</defs>{body}'
            f'<g transform="translate(2,48) scale(0.8)">{popper(44, 96, 330)}'
            f'<g transform="translate(291,0)">{strokes(P, "url(#party)")}{strokes(ARTY, ink)}</g></g></svg>\n')


def social():
    """The repository's social preview, 1280 by 640: the light hero banner on a ground of the popper's cream."""
    with open(os.path.join(HERE, "banner", "hero-banner-light.svg"), encoding="utf-8") as f:
        banner = f.read()
    banner = banner.replace('width="1200" height="420"', 'x="40" y="110" width="1200" height="420"', 1)
    banner = banner[banner.index("<svg"):]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640">'
            f'<rect width="1280" height="640" fill="#fff6dc"/>{banner}</svg>\n')


def rasterise(svg_path, png_path, width, height):
    """PNG of an SVG, drawn by headless Chrome on a transparent page."""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as page:
        page.write(f'<html><body style="margin:0;background:transparent"><img src="file://{svg_path}" '
                   f'style="width:{width}px;height:{height}px;display:block"></body></html>')
    try:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--default-background-color=00000000", f"--window-size={width},{height}",
                        f"--screenshot={png_path}", "file://" + page.name], capture_output=True, timeout=120)
    finally:
        os.unlink(page.name)


def main():
    out = os.path.join(HERE, "logo")
    os.makedirs(out, exist_ok=True)
    files = {"mark-dark": mark("dark"), "mark-light": mark("light"), "mark": mark(None),
             "wordmark-dark": wordmark("dark"), "wordmark-light": wordmark("light"), "wordmark": wordmark(None)}
    for name, text in files.items():
        with open(os.path.join(out, name + ".svg"), "w") as f:
            f.write(text)
    if not os.path.exists(CHROME):
        print("wrote the SVGs; Google Chrome is not installed, so no PNGs")
        return
    for name in files:
        sizes = [(1024, 1024), (512, 512), (128, 128)] if name.startswith("mark") else [(2120, 1120), (1060, 560)]
        for w, h in sizes:
            rasterise(os.path.join(out, name + ".svg"), os.path.join(out, f"{name}-{w}.png"), w, h)
    print("wrote", len(os.listdir(out)), "files to logo/")
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, encoding="utf-8") as f:
        f.write(social())
    try:
        rasterise(f.name, os.path.join(HERE, "social", "social-preview.png"), 1280, 640)
    finally:
        os.unlink(f.name)
    print("wrote social/social-preview.png")


if __name__ == "__main__":
    main()
