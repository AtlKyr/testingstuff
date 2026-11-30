import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import math, os
from coverlib import *
from PIL import ImageDraw
cv = Cover()
cv.paste(vgrad(S(W), S(H), (12, 30, 64), (2, 5, 14)).convert("RGBA"))
cv.paste(radial(S(W), S(H), S(820), S(860), S(520), (180, 200, 255), 0.20))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
INK = (20, 24, 28, 255); GOLD = (255, 210, 74, 255); GRN = (34, 229, 139, 255); RED = (240, 62, 90, 255); YEL = (255, 210, 74, 255)
AN = os.path.expanduser("~/.fonts/anton-latin-400-normal.ttf")
# moon
g.ellipse([S(700), S(700), S(940), S(940)], fill=(232, 228, 255, 255)); g.ellipse([S(760), S(670), S(1000), S(910)], fill=(0, 0, 0, 0))
M = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); md = ImageDraw.Draw(M)
md.ellipse([S(700), S(700), S(940), S(940)], fill=(232, 228, 255, 255)); md.ellipse([S(770), S(665), S(1010), S(905)], fill=(0, 0, 0, 0))
G = Image.new("RGBA", cv.im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(G)
# crescent: draw full moon then cut with background-colored circle via mask
moon = Image.new("L", cv.im.size, 0); mm = ImageDraw.Draw(moon)
mm.ellipse([S(700), S(700), S(940), S(940)], fill=255); mm.ellipse([S(775), S(660), S(1015), S(900)], fill=0)
G.paste(Image.new("RGBA", cv.im.size, (232, 228, 255, 255)), (0, 0), moon)
# fear gauge (needle in green = calm)
cx, cy, r = S(330), S(980), S(190)
g.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(12, 16, 28, 255), outline=INK, width=S(10))
for k, col in enumerate((GRN, YEL, RED)):
    g.arc([cx - S(150), cy - S(150), cx + S(150), cy + S(150)], 180 + k * 60, 180 + (k + 1) * 60, fill=col, width=S(40))
a = math.pi * 1.07
g.line([cx, cy, cx + math.cos(a) * S(150), cy + math.sin(a) * S(150)], fill=(255, 255, 255, 255), width=S(14))
g.ellipse([cx - S(20), cy - S(20), cx + S(20), cy + S(20)], fill=INK)
for k, (x, y, sz) in enumerate(((600, 1010, 70), (660, 940, 90), (735, 860, 110))):
    g.text((S(x), S(y)), "Z", font=ImageFont.truetype(AN, S(sz)), fill=(190, 210, 255, 255), anchor="mm", stroke_width=S(6), stroke_fill=INK)
cv.glow(G, (150, 180, 255), 26, 0.5)
cv.paste(G)
cv.bottom_fade(1250, alpha=0.95)
cv.stamp("CASE #62", 300, 150, 70, sub="STRATEGY AUTOPSY", rot=-4)
cv.title("A WHOLE YEAR", 540, 340, 170, (255, 255, 255), (220, 235, 255), rot=-4, stroke=12, glow_col=(90, 140, 255), glow=22)
cv.title("ASLEEP.", 540, 560, 210, (200, 225, 255), (120, 170, 255), rot=-4, stroke=13, glow_col=(90, 140, 255), glow=26)
cv.redacted("WINNER:", 470, 1195, 760, 116, rot=-3)
roc = rocco_sprite(19, "shock", "night", None)
cv.sprite(roc, 270, 1240, spot=(200, 215, 255))
cv.title("SELL THE CALM?", 540, 1790, 115, (255, 255, 255), (255, 214, 64), stroke=12, extrude=12, glow_col=(0, 0, 0), glow=22)
cv.save("StrategyAutopsy_62_kapak.png")
print("ok")
