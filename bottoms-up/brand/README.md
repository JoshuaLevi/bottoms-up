# Bottoms Up brand kit

8-bit arcade cabinet. Every pixel is drawn by code from character grids, no generated
or stock art. Open `preview.png` for the whole kit on one sheet.

## What is where

| Path | What |
| --- | --- |
| `tokens.css` | Palette, font stacks, pixel box and button, scanlines, blink (respects reduced motion), lens look. |
| `fonts/` | Press Start 2P (display) and Pixelify Sans 400/700 (body), latin woff2 from @fontsource, with their OFL licenses. |
| `logo/wordmark-stacked*`, `logo/wordmark-line*` | The BOTTOMS UP wordmark with the mug. Transparent, and `-night` on #0d0b1e. |
| `sprites/` | 16 px sprites: `mug-4` (full) to `mug-0` (empty) for the drain animation, `water`, `heart` (the 1UP), `trophy`, `coin`, `crown`, `wine`, `shot`, `cocktail`. 24 px: `glasses` (front), `head-level` and `head-tilt` (the chug timer diagram). |
| `favicon.svg` | The full mug. |
| `apple-touch-icon.png` | 180 x 180, mug on night. |
| `og.png` | 1200 x 630 share image: wordmark, tagline, sprites, scanlines. |
| `preview.png` | Contact sheet: logos, sprites on night, cabinet and ink, palette, type. |
| `copy.md` | Voice, taglines, pitch, feature blurbs, water and high-score lines, FAQ, disclaimers. |

Every logo and sprite comes in three files: `name.png` (1x, one file pixel per art
pixel), `name-8x.png` (8x) and `name.svg` (whole-pixel paths, `crispEdges`). Scale
only by whole numbers with `image-rendering: pixelated` (class `bu-sprite` in
tokens.css); anything else blurs the edges.

## Rules in short

- Colors: only the nine tokens. Lens green only on pure black.
- One 1 px black outline on every sprite, so the set reads the same on night,
  cabinet and ink.
- Press Start 2P at multiples of 8 px. Pixelify Sans for body text.
- No blur, no soft shadows, no gradients except the scanlines.

## Regenerate

From `bottoms-up/`:

```sh
node brand/scripts/build.mjs     # sprites, logos, favicon (PNG + SVG)
python3 brand/scripts/compose.py # apple-touch-icon, og.png, preview.png (needs Pillow)
```

The grids live in `scripts/lib/sprites.mjs` (sprites) and `scripts/lib/wordmark.mjs`
(letters and logo layout); `scripts/lib/pixel.mjs` holds the palette, outline and the
dependency-free PNG and SVG writers.
