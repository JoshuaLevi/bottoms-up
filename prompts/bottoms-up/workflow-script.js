// The workflow script that started the Bottoms Up build: three agents in parallel (app, brand kit, film stage 1),
// then review, website and film stage 2, then one integration agent. It ran for twelve minutes before the owner
// asked to stop it and switch to separate agents (see ../../HOW-IT-WAS-MADE.md): the film had to wait for the app,
// and only the film was needed within the hour. The prompts for the brand kit (BRAND_PROMPT), film stage 1
// (SCENES_PROMPT), the website (sitePrompt) and film stage 2 (filmPrompt) are the real text.
//
// Cleaned for publication: local paths, the package id and names are replaced by <placeholders> or [square brackets],
// and the three prompts about the app itself are summarised because the app's code is not in this repository.
// agent(), phase() and log() are provided by the workflow runner (Claude Code).

export const meta = {
  name: 'bottoms-up-build',
  description: 'Build the Bottoms Up app for Even G2 with its brand kit, AI promo film and website, then integrate and verify (no deploys, uploads or pushes)',
  phases: [
    { title: 'Build', detail: 'app, brand kit and AI scenes in parallel', model: 'opus' },
    { title: 'Produce', detail: 'app review, website and film from the finished app', model: 'opus' },
    { title: 'Integrate', detail: 'film into the site, full verification, repo docs', model: 'opus' },
  ],
}

const ROOT = '<your path>/team-repo-worktree' // a git worktree of a private team repository
const APP = ROOT + '/bottoms-up'
const NEXT = '<your path>/team-repo/next' // the reference project, read-only
const PLATFORM_DOC = '<your path>/team-repo/docs/even-platform/README.md' // the team's own notes on the platform
const SCRATCH = '<your path>/scratchpad' // temporary files, outside the repository

const COMMON = [
  'You are one of several agents building "Bottoms Up", a deliberately silly drinking-night app for the Even Realities G2 smart glasses (Even Hub plug-in). It must be ready to upload today and will be tried on real glasses tonight, so a simple version that works beats an ambitious one that breaks. Aim to finish your part in roughly 40 minutes of work.',
  '',
  'WHERE THINGS ARE',
  '- Repo working copy (git worktree, its own feature branch): ' + ROOT,
  '- The project folder you build in: ' + APP,
  '- Reference project "Next" (same team, same platform, finished today). READ-ONLY, never change it: ' + NEXT,
  '  It has the engine this app copies (src/glasses, src/app, src/screens, src/art, scripts), its website (site/) and its promo pipeline (demo/promo/). Read its README.md and CLAUDE.md before copying anything.',
  '- Shared platform facts and gotchas (read the relevant parts): ' + PLATFORM_DOC,
  '- A real-hardware reference for head motion, the open-source Level app (read it for facts, do not copy its code): ' + SCRATCH + '/ref/level-main.ts',
  '- Temporary files: ' + SCRATCH + '/<your-label>/ (create it). Never use the repo for scratch files.',
  '',
  'HARD RULES FOR EVERY AGENT',
  '- Only create or change files inside the folders listed under YOUR FILES in your task. Other agents work in the same tree at the same time on their own folders.',
  '- Do NOT run git add/commit/push/checkout/stash, do NOT run evenhub create/upload/promote/login, do NOT deploy (vercel or anything else), do NOT publish anything. The lead does all of that after review.',
  '- No paid services except where your task names a budget. No secrets in files.',
  '- All product text, docs, code comments in English. No emoji in code or files.',
  '- A stray postcss.config.mjs in a parent folder breaks Vite unless vite.config sets css: { postcss: { plugins: [] } }.',
  '- Headless Chrome screenshots need their own --user-data-dir and an absolute --screenshot path, otherwise they hang or disturb the user\'s browser.',
  '- Report only what you verified by running a command. If something failed or was skipped, say so plainly in open_issues.',
].join('\n')

const SPEC = [
  'PRODUCT SPEC (decided with the owner, do not re-litigate)',
  '',
  'Name: Bottoms Up. Package id: <your package id>. Version 0.1.0. Language: English only (the Hub does not accept nl).',
  'What it is: a joke app for a night out. It counts your drinks, makes you drink water in between, times how fast you can chug a beer using head tilt, keeps a chug leaderboard, tracks whose round it is, and shows a rough promille guess. Water is the hero: in arcade terms water is the 1UP.',
  'Voice: 8-bit arcade cabinet. PLAYER 1, INSERT COIN, HIGH SCORE, 1UP, GAME OVER (go home). Dry and self-aware, never glorifying getting wasted. Short lines.',
  '',
  'FEATURES',
  '1. Drink counter per night with types: Beer, Wine, Shot, Cocktail (and Water). A night starts at the first log and ends with "End night" or automatically when the last event is more than 8 hours old. Past nights are kept as history.',
  '2. Water, both rules: (a) after every alcoholic drink the lens asks for a glass of water (tap = done, double tap = later; "later" leaves water owed); logging another drink while water is owed gets a teasing line. (b) a timer: when there is at least one drink tonight and no water for N minutes (default 20; setting 15 / 20 / 30 / off) the lens shows a HYDRATE reminder for a few seconds or until tapped.',
  '3. Chug a beer (the head-tilt mode): pick the player, first time a two-step calibration, then READY, the timer starts when the head tilts back and stops when it comes back level. Result shows the time, tonight\'s rank and NEW HIGH SCORE on an all-time best. Under 1.0 s is a FALSE START and is discarded. A tap always works as manual start/stop. A chug by the owner (first player, default name ME) also logs +1 beer for the night; a chug by anyone else does not touch the owner\'s count.',
  '4. Chug leaderboard: tonight top 5 and all-time top 5, by player name, so the glasses can be passed around.',
  '5. Rounds: the players list doubles as the rounds list. Shows NEXT ROUND: <name>, tap = round bought, advance to the next player, count rounds per player. Needs at least 2 players, otherwise a hint to add friends on the phone.',
  '6. Promille guess: Widmark (grams of alcohol / (r x weight kg) minus 0.15 per hour since the first drink, floor 0; r = 0.68 male, 0.55 female). Shown only when weight and sex are set on the phone page. Always marked as a rough estimate (EST and ~). Standard amounts: beer 330 ml 5% = 13.0 g, wine 150 ml 12% = 14.2 g, shot 40 ml 40% = 12.6 g, cocktail = 18 g. Display one decimal, above 2.0 show ">2.0". NEVER show anything that could read as "you are fine to drive": no thresholds, no green/ok state. Whenever at least one drink is logged the page with the estimate also says DON\'T DRIVE.',
  '7. Quiet lens (owner\'s standing design rule): after about 6 s without input on the home page the lens collapses to one small dim text in the top right corner (drink count, plus H2O when water is owed, for example "3 H2O"). Any input or a reminder brings the full page back. Not during the chug flow.',
  '8. Disclaimer: first launch shows the short disclaimer on the lens, tap to accept; the long one is on the phone page, the website and the store listing.',
  '',
  'CANONICAL DISCLAIMER TEXT (use these words)',
  'Short (lens): FOR FUN ONLY. Not a medical or legal tool. The promille number is a rough guess: never use it to decide if you can drive. Drink water. 18+.',
  'Long (phone page, website, store): Bottoms Up is a joke app made for fun. It is not a medical device, not a breathalyzer and not advice of any kind. The estimated promille is a rough guess based on averages and can be far off; never use it to decide whether you can drive or do anything else that needs a clear head. If you drink, do not drive. Know your limits, drink water, look after your friends, and only use this app if you are of legal drinking age where you are. You use Bottoms Up at your own risk: the makers accept no responsibility or liability for anything that happens while or after using it. Bottoms Up is an independent app and is not affiliated with or endorsed by Even Realities.',
  '',
  'BRAND TOKENS (8-bit arcade; everyone uses exactly these)',
  'Colors: night #0d0b1e (page background), cabinet #1a1638 (surfaces), ink #f4f1de (text), beer #ffb000 (primary accent), foam #fff3c4, water #29d3ff, hot #ff3d8b (alerts, high score), lens #3dff6e (anything that imitates the glasses display, always on pure black), outline #000000.',
  'Fonts (both SIL OFL, self-hosted woff2 from the npm packages @fontsource/press-start-2p and @fontsource/pixelify-sans, never loaded from a CDN): Press Start 2P for headings, scores and buttons; Pixelify Sans for body text. Long legal text may fall back to a system monospace for readability.',
  'Look: hard pixel edges, no blur, no gradients except CRT scanlines, chunky 4 px borders with a hard offset shadow, image-rendering: pixelated on all sprites, score-table layouts, blinking INSERT COIN style prompts (respect prefers-reduced-motion).',
  '',
  'DEMO AND CAPTURE CONTRACT (the app provides these URL parameters; film and site rely on them)',
  '- demo=1: in-memory store seeded with a made-up night (players ME, SAM, ALEX, KIM; a few drinks; some chug scores). Never reads or writes host storage.',
  '- start=home|water|hydrate|chug|result|scores|rounds|summary|disclaimer: open directly on that page.',
  '- imu=script: after arming, a scripted head-motion trace runs (about 1.2 s level, tilt back, hold, return level). chug=<seconds> sets the hold, default 4.21.',
  '- quiet=off: never collapse to the corner view (for captures).',
  '- The simulator sends no head-motion events, so demo and capture always use imu=script.',
].join('\n')

const REPORT = {
  type: 'object',
  properties: {
    ok: { type: 'boolean', description: 'true only if every required check passed' },
    summary: { type: 'string' },
    verification: { type: 'array', items: { type: 'object', properties: { command: { type: 'string' }, result: { type: 'string' } }, required: ['command', 'result'] } },
    files: { type: 'array', items: { type: 'string' }, description: 'key files or folders produced, absolute paths' },
    handoff: { type: 'string', description: 'what the next agents need to know: commands, URL parameters, file names, sizes, timings' },
    open_issues: { type: 'array', items: { type: 'string' } },
  },
  required: ['ok', 'summary', 'verification', 'files', 'handoff', 'open_issues'],
}

const SCENES_REPORT = {
  type: 'object',
  properties: {
    ok: { type: 'boolean' },
    summary: { type: 'string' },
    credits_before: { type: 'number' },
    credits_after: { type: 'number' },
    credits_spent: { type: 'number' },
    clips: { type: 'array', items: { type: 'object', properties: { file: { type: 'string' }, status: { type: 'string' }, shows: { type: 'string' }, beat: { type: 'string' } }, required: ['file', 'status', 'shows', 'beat'] } },
    files: { type: 'array', items: { type: 'string' } },
    handoff: { type: 'string' },
    open_issues: { type: 'array', items: { type: 'string' } },
  },
  required: ['ok', 'summary', 'credits_before', 'credits_after', 'credits_spent', 'clips', 'files', 'handoff', 'open_issues'],
}

// SUMMARISED: the app's code is not part of this repository, so the app prompt is shortened here.
// The original (about 40 lines) told the app agent to: start from the engine of the reference project and drop
// everything specific to it; keep the pure core (no SDK, no DOM, no timers in the logic) and write tests first;
// treat head motion as a gravity vector in an unknown, rotated sensor frame and take the direction of "head back"
// only from the wearer's own two-step calibration; build the chug detector as a pure, heavily tested module
// (low-pass, signed tilt around the calibrated axis, start and stop thresholds with backdating, false start under
// one second, manual tap fallback); lay out the lens pages and the phone page; provide the demo and capture URL
// parameters from the spec; and deliver test, typecheck, coverage, build, pack, simulator-verification and
// screenshot scripts, an icon, and a frozen copy of the build for the film agent to record from.
const APP_PROMPT = [
  COMMON, '', SPEC, '',
  'YOUR TASK: build the app itself. [Summarised, see the comment above.]',
].join('\n')

const BRAND_PROMPT = [
  COMMON, '', SPEC, '',
  'YOUR TASK: the brand kit and the words.',
  'YOUR FILES: ' + APP + '/brand/ and ' + APP + '/store/ only.',
  '',
  'Deliver, all drawn by code so every pixel is deliberate (write small Node or Python scripts in brand/scripts/ that draw pixel grids and export PNG and SVG; no AI image generation, no paid services, no stock art):',
  '- brand/tokens.css: the colors and font stacks from the spec as CSS custom properties, plus the few shared primitives (pixel border with hard offset shadow, scanline overlay, blink animation that respects prefers-reduced-motion).',
  '- brand/fonts/: press-start-2p and pixelify-sans as woff2 (latin subset) taken from the @fontsource npm packages, with their OFL license files.',
  '- brand/sprites/: a consistent 8-bit sprite set on a small grid (16 or 24 px), each as crisp PNG at 1x and 8x and as SVG: beer mug in at least 5 fill levels from full to empty (used as a draining animation), water glass, wine glass, shot glass, cocktail, trophy, coin, heart (the water 1UP), the smart glasses seen from the front, a head in profile at level and tilted back (for the "how the chug timer works" diagram), a small crown for the leaderboard.',
  '- brand/logo/: the BOTTOMS UP wordmark in pixel lettering (stacked and one-line), with the mug; on night background and transparent. PNG and SVG.',
  '- brand/favicon.svg, brand/apple-touch-icon.png (180), brand/og.png (1200 x 630: wordmark, mug, one line of tagline, arcade look).',
  '- brand/preview.png: one contact sheet showing all sprites, the logo, the palette and both fonts, so the lead can review the kit at a glance. Look at it yourself (read the image) and fix what looks wrong: muddy shapes, unreadable sprites, inconsistent outline weight.',
  '- brand/README.md: a short index of what is where and how to regenerate.',
  '- brand/copy.md: the voice in five lines, 5 tagline options (max 50 characters each, one marked as the pick), a one-sentence pitch, the feature blurbs for the website (counter, water, chug timer, leaderboard, rounds, promille guess; two short sentences each), 12 teasing water lines and 8 high-score lines in the arcade voice, a short FAQ (Do I need the glasses? How does the chug timer know? Is the promille number accurate? Is this a real product? Who made this?), and the long disclaimer verbatim from the spec. [A line on how to credit the maker.]',
  '- store/tagline.txt (max 50 characters) and store/description.txt (max 2000 characters, plain text): what it does, the controls in a few lines, and the long disclaimer verbatim at the end. The name of the app may not contain the word Even; the description may mention Even G2 as the device it runs on.',
  '',
  'Check the character counts with a command and report them. In handoff list every file with its pixel size.',
].join('\n')

const SCENES_PROMPT = [
  COMMON, '', SPEC, '',
  'YOUR TASK: direct the promo film, stage 1: storyboard, AI background scenes, sound, and the film project skeleton. A second agent finishes it later with real captures of the lens from the simulator.',
  'YOUR FILES: ' + APP + '/demo/promo/scenes/, ' + APP + '/demo/promo/audio/ and ' + APP + '/demo/promo/film/ only.',
  '',
  'Study how Next\'s ads were made before deciding anything: ' + NEXT + '/demo/promo/ (sport/ and sport-v3/ are the latest; scenes/scenes.json shows how AI scenes were described and matched to lens overlays; capture/ has the simulator recording scripts; each film folder has a CLAUDE.md that tells you which skills to load). Load the hyperframes skill (and hyperframes-cli, media-use) with the Skill tool before touching a composition.',
  '',
  'THE FILM',
  '- Vertical 9:16, 1080 x 1920, 30 fps, 20 to 30 seconds, English on-screen text only (no voice-over), sound on.',
  '- Idea: a deadly serious product ad wearing an 8-bit arcade costume. Real-looking first-person bar footage (AI generated) with the real green lens display composited over it, cut together with arcade title cards (INSERT COIN, PLAYER 1 READY, 1UP, NEW HIGH SCORE, GAME OVER: GO HOME) in the brand tokens and fonts.',
  '- Beats to cover, in your own order and words: the hook; logging a drink (+1 BEER); the water break as the 1UP; chug mode with the head tilting back and the timer running, then NEW HIGH SCORE; the leaderboard; whose round it is; end card with the wordmark, "for Even G2", and one line: "For fun. Drink responsibly. 18+. Not affiliated with Even Realities."',
  '- Water gets the hero treatment. Nothing that glorifies being drunk, nobody visibly wasted, no driving, no vehicles, nobody who could look under age.',
  '',
  'AI SCENES (Higgsfield, through the MCP tools: find them with ToolSearch, follow that server\'s own instructions, including calling its workflow instructions tool first for multi-step video work)',
  '- Same recipe as Next: Seedance 2.5, 720p, 9:16, 5 seconds, no audio. Each such clip cost 35 credits today.',
  '- BUDGET, hard limit set by the owner: at most 350 credits in total for this whole film, retakes included. Call the balance tool first and record it. Estimate cost before every submission. Plan at most 7 clips (245 credits) and keep the rest for one or two retakes. Stop generating when 350 is reached, whatever the state of the film. Report credits before, after and spent.',
  '- Every scene must leave calm, darker room in the upper half for the lens overlay. First person or from behind or hands only: no recognisable faces. No readable brand names or logos on glasses, bottles, taps, coasters or signs (plain glassware, unlabelled taps). Warm bar at night, friends as soft shapes across the table. The chug scene is first person: the glass comes up, the view tilts back to the ceiling lights, comes back down, empty glass on the table. A glass of water sliding across the bar is its own scene.',
  '- Download every finished clip into demo/promo/scenes/, look at frames of each one (extract a few with ffmpeg and read them) and reject clips with faces, logos, garbled hands or text. Keep rejected takes as rejected-*.mp4 and say why.',
  '- Write demo/promo/scenes/scenes.json like Next\'s: per clip the file, status, what it shows, the beat it serves, where the lens overlay goes and any crop or blur it needs; plus the full storyboard: for every beat its start time, length, on-screen text, which clip, and which lens state it needs expressed with the capture contract from the spec (for example "demo=1&start=chug&imu=script&chug=4.21&quiet=off, record from READY to RESULT").',
  '',
  'SOUND (no paid services: synthesise it in code)',
  '- A chiptune music bed that fits the cut (square and triangle waves, noise drums; about 30 s, with a clear hit where NEW HIGH SCORE lands) and sound effects: coin insert, +1 blip, the 1UP jingle for water, a rising tick while the chug timer runs, the high-score fanfare, a soft game-over. Python with numpy or plain Node is fine. WAV, 44.1 kHz. Write the generator script next to the files and a short audio.json describing each file and where it sits on the timeline. Check levels (no clipping) with a command.',
  '',
  'FILM PROJECT SKELETON',
  '- Scaffold the HyperFrames project in demo/promo/film/ the way Next\'s sport-v3 is set up, with every beat as a composition: AI clip as background, a clearly named slot for the lens capture of that beat (the second agent drops encoded captures into demo/promo/capture/encoded/<beat>.webm), the arcade title cards and overlays built in HTML/CSS with the brand tokens and fonts (fetch the two fonts from the @fontsource npm packages into the film\'s own assets). The brand agent is drawing sprites and a wordmark in ' + APP + '/brand/ at the same time; leave named slots for the mug sprite and the wordmark and use plain pixel-styled text until they exist.',
  '- Run the project\'s check command and render a low-resolution draft with the lens slots empty to prove the timeline, the title cards and the sound work. Look at snapshot frames of every beat.',
  '',
  'In handoff give the second agent exactly what it needs: the storyboard timing table, which captures to record with which URL parameters, where to drop them, the commands to check and render, and what you would still polish.',
].join('\n')

// SUMMARISED: the review prompt told a second agent to distrust the builder's report, rerun every check, attack the
// chug detector with synthetic head-motion traces, look for everything that only fails on real hardware, check that
// nothing can be read as "you are fine to drive", and fix each real defect with a test that fails before the fix.
const reviewPrompt = (app) => [
  COMMON, '', SPEC, '',
  'YOUR TASK: review the app like someone who expects it to fail on real glasses tonight, then fix what you find. [Summarised, see the comment above.]',
  'The builder reported:', JSON.stringify(app, null, 1),
].join('\n')

const sitePrompt = (app, brand) => [
  COMMON, '', SPEC, '',
  'YOUR TASK: the Bottoms Up website. A single static page that makes people laugh and then want the app.',
  'YOUR FILES: ' + APP + '/site/ only. Copy what you need from brand/ and demo/shots/ into site/ (the site is deployed from this folder alone, so it must be self-contained).',
  '',
  'Inputs:',
  '- The brand kit in ' + APP + '/brand/ (tokens.css, fonts, sprites, logo, favicon, og.png, copy.md with taglines, blurbs, FAQ and the disclaimer). Brand agent report: ' + (brand ? JSON.stringify(brand.handoff) : 'NOT AVAILABLE: the brand agent failed; build the minimum yourself from the tokens in the spec.'),
  '- Real lens and phone screenshots in ' + APP + '/demo/shots/ (lens shots are RGBA 576 x 288 with brightness in the alpha channel: always show them on pure black). App agent report: ' + JSON.stringify(app.handoff),
  '- The reference for structure, deploy config and quality bar: ' + NEXT + '/site/ (static index.html, main.js, vercel.json, self-hosted font, real lens screenshots). Bottoms Up gets its own look, not Next\'s.',
  '',
  'Load the web-designer skill (and anti-slop-design) with the Skill tool and use their build, render and critique steps. The brief and the direction are fixed (8-bit arcade, the tokens above), so skip any interview or direction exploration.',
  '',
  'The page:',
  '- Hero: the wordmark, the tagline, a lens mock showing a real screenshot, a "private beta on Even Hub" status (no store link yet; do not invent one), and the trailer.',
  '- Trailer: a 9:16 video that the lead delivers later as media/bottoms-up-promo.mp4 with poster media/bottoms-up-poster.jpg. Build the player for exactly those two paths (muted autoplay only when in view, tap for sound, controls, no layout shift), and put a temporary poster there now so the page looks complete; the page must not break while the mp4 is missing.',
  '- Sections, with real screenshots from demo/shots/ in pixel-framed lens mocks: the counter, the water break as the 1UP, the chug timer with a pixel diagram of the head tilting back (sprites exist for this), the leaderboard as an arcade high-score table, rounds, the promille guess presented as the least trustworthy number on the page.',
  '- One toy, if time allows after everything else is solid: a "practice chug" high-score timer (press and hold a big arcade button; release stops the clock; best time kept in localStorage with try/catch). No device motion permission prompts.',
  '- FAQ from copy.md, the long disclaimer in full and readable, footer: made for fun by [the maker], independent app, not affiliated with or endorsed by Even Realities. Do not use Even Realities\' logo or imitate its site.',
  '- No analytics, no cookies, no external requests at all (fonts, scripts and media are local). Meta tags, Open Graph image, favicon, theme-color. Works without JavaScript for all content. Respects prefers-reduced-motion. Keyboard focus visible. Text contrast AA (body text on night is ink; beer and water colors are for large text and accents).',
  '- vercel.json like Next\'s (cleanUrls, cache headers for fonts, media, img).',
  '',
  'Verify by rendering: serve the folder locally on port 5475 and take headless Chrome screenshots at 390, 768, 1280 and 1920 px wide (full page) into ' + SCRATCH + '/site/; read them and fix clipped or wrapped text, overflow, blurry sprites (every sprite needs image-rendering: pixelated and integer scaling), weak contrast. Check there are zero failed requests and zero console errors, and that no request leaves localhost. Report the final screenshot paths in files.',
].join('\n')

const filmPrompt = (app, brand, scenes) => [
  COMMON, '', SPEC, '',
  'YOUR TASK: finish the promo film, stage 2: record the real lens from the simulator, composite it over the AI scenes, add the brand art, mix the sound, render, and review your own render frame by frame.',
  'YOUR FILES: ' + APP + '/demo/promo/ only (all of it, including capture/, but never change capture/app-dist/, which is the frozen build you record from).',
  'Ports: serve the frozen build from demo/promo/capture/app-dist/ on 5474 and run your own simulator with automation port 9422. Another agent uses 5473 and 9421 at the same time; do not touch those.',
  '',
  'Stage 1 (storyboard, scenes, sound, project skeleton) reported:', JSON.stringify(scenes, null, 1), '',
  'The app agent reported: ' + JSON.stringify(app.handoff), '',
  'The brand kit is in ' + APP + '/brand/ (sprites incl. the draining mug frames, wordmark, tokens). Brand agent report: ' + (brand ? JSON.stringify(brand.handoff) : 'NOT AVAILABLE: use pixel-styled text instead of sprites.'), '',
  'How Next did the same job: ' + NEXT + '/demo/promo/capture/ (record-sport.mjs and tools/: recording changed simulator frames with timestamps, cutting, encoding with alpha) and ' + NEXT + '/demo/promo/sport-v3/. Load the hyperframes, hyperframes-cli and media-use skills with the Skill tool before editing compositions.',
  '',
  'Do:',
  '1. Record every lens capture the storyboard asks for, from the frozen build, using the capture contract (demo=1, start=..., imu=script, chug=..., quiet=off). The simulator screenshot is RGBA 576 x 288 with brightness in the alpha channel. If the Mac screen is locked the simulator page freezes; Next\'s sim-client keep-alive (a long press every few seconds) handles it.',
  '2. Composite: the lens always reads as light floating in the wearer\'s view, in the upper half over the calm part of the scene, with a soft dark gradient behind it where the footage is bright. It must stay sharp and readable on a phone. Replace the placeholder slots with the brand sprites and wordmark.',
  '3. Mix the chiptune bed and the effects to the cut. No clipping; final loudness around -16 LUFS.',
  '4. Render demo/promo/bottoms-up-promo-9x16.mp4 (1080 x 1920, 30 fps, H.264 + AAC, 20 to 30 s), a web copy demo/promo/bottoms-up-promo-web.mp4 (same picture, at most 6 MB, faststart) and demo/promo/bottoms-up-poster.jpg (the most inviting frame, with the lens visible).',
  '5. Review: export one frame per second into a contact sheet, read it, and also read full-size frames of every beat. Fix and re-render until: all text is spelled right and stays inside the safe area, every lens overlay is readable, no clip shows a face, a logo or garbled text, the end card carries the line "For fun. Drink responsibly. 18+. Not affiliated with Even Realities.", sound and picture hit together at NEW HIGH SCORE. Put the final contact sheet at demo/promo/review/contact-sheet.png.',
  '',
  'Do not generate new AI clips unless a storyboard beat has no usable clip AND stage 1 left budget: the owner\'s hard limit is 350 Higgsfield credits for the whole film including what stage 1 spent (' + (scenes ? scenes.credits_spent : 'unknown') + ' so far). If you spend, report it.',
  'Verification to report: ffprobe of both mp4 files (duration, resolution, codecs, size), the loudness measurement, and the path of the contact sheet.',
].join('\n')

// SUMMARISED: the last agent was to copy the film into the site, rerun every check of the app from a clean state,
// compare the disclaimer text across the phone page, the site and the store listing word for word, scan for secrets
// and personal data, update the team repository's docs, and return the evidence for each check.
const finalPrompt = (r) => [
  COMMON, '', SPEC, '',
  'YOUR TASK: integrate everything and prove it works. You are the last agent; after you the lead reviews, commits, uploads and deploys. [Summarised, see the comment above.]',
  'Reports from the other agents (treat them as claims to check, not as facts):', JSON.stringify(r),
].join('\n')

const opts = (label, phaseName, schema) => ({ label, phase: phaseName, model: 'opus', schema })
const safe = (p, label) => p.catch((e) => { log(label + ' failed: ' + (e && e.message ? e.message : String(e))); return null })

phase('Build')
log('Starting app, brand kit and AI scenes in parallel')
const appP = safe(agent(APP_PROMPT, opts('app', 'Build', REPORT)), 'app')
const brandP = safe(agent(BRAND_PROMPT, opts('brand-kit', 'Build', REPORT)), 'brand-kit')
const scenesP = safe(agent(SCENES_PROMPT, opts('film-scenes', 'Build', SCENES_REPORT)), 'film-scenes')

const reviewP = appP.then((app) => app ? safe(agent(reviewPrompt(app), opts('app-review', 'Produce', REPORT)), 'app-review') : null)
const siteP = Promise.all([appP, brandP]).then(([app, brand]) => app ? safe(agent(sitePrompt(app, brand), opts('website', 'Produce', REPORT)), 'website') : null)
const filmP = Promise.all([appP, brandP, scenesP]).then(([app, brand, scenes]) => (app && scenes) ? safe(agent(filmPrompt(app, brand, scenes), opts('film-final', 'Produce', REPORT)), 'film-final') : null)

const [app, brand, scenes, review, site, film] = await Promise.all([appP, brandP, scenesP, reviewP, siteP, filmP])

if (!app) {
  log('The app agent returned nothing, so integration is skipped')
  return { app, brand, scenes, review, site, film, final: null }
}

phase('Integrate')
const final = await safe(agent(finalPrompt({ app, brand, scenes, review, site, film }), opts('integrate-verify', 'Integrate', REPORT)), 'integrate-verify')

return { app, brand, scenes, review, site, film, final }
