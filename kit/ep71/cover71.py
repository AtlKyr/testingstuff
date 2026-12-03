import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (8, 44, 56), (1, 6, 10)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(780), S(950), S(620), (94, 230, 208), 0.22))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255)
cx, cy, r = 790, 1040, 200
g.pieslice([S(cx - r - 14), S(cy - r - 14), S(cx + r + 14), S(cy + r + 14)], 180, 360, fill=(12, 16, 28, 255), outline=INK, width=S(10))
for k, col in enumerate(((34, 229, 139, 255), (255, 210, 74, 255), (240, 62, 90, 255))):
    g.arc([S(cx - r + 20), S(cy - r + 20), S(cx + r - 20), S(cy + r - 20)], 180 + k * 60, 180 + (k + 1) * 60, fill=col, width=S(40))
ang = math.pi + math.pi * 0.22
g.line([(S(cx), S(cy)), (S(cx + math.cos(ang) * (r - 40)), S(cy + math.sin(ang) * (r - 40)))], fill=(255, 255, 255, 255), width=S(16))
g.ellipse([S(cx - 24), S(cy - 24), S(cx + 24), S(cy + 24)], fill=INK)
g.text((S(cx), S(cy + 60)), "FEAR", font=font(ANTON, 60), fill=(255, 255, 255, 255), anchor="mm", stroke_width=S(4), stroke_fill=INK)
cv.glow(G, (94, 230, 208), 22, 0.45)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #71", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("HE WAITED", 540, 330, 190, (255, 255, 255), (220, 250, 245), rot=-4, stroke=12, glow_col=(94, 230, 208), glow=22)
cv.title("15 MONTHS.", 500, 540, 190, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "party", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("PANIC OR CALM?", 540, 1790, 120, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_71_kapak.png")
print("ok")
