#!/usr/bin/env python3
"""Synthesise the Bottoms Up promo sound: a chiptune bed and the arcade sound effects.

Everything is generated in code (square and triangle waves, noise drums), no samples, no services.
The bed follows the film's beats (the SCENES table in ../film/build.py): 120 BPM, bar 0 starts at 1.5 s,
so the NEW HIGH SCORE hit lands on the downbeat of bar 7 at 15.5 s.

Usage: python3 make_audio.py          (writes the WAVs next to this file and prints levels)
Output: 44.1 kHz, 16-bit, stereo WAV. mix-reference.wav is the sum of every cue at its film time,
the same sum the HyperFrames film plays, so its peak is the film's peak.
"""
import json
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 44100
BPM = 120.0
BEAT = 60.0 / BPM          # 0.5 s
BAR = 4 * BEAT             # 2.0 s
MUSIC_START = 1.5          # film time of bar 0
LENGTH = 29.0              # film length in seconds
HIT = MUSIC_START + 7 * BAR  # 15.5 s: NEW HIGH SCORE


def midi_hz(note: float) -> float:
    return 440.0 * 2.0 ** ((note - 69) / 12.0)


def t_axis(seconds: float) -> np.ndarray:
    return np.arange(int(round(seconds * SR))) / SR


def square(freq, seconds, duty=0.5):
    phase = (t_axis(seconds) * freq) % 1.0
    return np.where(phase < duty, 1.0, -1.0)


def triangle(freq, seconds):
    phase = (t_axis(seconds) * freq) % 1.0
    return 4.0 * np.abs(phase - 0.5) - 1.0


def envelope(n, attack=0.004, release=0.03, decay=None):
    """Linear attack, optional exponential decay, linear release, so notes never click."""
    env = np.ones(n)
    a = max(1, min(int(attack * SR), n // 2))
    r = max(1, min(int(release * SR), n // 2))
    env[:a] *= np.linspace(0.0, 1.0, a)
    if decay:
        env *= np.exp(-np.arange(n) / (decay * SR))
    env[-r:] *= np.linspace(1.0, 0.0, r)
    return env


def note(kind, midi, seconds, duty=0.5, decay=None, vibrato=0.0):
    freq = midi_hz(midi)
    if vibrato:
        t = t_axis(seconds)
        inst = freq * (1.0 + vibrato * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / 0.25, 0, 1))
        phase = np.cumsum(inst) / SR % 1.0
        wave_ = np.where(phase < duty, 1.0, -1.0) if kind == "square" else 4.0 * np.abs(phase - 0.5) - 1.0
    else:
        wave_ = square(freq, seconds, duty) if kind == "square" else triangle(freq, seconds)
    return wave_ * envelope(len(wave_), decay=decay)


_rng = np.random.default_rng(7)  # seeded, so every run writes the same files
NOISE = _rng.uniform(-1.0, 1.0, SR * 3)


def kick(seconds=0.22):
    t = t_axis(seconds)
    freq = 45.0 + 130.0 * np.exp(-t / 0.035)
    phase = np.cumsum(freq) / SR
    body = np.sin(2 * np.pi * phase) * np.exp(-t / 0.09)
    click = NOISE[: len(t)] * np.exp(-t / 0.004) * 0.3
    return (body + click) * envelope(len(t), attack=0.001, release=0.01)


def snare(seconds=0.18, decay=0.06):
    t = t_axis(seconds)
    noise = NOISE[1000: 1000 + len(t)]
    noise = noise - 0.6 * np.concatenate([[0.0], noise[:-1]])  # tilt up, less mud
    tone = np.sin(2 * np.pi * 190.0 * t) * np.exp(-t / 0.03) * 0.5
    return (noise * np.exp(-t / decay) + tone) * envelope(len(t), attack=0.001, release=0.01)


def hat(seconds=0.05):
    t = t_axis(seconds)
    noise = NOISE[5000: 5000 + len(t)]
    noise = np.diff(np.concatenate([[0.0], noise]))  # high-passed
    return noise * np.exp(-t / 0.012) * envelope(len(t), attack=0.001, release=0.005)


def crash(seconds=1.6):
    t = t_axis(seconds)
    noise = NOISE[: len(t)]
    noise = np.diff(np.concatenate([[0.0], noise]))
    return noise * np.exp(-t / 0.45) * envelope(len(t), attack=0.001, release=0.2)


class Track:
    def __init__(self, seconds):
        self.buf = np.zeros(int(round(seconds * SR)) + SR)

    def add(self, at, sound, gain=1.0):
        start = int(round(at * SR))
        end = min(len(self.buf), start + len(sound))
        if end > start:
            self.buf[start:end] += sound[: end - start] * gain

    def out(self, seconds):
        return self.buf[: int(round(seconds * SR))]


def bar_time(bar, beat=0.0):
    return MUSIC_START + bar * BAR + beat * BEAT


# Chord tones (MIDI) per chord name.
CHORDS = {"C": (60, 64, 67), "Am": (57, 60, 64), "F": (53, 57, 60), "G": (55, 59, 62)}
# Lead motif per chord: (beat, length in beats, midi).
MOTIF = {
    "C": [(0, 0.5, 76), (1, 0.5, 79), (2, 0.75, 84), (3, 0.5, 79), (3.5, 0.5, 76)],
    "Am": [(0, 0.5, 76), (1, 0.5, 81), (2, 0.75, 84), (3, 0.5, 81), (3.5, 0.5, 76)],
    "F": [(0, 0.5, 77), (1, 0.5, 81), (2, 0.75, 84), (3, 0.5, 81), (3.5, 0.5, 77)],
    "G": [(0, 0.5, 74), (1, 0.5, 79), (2, 0.5, 83), (2.5, 0.5, 86), (3, 1.0, 83)],
}
# The busier answer used after the high score.
MOTIF_B = {
    "C": [(0, 0.25, 84), (0.5, 0.25, 79), (1, 0.5, 76), (1.5, 0.5, 79), (2, 0.5, 84), (2.5, 0.5, 88), (3, 1.0, 86)],
    "Am": [(0, 0.5, 84), (0.5, 0.5, 81), (1, 0.5, 76), (2, 0.5, 81), (2.5, 0.5, 84), (3, 1.0, 88)],
    "F": [(0, 0.5, 89), (0.5, 0.5, 88), (1, 0.5, 84), (2, 0.5, 81), (2.5, 0.5, 84), (3, 1.0, 86)],
    "G": [(0, 0.5, 86), (0.5, 0.5, 83), (1, 0.5, 79), (1.5, 0.5, 83), (2, 0.5, 86), (2.5, 0.5, 91), (3, 1.0, 91)],
}


def arp(track, bar, chord, octave_shift=0, gain=0.10, step=0.25, duty=0.125):
    tones = CHORDS[chord]
    pattern = [tones[0], tones[1], tones[2], tones[1] + 12 if False else tones[0] + 12]
    for i in range(int(4 / step)):
        midi = pattern[i % 4] + 12 + octave_shift
        track.add(bar_time(bar, i * step), note("square", midi, step * BEAT * 0.9, duty=duty, decay=0.08), gain)


def bass_bar(track, bar, chord, pattern="groove", gain=0.32):
    root = CHORDS[chord][0] - 24
    if pattern == "pedal":
        for i in range(8):
            track.add(bar_time(bar, i * 0.5), note("triangle", root, BEAT * 0.45), gain)
    else:
        for beat, length, offset in [(0, 0.9, 0), (1, 0.4, 12), (1.5, 0.4, 0), (2, 0.9, 7), (3, 0.4, 12), (3.5, 0.4, 7)]:
            track.add(bar_time(bar, beat), note("triangle", root + offset, length * BEAT), gain)


def lead_bar(track, bar, chord, motif, gain=0.13, duty=0.25, echo=True):
    for beat, length, midi in motif[chord]:
        sound = note("square", midi, length * BEAT * 0.95, duty=duty, vibrato=0.004 if length >= 1 else 0.0)
        track.add(bar_time(bar, beat), sound, gain)
        if echo:  # a dotted-eighth echo, the cheap way old cabinets got space
            track.add(bar_time(bar, beat + 0.75), sound, gain * 0.28)


def drums_bar(track, bar, style="groove", gain=1.0):
    if style == "groove":
        for beat in (0, 2, 2.5):
            track.add(bar_time(bar, beat), kick(), 0.55 * gain)
        for beat in (1, 3):
            track.add(bar_time(bar, beat), snare(), 0.30 * gain)
        for i in range(8):
            track.add(bar_time(bar, i * 0.5), hat(), (0.10 if i % 2 else 0.14) * gain)
    elif style == "pulse":
        for beat in range(4):
            track.add(bar_time(bar, beat), kick(), 0.45 * gain)
        for i in range(16):
            track.add(bar_time(bar, i * 0.25), hat(0.03), 0.07 * gain)
    elif style == "roll":
        for beat in range(4):
            track.add(bar_time(bar, beat), kick(), 0.45 * gain)
        for i in range(16):
            track.add(bar_time(bar, i * 0.25), snare(0.1, 0.03), (0.06 + 0.16 * i / 15) * gain)
    elif style == "fill":
        for i in range(4):
            track.add(bar_time(bar, 2 + i * 0.5), snare(0.12, 0.04), (0.12 + 0.05 * i) * gain)


def music_bed():
    track = Track(LENGTH)
    # Bar 0 (1.5-3.5): PLAYER 1 READY. Arp and bass only, a snare pickup into the groove.
    arp(track, 0, "C", gain=0.08)
    bass_bar(track, 0, "C", gain=0.24)
    drums_bar(track, 0, "fill")
    # Bars 1-3 (3.5-9.5): log a drink, water 1UP.
    for bar, chord in zip((1, 2, 3), ("C", "F", "G")):
        arp(track, bar, chord, gain=0.06)
        bass_bar(track, bar, chord)
        drums_bar(track, bar, "groove")
        lead_bar(track, bar, chord, MOTIF, gain=0.11)
    # Bars 4-6 (9.5-15.5): chug. A G pedal and a climbing arp; the snare rolls into the hit.
    for i, bar in enumerate((4, 5, 6)):
        arp(track, bar, "G", octave_shift=6 * i, gain=0.07 + 0.015 * i, step=0.25 if i < 2 else 0.125)
        bass_bar(track, bar, "G", pattern="pedal", gain=0.30)
        drums_bar(track, bar, "pulse" if i < 2 else "roll")
    # Bar 7 downbeat (15.5): NEW HIGH SCORE. Crash and a full C chord stab.
    track.add(HIT, crash(), 0.30)
    track.add(HIT, kick(0.4), 0.7)
    for midi in (60, 64, 67, 72, 76):
        track.add(HIT, note("square", midi, 1.2, duty=0.5, decay=0.5), 0.05)
    # Bars 7-10 (15.5-23.5): high score, leaderboard, rounds. The full groove with the answer melody.
    for bar, chord in zip((7, 8, 9, 10), ("C", "Am", "F", "G")):
        arp(track, bar, chord, gain=0.05)
        bass_bar(track, bar, chord)
        drums_bar(track, bar, "groove")
        lead_bar(track, bar, chord, MOTIF_B, gain=0.10, duty=0.5)
    # Bar 11 (23.5-25.5): GAME OVER. Drums out, a slow falling line.
    for beat, length, midi in [(0, 1, 79), (1, 1, 76), (2, 1, 72), (3, 1, 67)]:
        track.add(bar_time(11, beat), note("triangle", midi, length * BEAT * 0.95, vibrato=0.006), 0.30)
    track.add(bar_time(11, 0), note("triangle", 41, BAR), 0.26)
    # Bars 12-13 (25.5-29.0): end card. A held C chord with a slow arp, fading out by 29.0 s.
    for midi in (48, 55, 64, 67):
        track.add(bar_time(12, 0), note("triangle", midi, 3.4, decay=2.0), 0.12)
    for i in range(12):
        track.add(bar_time(12, i * 0.5), note("square", (72, 76, 79, 84)[i % 4], BEAT * 0.8, duty=0.125, decay=0.12), 0.05 * (1 - i / 14))
    bed = limit(track.out(LENGTH) * 0.9, ceiling=0.5)
    fade = int(0.6 * SR)
    bed[-fade:] *= np.linspace(1.0, 0.0, fade)
    return bed


def limit(signal, ceiling=0.5, block=64, release=0.08):
    """Look-ahead peak limiter: per 64-sample block the gain that keeps the block under the ceiling,
    held one block early (look-ahead), with an exponential release, then interpolated per sample."""
    n_blocks = int(np.ceil(len(signal) / block))
    padded = np.zeros(n_blocks * block)
    padded[: len(signal)] = signal
    peaks = np.abs(padded).reshape(n_blocks, block).max(axis=1)
    need = np.minimum(1.0, ceiling / np.maximum(peaks, 1e-9))
    need = np.minimum(need, np.concatenate([need[1:], [1.0]]))  # look one block ahead
    coeff = np.exp(-block / (release * SR))
    gain = np.empty(n_blocks)
    level = 1.0
    for i, target in enumerate(need):
        level = target if target < level else target + (level - target) * coeff
        gain[i] = level
    per_sample = np.interp(np.arange(n_blocks * block), np.arange(n_blocks) * block, gain)
    return (padded * per_sample)[: len(signal)]


def sfx_coin():
    track = Track(0.6)
    track.add(0.0, note("square", 83, 0.07, duty=0.5), 0.5)            # B5
    track.add(0.07, note("square", 88, 0.5, duty=0.5, decay=0.15), 0.5)  # E6
    return track.out(0.6)


def sfx_plus1():
    t = t_axis(0.14)
    freq = 660.0 + 1100.0 * (t / 0.14)
    phase = np.cumsum(freq) / SR % 1.0
    return np.where(phase < 0.25, 1.0, -1.0) * envelope(len(t), release=0.03) * 0.45


def sfx_1up():
    track = Track(0.75)
    for i, midi in enumerate((76, 79, 88, 84, 86, 91)):  # E5 G5 E6 C6 D6 G6
        track.add(i * 0.08, note("square", midi, 0.075 if i < 5 else 0.3, duty=0.5, decay=None if i < 5 else 0.12), 0.42)
    return track.out(0.75)


def sfx_chug_tick(seconds=4.6):
    """Ticks that speed up and climb while the chug timer runs."""
    track = Track(seconds)
    at, i = 0.0, 0
    while at < seconds - 0.05:
        progress = at / seconds
        midi = 79 + 17 * progress
        track.add(at, note("square", midi, 0.025, duty=0.5), 0.22 + 0.12 * progress)
        at += 0.26 - 0.19 * progress
        i += 1
    return track.out(seconds)


def sfx_highscore():
    track = Track(1.9)
    for i, midi in enumerate((72, 76, 79, 84)):
        track.add(i * 0.07, note("square", midi, 0.07, duty=0.25), 0.34)
    for midi, gain in ((84, 0.26), (88, 0.18), (91, 0.16)):
        track.add(0.30, note("square", midi, 1.5, duty=0.25 if midi == 84 else 0.5, decay=0.9, vibrato=0.007), gain)
    return track.out(1.9)


def sfx_round():
    track = Track(0.3)
    track.add(0.0, note("square", 84, 0.06, duty=0.25), 0.36)
    track.add(0.06, note("square", 91, 0.2, duty=0.25, decay=0.07), 0.36)
    return track.out(0.3)


def sfx_gameover():
    track = Track(1.7)
    for i, midi in enumerate((72, 67, 64, 60)):
        track.add(i * 0.32, note("triangle", midi, 0.3 if i < 3 else 1.0, decay=None if i < 3 else 0.5, vibrato=0.01), 0.55)
    return track.out(1.7)


# (file, film time of its start, why). Peaks land one frame after the picture.
CUES = [
    ("sfx-coin.wav", 0.93, "b1 hook: the coin drops, INSERT COIN turns into PLAYER 1 READY at 1.0 s"),
    ("sfx-plus1.wav", 3.63, "b2 drink: +1 BEER pops (3.6 s)"),
    ("sfx-1up.wav", 7.03, "b3 water: the 1UP card lands (7.0 s)"),
    ("sfx-chug-tick.wav", 10.8, "b4 chug: the timer runs from the head tilt (about 10.8 s) to the stop (about 15.4 s)"),
    ("sfx-highscore.wav", HIT + 0.03, "b5 high score: NEW HIGH SCORE on the downbeat (15.5 s)"),
    ("sfx-round.wav", 21.83, "b7 rounds: tap, round bought, NEXT ROUND moves on (21.8 s)"),
    ("sfx-gameover.wav", 23.53, "b8 game over: GAME OVER card (23.5 s)"),
]

SFX = {
    "sfx-coin.wav": (sfx_coin, "Coin insert: B5 then E6 square, 0.6 s"),
    "sfx-plus1.wav": (sfx_plus1, "+1 blip: quick rising square chirp, 0.14 s"),
    "sfx-1up.wav": (sfx_1up, "1UP jingle for water: six fast rising square notes, 0.75 s"),
    "sfx-chug-tick.wav": (sfx_chug_tick, "Chug timer: ticks that speed up and climb in pitch, 4.6 s"),
    "sfx-highscore.wav": (sfx_highscore, "High-score fanfare: C arpeggio into a held chord with vibrato, 1.9 s"),
    "sfx-round.wav": (sfx_round, "Round bought: two-note select blip, 0.3 s"),
    "sfx-gameover.wav": (sfx_gameover, "Soft game over: falling triangle line C-G-E-C, 1.7 s"),
}

TARGET_LUFS = -15.0     # social loudness for the whole film
PEAK_CEILING_DB = -1.5  # sample peak of the film's sum; the true peak is measured after writing


def write_wav(path: Path, mono: np.ndarray, gain: float) -> None:
    data = np.clip(mono * gain, -1.0, 1.0)
    pcm = (data * 32767.0).astype("<i2")
    stereo = np.repeat(pcm[:, None], 2, axis=1)
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(SR)
        handle.writeframes(stereo.tobytes())


def db(value: float) -> float:
    return 20.0 * np.log10(max(value, 1e-9))


def loudness(path: Path) -> dict:
    out = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                         check=True, capture_output=True, text=True).stderr
    summary = out[out.rfind("Summary:"):]
    pick = lambda key: float(re.search(rf"{key}:\s+(-?[\d.]+)", summary).group(1))
    return {"integrated_lufs": pick("I"), "true_peak_dbtp": pick("Peak")}


def main() -> None:
    bed = music_bed()
    sounds = {name: make() for name, (make, _desc) in SFX.items()}
    mix = Track(LENGTH)
    mix.add(0.0, bed)
    for name, start, _why in CUES:
        mix.add(start, sounds[name])
    reference = mix.out(LENGTH)
    # One gain for every file: loud enough for a phone, capped so the film's sum never clips.
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp) / "probe.wav"
        write_wav(probe, reference / max(1.0, np.max(np.abs(reference))), 1.0)
        measured = loudness(probe)["integrated_lufs"] - db(max(1.0, np.max(np.abs(reference))))
    gain_lufs = 10 ** ((TARGET_LUFS - measured) / 20)
    gain_peak = 10 ** (PEAK_CEILING_DB / 20) / np.max(np.abs(reference))
    gain = min(gain_lufs, gain_peak)
    write_wav(HERE / "music-bed.wav", bed, gain)
    for name, sound in sounds.items():
        write_wav(HERE / name, sound, gain)
    write_wav(HERE / "mix-reference.wav", reference, gain)
    peaks = {name: round(db(np.max(np.abs(s)) * gain), 2) for name, s in [("music-bed.wav", bed), *sounds.items(), ("mix-reference.wav", reference)]}
    print(json.dumps({"master_gain_db": round(db(gain), 2), "limited_by": "peak" if gain_peak < gain_lufs else "loudness",
                      "sample_peak_dbfs": peaks, "mix_reference": loudness(HERE / "mix-reference.wav"),
                      "music_bed": loudness(HERE / "music-bed.wav")}, indent=1))


if __name__ == "__main__":
    main()
