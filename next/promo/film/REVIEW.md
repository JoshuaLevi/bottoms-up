# REVIEW: Next promo (render 1)

Output: `../next-promo.mp4`, 1920 x 1080, 30 fps, H.264 yuv420p, 44.0 s, 3.8 MB, silent.

## Creative calls
- Storyline A "The phone stays in the locker" (see STORYLINES.md); B (one slot that rebuilds) and C (ten packs at once, then one) not built.
- Two worlds: the real lens (simulator capture, green on black with a bloom baked in ffmpeg) and a flat green ground for the argument. Transitions: the rest bar floods into the green world, the plug-in slot closes apps CRT-style, zoom through the slot into the lens, hard cuts inside the lens, the caption bar floods into the claim.
- The end-card mark is the app's own 24 x 24 icon (`next/assets/icon.png`), rebuilt as SVG pixels, stamped column by column.

## Measured and looked at
- `hyperframes check`: no errors. Kept warnings: `film_silent` (brief allows silence; no license-clean music in this run), `nested_media_start_basis_ambiguous` (local times are intended), `timeline_track_too_dense` (5-7 clips a scene).
- Fixed after the first check: "Body stats" in the slot and the closing status line were on screen too briefly.
- Fixed after the first snapshot: flex gap spread the slot letters apart; the slot was widened to 1600 px.
- Contact sheet of 12 frames from the render (`../review/contact-sheet.png`) and a motion strip around the slot and the zoom (`../review/motion-strip.png`): no clipped text, no broken layout.
- Not checked: phone width (the film is for a room screen; lens text is about 30 px tall at 1080).

## Weakest shot
- The lens UI is left-aligned, so the right ~35% of lens frames is empty. A punch-in per shot would fill it, but it would crop the body-stats column.

## Honesty notes
- All lens footage is the official simulator running a frozen copy of `next/dist` (0.2.1 build) with `?timeScale=10&sleep=off&seed=demo`. The rest countdown is additionally sped up 4x in the edit and labelled "4x speed". Body chart is `?seed=demo` data, labelled "demo data".
- Plug-in names in the slot (Timer, Workout log, Music, Body stats) are generic functions, not real G2 apps.
