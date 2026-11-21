#!/usr/bin/env python3
"""Writes the Bottoms Up promo film (compositions/*.html and index.html) from the SCENES table.

Source of truth for timing and copy: this file. If a storyboard exists in ../scenes/scenes.json, main() refuses to
build when the two disagree on a beat's start or length (the shipped cut has no such file).

Inputs (copied into assets/ on every build, so the render never reads outside this folder):
  ../scenes/<clip>.mp4                 AI background clips (Higgsfield, Seedance 2.5), see prompts/bottoms-up/higgsfield.md
  ../audio/*.wav                       synthesised chiptune bed and sound effects, see ../audio/make_audio.py
  ../capture/encoded/<beat>.webm       optional lens captures from the simulator (green on black), one per beat;
                                       the shipped cut has none and draws the lens in HTML instead (HUDS below)
  ../../brand/...                      mug sprite and wordmark from the brand kit (BRAND below); missing = pixel text

Usage: python3 build.py && npm run check
"""
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMO = HERE.parent
SCENES_DIR = PROMO / "scenes"
AUDIO_DIR = PROMO / "audio"
CAPTURE_DIR = PROMO / "capture" / "encoded"
BRAND_DIR = PROMO.parent / "brand"

# Brand slots. Point these at the brand agent's files once they exist (PNG or SVG). Missing = pixel text fallback.
BRAND = {
    "mug": [BRAND_DIR / "sprites" / "mug-4-8x.png", BRAND_DIR / "sprites" / "mug.png", BRAND_DIR / "sprites" / "mug.svg", BRAND_DIR / "sprites" / "mug-full.png"],
    "wordmark": [BRAND_DIR / "logo" / "wordmark-stacked-8x.png", BRAND_DIR / "logo" / "wordmark.png", BRAND_DIR / "logo" / "wordmark.svg"],
}

# Brand tokens (exact values from the spec).
NIGHT, CABINET, INK, BEER, FOAM, WATER, HOT, LENS, OUTLINE = (
    "#0d0b1e", "#1a1638", "#f4f1de", "#ffb000", "#fff3c4", "#29d3ff", "#ff3d8b", "#3dff6e", "#000000")

CHUG_TIME = "4.21 S"  # must match the chug=<seconds> of the b4/b5 captures and what the lens result shows

# Each beat:
#   bg:    (clip file, media start s, playback rate) or None for a flat arcade card
#   crop:  (scale, anchor x 0..1, anchor y 0..1) optional zoom to keep things out of frame
#   lens:  (start, duration, media start in the capture) for ../capture/encoded/<id>.webm; None = no lens in this beat
#   scrim: darkness behind the lens band (0..1)
#   big:   [(start, dur, text lines, colour, size px, top px, style)]  arcade title text (Press Start 2P)
#   caps:  [(start, dur, lines)]  caption in Pixelify Sans, bottom band
SCENES = [
    {"id": "b1-hook", "dur": 2.5, "bg": ("01-bar-arrive-pov.mp4", 2.0, 1.0), "scrim": 0.45,
     "lens": (1.0, 1.5, 0.0),
     "big": [(0.0, 1.0, ["INSERT", "COIN"], BEER, 96, 760, "blink"),
             (1.0, 1.5, ["PLAYER 1", "READY"], INK, 80, 780, "stamp")],
     "caps": []},
    {"id": "b2-drink", "dur": 3.0, "bg": ("02-beer-set-pov.mp4", 1.6, 1.0), "scrim": 0.55,
     "lens": (0.0, 3.0, 0.0),
     "big": [(1.1, 1.9, ["+1 BEER"], BEER, 112, 790, "pop")],
     "caps": [(0.2, 2.8, ["It keeps count.", "So you don't."])]},
    {"id": "b3-water", "dur": 4.0, "bg": ("03-water-slide.mp4", 0.4, 0.9), "scrim": 0.55,
     "lens": (0.0, 4.0, 0.0),
     "big": [(1.5, 2.5, ["1UP"], WATER, 208, 740, "pop")],
     "caps": [(0.2, 3.8, ["Every drink", "earns a water."])],
     "flash": (1.5, WATER)},
    {"id": "b4-chug", "dur": 6.0, "bg": ("04-chug-pov.mp4", 0.67, 0.6), "scrim": 0.6,
     "lens": (0.0, 6.0, 0.0),
     "big": [(0.0, 6.0, ["CHUG MODE"], HOT, 64, 770, "blink-slow")],
     "caps": [(0.2, 3.0, ["Tilt back.", "The clock starts."]), (4.5, 1.5, ["Level again.", "The clock stops."])]},
    {"id": "b5-score", "dur": 2.0, "bg": None, "scrim": 0.0,
     "lens": (0.0, 2.0, 0.0),
     "big": [(0.0, 2.0, ["NEW HIGH", "SCORE"], HOT, 88, 750, "blink-fast"),
             (0.25, 1.75, [CHUG_TIME], BEER, 96, 1215, "stamp")],
     "sprites": [(0.1, 1.9, "trophy-8x.png", 192, 990)],
     "caps": [],
     "flash": (0.0, HOT)},
    {"id": "b6-scores", "dur": 3.0, "bg": ("05-table-cheers-pov.mp4", 0.5, 1.0), "scrim": 0.6,
     "lens": (0.0, 3.0, 0.0),
     "big": [(0.0, 3.0, ["HIGH SCORES"], HOT, 56, 780, "stamp")],
     "caps": [(0.2, 2.8, ["Pass the glasses.", "Beat your friends."])]},
    {"id": "b7-rounds", "dur": 3.0, "bg": ("06-round-tray.mp4", 0.5, 1.0), "scrim": 0.6,
     "lens": (0.0, 3.0, 0.0),
     "big": [(0.0, 3.0, ["NEXT ROUND"], BEER, 56, 780, "stamp")],
     "caps": [(0.2, 2.8, ["It knows whose", "round it is."])]},
    {"id": "b8-gameover", "dur": 2.0, "bg": ("07-walk-home-pov.mp4", 3.0, 0.9), "crop": (1.25, 0.0, 0.5), "scrim": 0.6,
     "lens": (0.0, 2.0, 0.0),
     "big": [(0.0, 2.0, ["GAME OVER"], HOT, 88, 770, "stamp"),
             (0.5, 1.5, ["GO HOME."], INK, 64, 900, "stamp")],
     "caps": [(0.6, 1.4, ["Water first.", "Then bed."])]},
]
END = {"id": "b9-end", "dur": 3.5}

# Mock lens HUD (no simulator captures in this cut): per beat a list of (start, duration, inner html, script lines).
# It imitates the G2 display: thin clean sans in lens green, thin rounded borders, pixel digits for big numbers.
CHUG_SECONDS = 4.21
CHUG_START = 1.3  # seconds into b4-chug; the tick sound starts here too


def hud_rows(rows, left=0):
    return "".join(f'<p class="row {cls}" style="top:{top}px;left:{left}px">{html}</p>' for top, html, cls in rows)


def hud_home(selected, drinks, water):
    items = ["Beer", "Wine", "Shot", "Cocktail", "Water", "Chug a beer", "Rounds"]
    lst = '<div class="list">' + "".join(f'<p class="{"sel" if i == selected else ""}">{t}</p>' for i, t in enumerate(items)) + "</div>"
    right = hud_rows([(4, "Tonight", "dim"), (70, f"Drinks {drinks}", ""), (136, f"Water {water}", ""),
                      (268, "Next round: SAM", ""), (386, "tap = log", "dim")], left=380)
    return lst + right


def hud_table():
    rows = [("1", "ME", "4.21 s"), ("2", "SAM", "5.03 s"), ("3", "ALEX", "6.48 s"), ("4", "KIM", "7.90 s")]
    out = '<p class="row dim" style="top:0px;left:0px">Scores · tonight</p>'
    for i, (rank, name, time) in enumerate(rows):
        out += (f'<p class="row tbl" style="top:{84 + i * 84}px;left:0px"><span class="c1">{rank}</span>'
                f'<span class="c2">{name}</span><span class="c3">{time}</span></p>')
    return out


HUDS = {
    "b1-hook": [(1.0, 1.5, hud_home(0, 2, 2), [])],
    "b2-drink": [
        (0.0, 1.1, hud_home(0, 2, 2), []),
        (1.1, 1.9, hud_rows([(30, "+1 Beer", "xl"), (190, "3 tonight", ""), (386, "Water owed 1", "dim")]), []),
    ],
    "b3-water": [
        (0.0, 1.5, hud_rows([(30, "Water break", "xl"), (190, "One glass before the next.", ""),
                             (386, "tap = done · double tap = later", "dim")]), []),
        (1.5, 2.5, hud_rows([(40, '<span class="px">1UP</span>', "xl"), (190, "Water 3 · owed 0", ""),
                             (386, "Drinks 3 tonight", "dim")]), []),
    ],
    "b4-chug": [
        (0.0, CHUG_START, hud_rows([(4, "Chug · ME", "dim"), (120, "READY", "xl"), (290, "Tilt back to start", "")]), []),
        (CHUG_START, CHUG_SECONDS, hud_rows([(4, "Chug · ME", "dim"),
                                             (130, '<span id="b4-chug-num" class="px">0.00</span><span class="unit"> s</span>', "xxl"),
                                             (386, "Level your head to stop", "dim")]),
         ['const chug = { v: 0 };',
          f'tl.to(chug, {{ v: {CHUG_SECONDS}, duration: {CHUG_SECONDS}, ease: "none", onUpdate: () => {{ '
          f'const n = document.querySelector("#b4-chug-num"); if (n) n.textContent = chug.v.toFixed(2); }} }}, {CHUG_START});']),
        (round(CHUG_START + CHUG_SECONDS, 2), round(6.0 - CHUG_START - CHUG_SECONDS, 2),
         hud_rows([(4, "Chug · ME", "dim"), (130, '<span class="px">4.21</span><span class="unit"> s</span>', "xxl"),
                   (386, "Stopped", "")]), []),
    ],
    "b5-score": [(0.0, 2.0, hud_rows([(4, "New high score", ""), (130, '<span class="px">4.21</span><span class="unit"> s</span>', "xxl"),
                                      (386, "#1 tonight · ME", "")]), [])],
    "b6-scores": [(0.0, 3.0, hud_table(), [])],
    "b7-rounds": [(0.0, 3.0, hud_rows([(4, "Rounds", "dim"), (100, "Next round: SAM", "xl"),
                                       (260, "ME 1 · SAM 0 · ALEX 1 · KIM 1", ""), (386, "tap = round bought", "dim")]), [])],
    "b8-gameover": [(0.0, 2.0, hud_rows([(4, "Night over", "dim"), (80, "5 drinks · 4 waters", ""), (146, "Best chug 4.21 s", ""),
                                         (290, "Get home safe.", "xl")]), [])],
}

def segments(scene):
    """Background clips of a beat: one per beat (a beat may carry a list in scene["bgs"] to cut between two clips)."""
    if scene.get("bgs"):
        return scene["bgs"]
    if scene["bg"]:
        file, media_start, rate = scene["bg"]
        return [{"start": 0, "dur": scene["dur"], "file": file, "media_start": media_start, "rate": rate,
                 "crop": scene.get("crop", (1.0, 0.0, 0.0)), "cropped": "crop" in scene, "scrim": None}]
    return []


start = 0.0
for scene in SCENES + [END]:
    scene["start"] = round(start, 3)
    start += scene["dur"]
TOTAL = round(start, 3)

# Audio: (id, file, film start). The files carry their final gain (see ../audio/make_audio.py), so volume stays 1.
AUDIO = [
    ("a-music", "music-bed.wav", 0.0),
    ("a-coin", "sfx-coin.wav", 0.93),
    ("a-plus1", "sfx-plus1.wav", 3.63),
    ("a-1up", "sfx-1up.wav", 7.03),
    ("a-chug", "sfx-chug-tick.wav", 10.8),
    ("a-score", "sfx-highscore.wav", 15.53),
    ("a-round", "sfx-round.wav", 21.83),
    ("a-over", "sfx-gameover.wav", 23.53),
]

FONTS = """
    @font-face { font-family: "Press Start 2P"; font-weight: 400; src: url("assets/fonts/press-start-2p-latin-400-normal.woff2") format("woff2"); }
    @font-face { font-family: "Pixelify Sans"; font-weight: 400; src: url("assets/fonts/pixelify-sans-latin-400-normal.woff2") format("woff2"); }
    @font-face { font-family: "Pixelify Sans"; font-weight: 700; src: url("assets/fonts/pixelify-sans-latin-700-normal.woff2") format("woff2"); }
"""

STYLE = FONTS + f"""
    #root {{ position: absolute; inset: 0; background: {NIGHT}; font-family: "Pixelify Sans", monospace; overflow: hidden;
      font-variant-ligatures: none; font-feature-settings: "liga" 0, "clig" 0, "dlig" 0; }}
    .bg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    .bg-missing {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: {CABINET}; }}
    .bg-missing span {{ position: absolute; left: 0; right: 0; top: 1500px; text-align: center; color: {INK}; opacity: 0.5;
      font-family: "Press Start 2P"; font-size: 24px; }}
    .scrim {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .scan {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
      background: repeating-linear-gradient(0deg, rgba(0,0,0,0.28) 0px, rgba(0,0,0,0.28) 2px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 6px); }}
    .lens {{ position: absolute; left: 40px; top: 200px; width: 1000px; height: 500px; object-fit: contain; mix-blend-mode: screen; }}
    .lens-slot {{ position: absolute; left: 40px; top: 200px; width: 1000px; height: 500px; border: 4px dashed {LENS}; opacity: 0.6; }}
    .lens-slot span {{ position: absolute; left: 0; right: 0; top: 230px; text-align: center; color: {LENS};
      font-family: "Press Start 2P"; font-size: 24px; }}
    .hud {{ position: absolute; left: 90px; top: 220px; width: 900px; height: 450px; color: {LENS};
      font-family: "Outfit", sans-serif; font-weight: 400; font-size: 48px; line-height: 1.2;
      text-shadow: 0 0 16px rgba(61,255,110,0.6), 0 0 3px rgba(61,255,110,0.9); }}
    .hud .row {{ position: absolute; white-space: nowrap; }}
    .hud .dim {{ opacity: 0.72; }}
    .hud .xl {{ font-size: 88px; line-height: 1.1; }}
    .hud .xxl {{ font-size: 120px; line-height: 1.1; }}
    .hud .px {{ font-family: "Press Start 2P"; }}
    .hud .xxl .unit {{ font-size: 72px; }}
    .hud .list {{ position: absolute; left: 0; top: 0; width: 340px; height: 450px; box-sizing: border-box; padding: 10px 0;
      border: 3px solid {LENS}; border-radius: 16px; box-shadow: 0 0 16px rgba(61,255,110,0.35), inset 0 0 12px rgba(61,255,110,0.2); }}
    .hud .list p {{ font-size: 41px; line-height: 1.2; padding: 6px 24px; white-space: nowrap; }}
    .hud .list p.sel {{ margin: 0 8px; padding: 3px 13px; border: 3px solid {LENS}; border-radius: 10px; }}
    .hud .tbl {{ font-size: 58px; }}
    .hud .tbl span {{ display: inline-block; }}
    .hud .tbl .c1 {{ width: 90px; }}
    .hud .tbl .c2 {{ width: 330px; }}
    .big {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Press Start 2P"; line-height: 1.2; }}
    .big p {{ text-shadow: 6px 6px 0 {OUTLINE}, -2px -2px 0 {OUTLINE}, 2px -2px 0 {OUTLINE}, -2px 2px 0 {OUTLINE}; }}
    .cap {{ position: absolute; left: 0; width: 1080px; top: 1040px; text-align: center; }}
    .cap p {{ display: inline-block; color: {INK}; font-weight: 700; font-size: 72px; line-height: 1.08; white-space: nowrap;
      background: {CABINET}; border: 4px solid {OUTLINE}; box-shadow: 8px 8px 0 {OUTLINE}; padding: 16px 32px 20px; }}
    .flash {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; box-sizing: border-box; border: 24px solid; }}
"""


def lines_html(lines):
    return "<br />".join(lines)


def band_css(strength, solid, fade):
    return f"background: linear-gradient(180deg, rgba(0,0,0,{strength:.2f}) 0px, rgba(0,0,0,{strength * 0.9:.2f}) {solid}px, rgba(0,0,0,0) {fade}px);"


def scrim_css(strength):
    # Dark band behind the lens (the green light needs a dark sky) and a lighter one behind the caption.
    top = f"rgba(0,0,0,{strength:.2f}) 0px, rgba(0,0,0,{strength * 0.9:.2f}) 700px, rgba(0,0,0,0) 900px"
    return f"background: linear-gradient(180deg, {top}, rgba(0,0,0,0) 960px, rgba(0,0,0,0.35) 1040px, rgba(0,0,0,0.35) 1300px, rgba(0,0,0,0) 1420px);"


def stage_assets():
    """Copy every input into assets/ and report which slots are filled."""
    status = {"scenes": {}, "lens": {}, "brand": {}}
    for sub in ("scenes", "audio", "lens", "brand"):
        (HERE / "assets" / sub).mkdir(parents=True, exist_ok=True)
    for scene in SCENES:
        for seg in segments(scene):
            src = SCENES_DIR / seg["file"]
            if src.exists():
                shutil.copy2(src, HERE / "assets" / "scenes" / src.name)
            status["scenes"][seg["file"]] = src.exists()
        if scene["lens"]:
            src = CAPTURE_DIR / f"{scene['id']}.webm"
            if src.exists():
                shutil.copy2(src, HERE / "assets" / "lens" / src.name)
            status["lens"][scene["id"]] = src.exists()
    for scene in SCENES:
        for _s, _d, file, _size, _top in scene.get("sprites", []):
            src = BRAND_DIR / "sprites" / file
            if src.exists():
                shutil.copy2(src, HERE / "assets" / "brand" / file)
            status["brand"][file] = src.exists()
    for _id, file, _start in AUDIO:
        shutil.copy2(AUDIO_DIR / file, HERE / "assets" / "audio" / file)
    for slot, candidates in BRAND.items():
        found = next((c for c in candidates if c.exists()), None)
        if found:
            target = HERE / "assets" / "brand" / f"{slot}{found.suffix}"
            shutil.copy2(found, target)
            status["brand"][slot] = f"assets/brand/{target.name}"
        else:
            status["brand"][slot] = None
    return status


def big_script(sid, index, start, dur, style):
    sel = f"#{sid}-t{index} p"
    out = []
    if style == "pop":
        out.append(f'tl.fromTo("{sel}", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "steps(4)" }}, {start:.2f});')
    elif style == "stamp":
        out.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "steps(3)" }}, {start:.2f});')
    elif style.startswith("blink"):
        period = {"blink": 0.5, "blink-slow": 0.8, "blink-fast": 0.25}[style]
        t = start + period * 0.6
        while t < start + dur - 0.05:
            out.append(f'tl.set("{sel}", {{ opacity: 0 }}, {t:.2f}); tl.set("{sel}", {{ opacity: 1 }}, {min(t + period * 0.4, start + dur - 0.02):.2f});')
            t += period
    return out


def scene_html(scene, status):
    sid, dur = scene["id"], scene["dur"]
    parts, script = [], ['const tl = gsap.timeline({ paused: true });']
    segs = segments(scene)
    for i, seg in enumerate(segs):
        tag = "" if i == 0 else str(i)
        scale, ax, ay = seg["crop"]
        box = (f"width:{1080 * scale:.0f}px;height:{1920 * scale:.0f}px;left:{-(1080 * scale - 1080) * ax:.0f}px;"
               f"top:{(-(1920 * scale - 1920) * ay + seg['shift']) if seg.get('shift') else (-(1920 * scale - 1920) * ay):.0f}px")
        if status["scenes"].get(seg["file"]):
            parts.append(f'<video id="{sid}-bg{tag}" class="clip bg" style="{box}" src="assets/scenes/{seg["file"]}" data-start="{seg["start"]}" '
                         f'data-duration="{seg["dur"]}" data-media-start="{seg["media_start"]}" data-playback-rate="{seg["rate"]}" '
                         f'data-track-index="0" muted playsinline' + (' data-layout-allow-overflow' if seg["cropped"] else "") + "></video>")
        else:
            parts.append(f'<div id="{sid}-bg{tag}" class="clip bg-missing" data-start="{seg["start"]}" data-duration="{seg["dur"]}" '
                         f'data-track-index="0" data-layout-ignore><span>CLIP PENDING: {seg["file"]}</span></div>')
        css = band_css(*seg["scrim"]) if seg["scrim"] else scrim_css(scene["scrim"])
        parts.append(f'<div id="{sid}-scrim{tag}" class="clip scrim" style="{css}" data-start="{seg["start"]}" data-duration="{seg["dur"]}" '
                     f'data-track-index="1" data-layout-ignore></div>')
    if segs:
        pass
    else:
        parts.append(f'<div id="{sid}-scan" class="clip scan" data-start="0" data-duration="{dur}" data-track-index="1" data-layout-ignore></div>')
    if sid in HUDS:
        for index, (hstart, hdur, inner, hscript) in enumerate(HUDS[sid]):
            hud_style = f' style="top:{scene["hud_top"]}px"' if "hud_top" in scene else ""
            parts.append(f'<div id="{sid}-hud{index}" class="clip hud"{hud_style} data-start="{hstart}" data-duration="{hdur}" data-track-index="2" '
                         f'data-layout-ignore>{inner}</div>')
            script.extend(hscript)
            script.append(f'tl.fromTo("#{sid}-hud{index}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, ease: "steps(2)" }}, {hstart + 0.01:.2f});')
    elif scene["lens"]:
        lstart, ldur, lmedia = scene["lens"]
        if status["lens"].get(sid):
            parts.append(f'<video id="{sid}-lens" class="clip lens" src="assets/lens/{sid}.webm" data-start="{lstart}" data-duration="{ldur}" '
                         f'data-media-start="{lmedia}" data-track-index="2" muted playsinline></video>')
        else:
            parts.append(f'<div id="{sid}-lens" class="clip lens-slot" data-start="{lstart}" data-duration="{ldur}" data-track-index="2" '
                         f'data-layout-ignore><span>LENS: {sid.upper()}</span></div>')
    if "flash" in scene:
        fstart, colour = scene["flash"]
        parts.append(f'<div id="{sid}-flash" class="clip" data-start="{fstart}" data-duration="{min(0.6, dur - fstart):.2f}" '
                     f'data-track-index="5" data-layout-ignore style="position:absolute;inset:0"><div class="flash" style="border-color:{colour}"></div></div>')
        for i in range(3):  # three hard power-up flashes
            script.append(f'tl.set("#{sid}-flash .flash", {{ opacity: 1 }}, {fstart + i * 0.18:.2f}); '
                          f'tl.set("#{sid}-flash .flash", {{ opacity: 0 }}, {fstart + i * 0.18 + 0.09:.2f});')
    for index, (start, bdur, lines, colour, size, top, style) in enumerate(scene["big"]):
        parts.append(f'<div id="{sid}-t{index}" class="clip big" style="top:{top}px" data-start="{start}" data-duration="{bdur}" '
                     f'data-track-index="3"><p style="color:{colour};font-size:{size}px">{lines_html(lines)}</p></div>')
        script.extend(big_script(sid, index, start, bdur, style))
    for index, (start, sdur, file, size, top) in enumerate(scene.get("sprites", [])):
        if status["brand"].get(file):
            parts.append(f'<div id="{sid}-s{index}" class="clip" data-start="{start}" data-duration="{sdur}" data-track-index="6" '
                         f'style="position:absolute;left:{(1080 - size) // 2}px;top:{top}px;width:{size}px;height:{size}px">'
                         f'<img src="assets/brand/{file}" alt="" style="width:{size}px;height:{size}px;image-rendering:pixelated" /></div>')
            script.append(f'tl.fromTo("#{sid}-s{index} img", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "steps(4)" }}, {start:.2f});')
    for index, (start, cdur, lines) in enumerate(scene["caps"]):
        cap_style = f' style="top:{scene["cap_top"]}px"' if "cap_top" in scene else ""
        parts.append(f'<div id="{sid}-c{index}" class="clip cap"{cap_style} data-start="{start}" data-duration="{cdur}" data-track-index="4">'
                     f'<p>{lines_html(lines)}</p></div>')
        script.append(f'tl.fromTo("#{sid}-c{index} p", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "steps(3)" }}, {start + 0.04:.2f});')
    script.append(f'window.__timelines["{sid}"] = tl;')
    return (f'<template>\n  <style>{STYLE}  </style>\n  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">\n    '
            + "\n    ".join(parts) + "\n  </div>\n  <script>\n    " + "\n    ".join(script) + "\n  </script>\n</template>\n")


def end_html(status):
    sid, d = END["id"], END["dur"]
    mug = status["brand"]["mug"]
    word = status["brand"]["wordmark"]
    mug_html = (f'<img src="{mug}" alt="" style="height:256px;image-rendering:pixelated" />' if mug
                else f'<div class="mug-fallback" aria-hidden="true"></div>')
    word_html = (f'<img src="{word}" alt="Bottoms Up" style="width:912px;image-rendering:pixelated" />' if word
                 else '<p class="word">BOTTOMS<br />UP</p>')
    return f"""<template>
  <style>{STYLE}
    #{sid}-mug {{ position: absolute; left: 0; right: 0; top: 330px; height: 300px; display: flex; justify-content: center; align-items: flex-end; }}
    .mug-fallback {{ width: 160px; height: 200px; background: {BEER}; border: 12px solid {OUTLINE}; box-shadow: 12px 12px 0 {OUTLINE};
      border-top: 48px solid {FOAM}; position: relative; }}
    .mug-fallback::after {{ content: ""; position: absolute; right: -76px; top: 24px; width: 48px; height: 88px; border: 16px solid {OUTLINE}; border-left: 0; }}
    #{sid}-word {{ position: absolute; left: 0; right: 0; top: 230px; text-align: center; }}
    #{sid}-word .word {{ font-family: "Press Start 2P"; font-size: 112px; line-height: 1.15; color: {BEER};
      text-shadow: 8px 8px 0 {OUTLINE}, -4px -4px 0 {OUTLINE}, 4px -4px 0 {OUTLINE}, -4px 4px 0 {OUTLINE}; }}
    #{sid}-for {{ position: absolute; left: 0; right: 0; top: 930px; text-align: center; color: {INK};
      font-family: "Press Start 2P"; font-size: 40px; }}
    #{sid}-coin {{ position: absolute; left: 0; right: 0; top: 1015px; text-align: center; color: {WATER};
      font-family: "Press Start 2P"; font-size: 32px; }}
    #{sid}-legal {{ position: absolute; left: 0; right: 0; top: 1095px; text-align: center; color: {INK}; opacity: 0.9;
      font-family: "Pixelify Sans"; font-weight: 400; font-size: 38px; line-height: 1.3; }}
    #{sid}-note {{ position: absolute; left: 0; right: 0; top: 1240px; text-align: center; color: {INK}; opacity: 0.6;
      font-family: "Pixelify Sans"; font-size: 28px; }}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <div id="{sid}-scan" class="clip scan" data-start="0" data-duration="{d}" data-track-index="1" data-layout-ignore></div>
    <div id="{sid}-word" class="clip" data-start="0.1" data-duration="{d - 0.1:.2f}" data-track-index="3"><div class="word-in">{word_html}</div></div>
    <div id="{sid}-for" class="clip" data-start="0.5" data-duration="{d - 0.5:.2f}" data-track-index="4"><p>for Even G2</p></div>
    <div id="{sid}-coin" class="clip" data-start="0.8" data-duration="{d - 0.8:.2f}" data-track-index="5"><p>WATER = 1UP</p></div>
    <div id="{sid}-legal" class="clip" data-start="0.6" data-duration="{d - 0.6:.2f}" data-track-index="6">
      <p>For fun. Drink responsibly. 18+.<br />Not affiliated with Even Realities.</p></div>
    <div id="{sid}-note" class="clip" data-start="0.8" data-duration="{d - 0.8:.2f}" data-track-index="7"><p>Lens display simulated.</p></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{sid}-word .word-in", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.35, ease: "steps(10)" }}, 0.1);
    tl.fromTo("#{sid}-for p", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "steps(2)" }}, 0.5);
    tl.fromTo("#{sid}-legal p", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "steps(2)" }}, 0.6);
    tl.fromTo("#{sid}-coin p", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05 }}, 0.8);
    for (let t = 1.5; t < {d - 0.1}; t += 0.6) {{ tl.set("#{sid}-coin p", {{ opacity: 0 }}, t); tl.set("#{sid}-coin p", {{ opacity: 1 }}, Math.min(t + 0.25, {d - 0.05})); }}
    tl.fromTo("#{sid}-note p", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, 0.8);
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


def index_html():
    hosts = [f'<div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
             f'data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="1" data-track-kind="graphics" '
             f'data-width="1080" data-height="1920"></div>' for s in SCENES + [END]]
    audio = [f'<audio id="{aid}" src="assets/audio/{file}" data-start="{start}" data-track-index="{10 + i}" data-volume="1"></audio>'
             for i, (aid, file, start) in enumerate(AUDIO)]
    return f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {NIGHT}; }}
      #root {{ width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      {chr(10).join('      ' + h for h in hosts).lstrip()}
      {chr(10).join('      ' + a for a in audio).lstrip()}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def check_storyboard():
    path = SCENES_DIR / "scenes.json"
    if not path.exists():
        return
    board = {b["id"]: b for b in json.loads(path.read_text()).get("storyboard", [])}
    for scene in SCENES + [END]:
        beat = board.get(scene["id"])
        if beat is None or abs(beat["start"] - scene["start"]) > 1e-6 or abs(beat["duration"] - scene["dur"]) > 1e-6:
            raise SystemExit(f"storyboard mismatch for {scene['id']}: scenes.json and build.py disagree")


def main():
    check_storyboard()
    status = stage_assets()
    out = HERE / "compositions"
    out.mkdir(exist_ok=True)
    for old in out.glob("b*.html"):
        old.unlink()
    for scene in SCENES:
        (out / f"{scene['id']}.html").write_text(scene_html(scene, status))
    (out / f"{END['id']}.html").write_text(end_html(status))
    (HERE / "index.html").write_text(index_html())
    print(json.dumps({"total_s": TOTAL, "beats": [(s["id"], s["start"], s["dur"]) for s in SCENES + [END]], **status}, indent=1))


if __name__ == "__main__":
    main()
