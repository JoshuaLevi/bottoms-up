# Next: the Higgsfield prompts

Every video generation call behind the background clips of the two Next films with AI footage (the consumer ad `next-ad-9x16.mp4` and the sport film `next-sport-9x16-v3-audio.mp4`), taken from the session log. Here the lead agent generated the scenes itself and handed the files to the film agent. Cleaned for publication: media ids, job ids and account details are removed; nothing else in the prompts is changed.

## Settings

| Setting | Value |
| --- | --- |
| Service | Higgsfield, through its MCP tools |
| Model | Seedance 2.5 (`seedance_2_5`), text to video |
| Clip | 5 seconds, 720p, 9:16, audio off |
| Cost | 35 credits per clip; 10 generated clips (8 used, 2 rejected first takes) = 350 credits |

Before the first batch the lead asked for a cost estimate at 1080p and at 720p and chose 720p: the clips sit behind a sharp lens overlay and big captions, so a slightly soft background is not a problem.

The clips are in `next/promo/ad/assets/scenes/` and `next/promo/sport-v3/assets/scenes/`; `next/promo/scenes/scenes.json` describes what each one shows and where the lens overlay goes. The two rejected takes are not in this repository.

## Batch 1: the consumer ad (five scenes)

Context line sent with the batch:

> Background scenes for a vertical consumer ad of a smart-glasses gym app; the app's real screen UI is composited on top later.

### Scene 1: `01-locker.mp4`

Used as is. Refused twice by a rate limit and resubmitted with the same prompt (a resubmission, not a retake).

> Photorealistic vertical video. Close-up of a hand placing a smartphone on the shelf of a metal gym locker, then slowly closing the locker door. Modern, clean gym locker room, soft morning light, shallow depth of field, gentle handheld camera. Calm, confident mood. No text, no logos, no brand names, no faces.

### Scene 2: `02-walk-in.mp4`

Used as is.

> Photorealistic vertical video. A fit person in their late twenties wearing simple slim black-framed eyeglasses and a plain dark t-shirt walks across a modern gym floor towards a bench press rack, relaxed and focused, no phone in hand. Warm cinematic light, tracking shot from behind at shoulder height, shallow depth of field. No text, no logos, no brand names on clothing or equipment.

### Scene 3: not used

Not used: first take of the bench press, rejected: the barbell came out bent and the framing was awkward. See the retake below.

> Photorealistic first-person point-of-view vertical video. Lying on a flat bench in a modern gym, looking up: both hands grip a loaded barbell above the chest and press it up and down in slow controlled reps. Dark gym ceiling with soft spotlights fills the upper part of the frame. Subtle natural head movement, cinematic warm light. No text, no logos, no brand names on plates or equipment.

### Scene 4: `04-rest-pov.mp4`

Used as is.

> Photorealistic first-person point-of-view vertical video. Sitting on the end of a gym bench between sets, resting and breathing: forearms on knees, looking down at a towel and a water bottle on the rubber gym floor, then slowly looking up at the quiet, softly lit gym ahead. Calm, gentle handheld motion, shallow depth of field. No text, no logos, no brand names.

### Scene 5: not used

Not used: first take of the kitchen scene, rejected: unnatural hands. See the retake below.

> Photorealistic first-person point-of-view vertical video. Morning in a bright home kitchen: hands slowly pour hot water from a gooseneck kettle in a spiral into a pour-over coffee dripper on a glass carafe, steam rising, soft window light, calm cozy mood, shallow depth of field. No text, no logos, no brand names.

## Retakes

Both retakes say more about what must be in the frame and where. The first prompts left that open, and the model filled it in badly.

### Retake of scene 5: `05-kitchen-pov.mp4`

Why: the first take had unnatural hands. The retake names one hand, the objects and the camera position.

> Photorealistic first-person point-of-view vertical video, looking down at a clean light wooden kitchen counter. A white ceramic pour-over coffee dripper sits on a glass carafe. A single right hand holds a matte black gooseneck kettle by its handle and pours a thin steady stream of hot water in a slow circle onto the coffee grounds; steam rises. Only one hand is visible. Soft morning window light, calm cozy mood, shallow depth of field, the upper part of the frame is a softly blurred bright kitchen wall. No text, no logos, no brand names, no digital displays or scales.

### Retake of scene 3: `03-bench-pov.mp4`

Why: the first take had a bent bar and an awkward framing. The retake asks for a "perfectly straight" bar and says which half of the frame holds what.

> Photorealistic first-person point-of-view vertical video from the eyes of a person lying on a flat gym bench, wearing a plain dark t-shirt. A perfectly straight steel Olympic barbell with black weight plates is held by both hands with a firm grip and pressed slowly up and down. The barbell and hands are in the lower half of the frame; the dark gym ceiling with small warm spotlights fills the upper half. Realistic anatomy, subtle natural motion, cinematic low-key light. No text, no logos, no brand names.

## Batch 2: the sport film (golf and padel)

Context line sent with the batch:

> Background scenes for a vertical sports ad of a smart-glasses workout app (golf and padel); the app's real screen UI is composited on top later.

### Scene 11: `11-golf-fairway-pov.mp4`

Used for the Ask beat. The sky is bright, so the film puts a dark band behind the lens.

> Photorealistic first-person point-of-view vertical video of a golfer standing on a lush green fairway on a calm morning, looking down the fairway towards a distant green with a small flag, trees on both sides, soft sunlight and light mist, slow natural head movement. The upper part of the frame is open sky. No people in front, no text, no logos, no brand names.

### Scene 12: `12-golf-walk-pov.mp4`

Used for the golf walk, scaled to 125 percent from the top left: the golf bag in the corner carried a logo-like detail.

> Photorealistic first-person point-of-view vertical video walking across a golf course towards the green, a pull trolley with a golf bag in the lower corner of the frame, the flag on the green getting closer, afternoon light, gentle walking motion. No text, no logos, no brand names, no faces.

### Scene 13: `13-padel-pov.mp4`

Used for the padel beat, scaled to 130 percent from the top: the racket at the bottom carried a few letters.

> Photorealistic first-person point-of-view vertical video of a padel player at the baseline of an indoor padel court with glass walls and blue court surface, holding a padel racket in the lower part of the frame, two opponents across the net getting ready to serve, bright indoor lights, slight natural head movement. The upper part of the frame shows the dark hall ceiling. No text, no logos, no brand names on rackets or walls, faces not in focus.

## What the retakes and crops teach

- Ask for "no text, no logos" and still check every clip frame by frame: two of the ten clips had lettering or a logo-like shape anyway, and both were fixed with a crop instead of a new generation.
- Hands and long straight objects are where this model fails first. Name the number of hands, and say that the bar is straight.
- Say where the empty part of the frame must be. The lens overlay needs it.
