// The Bottoms Up sprite set. Each sprite is drawn as a fill grid without its outer
// outline; outline() then adds the same 1 px black outline to every sprite, so the
// outline weight is identical across the set. Inside a fill, '_' is a transparent
// pixel that does not get an outline (the empty inside of a glass), 'k' is a
// deliberate black detail (holes, slots, the glasses arm).
import { grid, outline, blank } from './pixel.mjs'

const finish = (g) => {
  const out = outline(g)
  return { w: out.w, h: out.h, px: out.px.map((r) => r.map((c) => (c === '_' ? '.' : c))) }
}

// '_' is allowed in fills on top of the palette.
const fillGrid = (rows, name) => grid(rows.map((r) => r.replaceAll('_', '.')), name) && {
  w: rows[0].length,
  h: rows.length,
  px: rows.map((r) => [...r]),
}

// --- Beer mug: 5 fill levels for the draining animation -------------------

const MUG_TOP_FULL = [
  '................',
  '................',
  '..fff..fff......',
  '.ffffffffff.....',
  '.ffffffffff.....',
]
const MUG_TOP_OPEN = [
  '................',
  '................',
  '................',
  '................',
  '................',
]
const HANDLE = ['.iii..', '.kki..', '.kki..', '.kki..', '.kki..', '.iii..']

// Builds the mug body (rows 5-13) for a liquid height of 0-8 rows.
function mugRows(level) {
  const rows = []
  for (let r = 5; r <= 12; r += 1) {
    const depth = 12 - r // 7 at the top row, 0 at the bottom row
    let inner
    if (depth >= level) inner = 'i_______' // empty glass, ink shine on the left
    else if (depth === level - 1 && level < 8) inner = 'ffffffff' // foam on the surface
    else inner = r === 5 ? 'ffffffff' : 'fbbbbbbb' // full mug: foam at the rim
    if (level === 8 && r === 7) inner = 'fbbbbfbb' // bubbles
    if (level >= 6 && r === 9) inner = 'fbbfbbbb'
    if (level >= 3 && level < 6 && r === 11) inner = 'fbbbbfbb'
    const handle = r >= 6 && r <= 11 ? HANDLE[r - 6] : '......'
    rows.push(`..${inner}${handle}`)
  }
  rows.push('..iiiiiiii......')
  rows.push('................', '................')
  return rows
}

export function mug(percent) {
  const level = Math.round((percent / 100) * 8)
  const top = level === 8 ? MUG_TOP_FULL : MUG_TOP_OPEN
  return finish(fillGrid([...top, ...mugRows(level)], `mug-${percent}`))
}

// --- Other drinks ------------------------------------------------------------

export const water = () =>
  finish(
    fillGrid(
      [
        '................',
        '................',
        '................',
        '...i_________...',
        '...i_________...',
        '...iiiiiiiiii...',
        '...iwwwwwwwww...',
        '...iwwwwwiwww...',
        '...iwwwwwwwww...',
        '....iwwwwwww....',
        '....iwwiwwww....',
        '....iwwwwwww....',
        '....iiiiiiii....',
        '....iiiiiiii....',
        '................',
        '................',
      ],
      'water',
    ),
  )

export const wine = () =>
  finish(
    fillGrid(
      [
        '................',
        '................',
        '...i_________...',
        '...i_________...',
        '...ihhhhhhhhh...',
        '...ihhhhhhhhh...',
        '....ihhhhhhh....',
        '.....hhhhhh.....',
        '......hhhh......',
        '.......ii.......',
        '.......ii.......',
        '.......ii.......',
        '.......ii.......',
        '....iiiiiiii....',
        '................',
        '................',
      ],
      'wine',
    ),
  )

export const shot = () =>
  finish(
    fillGrid(
      [
        '................',
        '................',
        '................',
        '................',
        '....i_______....',
        '....i_______....',
        '....ifffffff....',
        '....ibbbbbbb....',
        '....ibbbbbbb....',
        '.....ibbbbb.....',
        '.....ibbbbb.....',
        '.....iiiiii.....',
        '.....iiiiii.....',
        '................',
        '................',
        '................',
      ],
      'shot',
    ),
  )

export const cocktail = () =>
  finish(
    fillGrid(
      [
        '................',
        '.........hfh....',
        '........hfhfh...',
        '.......hfhfhfh..',
        '..........i.....',
        '..........i.....',
        '.ffffffffffffff.',
        '..ibbbbbbbbbbb..',
        '...ibbbbbbbbb...',
        '....ibbbbbbb....',
        '.....bbbbbb.....',
        '......bbbb......',
        '.......ii.......',
        '.......ii.......',
        '....iiiiiiii....',
        '................',
      ],
      'cocktail',
    ),
  )

// --- Arcade items ------------------------------------------------------------

export const trophy = () =>
  finish(
    fillGrid(
      [
        '................',
        '...ffffffffff...',
        '.bbbfbbkkbbbbbb.',
        '.bkbfbbbkbbbbkb.',
        '.bkbfbbbkbbbbkb.',
        '..bbfbbbkbbbbb..',
        '...bfbbkkkbbb...',
        '....fbbbbbbb....',
        '.....bbbbbb.....',
        '......bbbb......',
        '.......bb.......',
        '.......bb.......',
        '.....bbbbbb.....',
        '....bbbbbbbb....',
        '................',
        '................',
      ],
      'trophy',
    ),
  )

export const coin = () =>
  finish(
    fillGrid(
      [
        '................',
        '................',
        '......bbbb......',
        '....bfffbbbb....',
        '...bfbbbbbbbb...',
        '...fbbbkkbbbb...',
        '..bfbbbkkbbbbb..',
        '..bfbbbkkbbbbb..',
        '..bbbbbkkbbbbb..',
        '..bbbbbkkbbbbb..',
        '...bbbbkkbbbb...',
        '...bbbbbbbbbb...',
        '....bbbbbbbb....',
        '......bbbb......',
        '................',
        '................',
      ],
      'coin',
    ),
  )

export const heart = () =>
  finish(
    fillGrid(
      [
        '................',
        '................',
        '................',
        '..wwww....wwww..',
        '.wiiwww..wwwwww.',
        '.wiwwwwwwwwwwww.',
        '.wiwwwwwwwwwwww.',
        '.wwwwwwwwwwwwww.',
        '..wwwwwwwwwwww..',
        '...wwwwwwwwww...',
        '....wwwwwwww....',
        '.....wwwwww.....',
        '......wwww......',
        '.......ww.......',
        '................',
        '................',
      ],
      'heart',
    ),
  )

export const crown = () =>
  finish(
    fillGrid(
      [
        '................',
        '................',
        '................',
        '................',
        '..f....ff....f..',
        '..b....bb....b..',
        '..bb..bbbb..bb..',
        '..bbbbbbbbbbbb..',
        '..bhbbbwwbbbhb..',
        '..bbbbbbbbbbbb..',
        '..ffffffffffff..',
        '................',
        '................',
        '................',
        '................',
        '................',
      ],
      'crown',
    ),
  )

// --- Smart glasses, front view (24 px) -----------------------------------------

export const glasses = () =>
  finish(
    fillGrid(
      [
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '.iiiiiiiiiiiiiiiiiiiiii.',
        '.ikkkkkkkkiiiikkkkkkkki.',
        '.ikkkkkkkki..ikkkkkkkki.',
        '.ikklllllki..ikklllllki.',
        '.ikkkkkkkki..ikkkkkkkki.',
        '.ikklllkkki..ikklllkkki.',
        '.ikkkkkkkki..ikkkkkkkki.',
        '..iiiiiiii....iiiiiiii..',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
        '........................',
      ],
      'glasses',
    ),
  )

// --- Head in profile, wearing the glasses (24 px) -------------------------------

function line(g, [x0, y0], [x1, y1], ch) {
  const out = { w: g.w, h: g.h, px: g.px.map((r) => [...r]) }
  const steps = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0))
  for (let s = 0; s <= steps; s += 1) {
    const x = Math.round(x0 + ((x1 - x0) * s) / steps)
    const y = Math.round(y0 + ((y1 - y0) * s) / steps)
    if (x >= 0 && y >= 0 && x < g.w && y < g.h) out.px[y][x] = ch
  }
  return out
}

// --- Head in profile, drawn from shapes -----------------------------------------
// The skull, nose and chin are shapes in the head's own frame (u forward, v up).
// Each output pixel is turned back into that frame and tested, so a tilted head
// keeps a sharp nose and chin instead of the smear a pixel rotation gives.
const inTri = ([px, py], [[ax, ay], [bx, by], [cx, cy]]) => {
  const s = (x1, y1, x2, y2, x3, y3) => (x1 - x3) * (y2 - y3) - (x2 - x3) * (y1 - y3)
  const d1 = s(px, py, ax, ay, bx, by)
  const d2 = s(px, py, bx, by, cx, cy)
  const d3 = s(px, py, cx, cy, ax, ay)
  return !((d1 < 0 || d2 < 0 || d3 < 0) && (d1 > 0 || d2 > 0 || d3 > 0))
}
const NOSE = [[5.4, 1.6], [9.0, -0.6], [5.4, -1.4]]
const CHIN = [[3.0, -7.4], [6.9, -3.2], [6.4, -6.0]]

export function headProfile(tilt = 0) {
  const cx = 10.5
  const cy = 10.5
  const r = 7.2
  const a = (tilt * Math.PI) / 180
  // Screen pixel centre -> head frame (u, v), undoing a counter-clockwise tilt.
  const toLocal = (x, y) => {
    const dx = x - cx
    const dy = cy - y
    return [dx * Math.cos(a) + dy * Math.sin(a), -dx * Math.sin(a) + dy * Math.cos(a)]
  }
  const toScreen = ([u, v]) => [
    Math.floor(cx + u * Math.cos(a) - v * Math.sin(a)),
    Math.floor(cy - (u * Math.sin(a) + v * Math.cos(a))),
  ]
  const g = blank(24, 24)
  const set = ([x, y], ch) => {
    if (x >= 0 && y >= 0 && x < 24 && y < 24) g.px[y][x] = ch
  }
  for (let y = 16; y < 24; y += 1) for (let x = 11; x <= 14; x += 1) set([x, y], 'i')
  for (let y = 0; y < 24; y += 1) {
    for (let x = 0; x < 24; x += 1) {
      const p = toLocal(x + 0.5, y + 0.5)
      const [u, v] = p
      const skull = Math.hypot(u, v) <= r
      if (!skull && !inTri(p, NOSE) && !inTri(p, CHIN)) continue
      const deg = (Math.atan2(v, u) * 180) / Math.PI
      const hair = skull && (deg > 68 || deg < -130) && !(u > 2.5 && v < 4)
      set([x, y], hair ? 'b' : 'i')
    }
  }
  // Glasses: arm from the ear to a dark lens with a green glint; eye behind it; mouth.
  let out = line(g, toScreen([0.6, 1.2]), toScreen([5.2, 1.6]), 'k')
  out.px = out.px.map((row) => [...row])
  const put = (uv, ch) => {
    const [x, y] = toScreen(uv)
    if (x >= 0 && y >= 0 && x < 24 && y < 24) out.px[y][x] = ch
  }
  put([6.2, 1.6], 'l')
  put([6.2, 2.6], 'k')
  put([5.4, -3.6], 'k') // mouth
  put([-0.6, 0.0], 'k') // ear
  return finish(out)
}
