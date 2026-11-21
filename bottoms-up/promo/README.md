# Bottoms Up promo film

A 29 s vertical film (1080 x 1920) plus a 16:9 cut in an arcade frame for projectors. AI bar footage (Higgsfield, Seedance 2.5) with a simulated lens display and arcade title cards on top; chiptune music and effects are synthesised in code.

| Path | What |
| --- | --- |
| `bottoms-up-promo-9x16.mp4` | the film, 1080 x 1920, 29 s, with sound |
| `bottoms-up-promo-16x9.mp4` | the same film in an arcade frame, 1920 x 1080 |
| `bottoms-up-promo-web.mp4`, `bottoms-up-poster.jpg` | the 720 x 1280 copy and the poster the website plays (`../site/media/`) |
| `film/` | the HyperFrames project. `film/build.py` is the source of truth: it writes `index.html` and `compositions/` and copies clips, sound and brand art into `film/assets/` |
| `scenes/` | the seven AI clips (prompts: `../../prompts/bottoms-up/higgsfield.md`) |
| `audio/` | `make_audio.py` and the WAV files it writes |
| `wide/` | `frame.html`, the arcade frame of the 16:9 cut, and its two rendered stills |
| `finish.sh` | derives the 16:9 cut, the poster, the web copy and the review sheet from the vertical render |
| `review/contact-sheet.png` | one frame per second of the final film, the sheet the agent reviewed |

## Rebuild

Needs Python 3 with numpy, Node.js (for `npx hyperframes`), ffmpeg, and an internet connection during the render (the compositions load GSAP from a CDN).

```sh
cd bottoms-up/promo
python3 audio/make_audio.py                  # optional: regenerate the WAV files
cd film
python3 build.py                             # writes index.html and compositions/, stages assets/
npm run check                                # lint and layout checks
npm run render                               # renders to film/renders/
cp renders/<the new file>.mp4 ../bottoms-up-promo-9x16.mp4
cd .. && sh finish.sh                        # 16:9 cut, poster, web copy, review sheet
```

`wide/frame-coin.png` and `wide/frame-nocoin.png` are screenshots of `wide/frame.html` at 1920 x 1080 (with and without `?nocoin`); `finish.sh` blinks between them.

## Good to know

- The lens displays in the film are HTML mock-ups (`HUDS` in `build.py`), not captures of the app. The end card says so: "Lens display simulated."
- `build.py` can also take real lens captures: put a `<beat>.webm` in `capture/encoded/` and remove that beat from `HUDS`.
- Ligatures are switched off in every composition, because Pixelify Sans draws "fi" as something that reads like a capital A. See `../../HOW-IT-WAS-MADE.md`.
