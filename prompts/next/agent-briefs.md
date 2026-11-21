# Next: the agent briefs

The instructions the lead agent (Claude Code, talking to the owner) sent to the one agent that made all three Next films, on 20 November 2026 between 11:13 and 15:11 local time (CET). Cleaned for publication: local paths are shortened, names of people and other projects are replaced in square brackets; the briefs are otherwise the real text. Messages that only repeat an earlier one, or pass on file paths, are left out. In the briefs `next/demo/promo/` is the folder that is `next/promo/` in this repository; the app itself (`next/src` and so on) lives in a private team repository and is not included.

Read in order they show how the film grew: one brief, then eleven corrections, most of them about keeping the film true to what the app really does.

## 1. The first brief: a 16:9 promo without any AI media (11:13)

A fresh agent, named `next-promo`. Everything it needs to know is in the brief, because it starts with no context. The result is `next/promo/next-promo.mp4`; its own documents are `next/promo/film/SPEC.md`, `STORYLINES.md` and `REVIEW.md`.

> Make a 30 to 45 second promo video in English for "Next", an Even Hub app for the Even G2 smart glasses. Audience: [the workshop host] and the room at a workshop demo today. Deadline: a finished render within about 90 minutes.
>
> ## Context you need
>
> - Project: `next/` in a private team repository (TypeScript, Vite, Even Hub SDK 0.0.16). Read `README.md` there first: modules, controls, URL parameters (`?timeScale=10`, `?sleep=off`, `?seed=demo`), and scripts.
> - Next shows one step at a time on the lens with a timer that runs by itself. Gym: the current set with target and last time, one tap = done as planned, the rest timer starts and the next set appears at 0:00, a swipe in the rest corrects reps, tap-then-hold opens the menu, the lens dims after 15 s. Same engine for procedures (espresso backflush, inbound pallet check), recipes (V60), intervals, pomodoro. Also Body stats (weight, body fat, muscle mass chart), Spotify now playing with next track / play-pause in the menu, a display test. The tagline in the README is "What now, and for how long."
> - The why: on G2 only one plug-in runs at a time and every switch closes the previous one, and you can barely launch anything from the glasses. So Next bundles a whole domain (the gym) into one app, and the phone can go in the locker.
> - Existing footage: `next/demo/next-demo.mp4` and `.gif` (57 s raw simulator capture, made-up body data). `next/scripts/record-demo.mjs` records the glasses display from the official simulator through its automation API (`GET /api/screenshot/glasses` returns an RGBA PNG 576x288 where brightness is in the alpha channel; `POST /api/input` with click, up, down, double_click, context_menu). `next/scripts/lib/` has the process and simulator clients. `tools/scripts/make_hud_clips.py` in the same repository and `sim_record.py` turn recorded frames into clips with transparency. The demo video of [another project] was made the same way and is a style reference.
>
> ## How
>
> 1. Load the `hyperframes` skill (and `hyperframes-cli` if needed) with the Skill tool before writing any video code, and follow its render contract and work loop.
> 2. Record fresh glasses-display footage of the key moments from the simulator (set screen, tap, celebration, rest timer, correction, menu, packs list, a procedure step, body chart) using or adapting the existing scripts. Render the glasses display as glowing green on dark, the way the lens looks.
> 3. Storyboard first (5 to 7 scenes), then build, render, and check.
>
> ## Constraints
>
> - Only write inside `next/demo/promo/` (HyperFrames source, recorded frames, renders) and your scratchpad. Do not edit `next/src`, `next/scripts`, `package.json` or anything else in the repo: another agent is changing the app at the same time. Do not commit, push or upload anything.
> - Ports: the dev server uses 5173 and the simulator automation port 9321, and the other agent will also run the simulator later. Before you start the simulator or a dev server, check with `lsof -i :5173 -i :9321`; if they are busy, wait and retry, or use other ports if the scripts allow it. Stop every process you start.
> - WebKit freezes the simulator when the Mac screen is locked. If captures stall, check the lock state before debugging.
> - No paid or generative AI media: no image, video, voice or music generation services. Text, motion graphics, real simulator captures and screenshots only. Music only if synthesized locally and license-clean; silence is fine.
> - Body data must be the made-up demo data (`?seed=demo`), never real personal data; label the chart shot "demo data" in small type.
> - Make no claims that are not true. Next is a private beta on Even Hub, verified in the simulator; do not say it is in the store or tested on hardware. No emoji. No Even Realities logo or branding beyond the words "Even G2" and "Even Hub".
> - Headless Chrome screenshots (for the phone page, if you use it) must use their own `--user-data-dir` and an absolute `--screenshot` path; never touch the user's own Chrome.
>
> ## Done means
>
> - `next/demo/promo/next-promo.mp4`: 1920x1080, 30 to 45 s, H.264, under 30 MB. Verify with ffprobe.
> - A contact sheet of about 8 frames from the render that you have looked at yourself, checking for clipped or unreadable text and broken layout. Fix what you find and re-render.
> - Report back: the file paths, duration and size, a one-line description per scene, what footage is real simulator capture versus motion graphics, and anything you were unsure about.

## 2. Change of brief: a consumer ad with AI backgrounds (11:31)

Twenty minutes later the owner asked for a film "as if we sell it to consumers". The lead takes the generation on itself and keeps the film agent away from paid services.

> Change of brief from the owner, effective now. Instead of the 16:9 workshop promo, make ONE consumer-facing ad for Next, as if we sell it to Even G2 owners.
>
> - Format: 9:16 only, 1080x1920, 20 to 30 s, H.264, under 30 MB. Output `next/demo/promo/next-ad-9x16.mp4`. Drop the 16:9 render; keep any simulator HUD captures you already made, you need them.
> - Look: the green lens UI floating over real-life scenes, the way the wearer sees it through the glasses: HUD in the upper-middle of the frame, soft green glow, slightly translucent, never covering faces. Real simulator captures only for the HUD (alpha = brightness, render as green #00FF00-ish with glow).
> - Story (gym first): 1) hook: phone goes into the gym locker ("Leave your phone in the locker."); 2) a set with the HUD showing the set screen (e.g. "80 kg x 8 reps", "last 77.5 kg x 8"); 3) the rest timer counting down on its own while the person catches their breath, then the next set appears; 4) quick beat of a correction or the menu; 5) same app beyond the gym: a kitchen or coffee scene with a recipe or procedure step and its timer ("One app for every routine"); 6) end card: "Next" + "What now, and for how long." + "Built for Even G2. Coming to Even Hub." Short, punchy consumer copy, big readable captions for sound-off viewing.
> - Background scenes: I generate them with an AI service and put them in `next/demo/promo/scenes/` with a `scenes.json` manifest (file, what it shows, duration, where the HUD should sit). Expect them within about 40 minutes. Do NOT call any generation service yourself. While you wait: record the HUD captures you need for each beat, and build the composition with placeholder backgrounds so you only have to swap files.
> - Everything else from the first brief still holds: only write in `next/demo/promo/`, check ports before starting the simulator, no commits or uploads, no Even Realities logo, no claims that Next is in the store or tested on hardware, demo body data only.
> - Done means: the 9:16 render, a contact sheet of about 8 frames you have looked at, and a report as before. Reply now with one line confirming you switched.

## 3. The scenes are ready (11:41)

The lead had looked at frames of every clip before handing them over.

> All five background scenes are ready in `next/demo/promo/scenes/` (720x1280, 5.04 s each, no audio); see `scenes.json` for what each shows and where the HUD goes. I checked frames of every clip: no text or logos. Notes: 03-bench-pov has a dark ceiling in the upper half, ideal for the set screen. 04-rest-pov is dark at the top too. 05-kitchen-pov has a bright wall at the top, so put a soft dark gradient behind the HUD there. Ignore the `rejected-*` files. Scale the clips up to 1080x1920; a slight softness behind a sharp HUD is fine. Clips are 5 s, so trim or slow (max 0.8x) to fit the 20 to 30 s cut. Go ahead and finish the 9:16 render, then report.

## 4. One polish pass, from the contact sheet (11:48)

The lead reviews a contact sheet of the render and sends a numbered list. Point 1 is a truth problem the picture itself revealed.

> Good work, I reviewed the contact sheet. One polish pass, same constraints, overwrite next-ad-9x16.mp4 when done (keep a copy of the current render as next-ad-9x16-v1.mp4 first):
> 1. Contradiction: at ~17 s set 2/3 says "first time", right after "It remembers last time." Re-record the end of the rest and set 2 in a session that has history, so set 2 shows "last ... try ..." too. Use timeScale for that rest (keep the "fast-forward" label). The screen is unlocked now (11:48) and I keep the display awake until about 12:00.
> 2. At ~13.6 s "swipe to change, tap to save" washes out against the ceiling lights: put the same dark gradient behind the HUD as in the kitchen scene.
> 3. Fix the three TikTok right-edge safe-zone warnings (narrower caption block or earlier line breaks).
> 4. Also render an alternative end card where the last line is only "Built for Even G2." (without "Coming to Even Hub"), as next-ad-9x16-alt-endcard.mp4. The owner decides which one is used.
> Keep the 16:9 promo and film/. Report when done.

## 5. New brief: the sport film (13:21)

The owner narrowed the app to sports. Note the padel beat: it is planned both ways, because the padel screen was still being built by another agent.

> New brief from the owner: Next is now a sports app only (gym, golf, padel next). Make a new 9:16 consumer ad, `next/demo/promo/next-sport-9x16.mp4`, 20-30 s, same style and constraints as your last ad (captions for sound-off, safe zones, real simulator HUD only, no claims beyond truth, nothing committed or uploaded, keep the old renders).
>
> Story: 1) locker hook (reuse 01-locker), 2) gym set with the new pixel pictogram, then the rest with the ring, then the new big pixel focus clock ("The rest counts itself. Nothing else on your lens."), 3) golf: distance to the green over a golf POV ("142 m to the green. Front, back. No phone."), 4) padel teaser: score on the lens over a padel court POV ("Padel: every point, one tap.") if a padel HUD capture exists by 14:40, otherwise a caption-only padel beat over the padel scene, 5) end card: "Next. Your workout, on your glasses." plus "Built for Even G2." Drop the kitchen scene.
>
> HUD footage: record from the current build in `next/` in the private team repository (version 0.3.0; build it with `npm run build` into your own copy as before, do not edit the repo). Gym: `?timeScale=2` shows the focus clock after about 4 s of rest. Golf: `?golf=demo` (scripted walk on a real golf course; use `?golf=demo&timeScale=10` to speed it up). The Mac screen is often locked: send a `long_press` every few seconds while waiting (Next ignores it) so the simulator page keeps running.
>
> New AI background scenes are being generated now and will land in `next/demo/promo/scenes/` as `11-golf-fairway-pov.mp4`, `12-golf-walk-pov.mp4`, `13-padel-pov.mp4` within about 10 minutes, with `scenes.json` updated. Do not call any generation service yourself. Report when the render is done and checked.

## 6. Version 2 of the sport film: the quiet lens, real padel (13:45)

The app's design changed while the film was being cut (the lens now gets out of the way while you train), so the film follows the app.

> Good work on the sport ad. Please make v2 now from the current integration branch (the private team repository, branch feature/next-0.3, commit b61978d; build into your own folder again, do not edit the repo). Overwrite `next-sport-9x16.mp4` after copying the current one to `next-sport-9x16-v1.mp4`.
> 1. Rest beat: the big focus clock no longer exists. Record the new quiet view: after the tap the full rest view with the ring is up briefly, then 8 s without input it collapses to one small dim number in the top right corner ("2:20"), turning bright in the last 10 s. Caption idea: "Then it gets out of the way." Record at real speed if you can (long_press keep-alive every few seconds is a no-op, it does not wake the full view); if you speed it up, label it "sped up".
> 2. Padel is now real: record `?padel=demo` (a match in progress: tap = point us, swipe = point them; e.g. 30-15, tap 40-15, swipe 40-30, swipe 40-40 "Golden point", tap = game). Replace the caption-only beat with the real HUD over 13-padel-pov, caption "Padel: every point, one tap." (no "is next" any more).
> 3. Golf: keep your 1x recording; you may use 11-golf-fairway-pov (now ready, bright sky: dark gradient behind the HUD) for a second golf shot. Golf will also get a quiet corner view later today, no need to wait for it.
> 4. Keep the end card "Your workout, on your glasses." / "Built for Even G2."
> Report when rendered and checked, with a contact sheet.

## 7. Sound: ElevenLabs music and effects (14:04)

A second version with sound. The limits on generations and the rule about the key are in the brief.

> New task from the owner: make a second version of the sport ad with music and sound effects, keep the current silent `next-sport-9x16.mp4` unchanged. Output `next/demo/promo/next-sport-9x16-audio.mp4` (same picture, AAC stereo audio).
>
> Use the ElevenLabs CLI that is installed and logged in (`elevenlabs`, see `elevenlabs music compose --help`, `elevenlabs text-to-sound-effects convert --help`, and `--schema` for the request fields). Never print, log or write the API key or any auth file; use the CLI's own login only. Keep credit use modest: at most 2 music generations and at most 8 sound effects; check `--dry-run` first.
> - Music: one instrumental bed of about 29 s matching the cut: modern, minimal, upbeat electronic with a clean pulse for a sports product, no vocals; calm for the locker hook, lifting at the bench, a drop or breath when the lens "gets out of the way" (about 10.3-13.6 s), energy for padel, and a clean resolve on the end card. Duck it under nothing (there is no voice), but keep it at about -16 LUFS integrated with the SFX on top.
> - SFX, subtle and short: locker door and lock click (0-3.5 s), a soft UI tick on each lens tap (set done at about 7.3 s, padel points), a gentle collapse/whoosh when the rest view shrinks to the corner number, a golf ball strike or soft wind on the fairway, padel ball pops on the court, a soft chime on the end card. Nothing harsh; this is a calm premium feel.
> - Save the generated audio files in `next/demo/promo/audio/` with a small `audio.json` listing each prompt, the CLI command (without secrets), duration and where it is placed.
> - Mix with ffmpeg (or HyperFrames audio tracks), loudness about -14 LUFS integrated for social, true peak below -1 dBTP; verify with ffmpeg's ebur128 or loudnorm analysis and report the numbers.
> - Note in the report what ElevenLabs says about commercial use of generated music for the owner's plan if the CLI or docs expose it; do not guess.
> Same rules as before: nothing committed or uploaded, keep all old renders. Report when done with the measured loudness and a short list of cues with timestamps.

## 8. Round 3: feedback after showing it (14:30)

Someone who saw the film could not see the voice feature, and gave feedback on health claims. The lead turns that into a storyboard task and a truthfulness check of every frame.

> New round for the sport video, based on feedback from [the workshop host]:
> A. He could not see the golf voice feature. The golf part needs a clear Ask moment: wearer holds to talk, asks "How far to the hole?", the lens shows Listening, then the distance and a club suggestion, then it folds back to the small corner number. It is push-to-talk, NOT "Hey Even" (that cannot route into Hub apps), so no caption or voice line may say "Hey Even".
> B. Truthfulness after his health feedback: check every frame and caption of the current sport video for claims about heart rate, R1 ring data or Apple Health sync. Kcal must read as an estimate. List what you find and fix it in the new cut.
>
> The next-golf agent is adding a `?ask=demo` mode so the real Ask flow can be recorded in the simulator; its screenshots will land in next/demo/promo/capture/ask/. Do NOT wait for it in this turn. Do the prep now and then end your turn with a short report:
> 1. Storyboard for v3 (silent and audio, same 9:16 1080x1920, aim for 30-35 s total, keep gym and padel tight). Where the Ask beat goes, how long, and the captions.
> 2. Which existing scene carries it (11-golf-fairway-pov or 12-golf-walk-pov, reuse first). If you think a new Higgsfield clip is really needed, do not generate it: put the reason and the credit estimate in the report.
> 3. For the audio version: one short ElevenLabs text-to-speech line for the wearer's question (natural, calm, outdoor-plausible; CLI login only, never print or store the key), plus the SFX for Listening and the answer. Generate the voice line now and note the credits used. Keep -14 LUFS for the final mix.
> 4. The list from B.
> Keep v2 files as they are; v3 gets new file names (next-sport-9x16-v3.mp4 and next-sport-9x16-v3-audio.mp4). I will message you when the Ask captures are ready.

## 9. Decisions on the storyboard (14:34)

The hook line changes because the old one promised more than was verified.

> Good prep, decisions:
> 1. Storyboard approved. Ask caption follows the real gesture in the capture (the golf agent reports it; I will pass it on with the capture paths).
> 2. Hook: drop "Leave your phone in the locker" (phone must stay in Bluetooth range and the Hub WebView can be suspended, unverified). Use "Phone down. Eyes up." on the locker or walk-in shot, your pick. Also drop "No phone" on golf as you proposed.
> 3. No new Higgsfield clip. POV is enough.
> 4. Audio: compose the new ~31 s bed (1 music generation, approved) with the duck under the voice. Reuse the existing tick and chime SFX, no new SFX credits. Keep vo-ask.mp3.
> 5. kcal: keep the "kcal: estimate" footnote. Avoid the odd "0 min · ~1 kcal" frame: recapture the gym rest later in a session (with ?timeScale) so the line reads plausibly, or crop the line out of that beat.
> 6. Ask beat: small footnote "Simulator demo" during the Ask beat. End card: add "Lens footage: Even Hub simulator".
> Build what you can now (hook, gym, padel, end card, music bed) and slot the Ask beat in when the captures arrive. Then render v3 silent and v3 audio, measure loudness, and report with paths and a contact sheet.

## 10. The Ask captures arrive (14:38)

Another agent had added a demo mode to the app so the voice flow could be recorded. The caption follows the real gesture, not the nicer-sounding one.

> Ask captures are ready in next/demo/promo/capture/ask/ (raw simulator RGBA 576x288, brightness in alpha, same as before):
> 01-golf-view.png ("Hole 1 · Par 4 · 1 stroke", "144 m · 7 iron", front 130 · back 159, map)
> 02-listening.png ("Listening... 1 s   tap = done")
> 03-answer.png (answer row "144 m · 7 iron")
> 04-quiet-corner.png (only "144 m", dim, top right)
> The branch is merged into feature/next-0.3 in the main checkout, so you can also record it live: `npm run dev` on a free port, simulator with http://127.0.0.1:<port>/?golf=demo&ask=demo&sleep=off; the walk stands 90 s at 144 m.
> Real gesture (from the code): tap then hold opens the menu, choose Ask, speak up to 5 s, tap to send. So the first caption is "Ask from the menu." (not "Hold to ask."). Suggested order for the beat: start on the quiet corner (dim "144 m"), menu, Listening with the spoken question, the answer row, fold back to the corner. The answer duplicates the main row by design (the real model is asked for the same shape), so make the answer row the visual focus. Then render v3 silent and audio as agreed.

## 11. One more beat: music (14:58)

The owner missed the Spotify connection in the film.

> Addition from the owner: the video should also show the Spotify connection, as a short beat in the gym (during the rest: the now-playing line on the lens and "Next track" from the menu, about 3 s). The next-art agent is building a `?music=demo` stand-in with made-up track names; its captures will land in next/demo/promo/capture/music/ and I will message you. Plan:
> 1. Render v3 silent and audio now with the Ask beat, as agreed, so we have a version for [the workshop host] soon.
> 2. Leave room in the gym rest for the music beat. Try to keep the total length so the v3 bed still fits; if it gets longer, re-edit the bed on its bars first; one more music generation only if the re-edit clearly does not work, and tell me.
> 3. Captions: something like "Your music, one tap away." Small footnote "Spotify Premium". Do not show the Spotify logo and do not use real song or artist names.
> 4. When the music captures arrive, render v3 final (silent and audio) with the music beat, measure loudness, and report with paths and a contact sheet. Disk is tight (about 5 GB free): delete intermediate frames you no longer need.

## 12. A caption that was not true (15:11)

The last fix before the final render.

> Final checked (34.7 s, -14.0 LUFS, contact sheet good). One caption fix: "Your music, one tap away." is not accurate, since skipping is tap-then-hold, then Next track. Change it to "Your music. Skip from the menu." (keep the Spotify Premium footnote). Re-render silent and audio under the same names, re-measure, and report. After that, make a web version for the site from the AUDIO file: 720x1280, H.264 CRF 23, AAC 128k, faststart, and a poster JPG from a strong frame (the Ask answer or the bench set), into next/demo/promo/web/ as next-sport.mp4 and next-sport-poster.jpg. Report the paths and sizes.

## The film agent's own documents

The agent wrote down its choices next to the work. They are in this repository as written:

- [`next/promo/film/STORYLINES.md`](../../next/promo/film/STORYLINES.md): three storylines for the first promo, one built.
- [`next/promo/film/SPEC.md`](../../next/promo/film/SPEC.md): the spec the agent wrote for itself before building: goal, look, motion, shot list, a list of banned cliches, and the frames to check.
- [`next/promo/film/REVIEW.md`](../../next/promo/film/REVIEW.md) and [`next/promo/ad/REVIEW.md`](../../next/promo/ad/REVIEW.md): what was checked, the weakest shot, and honesty notes (what is real capture, what is sped up).
