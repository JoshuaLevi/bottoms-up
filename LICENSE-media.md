# License for media and text

This repository has three kinds of content, each with its own license.

## 1. Code: MIT

Scripts, HTML, CSS, JavaScript and the HyperFrames compositions are under the MIT License, see [LICENSE](LICENSE). That covers, among others, `bottoms-up/site/` (except its media, images and fonts), `bottoms-up/brand/scripts/`, every `build.py`, `finish.sh`, `make_audio.py`, the compositions and the capture and mix scripts under `next/promo/`.

## 2. Media and text: CC BY 4.0

The following are licensed under the Creative Commons Attribution 4.0 International license (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/

- the finished films: `bottoms-up/promo/bottoms-up-promo-*.mp4`, `bottoms-up/site/media/`, and the `.mp4` files directly in `next/promo/`
- the AI-generated background clips: `bottoms-up/promo/scenes/`, and the `assets/scenes/` folders of the film projects
- the lens clips recorded from the simulator: `next/promo/*/assets/hud/` and `next/promo/film/assets/lens/`
- images: posters, the review sheet, the Open Graph image, the brand preview, the frame stills in `bottoms-up/promo/wide/`
- the brand art: the sprites, the wordmark and the icons in `bottoms-up/brand/` and their copies in `bottoms-up/site/` and the film projects
- the synthesised sound of the Bottoms Up film: `bottoms-up/promo/audio/*.wav` and its copies
- the writing: this repository's documentation, the copy in `bottoms-up/brand/copy.md` and the prompt logs in `prompts/`

You may share and adapt this material for any purpose, including commercially, as long as you give credit:

> Joshua Silva Maniche, https://joshuasilvamaniche.nl

and say if you changed it.

## 3. Fonts: SIL Open Font License 1.1

Press Start 2P and Pixelify Sans are not ours. They keep their own SIL Open Font License; the license texts (`OFL-press-start-2p.txt`, `OFL-pixelify-sans.txt`) sit next to the font files in `bottoms-up/brand/fonts/`, `bottoms-up/site/fonts/`, `bottoms-up/promo/film/assets/fonts/` and `bottoms-up/promo/wide/assets/`.

## Not covered, and things to know

- **ElevenLabs audio.** The music, sound effects and voice line in `next/promo/audio/` (`music-bed*.mp3`, `music-bed-v3-ext.wav`, `sfx-*.mp3`, `vo-ask.mp3`) were generated with ElevenLabs and are included so the mix can be studied and reproduced. They are not offered under CC BY 4.0 as separate files; ElevenLabs' terms for generated audio apply to them. The finished film that contains them is licensed as stated above.
- **AI-generated material.** The background clips were generated with Higgsfield (Seedance 2.5). Whether and how copyright applies to generated material differs from country to country. As far as the maker holds rights in it, they are licensed as stated above.
- **Names and trademarks.** Even Realities, Even G2, Even Hub, Spotify and other product names belong to their owners. Nothing here gives you a right to use them, and this work is not affiliated with or endorsed by Even Realities.
- **The apps.** The code of the Bottoms Up and Next apps is not in this repository and is not licensed by it.
- **No warranty.** Everything is provided as is.
