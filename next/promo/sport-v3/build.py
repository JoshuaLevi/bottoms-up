#!/usr/bin/env python3
"""Writes the ad's scene files (compositions/*.html) and index.html from the SCENES table.

Backgrounds: AI-generated clips (described in ../scenes/scenes.json), kept in assets/scenes.
HUD: real simulator captures (Next b61978d and the Ask demo), cut by ../capture/tools/cut_hud_v3.sh into assets/hud.
Usage: python3 build.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICON = (HERE / "assets" / "icon-svg.txt").read_text().strip()

# bg: (file, media start, playback rate). hud: (clip, start, duration). caps: (start, duration, lines, mode).
# scrim: darkness of the band behind the HUD (0..1). hudTop: y of the HUD in px.
# The Ask beat follows the real capture (gesture, Listening, answer, back to the corner); set from ask_timing.json.
import json as _json
_ASK = HERE / "ask_timing.json"
ASK_ZOOM = tuple(_json.loads(_ASK.read_text())["zoom"]) if _ASK.exists() else (3.6, 4.95, 220, 660, 1.5)
ASK_CAPS = [tuple(c) for c in _json.loads(_ASK.read_text())["caps"]] if _ASK.exists() else [
    (0.0, 1.5, ["Hold to ask."], "words"),
    (1.5, 1.8, ["\u201cHow far", "to the hole?\u201d"], "words"),
    (3.3, 2.0, ["Distance", "and a club."], "words"),
    (5.3, 1.0, ["Then it", "folds away."], "words"),
]
SCENES = [
    {"id": "s1", "dur": 3.0, "bg": ("02-walk-in.mp4", 1.0, 1.0), "hud": [], "scrim": 0.0,
     "caps": [(0.0, 3.0, ["Phone down.", "Eyes up."], "static")]},
    {"id": "s2", "dur": 3.0, "bg": ("03-bench-pov.mp4", 0.4, 1.0), "hud": [("c02-set", 0.0, 3.0)], "scrim": 0.5, "hudTop": 190,
     "caps": [(0.0, 3.0, ["Your next set,", "right in view."], "words")]},
    {"id": "s3", "dur": 2.4, "bg": ("04-rest-pov.mp4", 0.0, 0.8), "hud": [("c03-rest", 0.0, 2.4)], "scrim": 0.72, "hudTop": 190,
     "caps": [(0.0, 2.4, ["One tap.", "Rest starts."], "words")]},
    {"id": "s3b", "dur": 4.0, "bg": ("04-rest-pov.mp4", 1.84, 0.8), "hud": [("c03b-music", 0.0, 4.0)], "scrim": 0.72, "hudTop": 190,
     "caps": [(0.0, 4.0, ["Your music.", "Skip from", "the menu."], "words")],
     "label": (0.0, 4.0, "Spotify Premium")},
    {"id": "s4", "dur": 3.0, "bg": ("04-rest-pov.mp4", 0.3, 0.8), "mirror": True, "hud": [("c04-quiet", 0.0, 3.0)], "scrim": 0.72, "hudTop": 190,
     "caps": [(0.2, 2.8, ["Then it gets", "out of the way."], "words")]},
    {"id": "s6", "dur": 6.3, "bg": ("11-golf-fairway-pov.mp4", 0.0, 0.8), "hud": [("c06-ask", 0.0, 6.3)], "scrim": 0.78, "hudTop": 190,
     "caps": ASK_CAPS, "hudZoom": ASK_ZOOM,
     "label": (0.0, 6.3, "Simulator demo")},
    {"id": "s5", "dur": 3.5, "bg": ("12-golf-walk-pov.mp4", 0.5, 1.0), "crop": (1.25, 0.0, 0.0), "hud": [("c05-golf", 0.0, 3.5)], "scrim": 0.75, "hudTop": 190,
     "caps": [(0.0, 1.7, ["One tap", "per stroke."], "words"), (1.7, 1.8, ["Meters to", "the green."], "words")],
     "label": (0.0, 3.5, "Simulator demo")},
    {"id": "s7", "dur": 5.0, "bg": ("13-padel-pov.mp4", 0.0, 1.0), "crop": (1.3, 0.5, 0.0), "hud": [("c07-padel", 0.0, 5.0)], "scrim": 0.45, "hudTop": 190,
     "caps": [(0.0, 5.0, ["Padel:", "every point,", "one tap."], "words")],
     "label": (0.0, 5.0, "kcal: estimate")},
]
END = {"id": "s8", "dur": 4.5}

start = 0.0
for scene in SCENES + [END]:
    scene["start"] = round(start, 3)
    start += scene["dur"]
TOTAL = round(start, 3)

STYLE = """
    #root { position: absolute; inset: 0; background: #000; font-family: "Inter", sans-serif; overflow: hidden; }
    .bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .scrim { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .hud { position: absolute; left: 40px; width: 1000px; height: 500px; mix-blend-mode: screen; opacity: 0.94; }
    .hudwrap { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; mix-blend-mode: screen; }
    .hudwrap .hud { mix-blend-mode: normal; }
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
    scale, ax, ay = scene.get("crop", (1.0, 0.0, 0.0))
    box = (f'width:{1080 * scale:.0f}px;height:{1920 * scale:.0f}px;left:{-(1080 * scale - 1080) * ax:.0f}px;top:{-(1920 * scale - 1920) * ay:.0f}px')
    if scene.get("mirror"):
        box += ";transform:scaleX(-1)"  # a mirrored take of the same clip, so the rest beat is not a visible repeat
    parts = [f'<video id="{sid}-bg" class="clip bg" style="{box}" src="assets/scenes/{file}" data-start="0" data-duration="{scene["dur"]}" '
             f'data-media-start="{media_start}" data-playback-rate="{rate}" data-track-index="0" muted playsinline'
             + (' data-layout-allow-overflow' if "crop" in scene else '') + '></video>',
             f'<div id="{sid}-scrim" class="clip scrim" style="{scrim_css(scene["scrim"])}" data-start="0" data-duration="{scene["dur"]}" '
             f'data-track-index="1" data-layout-ignore></div>']
    huds = [f'<video id="{sid}-{name}" class="clip hud" style="top:{hud_top}px" src="assets/hud/{name}.mp4" '
            f'data-start="{start}" data-duration="{dur}" data-track-index="2" muted playsinline></video>' for name, start, dur in scene["hud"]]
    if "hudZoom" in scene:
        # A punch-in on the lens: the wrapper carries the screen blend, so the transform does not isolate it.
        parts.append(f'<div id="{sid}-hudwrap" class="hudwrap" data-layout-allow-overflow>' + "".join(huds) + '</div>')
    else:
        parts.extend(huds)
    for index, (start, dur, lines, _mode) in enumerate(scene["caps"]):
        body = "<br />".join(words(line) for line in lines)
        top = scene.get("capTop", 1000 - max(0, len(lines) - 2) * 81)
        parts.append(f'<div id="{sid}-c{index}" class="clip cap" style="top:{top}px" data-start="{start}" data-duration="{dur}" data-track-index="3"><p>{body}</p></div>')
    if "label" in scene:
        start, dur, text = scene["label"]
        parts.append(f'<div id="{sid}-label" class="clip label" style="top:{hud_top + 510}px" data-start="{start}" data-duration="{dur}" data-track-index="4">{text}</div>')
    last = scene is SCENES[-1]
    script = ['const tl = gsap.timeline({ paused: true });']
    for index, (start, dur, _lines, mode) in enumerate(scene["caps"]):
        sel = f"#{sid}-c{index}"
        if mode == "words":
            script.append(f'tl.fromTo("{sel} .w", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.14, stagger: 0.07, ease: "power2.out" }}, {start + 0.06:.2f});')
        if not (last and index == len(scene["caps"]) - 1):
            script.append(f'tl.to("{sel} p", {{ opacity: 0, filter: "blur(10px)", duration: 0.14, ease: "power2.in" }}, {start + dur - 0.15:.2f});')
    if "hudZoom" in scene:
        z_in, z_out, ox, oy, zs = scene["hudZoom"]
        sel = f"#{sid}-hudwrap"
        script.append(f'tl.fromTo("{sel}", {{ scale: 1, transformOrigin: "{ox}px {oy}px" }}, {{ scale: {zs}, duration: 0.45, ease: "power2.inOut" }}, {z_in});')
        script.append(f'tl.to("{sel}", {{ scale: 1, duration: 0.35, ease: "power2.inOut" }}, {z_out});')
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
    CTA = "<span>Built for Even G2.</span>"
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; background: #000; font-family: "Inter", sans-serif; overflow: hidden; }}
    
    #s8-lock {{ position: absolute; left: 0; right: 0; top: 470px; display: flex; align-items: center; justify-content: center; gap: 40px; }}
    #s8-lock svg {{ width: 168px; height: 168px; fill: #00ff00; shape-rendering: crispEdges; filter: drop-shadow(0 0 18px rgba(0,255,0,0.55)); }}
    #s8-lock .name {{ color: #00ff00; font-size: 200px; font-weight: 800; letter-spacing: -0.04em; line-height: 1;
      text-shadow: 0 0 26px rgba(0,255,0,0.5); }}
    #s8-tag {{ position: absolute; left: 0; right: 0; top: 730px; text-align: center; color: #fff; font-size: 58px; font-weight: 700;
      line-height: 1.08; letter-spacing: -0.025em; }}
    #s8-tag .w {{ display: inline-block; }}
    #s8-cta {{ position: absolute; left: 0; right: 0; top: 960px; text-align: center; color: rgba(255,255,255,0.82); font-size: 46px;
      font-weight: 600; line-height: 1.3; letter-spacing: -0.01em; }}
    #s8-cta span {{ display: inline-block; }}
    #s8-note {{ position: absolute; left: 0; right: 0; top: 1110px; text-align: center; color: rgba(255,255,255,0.6); font-size: 28px;
      font-weight: 500; letter-spacing: 0.01em; }}
  </style>
  <div id="root" data-composition-id="s8" data-width="1080" data-height="1920">
    <div id="s8-lock" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="1">
      <svg viewBox="4 4 16 16" aria-hidden="true">{ICON}</svg>
      <span class="name">Next</span>
    </div>
    <div id="s8-tag" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="2">
      {words("Your workout,")}<br />{words("on your glasses.")}
    </div>
    <div id="s8-cta" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="3">
      {CTA}
    </div>
    <div id="s8-note" class="clip" data-start="0.35" data-duration="{d - 0.35:.2f}" data-track-index="4">Lens footage: Even Hub simulator</div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    // The mark is stamped column by column, the way the lens draws it.
    tl.fromTo("#s8-lock .px", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: 0.035 }}, 0.4);
    tl.fromTo("#s8-lock .name", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.45, ease: "expo.out" }}, 0.75);
    tl.fromTo("#s8-tag .w", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.14, stagger: 0.08, ease: "power2.out" }}, 1.05);
    tl.fromTo("#s8-cta span", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.2, stagger: 0.25, ease: "power2.out" }}, 1.6);
    tl.fromTo("#s8-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 2.0);
    window.__timelines["s8"] = tl;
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
    (out / "s8.html").write_text(end_html())
    (HERE / "index.html").write_text(index_html())
    print(f"wrote {len(SCENES) + 1} scenes, {TOTAL:.2f} s")


if __name__ == "__main__":
    main()
