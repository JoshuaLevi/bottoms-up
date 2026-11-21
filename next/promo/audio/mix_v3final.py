#!/usr/bin/env python3
"""Mix the v3 final: the bed with two bars added for the music beat, the voice line and the sound effects; mux onto the silent v3.

Usage: python3 mix_v3final.py   (run from this folder)
Writes mix-v3-premaster.wav, mix-v3-master.wav and ../next-sport-9x16-v3-audio.mp4. Ask timings come from ../sport-v3/ask_timing.json.
"""
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEO_IN = HERE.parent / "next-sport-9x16-v3.mp4"
VIDEO_OUT = HERE.parent / "next-sport-9x16-v3-audio.mp4"
LENGTH = 34.7
ASK_START = 15.4
MUSIC_START = 8.4
_music_path = HERE.parent / "sport-v3" / "music_timing.json"
MUS = json.loads(_music_path.read_text())["audio"] if _music_path.exists() else {"menu": 1.0, "select": 2.2, "track": 2.5}
M = lambda key: round(MUSIC_START + MUS[key], 3)
_timing_path = HERE.parent / "sport-v3" / "ask_timing.json"
ASK = json.loads(_timing_path.read_text())["audio"] if _timing_path.exists() else {"press": 0.8, "select": 1.8, "listen": 2.55, "voice": 2.5, "answer": 3.75, "fold": 5.34}
A = lambda key: round(ASK_START + ASK[key], 3)

MUSIC_GAIN_DB = -0.7  # v3 bed measured -15.3 LUFS; brings it to about -16 LUFS (music-bed-v3-ext.wav: bars 4-8 s repeated at 8 s)

# (file, start in s, gain in dB, fade in s, fade out s, why). Starts put each peak one frame after its picture.
CUES = [
    ("sfx-tick.mp3", 6.17, 6.0, 0.0, 0.0, "tap: set done, check mark on the lens (6.16 s)"),
    ("sfx-tick.mp3", M("menu") + 0.03, 4.0, 0.0, 0.0, "music beat: tap then hold opens the menu"),
    ("sfx-tick.mp3", M("select") + 0.03, 4.0, 0.0, 0.0, "music beat: Next track chosen"),
    ("sfx-collapse.mp3", M("track") - 0.09, -18.0, 0.0, 0.2, "music beat: the now-playing line changes"),
    ("sfx-collapse.mp3", 12.41, -13.0, 0.0, 0.2, "rest view collapses to the corner number at the cut (12.5 s)"),
    ("sfx-wind.mp3", 15.25, 22.0, 0.6, 0.8, "breeze under the Ask beat (fairway)"),
    ("sfx-wind.mp3", 20.0, 22.0, 0.8, 1.0, "breeze under the golf walk"),
    ("sfx-tick.mp3", 21.98, 6.0, 0.0, 0.0, "tap = stroke 2, the approach shot (21.95 s)"),
    ("sfx-tick.mp3", A("press") + 0.03, 4.0, 0.0, 0.0, "tap then hold: the golf menu opens"),
    ("sfx-tick.mp3", A("select") + 0.03, 4.0, 0.0, 0.0, "Ask chosen in the menu"),
    ("vo-ask.mp3", A("voice"), 9.0, 0.0, 0.05, "wearer: How far to the hole?"),
    ("sfx-chime.mp3", A("answer") + 0.03, -16.0, 0.0, 0.3, "answer lands on the lens"),
    ("sfx-collapse.mp3", A("fold") - 0.09, -16.0, 0.0, 0.2, "answer folds back to the corner"),
    ("sfx-padel.mp3", 25.25, 12.0, 0.05, 0.4, "ball hits on the padel court"),
    ("sfx-tick.mp3", 25.48, 6.0, 0.0, 0.0, "tap = point us, 30-15 -> 40-15 (25.44 s)"),
    ("sfx-padel.mp3", 27.6, 10.0, 0.05, 0.4, "ball hits on the padel court"),
    ("sfx-tick.mp3", 28.09, 6.0, 0.0, 0.0, "swipe = point them, 40-30 (28.05 s)"),
    ("sfx-chime.mp3", 30.65, -9.0, 0.0, 0.3, "end card: the Next mark is stamped (30.6 s)"),
]

# The breath when the lens gets out of the way (12.4-15.4 s): crossfade the bed into a low-passed copy.
DRY = "if(lt(t,12.3),1,if(lt(t,12.7),1-(t-12.3)/0.4*0.8,if(lt(t,15.0),0.2,if(lt(t,15.4),0.2+(t-15.0)/0.4*0.8,1))))"
WET = f"(1-({DRY}))*0.6"
# Under the Ask beat the bed sits 6 dB lower, and another 6 dB lower while the wearer speaks.
_v0, _v1 = A("voice") - 0.25, A("voice") + 1.6
DUCK = (f"(1-0.5*clip((t-{ASK_START - 0.3})/0.4,0,1)*clip(({ASK_START + 6.6}-t)/0.4,0,1))*"
        f"(1-0.5*clip((t-{_v0})/0.2,0,1)*clip(({_v1}-t)/0.3,0,1))")

def run(args, capture=False):
    return subprocess.run(args, check=True, capture_output=capture, text=True)


def build_graph():
    inputs = ["-i", str(HERE / "music-bed-v3-ext.wav")]
    parts = [
        f"[0:a]aresample=48000,volume={MUSIC_GAIN_DB}dB,asplit=2[ma][mb]",
        "[mb]lowpass=f=900,lowpass=f=900[ml]",
        f"[ma]volume='{DRY}':eval=frame[mdry]",
        f"[ml]volume='{WET}':eval=frame[mwet]",
        "[mdry][mwet]amix=inputs=2:normalize=0,volume='" + DUCK + "':eval=frame[music]",
    ]
    labels = ["[music]"]
    for index, (file, start, gain, fade_in, fade_out, _why) in enumerate(CUES, start=1):
        inputs += ["-i", str(HERE / file)]
        chain = f"[{index}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain}dB"
        if fade_in:
            chain += f",afade=t=in:d={fade_in}"
        if fade_out:
            duration = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(HERE / file)], capture=True).stdout)
            chain += f",afade=t=out:st={max(0.0, duration - fade_out):.3f}:d={fade_out}"
        delay = int(round(start * 1000))
        chain += f",adelay={delay}|{delay}[s{index}]"
        parts.append(chain)
        labels.append(f"[s{index}]")
    parts.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,atrim=0:{LENGTH},apad=whole_dur={LENGTH}[mix]")
    return inputs, ";".join(parts)


def loudness(path):
    out = run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True).stderr
    summary = out[out.rfind("Summary:"):]
    pick = lambda key: float(re.search(rf"{key}:\s+(-?[\d.]+)", summary).group(1))
    return {"integrated_lufs": pick("I"), "lra_lu": pick("LRA"), "true_peak_dbtp": pick("Peak")}


def main():
    inputs, graph = build_graph()
    premaster = HERE / "mix-v3final-premaster.wav"
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", graph, "-map", "[mix]", "-c:a", "pcm_f32le", "-ar", "48000", str(premaster)])
    first = run(["ffmpeg", "-nostats", "-i", str(premaster), "-af", "loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json", "-f", "null", "-"], capture=True).stderr
    measured = json.loads(first[first.rfind("{"):first.rfind("}") + 1])
    norm = ("loudnorm=I=-14:TP=-2.2:LRA=11:linear=true:"
            f"measured_I={measured['input_i']}:measured_TP={measured['input_tp']}:measured_LRA={measured['input_lra']}:"
            f"measured_thresh={measured['input_thresh']}:offset={measured['target_offset']}")
    master = HERE / "mix-v3final-master.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(premaster), "-af", f"{norm},aresample=48000", "-c:a", "pcm_f32le", str(master)])
    run(["ffmpeg", "-y", "-v", "error", "-i", str(VIDEO_IN), "-i", str(master), "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", str(LENGTH), "-movflags", "+faststart", str(VIDEO_OUT)])
    report = {"premaster": loudness(premaster), "master_wav": loudness(master), "final_mp4": loudness(VIDEO_OUT)}
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
