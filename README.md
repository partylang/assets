# Party assets

The icon, the logo, the banners and the colours of [Party](https://github.com/partylang/party).

The mark is a party popper. It stands alone as the icon and in front of the
name in the wordmark. There are two drawings of it: the full one, with
shading, for 64 pixels and up, and a flat one for small sizes, where shading
turns to mud.

<p align="center">
  <img src="logo/mark-dark.svg" alt="The Party mark on dark" width="180">
  &nbsp;&nbsp;
  <img src="logo/mark-light.svg" alt="The Party mark on light" width="180">
</p>

<p align="center">
  <img src="logo/mark-flat-dark.svg" alt="The flat Party mark on dark" width="72">
  &nbsp;&nbsp;
  <img src="logo/mark-flat-light.svg" alt="The flat Party mark on light" width="72">
  &nbsp;&nbsp;
  <img src="icon/party-flat.svg" alt="The flat party popper" width="32">
  &nbsp;
  <img src="icon/party-flat.svg" alt="" width="16">
</p>

<p align="center">
  <img src="logo/wordmark-dark.svg" alt="The Party wordmark on dark" width="48%">
  <img src="logo/wordmark-light.svg" alt="The Party wordmark on light" width="48%">
</p>

## Which file for what

| Use | File |
|---|---|
| Organisation or profile picture | [`logo/mark-dark-1024.png`](logo/mark-dark-1024.png) |
| Anything smaller than 64 pixels: a toolbar, a tab, a list | the flat popper, [`icon/party-flat.svg`](icon/party-flat.svg); on a square, [`logo/mark-flat-dark.svg`](logo/mark-flat-dark.svg), [`-light`](logo/mark-flat-light.svg) or [no background](logo/mark-flat.svg) (PNG at 32, 64 and 128 pixels) |
| Where only one colour is allowed | [`icon/party-mono.svg`](icon/party-mono.svg): the flat popper in the colour of the text around it |
| Favicon and app icons of a web page | [`icon/`](icon/): `favicon.ico`, `favicon.svg`, `icon-16.png` to `icon-512.png`, `site.webmanifest`; [`icon/install.html`](icon/install.html) has the tags for `<head>`. The favicon and the 16, 32 and 48 pixel icons are the flat popper; 180, 192 and 512 are the full one |
| The icon as a drawing, to put in another picture | [`icon/party-popper.svg`](icon/party-popper.svg) (full), [`icon/party-flat.svg`](icon/party-flat.svg) (flat) |
| On a light page | [`logo/mark-light.svg`](logo/mark-light.svg), [`logo/wordmark-light.svg`](logo/wordmark-light.svg) |
| On a dark page | [`logo/mark-dark.svg`](logo/mark-dark.svg), [`logo/wordmark-dark.svg`](logo/wordmark-dark.svg) |
| On your own background | [`logo/mark.svg`](logo/mark.svg), [`logo/wordmark.svg`](logo/wordmark.svg) (no background; the wordmark's letters are dark) |
| Repository "Social preview" | [`social/social-preview.png`](social/social-preview.png) (1280 × 640) |
| README banners | [`banner/hero-banner-light.svg`](banner/hero-banner-light.svg) and [`-dark`](banner/hero-banner-dark.svg), [`banner/org-banner-light.svg`](banner/org-banner-light.svg) and [`-dark`](banner/org-banner-dark.svg) |

Every logo comes as SVG and as PNG (marks at 128, 512 and 1024 pixels,
wordmarks at 1060 and 2120 pixels wide).

## Colours

Every colour is taken from the party popper.

| | Hex | Use |
|---|---|---|
| ![](https://img.shields.io/badge/-%20-9f00e8?style=flat-square) | `#9f00e8` | purple: the glow on dark grounds |
| ![](https://img.shields.io/badge/-%20-7000a3?style=flat-square) | `#7000a3` | deep purple: badges, links and accents on light; start of the gradient on light |
| ![](https://img.shields.io/badge/-%20-e100ff?style=flat-square) | `#e100ff` | violet: start of the gradient on dark; the lit side of the flat popper |
| ![](https://img.shields.io/badge/-%20-e81ca2?style=flat-square) | `#e81ca2` | magenta: charts, and Party's bar next to another program's |
| ![](https://img.shields.io/badge/-%20-ff40bf?style=flat-square) | `#ff40bf` | pink: highlighted words on dark |
| ![](https://img.shields.io/badge/-%20-ffcb4b?style=flat-square) | `#ffcb4b` | gold: second highlight on dark, the terminal prompt, end of the gradient on dark |
| ![](https://img.shields.io/badge/-%20-ff9214?style=flat-square) | `#ff9214` | orange: end of the gradient on light |
| ![](https://img.shields.io/badge/-%20-008ee6?style=flat-square) | `#008ee6` | blue: a third series in a figure |
| ![](https://img.shields.io/badge/-%20-150a1f?style=flat-square) | `#150a1f` | ink: dark ground, and text on light (the popper's darkest purple, taken almost to black) |
| ![](https://img.shields.io/badge/-%20-ffffff?style=flat-square) | `#ffffff` | paper: light ground, and text on dark |

The letter P carries a gradient: violet `#e100ff`, pink and gold on dark
grounds; deep purple, magenta and orange on light ones, where gold would not
show. Light grounds may take a little of the popper's cream (`#fbe07a`) or
pink; text on them is ink, never a colour. The full popper keeps its own
colours everywhere. The flat popper is drawn in these colours and no others:
a purple cone with a violet side and a deep purple mouth, and streamers and
dots in gold, orange, magenta, pink and blue.

Checked: magenta bars have at least 3:1 contrast on white and on the dark
chart surface, and stay apart from CPython's blue for colour-blind readers;
ink on white is 18:1, gold and pink on ink 12:1 and 6:1.

## The icon

The party popper is by [Sensa](https://sensa.co/emoji/), from
[SVG Repo](https://www.svgrepo.com/svg/434191/party-popper/), and is in the
public domain; it is used as it was drawn.

The flat popper has the shapes of the party popper in
[Twemoji](https://github.com/twitter/twemoji) (by Twitter, from
[SVG Repo](https://www.svgrepo.com/svg/406848/party-popper)), recoloured to
Party's colours. [`icon/ATTRIBUTION.txt`](icon/ATTRIBUTION.txt) has the
details and the licences of both.

## Changing them

`python3 build.py` redraws everything under `logo/` and the social preview.
The popper comes from `icon/party-popper.svg`; the letters are drawn as
strokes, not set in a font, so the logo looks the same on every machine. The
PNGs are made with headless Google Chrome. The banners are drawn in the main
repository, from its benchmark results (`docs/assets/build.py`), and copied
here; the social preview is the light hero banner on a ground of the popper's
cream. In `icon/` the script draws the flat popper (`party-flat.svg`,
`party-mono.svg`), `favicon.svg`, `favicon.ico` and the 16, 32 and 48 pixel
icons; the full popper and the larger icons are not redrawn.

## Licence

The logo, the wordmark and the banners are copyright © 2026
[Camouflage Networks, Inc.](https://camouflagenetworks.com/party) and released
under the [MIT licence](LICENSE). The full party popper is in the public
domain and the flat one comes from Twemoji, as above.
