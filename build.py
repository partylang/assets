#!/usr/bin/env python3
"""Draws the Party logo set.

    python3 build.py

Writes the SVGs under logo/ and, if Google Chrome is installed, PNG versions
of them and the social preview. The mark is the party popper in
icon/party-popper.svg (see icon/ATTRIBUTION.txt). The letters are drawn as
strokes, not set in a font, so the logo looks the same everywhere.

There are two poppers. The full one (icon/party-popper.svg) has shading and is
for 64 pixels and up. The flat one is for small sizes, where shading turns to
mud: it is drawn here, from Twemoji's shapes in Party's colours, and written
to icon/party-flat.svg, icon/party-mono.svg (one colour) and the favicons.
"""
import os
import re
import struct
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


# The flat popper, on a 36 by 36 grid: the shapes of Twemoji's party popper
# (see icon/ATTRIBUTION.txt), each given one of the colours above.
FLAT = [
    (PURPLE, "M11.626 7.488a1.413 1.413 0 0 0-.268.395l-.008-.008L.134 33.141l.011.011c-.208.403.14 1.223.853 1.937c.713.713 1.533 1.061 1.936.853l.01.01L28.21 24.735l-.008-.009c.147-.07.282-.155.395-.269c1.562-1.562-.971-6.627-5.656-11.313c-4.687-4.686-9.752-7.218-11.315-5.656z"),     # the cone
    (VIOLET, "M13 12L.416 32.506l-.282.635l.011.011c-.208.403.14 1.223.853 1.937c.232.232.473.408.709.557L17 17l-4-5z"),     # the side that catches the light
    (DEEP, "M23.012 13.066c4.67 4.672 7.263 9.652 5.789 11.124c-1.473 1.474-6.453-1.118-11.126-5.788c-4.671-4.672-7.263-9.654-5.79-11.127c1.474-1.473 6.454 1.119 11.127 5.791z"),     # its mouth
    (ORANGE, "M18.59 13.609a.99.99 0 0 1-.734.215c-.868-.094-1.598-.396-2.109-.873c-.541-.505-.808-1.183-.735-1.862c.128-1.192 1.324-2.286 3.363-2.066c.793.085 1.147-.17 1.159-.292c.014-.121-.277-.446-1.07-.532c-.868-.094-1.598-.396-2.11-.873c-.541-.505-.809-1.183-.735-1.862c.13-1.192 1.325-2.286 3.362-2.065c.578.062.883-.057 1.012-.134c.103-.063.144-.123.148-.158c.012-.121-.275-.446-1.07-.532a.998.998 0 0 1-.886-1.102a.997.997 0 0 1 1.101-.886c2.037.219 2.973 1.542 2.844 2.735c-.13 1.194-1.325 2.286-3.364 2.067c-.578-.063-.88.057-1.01.134c-.103.062-.145.123-.149.157c-.013.122.276.446 1.071.532c2.037.22 2.973 1.542 2.844 2.735c-.129 1.192-1.324 2.286-3.362 2.065c-.578-.062-.882.058-1.012.134c-.104.064-.144.124-.148.158c-.013.121.276.446 1.07.532a1 1 0 0 1 .52 1.773z"),
    (MAGENTA, "M30.661 22.857c1.973-.557 3.334.323 3.658 1.478c.324 1.154-.378 2.615-2.35 3.17c-.77.216-1.001.584-.97.701c.034.118.425.312 1.193.095c1.972-.555 3.333.325 3.657 1.479c.326 1.155-.378 2.614-2.351 3.17c-.769.216-1.001.585-.967.702c.033.117.423.311 1.192.095a1 1 0 1 1 .54 1.925c-1.971.555-3.333-.323-3.659-1.479c-.324-1.154.379-2.613 2.353-3.169c.77-.217 1.001-.584.967-.702c-.032-.117-.422-.312-1.19-.096c-1.974.556-3.334-.322-3.659-1.479c-.325-1.154.378-2.613 2.351-3.17c.768-.215.999-.585.967-.701c-.034-.118-.423-.312-1.192-.096a1 1 0 1 1-.54-1.923z"),
    (BLUE, "M23.001 20.16a1.001 1.001 0 0 1-.626-1.781c.218-.175 5.418-4.259 12.767-3.208a1 1 0 1 1-.283 1.979c-6.493-.922-11.187 2.754-11.233 2.791a.999.999 0 0 1-.625.219z"),
    (GOLD, "M5.754 16a1 1 0 0 1-.958-1.287c1.133-3.773 2.16-9.794.898-11.364c-.141-.178-.354-.353-.842-.316c-.938.072-.849 2.051-.848 2.071a1 1 0 1 1-1.994.149c-.103-1.379.326-4.035 2.692-4.214c1.056-.08 1.933.287 2.552 1.057c2.371 2.951-.036 11.506-.542 13.192a1 1 0 0 1-.958.712z"),
]
FLAT_DOTS = [(BLUE, 25.5, 9.5, 1.5), (MAGENTA, 2, 18, 2), (PINK, 32.5, 19.5, 1.5), (BLUE, 23.5, 31.5, 1.5),
             (GOLD, 28, 4, 2), (GOLD, 32.5, 8.5, 1.5), (ORANGE, 29.5, 12.5, 1.5), (GOLD, 7.5, 23.5, 1.5)]


def flat_art(one_colour=False):
    """The flat popper's shapes. In one colour the mouth is cut out of the cone, so that it still reads as open."""
    if one_colour:
        cone, mouth = FLAT[0][1], FLAT[2][1]
        return (f'<mask id="open"><rect width="36" height="36" fill="#fff"/><path d="{mouth}" fill="#000"/></mask>'
                f'<path d="{cone}" mask="url(#open)"/>' + "".join(f'<path d="{d}"/>' for _, d in FLAT[3:])
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for _, x, y, r in FLAT_DOTS))
    return ("".join(f'<path fill="{c}" d="{d}"/>' for c, d in FLAT)
            + "".join(f'<circle fill="{c}" cx="{x}" cy="{y}" r="{r}"/>' for c, x, y, r in FLAT_DOTS))


def flat(one_colour=False):
    """The flat popper as a file of its own. The one-colour version takes the colour of the text around it."""
    fill = ' fill="currentColor"' if one_colour else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36"{fill} role="img" aria-label="Party">{flat_art(one_colour)}</svg>\n'


def flat_mark(background):
    """The flat popper on a square, for small sizes. background: "dark", "light" or None for transparent."""
    light = background == "light"
    body = backdrop(512, 512, light) if background else ""
    x, size = (76, 360) if background else (16, 480)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" '
            f'aria-label="Party"><defs>{DEFS_DARK if background == "dark" else ""}</defs>{body}'
            f'<g transform="translate({x},{x}) scale({size / 36:.5f})">{flat_art()}</g></svg>\n')


def ico(pngs):
    """A .ico file that holds the given PNG files: [(size, bytes)]."""
    head = struct.pack("<HHH", 0, 1, len(pngs))
    offset, entries, body = 6 + 16 * len(pngs), b"", b""
    for size, data in pngs:
        entries += struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
        body += data
    return head + entries + body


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
    icons = os.path.join(HERE, "icon")
    os.makedirs(out, exist_ok=True)
    for name, text in {"party-flat.svg": flat(), "party-mono.svg": flat(True), "favicon.svg": flat()}.items():
        with open(os.path.join(icons, name), "w") as f:
            f.write(text)
    files = {"mark-dark": mark("dark"), "mark-light": mark("light"), "mark": mark(None),
             "mark-flat-dark": flat_mark("dark"), "mark-flat-light": flat_mark("light"), "mark-flat": flat_mark(None),
             "wordmark-dark": wordmark("dark"), "wordmark-light": wordmark("light"), "wordmark": wordmark(None)}
    for name, text in files.items():
        with open(os.path.join(out, name + ".svg"), "w") as f:
            f.write(text)
    if not os.path.exists(CHROME):
        print("wrote the SVGs; Google Chrome is not installed, so no PNGs")
        return
    for name in files:
        sizes = ([(128, 128), (64, 64), (32, 32)] if name.startswith("mark-flat")
                 else [(1024, 1024), (512, 512), (128, 128)] if name.startswith("mark") else [(2120, 1120), (1060, 560)])
        for w, h in sizes:
            rasterise(os.path.join(out, name + ".svg"), os.path.join(out, f"{name}-{w}.png"), w, h)
    print("wrote", len(os.listdir(out)), "files to logo/")
    # the small favicons are the flat popper; 180, 192 and 512 stay the full one and are not redrawn here
    small = []
    for size in (16, 32, 48):
        png = os.path.join(icons, f"icon-{size}.png")
        rasterise(os.path.join(icons, "party-flat.svg"), png, size, size)
        with open(png, "rb") as f:
            small.append((size, f.read()))
    with open(os.path.join(icons, "favicon.ico"), "wb") as f:
        f.write(ico(small))
    print("wrote the flat popper and the small favicons to icon/")
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, encoding="utf-8") as f:
        f.write(social())
    try:
        rasterise(f.name, os.path.join(HERE, "social", "social-preview.png"), 1280, 640)
    finally:
        os.unlink(f.name)
    print("wrote social/social-preview.png")


if __name__ == "__main__":
    main()
