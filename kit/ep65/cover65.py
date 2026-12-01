import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
import numpy as np
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (22, 26, 70), (3, 4, 16)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(800), S(860), S(520), (255, 241, 184), 0.22))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); MOON = (255, 241, 184, 255); DARK = (42, 47, 74, 255)
AN = os.path.expanduser("~/.fonts/anton-latin-400-normal.ttf")
rng = np.random.default_rng(3)
for _ in range(90):
    x, y = rng.uniform(0, 1080), rng.uniform(0, 1150); r = rng.uniform(1.5, 4)
    g.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=(255, 255, 255, int(rng.uniform(90, 220))))
# a full moon and its "twin" new moon (original drawings)
cx, cy, r = 790, 860, 150
g.ellipse([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], fill=MOON)
for dx, dy, rr in ((-45, -40, 26), (40, 30, 20), (5, -80, 14), (-30, 60, 16)):
    g.ellipse([S(cx + dx - rr), S(cy + dy - rr), S(cx + dx + rr), S(cy + dy + rr)], fill=(225, 210, 160, 255))
nx, ny, nr = 420, 820, 80
g.ellipse([S(nx - nr), S(ny - nr), S(nx + nr), S(ny + nr)], fill=DARK, outline=MOON, width=S(5))
g.text((S(605), S(840)), "?", font=ImageFont.truetype(AN, S(150)), fill=GOLD, anchor="mm", stroke_width=S(9), stroke_fill=INK)
cv.glow(G, (255, 241, 184), 26, 0.5)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #65", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("HIS TWIN", 540, 340, 185, (255, 255, 255), (220, 235, 255), rot=-4, stroke=12, glow_col=(190, 170, 255), glow=22)
cv.title("FLIPPED IT.", 540, 560, 180, (255, 241, 184), (255, 170, 60), rot=-4, stroke=13, glow_col=(255, 200, 90), glow=26)
cv.redacted("WINNER:", 470, 1195, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "night", None)
cv.sprite(roc, 270, 1240, spot=(230, 220, 255))
cv.title("FOLLOW THE MOON?", 540, 1790, 108, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_65_kapak.png")
print("ok")
