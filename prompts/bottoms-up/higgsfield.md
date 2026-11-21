# Bottoms Up: the Higgsfield prompts

Every video generation call behind the seven background clips of the Bottoms Up film, taken from the session log of the agent that directed the film. Cleaned for publication: media ids, job ids and account details are removed; nothing else in the prompts is changed.

## Settings

| Setting | Value |
| --- | --- |
| Service | Higgsfield, through its MCP tools (the agent called them itself) |
| Model | Seedance 2.5 (`seedance_2_5`), text to video |
| Clip | 5 seconds, 720p, 9:16, audio off |
| Cost | 35 credits per clip; 7 clips = 245 credits |
| Budget | a hard limit of 350 credits for the whole film, set by the owner before the start |

The agent asked for a cost estimate first (same settings, a dummy prompt), then sent all seven prompts as one batch with this context line:

> Background scenes for a vertical promo film of a smart-glasses drinking-night joke app; lens UI is composited later.

Two of the seven (scenes 2 and 7) were refused by a rate limit and sent again three minutes later with the same prompts. That is a resubmission, not a retake: no clip of this film was regenerated, and all seven were used.

What the prompts have in common, and why:

- **First person, from behind, or hands only.** No recognisable faces, so nothing uncanny and nobody who could be mistaken for a real person.
- **A calm, dark upper half of the frame.** That is where the lens display is composited later. Green light needs a dark background.
- **Plain, unbranded everything.** No logos, labels, signs or readable text; generated text is nearly always garbled.
- **One clear action per clip**, described in the order it happens.

A later attempt at a third-person shot for the chug beat was rejected by the owner and is not part of the film or this repository.

## The prompts

### Scene 1: `01-bar-arrive-pov.mp4`

Beat: the hook (INSERT COIN, PLAYER 1 READY).

> Photorealistic first-person point of view, eye level, walking slowly up to a cozy wooden bar counter at night and stopping, both own hands coming to rest on the polished bar top. Behind the counter: plain unlabelled brass beer taps and rows of plain clear glasses, softly out of focus. Warm amber light, shallow depth of field, gentle handheld motion. The upper half of the frame is a calm, dark wooden ceiling and back bar with a few small warm lights. A few friends far in the background are soft dark out-of-focus shapes. No faces visible, no logos, no labels, no signs, no text or readable writing anywhere.

### Scene 2: `02-beer-set-pov.mp4`

Beat: logging a drink (+1 BEER). Resubmitted once after the rate limit, same prompt.

> Photorealistic first-person point of view seated at a dark wooden bar at night, looking down at the counter. A bartender's hands and forearms only (rolled sleeves, no face) set a plain clear pint glass of golden beer with a thick white foam head down right in front of the camera, then withdraw out of frame. Bubbles rise, the foam settles. Warm amber light, shallow depth of field. The upper half of the frame is a calm, dark, out-of-focus back bar with a few small warm bokeh lights. Plain unbranded glass, no logos, no labels, no coasters with print, no signs, no text anywhere, no faces.

### Scene 3: `03-water-slide.mp4`

Beat: the water break (1UP).

> Photorealistic low first-person view along a polished dark wooden bar counter at night. A plain clear tall glass of ice water slides smoothly along the bar from the right and stops right in front of the camera; a hand withdraws out of frame. Ice cubes catch the warm light, condensation droplets on the glass, the water gently ripples. Hero product shot, crisp detail on the water glass, slow and satisfying. The upper half of the frame is dark and calm, an out-of-focus bar with a few small warm and cool bokeh lights. Plain unbranded glass, no logos, no labels, no signs, no text anywhere, no faces.

### Scene 4: `04-chug-pov.mp4`

Beat: chug mode: the tilt and the clock.

> Photorealistic first-person point of view at a wooden table in a warm bar at night. The person's own hand lifts a plain clear pint glass of beer up toward the camera, then the whole view tilts smoothly back and up to the dark wooden ceiling with a few warm pendant lights while drinking, holds on the ceiling for a moment, then tilts back down to level and the hand sets the empty glass down on the table with a little foam left inside. Friends across the table are only soft dark out-of-focus shapes. Smooth continuous camera tilt, natural motion. Plain unbranded glass, no logos, no labels, no signs, no text anywhere, no faces.

### Scene 5: `05-table-cheers-pov.mp4`

Beat: the high-score table.

> Photorealistic first-person point of view seated at a wooden table in a cozy bar at night. Several hands reach into the middle of the table holding plain clear glasses, two beers and one tall glass of water, and clink them together in a cheers, then set them down on the table. The friends themselves are heavily out of focus dark silhouettes against warm bokeh lights, no facial features visible. The upper half of the frame is calm and dark with a few small warm lights. Warm amber light, shallow depth of field. Plain unbranded glassware, no logos, no labels, no signs, no text anywhere, no faces.

### Scene 6: `06-round-tray.mp4`

Beat: whose round it is.

> Photorealistic view from behind and slightly above one shoulder of a person standing at a wooden bar at night, only the back of the shoulder and their hands visible. A bartender's hands only (no face) place a round tray on the counter with four plain clear glasses: two beers, one tall glass of water and one glass of red wine; the person's hands slide the tray toward themselves. Warm amber light, shallow depth of field. The upper half of the frame is a calm, dark, out-of-focus back bar with plain unlabelled taps and a few small warm lights. Plain unbranded glassware, no logos, no labels, no signs, no text anywhere, no faces.

### Scene 7: `07-walk-home-pov.mp4`

Beat: GAME OVER: go home. Resubmitted once after the rate limit, same prompt.

> Photorealistic first-person point of view walking calmly out through the open wooden door of a warm bar at night into a quiet pedestrian-only cobblestone lane with warm string lights hanging overhead against a dark night sky. Slow steady walking, peaceful end of the evening, a light jacket sleeve at the edge of the frame. The upper half of the frame is dark night sky with small warm string lights. Empty lane: no cars, no vehicles, no bicycles, no people facing the camera. No logos, no signs, no shop names, no text or readable writing anywhere, no faces.
