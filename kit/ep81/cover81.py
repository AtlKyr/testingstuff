import sys, math; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (58, 24, 42), (6, 3, 10)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(780), S(900), S(620), (255, 140, 80), 0.22))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
RED = (240, 62, 90, 255); RIM = (190, 170, 240, 255); BLK = (10, 10, 14, 255)
def crow(cx, cy, s):
    for col, k in ((RIM, 1.14), (BLK, 1.0)):
        g.ellipse([S(cx - 46 * s * k), S(cy - 28 * s * k), S(cx + 46 * s * k), S(cy + 28 * s * k)], fill=col)
        g.ellipse([S(cx + 18 * s - 22 * s * k), S(cy - 26 * s - 22 * s * k), S(cx + 18 * s + 22 * s * k), S(cy - 26 * s + 22 * s * k)], fill=col)
        g.polygon([(S(cx - 40 * s), S(cy)), (S(cx - 84 * s * k), S(cy - 14 * s)), (S(cx - 78 * s * k), S(cy + 16 * s))], fill=col)
        g.polygon([(S(cx - 8 * s), S(cy - 6 * s)), (S(cx - 34 * s * k), S(cy - 70 * s * k)), (S(cx + 16 * s), S(cy - 14 * s))], fill=col)
    g.polygon([(S(cx + 36 * s), S(cy - 30 * s)), (S(cx + 64 * s), S(cy - 22 * s)), (S(cx + 36 * s), S(cy - 16 * s))], fill=(255, 210, 63, 255))
    g.ellipse([S(cx + 20 * s), S(cy - 34 * s), S(cx + 30 * s), S(cy - 24 * s)], fill=(255, 255, 255, 255))
for j in range(3):
    x = 620 + j * 140; yb = 820 + j * 80
    g.rectangle([S(x + 30), S(yb - 30), S(x + 40), S(yb + 175)], fill=RED)
    g.rectangle([S(x), S(yb), S(x + 70), S(yb + 145)], fill=RED, outline=(20, 24, 28, 255), width=S(5))
    crow(x + 38, yb - 50, 0.85)
cv.glow(G, (255, 120, 120), 24, 0.40)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #81", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("14 YEARS.", 540, 400, 200, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.title("THEN JUNE.", 540, 610, 200, (255, 255, 255), (230, 230, 255), rot=-4, stroke=12, glow_col=(160, 160, 255), glow=22)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "detective", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("FOLLOW OR HOLD?", 540, 1790, 120, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_81_kapak.png")
print("ok")
