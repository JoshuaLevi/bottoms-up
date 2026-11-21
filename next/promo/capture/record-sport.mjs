// Records the lens of the official simulator for the promo video.
// Serves a frozen copy of dist (capture/app-dist) so app edits elsewhere cannot
// change the footage mid-run. Stores every changed glasses frame with its time,
// every input and every [next] log line in capture/out/timeline.json.
// Usage: OUT_DIR=out-ad URL_PARAMS="?sleep=off&seed=demo" node demo/promo/capture/record-ad.mjs
import { spawn } from 'node:child_process'
import { createHash } from 'node:crypto'
import { createRequire } from 'node:module'
import { mkdirSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = dirname(fileURLToPath(import.meta.url))
const NEXT_ROOT = resolve(HERE, '../../..')
const OUT = resolve(HERE, process.env.OUT_DIR ?? 'out')
const FRAMES = resolve(OUT, 'frames')
const WEB_PORT = 5187
const SIM_PORT = 9351
const URL_PARAMS = process.env.URL_PARAMS ?? '?timeScale=10&sleep=off&seed=demo'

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
  await pollConsole()
  const from = timeline.length
  const deadline = Date.now() + ms
  let lastPress = Date.now()
  while (Date.now() < deadline) {
    await pollConsole()
    if (timeline.slice(from).some((e) => e.log?.includes(marker))) return true
    await sleep(120)
    if (Date.now() - lastPress > 2500) {
      await input('long_press', 'keepalive')
      lastPress = Date.now()
    }
  }
  timeline.push({ t: now(), warn: `no marker ${marker}` })
  return false
}

async function input(action, label) {
  await api('/api/input', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action }) })
  timeline.push({ t: now(), input: action, label })
}

const tag = (label) => timeline.push({ t: now(), tag: label })

async function idle(ms) {
  const until = Date.now() + ms
  while (Date.now() < until) {
    await sleep(Math.min(2500, until - Date.now()))
    if (Date.now() < until) await input('long_press', 'keepalive')
  }
}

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
  await sleep(3000)
  // Session 1: one bench set so the next session has a "last time".
  await input('click', 'open push')
  await waitMarker('screen=run-step', 6000)
  await sleep(1500)
  await input('click', 'done (history)')
  await sleep(1500)
  await input('context_menu', 'menu')
  await sleep(1500)
  await presses('down', 6, 400)
  tag('finish')
  await input('click', 'finish')
  await sleep(2500)
  await input('click', 'to packs')
  await waitMarker('screen=packs', 6000)
  await sleep(1500)
  // Session 2: the set the ad shows.
  tag('set1')
  await input('click', 'open push again')
  await waitMarker('screen=run-step', 6000)
  await sleep(5000)
  tag('tap-done')
  await input('click', 'done as planned')
  await sleep(7000)
  tag('swipe-fix')
  await input('down', 'one rep less')
  await sleep(2500)
  await input('click', 'save')
  tag('rest-runs')
  await waitMarker('screen=run-step', 170_000)
  tag('set2')
  await sleep(3500)
  tag('menu')
  await input('context_menu', 'menu')
  await sleep(3000)
  await presses('down', 5, 450)
  await input('click', 'choose pack')
  await waitMarker('screen=packs', 6000)
  await sleep(1200)
  await openPack(6, 'v60')
  await input('click', 'v60 step 2')
  await sleep(2400)
  tag('bloom-step')
  await input('click', 'v60 step 3')
  await sleep(3000)
  tag('bloom-start')
  await input('click', 'start bloom')
  await waitMarker('screen=run-step', 60_000)
  tag('pour-step')
  await sleep(3500)
  tag('end')
}

async function v60Journey() {
  tag('packs')
  await sleep(1500)
  await openPack(6, 'v60')
  tag('v60-step2')
  await input('click', 'v60 step 2')
  await sleep(2500)
  tag('bloom-step')
  await input('click', 'v60 step 3')
  await sleep(3000)
  tag('bloom-start')
  await input('click', 'start bloom')
  await waitMarker('screen=run-step', 60_000)
  tag('pour-step')
  await sleep(3500)
  tag('end')
}

async function historyJourney() {
  tag('packs')
  await sleep(1500)
  // Session 1: log bench sets 1 and 2 so both have a "last time".
  await input('click', 'open push')
  await sleep(2000)
  await input('click', 'set 1 done')
  await sleep(2000)
  await input('context_menu', 'menu')
  await sleep(1500)
  await input('click', 'skip rest')
  await sleep(2000)
  await input('click', 'set 2 done')
  await sleep(2000)
  await input('context_menu', 'menu')
  await sleep(1500)
  await presses('down', 6, 400)
  await input('click', 'finish')
  await sleep(2500)
  await input('click', 'to packs')
  await sleep(2000)
  // Session 2: set 1, rest with a correction, rest runs out, set 2 with history.
  tag('set1')
  await input('click', 'open push again')
  await sleep(3000)
  tag('tap-done')
  await input('click', 'done as planned')
  await sleep(3000)
  tag('swipe-fix')
  await input('down', 'one rep less')
  await sleep(2000)
  await input('click', 'save')
  tag('rest-runs')
  await waitMarker('screen=run-step', 60_000)
  tag('set2')
  await sleep(4000)
  tag('end')
}

async function sportGymJourney() {
  tag('packs')
  await idle(1500)
  // Session 1 logs set 1 so session 2 shows "last" and "try".
  await input('click', 'open push')
  await idle(2000)
  await input('click', 'set 1 done')
  await idle(2000)
  await input('context_menu', 'menu')
  await sleep(1500)
  await presses('down', 6, 400)
  await input('click', 'finish')
  await idle(2500)
  await input('click', 'to packs')
  await idle(2000)
  tag('set1')
  await input('click', 'open push again')
  await idle(4500)
  tag('tap-done')
  await input('click', 'done as planned')
  await idle(3000)
  tag('rest-ring')
  await idle(9000)
  tag('rest-runs')
  await waitMarker('screen=run-step', 120_000)
  tag('set2')
  await idle(4000)
  tag('end')
}

async function sportGolfJourney() {
  const scale = Number(process.env.GOLF_SCALE ?? '10')
  tag('golf')
  await idle(4000)
  tag('stroke-1')
  await input('click', 'tee shot')
  await idle(250_000 / scale)
  tag('stroke-2')
  await input('click', 'second shot')
  await idle(350_000 / scale)
  tag('end')
}

async function sportGym1xJourney() {
  tag('packs')
  await idle(1500)
  await input('click', 'open push')
  await idle(2000)
  await input('click', 'set 1 done')
  await idle(2000)
  await input('context_menu', 'menu')
  await sleep(1500)
  await presses('down', 6, 400)
  await input('click', 'finish')
  await idle(2500)
  await input('click', 'to packs')
  await idle(2000)
  tag('set1')
  await input('click', 'open push again')
  await idle(5000)
  tag('tap-done')
  await input('click', 'done as planned')
  await idle(18_000)
  tag('end')
}

async function padelJourney() {
  tag('padel')
  await idle(3500)
  tag('tap-1')
  await input('click', 'point us')
  await idle(2600)
  tag('swipe-1')
  await input('down', 'point them')
  await idle(2600)
  tag('swipe-2')
  await input('down', 'point them')
  await idle(3200)
  tag('tap-2')
  await input('click', 'point us: game')
  await idle(10_000)
  tag('end')
}

async function askJourney() {
  tag('golf')
  await idle(11_000)
  tag('menu')
  await input('context_menu', 'tap then hold: menu')
  await sleep(1800)
  tag('ask')
  await input('click', 'Ask')
  await idle(13_000)
  tag('after-answer')
  await idle(12_000)
  tag('end')
}

async function askWalkJourney() {
  // One golf session for the whole golf part: tee shot, Ask at 144 m, approach shot, walk to the green.
  tag('golf')
  await idle(1500)
  tag('stroke-1')
  await input('click', 'tee shot already played: stroke 1')
  await idle(11_000)
  tag('menu')
  await input('context_menu', 'tap then hold: menu')
  await sleep(1800)
  tag('ask')
  await input('click', 'Ask')
  await idle(13_000)
  tag('after-answer')
  await idle(60_000)
  tag('stroke-2')
  await input('click', 'approach shot: stroke 2')
  await idle(20_000)
  tag('end')
}

async function main() {
  for (const port of [WEB_PORT, SIM_PORT]) {
    const busy = await fetch(`http://127.0.0.1:${port}/`).then(() => true, () => false)
    if (busy) throw new Error(`port ${port} is in use`)
  }
  rmSync(OUT, { recursive: true, force: true })
  mkdirSync(FRAMES, { recursive: true })
  launch('python3', ['-m', 'http.server', String(WEB_PORT), '--bind', '127.0.0.1', '--directory', resolve(HERE, process.env.APP_DIR ?? 'app-dist')])
  await waitFor('static server', async () => (await fetch(`http://127.0.0.1:${WEB_PORT}/`)).ok, 15_000)
  const require = createRequire(resolve(NEXT_ROOT, 'package.json'))
  const binary = require.resolve(`@evenrealities/sim-${process.platform}-${process.arch}/bin/evenhub-simulator`)
  launch(binary, [`http://127.0.0.1:${WEB_PORT}/${URL_PARAMS}`, '--automation-port', String(SIM_PORT), '--no-aid'])
  await waitFor('simulator', async () => (await (await api('/api/ping')).text()).includes('pong'), 30_000)
  t0 = performance.now()
  await waitMarker(process.env.START_MARKER ?? 'screen=packs', 30_000)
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
    await ({ v60: v60Journey, history: historyJourney, 'sport-gym': sportGymJourney, 'sport-gym-1x': sportGym1xJourney, padel: padelJourney, ask: askJourney, askwalk: askWalkJourney, 'sport-golf': sportGolfJourney }[process.env.JOURNEY] ?? journey)()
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
