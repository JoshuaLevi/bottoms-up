// Records the lens of the official simulator for the promo video.
// Serves a frozen copy of dist (capture/app-dist) so app edits elsewhere cannot
// change the footage mid-run. Stores every changed glasses frame with its time,
// every input and every [next] log line in capture/out/timeline.json.
// Usage: node demo/promo/capture/record.mjs
import { spawn } from 'node:child_process'
import { createHash } from 'node:crypto'
import { createRequire } from 'node:module'
import { mkdirSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = dirname(fileURLToPath(import.meta.url))
const NEXT_ROOT = resolve(HERE, '../../..')
const OUT = resolve(HERE, 'out')
const FRAMES = resolve(OUT, 'frames')
const WEB_PORT = 5187
const SIM_PORT = 9351
const URL_PARAMS = '?timeScale=10&sleep=off&seed=demo'

const sleep = (ms) => new Promise((done) => setTimeout(done, ms))
const children = []
const timeline = []
let t0 = 0
const now = () => Number(((performance.now() - t0) / 1000).toFixed(3))

function launch(command, args) {
  const child = spawn(command, args, { cwd: HERE, detached: true, stdio: 'ignore' })
  children.push(child)
  return child
}

function stopAll() {
  for (const child of children) {
    try { process.kill(-child.pid, 'SIGTERM') } catch {}
  }
}

async function api(path, init) {
  const response = await fetch(`http://127.0.0.1:${SIM_PORT}${path}`, init)
  if (!response.ok) throw new Error(`${path} -> ${response.status}`)
  return response
}

async function waitFor(what, probe, ms) {
  const deadline = Date.now() + ms
  while (Date.now() < deadline) {
    if (await probe().catch(() => false)) return
    await sleep(250)
  }
  throw new Error(`timed out waiting for ${what}`)
}

let sinceId = -1
async function pollConsole() {
  const query = sinceId < 0 ? '' : `?since_id=${sinceId}`
  const { entries } = await (await api(`/api/console${query}`)).json()
  for (const entry of entries) {
    if (entry.id <= sinceId) continue
    sinceId = entry.id
    if (String(entry.message).startsWith('[next]') || entry.level === 'error') timeline.push({ t: now(), log: entry.message, level: entry.level })
  }
}

async function waitMarker(marker, ms) {
  const from = timeline.length
  const deadline = Date.now() + ms
  while (Date.now() < deadline) {
    await pollConsole()
    if (timeline.slice(from).some((e) => e.log?.includes(marker))) return true
    await sleep(120)
  }
  timeline.push({ t: now(), warn: `no marker ${marker}` })
  return false
}

async function input(action, label) {
  await api('/api/input', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action }) })
  timeline.push({ t: now(), input: action, label })
}

const tag = (label) => timeline.push({ t: now(), tag: label })

async function presses(action, count, gap) {
  for (let i = 0; i < count; i += 1) {
    await input(action)
    await sleep(gap)
  }
}

async function toPacksViaMenu(index) {
  await input('context_menu', 'menu')
  await sleep(1600)
  await presses('down', index, 450)
  await input('click', 'choose pack')
  await waitMarker('screen=packs', 6000)
  await sleep(1200)
}

async function openPack(index, label) {
  await presses('down', index, 380)
  await sleep(500)
  tag(label)
  await input('click', label)
  await sleep(2600)
}

async function journey() {
  tag('packs')
  await sleep(2500)
  // Gym: Push, first set, rest, correction, next set by itself, second set.
  tag('push-set1')
  await input('click', 'open push')
  await waitMarker('screen=run-step', 6000)
  await sleep(3500)
  tag('tap-done')
  await input('click', 'done as planned')
  await waitMarker('screen=run-rest', 8000)
  await sleep(3000)
  tag('swipe-fix')
  await input('down', 'one rep less')
  await sleep(2200)
  await input('click', 'save')
  tag('wait-next-set')
  await waitMarker('screen=run-step', 40_000)
  tag('next-set')
  await sleep(3500)
  tag('tap-done-2')
  await input('click', 'set 2 done')
  await sleep(3000)
  tag('menu')
  await toPacksViaMenu(5)
  // Packs list walk to body stats.
  tag('packs-walk')
  await presses('down', 10, 650)
  await sleep(600)
  tag('body')
  await input('click', 'body stats')
  await sleep(3000)
  await input('down', 'next metric')
  await sleep(2600)
  await input('down', 'next metric')
  await sleep(2600)
  await input('click', 'range')
  await sleep(2600)
  await input('context_menu', 'menu')
  await sleep(1400)
  await input('down')
  await sleep(450)
  await input('click', 'choose pack')
  await waitMarker('screen=packs', 6000)
  await sleep(1200)
  // Other domains: first steps of the procedure, warehouse, kitchen, run and focus packs.
  await openPack(4, 'backflush')
  await input('click', 'step 2')
  await sleep(2400)
  await input('click', 'step 3')
  await sleep(2400)
  tag('backflush-timer')
  await input('click', 'start timer')
  await sleep(4000)
  await toPacksViaMenu(4)
  await openPack(5, 'pallet')
  await input('click', 'step 2')
  await sleep(2400)
  await toPacksViaMenu(2)
  await openPack(6, 'v60')
  await input('click', 'step 2')
  await sleep(2600)
  await toPacksViaMenu(4)
  await openPack(7, 'intervals')
  await toPacksViaMenu(4)
  await openPack(8, 'pomodoro')
  tag('end')
}

async function main() {
  for (const port of [WEB_PORT, SIM_PORT]) {
    const busy = await fetch(`http://127.0.0.1:${port}/`).then(() => true, () => false)
    if (busy) throw new Error(`port ${port} is in use`)
  }
  rmSync(OUT, { recursive: true, force: true })
  mkdirSync(FRAMES, { recursive: true })
  launch('python3', ['-m', 'http.server', String(WEB_PORT), '--bind', '127.0.0.1', '--directory', resolve(HERE, 'app-dist')])
  await waitFor('static server', async () => (await fetch(`http://127.0.0.1:${WEB_PORT}/`)).ok, 15_000)
  const require = createRequire(resolve(NEXT_ROOT, 'package.json'))
  const binary = require.resolve(`@evenrealities/sim-${process.platform}-${process.arch}/bin/evenhub-simulator`)
  launch(binary, [`http://127.0.0.1:${WEB_PORT}/${URL_PARAMS}`, '--automation-port', String(SIM_PORT), '--no-aid'])
  await waitFor('simulator', async () => (await (await api('/api/ping')).text()).includes('pong'), 30_000)
  t0 = performance.now()
  await waitMarker('screen=packs', 30_000)
  await sleep(800)

  let recording = true
  let frame = 0
  let lastHash = ''
  const recorder = (async () => {
    while (recording) {
      const started = performance.now()
      const t = now()
      const png = Buffer.from(await (await api('/api/screenshot/glasses')).arrayBuffer())
      const hash = createHash('sha1').update(png).digest('hex')
      if (hash !== lastHash) {
        const name = `f${String(frame).padStart(5, '0')}.png`
        writeFileSync(resolve(FRAMES, name), png)
        timeline.push({ t, frame: name })
        frame += 1
        lastHash = hash
      }
      await sleep(Math.max(0, 40 - (performance.now() - started)))
    }
  })()
  try {
    await journey()
    await sleep(1500)
  } finally {
    recording = false
    await recorder
    await pollConsole().catch(() => undefined)
    timeline.sort((a, b) => a.t - b.t)
    writeFileSync(resolve(OUT, 'timeline.json'), JSON.stringify({ end: now(), timeline }, null, 1))
  }
  const errors = timeline.filter((e) => e.level === 'error' || e.warn)
  console.log(`recorded ${frame} changed frames over ${now()} s; problems: ${errors.length}`)
  for (const e of errors) console.log(JSON.stringify(e))
}

main()
  .catch((error) => {
    console.error(`record FAILED: ${error.message}`)
    process.exitCode = 1
  })
  .finally(stopAll)
