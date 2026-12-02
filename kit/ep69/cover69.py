import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (40, 14, 70), (4, 2, 10)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(760), S(950), S(620), (178, 107, 255), 0.22))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); VIO = (178, 107, 255, 255); GRN = (34, 229, 139, 255); GOLD = (255, 210, 74, 255)
# schematic volume bars + a rising line (no data claim)
x0 = 560
for k, h in enumerate((140, 220, 180, 300, 250, 380)):
    x = x0 + k * 72
    g.rounded_rectangle([S(x), S(1130 - h), S(x + 54), S(1130)], S(8), fill=VIO if k % 2 == 0 else GRN, outline=INK, width=S(6))
pts = [(560, 900), (640, 860), (720, 880), (800, 790), (880, 820), (960, 700), (1010, 650)]
g.line([(S(x), S(y)) for x, y in pts], fill=GOLD, width=S(14), joint="curve")
cv.glow(G, (178, 107, 255), 22, 0.45)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #69", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("HE WASN'T", 540, 330, 190, (255, 255, 255), (235, 225, 255), rot=-4, stroke=12, glow_col=(178, 107, 255), glow=22)
cv.title("THERE.", 470, 540, 200, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "grad", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("TRUST VOLUME?", 540, 1790, 120, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_69_kapak.png")
print("ok")
