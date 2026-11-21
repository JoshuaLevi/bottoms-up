# Next promo films

Three films (one of them also in 16:9) for Next, a workout app for Even G2 smart glasses, made in one day by one film agent. They show the same pipeline at three stages: first without any generated media, then with AI backgrounds, then with sound.

| Film | What | Project |
| --- | --- | --- |
| `next-promo.mp4` | 16:9, 44 s, silent. For a room of developers: real simulator captures and motion graphics, no generated media. | `film/` |
| `next-ad-9x16.mp4` | 9:16, 28 s, silent. A consumer ad: the lens display over AI-generated gym and kitchen scenes. | `ad/` |
| `next-sport-9x16-v3-audio.mp4` | 9:16, 35 s, with music, effects and one spoken line. Gym, music, golf with a voice question, padel. | `sport-v3/`, `audio/` |
| `next-sport-16x9-v3.mp4` | 16:9, the same film and sound in a frame with a panel next to it, for a monitor or projector. | `wide/` |

The app itself is not in this repository. Its website is https://next-g2.vercel.app.

## What is where

| Path | What |
| --- | --- |
| `film/`, `ad/`, `sport-v3/` | HyperFrames projects. In `ad/` and `sport-v3/`, `build.py` is the source of truth: it writes `index.html` and `compositions/` from one table of scenes. `assets/scenes/` holds the AI clips, `assets/hud/` (or `assets/lens/`) the lens clips cut from simulator recordings. |
| `film/SPEC.md`, `film/STORYLINES.md`, `film/REVIEW.md`, `ad/REVIEW.md` | the film agent's own spec, storylines and review notes, as written |
| `wide/` | the 16:9 version of the sport film: the upper part of the vertical cut in a frame on the left, a panel with the app's name, a list that follows the beats and a QR code to the app's website on the right. `assets/film.mp4` is not in the repository; `build.py` copies it from the 9:16 cut |
| `scenes/scenes.json` | what every AI clip shows, which beat it serves and where the lens overlay goes (prompts: `../../prompts/next/higgsfield.md`) |
| `audio/` | the ElevenLabs outputs, their request bodies (`requests/`), the record of every generation and cue (`audio.json`) and the mix script (`mix_v3final.py`); see `../../prompts/next/audio.md` |
| `capture/` | the scripts that recorded the lens from the official Even Hub simulator and turned the frames into clips |

## Rebuild a film

Needs Python 3, Node.js (for `npx hyperframes`), ffmpeg, and an internet connection during the render (the compositions load GSAP from a CDN).

```sh
cd next/promo/sport-v3
python3 build.py                             # writes index.html and compositions/
npm run check
npm run render                               # renders the silent picture to sport-v3/renders/
cp renders/<the new file>.mp4 ../next-sport-9x16-v3.mp4
cd ../audio && python3 mix_v3final.py        # mixes the sound and writes ../next-sport-9x16-v3-audio.mp4
```

`ad/` works the same way (`python3 build.py`, then `npm run render`); `film/` has no build script, its compositions are written by hand. For the 16:9 version:

```sh
cd next/promo/wide
python3 build.py                             # copies the 9:16 cut to assets/film.mp4 and writes the panel
npm run render                               # silent; put the sound of the 9:16 cut on it:
ffmpeg -i renders/<the new file>.mp4 -i ../next-sport-9x16-v3-audio.mp4 -map 0:v -map 1:a -c copy next-sport-16x9.mp4
```

## How the lens was captured

The lens display in these films is the real app running in the official simulator, not a mock-up. The scripts in `capture/` are here as an example; they need the app's build and the simulator package, so they do not run from this repository as they are.

1. `record-sport.mjs` serves a frozen copy of the app's build, starts the simulator with its automation port, and drives the app with scripted inputs (`POST /api/input` with click, up, down, context_menu). In a loop it asks for the glasses display (`GET /api/screenshot/glasses`, a 576 x 288 PNG with the brightness in the alpha channel) and stores every frame that changed, with its time, in a timeline file. Each "journey" in the script is one scripted session: a gym set, a golf hole, a padel game, the voice question.
2. `tools/encode_lens.py` turns that timeline into a constant-rate video: green on black, scaled three times with hard pixels, with a soft bloom added in ffmpeg.
3. `tools/cut_hud_*.sh` cut the beats out of those videos into `assets/hud/`. A row that reads oddly out of context is masked there with a black box.
4. In the composition the clip sits over the scene with `mix-blend-mode: screen`, so black adds nothing and green adds light, the way a waveguide display adds light to what you see. A dark gradient behind it keeps it readable over bright footage.

Two things that cost time: the simulator page freezes when the Mac's screen is locked (the scripts send a harmless long press every few seconds to keep it alive), and captures made with a sped-up clock must be labelled as sped up in the film.

## Left out of this repository

Raw frame dumps and the encoded full-length lens recordings (the cut clips in `assets/` are what the films use), the frozen app builds, earlier cuts and the project folders behind them, two rejected AI takes, review sheets, and the caches of the render tool.
