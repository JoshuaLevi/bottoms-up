#!/usr/bin/env python3
"""Writes the ad's scene files (compositions/*.html) and index.html from the SCENES table.

Backgrounds: AI-generated clips from ../scenes (see ../scenes/scenes.json), copied to assets/scenes.
HUD: real simulator captures, cut by ../capture/tools/cut_hud_ad.sh into assets/hud.
Usage: python3 build.py
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICON = (HERE / "assets" / "icon-svg.txt").read_text().strip()

# bg: (file, media start, playback rate). hud: (clip, start, duration). caps: (start, duration, lines, mode).
# scrim: darkness of the band behind the HUD (0..1). hudTop: y of the HUD in px.
SCENES = [
    {"id": "s1", "dur": 3.5, "bg": ("01-locker.mp4", 1.0, 1.0), "hud": [], "scrim": 0.0,
     "caps": [(0.0, 3.5, ["Leave your phone", "in the locker."], "static")]},
    {"id": "s2", "dur": 2.4, "bg": ("02-walk-in.mp4", 1.2, 1.0), "hud": [], "scrim": 0.0,
     "caps": [(0.0, 2.4, ["Your workout is", "on your glasses."], "words")]},
    {"id": "s3", "dur": 4.4, "bg": ("03-bench-pov.mp4", 0.0, 1.0), "hud": [("a02-set", 0.0, 4.4)], "scrim": 0.35, "hudTop": 200,
     "caps": [(0.0, 2.3, ["Your next set,", "right in view."], "words"),
              (2.3, 2.1, ["It remembers", "last time."], "words")]},
    {"id": "s4", "dur": 5.0, "bg": ("04-rest-pov.mp4", 0.0, 1.0), "hud": [("a03-rest", 0.0, 2.5), ("a03-fix", 2.5, 2.5)], "scrim": 0.72, "hudTop": 200,
     "caps": [(0.0, 2.5, ["One tap. Done.", "The rest starts."], "words"),
              (2.5, 2.5, ["Fewer reps?", "Just swipe."], "words")]},
    {"id": "s5", "dur": 3.5, "bg": ("03-bench-pov.mp4", 1.5, 1.0), "hud": [("a04-ff", 0.0, 1.2), ("a04-set2", 1.2, 2.3)], "scrim": 0.35, "hudTop": 200,
     "caps": [(0.0, 3.5, ["Next set,", "right on time."], "words")],
     "label": (0.0, 1.2, "sped up")},
    {"id": "s6", "dur": 5.0, "bg": ("05-kitchen-pov.mp4", 0.0, 1.0), "hud": [("a05-step2", 0.0, 1.0), ("a05-bloomstep", 1.0, 1.2), ("a05-bloom", 2.2, 2.8)],
     "scrim": 0.72, "hudTop": 170,
     "caps": [(0.0, 2.2, ["Not just", "the gym."], "words"),
              (2.2, 2.8, ["One app for", "every routine."], "words")]},
]
END = {"id": "s7", "dur": 4.5}
start = 0.0
for scene in SCENES + [END]:
    scene["start"] = round(start, 3)
    start += scene["dur"]
TOTAL = round(start, 3)

STYLE = """
    #root { position: absolute; inset: 0; background: #000; font-family: "Inter", sans-serif; overflow: hidden; }
    .bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .scrim { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .hud { position: absolute; left: 70px; width: 940px; height: 645px; mix-blend-mode: screen; opacity: 0.94; }
    .cap { position: absolute; left: 120px; top: 1000px; width: 660px; }
    .cap p { color: #fff; font-size: 78px; font-weight: 800; line-height: 1.04; letter-spacing: -0.03em;
      white-space: nowrap; text-shadow: 0 2px 22px rgba(0,0,0,0.55), 0 0 2px rgba(0,0,0,0.35); }
    .cap .w { display: inline-block; }
    .label { position: absolute; left: 120px; color: rgba(255,255,255,0.88); font-size: 34px; font-weight: 600;
      letter-spacing: 0.01em; text-shadow: 0 1px 10px rgba(0,0,0,0.7); }
"""


def words(line: str) -> str:
    return " ".join(f'<span class="w">{w}</span>' for w in line.split(" "))


def scrim_css(strength: float) -> str:
    # A soft dark band behind the HUD (contrast for the green light) and a lower band behind the captions.
    top = f"rgba(0,0,0,{strength:.2f}) 0%, rgba(0,0,0,{strength * 0.85:.2f}) 40%, rgba(0,0,0,0) 50%"
    return f"background: linear-gradient(180deg, {top}, rgba(0,0,0,0) 46%, rgba(0,0,0,0.42) 56%, rgba(0,0,0,0.42) 66%, rgba(0,0,0,0) 76%);"


def scene_html(scene: dict) -> str:
    sid = scene["id"]
    file, media_start, rate = scene["bg"]
    hud_top = scene.get("hudTop", 200)
    parts = [f'<video id="{sid}-bg" class="clip bg" src="assets/scenes/{file}" data-start="0" data-duration="{scene["dur"]}" '
             f'data-media-start="{media_start}" data-playback-rate="{rate}" data-track-index="0" muted playsinline></video>',
             f'<div id="{sid}-scrim" class="clip scrim" style="{scrim_css(scene["scrim"])}" data-start="0" data-duration="{scene["dur"]}" '
             f'data-track-index="1" data-layout-ignore></div>']
    for name, start, dur in scene["hud"]:
        parts.append(f'<video id="{sid}-{name}" class="clip hud" style="top:{hud_top}px" src="assets/hud/{name}.mp4" '
                     f'data-start="{start}" data-duration="{dur}" data-track-index="2" muted playsinline></video>')
    for index, (start, dur, lines, _mode) in enumerate(scene["caps"]):
        body = "<br />".join(words(line) for line in lines)
        parts.append(f'<div id="{sid}-c{index}" class="clip cap" data-start="{start}" data-duration="{dur}" data-track-index="3"><p>{body}</p></div>')
    if "label" in scene:
        start, dur, text = scene["label"]
        parts.append(f'<div id="{sid}-label" class="clip label" style="top:{hud_top + 652}px" data-start="{start}" data-duration="{dur}" data-track-index="4">{text}</div>')
    last = scene is SCENES[-1]
    script = ['const tl = gsap.timeline({ paused: true });']
    for index, (start, dur, _lines, mode) in enumerate(scene["caps"]):
        sel = f"#{sid}-c{index}"
        if mode == "words":
            script.append(f'tl.fromTo("{sel} .w", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.14, stagger: 0.07, ease: "power2.out" }}, {start + 0.06:.2f});')
        if not (last and index == len(scene["caps"]) - 1):
            script.append(f'tl.to("{sel} p", {{ opacity: 0, filter: "blur(10px)", duration: 0.14, ease: "power2.in" }}, {start + dur - 0.15:.2f});')
    if "label" in scene:
        start, dur, _ = scene["label"]
        script.append(f'tl.fromTo("#{sid}-label", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, {start + 0.05:.2f});')
    if last:
        # The world goes dark; the lens light stays, and the end card takes over from it.
        script.append(f'tl.to("#{sid}-bg", {{ opacity: 0, duration: 0.45, ease: "power2.inOut" }}, {scene["dur"] - 0.5:.2f});')
        script.append(f'tl.to("#{sid}-c{len(scene["caps"]) - 1} p", {{ opacity: 0, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }}, {scene["dur"] - 0.35:.2f});')
    script.append(f'window.__timelines["{sid}"] = tl;')
    return (f'<template>\n  <style>{STYLE}  </style>\n  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">\n    '
            + "\n    ".join(parts) + "\n  </div>\n  <script>\n    " + "\n    ".join(script) + "\n  </script>\n</template>\n")


def end_html() -> str:
    d = END["dur"]
    CTA = ("<span>Built for Even G2.</span>" if os.environ.get("ENDCARD") == "alt"
           else "<span>Built for Even G2.</span><br /><span>Coming to Even Hub.</span>")
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; background: #000; font-family: "Inter", sans-serif; overflow: hidden; }}
    #s7-hud {{ position: absolute; left: 70px; top: 170px; width: 940px; height: 645px; mix-blend-mode: screen; }}
    #s7-lock {{ position: absolute; left: 0; right: 0; top: 470px; display: flex; align-items: center; justify-content: center; gap: 40px; }}
    #s7-lock svg {{ width: 168px; height: 168px; fill: #00ff00; shape-rendering: crispEdges; filter: drop-shadow(0 0 18px rgba(0,255,0,0.55)); }}
    #s7-lock .name {{ color: #00ff00; font-size: 200px; font-weight: 800; letter-spacing: -0.04em; line-height: 1;
      text-shadow: 0 0 26px rgba(0,255,0,0.5); }}
    #s7-tag {{ position: absolute; left: 0; right: 0; top: 730px; text-align: center; color: #fff; font-size: 58px; font-weight: 700;
      line-height: 1.08; letter-spacing: -0.025em; }}
    #s7-tag .w {{ display: inline-block; }}
    #s7-cta {{ position: absolute; left: 0; right: 0; top: 960px; text-align: center; color: rgba(255,255,255,0.82); font-size: 46px;
      font-weight: 600; line-height: 1.3; letter-spacing: -0.01em; }}
    #s7-cta span {{ display: inline-block; }}
  </style>
  <div id="root" data-composition-id="s7" data-width="1080" data-height="1920">
    <video id="s7-hud" class="clip" src="assets/hud/a05-bloom.mp4" data-start="0" data-duration="0.5" data-media-start="2.8" data-track-index="0" muted playsinline></video>
    <div id="s7-lock" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="1">
      <svg viewBox="4 4 16 16" aria-hidden="true">{ICON}</svg>
      <span class="name">Next</span>
    </div>
    <div id="s7-tag" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="2">
      {words("What now,")}<br />{words("and for how long.")}
    </div>
    <div id="s7-cta" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="3">
      {CTA}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.to("#s7-hud", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, 0.05);
    // The mark is stamped column by column, the way the lens draws it.
    tl.fromTo("#s7-lock .px", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: 0.035 }}, 0.4);
    tl.fromTo("#s7-lock .name", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.45, ease: "expo.out" }}, 0.75);
    tl.fromTo("#s7-tag .w", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.14, stagger: 0.08, ease: "power2.out" }}, 1.05);
    tl.fromTo("#s7-cta span", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.2, stagger: 0.25, ease: "power2.out" }}, 1.6);
    window.__timelines["s7"] = tl;
  </script>
</template>
"""


def index_html() -> str:
    hosts = [f'<div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
             f'data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="1" data-track-kind="graphics" '
             f'data-width="1080" data-height="1920"></div>' for s in SCENES + [END]]
    hosts_html = "\n      ".join(hosts)
    return f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ width: 100%; height: 100%; font-family: "Inter", sans-serif; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      {hosts_html}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def main() -> None:
    out = HERE / "compositions"
    out.mkdir(exist_ok=True)
    for old in out.glob("s*.html"):
        old.unlink()
    for scene in SCENES:
        (out / f"{scene['id']}.html").write_text(scene_html(scene))
    (out / "s7.html").write_text(end_html())
    (HERE / "index.html").write_text(index_html())
    print(f"wrote {len(SCENES) + 1} scenes, {TOTAL:.2f} s")


if __name__ == "__main__":
    main()
