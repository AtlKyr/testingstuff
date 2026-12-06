import sys, math; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (40, 14, 52), (7, 2, 12)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(780), S(900), S(620), (190, 140, 255), 0.22))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255)
# big soap bubble with "AI" + small drifting bubbles
cx, cy, r = 790, 930, 210
for k in range(18):
    rr = r - k * 2
    g.ellipse([S(cx - rr), S(cy - rr), S(cx + rr), S(cy + rr)], outline=(200 + k * 3, 170 + k * 4, 255, 30 + k * 4), width=S(3))
g.ellipse([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], fill=(160, 220, 255, 46), outline=(255, 255, 255, 235), width=S(9))
g.arc([S(cx - r * 0.75), S(cy - r * 0.75), S(cx + r * 0.75), S(cy + r * 0.75)], 200, 255, fill=(255, 255, 255, 240), width=S(12))
g.ellipse([S(cx + 80), S(cy + 75), S(cx + 104), S(cy + 99)], fill=(255, 255, 255, 220))
for (bx, by, br) in ((560, 1120, 34), (980, 700, 26), (640, 760, 20), (1000, 1150, 40)):
    g.ellipse([S(bx - br), S(by - br), S(bx + br), S(by + br)], fill=(160, 220, 255, 40), outline=(255, 255, 255, 200), width=S(4))
cv.glow(G, (190, 160, 255), 26, 0.45)
cv.paste(G)
cv.title("AI", cx, cy - 40, 150, (255, 255, 255), (200, 230, 255), stroke=10, glow=0)
cv.title("SOLD?", cx, cy + 120, 60, (240, 62, 90), (200, 30, 60), stroke=6, glow=0)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #79", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("THEN CAME", 540, 400, 190, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.title("2024.", 540, 600, 240, (255, 255, 255), (230, 230, 255), rot=-4, stroke=12, glow_col=(160, 160, 255), glow=22)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "party", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("SELL OR HOLD?", 540, 1790, 130, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_79_kapak.png")
print("ok")
