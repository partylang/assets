#!/usr/bin/env python3
"""Draws the Party logo set.

    python3 build.py

Writes the SVGs under logo/ and, if Google Chrome is installed, PNG versions
of them. The letters are drawn as strokes, not set in a font, so the logo
looks the same everywhere.
"""
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# The brand colours.
RED, ORANGE, YELLOW = "#ff2d55", "#ff8a00", "#ffd60a"
INK, PAPER = "#0e0c12", "#ffffff"

STROKE = 58
# P, on a 512 grid: cap height from y=150 to y=372.
P = "M118,372 V150 H190 a62,62 0 0 1 0,124 H118"
# a, r, t and y for the wordmark, in lower case, continuing to the right of the P.
ARTY = ("M436,236 V372 M436,304 a61,68 0 1 0 -122,0 a61,68 0 1 0 122,0  "
        "M530,372 V236 M530,300 a58,58 0 0 1 58,-58  M700,170 V372 M664,240 H744  M816,236 L876,372 M936,236 L846,440")


def gradient(light=False):
    """Bottom-left to top-right across the letters P and A."""
    stops = [(0, RED), (0.6, ORANGE), (1, YELLOW)] if not light else [(0, "#f0123f"), (0.7, "#f26a00"), (1, "#f59a00")]
    inner = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="fire" gradientUnits="userSpaceOnUse" x1="100" y1="390" x2="440" y2="130">{inner}</linearGradient>'


def strokes(d, colour, width=STROKE):
    return (f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def confetti(light=False):
    """Three specks above the A: it is a party."""
    c1, c2, c3 = (YELLOW, ORANGE, RED) if not light else ("#f59a00", "#f26a00", "#f0123f")
    return (f'<circle cx="446" cy="118" r="15" fill="{c1}"/><circle cx="398" cy="78" r="10" fill="{c2}"/>'
            f'<rect x="452" y="182" width="20" height="20" rx="4" transform="rotate(20 462 192)" fill="{c3}"/>')


def backdrop(width, height, light=False):
    if light:
        return f'<rect width="{width}" height="{height}" fill="{PAPER}"/>'
    return (f'<rect width="{width}" height="{height}" fill="url(#bg)"/>'
            f'<ellipse cx="{width * 0.8:.0f}" cy="{height * 0.16:.0f}" rx="{width * 0.62:.0f}" ry="{height * 0.5:.0f}" fill="url(#glow)"/>')


DEFS_DARK = ('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b0a0c"/>'
             f'<stop offset="1" stop-color="{INK}"/></linearGradient>'
             '<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff5a1f" stop-opacity="0.42"/>'
             '<stop offset="1" stop-color="#ff5a1f" stop-opacity="0"/></radialGradient>')


def mark(background):
    """The square mark. background: "dark", "light" or None for transparent."""
    light = background == "light"
    body = backdrop(512, 512, light) if background else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" '
            f'aria-label="Party"><defs>{gradient(light)}{DEFS_DARK if background == "dark" else ""}</defs>{body}'
            f'<g transform="translate(62,-5)">{strokes(P, "url(#fire)")}</g><g transform="translate(-20,-5)">{confetti(light)}</g></svg>\n')


def wordmark(background):
    """Party spelled out. background: "dark", "light", or None for transparent with dark letters."""
    light = background != "dark"
    ink = PAPER if background == "dark" else INK
    body = backdrop(1060, 560, background == "light") if background else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 560" width="1060" height="560" role="img" '
            f'aria-label="Party"><defs>{gradient(light)}{DEFS_DARK if background == "dark" else ""}</defs>{body}'
            f'<g transform="translate(30,12)">{strokes(P, "url(#fire)")}{strokes(ARTY, ink)}{confetti(light)}</g></svg>\n')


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


if __name__ == "__main__":
    main()
