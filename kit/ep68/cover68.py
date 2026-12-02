import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (8, 44, 40), (2, 6, 8)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(760), S(930), S(620), (255, 210, 74), 0.18))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); RED = (240, 62, 90, 255); WHITE = (250, 250, 252, 255); GRN = (34, 229, 139, 255)
cx, cy = 790, 960
for k, col in enumerate((WHITE, RED, WHITE, RED, GOLD)):
    r = 200 - k * 40
    g.ellipse([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], fill=col, outline=INK, width=S(8))
# arrow in the bullseye
ang = -0.75; L = 230
x1, y1 = cx + math.cos(ang) * L, cy + math.sin(ang) * L
g.line([S(cx), S(cy), S(x1), S(y1)], fill=(139, 90, 43, 255), width=S(18))
g.polygon([(S(x1), S(y1)), (S(x1 + 40), S(y1 - 50)), (S(x1 + 70), S(y1 - 10)), (S(x1 + 30), S(y1 + 40))], fill=GRN, outline=INK)
cv.glow(G, (255, 210, 74), 22, 0.4)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #68", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("ONE UNLUCKY", 540, 340, 170, (255, 255, 255), (255, 225, 225), rot=-4, stroke=12, glow_col=(240, 62, 90), glow=22)
cv.title("DAY.", 540, 560, 230, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "race", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("WORTH IT?", 540, 1790, 140, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_68_kapak.png")
print("ok")
