# Bottoms Up: the sound

How the sound of the Bottoms Up film was made. There is no generation service and no sample behind it: the music and every effect are synthesised by one Python script, `bottoms-up/promo/audio/make_audio.py`. This file holds the instruction the agent got and a summary of what it wrote. Nothing private was in this part, so nothing had to be replaced.

## The instruction

From the brief for film stage 1 (`SCENES_PROMPT` in [workflow-script.js](workflow-script.js)):

> SOUND (no paid services: synthesise it in code)
> - A chiptune music bed that fits the cut (square and triangle waves, noise drums; about 30 s, with a clear hit where NEW HIGH SCORE lands) and sound effects: coin insert, +1 blip, the 1UP jingle for water, a rising tick while the chug timer runs, the high-score fanfare, a soft game-over. Python with numpy or plain Node is fine. WAV, 44.1 kHz. Write the generator script next to the files and a short audio.json describing each file and where it sits on the timeline. Check levels (no clipping) with a command.

There is no `audio.json` in the end; the cue list lives in the script (`CUES`) and in the film's `build.py` (`AUDIO`).

## What the script does

- **Instruments:** square waves with a variable duty cycle, triangle waves, and noise bursts shaped into a kick, a snare, a hat and a crash. Every note gets a short attack and release so nothing clicks.
- **The bed:** 120 beats per minute, so one bar is exactly 2 seconds. Bar 0 starts at 1.5 s of film time, which puts the downbeat of bar 7 at 15.5 s: the frame where NEW HIGH SCORE appears. The picture was cut to the same grid, so the hit lands without any manual syncing.
- **One gain for everything:** the script sums the bed and all effects at their film times into `mix-reference.wav`, measures its loudness with ffmpeg (`ebur128`), and scales every file by the same factor: the target is -15 LUFS, capped so the sample peak of the sum stays under -1.5 dB. The film then plays every file at volume 1.
- **Measured on the finished film:** -14.3 LUFS integrated, peak -1.6 dB, no clipping.

## The cues

| File | Starts at | What | Made of |
| --- | --- | --- | --- |
| `music-bed.wav` | 0.0 s | the chiptune bed | bass, arpeggio, lead with echo, noise drums |
| `sfx-coin.wav` | 0.93 s | INSERT COIN turns into PLAYER 1 READY | two square notes, 0.6 s |
| `sfx-plus1.wav` | 3.63 s | +1 BEER pops | a quick rising square chirp, 0.14 s |
| `sfx-1up.wav` | 7.03 s | the 1UP card for water | six fast rising square notes, 0.75 s |
| `sfx-chug-tick.wav` | 10.8 s | the chug timer runs | ticks that speed up and climb in pitch, 4.6 s |
| `sfx-highscore.wav` | 15.53 s | NEW HIGH SCORE | an arpeggio into a held chord with vibrato, 1.9 s |
| `sfx-round.wav` | 21.83 s | round bought | a two-note select blip, 0.3 s |
| `sfx-gameover.wav` | 23.53 s | GAME OVER | a falling triangle line, 1.7 s |

Every effect starts one frame after its picture, so the ear does not get there first.

## Run it

```sh
cd bottoms-up/promo/audio
python3 make_audio.py    # needs numpy and ffmpeg; writes the WAVs and prints the levels
```
