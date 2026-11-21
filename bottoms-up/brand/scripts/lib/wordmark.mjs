// The BOTTOMS UP wordmark: chunky 2 px stem letters on a 7 px cap height, filled
// like a beer (foam head on the top two rows), a black outline and a hot pink hard
// shadow. Only the letters the name needs are drawn.
import { blank, stamp, outline } from './pixel.mjs'
import { mug } from './sprites.mjs'

const LETTERS = {
  B: ['#####.', '##..##', '##..##', '#####.', '##..##', '##..##', '#####.'],
  O: ['.####.', '##..##', '##..##', '##..##', '##..##', '##..##', '.####.'],
  T: ['######', '..##..', '..##..', '..##..', '..##..', '..##..', '..##..'],
  M: ['##...##', '###.###', '#######', '##.#.##', '##...##', '##...##', '##...##'],
  S: ['.#####', '##....', '##....', '.####.', '....##', '....##', '#####.'],
  U: ['##..##', '##..##', '##..##', '##..##', '##..##', '##..##', '.####.'],
  P: ['#####.', '##..##', '##..##', '#####.', '##....', '##....', '##....'],
}
const CAP = 7
const GAP = 1
const SPACE = 4

// Fill only: foam on the top two rows, beer below.
function lettersFill(text) {
  const width = [...text].reduce((w, ch, i) => w + (ch === ' ' ? SPACE : LETTERS[ch][0].length) + (i ? GAP : 0), 0)
  const g = blank(width, CAP)
  let x = 0
  ;[...text].forEach((ch, i) => {
    if (i) x += GAP
    if (ch === ' ') {
      x += SPACE
      return
    }
    const rows = LETTERS[ch]
    rows.forEach((row, y) => {
      ;[...row].forEach((c, dx) => {
        if (c === '#') g.px[y][x + dx] = y < 2 ? 'f' : 'b'
      })
    })
    x += rows[0].length
  })
  return g
}

// Recolors every filled pixel of a grid.
const tint = (g, ch) => ({ w: g.w, h: g.h, px: g.px.map((r) => r.map((c) => (c === '.' ? '.' : ch))) })

// Outlined letters on one solid black plate with a two step hot pink extrusion down
// and right, then a final black outline so it also reads on a light background.
// Result is (w + 6) x (CAP + 6).
// A letter-shaped plate let the pink extrusion poke up between T and T, where it
// read as an extra letter I. A marquee plate (rectangle, corners cut) avoids that.
export function word(text) {
  const inner = lettersFill(text)
  const pw = inner.w + 4
  const ph = inner.h + 2
  let plate = blank(pw, ph, 'k')
  for (const [x, y] of [[0, 0], [pw - 1, 0], [0, ph - 1], [pw - 1, ph - 1]]) plate.px[y][x] = '.'
  plate = stamp(plate, inner, 2, 1)
  const shadow = tint(plate, 'h')
  let g = blank(plate.w + 2, plate.h + 2)
  g = stamp(g, shadow, 2, 2)
  g = stamp(g, shadow, 1, 1)
  g = stamp(g, plate, 0, 0)
  return outline(stamp(blank(g.w + 2, g.h + 2), g, 1, 1))
}

const centerX = (outer, inner) => Math.floor((outer - inner) / 2)

// One line: the full mug, then BOTTOMS UP, centred on the mug's height.
export function logoLine() {
  const m = mug(100)
  const w = word('BOTTOMS UP')
  const width = m.w + 1 + w.w
  const height = Math.max(m.h, w.h)
  let g = blank(width, height)
  g = stamp(g, m, 0, Math.floor((height - m.h) / 2))
  g = stamp(g, w, m.w + 1, Math.floor((height - w.h) / 2) + 1)
  return g
}

// Stacked: the mug on top, BOTTOMS, then UP.
export function logoStacked() {
  const m = mug(100)
  const top = word('BOTTOMS')
  const bottom = word('UP')
  const width = Math.max(m.w, top.w, bottom.w)
  const height = m.h + top.h + bottom.h - 2
  let g = blank(width, height)
  g = stamp(g, m, centerX(width, m.w) + 2, 0)
  g = stamp(g, top, centerX(width, top.w), m.h - 1)
  g = stamp(g, bottom, centerX(width, bottom.w), m.h + top.h - 3)
  return g
}
