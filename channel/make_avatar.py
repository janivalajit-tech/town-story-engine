"""Channel profile picture (800x800, shown as a circle): Gus close-up on a sunburst. -> channel/profile.png"""
import os
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(os.path.dirname(HERE), "bounce", "out", "thumbs", "b_gus_close.png")
S = 800
img = Image.new("RGBA", (S, S), (255, 200, 40, 255))
rays = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(rays)
for i in range(0, 24, 2):
    d.pieslice([-400, -400, 1200, 1200], i * 15, i * 15 + 15, fill=(255, 255, 255, 40))
img.alpha_composite(rays)
ch = Image.open(src).convert("RGBA")
ch = ch.crop(ch.getbbox())
s = 760 / ch.height
ch = ch.resize((int(ch.width * s), 760), Image.LANCZOS)
rim = Image.new("RGBA", ch.size, (255, 255, 255, 255))
rim.putalpha(ch.getchannel("A").filter(ImageFilter.MaxFilter(15)))
x = (S - ch.width) // 2
img.alpha_composite(rim, (x, S - 760 + 40))
img.alpha_composite(ch, (x, S - 760 + 40))
img.convert("RGB").save(os.path.join(HERE, "profile.png"))
m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse([0, 0, S, S], fill=255)
c = Image.new("RGBA", (S, S), (0, 0, 0, 0)); c.paste(img, mask=m)
c.resize((400, 400), Image.LANCZOS).save(os.path.join(HERE, "profile_circle_preview.png"))
print("profile ->", os.path.join(HERE, "profile.png"))
