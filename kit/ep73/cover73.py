import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (58, 10, 20), (8, 1, 4)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(800), S(960), S(620), (255, 77, 106), 0.24))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
RED = (240, 62, 90, 255); GOLDC = (255, 205, 60, 255); INK = (20, 24, 28, 255)
# alarm bell (original drawing)
cx, cy = 800, 960
g.pieslice([S(cx - 150), S(cy - 170), S(cx + 150), S(cy + 130)], 180, 360, fill=RED, outline=INK, width=S(10))
g.rectangle([S(cx - 150), S(cy - 20), S(cx + 150), S(cy + 70)], fill=RED, outline=INK, width=S(10))
g.rounded_rectangle([S(cx - 190), S(cy + 60), S(cx + 190), S(cy + 110)], radius=S(20), fill=RED, outline=INK, width=S(10))
g.ellipse([S(cx - 35), S(cy + 100), S(cx + 35), S(cy + 160)], fill=GOLDC, outline=INK, width=S(8))
for sg in (-1, 1):
    for r in (230, 290):
        g.arc([S(cx - r), S(cy - 40 - r), S(cx + r), S(cy - 40 + r)], 270 + sg * 30 - 14, 270 + sg * 30 + 14, fill=GOLDC, width=S(14))
cv.glow(G, (255, 77, 106), 26, 0.5)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #73", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("IT RANG", 540, 330, 210, (255, 255, 255), (255, 225, 230), rot=-4, stroke=12, glow_col=(255, 77, 106), glow=22)
cv.title("TOO LATE.", 530, 550, 200, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "fire", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("SELL ON THE ALARM?", 540, 1790, 104, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_73_kapak.png")
print("ok")
