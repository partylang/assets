# PArty assets

The logo, the banners and the colours of [PArty](https://github.com/partylang/party).

<p align="center">
  <img src="logo/mark-dark.svg" alt="The PArty mark on dark" width="180">
  &nbsp;&nbsp;
  <img src="logo/mark-light.svg" alt="The PArty mark on light" width="180">
</p>

<p align="center">
  <img src="logo/wordmark-dark.svg" alt="The PArty wordmark on dark" width="48%">
  <img src="logo/wordmark-light.svg" alt="The PArty wordmark on light" width="48%">
</p>

## Which file for what

| Use | File |
|---|---|
| Organisation or profile picture | [`logo/mark-dark-1024.png`](logo/mark-dark-1024.png) |
| Small icon, favicon | [`logo/mark-dark-128.png`](logo/mark-dark-128.png) |
| On a light page | [`logo/mark-light.svg`](logo/mark-light.svg), [`logo/wordmark-light.svg`](logo/wordmark-light.svg) |
| On a dark page | [`logo/mark-dark.svg`](logo/mark-dark.svg), [`logo/wordmark-dark.svg`](logo/wordmark-dark.svg) |
| On your own background | [`logo/mark.svg`](logo/mark.svg), [`logo/wordmark.svg`](logo/wordmark.svg) (no background; the wordmark's letters are dark) |
| Repository "Social preview" | [`social/social-preview.png`](social/social-preview.png) (1280 × 640) |
| README banners | [`banner/hero-banner.svg`](banner/hero-banner.svg), [`banner/org-banner.svg`](banner/org-banner.svg) |

Every logo comes as SVG and as PNG (marks at 128, 512 and 1024 pixels,
wordmarks at 1060 and 2120 pixels wide).

## Colours

| | Hex | Use |
|---|---|---|
| ![](https://img.shields.io/badge/-%20-ff2d55?style=flat-square) | `#ff2d55` | start of the gradient |
| ![](https://img.shields.io/badge/-%20-ff8a00?style=flat-square) | `#ff8a00` | middle of the gradient |
| ![](https://img.shields.io/badge/-%20-ffd60a?style=flat-square) | `#ffd60a` | end of the gradient |
| ![](https://img.shields.io/badge/-%20-e76624?style=flat-square) | `#e76624` | charts and accents on dark |
| ![](https://img.shields.io/badge/-%20-0e0c12?style=flat-square) | `#0e0c12` | background, dark letters |

On light backgrounds the gradient is darkened (`#f0123f` to `#f59a00`) so that
it stays readable.

## Changing them

`python3 build.py` redraws everything under `logo/`. The letters are drawn as
strokes, not set in a font, so the logo looks the same on every machine. The
PNGs are made with headless Google Chrome. The banners are drawn in the main
repository, from its benchmark results (`docs/assets/build.py`), and copied
here.
