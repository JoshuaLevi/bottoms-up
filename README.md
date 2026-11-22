# Bottoms Up: two promo films and a website, made with AI agents

The sources of two short promo films and one website for apps on the Even G2 smart glasses, with the real prompts and an honest account of how they were made. Someone at a smart-glasses workshop asked how the videos were made; this is the answer.

<p>
  <img src="bottoms-up/promo/bottoms-up-poster.jpg" alt="A frame of the Bottoms Up film: NEW HIGH SCORE, 4.21 s, with the simulated lens display above it" width="230">
  &nbsp;
  <img src="bottoms-up/brand/preview.png" alt="The Bottoms Up brand kit on one sheet: wordmark, pixel sprites, palette and type" width="420">
</p>

**Bottoms Up** is a joke app for a night out: it counts your drinks, makes you drink water in between, times how fast you can chug a beer by the tilt of your head, and knows whose round it is. It looks like an 8-bit arcade cabinet, and water is the 1UP.

**Next** is a workout app for the same glasses: it shows what to do now and for how long (the set, the rest, the meters to the green, the padel score) and then gets out of the way. Its code and its website are not in this repository, only its promo films.

Start with **[HOW-IT-WAS-MADE.md](HOW-IT-WAS-MADE.md)**.

## Watch

| | |
| --- | --- |
| Bottoms Up website, live | https://bottoms-up-g2.vercel.app |
| Bottoms Up film, 9:16, 29 s | [`bottoms-up/promo/bottoms-up-promo-9x16.mp4`](bottoms-up/promo/bottoms-up-promo-9x16.mp4) |
| Bottoms Up film, 16:9 in an arcade frame | [`bottoms-up/promo/bottoms-up-promo-16x9.mp4`](bottoms-up/promo/bottoms-up-promo-16x9.mp4) |
| Next sport film, 9:16, 35 s, with sound | [`next/promo/next-sport-9x16-v3-audio.mp4`](next/promo/next-sport-9x16-v3-audio.mp4) |
| Next sport film, 16:9 with a side panel | [`next/promo/next-sport-16x9-v3.mp4`](next/promo/next-sport-16x9-v3.mp4) |
| Next consumer ad, 9:16, 28 s | [`next/promo/next-ad-9x16.mp4`](next/promo/next-ad-9x16.mp4) |
| Next promo for developers, 16:9, 44 s | [`next/promo/next-promo.mp4`](next/promo/next-promo.mp4) |

## What's in here

| Path | What |
| --- | --- |
| [`HOW-IT-WAS-MADE.md`](HOW-IT-WAS-MADE.md) | the pipeline step by step, the timeline of the Bottoms Up day, what went wrong, what it cost, tips |
| [`prompts/bottoms-up/`](prompts/bottoms-up/) | what the owner asked for, the briefs the agents got (including the workflow script), every Higgsfield prompt, how the sound was made |
| [`prompts/next/`](prompts/next/) | the same for the Next films, including the ElevenLabs requests |
| [`bottoms-up/site/`](bottoms-up/site/) | the website: static HTML, CSS and one script, no build step, no external requests |
| [`bottoms-up/brand/`](bottoms-up/brand/) | the brand kit: pixel sprites and a wordmark drawn by code, tokens, fonts, all the copy |
| [`bottoms-up/promo/`](bottoms-up/promo/) | the film: the HyperFrames project, the seven AI clips, the sound generator, the 16:9 frame, the finished cuts |
| [`next/promo/`](next/promo/) | three Next films with their projects, the simulator capture scripts, the audio and its mix script |

The code of the two glasses apps is not included.

## Run the website locally

```sh
cd bottoms-up/site
python3 -m http.server 5476
# open http://localhost:5476  (the privacy page is /privacy.html locally)
```

## Rebuild the films

You need Python 3 (with numpy for the Bottoms Up sound), Node.js, ffmpeg, and an internet connection while rendering (the compositions load GSAP from a CDN, and `npx` fetches the HyperFrames CLI).

```sh
cd bottoms-up/promo/film
python3 build.py        # writes the compositions from one table of beats
npm run check           # lint, layout and contrast checks
npm run render          # renders the vertical film to renders/
```

The steps after the render (the 16:9 cut, the poster, the web copy) and the Next films are described in [`bottoms-up/promo/README.md`](bottoms-up/promo/README.md) and [`next/promo/README.md`](next/promo/README.md). To regenerate the brand kit: `node brand/scripts/build.mjs` and `python3 brand/scripts/compose.py` from `bottoms-up/` (the second needs Pillow).

You cannot regenerate the AI clips bit for bit: the prompts are here, but the model gives a different take every time. The clips that were used are in the repository.

## Credits

Made by [Joshua Silva Maniche](https://joshuasilvamaniche.nl), with:

- [Claude Code](https://claude.com/claude-code) from Anthropic as the agent: it asked the questions, wrote the briefs, ran the sub-agents, wrote the code and reviewed the frames
- [HyperFrames](https://hyperframes.heygen.com) for the video compositions (HTML and CSS rendered to video), with GSAP for the motion
- [Higgsfield](https://higgsfield.ai) with Seedance 2.5 for the AI background footage
- [ElevenLabs](https://elevenlabs.io) for the music, sound effects and the spoken line of the Next sport film
- Python and numpy for the Bottoms Up chiptune, which is synthesised from square waves, triangle waves and noise
- ffmpeg for everything between the steps: frames, bloom, cuts, loudness, the 16:9 frame, posters, web copies
- the fonts Press Start 2P and Pixelify Sans, both under the SIL Open Font License

## License

- Code (scripts, HTML, CSS, JavaScript, the HyperFrames compositions): [MIT](LICENSE).
- Films, AI clips, images, sprites, logos and the synthesised sound: [CC BY 4.0](LICENSE-media.md). Attribution: Joshua Silva Maniche, https://joshuasilvamaniche.nl.
- Fonts keep their own SIL Open Font License; the license files sit next to the font files.

Details and exceptions are in [LICENSE-media.md](LICENSE-media.md).

This is independent work. It is not affiliated with or endorsed by Even Realities. Lens displays in the Bottoms Up film are simulated; the lens screens on its website and the lens footage in the Next films come from the Even Hub simulator.
