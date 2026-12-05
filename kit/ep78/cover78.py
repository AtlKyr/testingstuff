import sys, math; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (44, 34, 10), (7, 5, 1)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(800), S(930), S(620), (255, 210, 63), 0.20))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLDC = (255, 210, 63, 255); GRN = (34, 229, 139, 255); RED = (240, 62, 90, 255)
# chart card with a curve, a zero line, a green buy dot and a redacted red sell marker
x0, y0, w, h = 560, 760, 440, 330
g.rounded_rectangle([S(x0), S(y0), S(x0 + w), S(y0 + h)], radius=S(20), fill=(12, 16, 28, 255), outline=INK, width=S(8))
yz = y0 + h / 2
for j in range(11):
    g.line([(S(x0 + 20 + j * 38), S(yz)), (S(x0 + 40 + j * 38), S(yz))], fill=(255, 255, 255, 140), width=S(4))
pts = [(x0 + 25 + k * (w - 50) / 59, yz - 110 * math.sin(k / 59 * 2 * math.pi * 1.1 + 2.2)) for k in range(60)]
g.line([(S(a), S(b)) for a, b in pts], fill=GOLDC, width=S(9))
bx, by = pts[24]; g.ellipse([S(bx - 14), S(by - 14), S(bx + 14), S(by + 14)], fill=GRN, outline=INK, width=S(4))
sx, sy = pts[47]; g.ellipse([S(sx - 14), S(sy - 14), S(sx + 14), S(sy + 14)], fill=RED, outline=INK, width=S(4))
cv.glow(G, (255, 210, 63), 22, 0.40)
cv.paste(G)
cv.title("SELL?", sx + 20, sy - 50, 44, (240, 62, 90), (200, 30, 60), stroke=5, glow=0)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #78", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("12 YEARS OF", 540, 400, 180, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.title("SILENCE.", 540, 600, 220, (255, 255, 255), (230, 230, 255), rot=-4, stroke=12, glow_col=(160, 160, 255), glow=22)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "lab", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("TRUST OR HOLD?", 540, 1790, 122, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_78_kapak.png")
print("ok")
