# Next: the sound

How the sound of the Next sport film was made: music, sound effects and one spoken line from ElevenLabs, mixed with ffmpeg. The request bodies are in `next/promo/audio/requests/` and the full record of every generation and every cue is `next/promo/audio/audio.json`. Cleaned for publication: one account detail (a usage counter) was removed from `audio.json`. No key is stored anywhere: the agent used the ElevenLabs command-line tool with its own login and was told never to print, log or write the key.

The instruction the film agent got is in [agent-briefs.md](agent-briefs.md), sections 7 to 11.

## What was generated

| What | Model | How many | File |
| --- | --- | --- | --- |
| Music bed, first version (29 s) | `music_v2_5` | 1 | `music-bed.mp3` |
| Music bed for version 3 (31 s) | `music_v2_5` | 1 | `music-bed-v3.mp3` |
| Sound effects | `eleven_text_to_sound_v2` | 7 | `sfx-*.mp3` |
| The spoken question "How far to the hole?" | `eleven_multilingual_v2`, a premade voice | 1 (20 credits) | `vo-ask.mp3` |

The brief capped it at two music generations and eight sound effects per version, with a dry run first.

## The music: a plan, not a prompt

The music was not asked for with one sentence. The request is a composition plan: a list of sections, each with a length in milliseconds and its own style words, so the music changes where the picture changes. The plan for version 3 (`requests/music-v3.json`):

| Section | Length | Asked for | Kept out |
| --- | --- | --- | --- |
| Intro | 3.0 s | modern minimal electronic, clean soft pulse, warm analog pads, calm anticipation, sparse, premium sports brand ad | vocals, singing, spoken words, heavy drums |
| Build | 5.4 s | kick drum enters, steady upbeat four on the floor pulse, lifting, bright plucked synth arpeggio, driving but clean | vocals, distorted bass |
| Breakdown | 3.0 s | drums drop out, a breath, filtered pads, soft sub pulse only, spacious and calm | vocals, drums, risers |
| Groove | 3.5 s | groove returns gently, airy open outdoor feel, light percussion, warm synth chords | vocals |
| Interlude | 6.3 s | sparse and quiet, half-time feel, soft pads and a light pulse, lots of space in the mid range, calm focus | vocals, busy melody, loud drums |
| Peak | 5.0 s | full energy, punchy clean drums, bouncy bassline, upbeat and confident, bright synth hook | vocals, harsh distortion |
| Outro | 4.5 s | clean resolve, final sustained major chord, drums stop, gentle decay to silence | vocals, abrupt cut |

The breakdown sits where the lens "gets out of the way", and the quiet interlude leaves room for the spoken question.

When the film got four seconds longer (the music beat), the bed was not generated again. It was extended locally: the bars from 4.0 to 8.0 s are played twice, with 12 ms crossfades (`music-bed-v3-ext.wav`).

## The sound effects

Each one is a short text prompt with a length and a "prompt influence" value (`requests/sfx.tsv`):

| File | Length | Prompt |
| --- | --- | --- |
| `sfx-locker.mp3` | 2.0 s | Metal gym locker door swings shut with a soft thud, then a small combination lock clicks, close-up, clean, quiet room, no music |
| `sfx-tick.mp3` | 0.5 s | A very soft short clean digital UI tick, subtle premium confirmation click, minimal, no reverb |
| `sfx-collapse.mp3` | 1.0 s | A gentle soft airy whoosh that shrinks away into silence, subtle interface collapse, quiet and premium |
| `sfx-wind.mp3` | 5.0 s | Soft calm morning breeze over an open golf course, faint distant birds, quiet outdoor ambience |
| `sfx-padel.mp3` | 3.0 s | Indoor padel court, two soft racket hits on a padel ball with a short gap, slight hall echo, natural, no voices |
| `sfx-chime.mp3` | 2.0 s | A single soft clean bright chime, gentle bell tone with a short warm decay, premium logo sting |
| `sfx-lock.mp3` | 0.6 s | A small metal combination padlock dial turning with a soft mechanical click, close-up, quiet, clean |

The two locker sounds belong to an earlier cut that opened on a locker; the cut in this repository does not use them.

## The mix

`next/promo/audio/mix_v3final.py` builds one ffmpeg filter graph:

- every cue is delayed to its film time, one frame after its picture, with its own gain and fades;
- while the lens folds away, the bed crossfades into a low-passed copy of itself (900 Hz) and back;
- during the Ask beat the bed drops 6 dB, and another 6 dB while the question is spoken;
- the sum is normalised in two passes (`loudnorm`) to -14 LUFS with a true-peak limit, then muxed onto the silent render without re-encoding the picture.

The timings of the Ask beat and the music beat are not typed into the mix script. They are read from `sport-v3/ask_timing.json` (the file the captions of that beat are built from) and `sport-v3/music_timing.json`, so sound and picture cannot drift apart.

Measured on the final cut: -14.0 LUFS integrated, loudness range 5.3 LU, true peak -2.0 dBTP.
