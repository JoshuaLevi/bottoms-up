// Progressive enhancement only: every word, image and the video (with its own
// controls) work without this file. It adds autoplay-in-view, the sound button
// and the practice chug toy. No network requests, no cookies.
;(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)')

  // --- Trailer: muted autoplay only while on screen, never with reduced motion.
  const video = document.querySelector('video[data-auto]')
  const soundBtn = document.querySelector('.soundbtn')
  if (video) {
    let userPaused = reduce.matches
    let inView = false
    video.addEventListener('pause', () => {
      // A pause the visitor made (not one from scrolling away) sticks.
      if (inView && !document.hidden) userPaused = true
    })
    video.addEventListener('play', () => {
      userPaused = false
    })
    const tryPlay = () => {
      if (userPaused || reduce.matches) return
      video.play().catch(() => {})
    }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(
        (entries) => {
          for (const entry of entries) {
            inView = entry.isIntersecting
            if (inView) tryPlay()
            else if (!video.paused) {
              video.pause()
              video.muted = true
              userPaused = false
            }
          }
        },
        { threshold: 0.5 },
      ).observe(video)
    }

    if (soundBtn) {
      soundBtn.hidden = false
      const setSound = (on) => {
        video.muted = !on
        soundBtn.dataset.sound = on ? 'on' : 'off'
        soundBtn.setAttribute('aria-pressed', String(on))
        soundBtn.textContent = on ? 'Sound on' : 'Tap for sound'
      }
      soundBtn.addEventListener('click', () => {
        const on = video.muted
        setSound(on)
        if (on && video.paused) {
          userPaused = false
          video.play().catch(() => {})
        }
      })
      video.addEventListener('volumechange', () => {
        soundBtn.dataset.sound = video.muted ? 'off' : 'on'
        soundBtn.setAttribute('aria-pressed', String(!video.muted))
        soundBtn.textContent = video.muted ? 'Tap for sound' : 'Sound on'
      })
    }
  }

  // --- Practice chug: hold to run the clock, release to stop it.
  const toy = document.querySelector('.practice__toy')
  const noJs = document.querySelector('.practice__nojs')
  if (!toy) return
  toy.hidden = false
  if (noJs) noJs.hidden = true

  const btn = toy.querySelector('[data-hold]')
  const timeEl = toy.querySelector('[data-time]')
  const msgEl = toy.querySelector('[data-msg]')
  const bestEl = toy.querySelector('[data-best]')
  const mug = toy.querySelector('.practice__mug')
  const KEY = 'bottomsup.practice.best'
  const FALSE_START_MS = 1000
  const DRAIN_MS = 1000 // one mug frame per second: empty after four
  const TIMEOUT_MS = 120_000

  const readBest = () => {
    try {
      const v = Number(window.localStorage.getItem(KEY))
      return Number.isFinite(v) && v >= FALSE_START_MS ? v : null
    } catch {
      return null
    }
  }
  const writeBest = (ms) => {
    try {
      window.localStorage.setItem(KEY, String(Math.round(ms)))
    } catch {
      // Private mode or blocked storage: the best time lives for this visit only.
    }
  }
  const fmt = (ms) => (ms / 1000).toFixed(2)

  let best = readBest()
  let startAt = null
  let raf = 0
  const showBest = () => {
    bestEl.textContent = best === null ? '-.--' : fmt(best)
  }
  showBest()

  const say = (text, kind = '') => {
    msgEl.textContent = text
    msgEl.className = 'practice__msg' + (kind ? ` is-${kind}` : '')
  }
  const frame = (ms) => String(Math.min(4, Math.floor(ms / DRAIN_MS)))

  const tick = () => {
    if (startAt === null) return
    const ms = performance.now() - startAt
    if (ms > TIMEOUT_MS) {
      startAt = null
      btn.removeAttribute('data-pressed')
      timeEl.textContent = '-.--'
      mug.dataset.frame = '0'
      say('TIME OUT. OVER 2 MINUTES DOES NOT COUNT.', 'false')
      return
    }
    timeEl.textContent = fmt(ms)
    mug.dataset.frame = frame(ms)
    raf = requestAnimationFrame(tick)
  }

  const start = () => {
    if (startAt !== null) return
    startAt = performance.now()
    btn.setAttribute('data-pressed', '')
    mug.dataset.frame = '0'
    timeEl.textContent = '0.00'
    say('CLOCK RUNNING. LET GO TO STOP.')
    raf = requestAnimationFrame(tick)
  }

  const stop = () => {
    if (startAt === null) return
    const ms = performance.now() - startAt
    startAt = null
    cancelAnimationFrame(raf)
    btn.removeAttribute('data-pressed')
    timeEl.textContent = fmt(ms)
    if (ms < FALSE_START_MS) {
      mug.dataset.frame = '0'
      say('FALSE START. UNDER 1 SECOND DOES NOT COUNT.', 'false')
      return
    }
    mug.dataset.frame = '4'
    if (best === null || ms < best) {
      best = ms
      writeBest(ms)
      showBest()
      say(`NEW HIGH SCORE: ${fmt(ms)} S. NOW DRINK A WATER.`, 'high')
    } else {
      say(`${fmt(ms)} S. BEST STAYS ${fmt(best)} S.`)
    }
  }

  btn.addEventListener('pointerdown', (e) => {
    if (e.button !== 0) return
    e.preventDefault()
    try {
      btn.setPointerCapture(e.pointerId)
    } catch {
      // Older browsers: pointerup on the button still stops the clock.
    }
    start()
  })
  btn.addEventListener('pointerup', stop)
  btn.addEventListener('pointercancel', stop)
  btn.addEventListener('lostpointercapture', stop)
  btn.addEventListener('contextmenu', (e) => e.preventDefault())
  btn.addEventListener('keydown', (e) => {
    if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) {
      e.preventDefault()
      start()
    }
  })
  btn.addEventListener('keyup', (e) => {
    if (e.key === ' ' || e.key === 'Enter') {
      e.preventDefault()
      stop()
    }
  })
  btn.addEventListener('blur', stop)
})()
