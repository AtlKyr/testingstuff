import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (10, 30, 60), (2, 5, 12)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(780), S(950), S(620), (255, 210, 63), 0.20))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
GOLDC = (255, 210, 63, 255); ORG = (255, 122, 46, 255); INK = (20, 24, 28, 255)
# promise curve (dashed) and a real path that sags under it, then touches it (schematic)
pts = [(520 + i * 25, 1120 - (1.1 ** (i * 0.95) - 1) * 26) for i in range(22)]
for k in range(0, len(pts) - 1, 2):
    g.line([(S(pts[k][0]), S(pts[k][1])), (S(pts[k + 1][0]), S(pts[k + 1][1]))], fill=GOLDC, width=S(12))
real = [(520, 1120), (580, 1112), (640, 1128), (690, 1165), (740, 1155), (800, 1140), (860, 1112), (920, 1072), (980, 1022), (1045, 972)]
g.line([(S(x), S(y)) for x, y in real], fill=ORG, width=S(13), joint="curve")
g.ellipse([S(1015), S(942), S(1075), S(1002)], outline=GOLDC, width=S(8))
cv.glow(G, (255, 210, 63), 22, 0.45)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #74", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("IT FINALLY", 540, 330, 190, (255, 255, 255), (220, 235, 255), rot=-4, stroke=12, glow_col=(255, 210, 63), glow=22)
cv.title("HAPPENED.", 530, 540, 200, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "grad", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("DID IT CATCH UP?", 540, 1790, 112, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_74_kapak.png")
print("ok")
