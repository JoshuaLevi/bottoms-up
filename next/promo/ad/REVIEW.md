# REVIEW: Next 9:16 ad (render 1)

Output: `../next-ad-9x16.mp4`, 1080 x 1920, 30 fps, H.264 High yuv420p, 27.9 s, 13.8 MB, silent.
Source of truth: `build.py` writes `index.html` and `compositions/s1..s7.html`; edit the SCENES table, then run it.

## What is real
- HUD: real captures from the official simulator (frozen copy of next/dist 0.2.1, `?seed=demo&sleep=off`).
  Set screen with "last 70 kg x 8 reps  try 72.5 kg", tap and rest, swipe correction, and the V60 bloom timer
  were recorded in real time (`capture/out-ad`, `capture/out-v60`). The end of the rest and set 2 come from the
  first recording at timeScale=10 and are labelled "sped up".
- The HUD is composited with screen blending (additive light, the way a waveguide adds light), at 94% opacity,
  with a bloom baked in ffmpeg and a dark band behind it for contrast.
- Backgrounds: AI-generated clips supplied by the team lead (`../scenes`, Higgsfield Seedance), not made here.

## Checked
- `hyperframes check`: no errors. Kept: film_silent (no sound asked for), TikTok right-edge safe-zone warnings on
  three centred or long lines (Instagram Reels and YouTube Shorts pass).
- Contact sheet of 12 frames from the render: `../review/ad-contact-sheet.png`. No clipped text, no faces covered.

## Weakest spots
- 13.6 s: the rest-pov shot looks up into bright ceiling lights; one HUD line is partly washed out.
- s5 reuses the bench clip (from 1.5 s) for set 2.

## Polish pass (render 2)
- Set 2 now comes from a session with history (`capture/out-hist`, timeScale=10, the rest labelled "sped up"), so it shows
  "last 70 kg x 8 reps  try 72.5 kg" like set 1. No more "first time" after "It remembers last time."
- Rest scene: dark band behind the HUD raised to the kitchen strength (0.72).
- Captions 78 px in a 660 px block, end-card tagline 58 px: no safe-zone warnings left.
- Alternative end card (`ENDCARD=alt python3 build.py`): "Built for Even G2." only -> `../next-ad-9x16-alt-endcard.mp4`.
- Previous render kept as `../next-ad-9x16-v1.mp4`.
