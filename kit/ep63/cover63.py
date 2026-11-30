import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
import numpy as np
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (36, 18, 70), (5, 3, 12)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(540), S(900), S(760), (176, 124, 255), 0.18))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); VIO = (176, 124, 255, 255); WHT = (245, 245, 245, 255)
AN = os.path.expanduser("~/.fonts/anton-latin-400-normal.ttf")
# schematic channel: rising band + price line wiggling, stopping at the gold middle line (no real data claims)
xs = np.linspace(110, 970, 120)
mid = 1060 - (xs - 110) * 0.28
g.polygon([(S(x), S(y - 90)) for x, y in zip(xs, mid)] + [(S(x), S(y + 90)) for x, y in zip(xs[::-1], mid[::-1])], fill=(176, 124, 255, 60))
g.line([(S(x), S(y - 90)) for x, y in zip(xs, mid)], fill=VIO, width=S(8)); g.line([(S(x), S(y + 90)) for x, y in zip(xs, mid)], fill=VIO, width=S(8))
for k in range(0, 118, 4):
    g.line([(S(xs[k]), S(mid[k])), (S(xs[k + 2]), S(mid[k + 2]))], fill=GOLD, width=S(7))
pr = mid + 60 * np.sin(xs / 55) + 25 * np.sin(xs / 17)
g.line([(S(x), S(y)) for x, y in zip(xs, pr)], fill=WHT, width=S(9))
g.text((S(220), S(820)), "?", font=ImageFont.truetype(AN, S(150)), fill=GOLD, anchor="mm", stroke_width=S(9), stroke_fill=INK)
cv.glow(G, (176, 124, 255), 26, 0.5)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #63", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("HE WAS THERE.", 540, 340, 170, (255, 255, 255), (220, 235, 255), rot=-4, stroke=12, glow_col=(176, 124, 255), glow=22)
cv.title("HE MISSED IT.", 540, 560, 170, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1195, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "fire", None)
cv.sprite(roc, 270, 1240, spot=(230, 210, 255))
cv.title("RIDE THE CHANNEL?", 540, 1790, 105, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_63_kapak.png")
print("ok")
