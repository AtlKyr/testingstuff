import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
import numpy as np
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (60, 26, 8), (8, 3, 2)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(540), S(900), S(760), (255, 176, 64), 0.18))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); OIL = (255, 176, 64, 255); WHT = (245, 245, 245, 255)
AN = os.path.expanduser("~/.fonts/anton-latin-400-normal.ttf")
# an oil drum (original drawing) with a sunrise "summer morning" glow and a falling oil line behind it
g.ellipse([S(640), S(700), S(1000), S(1060)], fill=(255, 170, 60, 70))
xs = np.linspace(80, 1000, 90); ys = 760 + (xs - 80) * 0.30 + 30 * np.sin(xs / 60)
g.line([(S(x), S(y)) for x, y in zip(xs, ys)], fill=(240, 62, 90, 255), width=S(10))
bx, by = 820, 930
g.rounded_rectangle([S(bx - 118), S(by - 158), S(bx + 118), S(by + 158)], S(32), fill=OIL)
g.rounded_rectangle([S(bx - 108), S(by - 148), S(bx + 108), S(by + 148)], S(28), fill=(43, 51, 64, 255))
for yy in (-85, 0, 85):
    g.rectangle([S(bx - 108), S(by + yy - 8), S(bx + 108), S(by + yy + 8)], fill=(74, 85, 102, 255))
g.text((S(bx), S(by + 40)), "OIL", font=ImageFont.truetype(AN, S(80)), fill=OIL, anchor="mm", stroke_width=S(6), stroke_fill=INK)
g.text((S(bx - 170), S(by - 210)), "?", font=ImageFont.truetype(AN, S(140)), fill=GOLD, anchor="mm", stroke_width=S(9), stroke_fill=INK)
cv.glow(G, (255, 176, 64), 26, 0.5)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #64", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("ONE MORNING", 540, 340, 175, (255, 255, 255), (255, 236, 200), rot=-4, stroke=12, glow_col=(255, 176, 64), glow=22)
cv.title("DID IT.", 540, 560, 190, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1195, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "fire", None)
cv.sprite(roc, 270, 1240, spot=(255, 220, 180))
cv.title("SELL STOCKS?", 540, 1790, 120, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_64_kapak.png")
print("ok")
