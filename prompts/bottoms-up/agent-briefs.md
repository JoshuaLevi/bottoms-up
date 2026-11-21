# Bottoms Up: the agent briefs

The instructions the lead agent (Claude Code, talking to the owner) gave to the agents that made the film, the brand kit and the website. Times are local (CET) on 20 November 2026. Cleaned for publication: local paths are shortened to paths inside the project, names of people and other projects are replaced in square brackets, and account details are removed; the briefs are otherwise the real text. In the briefs `demo/promo/` is the folder that is `bottoms-up/promo/` in this repository. The app's own code is not in this repository, so briefs that are only about the app are summarised.

## 1. The workflow (15:02)

The build started as one scripted workflow: three agents in parallel (app, brand kit, film stage 1), then a review, the website and film stage 2, then an integration agent. The script, with every prompt in it, is [workflow-script.js](workflow-script.js). The parts to read there:

- `COMMON`: the rules every agent gets (which folders are yours, no git, no deploys, report only what you verified).
- `SPEC`: the product spec, the canonical disclaimer text, the brand tokens and the capture contract.
- `BRAND_PROMPT`: the brand kit, drawn by code.
- `SCENES_PROMPT`: film stage 1: storyboard, AI scenes within a credit budget, synthesised sound, project skeleton.
- `filmPrompt`: film stage 2: record the lens from the simulator, composite, mix, render, review frame by frame.
- `sitePrompt`: the website.

The workflow was stopped after twelve minutes. Its film stage 2 waited for the finished app (to record the real lens from the simulator), and the owner needed only the film within the hour. By then film stage 1 had generated the seven AI clips and the sound, and started the project skeleton.

## 2. The film agent (15:15)

Started as a fork of the lead, so it already knew the whole conversation. This brief replaces the simulator captures with a lens rebuilt in HTML and sets a deadline in clock time.

> You are now the film agent. The workflow was stopped at 15:14 because the owner presents at about 16:10 and needs ONLY the promo video for that. Finish the film now, without waiting for the app.
>
> Deadline (check `date` as you go): a complete, watchable full-resolution render by 15:40; final by 15:50. If you are behind, cut scope (fewer beats, simpler overlays), never the deadline. A simple film that exists beats a better one that is late.
>
> Your files: bottoms-up/demo/promo/ only. Do not run git, do not deploy, do not launch the Even Hub simulator (the owner is using this Mac to present; no windows may pop up). Headless rendering is fine.
>
> State on disk from the stopped stage-1 agent (inspect it first, reuse everything usable, do not start over):
> - demo/promo/scenes/01-bar-arrive-pov.mp4, 02-beer-set-pov.mp4, 03-water-slide.mp4, 04-chug-pov.mp4, 05-table-cheers-pov.mp4, 06-round-tray.mp4, 07-walk-home-pov.mp4 (AI clips, 720p 9:16 5 s, NOT yet reviewed; there is no scenes.json yet)
> - demo/promo/audio/: music-bed.wav, sfx-*.wav, mix-reference.wav, make_audio.py
> - demo/promo/film/: partial HyperFrames scaffold (build.py, index.html, hyperframes.json, package.json, meta.json, assets/fonts)
>
> What changes versus the original plan:
> 1. No simulator captures. The lens overlays are mock HUDs built in HTML/CSS inside the compositions: a 576x288 (2:1) transparent box, lens green #3dff6e text with a soft glow, placed in the upper half over the calm part of each scene with a soft dark gradient behind it where footage is bright. Make them look like the real G2 display, not like the arcade title cards: look at the real lens screenshots on the Next website (a gym set, padel, golf) for how the firmware renders text and bordered lists (a plain clean sans, thin rounded borders, no pixel font). Content per beat follows the product spec: home list + scoreboard, "+1 BEER  3 tonight", "WATER BREAK / 1UP", chug READY then a running timer counting up to 4.21 s, "NEW HIGH SCORE 4.21 s  #1 tonight", the scores table (ME, SAM, ALEX, KIM), "NEXT ROUND: SAM". The chug timer must count up in sync with the tilt in clip 04.
> 2. Arcade title cards and overlays (INSERT COIN, PLAYER 1 READY, 1UP, NEW HIGH SCORE, GAME OVER: GO HOME) use the brand tokens and Press Start 2P, as planned.
> 3. A brand agent is delivering the film-critical art within about 8 minutes into bottoms-up/brand/logo/ (wordmark PNGs) and brand/sprites/ (mug fill frames, water glass, heart, trophy, coin, crown). Use them if they are there when you reach the end card; otherwise set the wordmark in Press Start 2P. Do not wait for them.
>
> Do:
> - Load the hyperframes skill (and hyperframes-cli, media-use if needed) before editing compositions.
> - Review every clip first (a few ffmpeg frames each, read them): drop any with a recognisable face, readable logo or brand text, garbled hands. Work around a dropped clip with a title card; only generate a replacement on Higgsfield if a core beat (the chug) is unusable, and only within the owner's hard limit of 350 credits total for the film (check the balance tool before and after, and never spend past that limit).
> - Cut: 9:16, 1080x1920, 30 fps, 20 to 30 s, English text only, sound on (music bed + effects from demo/promo/audio, high-score hit in sync, no clipping). End card: wordmark, "for Even G2", and the line "For fun. Drink responsibly. 18+. Not affiliated with Even Realities."
> - Render demo/promo/bottoms-up-promo-9x16.mp4 (H.264 + AAC). Then review: a contact sheet with one frame per second plus full-size frames of each beat; fix spelling, text outside the safe area, unreadable lens overlays, sync. Save the sheet as demo/promo/review/contact-sheet.png.
> - Then, because it will be shown on a projector: demo/promo/bottoms-up-promo-16x9.mp4 (1920x1080) made from the finished vertical film placed in the middle of an arcade-cabinet style frame in the brand tokens (wordmark on one side, a blinking INSERT COIN / high-score table on the other, the same sound). Keep this cheap: one composition or an ffmpeg overlay, not a re-edit.
> - Also demo/promo/bottoms-up-poster.jpg and a web copy demo/promo/bottoms-up-promo-web.mp4 (at most 6 MB, faststart) if time remains after the two films.
>
> Return: the absolute paths of every output, ffprobe facts for each film (duration, resolution, codecs, size), which clips you used or dropped and why, credits spent if any, and what you would still fix.

## 3. The brand agent (15:15)

A fresh agent that reads its full brief from the workflow script and gets one change: the art the film needs comes first.

> You are taking over the brand kit for "Bottoms Up", an 8-bit arcade styled joke drinking app for Even G2 smart glasses. A previous agent started this job and was stopped a few minutes in; continue from what is on disk, do not start over.
>
> Your full brief is in this file: workflow-script.js
> Read the string constants COMMON (rules for every agent), SPEC (product, brand tokens, disclaimer text) and BRAND_PROMPT (your deliverables). They apply in full, with the changes below.
>
> Your files: bottoms-up/brand/ and bottoms-up/store/ only. No git commands, no deploys.
>
> Already on disk: brand/tokens.css, brand/fonts/ (check whether both fonts and their licenses are complete), brand/scripts/lib/ (the start of the drawing scripts), empty brand/logo/ and brand/sprites/.
>
> CHANGE OF ORDER, this matters: the owner presents a promo film at about 16:10 today and a film agent is cutting it right now. It needs these first, within about 8 minutes of you starting, as transparent PNGs at 8x scale with hard pixel edges:
> 1. brand/logo/: the BOTTOMS UP wordmark, stacked and one-line, transparent background (plus the versions on the night color).
> 2. brand/sprites/: the beer mug in 5 fill levels (full to empty), the water glass, the heart (water is the 1UP), the trophy, the coin, the crown.
> Get those written to disk first, even if rough, then look at them (read the PNGs) and improve them in place under the same file names. Use predictable names: brand/logo/wordmark-stacked.png, wordmark-line.png, brand/sprites/mug-0.png (empty) to mug-4.png (full), water.png, heart.png, trophy.png, coin.png, crown.png, each also as -8x where you keep a 1x original (the 8x file is the one the film uses: mug-4-8x.png and so on).
>
> After that, finish the rest of the brief in its original order: remaining sprites, SVG versions, favicon, apple-touch-icon, og.png, preview.png contact sheet (look at it and fix what reads badly), copy.md, store/tagline.txt and store/description.txt with verified character counts, brand/README.md.
>
> Return: every file with its pixel size, the character counts of the store texts, and anything you could not finish.

## 4. The website, assigned to the brand agent (15:24)

The brand agent had finished and knew the kit best, so it got the website. The brief is `sitePrompt` from the workflow script plus these differences.

> New task for you: build the Bottoms Up website now, since you know the brand kit best. Brand kit accepted, thanks.
>
> Your brief is the function sitePrompt in the same script file you read before (workflow-script.js). Read its text: the page, its sections, the rules (no external requests, works without JavaScript, contrast, reduced motion), vercel.json, and the render checks at 390, 768, 1280 and 1920 px. COMMON and SPEC still apply. Load the web-designer and anti-slop-design skills with the Skill tool for their build, render and critique steps; the brief and direction are fixed, so skip interviews and direction exploration.
>
> Your files for this task: bottoms-up/site/ (new), and brand/ stays yours for fixes. Copy what the site needs from brand/ into site/, the site is deployed from that folder alone. No git, no deploy, no simulator, no windows on screen (the owner is presenting on this Mac): headless Chrome only, with its own --user-data-dir and absolute screenshot paths. Serve locally on port 5475.
>
> Differences from the brief as written:
> 1. The trailer already exists. Copy bottoms-up/demo/promo/bottoms-up-promo-web.mp4 to site/media/bottoms-up-promo.mp4 and demo/promo/bottoms-up-poster.jpg to site/media/bottoms-up-poster.jpg. The film agent may still re-render: copy both again as your last step and say which timestamps you copied. It is a vertical 9:16 film (720 x 1280 in the web copy, 29 s, with sound).
> 2. There are no lens screenshots yet (demo/shots/ does not exist; the simulator run is postponed until after the presentation) and no app agent report. So build the lens mocks in HTML/CSS: a 2:1 pure black box with lens green #3dff6e text, in the same look the film uses for its simulated lens (see the markup and CSS in demo/promo/film/compositions/ and the film's contact sheet at demo/promo/review/contact-sheet.png; the real display renders a plain clean sans with thin rounded borders, not the pixel font). Take the page contents from the app's real flow (src/core/flow.ts, src/core/demo.ts and whatever lens page code exists under src/ when you look; the app is still being built by another agent, read only). Keep every lens mock in one clearly marked block with a stable id, so each can be swapped for a real 576 x 288 screenshot later with a one-line change. Add the small print "Lens display simulated" once near the first mock.
> 3. If you show the head-tilt sprite large in the chug diagram, give it the extra pass you mentioned.
>
> Return: the final screenshot paths, the evidence for zero failed requests, zero console errors and no request leaving localhost, the list of lens mock ids and what each shows, and anything not finished.

## 5. A second cut that was dropped (15:44 to 15:51)

The owner asked for one more AI shot, a person chugging a beer seen from the outside. The lead generated it, told the film agent to prepare a second cut around it, and eight minutes later told it to stop and put the project back: the owner did not like the shot. The first cut stayed final. Those three messages and the prompt for that shot are left out of this log.

## 6. The ligature bug (15:54)

Found in the film and on the website by looking at rendered frames, then passed on to the agent reviewing the app, whose phone page uses the same font:

> One confirmed defect to add to your list: Pixelify Sans draws its "fi" ligature like a capital A, so "affiliated" reads "afAliated" and "first" reads "Arst". It was caught in the film and on the website (both fixed). The app's phone page uses the same font (src/phone/phone.css), so turn ligatures off there for all text: html { font-variant-ligatures: none; font-feature-settings: "liga" 0, "clig" 0; }. Check the rendered phone page in headless Chrome afterwards: the long disclaimer contains "affiliated" and other text may contain "first", "fight", "confirm" or "five".

## 7. The beer glass (15:56)

The owner's idea: play the trailer inside a beer glass that empties as the video plays. Five minutes after this brief went out the owner dropped the idea ("leave that beer glass feature, stop these agents"), so it was never finished and is not on the site. The brief is kept because it shows how a one-line wish becomes a checkable task.

> New task on the site, wanted within about 10 minutes: put the trailer inside a beer glass that empties as the video plays. The owner's words: "put the video in a beer glass, and the further the video goes, the emptier the glass gets."
>
> Note first: I changed two things in your files while you were idle. site/site.css (the html rule) and both tokens.css files now turn ligatures off, because Pixelify Sans draws "fi" like a capital A ("afAliated", "Arst", "Aght"). The live site is already redeployed with that. Keep it.
>
> Your files: bottoms-up/site/ (and brand/ if you need a new sprite). No git, no deploy (I deploy after checking), headless only, no windows.
>
> Design, in the brand's pixel style (hard edges, 4 px outlines, hard offset shadow, no blur, no soft gradients):
> - The trailer's frame becomes a tall pixel beer mug: the 9:16 video is the inside of the glass, with a thick glass wall around it (outline plus a lighter inner wall), a flat thick base, and a mug handle on the right side like the handle in the brand mug sprite. On narrow phones the handle may shrink or drop so nothing overflows sideways; the video must not get smaller than it is now at 390 px.
> - The beer: a see-through amber layer over the video (the beer token at roughly 25 to 30 percent opacity, so the film stays easy to watch, pointer-events none) with a pixel foam head on top of it (foam token, a bumpy pixel top edge, about 20 px tall). At the start the glass is full: beer covers the whole video and the foam sits at the rim. As the video plays the level drops in step with currentTime / duration; at the end the glass is empty and the video is clear. The lens overlays live in the top third of the film, so they clear first, which is what we want.
> - Drive it from the video itself: update on timeupdate plus requestAnimationFrame while playing so the level moves smoothly, also on seeking and on loadedmetadata. If the trailer loops or is replayed, the glass refills. Step the level in whole pixels so the edge stays crisp.
> - A small readout under the glass in Press Start 2P that follows the level, for example "GLASS 62% FULL", and "EMPTY. AGAIN?" at the end (make that one a button that restarts the trailer). The existing muted-autoplay-in-view behaviour, the tap-for-sound control and the native controls keep working and stay reachable (the beer layer must never block clicks or cover the controls so they cannot be used).
> - A few pixel bubbles rising in the beer are welcome if cheap; none with prefers-reduced-motion. The level itself still follows the video under reduced motion, because it is a progress display, not decoration.
> - Without JavaScript: the glass frame with the plain video and its native controls, no beer tint stuck over the picture.
> - No layout shift when the video loads; no new external requests.
>
> Verify by rendering, headless: with your Playwright setup load the page at 1280 and at 390, set the video's currentTime to 0, to half and to the end (dispatch the events your code listens to), and screenshot the trailer block each time into <scratchpad>/site/glass/ as 1280-0.png, 1280-50.png, 1280-100.png, 390-0.png, 390-50.png, 390-100.png. Read them and fix what looks wrong (blurry edges, handle overflow, foam covering the controls, the tint too heavy to read the lens text). Rerun your check script: zero failed requests, zero console errors, no host other than localhost, no sideways scroll at 390.
>
> Return the six screenshot paths, the check result, and anything you could not finish.

## 8. Briefs about the app (summarised)

- **App agent (15:16):** take over the app from the stopped workflow's agent, continue from what is on disk, and read the full task from `APP_PROMPT` in the workflow script.
- **Review agent (15:52):** review the app "like someone who expects it to fail on real glasses tonight", the head-tilt chug detector first. It was stopped together with the beer-glass work, before it had changed anything.
- **Pre-publication review (the next day):** a full check of the app, the listing texts and the site before publishing.
