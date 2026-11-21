// Draws the whole brand kit from the grids in lib/. Run: node brand/scripts/build.mjs
// Every PNG is nearest-neighbour scaled from a 1x grid, so edges stay hard.
import { mkdirSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { toPNG, toSVG, fill, pad, blank, stamp, grid } from './lib/pixel.mjs'
import * as S from './lib/sprites.mjs'
import { logoLine, logoStacked } from './lib/wordmark.mjs'

const BRAND = join(dirname(fileURLToPath(import.meta.url)), '..')
const SCALE = 8

const write = (rel, data) => {
  const path = join(BRAND, rel)
  mkdirSync(dirname(path), { recursive: true })
  writeFileSync(path, data)
}

// Writes name.png (1x), name-8x.png and name.svg into a folder.
function exportArt(folder, name, g, title) {
  write(`${folder}/${name}.png`, toPNG(g, 1))
  write(`${folder}/${name}-8x.png`, toPNG(g, SCALE))
  write(`${folder}/${name}.svg`, toSVG(g, SCALE, title))
}

export const SPRITES = {
  'mug-0': () => S.mug(0),
  'mug-1': () => S.mug(25),
  'mug-2': () => S.mug(50),
  'mug-3': () => S.mug(75),
  'mug-4': () => S.mug(100),
  water: S.water,
  heart: S.heart,
  trophy: S.trophy,
  coin: S.coin,
  crown: S.crown,
  wine: S.wine,
  shot: S.shot,
  cocktail: S.cocktail,
  glasses: S.glasses,
  'head-level': () => S.headProfile(0),
  'head-tilt': () => S.headProfile(35),
}

for (const [name, make] of Object.entries(SPRITES)) exportArt('sprites', name, make(), name)

// Logos: transparent and on the night color (with a margin so it breathes).
const LOGOS = { 'wordmark-stacked': logoStacked(), 'wordmark-line': logoLine() }
for (const [name, g] of Object.entries(LOGOS)) {
  exportArt('logo', name, g, 'Bottoms Up')
  exportArt('logo', `${name}-night`, fill(pad(g, 4, 4), 'n'), 'Bottoms Up')
}

// The draining mug as one strip, full to empty, for CSS steps() animation.
const frames = [100, 75, 50, 25, 0].map((p) => S.mug(p))
const strip = frames.reduce((g, f, i) => stamp(g, f, i * 16, 0), blank(16 * frames.length, 16))
write('sprites/mug-drain-strip.png', toPNG(strip, 1))
write('sprites/mug-drain-strip-8x.png', toPNG(strip, SCALE))

// Foam head tile for the site's trailer mug: a bumpy pixel top, repeated sideways.
const foam = grid(['..ff..', '.ffff.', 'ffffff', 'ffffff', 'ffffff'], 'foam-tile')
write('sprites/foam-tile.png', toPNG(foam, 1))
write('sprites/foam-tile-4x.png', toPNG(foam, 4))

// Favicon: the full mug, crisp at any size because the SVG is whole-pixel paths.
write('favicon.svg', toSVG(S.mug(100), 2, 'Bottoms Up'))

console.log('done')
