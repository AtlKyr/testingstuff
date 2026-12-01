import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
import numpy as np
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (58, 12, 26), (5, 2, 8)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(560), S(880), S(700), (255, 210, 74), 0.16))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); GRN = (34, 229, 139, 255); RED = (240, 62, 90, 255)
AN = os.path.expanduser("~/.fonts/anton-latin-400-normal.ttf")
# schematic gap: yesterday's green candle, dashed close line, today's red candle opening below (no real data claims)
def cand(x, top, bot, col):
    g.rectangle([S(x - 6), S(top - 50), S(x + 6), S(bot + 50)], fill=INK)
    g.rounded_rectangle([S(x - 62), S(top), S(x + 62), S(bot)], S(12), fill=col, outline=INK, width=S(8))
cand(330, 760, 1010, GRN)
for xx in range(250, 960, 44):
    g.rectangle([S(xx), S(752), S(xx + 26), S(764)], fill=GOLD)
cand(700, 880, 1080, RED)
g.rectangle([S(540), S(760), S(548), S(880)], fill=(255, 255, 255, 200))
g.text((S(840), S(830)), "?", font=ImageFont.truetype(AN, S(160)), fill=GOLD, anchor="mm", stroke_width=S(9), stroke_fill=INK)
cv.glow(G, (255, 210, 74), 22, 0.45)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #66", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("ONE NUMBER", 540, 340, 180, (255, 255, 255), (255, 225, 225), rot=-4, stroke=12, glow_col=(240, 62, 90), glow=22)
cv.title("BUSTS IT.", 540, 560, 190, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1195, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "race", None)
cv.sprite(roc, 270, 1240, spot=(255, 220, 200))
cv.title("TRADE THE GAP?", 540, 1790, 115, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_66_kapak.png")
print("ok")
