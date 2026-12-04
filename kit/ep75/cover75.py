import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (10, 44, 50), (2, 7, 9)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(790), S(960), S(620), (138, 245, 192), 0.20))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GRN = (34, 229, 139, 255); WHITE = (255, 255, 255, 255); SIL = (201, 206, 214, 255)
# yesterday candle + dashed pivot lines (schematic)
g.line([(S(620), S(820)), (S(620), S(1120))], fill=WHITE, width=S(8))
g.rectangle([S(585), S(880), S(655), S(990)], fill=(240, 62, 90, 255), outline=INK, width=S(6))
for k, (y, col) in enumerate(((860, (160, 166, 176, 255)), (960, (255, 210, 63, 255)), (1060, GRN))):
    for j in range(8):
        g.line([(S(700 + j * 45), S(y)), (S(725 + j * 45), S(y))], fill=col, width=S(9))
# coin with ?
cx, cy = 870, 760
g.ellipse([S(cx - 95), S(cy - 95), S(cx + 95), S(cy + 95)], fill=SIL, outline=INK, width=S(10))
g.ellipse([S(cx - 70), S(cy - 70), S(cx + 70), S(cy + 70)], outline=(168, 174, 184, 255), width=S(6))
cv.glow(G, (138, 245, 192), 22, 0.45)
cv.paste(G)
cv.title("?", cx, cy - 10, 140, (20, 24, 28), (20, 24, 28), stroke=0, glow=0)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #75", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("4,412", 560, 400, 230, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.title("TIMES.", 540, 610, 190, (255, 255, 255), (220, 255, 240), rot=-4, stroke=12, glow_col=(138, 245, 192), glow=22)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "race", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("PROFIT OR LOSS?", 540, 1790, 118, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_75_kapak.png")
print("ok")
