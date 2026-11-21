#!/usr/bin/env python3
"""Writes the 16:9 monitor version: the 9:16 cut in a framed panel on the left, a static Next panel on the right.

The left panel shows the upper 1080 x 1200 of the vertical film (lens, captions, footnotes), scaled to 900 x 1000,
the same crop the Bottoms Up projector cut uses. The right panel's lens-style list highlights the sport of the beat
that is playing. Audio is not rendered here (the video is muted in the composition): mux the sound of the 9:16 cut
onto the render with ffmpeg afterwards, see ../README.md.

Usage: python3 build.py   (reads ../next-sport-9x16-v3.mp4, or ../next-sport-9x16-v3-audio.mp4 when only that one exists)
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICON = (HERE / "assets" / "icon-svg.txt").read_text().strip()
QR = (HERE / "assets" / "next-qr.svg").read_text()
QR = QR[QR.index("<svg"):]

VERSIONS = {
    # source film, length, offset of every beat after the opening
    "v3": {"film": "next-sport-9x16-v3.mp4", "length": 34.7, "offset": 0.0},
}
ROWS = ["Gym", "Music", "Golf", "Ask", "Padel"]
# (start, end, row) in v3 time; the opening and the end card highlight nothing.
BEATS_V3 = [
    (3.0, 8.4, "Gym"), (8.4, 12.4, "Music"), (12.4, 15.4, "Gym"),
    (15.4, 21.7, "Ask"), (21.7, 25.2, "Golf"), (25.2, 30.2, "Padel"),
]

ROW_H = 64
LIST_TOP = 352  # y of the first row inside the panel


def panel_html(beats, length):
    rows = "\n      ".join(f'<div class="row" style="top:{24 + i * ROW_H}px">{name}</div>' for i, name in enumerate(ROWS))
    script = ['const tl = gsap.timeline({ paused: true });',
                            'tl.set("#p-list .row", { opacity: 0.5 }, 0);']
    for start, end, name in beats:
        i = ROWS.index(name)
        script.append(f'tl.set("#p-cursor", {{ opacity: 1, y: {i * ROW_H} }}, {start:.2f});')
        script.append(f'tl.set("#p-list .row", {{ opacity: 0.5 }}, {start:.2f});')
        script.append(f'tl.set("#p-list .row:nth-child({i + 2})", {{ opacity: 1 }}, {start:.2f});')
        script.append(f'tl.set("#p-cursor", {{ opacity: 0 }}, {end:.2f});')
        script.append(f'tl.set("#p-list .row", {{ opacity: 0.5 }}, {end:.2f});')
    script.append('window.__timelines["panel"] = tl;')
    script_text = "\n    ".join(script)
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; font-family: "Inter", sans-serif; color: #f2f5f0; }}
    #p-lock {{ position: absolute; left: 1040px; top: 84px; display: flex; align-items: center; gap: 30px; }}
    #p-lock svg {{ width: 104px; height: 104px; fill: #00ff00; shape-rendering: crispEdges; filter: drop-shadow(0 0 14px rgba(0,255,0,0.5)); }}
    #p-lock .name {{ color: #00ff00; font-size: 128px; font-weight: 800; letter-spacing: -0.04em; line-height: 1; text-shadow: 0 0 22px rgba(0,255,0,0.45); }}
    #p-tag {{ position: absolute; left: 1040px; top: 236px; font-size: 46px; font-weight: 700; letter-spacing: -0.02em; }}
    #p-list {{ position: absolute; left: 1040px; top: {LIST_TOP}px; width: 780px; height: {24 * 2 + ROW_H * len(ROWS) - 8}px;
      border: 2px solid rgba(0,255,0,0.55); border-radius: 18px; }}
    #p-list .row {{ position: absolute; left: 34px; height: {ROW_H - 8}px; line-height: {ROW_H - 8}px; font-size: 38px; font-weight: 400;
      color: #00ff00; text-shadow: 0 0 12px rgba(0,255,0,0.35); }}
    #p-cursor {{ position: absolute; left: 14px; top: 20px; width: 748px; height: {ROW_H - 2}px; border: 2px solid #00ff00; border-radius: 12px; opacity: 0;
      box-shadow: 0 0 14px rgba(0,255,0,0.35); }}
    #p-built {{ position: absolute; left: 1040px; top: 754px; font-size: 34px; font-weight: 600; color: #f2f5f0; }}
    #p-qr {{ position: absolute; left: 1040px; top: 816px; width: 180px; height: 180px; padding: 18px; background: #fff; border-radius: 10px; }}
    #p-qr svg {{ width: 144px; height: 144px; display: block; }}
    #p-url {{ position: absolute; left: 1040px; top: 1006px; font-size: 28px; font-weight: 600; color: #00ff00; }}
    #p-small {{ position: absolute; left: 1260px; top: 852px; width: 600px; font-size: 28px; line-height: 1.45; color: rgba(242,245,240,0.62); }}
  </style>
  <div id="root" data-composition-id="panel" data-width="1920" data-height="1080">
    <div id="p-lock" class="clip" data-start="0" data-duration="{length}" data-track-index="1">
      <svg viewBox="4 4 16 16" aria-hidden="true">{ICON}</svg>
      <span class="name">Next</span>
    </div>
    <div id="p-tag" class="clip" data-start="0" data-duration="{length}" data-track-index="2">Your workout, on your glasses.</div>
    <div id="p-list" class="clip" data-start="0" data-duration="{length}" data-track-index="3">
      <div id="p-cursor"></div>
      {rows}
    </div>
    <div id="p-built" class="clip" data-start="0" data-duration="{length}" data-track-index="4">Built for Even G2</div>
    <div id="p-qr" class="clip" data-start="0" data-duration="{length}" data-track-index="5">{QR}</div>
    <div id="p-url" class="clip" data-start="0" data-duration="{length}" data-track-index="6">next-g2.vercel.app</div>
    <div id="p-small" class="clip" data-start="0" data-duration="{length}" data-track-index="7">Lens footage: Even Hub simulator.<br />Scenes AI-generated.<br />Not affiliated with Even Realities.</div>
  </div>
  <script>
    {script_text}
  </script>
</template>
"""


def index_html(film, length):
    return f"""<!doctype html>
<html lang="en" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #050705; }}
      #root {{ width: 100%; height: 100%; font-family: "Inter", sans-serif; }}
      #ground {{ position: absolute; inset: 0; background: #050705; }}
      #frame {{ position: absolute; left: 58px; top: 38px; width: 904px; height: 1004px; border: 2px solid rgba(0,255,0,0.5); border-radius: 30px;
        box-shadow: 0 0 22px rgba(0,255,0,0.18); }}
      #window {{ position: absolute; left: 60px; top: 40px; width: 900px; height: 1000px; overflow: hidden; border-radius: 28px; background: #000; }}
      #film {{ position: absolute; left: 0; top: -100px; width: 900px; height: 1600px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{length}" data-width="1920" data-height="1080">
      <div id="ground" class="clip" data-start="0" data-duration="{length}" data-track-index="0" data-layout-ignore></div>
      <div id="window" data-layout-allow-overflow>
        <video id="film" class="clip" src="assets/film.mp4" data-start="0" data-duration="{length}" data-track-index="1" muted playsinline></video>
      </div>
      <div id="frame" class="clip" data-start="0" data-duration="{length}" data-track-index="2" data-layout-ignore></div>
      <div id="panel" data-composition-id="panel" data-composition-src="compositions/panel.html" data-start="0" data-duration="{length}"
        data-track-index="3" data-track-kind="graphics" data-width="1920" data-height="1080"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def main():
    version = sys.argv[1] if len(sys.argv) > 1 else "v3"
    cfg = VERSIONS[version]
    beats = [(s + cfg["offset"], e + cfg["offset"], r) for s, e, r in BEATS_V3]
    film = HERE.parent / cfg["film"]
    if not film.exists():  # this repository ships the cut with sound; the picture is the same
        film = film.with_name(film.stem + "-audio.mp4")
    shutil.copyfile(film, HERE / "assets" / "film.mp4")
    (HERE / "compositions").mkdir(exist_ok=True)
    (HERE / "compositions" / "panel.html").write_text(panel_html(beats, cfg["length"]))
    (HERE / "index.html").write_text(index_html(cfg["film"], cfg["length"]))
    print(f"{version}: {cfg['film']}, {cfg['length']} s, beats {beats}")


if __name__ == "__main__":
    main()
