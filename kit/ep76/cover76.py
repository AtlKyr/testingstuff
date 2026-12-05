import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (50, 14, 20), (8, 3, 5)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(800), S(930), S(620), (255, 90, 90), 0.20))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); RED = (240, 62, 90, 255); PAPER = (244, 238, 223, 255); GREY = (154, 144, 128, 255)
# jobs report sheet (schematic prop)
x0, y0 = 660, 790
g.rounded_rectangle([S(x0), S(y0), S(x0 + 300), S(y0 + 380)], radius=S(14), fill=PAPER, outline=INK, width=S(8))
g.rectangle([S(x0), S(y0), S(x0 + 300), S(y0 + 62)], fill=INK)
for j in range(4):
    g.rectangle([S(x0 + 35), S(y0 + 90 + j * 26), S(x0 + (265 if j % 2 else 225)), S(y0 + 99 + j * 26)], fill=GREY)
ax, ay = x0 + 150, y0 + 330
g.polygon([(S(ax), S(ay + 40)), (S(ax - 60), S(ay - 25)), (S(ax - 24), S(ay - 25)), (S(ax - 24), S(ay - 95)), (S(ax + 24), S(ay - 95)),
           (S(ax + 24), S(ay - 25)), (S(ax + 60), S(ay - 25))], fill=RED, outline=INK)
cv.glow(G, (255, 90, 90), 22, 0.45)
cv.paste(G)
cv.title("JOBS REPORT", x0 + 150, y0 + 34, 34, (255, 255, 255), (255, 255, 255), stroke=0, glow=0)
cv.title("-??,???,???", x0 + 150, y0 + 220, 46, (240, 62, 90), (200, 30, 60), stroke=4, glow=0)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #76", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("THEN IT", 540, 400, 210, (255, 255, 255), (255, 220, 220), rot=-4, stroke=13, glow_col=(255, 90, 90), glow=24)
cv.title("GOT WORSE.", 540, 600, 200, (255, 236, 160), (255, 120, 60), rot=-4, stroke=13, glow_col=(255, 120, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "doctor", None)
cv.sprite(roc, 280, 1290, spot=(255, 220, 200))
cv.title("BAD NEWS OR BOOM?", 540, 1790, 112, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_76_kapak.png")
print("ok")
