"""YouTube channel banner (2560x1440) with Gus and friends.

    python channel/render_banner_chars.py     # character cut-outs (Blender), once
    python channel/make_banner.py [--name "GUS TOWN"] [--tag "every town has a weird rule"]

Writes channel/banner.png and channel/banner_preview.png (the banner with the phone/desktop safe areas marked).
Everything important sits inside the 1546x423 centre strip that YouTube shows on every device.
"""
import argparse
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
THUMBS = os.path.join(ROOT, "bounce", "out", "thumbs")
FONT = os.path.join(ROOT, "assets", "fonts", "Fredoka-var.ttf")
W, H = 2560, 1440
SAFE = (W // 2 - 773, H // 2 - 211, W // 2 + 773, H // 2 + 211)       # shows on phones, TVs and desktops
GROUND = SAFE[3] + 6                                                     # where everyone stands


def font(size, weight=b"Bold"):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def sky(img):
    d = ImageDraw.Draw(img)
    top, bot = (64, 156, 255), (178, 226, 255)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(top, bot, y / H))
    # sun burst behind the title
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rays)
    cx, cy = W // 2 + 120, H // 2 - 40
    for i in range(24):
        if i % 2:
            continue
        a0, a1 = i * 15, i * 15 + 15
        rd.pieslice([cx - 2200, cy - 2200, cx + 2200, cy + 2200], a0, a1, fill=(255, 255, 255, 34))
    img.alpha_composite(rays)
    # chunky clouds
    rnd = random.Random(4)
    cl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cl)
    for _ in range(9):
        x, y, s = rnd.randint(-100, W), rnd.randint(60, 520), rnd.randint(70, 130)
        for k in range(4):
            cd.rounded_rectangle([x + k * s * 0.7, y - (k % 2) * s * 0.35, x + k * s * 0.7 + s * 1.3,
                                  y + s * 0.8], radius=int(s * 0.3), fill=(255, 255, 255, 235))
    img.alpha_composite(cl)


def town(img):
    """Blocky Roblox-style houses and a school on the horizon, then a stud grass strip."""
    d = ImageDraw.Draw(img)
    rnd = random.Random(11)
    horizon = GROUND - 40
    x = -40
    walls = [(255, 214, 102), (255, 145, 120), (150, 214, 140), (250, 250, 250), (140, 190, 255), (255, 180, 220)]
    roofs = [(214, 60, 52), (90, 70, 160), (40, 120, 200), (230, 120, 30)]
    while x < W:
        w, h = rnd.randint(150, 260), rnd.randint(150, 280)
        if abs(x + w / 2 - W / 2) < 900:          # keep the centre calm behind the title
            h = int(h * 0.6)
        wall, roof = rnd.choice(walls), rnd.choice(roofs)
        d.rectangle([x, horizon - h, x + w, horizon], fill=wall, outline=(40, 40, 60), width=6)
        d.polygon([(x - 18, horizon - h), (x + w / 2, horizon - h - w * 0.45), (x + w + 18, horizon - h)],
                  fill=roof, outline=(40, 40, 60))
        for wx in range(int(x + 25), int(x + w - 50), 70):
            d.rectangle([wx, horizon - h + 30, wx + 40, horizon - h + 70], fill=(120, 200, 255),
                        outline=(40, 40, 60), width=4)
        x += w + rnd.randint(10, 60)
    # grass with Roblox studs
    d.rectangle([0, horizon, W, H], fill=(84, 186, 72))
    d.rectangle([0, horizon, W, horizon + 14], fill=(64, 150, 56))
    for sx in range(0, W, 64):
        for sy in range(horizon + 40, H, 64):
            d.ellipse([sx + 16, sy, sx + 48, sy + 18], fill=(98, 204, 86))
    # path to the front
    d.polygon([(W / 2 - 260, horizon + 14), (W / 2 + 260, horizon + 14), (W / 2 + 700, H), (W / 2 - 700, H)],
              fill=(214, 200, 170))


def place(img, name, height, cx, flip=False, shadow=True):
    p = os.path.join(THUMBS, name + "_full.png")
    ch = Image.open(p).convert("RGBA")
    ch = ch.crop(ch.getbbox())
    if flip:
        ch = ch.transpose(Image.FLIP_LEFT_RIGHT)
    s = height / ch.height
    ch = ch.resize((int(ch.width * s), height), Image.LANCZOS)
    x, y = int(cx - ch.width / 2), GROUND - height
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([cx - ch.width * 0.42, GROUND - 22, cx + ch.width * 0.42, GROUND + 22],
                                   fill=(0, 0, 0, 90))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    # white outline sticker effect so characters pop off the background
    a = ch.getchannel("A").filter(ImageFilter.MaxFilter(13))
    rim = Image.new("RGBA", ch.size, (255, 255, 255, 255))
    rim.putalpha(a)
    img.alpha_composite(rim, (x, y))
    img.alpha_composite(ch, (x, y))


def outlined(img, xy, text, f, fill, stroke=(25, 25, 45), sw=18, shadow=10, anchor="mm", rotate=0):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((xy[0] + shadow, xy[1] + shadow), text, font=f, fill=(0, 0, 0, 110), anchor=anchor,
           stroke_width=sw, stroke_fill=(0, 0, 0, 110))
    d.text(xy, text, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)
    if rotate:
        layer = layer.rotate(rotate, center=xy, resample=Image.BICUBIC)
    img.alpha_composite(layer)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="GUS TOWN")
    ap.add_argument("--tag", default="every town has a weird rule")
    a = ap.parse_args()

    img = Image.new("RGBA", (W, H))
    sky(img)
    town(img)
    # friends at the sides, Gus big on the left of the title
    place(img, "b_dad", 320, SAFE[2] - 95)
    place(img, "b_jax", 335, SAFE[2] - 240)
    place(img, "b_nora", 325, SAFE[2] - 385)
    place(img, "b_gus", 405, SAFE[0] + 185)

    cx, cy = W // 2 - 95, H // 2 - 55
    words = a.name.split()
    colors = [(255, 214, 51), (31, 214, 196), (255, 90, 110)]
    f = font(158)
    if len(words) == 2:
        w0 = f.getlength(words[0] + " ")
        total = f.getlength(a.name)
        x0 = cx - total / 2
        outlined(img, (x0, cy), words[0], f, colors[0], anchor="lm", rotate=2)
        outlined(img, (x0 + w0, cy), words[1], f, colors[1], anchor="lm", rotate=-2)
    else:
        outlined(img, (cx, cy), a.name, f, colors[0], rotate=1)
    outlined(img, (cx, cy + 122), a.tag, font(56, b"SemiBold"), (255, 255, 255), sw=10, shadow=6)

    out = os.path.join(HERE, "banner.png")
    img.convert("RGB").save(out)
    prev = img.copy()
    d = ImageDraw.Draw(prev)
    d.rectangle(SAFE, outline=(255, 0, 0, 255), width=6)
    d.rectangle([W // 2 - 1235, H // 2 - 211, W // 2 + 1235, H // 2 + 211], outline=(255, 160, 0, 255), width=4)
    prev.convert("RGB").resize((W // 2, H // 2), Image.LANCZOS).save(os.path.join(HERE, "banner_preview.jpg"),
                                                                     quality=85)
    print("banner ->", out)


if __name__ == "__main__":
    main()
