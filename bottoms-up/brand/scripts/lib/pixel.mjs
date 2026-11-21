// Tiny pixel-art toolkit: character grids in the brand palette, outlines, rotation,
// PNG (no dependencies, zlib only) and SVG export. Every sprite is a grid of palette
// characters so each pixel stays a deliberate choice.
import { deflateSync } from 'node:zlib'

// The brand palette, one character per color. '.' is transparent.
export const PALETTE = {
  k: '#000000', // outline
  n: '#0d0b1e', // night
  c: '#1a1638', // cabinet
  i: '#f4f1de', // ink
  b: '#ffb000', // beer
  f: '#fff3c4', // foam
  w: '#29d3ff', // water
  h: '#ff3d8b', // hot
  l: '#3dff6e', // lens
}

const rgb = (hex) => [1, 3, 5].map((o) => parseInt(hex.slice(o, o + 2), 16))

// Parses rows of palette characters into a grid and fails loudly on bad input,
// because a silently ragged row would shift every pixel after it.
export function grid(rows, name = 'grid') {
  const w = rows[0].length
  rows.forEach((row, y) => {
    if (row.length !== w) throw new Error(`${name}: row ${y} is ${row.length} wide, expected ${w}`)
    for (const ch of row) {
      if (ch !== '.' && !PALETTE[ch]) throw new Error(`${name}: unknown color '${ch}' in row ${y}`)
    }
  })
  return { w, h: rows.length, px: rows.map((r) => [...r]) }
}

export const blank = (w, h, ch = '.') => ({ w, h, px: Array.from({ length: h }, () => Array(w).fill(ch)) })

export const get = (g, x, y) => (x < 0 || y < 0 || x >= g.w || y >= g.h ? '.' : g.px[y][x])

// Returns a new grid with `src` drawn on top of `dst` at (ox, oy); transparent pixels skip.
export function stamp(dst, src, ox, oy) {
  const out = { w: dst.w, h: dst.h, px: dst.px.map((r) => [...r]) }
  for (let y = 0; y < src.h; y += 1) {
    for (let x = 0; x < src.w; x += 1) {
      const ch = src.px[y][x]
      const tx = x + ox
      const ty = y + oy
      if (ch === '.' || tx < 0 || ty < 0 || tx >= out.w || ty >= out.h) continue
      out.px[ty][tx] = ch
    }
  }
  return out
}

// Adds a one pixel outline around every filled pixel (8-neighbour, so corners close).
export function outline(g, ch = 'k') {
  const out = { w: g.w, h: g.h, px: g.px.map((r) => [...r]) }
  for (let y = 0; y < g.h; y += 1) {
    for (let x = 0; x < g.w; x += 1) {
      if (g.px[y][x] !== '.') continue
      let near = false
      for (let dy = -1; dy <= 1 && !near; dy += 1) {
        for (let dx = -1; dx <= 1 && !near; dx += 1) {
          if ((dx || dy) && get(g, x + dx, y + dy) !== '.') near = true
        }
      }
      if (near) out.px[y][x] = ch
    }
  }
  return out
}

// Rotates a grid around (cx, cy) by `deg` degrees (negative = counter-clockwise on screen).
// Supersamples each target pixel and takes the most common color, which keeps thin
// details from flickering in and out the way a plain nearest-neighbour turn does.
export function rotate(g, deg, cx, cy, size = { w: g.w, h: g.h }, ss = 5) {
  const out = blank(size.w, size.h)
  const a = (deg * Math.PI) / 180
  const cos = Math.cos(a)
  const sin = Math.sin(a)
  for (let y = 0; y < size.h; y += 1) {
    for (let x = 0; x < size.w; x += 1) {
      const votes = {}
      for (let sy = 0; sy < ss; sy += 1) {
        for (let sx = 0; sx < ss; sx += 1) {
          const px = x + (sx + 0.5) / ss - cx
          const py = y + (sy + 0.5) / ss - cy
          const ux = Math.floor(cos * px + sin * py + cx)
          const uy = Math.floor(-sin * px + cos * py + cy)
          const ch = get(g, ux, uy)
          votes[ch] = (votes[ch] || 0) + 1
        }
      }
      const best = Object.entries(votes).sort((p, q) => q[1] - p[1])[0][0]
      out.px[y][x] = best
    }
  }
  return out
}

export const fill = (g, ch) => ({ w: g.w, h: g.h, px: g.px.map((r) => r.map((c) => (c === '.' ? ch : c))) })

export const pad = (g, l, t, r = l, b = t) => stamp(blank(g.w + l + r, g.h + t + b), g, l, t)

// --- PNG -------------------------------------------------------------------

const CRC_TABLE = Array.from({ length: 256 }, (_, n) => {
  let c = n
  for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1
  return c >>> 0
})
const crc32 = (buf) => {
  let c = 0xffffffff
  for (const b of buf) c = CRC_TABLE[(c ^ b) & 255] ^ (c >>> 8)
  return (c ^ 0xffffffff) >>> 0
}
const chunk = (type, data) => {
  const body = Buffer.concat([Buffer.from(type), data])
  const out = Buffer.alloc(12 + data.length)
  out.writeUInt32BE(data.length, 0)
  body.copy(out, 4)
  out.writeUInt32BE(crc32(body), 8 + data.length)
  return out
}

// Encodes raw RGBA pixels (Uint8Array, w * h * 4) as a PNG buffer.
export function encodeRGBA(w, h, rgba) {
  const stride = w * 4 + 1
  const raw = Buffer.alloc(stride * h)
  for (let y = 0; y < h; y += 1) {
    raw[y * stride] = 0
    Buffer.from(rgba.buffer, rgba.byteOffset + y * w * 4, w * 4).copy(raw, y * stride + 1)
  }
  const header = Buffer.alloc(13)
  header.writeUInt32BE(w, 0)
  header.writeUInt32BE(h, 4)
  header[8] = 8
  header[9] = 6
  return Buffer.concat([
    Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]),
    chunk('IHDR', header),
    chunk('IDAT', deflateSync(raw, { level: 9 })),
    chunk('IEND', Buffer.alloc(0)),
  ])
}

// Renders a grid at an integer scale (nearest neighbour, so edges stay hard).
export function toRGBA(g, scale = 1, colors = PALETTE) {
  const w = g.w * scale
  const h = g.h * scale
  const rgba = new Uint8Array(w * h * 4)
  for (let y = 0; y < g.h; y += 1) {
    for (let x = 0; x < g.w; x += 1) {
      const ch = g.px[y][x]
      if (ch === '.') continue
      const [r, gg, b] = rgb(colors[ch])
      for (let dy = 0; dy < scale; dy += 1) {
        let o = ((y * scale + dy) * w + x * scale) * 4
        for (let dx = 0; dx < scale; dx += 1, o += 4) rgba.set([r, gg, b, 255], o)
      }
    }
  }
  return { w, h, rgba }
}

export function toPNG(g, scale = 1, colors = PALETTE) {
  const { w, h, rgba } = toRGBA(g, scale, colors)
  return encodeRGBA(w, h, rgba)
}

// --- SVG -------------------------------------------------------------------

// One <path> per color made of horizontal runs; viewBox is in art pixels, the
// width and height attributes give a crisp default size of `scale` per pixel.
export function toSVG(g, scale = 8, title = '') {
  const byColor = {}
  for (let y = 0; y < g.h; y += 1) {
    let x = 0
    while (x < g.w) {
      const ch = g.px[y][x]
      let run = 1
      while (x + run < g.w && g.px[y][x + run] === ch) run += 1
      if (ch !== '.') (byColor[ch] ||= []).push(`M${x} ${y}h${run}v1h-${run}z`)
      x += run
    }
  }
  const paths = Object.entries(byColor)
    .map(([ch, d]) => `<path fill="${PALETTE[ch]}" d="${d.join('')}"/>`)
    .join('')
  const t = title ? `<title>${title}</title>` : ''
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${g.w} ${g.h}" width="${g.w * scale}" height="${g.h * scale}" shape-rendering="crispEdges">${t}${paths}</svg>\n`
}
