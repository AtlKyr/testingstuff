import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os, random
import numpy as np
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (64, 10, 34), (6, 2, 10)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(760), S(930), S(620), (255, 210, 74), 0.18))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); RED = (240, 62, 90, 255); WHITE = (250, 250, 252, 255)
AN = os.path.expanduser("~/.fonts/anton-latin-400-normal.ttf")
random.seed(4)
for k in range(70):   # snow
    x, y, r = random.randint(0, W), random.randint(0, 1300), random.randint(3, 8)
    g.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=(232, 240, 255, 150))
# December calendar page with a big "?" (no data claim)
cx, cy = 790, 960
g.rounded_rectangle([S(cx - 190), S(cy - 210), S(cx + 190), S(cy + 210)], S(26), fill=WHITE, outline=INK, width=S(10))
g.rectangle([S(cx - 185), S(cy - 205), S(cx + 185), S(cy - 100)], fill=RED)
g.text((S(cx), S(cy - 152)), "DECEMBER", font=ImageFont.truetype(AN, S(66)), fill=WHITE, anchor="mm", stroke_width=S(4), stroke_fill=INK)
g.text((S(cx), S(cy + 70)), "?", font=ImageFont.truetype(AN, S(230)), fill=GOLD, anchor="mm", stroke_width=S(10), stroke_fill=INK)
cv.glow(G, (255, 210, 74), 22, 0.4)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #67", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("IT HID IN", 540, 340, 190, (255, 255, 255), (255, 225, 225), rot=-4, stroke=12, glow_col=(240, 62, 90), glow=22)
cv.title("SUMMER.", 540, 570, 210, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1195, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "party", None)
cv.sprite(roc, 270, 1240, spot=(255, 220, 200))
cv.title("BEST MONTH?", 540, 1790, 125, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_67_kapak.png")
print("ok")
