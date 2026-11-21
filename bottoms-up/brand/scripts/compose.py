"""Composes the brand images that need type: apple-touch-icon, og.png and the
preview.png contact sheet. Run after build.mjs (it reads the 1x sprite and logo
PNGs). Usage: python3 brand/scripts/compose.py

Everything is placed on whole pixels and scaled with nearest neighbour; text is
drawn with antialiasing off (fontmode "1") at multiples of 8 px for Press Start 2P,
so every edge stays hard.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BRAND = Path(__file__).resolve().parent.parent

NIGHT = (13, 11, 30, 255)
CABINET = (26, 22, 56, 255)
INK = (244, 241, 222, 255)
BEER = (255, 176, 0, 255)
FOAM = (255, 243, 196, 255)
WATER = (41, 211, 255, 255)
HOT = (255, 61, 139, 255)
LENS = (61, 255, 110, 255)
BLACK = (0, 0, 0, 255)

PALETTE = [
    ("night", "#0d0b1e", NIGHT),
    ("cabinet", "#1a1638", CABINET),
    ("ink", "#f4f1de", INK),
    ("beer", "#ffb000", BEER),
    ("foam", "#fff3c4", FOAM),
    ("water", "#29d3ff", WATER),
    ("hot", "#ff3d8b", HOT),
    ("lens", "#3dff6e", LENS),
    ("outline", "#000000", BLACK),
]

SPRITES = [
    "mug-4", "mug-3", "mug-2", "mug-1", "mug-0", "water", "heart", "trophy",
    "coin", "crown", "wine", "shot", "cocktail", "glasses", "head-level", "head-tilt",
]

TAGLINE = "Every round counts. Water is the 1UP."


def font(name, size):
    files = {
        "display": "press-start-2p-latin-400-normal.woff2",
        "body": "pixelify-sans-latin-400-normal.woff2",
        "body-bold": "pixelify-sans-latin-700-normal.woff2",
    }
    return ImageFont.truetype(str(BRAND / "fonts" / files[name]), size)


def art(rel, scale):
    img = Image.open(BRAND / rel).convert("RGBA")
    return img.resize((img.width * scale, img.height * scale), Image.NEAREST)


def draw_for(img):
    d = ImageDraw.Draw(img)
    d.fontmode = "1"  # no antialiasing: hard pixel edges
    return d


def text(d, xy, s, f, fill, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def shadow_text(d, xy, s, f, fill, off=4, anchor="la"):
    x, y = xy
    d.text((x + off, y + off), s, font=f, fill=BLACK, anchor=anchor)
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def scanlines(img, alpha=72):
    """Hard 2 px on, 2 px off rows: the only gradient-like effect the brand allows."""
    over = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    for y in range(2, img.height, 4):
        d.rectangle([0, y, img.width, y + 1], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(img, over)


def pixel_box(d, box, fill, border=8, shadow=8):
    x0, y0, x1, y1 = box
    d.rectangle([x0 + shadow, y0 + shadow, x1 + shadow, y1 + shadow], fill=BLACK)
    d.rectangle([x0, y0, x1, y1], fill=BLACK)
    d.rectangle([x0 + border, y0 + border, x1 - border, y1 - border], fill=fill)


def apple_touch_icon():
    img = Image.new("RGBA", (180, 180), NIGHT)
    mug = art("sprites/mug-4.png", 10)  # 160 x 160
    img.alpha_composite(mug, (10, 10))
    img.convert("RGB").save(BRAND / "apple-touch-icon.png")


def og():
    w, h = 1200, 630
    img = Image.new("RGBA", (w, h), NIGHT)
    d = draw_for(img)
    pixel_box(d, (24, 24, w - 33, h - 33), CABINET)
    small = font("display", 16)
    text(d, (64, 64), "1UP", small, WATER)
    text(d, (w - 64, 64), "HIGH SCORE 4.21S", small, HOT, anchor="ra")

    logo = art("logo/wordmark-line.png", 12)
    lx = (w - logo.width) // 2
    img.alpha_composite(logo, (lx, 132))

    tag = font("display", 24)
    shadow_text(d, (w // 2, 380), TAGLINE.upper(), tag, INK, anchor="ma")

    row = ["mug-4", "water", "heart", "trophy", "crown", "coin"]
    scale = 6
    gap = 32
    total = len(row) * 16 * scale + (len(row) - 1) * gap
    x = (w - total) // 2
    for name in row:
        img.alpha_composite(art(f"sprites/{name}.png", scale), (x, 440))
        x += 16 * scale + gap

    img = scanlines(img)
    img.convert("RGB").save(BRAND / "og.png")


def preview():
    w = 1600
    img = Image.new("RGBA", (w, 2000), NIGHT)
    d = draw_for(img)
    h1 = font("display", 24)
    h2 = font("display", 16)
    lab = font("display", 8)
    body = font("body", 18)

    text(d, (48, 40), "BOTTOMS UP / BRAND KIT", h1, BEER)
    text(d, (48, 80), "Everything drawn by code: brand/scripts/build.mjs + compose.py", body, INK)

    # Logos, transparent versions on night and on cabinet.
    y = 136
    text(d, (48, y), "LOGO", h2, INK)
    y += 32
    stacked = art("logo/wordmark-stacked.png", 6)
    img.alpha_composite(stacked, (48, y))
    line = art("logo/wordmark-line.png", 6)
    lx = 48 + stacked.width + 64
    img.alpha_composite(line, (lx, y))
    d.rectangle([lx, y + line.height + 32, lx + line.width + 47, y + line.height + 32 + line.height + 47], fill=CABINET)
    img.alpha_composite(line, (lx + 24, y + line.height + 56))
    y += stacked.height + 48

    # Sprites at 6x with labels.
    text(d, (48, y), "SPRITES (1X GRID, SHOWN AT 6X)", h2, INK)
    y += 32
    x = 48
    row_h = 0
    for name in SPRITES:
        sp = art(f"sprites/{name}.png", 6)
        if x + sp.width > w - 48:
            x = 48
            y += row_h + 40
            row_h = 0
        img.alpha_composite(sp, (x, y))
        text(d, (x, y + sp.height + 8), name.upper(), lab, INK)
        x += sp.width + 40
        row_h = max(row_h, sp.height)
    y += row_h + 48

    # Same sprites on cabinet and on ink, to check the outline reads on both.
    text(d, (48, y), "ON CABINET AND ON INK (3X)", h2, INK)
    y += 32
    for bg in (CABINET, INK):
        d.rectangle([48, y, w - 48, y + 3 * 24 + 15], fill=bg)
        x = 64
        for name in SPRITES:
            sp = art(f"sprites/{name}.png", 3)
            img.alpha_composite(sp, (x, y + 8 + (72 - sp.height) // 2))
            x += sp.width + 24
        y += 3 * 24 + 16 + 8
    y += 40

    # Palette.
    text(d, (48, y), "PALETTE", h2, INK)
    y += 32
    sw = 160
    for i, (name, hexv, rgba) in enumerate(PALETTE):
        x = 48 + i * (sw + 8)
        d.rectangle([x, y, x + sw - 1, y + 79], fill=BLACK)
        d.rectangle([x + 4, y + 4, x + sw - 5, y + 75], fill=rgba)
        text(d, (x, y + 92), name.upper(), lab, INK)
        text(d, (x, y + 108), hexv, lab, INK)
    y += 140

    # Fonts.
    text(d, (48, y), "TYPE", h2, INK)
    y += 40
    shadow_text(d, (48, y), "PRESS START 2P: INSERT COIN 0123456789", font("display", 24), BEER)
    y += 48
    text(d, (48, y), "HIGH SCORE  1UP  GAME OVER  PLAYER 1", font("display", 16), HOT)
    y += 40
    text(d, (48, y), "Pixelify Sans 18: Drink water between rounds. The promille number is a rough guess.", body, INK)
    y += 32
    text(d, (48, y), "Pixelify Sans Bold: Bottoms Up is a joke app made for fun.", font("body-bold", 18), INK)
    y += 32
    lens_box = (48, y + 8, 48 + 560, y + 8 + 64)
    d.rectangle(lens_box, fill=BLACK)
    text(d, (64, y + 32), "LENS: 3 H2O  NEXT: SAM", font("display", 16), LENS)
    y += 120

    img = img.crop((0, 0, w, y))
    img.convert("RGB").save(BRAND / "preview.png")


if __name__ == "__main__":
    apple_touch_icon()
    og()
    preview()
    print("composed")
