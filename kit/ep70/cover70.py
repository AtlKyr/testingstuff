import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (70, 30, 6), (8, 3, 1)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(780), S(900), S(620), (247, 147, 26), 0.25))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); ORG = (247, 147, 26, 255); DORG = (200, 106, 5, 255); RED = (240, 62, 90, 255); WHITE = (255, 255, 255, 255)
# generic coin (no logo) falling through a dashed -10% line
cx, cy, r = 800, 900, 150
g.ellipse([S(cx - r - 12), S(cy - r - 12), S(cx + r + 12), S(cy + r + 12)], fill=WHITE)
g.ellipse([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], fill=ORG, outline=INK, width=S(8))
g.ellipse([S(cx - r * 0.78), S(cy - r * 0.78), S(cx + r * 0.78), S(cy + r * 0.78)], outline=DORG, width=S(12))
g.text((S(cx), S(cy + 6)), "BTC", font=font(ANTON, 120), fill=WHITE, anchor="mm", stroke_width=S(6), stroke_fill=INK)
for k in range(9):
    x = 560 + k * 56
    g.rectangle([S(x), S(1080), S(x + 34), S(1092)], fill=RED)
g.text((S(1040), S(1040)), "-10%", font=font(ANTON, 56), fill=RED, anchor="rm", stroke_width=S(4), stroke_fill=INK)
cv.glow(G, (247, 147, 26), 24, 0.5)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #70", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("IT BARELY", 540, 330, 190, (255, 255, 255), (255, 235, 210), rot=-4, stroke=12, glow_col=(247, 147, 26), glow=22)
cv.title("CROSSED.", 500, 540, 200, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "race", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("SELL STOCKS?", 540, 1790, 130, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_70_kapak.png")
print("ok")
