import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (14, 22, 56), (2, 4, 12)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(800), S(930), S(620), (255, 210, 63), 0.18))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); MAR = (232, 228, 218, 255); RED = (240, 62, 90, 255)
# generic columned building
cx, cy = 790, 940
g.polygon([(S(cx - 200), S(cy - 110)), (S(cx), S(cy - 200)), (S(cx + 200), S(cy - 110))], fill=MAR, outline=INK, width=S(8))
g.rectangle([S(cx - 210), S(cy - 110), S(cx + 210), S(cy - 80)], fill=MAR, outline=INK, width=S(6))
for k in range(5):
    x = cx - 165 + k * 82
    g.rectangle([S(x - 18), S(cy - 72), S(x + 18), S(cy + 90)], fill=MAR, outline=INK, width=S(5))
g.rectangle([S(cx - 230), S(cy + 92), S(cx + 230), S(cy + 128)], fill=MAR, outline=INK, width=S(6))
# calendar page with redacted day
px_, py_ = 600, 1040
g.rounded_rectangle([S(px_ - 110), S(py_ - 100), S(px_ + 110), S(py_ + 120)], radius=S(16), fill=(255, 255, 255, 255), outline=INK, width=S(8))
g.rectangle([S(px_ - 110), S(py_ - 100), S(px_ + 110), S(py_ - 40)], fill=RED, outline=INK, width=S(6))
cv.glow(G, (255, 210, 63), 22, 0.40)
cv.paste(G)
cv.title("FED", cx, cy - 135, 64, (20, 24, 28), (20, 24, 28), stroke=0, glow=0)
cv.title("SEPT", px_, py_ - 56, 40, (255, 255, 255), (255, 255, 255), stroke=0, glow=0)
cv.title("??", px_, py_ + 50, 110, (20, 24, 28), (20, 24, 28), stroke=0, glow=0)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #77", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("3 WEEKS", 540, 400, 220, (255, 236, 160), (255, 150, 60), rot=-4, stroke=13, glow_col=(255, 150, 60), glow=26)
cv.title("LATER.", 540, 610, 210, (255, 255, 255), (220, 230, 255), rot=-4, stroke=12, glow_col=(120, 160, 255), glow=22)
cv.redacted("WINNER:", 470, 1240, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "detective", None)
cv.sprite(roc, 270, 1290, spot=(255, 220, 200))
cv.title("OBEY OR IGNORE?", 540, 1790, 118, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_77_kapak.png")
print("ok")
