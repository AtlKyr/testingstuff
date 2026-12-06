# ================================================================ Autopsy #24 scenes (sell when the fear gauge spikes?)
HCOL = (0x4F, 0xC3, 0xF7)    # BUY & HOLD
PCOL = (0xFF, 0x6B, 0x3D)    # PANIC SELLER
GOLD = (0xFF, 0xD2, 0x4A)
REDC = (0xF0, 0x3E, 0x5A)
GRNC = (0x22, 0xE5, 0x8B)
BG0, BG1 = (0x1C, 0x10, 0x3A), (0x05, 0x03, 0x10)
RBOX = (110, 620, 860, 320)
LCOL = (0xFF, 0xA8, 0x1E)    # THE 200-DAY LINE rule
STAMP_OR, STAMP_GR = (0xD0, 0x50, 0x00), (0x0B, 0x8A, 0x4C)


def candle(ctx, x, y, w, h, col, a=1.0, wick=40):
    rect(ctx, x + w / 2 - 4, y - wick, 8, h + 2 * wick, C["ink"], a)
    card(ctx, x, y, w, h, col, a, 8, shadow=False, border=C["ink"])


def arrow_up(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path()
    ctx.move_to(0, -90); ctx.line_to(70, -10); ctx.line_to(28, -10); ctx.line_to(28, 80); ctx.line_to(-28, 80); ctx.line_to(-28, -10)
    ctx.line_to(-70, -10); ctx.close_path(); ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(7); ctx.stroke(); ctx.restore()


def arrow_down(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi); arrow_up(ctx, 0, 0, s, col, a); ctx.restore()


def sticker(ctx, t, t0, t1, kind, y=1085):
    """comment prompt sticker (visual only). kind: 'guess' or 'right'. Captions sit at ~1240."""
    if not (t0 - 0.01 <= t <= t1):
        return
    p = back(prog(t, t0, 0.35)) * (1 - ease(prog(t, t1 - 0.25, 0.25)))
    if p <= 0:
        return
    wob = 1 + 0.03 * math.sin(t * 9)
    ctx.save(); ctx.translate(W / 2, y); ctx.rotate(-0.035); ctx.scale(max(p * wob, 1e-3), max(p * wob, 1e-3))
    if kind == "guess":
        card(ctx, -440, -62, 880, 124, GOLD, 1, 26, border=C["ink"])
        text(ctx, "COMMENT YOUR GUESS", -395, 22, 58, C["ink"], 1, HEAD, True, "left")
        bob = math.sin(t * 10) * 8
        ctx.save(); ctx.translate(205, bob); arrow_down(ctx, 0, 0, 0.36, C["red"]); ctx.restore()
        card(ctx, 255, -42, 160, 84, C["ink"], 1, 18, shadow=False)
        text(ctx, "A or B?", 335, 16, 40, C["white"], 1, HEAD, True, "center")
    else:
        card(ctx, -470, -62, 940, 124, C["white"], 1, 26, border=C["ink"])
        text(ctx, "WERE YOU RIGHT?", -430, 22, 54, C["ink"], 1, HEAD, True, "left")
        card(ctx, 30, -40, 70, 80, GRNC, 1, 14, shadow=False, border=C["ink"]); check(ctx, 46, 2, 38, C["ink"], 1, 10)
        text(ctx, "/", 122, 22, 50, C["ink"], 1, HEAD, True, "center")
        card(ctx, 145, -40, 70, 80, C["red"], 1, 14, shadow=False, border=C["ink"]); xmark(ctx, 180, 0, 18, C["white"], 9)
        text(ctx, "IN THE", 330, -6, 30, C["ink"], 1, TAGF, False, "center")
        text(ctx, "COMMENTS", 330, 30, 34, C["ink"], 1, TAGF, False, "center")
    ctx.restore()


def race_idx(t, pts):
    if t <= pts[0][0]:
        return max(1, pts[0][1])
    for (a, ia), (b, ib) in zip(pts, pts[1:]):
        if t <= b:
            return int(ia + (ib - ia) * ease_io((t - a) / max(1e-3, b - a)))
    return pts[-1][1]


def hourglass(ctx, cx, cy, s, t):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.sin(t * 1.5) * 0.15)
    ctx.scale(s, s)
    rect(ctx, -90, -150, 180, 20, (0x8B, 0x5A, 0x2B)); rect(ctx, -90, 130, 180, 20, (0x8B, 0x5A, 0x2B))
    for sgn in (-1, 1):
        ctx.new_path(); ctx.move_to(-70, sgn * 130); ctx.line_to(70, sgn * 130); ctx.line_to(8, 0); ctx.line_to(-8, 0); ctx.close_path()
        ctx.set_source_rgba(0.85, 0.95, 1, 0.35); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(6); ctx.stroke()
    f = (t * 0.35) % 1
    ctx.new_path(); ctx.move_to(-70 * (1 - f), -130 * (1 - f)); ctx.line_to(70 * (1 - f), -130 * (1 - f)); ctx.line_to(6, -6); ctx.line_to(-6, -6); ctx.close_path()
    ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
    hh = 130 * f
    ctx.new_path(); ctx.move_to(-70 * f - 10, 130); ctx.line_to(70 * f + 10, 130); ctx.line_to(0, 130 - hh); ctx.close_path(); ctx.fill()
    rect(ctx, -3, -6, 6, 136, GOLD)
    ctx.restore()



def big_title(ctx, s, x, y, size, col, p, maxw=980, rot=0.0, outline=14):
    if p <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(max(p, 1e-3), max(p, 1e-3))
    text(ctx, s, 0, 0, fit(ctx, s, size, maxw), col, 1, HEAD, True, "center", outline=outline, ocol=C["ink"])
    ctx.restore()


def hud(ctx, t):
    a = ease(prog(t, SC["question"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #24", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["question"]) / (T["trap2"] - SC["question"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])



def curtain_box(ctx, t, xc, top, right, hh, label="CLASSIFIED"):
    ctx.save(); ctx.rectangle(xc, top, right - xc, hh); ctx.clip()
    rect(ctx, xc, top, right - xc, RBOX[3] + 60, (0x05, 0x05, 0x05))
    for j in range(16):
        ctx.save(); ctx.translate(xc + j * 60 - 40, top); ctx.rotate(0.6)
        rect(ctx, 0, 0, 22, 70, GOLD, 0.9); ctx.restore()
    cx = (xc + right) / 2
    text(ctx, label, cx, top + 200, fit(ctx, label, 60, right - xc - 20), C["red"], 1, HEAD, True, "center", outline=6, ocol=C["ink"])
    qs = 1 + 0.1 * math.sin(t * 7)
    ctx.save(); ctx.translate(cx, top + 360); ctx.scale(qs, qs)
    text(ctx, "?", 0, 0, 160, GOLD, 1, HEAD, True, "center", outline=12, ocol=C["ink"]); ctx.restore()
    ctx.restore()

LCOL = (0xFF, 0x8A, 0x3D)   # PROFIT TAKER (orange)
YCOL = (0xFF, 0x5C, 0x5C)   # yield line


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009, 2011)):
    bx, by, bw, bh = RBOX
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(S0 + 2, up)
    if curtain is not None:
        up = min(up, curtain)
    for i0, i1 in ZONES:   # cash zones of the profit taker (only up to the visible point)
        if i0 > up:
            break
        x0 = sx_of(i0, S0, xe, RBOX); x1 = sx_of(min(i1, up), S0, xe, RBOX)
        rect(ctx, x0, by, max(3, x1 - x0), bh, LCOL, 0.22 * a)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), S0, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(RV[S0:hi]), np.nanmax(BV[S0:hi]))))
    vmin = 5000.0
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    tips = []
    for arr, col in ((BV, HCOL), (RV, LCOL)):
        xs, ys = series_xy(arr, S0, xe, up, RBOX, vmin, vmax, 3)
        poly(ctx, xs, ys, col, 8, 1, glow=True)
        tips.append((xs[-1], ys[-1]))
    (hx, hy), (lx, ly) = tips
    lead_l = RV[up] > BV[up] + 1
    off = 0 if abs(hy - ly) > 60 else 60
    mini_rocco(ctx, hx, hy - 4 - (off if lead_l else 0), 4, "tophat", t, "sad" if lead_l else "smug", False, True)
    mini_rocco(ctx, lx, ly - 4 - (0 if lead_l else off), 4, "race", t, "smug" if lead_l else "sad", False, True)
    if curtain is not None:
        xc = sx_of(curtain, S0, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("FEAR SELLER", LCOL), ("SIT TIGHT", HCOL))):
        rect(ctx, bx + bw - 300, by + bh - 62 + k * 34, 30, 10, col)
        text(ctx, lab, bx + bw - 260, by + bh - 50 + k * 34, 24, col, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + bh - 60, 30, 18, LCOL, 0.35)
    text(ctx, "= IN CASH", bx + 60, by + bh - 45, 22, C["white"], 0.8, MONO, True, "left")


XE1 = di("2010-12-31"); XE2 = N - 1
YR2 = (2006, 2010, 2014, 2018, 2022)


def fear_gauge(ctx, cx, cy, s, t, val=0.86, a=1.0):
    """a pressure gauge with the needle in the red at ~5%"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 150, math.pi, 2 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*rgba((0x0C, 0x10, 0x1C), a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(10); ctx.stroke()
    for k, col in enumerate((GRNC, GOLD, REDC)):
        ctx.new_path(); ctx.arc(0, 0, 118, math.pi + k * math.pi / 3, math.pi + (k + 1) * math.pi / 3)
        ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(30); ctx.stroke()
    ang = math.pi + math.pi * (val + 0.04 * math.sin(t * 9))
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(math.cos(ang) * 120, math.sin(ang) * 120)
    ctx.set_source_rgba(*rgba(C["white"], a)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.restore()


P0, P1 = di("2020-01-02"), di("2020-06-30")


def zoom_chart(ctx, box, i0, i1, k, t, marks, a=1.0, labels=()):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    seg = CL[i0:i1 + 1]; lo, hi = float(seg.min()) * 0.96, float(seg.max()) * 1.04
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1)
    poly(ctx, xs, ys, C["white"], 8, a, glow=True)
    for mi, lab, col, tt in marks:
        if i0 <= mi <= up and t >= tt:
            sx = sx_of(mi, i0, i1, box); sy = by + bh - (OP[mi] - lo) / (hi - lo) * bh
            pp = back(prog(t, tt, 0.3))
            ctx.save(); ctx.translate(sx, sy + (60 if lab.startswith("BUY") else -60)); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            card(ctx, -56, -26, 112, 52, col, 1, 10, border=C["ink"]); text(ctx, lab, 0, 12, 30, C["ink"], 1, HEAD, True, "center")
            ctx.restore()
            ctx.new_path(); ctx.arc(sx, sy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")




# ---------------------------------------------------------------- 1 hook (frame 0: +70% / FEAR?)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x0C, 0x14), (0x08, 0x02, 0x06))
    god_rays(ctx, W / 2, 560, t, 0.09, REDC, 14, 1400)
    for k in range(30):
        u = ((t * 0.3) + k / 30) % 1
        rect(ctx, (k * 137) % W, u * 1500, 4, 40, (0xFF, 0x80, 0x80), 0.14)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(470 + shake, 560); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "+70%", 0, 0, 320, REDC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    arrow_up(ctx, 920, 420 + math.sin(t * 6) * 10, 0.5 * s_, REDC)
    ctx.save(); ctx.translate(540, 790); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "FEAR?", 0, 0, 230, C["white"], 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    fear_gauge(ctx, 270, 1080, 0.85 * max(p, 1e-3), t, 0.9)
    if show_tag:
        tag(ctx, 540, 200, "WALL STREET'S FEAR GAUGE · 1 DAY", C["cream"], p, 40, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_magnifier)


# ---------------------------------------------------------------- 2 the question
def s_question(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "FEAR SPIKES.", W / 2, 520, 170, GOLD, back(prog(t, T["spikes"] - 0.2, 0.3)), 980, -0.03, 18)
    big_title(ctx, "DO YOU SELL?", W / 2, 690, 130, C["white"], back(prog(t, T["sell"] - 0.2, 0.3)), 980, 0.02, 14)
    fear_gauge(ctx, 760, 970, 0.8, t, 0.92, a=ease(prog(t, s0, 0.4)))
    bunting(ctx, "THE QUESTION", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e)


# ---------------------------------------------------------------- 3 guess (race starts under the cards)
def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "SELL", "THE FEAR", LCOL, -230, ta), ("B", "SIT", "TIGHT", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["crash"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"], T["B"], 420, T["B"] + 0.3)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


# ---------------------------------------------------------------- 4 the clue: the way back in
def evidence(ctx, cx, cy, t, a=1.0, label="THE WAY BACK IN"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "BOUGHT BACK ???", 0, 42, 40, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "THE TRAP IS...", W / 2, 425, 100, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["way"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


# ---------------------------------------------------------------- 5 rules
def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("FEAR HITS 30", "SELL", LCOL, 290, T["thirty"]),
                                                 ("BACK UNDER 20", "BUY BACK", GRNC, 790, T["twenty1"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        if k == 0:
            arrow_down(ctx, -175, 0, 0.42, C["white"])
        else:
            arrow_up(ctx, -175, 0, 0.42, C["white"])
        text(ctx, title, 45, -12, fit(ctx, title, 52, 330), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 45, 62, fit(ctx, l1, 64, 330), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 6 2008: dodges the crash, pulls way ahead
def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-12-31")), (T["ahead"] + 0.3, di("2009-03-09"))]
    race_chart(ctx, t, race_idx(t, pts), XE1)
    tag(ctx, 540, 440, "SEPT 2008: FEAR HITS 30 - SOLD", C["red"], back(prog(t, T["dodges"] - 0.15, 0.3)), 40, -0.03, C["white"])
    tag(ctx, 540, 530, "FEAR SELLER PULLS WAY AHEAD", LCOL, back(prog(t, T["pulls"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


# ---------------------------------------------------------------- 7 fear stays high -> back in late 2009 at the same price, rebound missed
def s_rebuy(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x0C, 0x06, 0x02))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        x = (k * 173) % W
        rect(ctx, x, 1300 - u * 1300, 6, 30, GOLD, 0.12)
    pts = [(s0 + 0.1, di("2009-03-09")), (T["late"], di("2009-12-23")), (T["missed"] + 0.3, di("2010-04-23"))]
    up = race_idx(t, pts)
    race_chart(ctx, t, up, XE1, curtain=up + 1)
    if t > T["buys"] - 0.15:
        tag(ctx, 540, 440, "DEC 2009: BOUGHT BACK", GRNC, back(prog(t, T["buys"] - 0.15, 0.3)), 44, -0.03, C["ink"])
    if t > T["same"] - 0.15:
        tag(ctx, 540, 530, "AT ALMOST THE SAME PRICE", GOLD, back(prog(t, T["same"] - 0.15, 0.3)), 42, 0.02, C["ink"])
    if t > T["missed"] - 0.15:
        pp = back(prog(t, T["missed"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 1060); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
        text(ctx, "REBOUND MISSED", 0, 0, 100, C["red"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
        ctx.restore()
    bunting(ctx, "2009", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: ("sad" if t > T["rebound"] else "neutral") if e != "talk" else e)


# ---------------------------------------------------------------- 8 2020: sells in the Covid crash, then waits for calm
P0, P1 = di("2020-01-02"), di("2021-03-31")


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x12), (0x08, 0x02, 0x04))
    big_title(ctx, "2020", W / 2, 490, 150, C["white"], back(prog(t, s0 + 0.03, 0.3)), 900, -0.03, 16)
    # draw only up to the "waits" moment -> the line keeps climbing while it waits; the rebuy stays hidden
    kmax = (di("2020-08-31") - P0) / (P1 - P0)
    k = kmax * ease_io(prog(t, s0 + 0.3, max(0.5, T["calm"] - s0 - 0.3)))
    zoom_chart(ctx, (150, 590, 780, 330), P0, P1, k, t, [(SELLI[9], "SELL", LCOL, T["sells"])],
               labels=(("JAN 20", "2020-01-02"), ("JUN", "2020-06-01"), ("NOV", "2020-11-02"), ("MAR 21", "2021-03-31")))
    if t > T["waits"] - 0.15:
        a = ease(prog(t, T["waits"] - 0.15, 0.3))
        hourglass(ctx, 840, 1090, 0.55 * a, t)
        tag(ctx, 470, 1060, "WAITING FOR CALM...", GOLD, back(prog(t, T["waits"] - 0.15, 0.3)), 44, -0.02, C["ink"])
    bunting(ctx, "THE COVID CRASH", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: ("smug" if t < T["waits"] else "sleep") if e != "talk" else e)


# ---------------------------------------------------------------- 9 remember the way back in -> fear above 20 ~1 year, bought back +39%
V0, V1 = di("2020-01-02"), di("2021-03-31")


def vix_chart(ctx, box, t, k, a=1.0):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    lo, hi = 10.0, 85.0
    y20 = by + bh - (20 - lo) / (hi - lo) * bh
    for j in range(26):
        rect(ctx, bx + j * 30, y20 - 2, 18, 4, GRNC, 0.9)
    text(ctx, "CALM = UNDER 20", bx + bw - 10, y20 + 34, 24, GRNC, 1, MONO, True, "right")
    up = int(V0 + 2 + (V1 - V0 - 2) * clamp(k))
    xs, ys = series_xy(VX, V0, V1, up, box, lo, hi, 1)
    poly(ctx, xs, ys, C["red"], 7, a, glow=True)
    text(ctx, "FEAR GAUGE", bx + 10, by + 30, 26, C["red"], 1, MONO, True, "left")
    for lab, d in (("JAN 20", "2020-01-02"), ("JUN", "2020-06-01"), ("NOV", "2020-11-02"), ("MAR 21", "2021-03-31")):
        text(ctx, lab, sx_of(di(d), V0, V1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["Fear1"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "REMEMBER", W / 2, 520, 170, GOLD, r, 960, 0, 16)
        big_title(ctx, "THE WAY BACK IN?", W / 2, 680, 110, C["white"], r, 980, 0, 14)
        evidence(ctx, 540, 900, t, ease(prog(t, s0 + 0.2, 0.3)))
    elif t < T["bought"] - 0.12:
        k = ease_io(prog(t, T["Fear1"] - 0.1, T["year"] - T["Fear1"] + 0.2))
        vix_chart(ctx, (150, 520, 780, 360), t, k)
        if t > T["year"] - 0.15:
            tag(ctx, 540, 1040, "ABOVE 20 FOR ALMOST A YEAR", C["red"], back(prog(t, T["year"] - 0.15, 0.3)), 42, 0.02, C["white"])
    else:
        zoom_chart(ctx, (150, 560, 780, 330), P0, P1, 1.0, t, [(SELLI[9], "SELL", LCOL, 0), (BUYI[9], "BUY", GRNC, T["bought"])],
                   labels=(("JAN 20", "2020-01-02"), ("JUN", "2020-06-01"), ("NOV", "2020-11-02"), ("MAR 21", "2021-03-31")))
        if t > T["thirtynine"] - 0.1:
            pp = back(prog(t, T["thirtynine"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1050); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "BOUGHT BACK +39%", 0, 0, 104, C["red"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
            ctx.restore()
        if t > T["bought"] - 0.1:
            tag(ctx, 540, 470, "354 DAYS AFTER THE SELL", GOLD, back(prog(t, T["bought"] - 0.1, 0.3)), 44, -0.02, C["ink"])
    bunting(ctx, "THE WAY BACK IN", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["thirtynine"] else "smug") if e != "talk" else e, prop=prop_magnifier)


# ---------------------------------------------------------------- 10 final score
def footnote(ctx, t):
    if t >= T["rev3"] - 0.1:
        a = back(prog(t, T["rev3"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 962); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"11 TRIGGER COMBOS TESTED: ALL LOST · BEST {money(max(SC_.values()))}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 420, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 450, 900, 210, "B · SIT TIGHT", money(HOLD_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 680, 900, 210, "A · FEAR SELLER (0.05% FEES)", money(RULE_V), LCOL, T["rev2"], t)
    if t >= T["rev2"]:
        stamp_box(ctx, ["WINNER"], 870, 470, T["rev2"] + 0.25, t, STAMP_GR, 210, 42, 0.1)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    bunting(ctx, "FINAL SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


# ---------------------------------------------------------------- 11 verdict + FOLLOW
def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["SELLING FEAR FELT SAFE..."], W / 2, 470, T["Selling"] - 0.05, t, STAMP_OR, 860, 70, -0.05)
    stamp_box(ctx, ["BUYING BACK", "WAS THE TRAP."], W / 2 + 10, 680, T["Buying"] - 0.1, t, C["red"], 860, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    fb = back(prog(t, T["Buying"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 860); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #25", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "question": s_question, "guess": s_guess, "clue": s_clue, "rules": s_rules, "crash": s_crash,
            "rebuy": s_rebuy, "y2020": s_y2020, "remember": s_remember, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #26 overrides (red mornings: sit out the day?)
LCOL = (0xFF, 0x8A, 0x3D)   # THE SITTER (orange)
SUNR = (0xFF, 0x7A, 0x45)


def hud(ctx, t):
    a = ease(prog(t, SC["question"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #26", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["question"]) / (T["Leaving"] - SC["question"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009, 2011)):
    bx, by, bw, bh = RBOX
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(S0 + 2, up)
    if curtain is not None:
        up = min(up, curtain)
    for si in SELLI:   # one red tick per red-morning exit
        if si > up or si > xe:
            break
        x0 = sx_of(si, S0, xe, RBOX)
        rect(ctx, x0 - 1.5, by + bh - 34, 3, 34, C["red"], 0.75 * a)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), S0, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(RV[S0:hi]), np.nanmax(BV[S0:hi]))))
    vmin = 5000.0
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    tips = []
    for arr, col in ((BV, HCOL), (RV, LCOL)):
        xs, ys = series_xy(arr, S0, xe, up, RBOX, vmin, vmax, 3)
        poly(ctx, xs, ys, col, 8, 1, glow=True)
        tips.append((xs[-1], ys[-1]))
    (hx, hy), (lx, ly) = tips
    lead_l = RV[up] > BV[up] + 1
    off = 0 if abs(hy - ly) > 60 else 60
    mini_rocco(ctx, hx, hy - 4 - (off if lead_l else 0), 4, "tophat", t, "sad" if lead_l else "smug", False, True)
    mini_rocco(ctx, lx, ly - 4 - (0 if lead_l else off), 4, "night", t, "smug" if lead_l else "sad", False, True)
    if curtain is not None:
        xc = sx_of(curtain, S0, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("A · SITS OUT", LCOL), ("B · SITS TIGHT", HCOL))):
        rect(ctx, bx + bw - 330, by + bh - 62 + k * 34, 30, 10, col)
        text(ctx, lab, bx + bw - 290, by + bh - 50 + k * 34, 24, col, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 10, 4, 26, C["red"])
    text(ctx, "= RED-MORNING EXIT", bx + 34, by + 32, 22, C["white"], 0.8, MONO, True, "left")


XE1 = di("2011-12-30"); XE2 = N - 1


def sunrise(ctx, cx, cy, r, t, col=SUNR, a=1.0):
    g = cairo.RadialGradient(cx, cy, r * 0.5, cx, cy, r * 2.6)
    g.add_color_stop_rgba(0, col[0] / 255, col[1] / 255, col[2] / 255, 0.45 * a); g.add_color_stop_rgba(1, col[0] / 255, col[1] / 255, col[2] / 255, 0)
    ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, r * 2.6, 0, 2 * math.pi); ctx.fill()
    ctx.new_path(); ctx.arc(cx, cy, r, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()


def gap_candles(ctx, x, y, s, t, a=1.0):
    """yesterday green candle, today's candle opens far below (red), with a dashed 'gap' line"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    candle(ctx, -150, -160, 90, 170, GRNC, a, 40)
    for j in range(8):
        rect(ctx, -60 + j * 30, -160, 18, 5, C["white"], 0.6 * a)
    dy = 40 + 10 * math.sin(t * 5)
    candle(ctx, 60, -160 + 120 + dy * 0.2, 90, 150, REDC, a, 40)
    text(ctx, "GAP", 105, -190, 40, C["white"], a, HEAD, True, "center", outline=6, ocol=C["ink"])
    ctx.restore()


# ---------------------------------------------------------------- 1 hook (frame 0: -1% / SIT OUT?)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x40, 0x10, 0x16), (0x08, 0x02, 0x06))
    sunrise(ctx, 540, 1180, 230, t, SUNR, 0.9)
    god_rays(ctx, W / 2, 1180, t, 0.08, SUNR, 14, 1400)
    for k in range(30):
        u = ((t * 0.3) + k / 30) % 1
        rect(ctx, (k * 137) % W, u * 1500, 4, 40, (0xFF, 0x80, 0x80), 0.12)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(470 + shake, 560); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "-1%", 0, 0, 330, REDC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    arrow_down(ctx, 900, 430 + math.sin(t * 6) * 10, 0.5 * s_, REDC)
    ctx.save(); ctx.translate(540, 790); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "SIT OUT?", 0, 0, 210, C["white"], 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    if show_tag:
        tag(ctx, 540, 200, "RED MORNING · NASDAQ FUTURES ALMOST -1% TODAY", C["cream"], p, 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_magnifier)


# ---------------------------------------------------------------- 2 red morning
def s_question(ctx, t, s0, s1):
    bg_fill(ctx, (0x3A, 0x16, 0x20), (0x0A, 0x04, 0x08))
    sunrise(ctx, 540, 1150, 200, t, REDC, 0.8)
    big_title(ctx, "RED MORNING.", W / 2, 520, 170, REDC, back(prog(t, s0 + 0.02, 0.3)), 980, -0.03, 18)
    gap_candles(ctx, 540, 930, 1.0 * ease(prog(t, s0 + 0.1, 0.35)) + 1e-3, t)
    bunting(ctx, "9:30 AM", t, s0, [C["red"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


# ---------------------------------------------------------------- 3 guess (race starts under the cards)
def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "SIT OUT", "THE DAY", LCOL, -230, ta), ("B", "JUST", "HOLD", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["crash"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"], T["B"], 420, T["B"] + 0.3)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def evidence(ctx, cx, cy, t, a=1.0, label="THE NEXT MORNING"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "BOUGHT BACK AT ???", 0, 42, 40, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "THE TRAP IS...", W / 2, 425, 100, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["next1"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("OPENS -1%", "SELL AT OPEN", LCOL, 290, T["opens"]),
                                                 ("NEXT MORNING", "BUY BACK", GRNC, 790, T["buy"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        if k == 0:
            arrow_down(ctx, -175, 0, 0.42, C["white"])
        else:
            arrow_up(ctx, -175, 0, 0.42, C["white"])
        text(ctx, title, 45, -12, fit(ctx, title, 52, 330), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 45, 62, fit(ctx, l1, 60, 330), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-12-31")), (T["dodges"], di("2008-12-31")), (T["ahead"] + 0.3, di("2011-12-30"))]
    race_chart(ctx, t, race_idx(t, pts), XE1)
    tag(ctx, 540, 440, "2008: 31 RED MORNINGS", C["red"], back(prog(t, T["thirtyone"] - 0.15, 0.3)), 44, -0.03, C["white"])
    tag(ctx, 540, 530, "BY 2011: THE SITTER LEADS", LCOL, back(prog(t, T["eleven"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: ("smug" if t > T["ahead"] else "shock") if e != "talk" else e)


def s_flip(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x0C, 0x06, 0x02))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GOLD, 0.12)
    pts = [(s0 + 0.1, di("2011-12-30")), (T["steps"] + 0.4, di("2016-12-30"))]
    up = race_idx(t, pts)
    race_chart(ctx, t, up, XE2, curtain=up + 1, years=(2006, 2010, 2014, 2018, 2022))
    tag(ctx, 540, 440, "THEN IT FLIPS", C["red"], back(prog(t, T["flips"] - 0.15, 0.3)), 48, -0.03, C["white"])
    tag(ctx, 540, 530, "EVERY SCARE: OUT FOR A DAY", GOLD, back(prog(t, T["Every"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2012 - 2016", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: ("sad" if t > T["flips"] else "neutral") if e != "talk" else e, prop=prop_flag)


def dot_grid(ctx, t, t0, x0, y0, a=1.0):
    """215 exits, one dot each: gold = bought back HIGHER next morning, grey = lower"""
    ups = [p for p in range(TRADES)]
    hi_ = HIGHER
    for k in range(TRADES):
        cx = x0 + (k % 18) * 46; cy = y0 + (k // 18) * 30
        pk = prog(t, t0 + k * 0.012, 0.15)
        col = GOLD if k < hi_ else (0x60, 0x66, 0x70)
        rect(ctx, cx, cy, 34, 20, col if pk > 0.5 else (0x30, 0x34, 0x3A), a)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["More"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "REMEMBER", W / 2, 520, 170, GOLD, r, 960, 0, 16)
        big_title(ctx, "THE NEXT MORNING?", W / 2, 680, 110, C["white"], r, 980, 0, 14)
        evidence(ctx, 540, 900, t, ease(prog(t, s0 + 0.2, 0.3)))
    else:
        big_title(ctx, "BOUGHT BACK HIGHER?", W / 2, 520, 96, C["white"], back(prog(t, T["More"] - 0.1, 0.3)), 980, -0.02, 12)
        dot_grid(ctx, t, T["More"], 135, 590)
        if t > T["higher"] - 0.15:
            tag(ctx, 540, 1040, f"{HIGHER} OF {TRADES} TIMES: YES", GOLD, back(prog(t, T["higher"] - 0.15, 0.3)), 46, 0.02, C["ink"])
    bunting(ctx, "THE NEXT MORNING", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["higher"] else "smug") if e != "talk" else e, prop=prop_magnifier)


Q0, Q1 = di("2008-09-29"), di("2008-10-31")
_qs, _qb = di("2008-10-10"), di("2008-10-13")


def s_oct08(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x12), (0x08, 0x02, 0x04))
    big_title(ctx, "OCTOBER 2008", W / 2, 490, 130, C["white"], back(prog(t, s0 + 0.03, 0.3)), 900, -0.03, 16)
    k = ease_io(prog(t, s0 + 0.2, max(0.5, T["Monday"] - s0)))
    zoom_chart(ctx, (150, 590, 780, 330), Q0, Q1, k, t, [(_qs, "SELL", LCOL, T["sold2"]), (_qb, "BUY", GRNC, T["paid"])],
               labels=(("SEP 29", "2008-09-29"), ("OCT 10", "2008-10-10"), ("OCT 31", "2008-10-31")))
    if T["Friday"] - 0.1 < t < T["eight2"] - 0.15:
        tag(ctx, 300, 1060, "FRI OPEN: SOLD", LCOL, back(prog(t, T["Friday"] - 0.1, 0.3)), 34, -0.03, C["ink"])
    if T["Monday"] - 0.1 < t < T["eight2"] - 0.15:
        tag(ctx, 780, 1060, "MON OPEN: BOUGHT", GRNC, back(prog(t, T["Monday"] - 0.1, 0.3)), 34, 0.03, C["ink"])
    if t > T["eight2"] - 0.1:
        pp = back(prog(t, T["eight2"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1040); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
        text(ctx, "PAID +8% MORE", 0, 0, 110, C["red"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
        ctx.restore()
    bunting(ctx, "ONE WEEKEND", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: ("shock" if t > T["paid"] else "smug") if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["rev3"] - 0.1:
        a = back(prog(t, T["rev3"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 962); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"ZERO FEES: {money(_R['fees']['0'])} · 6 TRIGGERS (-0.5% TO -3%): ALL LOST"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 420, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 450, 900, 210, "B · JUST HOLD", money(HOLD_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 680, 900, 210, "A · SIT OUT RED MORNINGS (0.05% FEES)", money(RULE_V), LCOL, T["rev2"], t)
    if t >= T["rev2"]:
        stamp_box(ctx, ["WINNER"], 870, 470, T["rev2"] + 0.25, t, STAMP_GR, 210, 42, 0.1)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    bunting(ctx, "FINAL SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["ZERO FEES? STILL LOST."], W / 2, 470, T["Even"] - 0.05, t, STAMP_OR, 860, 70, -0.05)
    stamp_box(ctx, ["RED MORNINGS DON'T HURT.", "LEAVING DOES."], W / 2 + 10, 690, T["Red2"] - 0.1, t, C["red"], 900, 66, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    fb = back(prog(t, T["Leaving"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 862); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #27", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "question": s_question, "guess": s_guess, "clue": s_clue, "rules": s_rules, "crash": s_crash,
            "flip": s_flip, "remember": s_remember, "oct08": s_oct08, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #28 overrides (after a -2% day: sell, or hold?)
LCOL = (0xFF, 0x8A, 0x3D)   # THE 2% SELLER (orange)


def hud(ctx, t):
    a = ease(prog(t, SC["question"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #28", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["question"]) / (T["thirty"] - SC["question"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009, 2011), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, up)
    if curtain is not None:
        up = min(up, curtain)
    i = s0_   # orange cash bands
    while i <= min(up, xe):
        if not INN[i]:
            j = i
            while j <= min(up, xe) and not INN[j]:
                j += 1
            xa = sx_of(i, s0_, xe, RBOX); xb = sx_of(j, s0_, xe, RBOX)
            rect(ctx, xa, by, max(2, xb - xa), bh, LCOL, 0.22 * a)
            i = j
        i += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(RV[s0_:hi]), np.nanmax(BV[s0_:hi]))))
    vmin = 5000.0 if x0 is None else 0.8 * float(min(np.nanmin(RV[s0_:hi]), np.nanmin(BV[s0_:hi])))
    if x0 is None:
        yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
        for j in range(22):
            rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    tips = []
    for arr, col in ((BV, HCOL), (RV, LCOL)):
        xs, ys = series_xy(arr, s0_, xe, up, RBOX, vmin, vmax, 3 if x0 is None else 1)
        poly(ctx, xs, ys, col, 8, 1, glow=True)
        tips.append((xs[-1], ys[-1]))
    (hx, hy), (lx, ly) = tips
    lead_l = RV[up] > BV[up] + 1
    off = 0 if abs(hy - ly) > 60 else 60
    mini_rocco(ctx, hx, hy - 4 - (off if lead_l else 0), 4, "tophat", t, "sad" if lead_l else "smug", False, True)
    mini_rocco(ctx, lx, ly - 4 - (0 if lead_l else off), 4, "fire", t, "smug" if lead_l else "sad", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("A · BUYS THE FEAR", LCOL), ("B · JUST HOLDS", HCOL))):
        rect(ctx, bx + bw - 350, by + bh - 62 + k * 34, 30, 10, col)
        text(ctx, lab, bx + bw - 310, by + bh - 50 + k * 34, 24, col, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + bh - 40, 30, 18, LCOL, 0.35)
    text(ctx, "= IN CASH", bx + 60, by + bh - 24, 22, C["white"], 0.8, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = N - 1


def bolt(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path()
    for px_, py_ in ((10, -100), (-40, 10), (0, 10), (-20, 100), (50, -20), (10, -20), (30, -100)):
        ctx.line_to(px_, py_)
    ctx.close_path(); ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(7); ctx.stroke(); ctx.restore()


# ---------------------------------------------------------------- 1 hook (frame 0: -2% DROPS / 65% / STRIKE AGAIN)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x0C, 0x18), (0x06, 0x02, 0x08))
    god_rays(ctx, W / 2, 600, t, 0.08, REDC, 14, 1400)
    for k in range(34):   # rain
        u = ((t * 0.9) + k / 34) % 1
        rect(ctx, (k * 131) % W, u * 1700 - 100, 4, 46, (0xC0, 0xC8, 0xFF), 0.16)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 250); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "-2% DROPS:", 0, 0, 120, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(500 + shake, 610); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "65%", 0, 0, 320, REDC, 1, HEAD, True, "center", outline=26, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 800); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "STRIKE AGAIN", 0, 0, 170, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    bolt(ctx, 930, 470 + math.sin(t * 7) * 8, 1.0 * s_, GOLD)
    # picture changes every ~2 s: candle 1 on "drops", bolt + candle 2 on "strike", tag on "within"
    c1 = back(prog(tl, T["drops"] - 0.1, 0.3)); c2 = back(prog(tl, T["strike"] - 0.1, 0.3))
    if c1 > 0:
        ctx.save(); ctx.translate(140, 1085); ctx.scale(max(c1, 1e-3), max(c1, 1e-3)); candle(ctx, -40, -60, 80, 120, REDC, 1, 25)
        text(ctx, "-2%", 0, -100, 50, C["white"], 1, HEAD, True, "center", outline=6, ocol=C["ink"]); ctx.restore()
    if c2 > 0:
        ctx.save(); ctx.translate(300, 1110); ctx.scale(max(c2, 1e-3), max(c2, 1e-3)); candle(ctx, -40, -50, 80, 110, REDC, 1, 25)
        text(ctx, "AGAIN", 0, -90, 44, GOLD, 1, HEAD, True, "center", outline=6, ocol=C["ink"]); ctx.restore()
    if show_tag and tl >= T["within"] - 0.12:
        tag(ctx, 540, 905, "WITHIN 2 WEEKS · SPY 2005-2024", C["cream"], back(prog(tl, T["within"] - 0.12, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_magnifier)


# ---------------------------------------------------------------- 2 Monday came close
def s_question(ctx, t, s0, s1):
    bg_fill(ctx, (0x3A, 0x16, 0x20), (0x0A, 0x04, 0x08))
    big_title(ctx, "MONDAY:", W / 2, 470, 130, C["white"], back(prog(t, s0 + 0.02, 0.3)), 980, -0.03, 14)
    big_title(ctx, "S&P -1.9%", W / 2, 660, 190, REDC, back(prog(t, s0 + 0.1, 0.3)), 1000, 0.02, 20)
    pk = back(prog(t, T["close"] - 0.1, 0.3))
    if pk > 0:
        tag(ctx, 540, 820, "3RD STRAIGHT LOSS · NOV 16", GOLD, pk, 40, -0.02, C["ink"])
    ctx.save(); ctx.translate(540, 1000); s = ease(prog(t, s0 + 0.15, 0.35)) + 1e-3; ctx.scale(s, s)
    for k in range(3):
        candle(ctx, -200 + k * 150, -100 + k * 40, 90, 120 + k * 30, REDC, 1, 30)
    ctx.restore()
    bunting(ctx, "THE NEWS", t, s0, [C["red"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


# ---------------------------------------------------------------- 3 guess
def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "SELL", "THE DROP", LCOL, -230, ta), ("B", "JUST", "HOLD", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["crash"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"] - 0.4, T["B"], 420, T["B"] + 0.3)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def evidence(ctx, cx, cy, t, a=1.0, label="10 HIDDEN DAYS"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "?? ?? ?? ?? ?? ?? ?? ?? ?? ??", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "10 DAYS DECIDE IT", W / 2, 425, 96, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["panic"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("A -2% DAY", "SELL", LCOL, 290, T["drop"]),
                                                 ("2 CALM WEEKS", "BUY BACK", GRNC, 790, T["buy"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        if k == 0:
            arrow_down(ctx, -175, 0, 0.42, C["white"])
        else:
            arrow_up(ctx, -175, 0, 0.42, C["white"])
        text(ctx, title, 45, -12, fit(ctx, title, 52, 330), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 45, 62, fit(ctx, l1, 64, 330), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 6 2008: out again and again
def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-12-31")), (s1 - 0.2, di("2008-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: 39 DAYS OF -2% OR WORSE", C["red"], back(prog(t, T["eight"] - 0.15, 0.3)), 40, -0.03, C["white"])
    tag(ctx, 540, 530, "OUT. IN. OUT AGAIN.", LCOL, back(prog(t, T["again2"] - 0.6, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_flag)


# ---------------------------------------------------------------- 7 the 10 worst days dodged, leads at the 2009 bottom
def day_cards(ctx, t, idxs, t0, x0, y0, col, mark, a=1.0, step=0.12, special=None):
    for k, i in enumerate(idxs):
        cx = x0 + (k % 5) * 176; cy = y0 + (k // 5) * 150
        pk = back(prog(t, t0 + k * step, 0.25))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(cx + 80, cy + 60); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -80, -60, 160, 120, col, a, 14, border=C["ink"])
        d = DATES[i]
        text(ctx, d.strftime("%b %y").upper(), 0, -18, 26, C["ink"], a, MONO, True, "center")
        pct = f"{RR[i] * 100:+.1f}%"
        text(ctx, pct, 0, 26, 40, C["ink"], a, HEAD, True, "center")
        ctx.restore()
    for k, i in enumerate(idxs):
        tm = mark(k)
        if tm is None or t < tm:
            continue
        cx = x0 + (k % 5) * 176 + 80; cy = y0 + (k // 5) * 150 + 60
        pp = back(prog(t, tm, 0.25))
        ctx.save(); ctx.translate(cx, cy + 66); ctx.rotate(-0.08); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
        lab, c2 = ("SOLD AM", GOLD) if special == k else ("OUT", C["white"])
        card(ctx, -62, -18, 124, 36, (0x05, 0x05, 0x05), 0.95, 8, shadow=False, border=c2)
        text(ctx, lab, 0, 11, 24, c2, 1, HEAD, True, "center")
        ctx.restore()


def s_dodge(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x12), (0x08, 0x02, 0x04))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, u * 1300, 5, 34, (0xFF, 0x90, 0x90), 0.10)
    if t < T["leads"] - 0.3:
        big_title(ctx, "THE 10 WORST DAYS", W / 2, 440, 96, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
        day_cards(ctx, t, WORST, T["ten1"] - 0.1, 100, 530, REDC, lambda k: T["worst"] + 0.15 + k * 0.1)
        if t > T["worst"] + 1.2:
            pk = back(prog(t, T["worst"] + 1.2, 0.3))
            ctx.save(); ctx.translate(540, 1020); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            text(ctx, "DODGED ALL 10", 0, 0, 110, GRNC, 1, HEAD, True, "center", outline=14, ocol=C["ink"]); ctx.restore()
    else:
        pts = [(T["leads"] - 0.3, di("2008-12-31")), (T["five"] + 0.3, di("2009-03-09"))]
        race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
        tag(ctx, 540, 440, "MARCH 2009: THE BOTTOM", C["white"], back(prog(t, T["leads"] - 0.3, 0.3)), 40, -0.03, C["ink"])
        if t > T["five"] - 0.15:
            tag(ctx, 540, 530, f"SELLER LEADS BY +{money(LEAD_V)}", LCOL, back(prog(t, T["five"] - 0.15, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "2008 - 2009", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 8 2020: one last lead at the bottom
P0, P1 = di("2020-01-02"), di("2020-12-31")


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 9, 0.5)
    if t < T["Twenty"] - 0.1:
        big_title(ctx, "SO FEAR WINS?", W / 2, 620, 150, GOLD, back(prog(t, s0 + 0.03, 0.3)), 980, -0.03, 16)
        hourglass(ctx, 540, 900, 0.6, t)
    else:
        big_title(ctx, "2020", W / 2, 470, 130, C["white"], back(prog(t, T["Twenty"] - 0.1, 0.3)), 900, -0.03, 16)
        lo = di("2020-03-23")
        k = ease_io(prog(t, T["Twenty"], max(0.5, T["bottom2"] - T["Twenty"])))
        up = int(P0 + 2 + (lo - P0 - 2) * k)
        box = (150, 570, 780, 330)
        card(ctx, box[0] - 20, box[1] - 20, box[2] + 40, box[3] + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
        seg = np.concatenate([RV[P0:P1 + 1], BV[P0:P1 + 1]]); vlo, vhi = float(seg.min()) * 0.95, float(BV[P0:lo + 1].max()) * 1.05
        for arr, col in ((BV, HCOL), (RV, LCOL)):
            xs, ys = series_xy(arr, P0, P1, up, box, vlo, vhi, 1)
            poly(ctx, xs, ys, col, 7, 1, glow=True)
        for lab, d in (("JAN", "2020-01-02"), ("MAR 23", "2020-03-23"), ("JUL", "2020-07-01"), ("DEC", "2020-12-31")):
            text(ctx, lab, sx_of(di(d), P0, P1, box), box[1] + box[3] + 40, 24, C["white"], 0.7, MONO, True, "center")
        if t > T["lead"] - 0.15:
            tag(ctx, 540, 1060, "MAR 23, 2020: SELLER AHEAD", LCOL, back(prog(t, T["lead"] - 0.15, 0.3)), 40, -0.02, C["ink"])
        if t > T["bottom2"] - 0.1:
            tag(ctx, 540, 1110, "= THE CRASH LOW", C["cream"], back(prog(t, T["bottom2"] - 0.1, 0.3)), 30, 0.02)
    bunting(ctx, "THE COVID CRASH", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 9 waits for calm, market leaves
def s_leaves(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x0C, 0x06, 0x02))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GOLD, 0.12)
    x0 = di("2020-01-02"); xe = di("2021-12-31")
    pts = [(s0 + 0.1, di("2020-03-23")), (T["leaves"] + 0.6, di("2021-06-30"))]
    up = race_idx(t, pts)
    race_chart(ctx, t, up, xe, curtain=up + 1, years=(2020, 2021), x0=x0)
    if t > T["waits"] - 0.15:
        tag(ctx, 540, 440, "WAITING FOR 2 CALM WEEKS...", GOLD, back(prog(t, T["waits"] - 0.15, 0.3)), 40, -0.03, C["ink"])
    if t > T["leaves"] - 0.15:
        tag(ctx, 540, 530, "THE MARKET DIDN'T WAIT", HCOL, back(prog(t, T["leaves"] - 0.15, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "2020 - 2021", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: ("sleep" if t < T["leaves"] else "sad") if e != "talk" else e)


# ---------------------------------------------------------------- 10 remember the 10 hidden days -> the 10 best days
def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["best"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THOSE 10", W / 2, 520, 170, GOLD, r, 960, 0, 16)
        big_title(ctx, "HIDDEN DAYS?", W / 2, 680, 120, C["white"], r, 980, 0, 14)
        evidence(ctx, 540, 900, t, ease(prog(t, s0 + 0.2, 0.3)))
    else:
        big_title(ctx, "THE 10 BEST DAYS", W / 2, 440, 104, GRNC, back(prog(t, T["best"] - 0.1, 0.3)), 980, -0.02, 12)
        day_cards(ctx, t, BEST, T["best"], 100, 530, GRNC,
                  lambda k: T["sold"] if INN[BEST[k] - 1] else T["missed"] + 0.1 + k * 0.08,
                  special=[k for k, i in enumerate(BEST) if INN[i - 1]][0])
        if t > T["tenth"] - 0.1:
            pp = back(prog(t, T["tenth"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1010); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "MISSED 9 · SOLD THE 10TH AT OPEN", 0, 0, fit(ctx, "MISSED 9 · SOLD THE 10TH AT OPEN", 80, 1000), C["red"], 1, HEAD, True, "center", outline=12, ocol=C["ink"])
            ctx.restore()
    bunting(ctx, "THE HIDDEN DAYS", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["missed"] else "smug") if e != "talk" else e, prop=prop_magnifier)


# ---------------------------------------------------------------- 11 final score
def footnote(ctx, t):
    if t >= T["rev3"] - 0.1:
        a = back(prog(t, T["rev3"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 962); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"OTHER TRIGGERS: -3% {money(_R['scan']['-0.03/10'])} (WON) · -1.5% {money(_R['scan']['-0.015/10'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 420, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 450, 900, 210, "B · JUST HOLD", money(HOLD_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 680, 900, 210, "A · SELL AFTER -2% DAYS (0.05% FEES)", money(RULE_V), LCOL, T["rev2"], t)
    if t >= T["rev2"]:
        stamp_box(ctx, ["WINNER"], 870, 470, T["rev2"] + 0.25, t, STAMP_GR, 210, 42, 0.1)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    bunting(ctx, "THE BILL", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["THE FEAR WAS RIGHT."], W / 2, 470, T["fear2"] - 0.05, t, STAMP_OR, 860, 70, -0.05)
    gap = money(HOLD_V - RULE_V)
    stamp_box(ctx, ["ACTING ON IT", f"COST {gap}."], W / 2 + 10, 690, T["Acting"] - 0.1, t, C["red"], 860, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    fb = back(prog(t, T["cost"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 865); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #29", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "question": s_question, "guess": s_guess, "clue": s_clue, "rules": s_rules, "crash": s_crash,
            "dodge": s_dodge, "y2020": s_y2020, "leaves": s_leaves, "remember": s_remember, "score": s_score,
            "verdict": s_verdict, "loop": s_loop}


# ================================================================ #32 overrides: 5 red days in a row -> sell, back in a month
LCOL = (0xFF, 0x8A, 0x3D)   # THE STREAK SELLER (orange)


def hud(ctx, t):
    a = ease(prog(t, SC["question"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #32", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["question"]) / (T["discount"] - SC["question"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def circle(ctx, x, y, r, col, a=1.0):
    ctx.new_path(); ctx.arc(x, y, r + 4, 0, 6.2832); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.2832); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()


def red_streak(ctx, x0, y0, t, t0, n=5, s=1.0, a=1.0, step=0.18):
    """five red candles stepping down, each pops in"""
    for k in range(n):
        pk = back(prog(t, t0 + k * step, 0.28))
        if pk <= 0:
            continue
        cx = x0 + k * 112 * s; cy = y0 + k * 34 * s
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk * s, 1e-3), max(pk * s, 1e-3))
        candle(ctx, -36, -60, 72, 120, REDC, a, 26)
        text(ctx, str(k + 1), 0, 100, 34, C["white"], a, HEAD, True, "center", outline=5, ocol=C["ink"])
        ctx.restore()


# ---------------------------------------------------------------- 1 hook (frame 0: 5 RED DAYS: / 43 / TIMES)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x0C, 0x18), (0x06, 0x02, 0x08))
    god_rays(ctx, W / 2, 600, t, 0.08, REDC, 14, 1400)
    for k in range(30):
        u = ((t * 0.7) + k / 30) % 1
        rect(ctx, (k * 131) % W, u * 1700 - 100, 4, 40, (0xFF, 0x9A, 0xA8), 0.12)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 260); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "5 RED DAYS:", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(520 + shake, 650); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "43", 0, 0, 400, REDC, 1, HEAD, True, "center", outline=28, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 840); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "TIMES", 0, 0, 170, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    # picture change: the five red candles march in on "red days", tag on "times"
    if tl > T["red1"] - 0.15:
        red_streak(ctx, 110, 1000, tl, T["red1"] - 0.15, 5, 0.62, step=0.14)
    if show_tag and tl >= T["times1"] - 0.1:
        tag(ctx, 540, 925, "IN A ROW · SPY 2005-2024", C["cream"], back(prog(tl, T["times1"] - 0.1, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_magnifier)


# ---------------------------------------------------------------- 2 it just happened again (news)
def s_question(ctx, t, s0, s1):
    bg_fill(ctx, (0x3A, 0x16, 0x20), (0x0A, 0x04, 0x08))
    big_title(ctx, "NOV 18, 2026", W / 2, 470, 110, C["white"], back(prog(t, s0 + 0.02, 0.3)), 980, -0.03, 14)
    big_title(ctx, "S&P: 5TH RED DAY", W / 2, 640, 140, REDC, back(prog(t, s0 + 0.1, 0.3)), 1000, 0.02, 18)
    pk = back(prog(t, T["happened"] - 0.1, 0.3))
    if pk > 0:
        tag(ctx, 540, 790, "LONGEST LOSING STREAK SINCE JUNE", GOLD, pk, 38, -0.02, C["ink"])
    red_streak(ctx, 300, 930, t, s0 + 0.05, 5, 0.75, step=0.08)
    bunting(ctx, "IT'S BACK", t, s0, [C["red"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


# ---------------------------------------------------------------- 3 guess
def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "SELL", "ON DAY 6", LCOL, -230, ta), ("B", "SIT", "TIGHT", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


XE1 = di("2009-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["crash"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"] - 0.4, T["B"], 420, T["B"] + 0.3)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def evidence(ctx, cx, cy, t, a=1.0, label="DAY SIX"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "UP?  DOWN?  ?? / 43", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "WATCH DAY SIX", W / 2, 425, 110, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["six1"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("5TH RED CLOSE", "SELL", LCOL, 290, T["sell"]),
                                                 ("1 MONTH LATER", "BUY BACK", GRNC, 790, T["month"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        if k == 0:
            arrow_down(ctx, -175, 0, 0.42, C["white"])
        else:
            arrow_up(ctx, -175, 0, 0.42, C["white"])
        text(ctx, title, 45, -12, fit(ctx, title, 52, 330), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 45, 62, fit(ctx, l1, 64, 330), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 6 2008: the seller sneaks ahead
def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-12-31")), (s1 - 0.2, di("2009-03-09"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: THE CRASH", C["red"], back(prog(t, T["eight"] - 0.15, 0.3)), 44, -0.03, C["white"])
    if t > T["sneaks"] - 0.15:
        tag(ctx, 540, 530, "THE SELLER SNEAKS AHEAD", LCOL, back(prog(t, T["sneaks"] - 0.15, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


# ---------------------------------------------------------------- 7 the bounces: steps aside, lead gone by 2010
XE3 = di("2012-12-31")


def s_bounces(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x0C, 0x06, 0x02))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GOLD, 0.12)
    pts = [(s0 + 0.1, di("2009-03-09")), (T["ten"] + 0.2, di("2010-07-06")), (T["gone"] + 0.6, di("2010-12-31"))]
    up = race_idx(t, pts)
    race_chart(ctx, t, up, XE3, curtain=up + 1, years=(2005, 2008, 2011))
    if t < T["By"] - 0.1:
        tag(ctx, 540, 440, "THEN COME THE BOUNCES", GRNC, back(prog(t, T["bounces"] - 0.15, 0.3)), 44, -0.03, C["ink"])
        if t > T["Streak"] - 0.1:
            tag(ctx, 540, 530, "SELL... WAIT... MISS THE CLIMB", LCOL, back(prog(t, T["Streak"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    else:
        tag(ctx, 540, 440, "JULY 2010", C["white"], back(prog(t, T["By"] - 0.1, 0.3)), 44, -0.03, C["ink"])
        if t > T["gone"] - 0.15:
            tag(ctx, 540, 530, "LEAD GONE. FOR GOOD.", HCOL, back(prog(t, T["gone"] - 0.15, 0.3)), 48, 0.02, C["ink"])
    bunting(ctx, "2009 - 2010", t, s0, [GOLD, C["ink"], C["green"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: ("sad" if t > T["gone"] else "smug") if e != "talk" else e)


# ---------------------------------------------------------------- 8 2020: sells into the crash, rebuys lower, still behind
P0, P1 = di("2020-01-02"), di("2020-06-30")
SELL20, BUY20 = di("2020-02-27"), di("2020-03-27")


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 9, 0.5)
    if t < T["catch"] - 0.25:
        big_title(ctx, "2020", W / 2, 460, 130, C["white"], back(prog(t, s0 + 0.03, 0.3)), 900, -0.03, 16)
        k = ease_io(prog(t, T["sells"] - 0.2, max(0.6, T["lower"] - T["sells"] + 0.4)))
        up = int(P0 + 2 + (P1 - P0 - 2) * k)
        box = (150, 570, 780, 330)
        card(ctx, box[0] - 20, box[1] - 20, box[2] + 40, box[3] + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
        seg = CL[P0:P1 + 1]; vlo, vhi = float(seg.min()) * 0.95, float(seg.max()) * 1.05
        xs, ys = series_xy(CL, P0, P1, up, box, vlo, vhi, 1)
        poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
        for lab, d in (("JAN", "2020-01-02"), ("MAR", "2020-03-02"), ("JUN", "2020-06-01")):
            text(ctx, lab, sx_of(di(d), P0, P1, box), box[1] + box[3] + 40, 24, C["white"], 0.7, MONO, True, "center")
        for idx, lab, col, tt, dy in ((SELL20, "SELL", LCOL, T["sells"], -70), (BUY20, "BUY", GRNC, T["rebuys"], 70)):
            if up >= idx and t > tt - 0.1:
                px_ = sx_of(idx, P0, P1, box); py_ = box[1] + box[3] - (CL[idx] - vlo) / (vhi - vlo) * box[3]
                pp = back(prog(t, tt - 0.1, 0.3))
                circle(ctx, px_, py_, 12, col, 1)
                tag(ctx, px_, py_ + dy, lab, col, pp, 34, 0, C["ink"])
        if t > T["lower"] - 0.1:
            tag(ctx, 540, 1060, "BOUGHT BACK 17% LOWER", GRNC, back(prog(t, T["lower"] - 0.1, 0.3)), 40, -0.02, C["ink"])
    else:
        up = race_idx(t, [(T["catch"] - 0.25, di("2019-12-31")), (s1 - 0.2, di("2020-12-31"))])
        race_chart(ctx, t, up, di("2021-06-30"), curtain=up + 1, years=(2005, 2010, 2015, 2020))
        tag(ctx, 540, 440, "...AND STILL CAN'T CATCH UP", HCOL, back(prog(t, T["catch"] - 0.2, 0.3)), 42, -0.03, C["ink"])
    bunting(ctx, "THE COVID CRASH", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: ("sad" if t > T["catch"] else "smug") if e != "talk" else e)


# ---------------------------------------------------------------- 9 remember day six -> 27 of 43 green
def d6_grid(ctx, t, t0, tg, x0, y0, a=1.0):
    """43 cards, one per five-day streak (by year); turn green/red on 'green'"""
    for k, (i, r6) in enumerate(zip(EVI, D6)):
        cx = x0 + (k % 9) * 100; cy = y0 + (k // 9) * 86
        pk = back(prog(t, t0 + k * 0.02, 0.25))
        if pk <= 0:
            continue
        col = (0x3A, 0x40, 0x48)
        if t > tg + k * 0.03:
            col = GRNC if r6 > 0 else REDC
        ctx.save(); ctx.translate(cx + 44, cy + 40); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -44, -38, 88, 76, col, a, 12, shadow=False, border=C["ink"])
        text(ctx, "'" + DATES[i].strftime("%y"), 0, 12, 30, C["ink"] if t > tg + k * 0.03 else C["white"], a, MONO, True, "center")
        ctx.restore()


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["After"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "DAY SIX?", W / 2, 560, 220, GOLD, r, 960, 0, 18)
        evidence(ctx, 540, 820, t, ease(prog(t, s0 + 0.2, 0.3)))
    else:
        big_title(ctx, "DAY 6 AFTER EVERY STREAK", W / 2, 440, 84, C["white"], back(prog(t, T["After"] - 0.1, 0.3)), 980, -0.02, 12)
        d6_grid(ctx, t, T["After"], T["green"], 90, 500)
        if t > T["twentyseven"] - 0.1:
            pp = back(prog(t, T["twentyseven"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1020); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "27 OF 43 CLOSED GREEN", 0, 0, fit(ctx, "27 OF 43 CLOSED GREEN", 96, 1000), GRNC, 1, HEAD, True, "center", outline=12, ocol=C["ink"])
            ctx.restore()
        if t > T["usually"] - 0.1:
            tag(ctx, 540, 1110, "IT SOLD RIGHT BEFORE THE BOUNCE", LCOL, back(prog(t, T["usually"] - 0.1, 0.3)), 36, 0.02, C["ink"])
    bunting(ctx, "DAY SIX", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["green"] else "smug") if e != "talk" else e, prop=prop_magnifier)


# ---------------------------------------------------------------- 10 score
def footnote(ctx, t):
    if t >= T["rev3"] - 0.1:
        a = back(prog(t, T["rev3"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 962); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"OTHER WAITS: 2 WEEKS {money(_R['scan']['10'])} (WON) · 3 MONTHS {money(_R['scan']['63'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 420, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 450, 900, 210, "A · SELLS AFTER 5 RED DAYS (0.05% FEES)", money(RULE_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 680, 900, 210, "B · SITS TIGHT", money(HOLD_V), HCOL, T["rev2"], t)
    if t >= T["rev2"]:
        stamp_box(ctx, ["WINNER"], 870, 700, T["rev2"] + 0.25, t, STAMP_GR, 210, 42, 0.1)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["FELT LIKE A WARNING..."], W / 2, 470, T["Five2"] - 0.05, t, STAMP_OR, 860, 66, -0.05)
    stamp_box(ctx, ["MOSTLY A DISCOUNT."], W / 2 + 10, 690, T["Mostly"] - 0.1, t, STAMP_GR, 860, 74, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    fb = back(prog(t, T["discount"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 865); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #33", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "question": s_question, "guess": s_guess, "clue": s_clue, "rules": s_rules, "crash": s_crash,
            "bounces": s_bounces, "y2020": s_y2020, "remember": s_remember, "score": s_score,
            "verdict": s_verdict, "loop": s_loop}


# ================================================================ #33 overrides: be greedy when others are fearful (VIX >= 30 -> buy)
LCOL = (0xFF, 0xB0, 0x2E)   # THE FEAR BUYER (amber)
def fear_gauge(ctx, cx, cy, s, t, val=0.86, a=1.0):
    """a pressure gauge with the needle in the red at ~5%"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 150, math.pi, 2 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*rgba((0x0C, 0x10, 0x1C), a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(10); ctx.stroke()
    for k, col in enumerate((GRNC, GOLD, REDC)):
        ctx.new_path(); ctx.arc(0, 0, 118, math.pi + k * math.pi / 3, math.pi + (k + 1) * math.pi / 3)
        ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(30); ctx.stroke()
    ang = math.pi + math.pi * (val + 0.04 * math.sin(t * 9))
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(math.cos(ang) * 120, math.sin(ang) * 120)
    ctx.set_source_rgba(*rgba(C["white"], a)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.restore()


P0, P1 = di("2020-01-02"), di("2020-06-30")



def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #33", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["didnt"] - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


# ---------------------------------------------------------------- 1 hook (frame 0: FEAR 30+ / BUY?)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2E, 0x0A, 0x30), (0x06, 0x02, 0x0A))
    god_rays(ctx, W / 2, 620, t, 0.08, GOLD, 14, 1400)
    for k in range(26):
        u = ((t * 0.6) + k / 26) % 1
        rect(ctx, (k * 157) % W, 1700 - u * 1800, 5, 5, GOLD, 0.25)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 270); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "FEAR", 0, 0, 190, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(520 + shake, 640); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "30+", 0, 0, 380, REDC, 1, HEAD, True, "center", outline=28, ocol=C["ink"])
    ctx.restore()
    bp = 1.0 + 0.12 * math.sin(math.pi * prog(tl, T["buy1"] - 0.1, 0.35))
    ctx.save(); ctx.translate(540, 850); ctx.rotate(0.03); ctx.scale(max(s_ * bp, 1e-3), max(s_ * bp, 1e-3))
    text(ctx, "BUY?", 0, 0, 190, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    gk = ease(prog(tl, T["hits"] - 0.2, 0.4))
    if gk > 0:
        fear_gauge(ctx, 170, 1060, 0.62 * gk + 1e-3, t, 0.18 + 0.7 * ease(prog(tl, T["hits"], 0.6)))
    if show_tag and tl >= T["thirty1"] - 0.1:
        tag(ctx, 540, 955, "VIX = WALL STREET'S FEAR GAUGE", C["cream"], back(prog(tl, T["thirty1"] - 0.1, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if e != "talk" else e, prop=prop_coin)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "tophat", lambda e: "shock", prop=prop_coin)


# ---------------------------------------------------------------- 2 guess
def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "BUY THE", "PANIC", LCOL, -230, ta), ("B", "JUST", "HOLD", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


XE1 = di("2009-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["spike"], di("2007-08-10"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"] - 0.4, T["B"], 420, T["B"] + 0.3)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def evidence(ctx, cx, cy, t, a=1.0, label="THE QUIET STRETCH"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "FROM ????  TO ????", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "ONE QUIET STRETCH", W / 2, 425, 104, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["quiet1"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("FEAR 30+", "BUY", GRNC, 290, T["buy2"]),
                                                 ("1 CALM YEAR", "SELL", LCOL, 790, T["year"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        if k == 0:
            arrow_up(ctx, -175, 0, 0.42, C["white"])
        else:
            arrow_down(ctx, -175, 0, 0.42, C["white"])
        text(ctx, title, 45, -12, fit(ctx, title, 52, 330), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 45, 62, fit(ctx, l1, 64, 330), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t < T["calm"] - 0.3:
        fear_gauge(ctx, 540, 1060, 0.5, t, 0.86)
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 5 at first: no fear, waits in cash
def s_wait(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x14, 0x2C), (0x03, 0x04, 0x0C))
    stars(ctx, t, 40, 160, 1200, 3, 0.7)
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2005 - 2007: NO FEAR", C["white"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["cash1"] - 0.15:
        tag(ctx, 540, 530, "IT SITS IN CASH", LCOL, back(prog(t, T["cash1"] - 0.15, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "WAITING", t, s0, [C["blue"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if e != "talk" else e)


# ---------------------------------------------------------------- 6 Aug 2007: fear spikes, it jumps in before the crash
def s_spike(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(T["jumps"] - 0.2, di("2007-08-16")), (T["Ouch"] + 0.2, di("2009-03-09"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "AUG 2007: FEAR HITS 30", C["red"], back(prog(t, T["seven"] - 0.15, 0.3)), 44, -0.03, C["white"])
    if t > T["jumps"] - 0.15:
        tag(ctx, 540, 530, "FIRST BUY... RIGHT BEFORE 2008", LCOL, back(prog(t, T["jumps"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    if t < T["jumps"]:
        fear_gauge(ctx, 860, 1060, 0.45, t, 0.9)
    bunting(ctx, "2007 - 2009", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: ("shock" if t > T["crash"] else "smug") if e != "talk" else e)


# ---------------------------------------------------------------- 7 holds on, buys every scare: 5 trades, 5 winners
def trade_cards(ctx, t, t0, tw, x0, y0):
    for k, tr in enumerate(TRD):
        cx = x0 + k * 182; cy = y0
        pk = back(prog(t, t0 + k * 0.12, 0.28))
        if pk <= 0:
            continue
        won = t > tw + k * 0.1
        ctx.save(); ctx.translate(cx + 80, cy + 70); ctx.rotate((-0.04, 0.03, -0.02, 0.04, -0.03)[k]); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -80, -70, 160, 140, GRNC if won else (0x3A, 0x40, 0x48), 1, 16, border=C["ink"])
        text(ctx, "BUY", 0, -30, 26, C["ink"] if won else C["white"], 1, TAGF, False, "center")
        text(ctx, tr[0][:4], 0, 20, 52, C["ink"] if won else C["white"], 1, HEAD, True, "center")
        if won:
            text(ctx, "WIN", 0, 58, 30, C["ink"], 1, HEAD, True, "center")
        ctx.restore()


def s_trades(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x2A, 0x1C), (0x02, 0x0A, 0x06))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GRNC, 0.12)
    if t < T["So"] - 0.1:
        big_title(ctx, "EVERY SCARE AFTER", W / 2, 440, 100, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
        trade_cards(ctx, t, T["Five"] - 0.1, T["winners"] - 0.1, 90, 560)
        if t > T["winners"] - 0.1:
            pp = back(prog(t, T["winners"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "5 TRADES · 5 WINNERS", 0, 0, fit(ctx, "5 TRADES · 5 WINNERS", 100, 1000), GRNC, 1, HEAD, True, "center", outline=12, ocol=C["ink"])
            ctx.restore()
    else:
        big_title(ctx, "SO IT WINS?", W / 2, 640, 180, GOLD, back(prog(t, T["So"] - 0.1, 0.3)), 980, -0.03, 18)
        trade_cards(ctx, t, -10, -10, 90, 760)
    bunting(ctx, "PERFECT RECORD", t, s0, [GOLD, C["ink"], C["green"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


# ---------------------------------------------------------------- 8 remember the quiet stretch: Dec 2012 - Aug 2015 in cash, market +40%
def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["From"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THAT QUIET", W / 2, 520, 170, GOLD, r, 960, 0, 16)
        big_title(ctx, "STRETCH?", W / 2, 690, 150, C["white"], r, 980, 0, 14)
        evidence(ctx, 540, 900, t, ease(prog(t, s0 + 0.2, 0.3)))
    else:
        x0 = di("2012-01-03"); xe = di("2015-12-31")
        up = race_idx(t, [(T["From"], QA0), (T["Almost"] + 0.4, QA1)])
        race_chart(ctx, t, up, xe, years=(2012, 2013, 2014, 2015), x0=x0)
        tag(ctx, 540, 440, "DEC 2012 - AUG 2015: NO FEAR", C["white"], back(prog(t, T["From"] - 0.1, 0.3)), 40, -0.03, C["ink"])
        if t > T["Almost"] - 0.1:
            tag(ctx, 540, 530, "ALMOST 3 YEARS IN CASH", LCOL, back(prog(t, T["Almost"] - 0.1, 0.3)), 44, 0.02, C["ink"])
        if t > T["forty"] - 0.1:
            pp = back(prog(t, T["forty"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1060); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "MARKET +40% WITHOUT IT", 0, 0, fit(ctx, "MARKET +40% WITHOUT IT", 92, 1000), HCOL, 1, HEAD, True, "center", outline=12, ocol=C["ink"])
            ctx.restore()
    bunting(ctx, "THE QUIET STRETCH", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["forty"] else "smug") if e != "talk" else e, prop=prop_magnifier)


# ---------------------------------------------------------------- 9 score
def footnote(ctx, t):
    if t >= T["rev3"] - 0.1:
        a = back(prog(t, T["rev3"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 962); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"12 VARIANTS (VIX 25-40, HOLD 3M-2Y): ALL LOST · BEST {money(max(_R['scan'].values()))}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 420, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 450, 900, 210, "A · BUYS WHEN FEAR HITS 30 (0.05% FEES)", money(RULE_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 680, 900, 210, "B · JUST HOLDS", money(HOLD_V), HCOL, T["rev2"], t)
    if t >= T["rev2"]:
        stamp_box(ctx, ["WINNER"], 870, 700, T["rev2"] + 0.25, t, STAMP_GR, 210, 42, 0.1)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["GREEDY IN FEAR: WORKED."], W / 2, 470, T["Being"] - 0.05, t, STAMP_GR, 860, 64, -0.05)
    stamp_box(ctx, ["WAITING FOR FEAR: DIDN'T."], W / 2 + 10, 690, T["Waiting"] - 0.1, t, STAMP_OR, 860, 64, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    fb = back(prog(t, T["didnt"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 865); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #34", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "clue": s_clue, "rules": s_rules, "wait": s_wait, "spike": s_spike,
            "trades": s_trades, "remember": s_remember, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #34 overrides (8% off the record: buy monthly, or wait for dips?)
LCOL = (0xFF, 0x8A, 0x3D)   # B: WAITS FOR DIPS (orange)
TAGC = (0xF5, 0xE6, 0xC8)


def price_tag(ctx, cx, cy, s, label, col=TAGC, fg=None, a=1.0, rot=-0.12):
    """a shop price tag with a string hole"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-150, -60); ctx.line_to(110, -60); ctx.line_to(160, 0); ctx.line_to(110, 60); ctx.line_to(-150, 60); ctx.close_path()
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.save(); ctx.translate(8, 10); ctx.fill_preserve(); ctx.restore(); ctx.new_path()
    ctx.move_to(-150, -60); ctx.line_to(110, -60); ctx.line_to(160, 0); ctx.line_to(110, 60); ctx.line_to(-150, 60); ctx.close_path()
    ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.arc(118, 0, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(7); ctx.stroke()
    text(ctx, label, -20, 26, fit(ctx, label, 74, 240), fg or C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_tag(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.15
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + 70, y - 120)
    ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(5); ctx.stroke()
    price_tag(ctx, x + 70, y - 190, 0.62, "-8%", REDC, C["white"], 1, -1.35 + sw)


def jar(ctx, cx, cy, s, fill, t, label=None, a=1.0):
    """a glass cash jar that fills with bills (fill 0..1)"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -130, -170, 260, 330, (0x9F, 0xD8, 0xF0), 0.25 * a, 40, shadow=False, border=C["white"])
    h = 300 * clamp(fill)
    for k in range(int(h // 22)):
        yy = 150 - 22 * (k + 1) + 4
        rect(ctx, -110 + (k % 2) * 8, yy, 212, 18, GRNC if k % 3 else (0x16, 0xB0, 0x6A), a)
        rect(ctx, -20 + (k % 2) * 8, yy + 4, 30, 10, (0x0B, 0x5A, 0x34), a)
    rect(ctx, -110, -200, 220, 34, (0x8B, 0x5A, 0x2B), a)
    if label:
        text(ctx, label, 0, 230, fit(ctx, label, 64, 420), GOLD, a, HEAD, True, "center", outline=10, ocol=C["ink"])
    ctx.restore()


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #34", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(A_V), 805, 78, fit(ctx, money(A_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["eighteen"] - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    i = s0_   # orange bands = B is sitting on a cash pile (>= $1,000)
    while i <= min(up, xe):
        if not INN[i]:
            j = i
            while j <= min(up, xe) and not INN[j]:
                j += 1
            xa = sx_of(i, s0_, xe, RBOX); xb = sx_of(j, s0_, xe, RBOX)
            rect(ctx, xa, by, max(2, xb - xa), bh, LCOL, 0.22 * a)
            i = j
        i += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(4000.0, 1.12 * float(max(np.nanmax(AV[s0_:hi]), np.nanmax(BW[s0_:hi]))))
    vmin = 0.0
    xs, ys = series_xy(PUTV, s0_, xe, up, RBOX, vmin, vmax, 3)
    for q in range(0, len(xs) - 1, 2):
        poly(ctx, xs[q:q + 2], ys[q:q + 2], C["white"], 3, 0.45)
    tips = []
    for arr, col in ((AV, HCOL), (BW, LCOL)):
        xs, ys = series_xy(arr, s0_, xe, up, RBOX, vmin, vmax, 3)
        poly(ctx, xs, ys, col, 8, 1, glow=True)
        tips.append((xs[-1], ys[-1]))
    (hx, hy), (lx, ly) = tips
    off = 0 if abs(hy - ly) > 60 else 60
    mini_rocco(ctx, hx, hy - 4 - off, 4, "tophat", t, "smug", False, True)
    mini_rocco(ctx, lx, ly - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("A · BUYS MONTHLY", HCOL), ("B · WAITS FOR DIPS", LCOL))):
        rect(ctx, bx + bw - 350, by + bh - 62 + k * 34, 30, 10, col)
        text(ctx, lab, bx + bw - 310, by + bh - 50 + k * 34, 24, col, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + bh - 40, 30, 18, LCOL, 0.35)
    text(ctx, "= B WAITS IN CASH", bx + 60, by + bh - 24, 22, C["white"], 0.8, MONO, True, "left")


XE1 = di("2007-12-31"); XE2 = N - 1
XE3 = di("2013-12-31")


# ---------------------------------------------------------------- 1 hook (frame 0: S&P / -8% / BUY NOW?)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x08, 0x14), (0x08, 0x02, 0x06))
    god_rays(ctx, W / 2, 620, t, 0.08, REDC, 14, 1400)
    for k in range(26):
        u = ((t * 0.6) + k / 26) % 1
        rect(ctx, (k * 157) % W, 1700 - u * 1800, 5, 5, GOLD, 0.25)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 285); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "S&P", 0, 0, 200, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(520 + shake, 660); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "-8%", 0, 0, 400, REDC, 1, HEAD, True, "center", outline=28, ocol=C["ink"])
    ctx.restore()
    bp = 1.0 + 0.12 * math.sin(math.pi * prog(tl, T["Buy"] - 0.1, 0.35))
    ctx.save(); ctx.translate(540, 885); ctx.rotate(0.03); ctx.scale(max(s_ * bp, 1e-3), max(s_ * bp, 1e-3))
    text(ctx, "BUY NOW?", 0, 0, 180, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= T["record"] - 0.1:
        tag(ctx, 540, 965, "FROM ITS RECORD · 6 RED DAYS IN A ROW", C["cream"], back(prog(tl, T["record"] - 0.1, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_tag)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_tag)


# ---------------------------------------------------------------- 2 guess
def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "BUY", "MONTHLY", HCOL, -230, ta), ("B", "WAIT FOR", "DIPS", LCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["summer"], di("2007-08-10"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"] - 0.4, T["B"], 420, T["B"] + 0.3)
    if t < T["B"] - 0.2:
        price_tag(ctx, 540, 860, 1.1 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, "-8%", REDC, C["white"], 1, -0.1 + 0.05 * math.sin(t * 5))
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def evidence(ctx, cx, cy, t, a=1.0, label="THE PRICE TAG"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "PAID: $???.??", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "ONE PRICE TAG", W / 2, 425, 110, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["tag1"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("$500 A MONTH", "BUY NOW", HCOL, 290, T["five"]),
                                                 ("$500 TO CASH", "BUY AT -8%", LCOL, 790, T["eight2"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        text(ctx, "A" if k == 0 else "B", -175, 40, 110, C["ink"], 1, HEAD, True, "center")
        text(ctx, title, 45, -12, fit(ctx, title, 52, 330), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 45, 62, fit(ctx, l1, 60, 330), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


# ---------------------------------------------------------------- 5 2005-2007: no dip, the cash pile grows
def s_wait(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x14, 0x2C), (0x03, 0x04, 0x0C))
    stars(ctx, t, 40, 160, 1200, 3, 0.7)
    race_chart(ctx, t, RACE1(t), XE1)
    tag(ctx, 540, 440, "2005 - 2007: NO 8% DIP", C["white"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["cash"] - 0.15:
        fill = clamp(prog(t, T["cash"] - 0.1, T["sixteen"] - T["cash"] + 0.2))
        jar(ctx, 860, 1500, 0.62 * back(prog(t, T["cash"] - 0.15, 0.35)) + 1e-3, fill, t,
            "$16,000 WAITING" if t > T["sixteen"] - 0.1 else None)
    bunting(ctx, "WAITING", t, s0, [C["blue"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if e != "talk" else e)


# ---------------------------------------------------------------- 6 summer 2007: the dip comes, all in... then 2008
def s_summer(ctx, t, s0, s1):
    if t < T["Then"] - 0.1:
        bg_fill(ctx, (0x4A, 0x2A, 0x10), (0x12, 0x08, 0x04))
        sun(ctx, 900, 250, 70, t, 0.8)
    else:
        rain_bg(ctx, t)
    pts = [(T["dip2"] - 0.2, di("2007-08-16")), (T["Then"], di("2007-10-09")), (T["crushes"] + 0.5, di("2009-03-09"))]
    xe = di("2009-12-31")
    race_chart(ctx, t, race_idx(t, pts), xe, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "AUG 2007: -9% FROM THE RECORD", C["red"], back(prog(t, T["dip2"] - 0.15, 0.3)), 40, -0.03, C["white"])
    if T["spends"] - 0.15 < t < T["Then"] - 0.1:
        tag(ctx, 540, 530, "ALL $16,000 IN!", GRNC, back(prog(t, T["spends"] - 0.15, 0.3)), 48, 0.02, C["ink"])
    if t > T["eight3"] - 0.15:
        tag(ctx, 540, 530, "2008: BOTH CRUSHED", LCOL, back(prog(t, T["eight3"] - 0.15, 0.3)), 48, 0.02, C["ink"])
    bunting(ctx, "2007 - 2009", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire" if t > T["Then"] else "party", lambda e: ("shock" if t > T["crushes"] else "smug") if e != "talk" else e,
          prop=prop_umbrella if t > T["Then"] else prop_flag)


# ---------------------------------------------------------------- 7 the strange part: calm market, B waits again
def s_calm(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x2A, 0x1C), (0x02, 0x0A, 0x06))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GRNC, 0.12)
    pts = [(T["After"], di("2009-03-09")), (T["waits"] + 0.3, di("2013-03-28"))]
    race_chart(ctx, t, race_idx(t, pts), XE3, years=(2005, 2009, 2013))
    if t < T["After"] - 0.1:
        big_title(ctx, "THE STRANGE PART", W / 2, 470, 100, GOLD, back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    else:
        tag(ctx, 540, 440, "2009 - 2013: BOTH BUY EVERY MONTH", C["white"], back(prog(t, T["After"] - 0.1, 0.3)), 36, -0.03, C["ink"])
    if t > T["waits"] - 0.15:
        tag(ctx, 540, 530, "2013: B WAITS AGAIN...", LCOL, back(prog(t, T["waits"] - 0.15, 0.3)), 46, 0.02, C["ink"])
    bunting(ctx, "2009 - 2013", t, s0, [GOLD, C["ink"], C["green"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e)


# ---------------------------------------------------------------- 8 remember the price tag: waited 2.5 years, paid +36% (adj)
def wait_chart(ctx, box, t, k, a=1.0):
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    i0, i1 = di("2012-12-03"), di("2015-10-30")
    seg = OP[i0:i1 + 1]
    vmin, vmax = float(seg.min()) * 0.95, float(seg.max()) * 1.05
    up = int(i0 + (i1 - i0) * clamp(k))
    xs, ys = series_xy(OP, i0, i1, max(up, i0 + 2), box, vmin, vmax, 2)
    poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    for yr in (2013, 2014, 2015):
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), i0, i1, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    for idx, lab, col in ((QA0, "DAY ONE", HCOL), (QA1, "THE 'SALE'", REDC)):
        if up >= idx:
            x = sx_of(idx, i0, i1, box); y = sy_of(OP[idx], vmin, vmax, box)
            ctx.new_path(); ctx.arc(x, y, 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
            rect(ctx, x - 2, y + (20 if idx == QA0 else -110), 4, 90, col, a)
            text(ctx, lab, x + (10 if idx == QA0 else -10), y + (140 if idx == QA0 else -125), 30, col, a, MONO, True, "left" if idx == QA0 else "right",
                 outline=6, ocol=C["ink"])
    if up >= QA0:
        xa = sx_of(QA0, i0, i1, box); xb = sx_of(min(up, QA1), i0, i1, box)
        rect(ctx, xa, by, max(2, xb - xa), bh, LCOL, 0.2 * a)


def wait_tags(ctx, t, t0, tr, x0, y0):
    for k, (lab, a_, b_) in enumerate(WAITS):
        cx = x0 + (k % 3) * 310; cy = y0 + (k // 3) * 170
        pk = back(prog(t, t0 + k * 0.1, 0.28))
        if pk <= 0:
            continue
        red = t > tr + k * 0.08
        price_tag(ctx, cx, cy, 0.85 * pk + 1e-3, lab, REDC if red else TAGC, C["white"] if red else C["ink"], 1, (-0.1, 0.06, -0.04, 0.08, -0.07, 0.03)[k])


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["He"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THAT PRICE", W / 2, 520, 170, GOLD, r, 960, 0, 16)
        big_title(ctx, "TAG?", W / 2, 690, 170, C["white"], r, 980, 0, 14)
        evidence(ctx, 540, 900, t, ease(prog(t, s0 + 0.2, 0.3)))
    elif t < T["Every"] - 0.12:
        k = prog(t, T["He"], T["sale1"] - T["He"] + 0.6)
        wait_chart(ctx, RBOX, t, k)
        tag(ctx, 540, 440, "FEB 2013 - AUG 2015: B WAITS", C["white"], back(prog(t, T["He"] - 0.1, 0.3)), 40, -0.03, C["ink"])
        if t > T["half"] - 0.1:
            tag(ctx, 540, 530, "2 1/2 YEARS OF CASH", LCOL, back(prog(t, T["half"] - 0.1, 0.3)), 44, 0.02, C["ink"])
        if t > T["thirtysix"] - 0.1:
            pp = back(prog(t, T["thirtysix"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1050); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "PAID +36% MORE", 0, 0, fit(ctx, "PAID +36% MORE", 110, 1000), REDC, 1, HEAD, True, "center", outline=12, ocol=C["ink"])
            ctx.restore()
            s_ = f"DIVIDEND-ADJUSTED PRICE · RAW SPY PRICE +{RAW_RISE * 100:.0f}%"
            text(ctx, s_, 540, 1112, fit(ctx, s_, 26, 900, MONO), C["white"], 0.85 * pp, MONO, True, "center", outline=5, ocol=C["ink"])
    else:
        big_title(ctx, "EVERY LONG WAIT", W / 2, 470, 104, C["white"], back(prog(t, T["Every"] - 0.1, 0.3)), 980, -0.02, 12)
        wait_tags(ctx, t, T["Every"] - 0.05, T["ended"] - 0.1, 230, 650)
        if t > T["Every"] + 1.2:
            s_ = "6 OF 6 WAITS (6+ MONTHS): THE 'DIP' COST MORE"
            text(ctx, s_, 540, 1010, fit(ctx, s_, 40, 980, MONO), GOLD, back(prog(t, T["Every"] + 1.2, 0.3)), MONO, True, "center", outline=6, ocol=C["ink"])
    bunting(ctx, "THE PRICE TAG", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["thirtysix"] else "smug") if e != "talk" else e, prop=prop_magnifier)


# ---------------------------------------------------------------- 9 score
def footnote(ctx, t):
    if t >= T["rev3"] - 0.1:
        a = back(prog(t, T["rev3"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 962); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"6 DIP TRIGGERS (-3% TO -20%): ALL BEHIND · BEST {money(BEST_SCAN)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$120,000 PUT IN EACH · 2005 TO 2024", W / 2, 420, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 450, 900, 210, "A · BUYS EVERY MONTH (0.05% FEES)", money(A_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 680, 900, 210, "B · WAITS FOR -8% DIPS", money(B_V), LCOL, T["rev2"], t)
    if t >= T["rev2"]:
        stamp_box(ctx, ["WINNER"], 870, 470, T["rev2"] + 0.25, t, STAMP_GR, 210, 42, 0.1)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["THE 'SALE' COST", "-" + money(GAP_V)], W / 2, 520, T["The2"] - 0.05, t, STAMP_OR, 860, 70, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1085)
    fb = back(prog(t, T["eighteen"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #35", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "clue": s_clue, "rules": s_rules, "wait": s_wait, "summer": s_summer,
            "calm": s_calm, "remember": s_remember, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #35 overrides (the 1% fee)
LCOL = (0xFF, 0x8A, 0x3D)   # 1% FEE (orange)
ENVC = (0xF3, 0xEC, 0xDC)


def envelope(ctx, cx, cy, s, label=None, a=1.0, rot=-0.08, col=ENVC, stampc=REDC):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -170, -110, 340, 220, col, a, 12, border=C["ink"])
    ctx.new_path(); ctx.move_to(-170, -110); ctx.line_to(0, 10); ctx.line_to(170, -110)
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(7); ctx.stroke()
    rect(ctx, 100, -95, 52, 60, stampc, a)
    text(ctx, "BILL", -100, 85, 44, C["ink"], a, HEAD, True, "center")
    if label:
        text(ctx, label, 40, 85, fit(ctx, label, 44, 200, MONO), REDC, a, MONO, True, "center")
    ctx.restore()


def prop_bill(ctx, x, y, px, t):
    envelope(ctx, x + 60, y - 170 + math.sin(t * 3) * 8, 0.5, None, 1, -0.25 + 0.08 * math.sin(t * 4))


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev4"]
    tag(ctx, 160, 66, "CASE #35", C["cream"], a, 26, -0.03)
    text(ctx, "REAL COST:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev4"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(GAP_V), 805, 78, fit(ctx, money(GAP_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["fifth"] - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(NF[s0_:hi]), np.nanmax(FE[s0_:hi]))))
    vmin = 5000.0
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    xa = sx_of(s0_, s0_, xe, RBOX)
    xs1, ys1 = series_xy(NF, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(FE, s0_, xe, up, RBOX, vmin, vmax, 3)
    ctx.new_path(); ctx.move_to(xs1[0], ys1[0])
    for x, y in zip(xs1, ys1):
        ctx.line_to(x, y)
    for x, y in zip(xs2[::-1], ys2[::-1]):
        ctx.line_to(x, y)
    ctx.close_path(); ctx.set_source_rgba(*rgba(REDC, 0.35 * a)); ctx.fill()
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 8, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "smug", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("NO FEE", HCOL), ("1% FEE A YEAR", LCOL))):
        rect(ctx, bx + 30, by + 22 + k * 34, 30, 10, col)
        text(ctx, lab, bx + 70, by + 34 + k * 34, 24, col, 1, MONO, True, "left")
    rect(ctx, bx + bw - 330, by + bh - 40, 30, 18, REDC, 0.45)
    text(ctx, "= THE GAP", bx + bw - 290, by + bh - 24, 22, C["white"], 0.8, MONO, True, "left")


XE1 = di("2007-12-31"); XE2 = N - 1


# ---------------------------------------------------------------- 1 hook (frame 0: 1% FEE: / 240 / BILLS)
def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0A, 0x2A, 0x2E), (0x02, 0x08, 0x0A))
    god_rays(ctx, W / 2, 620, t, 0.08, GOLD, 14, 1400)
    for k in range(26):
        u = ((t * 0.6) + k / 26) % 1
        rect(ctx, (k * 157) % W, 1700 - u * 1800, 5, 5, GOLD, 0.25)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 275); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "1% FEE:", 0, 0, 180, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(530 + shake, 660); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "240", 0, 0, 400, GOLD, 1, HEAD, True, "center", outline=28, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 880); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "BILLS", 0, 0, 190, REDC, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= T["bills1"] - 0.1:
        tag(ctx, 540, 965, "ONE EVERY MONTH · 20 YEARS", C["cream"], back(prog(tl, T["bills1"] - 0.1, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if e != "talk" else e, prop=prop_bill)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "tophat", lambda e: "shock", prop=prop_bill)


def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "COSTS A", "LITTLE", GRNC, -230, ta), ("B", "COSTS", "A LOT", REDC, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["year1"], di("2005-12-30")), (SC["crash"], di("2007-10-09"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    ab_cards2(ctx, t, T["A"] - 0.4, T["B"], 420, T["B"] + 0.3)
    if t < T["B"] - 0.2:
        envelope(ctx, 540, 860, 1.2 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, "1%", 1, -0.08 + 0.05 * math.sin(t * 5))
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def evidence(ctx, cx, cy, t, a=1.0, label="THE HIDDEN COST"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "NOT ON ANY BILL", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "THE WORST COST", W / 2, 425, 110, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["never"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("$10,000 IN SPY", "NO FEE", HCOL, 290, T["ten"]),
                                                 ("$10,000 IN SPY", "1% A YEAR", LCOL, 790, T["fee2"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, -12, fit(ctx, title, 52, 420), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 0, 62, fit(ctx, l1, 66, 420), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1)
    bunting(ctx, "THE SETUP", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def s_year1(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x14), (0x03, 0x08, 0x04))
    sun(ctx, 900, 250, 60, t, 0.6)
    race_chart(ctx, t, RACE1(t), XE1)
    tag(ctx, 540, 440, f"2005: 12 BILLS = ${YEARLY[2005]}", C["white"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["Who"] - 0.15:
        tag(ctx, 540, 530, "WHO WOULD NOTICE?", GOLD, back(prog(t, T["Who"] - 0.15, 0.3)), 48, 0.02, C["ink"])
    for k in range(5):
        pk = back(prog(t, s0 + 0.3 + k * 0.25, 0.3))
        if pk > 0:
            envelope(ctx, 640 + (k % 3) * 120, 1480 + (k // 3) * 110, 0.42 * pk + 1e-3, None, 1, (-0.2, 0.1, -0.05, 0.15, -0.1)[k])
    bunting(ctx, "YEAR ONE", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.2, di("2007-10-09")), (T["crashes"] + 0.6, di("2009-03-09"))]
    race_chart(ctx, t, race_idx(t, pts), di("2009-12-31"), years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: THE MARKET CRASHES", C["red"], back(prog(t, T["eight"] - 0.15, 0.3)), 44, -0.03, C["white"])
    if t > T["still"] - 0.15:
        tag(ctx, 540, 530, "THE BILL STILL ARRIVES", LCOL, back(prog(t, T["still"] - 0.15, 0.3)), 48, 0.02, C["ink"])
        envelope(ctx, 300, 1500, 0.6 * back(prog(t, T["still"] - 0.1, 0.35)) + 1e-3, "2008", 1, -0.12 + 0.04 * math.sin(t * 6))
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_umbrella)


def fee_bars(ctx, t, t0, x0, y0, w, h, a=1.0):
    mx = max(YEARLY.values())
    bw = w / 20
    for k, yr in enumerate(range(2005, 2025)):
        pk = ease(prog(t, t0 + k * 0.08, 0.3))
        if pk <= 0:
            continue
        hh = h * YEARLY[yr] / mx * pk
        rect(ctx, x0 + k * bw + 3, y0 + h - hh, bw - 6, hh, REDC if yr != 2008 else LCOL, a)
    text(ctx, "2005", x0, y0 + h + 34, 24, C["white"], 0.75, MONO, True, "left")
    text(ctx, "2024", x0 + w, y0 + h + 34, 24, C["white"], 0.75, MONO, True, "right")
    text(ctx, "YEARLY FEE BILL", x0 + w / 2, y0 - 16, 26, GOLD, a, MONO, True, "center", outline=5, ocol=C["ink"])


def s_bull(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x2A, 0x1C), (0x02, 0x0A, 0x06))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GRNC, 0.12)
    pts = [(s0 + 0.2, di("2009-03-09")), (T["grow"] + 0.6, di("2021-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2021-12-31"), years=(2005, 2010, 2015, 2020))
    tag(ctx, 540, 440, "2009 - 2021: THE BULL MARKET", C["white"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["bills2"] - 0.15:
        tag(ctx, 540, 530, "...AND THE BILLS GROW", LCOL, back(prog(t, T["bills2"] - 0.15, 0.3)), 46, 0.02, C["ink"])
        fee_bars(ctx, t, T["bills2"] - 0.1, 560, 1420, 440, 200)
    bunting(ctx, "THE BULL RUN", t, s0, [GOLD, C["ink"], C["green"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 40, 160, 1200, 7, 0.7)
    if t < T["Each"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THE COST NO", W / 2, 520, 150, GOLD, r, 960, 0, 16)
        big_title(ctx, "BILL SHOWS?", W / 2, 690, 150, C["white"], r, 980, 0, 14)
        evidence(ctx, 540, 900, t, ease(prog(t, s0 + 0.2, 0.3)))
    else:
        tag(ctx, 540, 450, "$1 OF FEES PAID IN 2005...", C["white"], back(prog(t, T["Each"] - 0.1, 0.3)), 44, -0.03, C["ink"])
        coin(ctx, 540, 640, 80 * back(prog(t, T["dollar"] - 0.15, 0.35)) + 1e-3, t)
        if t > T["stopped"] - 0.1:
            tag(ctx, 540, 790, "...STOPPED GROWING", REDC, back(prog(t, T["stopped"] - 0.1, 0.3)), 44, 0.03, C["white"])
        if t > T["Left"] - 0.1:
            for k in range(7):
                pk = back(prog(t, T["Left"] + k * 0.18, 0.3))
                if pk > 0:
                    coin(ctx, 150 + k * 130, 930, 48 * pk + 1e-3, t + k)
        if t > T["seven"] - 0.1:
            pp = back(prog(t, T["seven"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "INVESTED: ~$7 BY 2024", 0, 0, fit(ctx, "INVESTED: ~$7 BY 2024", 96, 1000), HCOL, 1, HEAD, True, "center", outline=12, ocol=C["ink"])
            ctx.restore()
    bunting(ctx, "THE HIDDEN COST", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: ("shock" if t > T["seven"] else "smug") if e != "talk" else e, prop=prop_magnifier)


def footnote(ctx, t):
    if t >= T["Real"] - 0.1:
        a = back(prog(t, T["Real"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -460, -42, 920, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"0.5% FEE: {money(SCAN['0.005'])} · 2% FEE: {money(SCAN['0.02'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 870, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 IN SPY · 2005 TO 2024", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "NO FEE", money(NF_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "1% FEE A YEAR", money(FE_V), LCOL, T["rev2"], t)
    if t > T["Bills"] - 0.1:
        tag(ctx, 300, 880, f"BILLS: {money(PAID_V)}", C["cream"], back(prog(t, T["Bills"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["Real"] - 0.1:
        tag(ctx, 780, 880, f"REAL COST: {money(GAP_V)}", REDC, back(prog(t, T["Real"] - 0.1, 0.3)), 40, 0.03, C["white"])
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["1% A YEAR ATE", f"{_R['share_of_gain_lost'] * 100:.0f}% OF THE GAINS"], W / 2, 520, T["One3"] - 0.05, t, STAMP_OR, 860, 70, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["fifth"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #36", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "clue": s_clue, "rules": s_rules, "year1": s_year1, "crash": s_crash,
            "bull": s_bull, "remember": s_remember, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #36 overrides (S&P correction: sell at -10%, buy back at -20% or a new record)
LCOL = (0xFF, 0x8A, 0x3D)   # CORRECTION RULE (orange)
TAGC = (0xF5, 0xE6, 0xC8)


def prop_tag36(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.15
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + 70, y - 120)
    ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(5); ctx.stroke()
    price_tag(ctx, x + 70, y - 190, 0.62, "-10%", REDC, C["white"], 1, -1.35 + sw)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #36", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(RULE_V), 805, 78, fit(ctx, money(RULE_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["loses"] - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for i0, i1 in ZONES:
        if i0 > up or i1 < s0_ or i0 > xe:
            continue
        xa = sx_of(max(i0, s0_), s0_, xe, RBOX); xb = sx_of(min(i1, up, xe), s0_, xe, RBOX)
        rect(ctx, xa, by, max(2, xb - xa), bh, LCOL, 0.18 * a)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.9 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 3)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 8, 1, glow=True)
    for lst, col, lab in ((SELLS, REDC, "SELL"), (BUYS, GRNC, "BUY")):
        for i in lst:
            if s0_ <= i <= up and i <= xe:
                sx = sx_of(i, s0_, xe, RBOX); sy = by + bh - (SV[i] - vmin) / (vmax - vmin) * bh
                ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill_preserve()
                ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "smug", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("B: RIDE IT OUT", HCOL), ("A: BAIL AT -10%", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = di("2019-06-28")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x0C, 0x14), (0x08, 0x02, 0x06))
    god_rays(ctx, W / 2, 620, t, 0.09, REDC, 14, 1400)
    for k in range(30):
        u = ((t * 0.3) + k / 30) % 1
        rect(ctx, (k * 137) % W, u * 1500, 4, 40, (0xFF, 0x80, 0x80), 0.14)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 285); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "-10% OFF", 0, 0, fit(ctx, "-10% OFF", 170, 980), C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 445); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "A RECORD:", 0, 0, 120, GOLD, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(520 + shake, 830); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "6", 0, 0, 430, REDC, 1, HEAD, True, "center", outline=30, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 1010); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "TIMES", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= T["times"] - 0.1:
        tag(ctx, 540, 1110, "SPY · 2005 TO 2024", C["cream"], back(prog(tl, T["times"] - 0.1, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_tag36)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_tag36)


def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "BAIL OUT", "AT -10%", LCOL, -230, ta), ("B", "RIDE IT", "OUT", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, -12, fit(ctx, l1, 56, 250), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 60, 52, fit(ctx, l2, 56, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["rules"], di("2007-10-09")), (SC["y2008"], di("2007-12-31"))])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE CHRISTMAS EVE"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "DEC 24, 20??", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def xmas_tree(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for k, (w, y) in enumerate(((150, -40), (120, -120), (90, -190))):
        ctx.new_path(); ctx.move_to(-w, y + 70); ctx.line_to(w, y + 70); ctx.line_to(0, y - 40); ctx.close_path()
        ctx.set_source_rgba(*rgba((0x1E, 0x9E, 0x5A), a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(6); ctx.stroke()
    rect(ctx, -22, 30, 44, 50, (0x8B, 0x5A, 0x2B), a)
    for k in range(9):
        bx_ = ((k * 53) % 200) - 100; by_ = -150 + (k * 37) % 190
        on = (int(t * 4) + k) % 3 != 0
        ctx.new_path(); ctx.arc(bx_ * (0.4 + (by_ + 150) / 400), by_, 9, 0, 2 * math.pi)
        ctx.set_source_rgba(*rgba((GOLD, REDC, C["white"])[k % 3], a if on else 0.35 * a)); ctx.fill()
    ctx.save(); ctx.translate(0, -235); ctx.rotate(t * 0.8); text(ctx, "*", 0, 40, 110, GOLD, a, HEAD, True, "center"); ctx.restore()
    ctx.restore()


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards2(ctx, t, T["A"] - 0.5, T["B"] - 0.1, 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Christmas"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    if t > T["Eve"] - 0.1:
        xmas_tree(ctx, 860, 1520, 0.9 * back(prog(t, T["Eve"] - 0.1, 0.35)) + 1e-3, t)
    if t < T["B"] - 0.2:
        price_tag(ctx, 540, 860, 1.4 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, "-10%", REDC, C["white"], 1, -0.1 + 0.05 * math.sin(t * 5))
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "ONE NIGHT DECIDES IT", W / 2, 425, 104, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["Christmas"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    xmas_tree(ctx, 860, 1520, 0.9 * back(prog(t, T["Eve"] - 0.1, 0.35)) + 1e-3, t)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_news(ctx, t, s0, s1):
    bg_fill(ctx, (0x30, 0x08, 0x10), (0x06, 0x02, 0x04))
    for k in range(3):
        rect(ctx, 0, 300 + k * 6, W, 3, REDC, 0.25)
    ticker = "S&P 500 -3.7%  ·  NASDAQ -5.3%  ·  WORST WEEK IN 18+ MONTHS  ·  "
    xo = -((t - s0) * 260) % 1400
    rect(ctx, 0, 1760, W, 64, (0x05, 0x05, 0x05), 0.9)
    for j in range(3):
        text(ctx, ticker, xo + j * 1400, 1805, 34, GOLD, 1, MONO, True, "left")
    tag(ctx, 540, 450, "FRIDAY, NOV 20", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    p = back(prog(t, s0 + 0.2, 0.35))
    big_title(ctx, "S&P 500: -3.7%", W / 2, 640, 170, REDC, p, 980, -0.03, 16)
    p2 = back(prog(t, s0 + 0.8, 0.35))
    if p2 > 0:
        tag(ctx, 540, 770, "WEEK: -8.6%", C["white"], p2, 50, 0.03, C["ink"])
    if t > T["correction"] - 0.15:
        stamp_box(ctx, ["CORRECTION", ">10% BELOW THE OCT 6 RECORD"], W / 2, 960, T["correction"] - 0.1, t, STAMP_OR, 900, 64, -0.05)
    bunting(ctx, "THE NEWS", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("SELL", "SPY -10% UNDER RECORD", REDC, 290, T["ten"]),
                                                 ("BUY BACK", "-20% OR A NEW RECORD", GRNC, 790, T["Buy"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        (arrow_down if k == 0 else arrow_up)(ctx, -170, -20, 0.28, C["ink"])
        text(ctx, title, 40, -10, fit(ctx, title, 76, 300), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 0, 66, fit(ctx, l1, 46, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-12-31")), (T["cheaper"] + 0.2, di("2008-08-29"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: SOLD EARLY", C["white"], back(prog(t, s0 + 0.3, 0.3)), 46, -0.03, C["ink"])
    if t > T["cheaper"] - 0.15:
        tag(ctx, 540, 530, "...BOUGHT BACK CHEAPER", GRNC, back(prog(t, T["cheaper"] - 0.15, 0.3)), 46, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_umbrella)


def s_miss(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x22), (0x04, 0x05, 0x0A))
    for k in range(30):
        u = ((t - s0) * 0.9 + k / 30) % 1
        rect(ctx, (k * 131) % W, u * 1900, 3, 36, (0x9A, 0xB0, 0xD0), 0.18)
    pts = [(s0 + 0.1, di("2009-12-31")), (T["higher1"] + 0.3, di("2016-07-29")), (T["again"] + 0.3, di("2018-08-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, years=(2005, 2010, 2015, 2019))
    tag(ctx, 540, 440, "2015: NO CRASH -> BOUGHT BACK HIGHER", C["red"], back(prog(t, T["crash"] - 0.15, 0.3)), 34, -0.03, C["white"])
    if t > T["Early"] - 0.15:
        tag(ctx, 540, 530, "EARLY 2018: HIGHER AGAIN", LCOL, back(prog(t, T["Early"] - 0.15, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "NO CRASH CAME", t, s0, [C["grey"], C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e)


DDBOX = (120, 560, 840, 320)
I_FS = di("2018-09-20"); I_FE = di("2019-01-10")


def dd_chart(ctx, t, up, a=1.0, show_cross=False):
    bx, by, bw, bh = DDBOX
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.94 * a, 18, border=C["grey"])
    lo, hi = -0.235, 0.01
    def yy(v): return by + bh - (v - lo) / (hi - lo) * bh
    for lv, lab in ((0, "RECORD"), (-0.10, "-10%: SELL")):
        rect(ctx, bx, yy(lv) - 1, bw, 2, C["white"], 0.2)
        text(ctx, lab, bx + 10, yy(lv) - 10, 22, C["white"], 0.6, MONO, True, "left")
    y20 = yy(-0.20)
    for j in range(26):
        rect(ctx, bx + j * 33, y20 - 3, 20, 6, GRNC, 0.9)
    text(ctx, "-20%: BUY BACK LINE", bx + bw - 10, y20 - 14, 24, GRNC, 1, MONO, True, "right", outline=5, ocol=C["ink"])
    up = max(I_FS + 2, min(up, I_FE))
    xs = [bx + (i - I_FS) / (I_FE - I_FS) * bw for i in range(I_FS, up + 1)]
    ys = [yy(DDN[i]) for i in range(I_FS, up + 1)]
    poly(ctx, xs, ys, REDC, 7, 1, glow=True)
    for d_, lab in (("2018-10-01", "OCT"), ("2018-11-01", "NOV"), ("2018-12-03", "DEC"), ("2019-01-02", "JAN")):
        text(ctx, lab, bx + (di(d_) - I_FS) / (I_FE - I_FS) * bw, by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    i_s = SELLS[3]
    if i_s <= up:
        sx = bx + (i_s - I_FS) / (I_FE - I_FS) * bw
        ctx.new_path(); ctx.arc(sx, yy(DDN[i_s - 1]), 12, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        text(ctx, "SOLD", sx, yy(DDN[i_s - 1]) - 22, 26, REDC, 1, HEAD, True, "center", outline=5, ocol=C["ink"])
    if show_cross and up >= I_XMAS:
        sx = bx + (I_XMAS - I_FS) / (I_FE - I_FS) * bw; sy = yy(DDN[I_XMAS])
        r = 26 + 6 * math.sin(t * 8)
        ctx.new_path(); ctx.arc(sx, sy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.set_line_width(7); ctx.stroke()
    return xs[-1], ys[-1]


def s_fall(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x10, 0x2A), (0x04, 0x03, 0x0A))
    stars(ctx, t, 30, 160, 1150, 9, 0.5)
    up = race_idx(t, [(s0 + 0.2, I_FS + 2), (T["December"] + 0.4, di("2018-12-21"))])
    x, y = dd_chart(ctx, t, up)
    q = 1 + 0.12 * math.sin(t * 7)
    ctx.save(); ctx.translate(x + 40, y + 10); ctx.scale(q, q)
    text(ctx, "?", 0, 0, 90, GOLD, 1, HEAD, True, "center", outline=10, ocol=C["ink"]); ctx.restore()
    tag(ctx, 540, 450, "FALL 2018: ANOTHER SLIDE", C["white"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "LATE 2018", t, s0, [C["blue"], C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def cal_page(ctx, cx, cy, s, top, big, a=1.0, rot=-0.06):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -150, -160, 300, 320, C["white"], a, 16, border=C["ink"])
    rect(ctx, -150, -160, 300, 80, REDC, a)
    text(ctx, top, 0, -105, 44, C["white"], a, HEAD, True, "center")
    text(ctx, big, 0, 90, 170, C["ink"], a, HEAD, True, "center")
    ctx.restore()


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x18), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["SPY2"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "REMEMBER THAT", W / 2, 470, 140, C["white"], r, 960, 0, 14)
        big_title(ctx, "CHRISTMAS EVE?", W / 2, 630, 140, GOLD, r, 980, 0, 14)
        cal_page(ctx, 300, 940, 0.9 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "DEC 2018", "24", 1, -0.08 + 0.03 * math.sin(t * 4))
        xmas_tree(ctx, 780, 1020, 0.85, t)
    else:
        up = race_idx(t, [(T["SPY2"], di("2018-12-21")), (T["two1"] + 0.2, I_XMAS), (T["cheap"] + 0.3, di("2019-01-10"))])
        dd_chart(ctx, t, up, show_cross=t > T["two1"])
        tag(ctx, 540, 450, "DEC 24, 2018 · SPY CLOSE", C["cream"], back(prog(t, T["SPY2"] - 0.1, 0.3)), 40, -0.03, C["ink"])
        if t > T["twenty3"] - 0.1:
            pp = back(prog(t, T["twenty3"] - 0.1, 0.35))
            ctx.save(); ctx.translate(540, 1070); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, "-20.2%", 0, 0, 150, REDC, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
            ctx.restore()
        if t > T["Two2"] - 0.1:
            tag(ctx, 300, 1170, "LINE: -20%", GRNC, back(prog(t, T["Two2"] - 0.1, 0.3)), 34, -0.03, C["ink"])
            tag(ctx, 780, 1170, "PAST IT BY 0.2", GOLD, back(prog(t, T["tenths1"] - 0.1, 0.3)), 34, 0.03, C["ink"])
        if t > T["cheap"] - 0.15:
            stamp_box(ctx, ["BOUGHT BACK", f"{XMAS_CHEAPER}% CHEAPER"], 540, 690, T["cheap"] - 0.1, t, STAMP_GR, 640, 60, -0.06)
        text(ctx, "SPY PRICE (S&P INDEX THAT DAY: -19.8%)", 945, 592, 20, C["white"], 0.75, MONO, True, "right", outline=4, ocol=C["ink"])
    bunting(ctx, "CHRISTMAS EVE", t, s0, [C["green"], C["ink"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: ("shock" if t > T["two1"] else "smug") if e != "talk" else e, prop=prop_magnifier if t < T["tenths1"] else None)


I_20A, I_20B = di("2020-02-03"), di("2020-04-30")
I_22A, I_22B = di("2022-01-03"), di("2022-07-29")


def s_more(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x2A, 0x1C), (0x02, 0x0A, 0x06))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GRNC, 0.12)
    k1 = prog(t, s0 + 0.1, 1.2); k2 = prog(t, T["twentytwo"] - 0.2, 1.2)
    zoom_chart(ctx, (140, 470, 360, 300), I_20A, I_20B, k1, t,
               [(SELLS[4], "SELL", REDC, s0 + 0.5), (BUYS[4], "BUY", GRNC, s0 + 0.8)], labels=(("2020", "2020-03-16"),))
    if t > T["twentytwo"] - 0.3:
        zoom_chart(ctx, (580, 470, 360, 300), I_22A, I_22B, k2, t,
                   [(SELLS[5], "SELL", REDC, T["twentytwo"] + 0.2), (BUYS[5], "BUY", GRNC, T["twentytwo"] + 0.5)], labels=(("2022", "2022-04-14"),))
    if t > T["bargains"] - 0.15:
        tag(ctx, 540, 900, "TWO MORE BARGAINS", GRNC, back(prog(t, T["bargains"] - 0.15, 0.3)), 50, -0.03, C["ink"])
    bunting(ctx, "2020 + 2022", t, s0, [GOLD, C["ink"], C["green"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def footnote(ctx, t):
    if t >= T["Move"] - 0.1:
        a = back(prog(t, T["Move"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -470, -42, 940, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"LINE -20.2%: {money(LINE202)} · -8%/-20%: {money(SCAN['0.08/0.2'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 890, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 IN SPY · 2005 TO 2024", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "B: RIDE IT OUT", money(HOLD_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "A: BAIL AT -10%", money(RULE_V), LCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["IT WON.", "THANKS TO ONE NIGHT"], W / 2, 520, T["won"] - 0.1, t, STAMP_OR, 820, 76, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["loses"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #37", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "clue": s_clue, "news": s_news, "rules": s_rules, "y2008": s_y2008,
            "miss": s_miss, "fall": s_fall, "remember": s_remember, "more": s_more, "score": s_score, "verdict": s_verdict,
            "loop": s_loop}


# ================================================================ #37 overrides (2x the S&P: twice the money?)
LCOL = (0xFF, 0x6B, 0x3D)   # 2X FUND (hot orange)


def prop_tag37(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.15
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + 70, y - 120)
    ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(5); ctx.stroke()
    price_tag(ctx, x + 70, y - 190, 0.62, "2X", GOLD, C["ink"], 1, -1.35 + sw)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #37", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(TWO_V), 805, 78, fit(ctx, money(TWO_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["vanished"] - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 3)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 8, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "smug", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("1X: THE S&P", HCOL), ("2X DAILY FUND", LCOL))):
        rect(ctx, bx + bw - 300, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 265, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = di("2015-06-30")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x02))
    god_rays(ctx, W / 2, 520, t, 0.09, GOLD, 14, 1400)
    for k in range(26):
        u = ((t * 0.6) + k / 26) % 1
        rect(ctx, (k * 157) % W, 1700 - u * 1800, 5, 5, GOLD, 0.25)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 470); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "2X", 0, 0, 420, GOLD, 1, HEAD, True, "center", outline=30, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 650); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "THE S&P", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 860); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "2X THE MONEY?", 0, 0, fit(ctx, "2X THE MONEY?", 150, 980), REDC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= T["money"] - 0.1:
        tag(ctx, 540, 990, "20 YEARS · $10,000", C["cream"], back(prog(tl, T["money"] - 0.1, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_tag37)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_tag37)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE MARCH"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -300, -70, 600, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -270, -22, 30, C["ink"], a, TAGF, False, "left")
    rect(ctx, -270, 0, 540, 52, (0x05, 0x05, 0x05), a)
    text(ctx, "MARCH 20??", 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -270 + ((t * 0.9) % 1) * 540
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def ab_cards2(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, l2, col, x, tt) in enumerate((("A", "RICH", "", GRNC, -230, ta), ("B", "WRECKED", "", REDC, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, 30, fit(ctx, l1, 80, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["ahead"], di("2005-12-30")), (SC["crash"], di("2007-10-09"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x24, 0x10, 0x3A), (0x08, 0x04, 0x14))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Keep"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards2(ctx, t, T["A"] - 0.5, T["B"] - 0.1, 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["one"] - 0.15, 0.35)) if "one" in T else back(prog(t, T["March"] - 0.4, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    if t < T["B"] - 0.2:
        price_tag(ctx, 540, 860, 1.4 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, "2X", GOLD, C["ink"], 1, -0.1 + 0.05 * math.sin(t * 5))
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], C["purple"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["B"]) else e)


def cal_page37(ctx, cx, cy, s, top, big, a=1.0, rot=-0.06):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -150, -160, 300, 320, C["white"], a, 16, border=C["ink"])
    rect(ctx, -150, -160, 300, 80, REDC, a)
    text(ctx, top, 0, -105, fit(ctx, top, 44, 280), C["white"], a, HEAD, True, "center")
    text(ctx, big, 0, 90, fit(ctx, big, 170, 270), C["ink"], a, HEAD, True, "center")
    ctx.restore()


def s_clue(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x18, 0x36), (0x03, 0x05, 0x10))
    stars(ctx, t, 30, 180, 1150, 5, 0.5)
    big_title(ctx, "WATCH ONE MARCH", W / 2, 425, 110, C["white"], back(prog(t, s0 + 0.03, 0.3)), 980, -0.02, 12)
    q = back(prog(t, T["March"] - 0.15, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 515); ctx.scale(max(q * 0.88, 1e-3), max(q * 0.88, 1e-3)); evidence(ctx, 0, 0, t); ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "THE CLUE", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


def s_setup(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("$10,000", "IN THE S&P", HCOL, 290, T["One"]),
                                                 ("$10,000", "IN A 2X FUND", LCOL, 790, T["other"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, -12, fit(ctx, title, 70, 420), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 0, 62, fit(ctx, l1, 60, 420), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t < T["One"] - 0.2:
        for k in range(2):
            pk = back(prog(t, T["ten"] - 0.1 + k * 0.2, 0.3))
            if pk > 0:
                coin(ctx, 380 + k * 320, 460, 80 * pk + 1e-3, t + k)
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    if t > T["twice"] - 0.1:
        pp = back(prog(t, T["twice"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1050); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
        card(ctx, -400, -60, 800, 120, (0x05, 0x05, 0x05), 0.92, 20, shadow=False, border=GOLD)
        s_ = "S&P +1%  =  FUND +2%" if t < T["every"] - 0.1 else "RESET EVERY DAY"
        text(ctx, s_, 0, 22, fit(ctx, s_, 64, 740), GOLD, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE SETUP", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def s_ahead(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x14), (0x03, 0x08, 0x04))
    sun(ctx, 900, 250, 60, t, 0.6)
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2006 - 2007", C["white"], back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    if t > T["ahead"] - 0.4:
        tag(ctx, 540, 530, "THE 2X FUND PULLS AHEAD", GRNC, back(prog(t, T["ahead"] - 0.4, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "EASY MONEY", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def day_bars(ctx, t, t0, x0, y0, a=1.0):
    for k, (lab, v, col) in enumerate((("S&P", -1, HCOL), ("2X", -2, LCOL))):
        pk = ease(prog(t, t0 + k * 0.35, 0.35))
        if pk <= 0:
            continue
        x = x0 + k * 220
        hh = 60 * (-v) * pk
        rect(ctx, x, y0, 140, hh, col, a)
        text(ctx, f"{v}%", x + 70, y0 + hh + 60, 56, col, a, HEAD, True, "center", outline=8, ocol=C["ink"])
        text(ctx, lab, x + 70, y0 - 16, 36, C["white"], a, HEAD, True, "center", outline=6, ocol=C["ink"])


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.2, di("2007-10-09")), (T["him"] + 0.4, di("2008-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008", C["red"], back(prog(t, T["eight"] - 0.15, 0.3)), 56, -0.03, C["white"])
    if t > T["Every"] - 0.15:
        tag(ctx, 540, 530, "EVERY DROP, DOUBLED", LCOL, back(prog(t, T["Every"] - 0.15, 0.3)), 46, 0.02, C["ink"])
        day_bars(ctx, t, T["Every"] + 0.2, 600, 1330)
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x06, 0x02, 0x04))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["Two3"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "REMEMBER", W / 2, 470, 150, C["white"], r, 960, 0, 14)
        big_title(ctx, "THAT MARCH?", W / 2, 640, 150, GOLD, r, 980, 0, 14)
        cal_page37(ctx, 540, 960, 0.9 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "MARCH 20??", "?", 1, -0.06 + 0.03 * math.sin(t * 4))
    else:
        pts = [(T["Two3"], di("2008-12-31")), (T["nine"] + 0.4, I_LOW)]
        race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
        cal_page37(ctx, 230, 470, 0.55 * back(prog(t, T["Two3"] - 0.1, 0.35)) + 1e-3, "MARCH 2009", "9", 1, -0.1)
        if t > T["His"] - 0.1:
            tag(ctx, 640, 440, "HIS $10,000...", C["white"], back(prog(t, T["His"] - 0.1, 0.3)), 44, 0.03, C["ink"])
        if t > T["shrunk"] + 0.2:
            pp = back(prog(t, T["shrunk"] + 0.2, 0.35))
            ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.04); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, money(LOW_V), 0, 0, 160, REDC, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
            ctx.restore()
        if t > T["hundred"] + 0.2:
            tag(ctx, 640, 530, "-75% OF WHAT HE PUT IN", GOLD, back(prog(t, T["hundred"] + 0.2, 0.3)), 34, 0.03, C["ink"])
    bunting(ctx, "MARCH 2009", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: ("shock" if t > T["shrunk"] else "sad") if e != "talk" else e)


def s_behind(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x22), (0x04, 0x05, 0x0A))
    pts = [(s0 + 0.1, I_LOW), (T["fourteen"] + 0.2, I_AHEAD)]
    race_chart(ctx, t, race_idx(t, pts), XE2, years=(2005, 2009, 2013))
    tag(ctx, 540, 440, "STILL BEHIND THE S&P...", C["white"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["fourteen"] - 0.15:
        tag(ctx, 540, 530, "...UNTIL MARCH 2014", GOLD, back(prog(t, T["fourteen"] - 0.15, 0.3)), 48, 0.02, C["ink"])
    hourglass(ctx, 860, 1480, 0.6, t)
    bunting(ctx, "5 YEARS LATER", t, s0, [C["grey"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def s_bull(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x2A, 0x1C), (0x02, 0x0A, 0x06))
    for k in range(24):
        u = ((t - s0) * 0.5 + k / 24) % 1
        rect(ctx, (k * 173) % W, 1300 - u * 1300, 6, 30, GRNC, 0.12)
    pts = [(s0 + 0.1, I_AHEAD), (T["doubled"] + 0.3, di("2014-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2014-12-31"), years=(2005, 2009, 2013))
    tag(ctx, 540, 440, "THE BULL MARKET...", C["white"], back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    if t > T["doubled"] - 0.15:
        tag(ctx, 540, 530, "...DOUBLED", GRNC, back(prog(t, T["doubled"] - 0.15, 0.3)), 56, 0.02, C["ink"])
    bunting(ctx, "THE BULL RUN", t, s0, [GOLD, C["ink"], C["green"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e)


def year_bars(ctx, t, t0, x0, y0, r1, r2, lab_):
    for k, (lab, v, col) in enumerate((("S&P", r1, HCOL), ("2X", r2, LCOL))):
        pk = ease(prog(t, t0 + k * 0.35, 0.4))
        if pk <= 0:
            continue
        x = x0 + k * 300
        hh = 600 * (-v) * pk
        rect(ctx, x, y0, 200, hh, col)
        text(ctx, f"{v * 100:.0f}%", x + 100, y0 + hh + 70, 70, col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
        text(ctx, lab, x + 100, y0 - 20, 44, C["white"], 1, HEAD, True, "center", outline=6, ocol=C["ink"])


def s_y2022(ctx, t, s0, s1):
    rain_bg(ctx, t)
    tag(ctx, 540, 450, "2022", C["red"], back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["white"])
    year_bars(ctx, t, s0 + 0.3, 290, 640, R22[0], R22[1], "2022")
    if t > T["brutal"] - 0.15:
        tag(ctx, 540, 1040, "BRUTAL AGAIN", REDC, back(prog(t, T["brutal"] - 0.15, 0.3)), 46, 0.03, C["white"])
    bunting(ctx, "2022", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


def s_costs(ctx, t, s0, s1):
    bg_fill(ctx, (0x1E, 0x14, 0x06), (0x06, 0x04, 0x02))
    tag(ctx, 540, 450, "THE HIDDEN COSTS", GOLD, back(prog(t, s0 + 0.05, 0.3)), 52, -0.03, C["ink"])
    for k, (l1, l2, col) in enumerate((("FUND FEE", "0.89% A YEAR", LCOL), ("BORROWING", "T-BILL RATE", REDC))):
        pk = back(prog(t, s0 + 0.4 + k * 0.4, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(290 + k * 500, 680); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -225, -100, 450, 200, col, 1, 22, border=C["ink"])
        text(ctx, l1, 0, -10, fit(ctx, l1, 66, 400), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 0, 60, fit(ctx, l2, 50, 400), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    for k in range(12):
        u = ((t - s0) * 0.8 + k / 12) % 1
        coin(ctx, 120 + (k * 89) % 840, 860 + u * 260, 30, t + k, 1 - u)
    if t > T["every"] - 0.1 and t > T["day2"] - 0.2:
        tag(ctx, 540, 1150, "EVERY SINGLE DAY", C["white"], back(prog(t, T["day2"] - 0.2, 0.3)), 40, 0.03, C["ink"])
    bunting(ctx, "THE CUT", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["But"] - 0.1:
        a = back(prog(t, T["But"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -470, -42, 940, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"2X LOW: {money(LOW_V)} (MAR 2009) · 3X FUND: {money(THREE_V)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 40, 890, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "1X: THE S&P", money(ONE_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "2X DAILY FUND", money(TWO_V), LCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["TWICE THE MONEY.", "AFTER A -75% HOLE."], W / 2, 520, T["Twice3"] - 0.05, t, STAMP_OR, 880, 70, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["vanished"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #38", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "clue": s_clue, "setup": s_setup, "ahead": s_ahead, "crash": s_crash,
            "remember": s_remember, "behind": s_behind, "bull": s_bull, "y2022": s_y2022, "costs": s_costs,
            "score": s_score, "verdict": s_verdict, "loop": s_loop}

# ================================================================ #39 overrides (dividends: pocket the checks or reinvest?)
LCOL = (0xFF, 0x8A, 0x2B)   # POCKETS (orange)
HCOL = (0x4F, 0xC3, 0xF7)   # REINVESTS (blue)
CHKC = (0xF4, 0xEB, 0xD0)


def dcheck(ctx, cx, cy, s, amount="$??", date="", a=1.0, rot=-0.06, glow=False):
    """a generic dividend check (original drawing)"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    if glow:
        ctx.save(); ctx.set_source_rgba(1, 0.82, 0.3, 0.35); rrect(ctx, -270, -140, 540, 280, 30); ctx.fill(); ctx.restore()
    card(ctx, -240, -115, 480, 230, CHKC, a, 14, border=C["ink"])
    rect(ctx, -240, -115, 480, 40, GRNC, a)
    text(ctx, "DIVIDEND", -220, -84, 30, C["ink"], a, HEAD, True, "left")
    text(ctx, date, 220, -84, 26, C["ink"], a, MONO, True, "right")
    text(ctx, "PAY TO: YOU", -220, -20, 28, C["ink"], a, MONO, True, "left")
    card(ctx, 40, -50, 180, 70, C["white"], a, 8, shadow=False, border=C["ink"])
    text(ctx, amount, 130, 0, fit(ctx, amount, 52, 160, HEAD), (0x0B, 0x8A, 0x4C), a, HEAD, True, "center")
    for k in range(3):
        rect(ctx, -220, 40 + k * 22, 300 - k * 70, 6, C["ink"], 0.35 * a)
    ctx.new_path(); ctx.move_to(110, 80); ctx.curve_to(140, 50, 170, 100, 210, 70)
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def check_rain(ctx, t, n=14, a=0.55):
    for k in range(n):
        u = ((t * 0.16) + k / n) % 1
        x = (k * 197) % W + math.sin(t * 1.1 + k) * 30
        dcheck(ctx, x, -100 + u * 2100, 0.22, "$", "", a, math.sin(t + k) * 0.5)


def prop_check(ctx, x, y, px, t):
    dcheck(ctx, x + 70, y - 170 + math.sin(t * 3) * 8, 0.42, "$", "", 1, -0.25 + 0.08 * math.sin(t * 4))


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #39", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(REIN_V), 805, 78, fit(ctx, money(REIN_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["wasnt"] - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 3)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "crown", t, "smug", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "tophat", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("REINVESTS THE CHECKS", HCOL), ("POCKETS THE CHECKS", LCOL))):
        rect(ctx, bx + bw - 360, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 325, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = di("2017-06-30")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x2A, 0x1A), (0x02, 0x08, 0x05))
    god_rays(ctx, W / 2, 520, t, 0.08, GRNC, 14, 1400)
    check_rain(ctx, t, 12, 0.45)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 520); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "80", 0, 0, 440, GOLD, 1, HEAD, True, "center", outline=32, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 700); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "CHECKS", 0, 0, 180, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 880); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "20 YEARS", 0, 0, 150, GRNC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 1010, "SPY DIVIDENDS · 2005-2024", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_check)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_check)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE TINY CHECK", hidden="DEC 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -320, -70, 640, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -290, -22, fit(ctx, "EVIDENCE: " + label, 30, 580, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -290, 0, 580, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -290 + ((t * 0.9) % 1) * 580
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def ab_cards3(ctx, t, ta, tb, la, lb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, col, x, tt) in enumerate((("A", la, LCOL, -230, ta), ("B", lb, HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, 30, fit(ctx, l1, 80, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["split"], di("2005-12-30")), (SC["y2007"], di("2006-12-29")),
                               (SC["crash"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.4, T["B"] - 0.6, "POCKET", "REINVEST", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["tiny"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1, "ONE TINY CHECK", "DEC 20??"); ctx.restore()
    if t < T["B"] - 0.2:
        dcheck(ctx, 540, 860, 1.1 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, "$", "", 1, -0.08 + 0.04 * math.sin(t * 5))
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.5, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_setup(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    tag(ctx, 540, 440, "$10,000 OF SPY EACH · 2005", C["white"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    if t < T["Every"] - 0.1:
        for k in range(2):
            pk = back(prog(t, T["ten"] - 0.1 + k * 0.25, 0.3))
            if pk > 0:
                coin(ctx, 380 + k * 320, 1100, 60 * pk + 1e-3, t + k)
    else:
        tag(ctx, 540, 530, "EVERY 3 MONTHS: A CHECK", GRNC, back(prog(t, T["Every"] - 0.1, 0.3)), 42, 0.02, C["ink"])
        for k in range(4):
            pk = back(prog(t, T["pays"] - 0.2 + k * 0.12, 0.3))
            if pk > 0:
                dcheck(ctx, 200 + k * 230, 1100, 0.36 * pk + 1e-3, "$", f"Q{k + 1}", 1, -0.1 + k * 0.07)
    bunting(ctx, "THE SETUP", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def share_stack(ctx, cx, cy, s, n, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for k in range(n):
        y = -k * 46
        card(ctx, -120, y - 40, 240, 40, HCOL, a, 8, shadow=False, border=C["ink"])
        text(ctx, "SPY", 0, y - 9, 30, C["ink"], a, HEAD, True, "center")
    ctx.restore()


def s_split(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x18, 0x10), (0x06, 0x04, 0x03))
    stars(ctx, t, 20, 180, 1150, 3, 0.3)
    pk1 = back(prog(t, s0 + 0.05, 0.35))
    if pk1 > 0:
        tag(ctx, 290, 450, "HE: KEEPS THE CASH", LCOL, pk1, 38, -0.03, C["ink"])
        jar(ctx, 290, 760, 0.85 * pk1 + 1e-3, clamp((t - s0) / 2.5) * 0.6, t)
    if t > T["She"] - 0.15:
        pk2 = back(prog(t, T["She"] - 0.15, 0.35))
        tag(ctx, 790, 450, "SHE: BUYS MORE SPY", HCOL, pk2, 38, 0.03, C["ink"])
        n = 1 + int(clamp((t - T["She"]) / 1.5) * 6)
        share_stack(ctx, 790, 960, 1.0 * pk2 + 1e-3, n, t)
    bunting(ctx, "TWO CHOICES", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e, prop=prop_check)


def s_y2007(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x14), (0x03, 0x08, 0x04))
    sun(ctx, 900, 250, 60, t, 0.6)
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2005 - 2007", C["white"], back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["ink"])
    if t > T["neck"] - 0.2:
        tag(ctx, 540, 530, "NECK AND NECK", GOLD, back(prog(t, T["neck"] - 0.2, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "ROUND 1", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.2, di("2007-12-31")), (T["lead"] - 0.1, I_LOW)]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008 - 2009", C["red"], back(prog(t, s0 + 0.05, 0.3)), 56, -0.03, C["white"])
    if t > T["pile"] - 0.2:
        tag(ctx, 540, 530, "MARCH 2009: HE LEADS", LCOL, back(prog(t, T["pile"] - 0.2, 0.3)), 46, 0.02, C["ink"])
        jar(ctx, 900, 470, 0.32 * back(prog(t, T["pile"] - 0.2, 0.35)) + 1e-3, 0.35, t)
    if t > T["So"] - 0.1:
        pk = back(prog(t, T["So"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1115); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -330, -60, 660, 120, (0x05, 0x05, 0x05), 0.92, 22, shadow=False, border=GOLD)
        text(ctx, "POCKETING WINS?", 0, 24, 66, GOLD, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE CRASH", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT TINY", W / 2, 480, 140, C["white"], r, 960, 0, 14)
    big_title(ctx, "CHECK.", W / 2, 640, 150, GOLD, r, 980, 0, 14)
    amt = "$??" if t < T["fiftynine"] - 0.1 else f"${CHK_V:.0f}"
    dt = "" if t < T["December"] - 0.1 else "DEC 19, 2008"
    pg = back(prog(t, s0 + 0.2, 0.35))
    dcheck(ctx, 540, 930, 1.25 * pg + 1e-3, amt, dt, 1, -0.05 + 0.02 * math.sin(t * 4), glow=t > T["fiftynine"] - 0.1)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if e != "talk" else e, prop=prop_magnifier)


QB0, QB1 = di("2008-06-02"), di("2009-12-31")
QBI = di(CHK_D)


def bottom_chart(ctx, t, up_k, x0, y0, w, h, a=1.0):
    seg = RAWC[QB0:QB1 + 1]
    vmin, vmax = seg.min() * 0.92, seg.max() * 1.05
    card(ctx, x0 - 20, y0 - 20, w + 40, h + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    n = int((QB1 - QB0) * up_k) + 1
    xs = [x0 + k / (QB1 - QB0) * w for k in range(n)]
    ys = [y0 + h - (seg[k] - vmin) / (vmax - vmin) * h for k in range(n)]
    if n > 1:
        poly(ctx, xs, ys, C["white"], 5, a, glow=False)
    for yr, d_ in ((2008, "2008-06-02"), (2009, "2009-01-02")):
        text(ctx, str(yr), x0 + (di(d_) - QB0) / (QB1 - QB0) * w + 40, y0 + h + 40, 24, C["white"], 0.7, MONO, True, "center")
    kk = QBI - QB0
    if n > kk:
        px_ = x0 + kk / (QB1 - QB0) * w; py_ = y0 + h - (seg[kk] - vmin) / (vmax - vmin) * h
        rr = 16 + 4 * math.sin(t * 8)
        ctx.arc(px_, py_, rr, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill()
        tag(ctx, px_ + 10, py_ - 70, "SHE BUYS HERE", GOLD, back(prog(t, T["bought"], 0.3)), 30, 0.03, C["ink"])


def s_bottom(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x14, 0x2A), (0x02, 0x04, 0x0A))
    tag(ctx, 540, 440, "SPY PRICE · 2008-2009", C["white"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bottom_chart(ctx, t, ease(prog(t, s0 + 0.1, 1.2)), 130, 520, 820, 300)
    if t > T["By"] - 0.1:
        pk = back(prog(t, T["By"] - 0.1, 0.35))
        dcheck(ctx, 280, 1030, 0.42 * pk + 1e-3, f"${CHK_V:.0f}", "2008", 1, -0.1)
        text(ctx, "BY 2024", 540, 1000, 44 * pk + 1, C["white"], 1, HEAD, True, "center", outline=8, ocol=C["ink"])
        arrow_up(ctx, 540, 1060, 0.3 * pk + 0.01, GRNC) if False else None
    if t > T["five2"] - 0.1:
        pk = back(prog(t, T["five2"] - 0.1, 0.35))
        ctx.save(); ctx.translate(800, 1050); ctx.rotate(-0.05); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        text(ctx, "$" + f"{round(CHK_G):,}", 0, 0, 130, GOLD, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
        ctx.restore()
    if t > T["five2"] - 0.1:
        god_rays(ctx, 800, 1010, t, 0.05, GOLD, 10, 500)
    bunting(ctx, "NEAR THE BOTTOM", t, s0, [C["blue"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: ("shock" if t > T["thirty"] else "smug") if e != "talk" else e)


def s_every(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x16), (0x02, 0x08, 0x05))
    pts = [(s0 + 0.1, I_LOW), (T["years2"] + 0.3, di("2016-12-30"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2016-12-30"), years=(2005, 2010, 2015))
    tag(ctx, 540, 440, "EVERY CHECK, QUIETLY", GRNC, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    for k in range(80):
        pk = ease(prog(t, s0 + 0.2 + k * 0.035, 0.2))
        if pk <= 0:
            continue
        x = 130 + (k % 20) * 42; y = 1000 + (k // 20) * 34
        rect(ctx, x, y, 34 * pk, 24, GRNC if k % 2 else (0x16, 0xB0, 0x6A), 1)
    bunting(ctx, "20 YEARS", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "smug" if e != "talk" else e)


def s_jar(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x02))
    for k in range(12):
        u = ((t - s0) * 0.8 + k / 12) % 1
        coin(ctx, 120 + (k * 89) % 840, 460 + u * 500, 28, t + k, 1 - u)
    tag(ctx, 540, 440, "HIS 80 CHECKS, ADDED UP", LCOL, back(prog(t, s0 + 0.05, 0.3)), 42, -0.03, C["ink"])
    pk = back(prog(t, s0 + 0.15, 0.35))
    jar(ctx, 540, 760, 1.0 * pk + 1e-3, 0.95, t, money(JAR_V) if t > T["sixtyeight"] - 0.1 else None)
    bunting(ctx, "THE CASH JAR", t, s0, [LCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["The"] - 0.1:
        a = back(prog(t, T["The"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -470, -42, 940, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"HIS CHECKS: {money(JAR_V)} · HERS, REINVESTED: {money(REIN_V - SHARES_V)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 38, 890, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 OF SPY · 2005 TO 2024", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "POCKETED THE CHECKS", money(POCK_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "REINVESTED THEM", money(REIN_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "FINAL TALLY", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["THE CHECKS WERE SMALL.", "WHAT THEY GREW INTO WASN'T."], W / 2, 540, T["The"] - 0.05, t, STAMP_GR, 940, 62, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["grew"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #40", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e, prop=prop_check if t > T["grew"] else None)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "setup": s_setup, "split": s_split, "y2007": s_y2007, "crash": s_crash,
            "remember": s_remember, "bottom": s_bottom, "every": s_every, "jar": s_jar, "score": s_score, "verdict": s_verdict,
            "loop": s_loop}


# ================================================================ #40 overrides (sell the +2% opening pop, back in a week?)
LCOL = (0xFF, 0x8A, 0x2B)   # SELLS THE POP (orange)
HCOL = (0x4F, 0xC3, 0xF7)   # HOLDS (blue)
BALC = (0x22, 0xE5, 0x8B)


def balloon(ctx, cx, cy, s, label="+2%", t=0.0, a=1.0, col=BALC, string=True):
    """a party balloon with a label (original drawing)"""
    ctx.save(); ctx.translate(cx, cy + math.sin(t * 3 + cx) * 6); ctx.scale(s, s)
    if string:
        ctx.new_path(); ctx.move_to(0, 120)
        ctx.curve_to(-20, 170, 20, 210, 0, 260); ctx.set_source_rgba(*rgba(C["white"], 0.8 * a)); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.scale(1, 1.18); ctx.new_path(); ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(14); ctx.stroke_preserve()
    ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
    ctx.new_path(); ctx.move_to(-14, 128); ctx.line_to(14, 128); ctx.line_to(0, 112); ctx.close_path()
    ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
    ctx.save(); ctx.scale(1, 1.3); ctx.new_path(); ctx.arc(-42, -40, 18, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.45 * a); ctx.fill()
    text(ctx, label, 0, 26, fit(ctx, label, 78, 170, HEAD), C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_balloon(ctx, x, y, px, t):
    sw = math.sin(t * 2.6) * 10
    ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + 30, y - 80, x + 60 + sw, y - 140, x + 70 + sw, y - 200)
    ctx.set_source_rgba(*rgba(C["white"], 0.9)); ctx.set_line_width(4); ctx.stroke()
    balloon(ctx, x + 70 + sw, y - 330, 0.62, "+2%", t, 1, BALC, False)


def balloon_rise(ctx, t, n=10, a=0.35):
    cols = [BALC, GOLD, HCOL, LCOL]
    for k in range(n):
        u = ((t * 0.09) + k / n) % 1
        x = (k * 211) % W + math.sin(t * 0.9 + k) * 30
        balloon(ctx, x, 2050 - u * 2300, 0.3, "", t + k, a, cols[k % 4], True)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #40", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["more"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    for si in SELL_I:
        if s0_ <= si <= up:
            sx = sx_of(si, s0_, xe, RBOX)
            rect(ctx, sx - 2, by + bh - 26, 4, 26, LCOL, 0.9 * a)
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 3)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "party", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("HOLDS", HCOL), ("SELLS THE POP", LCOL))):
        rect(ctx, bx + bw - 300, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 265, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = di("2020-12-31")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x2A, 0x1A), (0x02, 0x08, 0x05))
    god_rays(ctx, W / 2, 480, t, 0.08, GRNC, 14, 1400)
    balloon_rise(ctx, t, 9, 0.35)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 500); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "48", 0, 0, 460, GOLD, 1, HEAD, True, "center", outline=32, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 700); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "BIG OPENING", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 880); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "POPS", 0, 0, 190, GRNC, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 1010, "SPY OPENS +2% OR MORE · 2005-2024", C["cream"], back(prog(tl, 1.0, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_balloon)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_balloon)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SPRING TUESDAY", hidden="MAR ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -320, -70, 640, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -290, -22, fit(ctx, "EVIDENCE: " + label, 30, 580, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -290, 0, 580, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -290 + ((t * 0.9) % 1) * 580
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["news"], di("2005-12-30")), (SC["rules"], di("2006-12-29")),
                               (SC["y2008"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Mark"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.45, T["B"] - 0.5, "SELL", "HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Mark"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    if t < T["B"] - 0.2:
        balloon(ctx, 540, 850, 1.1 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, "+2%", t)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.3, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Mark"] else None)


def s_news(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x26, 0x18), (0x02, 0x06, 0x04))
    for k in range(3):
        rect(ctx, 0, 300 + k * 6, W, 3, GRNC, 0.25)
    ticker = "S&P 500 FUTURES +2.2% TO +2.6%  ·  LAST WEEK S&P 500 -8.6%  ·  7 RED DAYS IN A ROW  ·  "
    xo = -((t - s0) * 260) % 1700
    rect(ctx, 0, 1760, W, 64, (0x05, 0x05, 0x05), 0.9)
    for j in range(3):
        text(ctx, ticker, xo + j * 1700, 1805, 34, GOLD, 1, MONO, True, "left")
    tag(ctx, 540, 450, "TODAY · BEFORE THE OPENING BELL", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    p = back(prog(t, T["futures"] - 0.1, 0.35))
    big_title(ctx, "S&P FUTURES: +2%", W / 2, 620, 150, GRNC, p, 980, -0.03, 16)
    if t < T["seven"] - 0.15:
        balloon(ctx, 760, 880, 0.9 * back(prog(t, T["two"] - 0.1, 0.35)) + 1e-3, "+2%", t)
        arrow_up(ctx, 330, 900 + math.sin(t * 6) * 10, 0.5 * back(prog(t, T["two"] - 0.1, 0.35)) + 1e-3, GRNC)
    if t > T["seven"] - 0.15:
        red_streak(ctx, 200, 790, t, T["seven"] - 0.15, 7, 0.82, 1, 0.09)
        tag(ctx, 540, 1110, "AFTER 7 STRAIGHT RED DAYS", REDC, back(prog(t, T["red"] - 0.1, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "THE NEWS", t, s0, [GRNC, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    for k, (title, l1, col, x, tt) in enumerate((("SELL", "OPENS +2%? AT THAT OPEN", LCOL, 290, T["SPY"]),
                                                 ("BUY BACK", "1 WEEK LATER", HCOL, 790, T["Buy"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 465); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -105, 470, 210, col, 1, 22, border=C["ink"])
        (arrow_down if k == 0 else arrow_up)(ctx, -170, -20, 0.28, C["ink"])
        text(ctx, title, 40, -10, fit(ctx, title, 76, 300), C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 0, 66, fit(ctx, l1, 46, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 1100, "$10,000 · FEES INCLUDED", C["white"], back(prog(t, T["week"], 0.3)), 34, -0.02, C["ink"])
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-12-31")), (T["ahead"] + 0.2, di("2008-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: HE SELLS THE POPS", C["white"], back(prog(t, s0 + 0.2, 0.3)), 44, -0.03, C["ink"])
    if t > T["ahead"] - 0.2:
        tag(ctx, 540, 530, "HE'S AHEAD", LCOL, back(prog(t, T["ahead"] - 0.2, 0.3)), 56, 0.02, C["ink"])
    bunting(ctx, "ROUND 1", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_trails(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x05, 0x0C))
    stars(ctx, t, 30, 180, 1200, 9, 0.4)
    pts = [(s0 + 0.1, di("2008-12-31")), (T["trails"] + 0.4, di("2019-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2019-12-31"), years=(2005, 2010, 2015, 2020))
    tag(ctx, 540, 440, "THE REBOUND", HCOL, back(prog(t, T["rebound"] - 0.1, 0.3)), 50, -0.03, C["ink"])
    if t > T["For"] - 0.15:
        tag(ctx, 540, 530, "FOR YEARS: BEHIND", C["white"], back(prog(t, T["For"] - 0.15, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "ROUND 2", t, s0, [HCOL, C["ink"], C["grey"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


QA0, QA1 = di("2020-02-18"), di("2020-03-20")


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x30, 0x0A, 0x12), (0x06, 0x02, 0x04))
    tag(ctx, 540, 440, "2020: THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["white"])
    k = ease(prog(t, s0 + 0.2, T["cheaper2"] - s0))
    zoom_chart(ctx, (130, 560, 820, 360), QA0, QA1, k, t,
               [(I_S10, "SELL", LCOL, T["sells"] if False else T["He"]), (I_B17, "BUY", GRNC, T["cheaper2"] - 0.1)],
               labels=(("FEB", "2020-02-24"), ("MAR", "2020-03-09")))
    if t > T["front"] - 0.2:
        pk = back(prog(t, T["front"] - 0.2, 0.35))
        ctx.save(); ctx.translate(540, 1090); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -360, -60, 720, 120, (0x05, 0x05, 0x05), 0.92, 22, shadow=False, border=GOLD)
        text(ctx, "BACK IN FRONT!", 0, 26, 74, LCOL, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "ROUND 3", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT SPRING", W / 2, 470, 140, C["white"], r, 960, 0, 14)
    big_title(ctx, "TUESDAY.", W / 2, 620, 150, GOLD, r, 980, 0, 14)
    if t > T["March"] - 0.15:
        pk = back(prog(t, T["March"] - 0.15, 0.35))
        cal_page(ctx, 300, 900, 0.95 * pk + 1e-3, "MAR 2020", "24" if t > T["twentyfourth"] - 0.1 else "??", 1, -0.06)
        tag(ctx, 300, 1110, "TUESDAY", C["cream"], pk, 34, 0.03, C["ink"])
    if t > T["five"] - 0.15:
        pk = back(prog(t, T["five"] - 0.15, 0.35))
        balloon(ctx, 780, 860, 0.95 * pk + 1e-3, f"+{GAP24 * 100:.1f}%", t)
        tag(ctx, 780, 1110, "SPY OPENS", GRNC, pk, 36, -0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["five"]) else e)


QB0_, QB1_ = di("2020-03-16"), di("2020-04-03")


def s_rebuy(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x14, 0x2A), (0x02, 0x04, 0x0A))
    tag(ctx, 540, 440, "SPY · MARCH 16 - APRIL 3, 2020", C["white"], back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["pays"] - s0))
    zoom_chart(ctx, (130, 560, 820, 330), QB0_, QB1_, k, t,
               [(I_T24, "SELL", LCOL, T["sells2"] - 0.05), (I_B31, "BUY", REDC, T["pays"] - 0.1)],
               labels=(("MAR 24", "2020-03-24"), ("MAR 31", "2020-03-31")))
    if t > T["eleven"] - 0.1:
        pk = back(prog(t, T["eleven"] - 0.1, 0.35))
        ctx.save(); ctx.translate(780, 1010); ctx.rotate(-0.05); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        text(ctx, f"+{REB24 * 100:.0f}%", 0, 0, 130, REDC, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
        ctx.restore()
        tag(ctx, 780, 1080, "TO GET BACK IN", C["white"], pk, 32, 0.03, C["ink"])
    if t > T["never"] - 0.15:
        stamp_box(ctx, ["HE NEVER", "LEADS AGAIN"], 340, 1020, T["never"] - 0.1, t, STAMP_OR, 440, 50, -0.06)
    bunting(ctx, "ONE WEEK LATER", t, s0, [C["blue"], C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: ("sad" if t > T["eleven"] else "neutral") if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["He4"] - 0.1:
        a = back(prog(t, T["He4"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"SAME RULE, BACK IN 3 DAYS: {money(SC3)} · IN 2 WEEKS: {money(SC10)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024 · 33 SELLS", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "SOLD EVERY POP", money(RULE_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "HELD", money(HOLD_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE TALLY", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["CHEAPER, 17 OF 33 TIMES.", "HOLDING STILL PAID MORE."], W / 2, 540, T["He4"] - 0.05, t, STAMP_GR, 940, 62, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Holding2"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #41", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "news": s_news, "rules": s_rules, "y2008": s_y2008, "trails": s_trails,
            "y2020": s_y2020, "remember": s_remember, "rebuy": s_rebuy, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #41 overrides (60/40: still the safe bet?)
LCOL = (0xFF, 0x8A, 0x2B)   # ALL STOCKS (orange)  -> HV
HCOL = (0x4F, 0xC3, 0xF7)   # 60/40 (blue)         -> SV
BNDC = (0xFF, 0xD2, 0x4A)   # bonds (gold)


def shield(ctx, cx, cy, s, t, col=HCOL, a=1.0, crack=False, label=None):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.sin(t * 3) * 0.06); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, -130); ctx.curve_to(70, -100, 110, -100, 120, -110); ctx.curve_to(125, 20, 80, 100, 0, 150)
    ctx.curve_to(-80, 100, -125, 20, -120, -110); ctx.curve_to(-110, -100, -70, -100, 0, -130); ctx.close_path()
    ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(12); ctx.stroke()
    if label:
        text(ctx, label, 0, 26, fit(ctx, label, 74, 200, HEAD), C["ink"], a, HEAD, True, "center")
    if crack:
        ctx.new_path(); ctx.move_to(10, -130); ctx.line_to(-15, -60); ctx.line_to(20, -10); ctx.line_to(-10, 60); ctx.line_to(5, 150)
        ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()


def prop_shield(ctx, x, y, px, t):
    fl = motion(t)[3]
    ctx.save(); ctx.translate(x + 40, y - 60)
    if fl:
        ctx.scale(-1, 1)
    shield(ctx, 0, 0, 0.42, t, HCOL, 1, False, "60/40")
    ctx.restore()


def pie(ctx, cx, cy, r, frac, t, a=1.0, la="SPY", lb="BONDS", k=1.0):
    ang0 = -math.pi / 2
    ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, ang0, ang0 + 2 * math.pi * frac * k); ctx.close_path()
    ctx.set_source_rgba(*rgba(LCOL, a)); ctx.fill()
    if frac < 1:
        ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, ang0 + 2 * math.pi * frac * k, ang0 + 2 * math.pi * k); ctx.close_path()
        ctx.set_source_rgba(*rgba(BNDC, a)); ctx.fill()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(10); ctx.stroke()
    if k >= 1:
        if frac >= 1:
            text(ctx, "100%", cx, cy - 4, 64, C["ink"], a, HEAD, True, "center"); text(ctx, la, cx, cy + 50, 40, C["ink"], a, HEAD, True, "center")
        else:
            text(ctx, f"{frac * 100:.0f}%", cx + r * 0.42, cy + r * 0.1, 50, C["ink"], a, HEAD, True, "center")
            text(ctx, la, cx + r * 0.42, cy + r * 0.1 + 42, 30, C["ink"], a, HEAD, True, "center")
            text(ctx, f"{(1 - frac) * 100:.0f}%", cx - r * 0.45, cy - r * 0.05, 46, C["ink"], a, HEAD, True, "center")
            text(ctx, lb, cx - r * 0.45, cy - r * 0.05 + 38, 26, C["ink"], a, HEAD, True, "center")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #41", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["bigger"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 3)
    poly(ctx, xs2, ys2, HCOL, 8, 1, glow=True); poly(ctx, xs1, ys1, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "race", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "tophat", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("ALL STOCKS", LCOL), ("60/40", HCOL))):
        rect(ctx, bx + bw - 260, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 225, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = di("2015-12-31"); XE3 = di("2020-12-31")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0A, 0x1E, 0x3A), (0x02, 0x05, 0x0C))
    god_rays(ctx, W / 2, 480, t, 0.08, HCOL, 14, 1400)
    stars(ctx, t, 40, 0, 1500, 4, 0.5)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 520); ctx.rotate(-0.05); ctx.scale(s_, s_)
    text(ctx, "60/40", 0, 0, 380, BNDC, 1, HEAD, True, "center", outline=30, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "STILL SAFE?", 0, 0, 190, C["white"], 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 900, "60% STOCKS · 40% BONDS", C["cream"], back(prog(tl, 1.0, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_shield)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_shield)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE UGLY YEAR", hidden="20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -320, -70, 640, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -290, -22, fit(ctx, "EVIDENCE: " + label, 30, 580, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -290, 0, 580, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -290 + ((t * 0.9) % 1) * 580
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def ab_cards4(ctx, t, ta, tb, y=420, blink_on=None):
    blink = int(t * 4) % 2
    for k, (lab, l1, col, x, tt) in enumerate((("A", "ALL STOCKS", LCOL, -230, ta), ("B", "60/40", HCOL, 230, tb))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        on = blink_on is not None and t > blink_on and blink == k
        ctx.save(); ctx.translate(W / 2 + x, y); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -110, 420, 210, col, 1, 22, border=C["white"] if on else C["ink"])
        text(ctx, lab, -135, 50, 150, C["ink"], 1, HEAD, True, "center")
        text(ctx, l1, 60, 30, fit(ctx, l1, 80, 250), C["ink"], 1, HEAD, True, "center")
        ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["setup"], di("2005-06-30")), (SC["split"], di("2006-12-29")),
                               (SC["crash"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards4(ctx, t, T["A"] - 0.6, T["B"] - 0.9, 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["One"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    if t < T["B"] - 0.2:
        shield(ctx, 540, 860, 1.1 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, t, HCOL, 1, False, "60/40")
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.3, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_setup(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    tag(ctx, 540, 440, "$10,000 EACH · 2005", C["white"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    race_chart(ctx, t, RACE1(t), XE1, years=(2005, 2007, 2009))
    if t > T["He"] - 0.15:
        pk = back(prog(t, T["He"] - 0.15, 0.35))
        tag(ctx, 540, 530, "HE: 100% SPY", LCOL, pk, 44, 0.03, C["ink"])
    bunting(ctx, "THE SETUP", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_split(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x05, 0x0C))
    stars(ctx, t, 20, 180, 1150, 3, 0.3)
    pk1 = back(prog(t, s0 + 0.05, 0.35))
    tag(ctx, 540, 450, "SHE: 60% SPY · 40% 10-YEAR TREASURIES", HCOL, pk1, 36, -0.03, C["ink"])
    fr = 0.6 if t > T["forty"] - 0.1 else 1.0
    pie(ctx, 540, 760, 230 * pk1 + 1, fr if t > T["sixty"] - 0.1 else 1.0, t, 1, "SPY", "BONDS", ease(prog(t, s0 + 0.1, 0.8)))
    if t > T["rebalances"] - 0.15:
        pk2 = back(prog(t, T["rebalances"] - 0.15, 0.35))
        cal_page(ctx, 250, 1050, 0.5 * pk2 + 1e-3, "EVERY", "JAN", 1, -0.06)
        tag(ctx, 700, 1060, "REBALANCES BACK TO 60/40", GOLD, pk2, 32, 0.03, C["ink"])
    bunting(ctx, "TWO PORTFOLIOS", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_shield)


def bars2(ctx, t, t0, t1, x0, y0, r1, r2, l1, l2, c1, c2, sc=600):
    for k, (lab, v, col, tt) in enumerate(((l1, r1, c1, t0), (l2, r2, c2, t1))):
        pk = ease(prog(t, tt - 0.1, 0.4))
        if pk <= 0:
            continue
        x = x0 + k * 300
        hh = sc * (-v) * pk
        rect(ctx, x, y0, 200, hh, col)
        text(ctx, f"{v * 100:.0f}%", x + 100, y0 + hh + 70, 70, col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
        text(ctx, lab, x + 100, y0 - 20, 40, C["white"], 1, HEAD, True, "center", outline=6, ocol=C["ink"])


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.2, di("2007-12-31")), (T["lead"] + 0.2, di("2009-12-31"))]
    if t < T["lead"] - 0.2:
        tag(ctx, 540, 440, "2008", C["red"], back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["white"])
        bars2(ctx, t, T["thirtyseven"], T["fourteen"], 240, 600, S08, P08, "ALL STOCKS", "60/40", LCOL, HCOL, 900)
    else:
        race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
        tag(ctx, 540, 440, "SHE TAKES THE LEAD", HCOL, back(prog(t, T["lead"] - 0.2, 0.3)), 50, -0.03, C["ink"])
        if t > T["years"] - 0.1:
            tag(ctx, 540, 530, "AND HOLDS IT FOR YEARS", C["white"], back(prog(t, T["years"] - 0.1, 0.3)), 42, 0.02, C["ink"])
    bunting(ctx, "THE CRASH", t, s0, [C["red"], C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_bull(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x14), (0x03, 0x08, 0x04))
    sun(ctx, 900, 250, 60, t, 0.6)
    pts = [(s0 + 0.1, di("2009-12-31")), (T["fourteen2"] + 0.3, di("2014-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2014-12-31"), years=(2005, 2010, 2015))
    if t < T["Then2"] - 0.1:
        pk = back(prog(t, T["bonds"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -300, -60, 600, 120, (0x05, 0x05, 0x05), 0.92, 22, shadow=False, border=GOLD)
        text(ctx, "BONDS WIN?", 0, 26, 74, GOLD, 1, HEAD, True, "center")
        ctx.restore()
    else:
        tag(ctx, 540, 440, "THE BULL MARKET RUNS", GRNC, back(prog(t, T["Then2"], 0.3)), 46, -0.03, C["ink"])
        if t > T["passes"] - 0.1:
            tag(ctx, 540, 530, "2014: HE PASSES HER", LCOL, back(prog(t, T["passes"] - 0.1, 0.3)), 46, 0.02, C["ink"])
    bunting(ctx, "ROUND 2", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x30, 0x0A, 0x12), (0x06, 0x02, 0x04))
    pts = [(s0 + 0.1, di("2014-12-31")), (T["front"], di("2020-03-23"))]
    race_chart(ctx, t, race_idx(t, pts), XE3, curtain=di("2020-03-23"), years=(2005, 2010, 2015, 2020))
    tag(ctx, 540, 440, "2020: THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["white"])
    if t > T["front"] - 0.1:
        tag(ctx, 540, 530, "SHE'S BACK IN FRONT...", HCOL, back(prog(t, T["front"] - 0.1, 0.3)), 44, 0.02, C["ink"])
    if t > T["briefly"] - 0.1:
        stamp_box(ctx, ["BRIEFLY."], 540, 1110, T["briefly"] - 0.1, t, STAMP_OR, 420, 70, -0.06)
    bunting(ctx, "ROUND 3", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THE UGLY YEAR:", W / 2, 470, 120, C["white"], r, 960, 0, 14)
    if t > T["twentytwo"] - 0.15:
        big_title(ctx, "2022", W / 2, 640, 190, GOLD, back(prog(t, T["twentytwo"] - 0.15, 0.35)), 980, 0, 16)
    if t > T["Stocks2"] - 0.1:
        bars2(ctx, t, T["eighteen"], 1e9, 240, 780, S22, B22, "STOCKS", "BONDS", LCOL, BNDC, 1500)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["eighteen"]) else e)


def s_shieldsc(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0A, 0x10), (0x06, 0x02, 0x04))
    big_title(ctx, "2022", W / 2, 470, 120, GOLD, 1, 980, 0, 14)
    bars2(ctx, t, -1, T["sixteen"], 240, 600, S22, B22, "STOCKS", "BONDS", LCOL, BNDC, 1500)
    if t > T["shield"] - 0.15:
        pk = back(prog(t, T["shield"] - 0.15, 0.35))
        shield(ctx, 540, 1045, 0.72 * pk + 1e-3, t, HCOL, 1, t > T["cracked"] - 0.05, "60/40")
        if t > T["cracked"] - 0.05:
            tag(ctx, 830, 1100, f"60/40: {P22 * 100:.0f}%", HCOL, back(prog(t, T["cracked"], 0.3)), 38, 0.04, C["ink"])
    bunting(ctx, "THE SHIELD", t, s0, [HCOL, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Her2"] - 0.1:
        a = back(prog(t, T["Her2"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"WORST DROP: 60/40 {MDD_P * 100:.0f}% · STOCKS {MDD_H * 100:.0f}% · 80/20: {money(SC80)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "60/40", money(RULE_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "ALL STOCKS", money(HOLD_V), LCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "FINAL COUNT", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["HER WORST DROP: HALF OF HIS.", "HIS ENDING: FAR BIGGER."], W / 2, 540, T["Her2"] - 0.05, t, STAMP_GR, 940, 60, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["His"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #42", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "setup": s_setup, "split": s_split, "crash": s_crash, "bull": s_bull,
            "y2020": s_y2020, "remember": s_remember, "shieldsc": s_shieldsc, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #42 overrides (death cross: sell for a year?)
LCOL = (0xFF, 0x8A, 0x2B)   # SELLS AT THE CROSS (orange) -> SV
HCOL = (0x4F, 0xC3, 0xF7)   # IGNORES IT (blue)           -> HV
SKC = (0xF0, 0x3E, 0x5A)


def xmark_big(ctx, cx, cy, s, col=SKC, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for sgn in (1, -1):
        ctx.new_path(); ctx.move_to(-60, -60 * sgn); ctx.line_to(60, 60 * sgn)
        ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(40); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.new_path(); ctx.move_to(-60, -60 * sgn); ctx.line_to(60, 60 * sgn)
        ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(24); ctx.stroke()
    ctx.restore()


def cross_chart(ctx, box, i0, i1, k, t, xi=None, a=1.0, labels=()):
    """real SPY price + 50-day (orange) + 200-day (white dashed-ish) averages; red X on the death cross"""
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    seg = np.r_[CL[i0:i1 + 1], M50[i0:i1 + 1], M200[i0:i1 + 1]]
    lo, hi = float(np.nanmin(seg)) * 0.97, float(np.nanmax(seg)) * 1.03
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, (0x9A, 0xA4, 0xB0), 3, 0.7 * a, glow=False)
    xs, ys = series_xy(M200, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 7, a, glow=True)
    xs, ys = series_xy(M50, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, GOLD, 7, a, glow=True)
    text(ctx, "SHORT-TERM AVG", bx + 10, by + 30, 24, GOLD, a, MONO, True, "left")
    text(ctx, "LONG-TERM AVG", bx + 10, by + 60, 24, C["white"], a, MONO, True, "left")
    if xi is not None and up >= xi:
        sx = sx_of(xi, i0, i1, box); sy = by + bh - (M50[xi] - lo) / (hi - lo) * bh
        xmark_big(ctx, sx, sy, 0.55 * back(prog(t, T["long"], 0.35)) + 0.01)
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")


def prop_x(ctx, x, y, px, t):
    fl = motion(t)[3]
    ctx.save(); ctx.translate(x + 50, y - 90)
    if fl:
        ctx.scale(-1, 1)
    ctx.rotate(math.sin(t * 4) * 0.1)
    card(ctx, -70, -45, 140, 90, C["white"], 1, 12, border=C["ink"])
    xmark_big(ctx, 0, 0, 0.42)
    ctx.restore()


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #42", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(HOLD_V), 805, 78, fit(ctx, money(HOLD_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["higher"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2006, 2007, 2008), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = S0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    for si, bi in zip(SELL_I, BUY_I):
        if s0_ <= si <= up:
            x1 = sx_of(si, s0_, xe, RBOX); x2 = sx_of(min(bi, up), s0_, xe, RBOX)
            rect(ctx, x1, by + bh - 18, max(2, x2 - x1), 18, LCOL, 0.35 * a)
            xmark_big(ctx, x1, by + bh - 30, 0.13)
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 3)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 3)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("IGNORES IT", HCOL), ("SELLS AT THE CROSS", LCOL))):
        rect(ctx, bx + bw - 330, by + 20 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + 30 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-12-31"); XE2 = di("2012-12-31")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x08, 0x10), (0x06, 0x02, 0x04))
    god_rays(ctx, W / 2, 480, t, 0.08, SKC, 14, 1400)
    for k in range(30):
        u = ((t * 0.3) + k / 30) % 1
        rect(ctx, (k * 137) % W, u * 1500, 4, 40, (0xFF, 0x80, 0x80), 0.12)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 440); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "DEATH CROSS:", 0, 0, 170, SKC, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 680); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "SELL", 0, 0, 200, C["white"], 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "1 YEAR?", 0, 0, 250, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 1040, "SPY · EVERY DEATH CROSS · 2005-2024", C["cream"], back(prog(tl, 1.0, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_x)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_x)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE APRIL FOOLS' DAY", hidden="APR 1, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -320, -70, 640, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -290, -22, fit(ctx, "EVIDENCE: " + label, 30, 580, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -290, 0, 580, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -290 + ((t * 0.9) % 1) * 580
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], S0 + 2), (SC["rules"], di("2006-03-31")), (SC["y2006"], di("2006-07-25")),
                               (SC["y2008"], di("2007-12-28"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.45, T["B"] - 0.8, "SELL", "IGNORE", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Watch"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    if t < T["B"] - 0.2:
        xmark_big(ctx, 540, 860, 1.2 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2006, 2007, 2008, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.3, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], SKC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


QR0, QR1 = di("2007-07-02"), di("2008-03-31")


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    tag(ctx, 540, 440, "THE DEATH CROSS", SKC, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["white"])
    cross_chart(ctx, (130, 540, 820, 300), QR0, QR1, ease(prog(t, T["short"] - 0.2, 1.6)), t, di("2007-12-28"),
                labels=(("SEP 2007", "2007-09-04"), ("JAN 2008", "2008-01-02")))
    for k, (title, col, x, tt) in enumerate((("SELL NEXT OPEN", LCOL, 290, T["He"]), ("WAIT 1 YEAR", HCOL, 790, T["sits"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1050); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -230, -60, 460, 120, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 22, fit(ctx, title, 60, 420), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2006(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x14), (0x03, 0x08, 0x04))
    sun(ctx, 900, 250, 60, t, 0.6)
    pts = [(s0 + 0.1, di("2006-07-25")), (T["climbs"] + 0.8, di("2007-07-27"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2006, 2007, 2008, 2009))
    tag(ctx, 540, 440, "2006: THE FIRST CROSS", SKC, back(prog(t, T["first"] - 0.1, 0.3)), 46, -0.03, C["white"])
    if t > T["climbs"] - 0.15:
        tag(ctx, 540, 530, "THE MARKET CLIMBS WITHOUT HIM", HCOL, back(prog(t, T["climbs"] - 0.15, 0.3)), 38, 0.02, C["ink"])
    bunting(ctx, "ROUND 1", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["climbs"]) else e, prop=prop_flag)


QD0, QD1 = di("2007-10-01"), di("2009-01-30")


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    if t < T["Now"] - 0.15:
        tag(ctx, 540, 440, "DEC 2007: ANOTHER CROSS", SKC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["white"])
        k = ease(prog(t, s0 + 0.1, T["forty"] - s0 - 0.1))
        zoom_chart(ctx, (130, 560, 820, 330), QD0, QD1, k, t,
                   [(I_S07, "SELL", LCOL, T["He2"]), (I_B08, "BUY", GRNC, T["forty"] - 0.2)],
                   labels=(("2008", "2008-01-02"), ("2009", "2009-01-02")))
        if t > T["forty"] - 0.1:
            pk = back(prog(t, T["forty"] - 0.1, 0.35))
            ctx.save(); ctx.translate(760, 1010); ctx.rotate(-0.05); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            text(ctx, "~40% CHEAPER", 0, 0, 80, GRNC, 1, HEAD, True, "center", outline=10, ocol=C["ink"])
            ctx.restore()
    else:
        race_chart(ctx, t, race_idx(t, [(T["Now"], di("2008-12-30")), (T["ahead"] + 0.4, di("2009-12-31"))]), XE1, years=(2006, 2007, 2008, 2009))
        tag(ctx, 540, 440, "HE'S WAY AHEAD!", LCOL, back(prog(t, T["Now"] - 0.1, 0.3)), 56, -0.03, C["ink"])
    bunting(ctx, "ROUND 2", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t > T["Now"] else "fire", lambda e: "smug" if e != "talk" else e)


def s_y2011(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x05, 0x0C))
    stars(ctx, t, 30, 180, 1200, 9, 0.4)
    pts = [(T["Twenty"], di("2009-12-31")), (T["gone"] + 0.3, di("2012-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2012-12-31"), years=(2006, 2008, 2010, 2012))
    if t < T["Twenty"] - 0.1:
        pk = back(prog(t, T["works"] - 0.2, 0.35))
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -330, -60, 660, 120, (0x05, 0x05, 0x05), 0.92, 22, shadow=False, border=GOLD)
        text(ctx, "THE CROSS WORKS?", 0, 26, 66, GOLD, 1, HEAD, True, "center")
        ctx.restore()
    else:
        tag(ctx, 540, 440, "2010 + 2011: TWO MORE CROSSES", SKC, back(prog(t, T["Twenty"] - 0.1, 0.3)), 38, -0.03, C["white"])
        if t > T["rips"] - 0.15:
            tag(ctx, 540, 530, "THE MARKET RIPS HIGHER", HCOL, back(prog(t, T["rips"] - 0.15, 0.3)), 44, 0.02, C["ink"])
    if t > T["lead"] - 0.1:
        stamp_box(ctx, ["LEAD: GONE"], 540, 1100, T["lead"] - 0.05, t, STAMP_OR, 480, 64, -0.06)
    bunting(ctx, "ROUND 3", t, s0, [HCOL, C["ink"], C["grey"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["rips"]) else e)


QF0, QF1 = di("2020-02-03"), di("2020-04-09")


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "APRIL FOOLS' DAY.", W / 2, 460, 120, GOLD, r, 980, 0, 14)
    if t > T["April2"] - 0.15:
        pk = back(prog(t, T["April2"] - 0.15, 0.35))
        cal_page(ctx, 210, 640, 0.55 * pk + 1e-3, "APR 2020" if t > T["twenty2"] - 0.1 else "APR 20??", "1", 1, -0.06)
    if t > T["cross2"] - 0.2:
        k = ease(prog(t, T["cross2"] - 0.2, 1.4))
        cross_chart(ctx, (330, 560, 640, 320), QF0, QF1, k, t, di("2020-03-31"), labels=(("FEB", "2020-02-10"), ("MAR 31", "2020-03-31")))
        if t > T["bottom"] - 0.1:
            bx, by, bw, bh = (330, 560, 640, 320)
            seg = np.r_[CL[QF0:QF1 + 1], M50[QF0:QF1 + 1], M200[QF0:QF1 + 1]]
            lo, hi = float(np.nanmin(seg)) * 0.97, float(np.nanmax(seg)) * 1.03
            sx = sx_of(I_BOT20, QF0, QF1, (330, 560, 640, 320)); sy = by + bh - (CL[I_BOT20] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 16 + 4 * math.sin(t * 8), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill()
            tag(ctx, sx - 40, sy + 70, "THE BOTTOM: MAR 23", GRNC, back(prog(t, T["bottom"], 0.3)), 28, 0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], SKC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["bottom"]) else e)


QG0, QG1 = di("2020-03-02"), di("2021-04-30")


def s_rebuy(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x14, 0x2A), (0x02, 0x04, 0x0A))
    tag(ctx, 540, 440, "SPY · MARCH 2020 - APRIL 2021", C["white"], back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["buys2"] - s0))
    zoom_chart(ctx, (130, 560, 820, 330), QG0, QG1, k, t,
               [(I_S20, "SELL", LCOL, s0 + 0.2), (I_B21, "BUY", REDC, T["buys2"] - 0.1)],
               labels=(("APR 2020", "2020-04-01"), ("APR 2021", "2021-04-01")))
    if t > T["sixty"] - 0.1:
        pk = back(prog(t, T["sixty"] - 0.1, 0.35))
        ctx.save(); ctx.translate(560, 1020); ctx.rotate(-0.05); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        text(ctx, "OVER +60%", 0, 0, 120, REDC, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
        ctx.restore()
        tag(ctx, 560, 1100, "TO GET BACK IN", C["white"], pk, 32, 0.03, C["ink"])
    bunting(ctx, "ONE YEAR LATER", t, s0, [C["blue"], C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: ("sad" if t > T["sixty"] else "neutral") if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Six"] - 0.1:
        a = back(prog(t, T["Six"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"WAIT 1 MONTH: {money(_R['scan']['21'])} · BACK AT THE GOLDEN CROSS: {money(_R['golden'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · OCT 2005 TO 2024 · 8 SELLS", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "SOLD AT EVERY CROSS", money(RULE_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "IGNORED IT", money(HOLD_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "FINAL TALLY", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["6 OF 8 SELLS:", "BOUGHT BACK HIGHER."], W / 2, 540, T["Six"] - 0.05, t, STAMP_OR, 900, 66, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["bought"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #43", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rules": s_rules, "y2006": s_y2006, "y2008": s_y2008, "y2011": s_y2011,
            "remember": s_remember, "rebuy": s_rebuy, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #43 overrides (+4.7% day: jump in or wait for the dip?)
LCOL = (0x22, 0xE5, 0x8B)   # A: JUMPS IN (green)
HCOL = (0x4F, 0xC3, 0xF7)   # B: WAITS FOR THE DIP (blue)


def gcandle(ctx, cx, cy, s, col=GRNC, a=1.0, wob=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(wob); ctx.scale(s, s)
    rect(ctx, -6, -150, 12, 300, C["ink"], a)
    card(ctx, -45, -110, 90, 220, col, a, 10, shadow=False, border=C["ink"])
    rect(ctx, -30, -95, 14, 150, C["white"], 0.35 * a)
    ctx.restore()


def prop_candle(ctx, x, y, px, t):
    fl = motion(t)[3]
    ctx.save(); ctx.translate(x + 40, y - 100)
    if fl:
        ctx.scale(-1, 1)
    gcandle(ctx, 0, 0, 0.42, GRNC, 1, math.sin(t * 4) * 0.12)
    ctx.restore()


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #43", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 600, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 615, 38, 340, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 785, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 615, 38, 340, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(A_V), 785, 78, fit(ctx, money(A_V), 36, 320, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["inn"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2008, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = X0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12000.0, 1.15 * float(max(np.nanmax(CUMA[s0_:hi]), np.nanmax(CUMB[s0_:hi]))))
    vmin = min(-6000.0, 1.15 * float(min(np.nanmin(CUMA[s0_:hi]), np.nanmin(CUMB[s0_:hi]))))
    yb = by + bh - (0 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$0 PROFIT", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    for i in RI:
        if s0_ <= i <= up:
            xx = sx_of(i, s0_, xe, RBOX)
            card(ctx, xx - 5, by + bh - 34, 10, 26, GRNC, 0.9 * a, 2, shadow=False)
    xs1, ys1 = series_xy(CUMB, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(CUMA, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "detective", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "party", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("B: WAITS FOR THE DIP", HCOL), ("A: JUMPS IN", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 80 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 70 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-06-30"); XE2 = di("2021-01-01")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x30, 0x1C), (0x01, 0x08, 0x04))
    god_rays(ctx, W / 2, 480, t, 0.09, GRNC, 14, 1400)
    for k in range(30):
        u = ((t * 0.3) + k / 30) % 1
        rect(ctx, (k * 137) % W, 1500 - u * 1500, 4, 40, (0x80, 0xFF, 0xB0), 0.12)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(510 + shake, 500); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "+4.7%", 0, 0, 270, GRNC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    arrow_up(ctx, 960, 235 + math.sin(t * 6) * 10, 0.42 * s_, GRNC)
    ctx.save(); ctx.translate(540, 650); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "IN ONE DAY", 0, 0, 110, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "BUY NOW?", 0, 0, 240, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 1040, "S&P 500 · MONDAY, NOV 23, 2026", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_candle)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_candle)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE MARCH MORNING", hidden="MAR ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -320, -70, 640, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -290, -22, fit(ctx, "EVIDENCE: " + label, 30, 580, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -290, 0, 580, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -290 + ((t * 0.9) % 1) * 580
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], X0 + 2), (SC["news"], di("2008-02-15"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.45, T["B"] - 0.5, "JUMP IN", "WAIT", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Watch"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    if t < T["B"] - 0.2:
        gcandle(ctx, 540, 860, 1.1 * back(prog(t, s0 + 0.05, 0.3)) + 1e-3, GRNC, 1, math.sin(t * 5) * 0.08)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2008, 2009)); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.3, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_news(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x26, 0x18), (0x02, 0x06, 0x04))
    for k in range(3):
        rect(ctx, 0, 300 + k * 6, W, 3, GRNC, 0.25)
    ticker = "S&P 500 +4.73% TO 7,237.17  ·  DOW +1,448 (+3.0%)  ·  NASDAQ +6.5%  ·  7-DAY LOSING STREAK OVER  ·  "
    xo = -((t - s0) * 260) % 2100
    rect(ctx, 0, 1760, W, 64, (0x05, 0x05, 0x05), 0.9)
    for j in range(3):
        text(ctx, ticker, xo + j * 2100, 1805, 34, GOLD, 1, MONO, True, "left")
    tag(ctx, 540, 450, "MONDAY · NOV 23, 2026", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    p = back(prog(t, s0 + 0.1, 0.35))
    big_title(ctx, "S&P 500: +4.7%", W / 2, 620, 150, GRNC, p, 980, -0.03, 16)
    text(ctx, "CLOSE 7,237.17", W / 2, 720, 44, C["white"], p, MONO, True, "center", outline=6, ocol=C["ink"])
    for j in range(5):
        hh = 80 + j * 35
        gcandle(ctx, 300 + j * 120, 930 - hh * 0.3, 0.4 + 0.12 * j * back(prog(t, s0 + 0.2 + j * 0.12, 0.3)) + 1e-3, GRNC if j == 4 else REDC, 1, 0)
    if t > T["best"] - 0.15:
        tag(ctx, 540, 1110, "BEST DAY SINCE APRIL 2025", GOLD, back(prog(t, T["best"] - 0.15, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "THE NEWS", t, s0, [GRNC, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e)


def s_count(ctx, t, s0, s1):
    grid_bg(ctx, (0x0E, 0x2A, 0x1E), (0x05, 0x10, 0x0A))
    tag(ctx, 540, 440, "SPY: UP 4% OR MORE IN ONE DAY", GRNC, back(prog(t, s0 + 0.05, 0.3)), 42, -0.03, C["ink"])
    # 27 candles, one per monster day, grouped by year
    yrs = [x["day"][:4] for x in ROWS]
    for k in range(27):
        tt = s0 + 0.15 + k * (T["twentyseven"] - s0 - 0.1) / 27
        pk = back(prog(t, tt, 0.25))
        if pk <= 0:
            continue
        cx = 150 + (k % 9) * 97; cy = 610 + (k // 9) * 175
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        gcandle(ctx, 0, 0, 0.36, GRNC)
        text(ctx, yrs[k], 0, 82, 22, C["white"], 0.85, MONO, True, "center")
        ctx.restore()
    if t > T["twentyseven"] - 0.1 and t < T["twins"] - 0.15:
        pk = back(prog(t, T["twentyseven"] - 0.1, 0.35))
        big_title(ctx, "27 TIMES", W / 2, 1110, 120, GOLD, pk, 700, -0.04, 14)
    if t > T["twins"] - 0.15:
        pk = back(prog(t, T["twins"] - 0.15, 0.35))
        for k, (lab, col, x) in enumerate((("A", LCOL, 330), ("B", HCOL, 750))):
            ctx.save(); ctx.translate(x, 1080); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -170, -60, 340, 120, col, 1, 22, border=C["ink"])
            text(ctx, lab, -105, 40, 110, C["ink"], 1, HEAD, True, "center")
            text(ctx, "$10,000", 45, 20, fit(ctx, "$10,000", 52, 190, MONO), C["ink"], 1, MONO, True, "center")
            ctx.restore()
    bunting(ctx, "THE CASE FILE", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "shock" if (e != "talk" and t > T["twentyseven"]) else e)


def rule_diagram(ctx, t, t0, cx=540, cy=760):
    """schematic: a jump, the dashed START line, the price falls back below it -> B's buy dot"""
    k = ease(prog(t, t0, 1.6))
    pts = [(-380, 60), (-300, 70), (-220, 50), (-200, -150), (-100, -130), (0, -60), (80, 40), (160, 110), (260, 80), (380, -40)]
    card(ctx, cx - 440, cy - 230, 880, 400, (0x0C, 0x10, 0x1C), 0.9, 16, border=C["grey"])
    for j in range(24):
        rect(ctx, cx - 400 + j * 34, cy + 55, 20, 4, GOLD, 0.8)
    text(ctx, "THE START", cx - 400, cy + 95, 26, GOLD, 1, MONO, True, "left")
    n = max(2, int(len(pts) * k) + 1)
    ctx.new_path(); ctx.move_to(cx + pts[0][0], cy + pts[0][1])
    for x_, y_ in pts[1:n]:
        ctx.line_to(cx + x_, cy + y_)
    ctx.set_source_rgba(*rgba(C["white"])); ctx.set_line_width(8); ctx.stroke()
    if n >= 4:
        text(ctx, "+4%", cx - 260, cy - 170, 44, GRNC, 1, HEAD, True, "center", outline=6, ocol=C["ink"])
        ctx.new_path(); ctx.arc(cx - 100, cy - 130, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(LCOL)); ctx.fill()
        text(ctx, "A BUYS", cx - 100, cy - 160, 28, LCOL, 1, MONO, True, "center", outline=5, ocol=C["ink"])
    if n >= 8:
        ctx.new_path(); ctx.arc(cx + 120, cy + 75, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(HCOL)); ctx.fill()
        text(ctx, "B BUYS", cx + 190, cy + 140, 28, HCOL, 1, MONO, True, "center", outline=5, ocol=C["ink"])


def s_rules(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x2B, 0x3A), (0x0B, 0x16, 0x1F))
    tag(ctx, 540, 440, "THE RULES", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    rule_diagram(ctx, t, s0 + 0.1)
    for k, (title, col, x, tt) in enumerate((("A: NEXT MORNING", LCOL, 290, T["A2"]), ("B: BELOW THE START", HCOL, 790, T["drop"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1060); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -55, 470, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 56, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["year"] - 0.15:
        tag(ctx, 540, 1140, "SCORED 1 YEAR LATER", GOLD, back(prog(t, T["year"] - 0.15, 0.3)), 34, 0.02, C["ink"])
    bunting(ctx, "THE RULES", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2008-02-15")), (T["every"] + 0.4, di("2008-12-31")), (T["ahead"], di("2009-02-27"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2008, 2009))
    tag(ctx, 540, 440, "2008: THE DIP CAME BACK EVERY TIME", HCOL, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    if t > T["pulls"] - 0.15:
        tag(ctx, 540, 530, "B PULLS WAY AHEAD", HCOL, back(prog(t, T["pulls"] - 0.15, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "ROUND 1-11", t, s0, [C["red"], C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


def s_rounds(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x05, 0x0C))
    stars(ctx, t, 30, 180, 1200, 9, 0.4)
    nb = 0
    for k in range(27):
        tt = s0 + 0.2 + k * (T["rounds"] - s0 - 0.1) / 27
        on = t >= tt
        cx = 150 + (k % 9) * 97; cy = 520 + (k // 9) * 120
        col = (HCOL if WINB[k] else LCOL) if on else (0x30, 0x36, 0x40)
        if on and WINB[k]:
            nb += 1
        pk = 1 + 0.25 * (1 - ease(prog(t, tt, 0.25))) if on else 1
        ctx.save(); ctx.translate(cx, cy); ctx.scale(pk, pk)
        card(ctx, -42, -42, 84, 84, col, 1, 12, shadow=False, border=C["ink"])
        text(ctx, "B" if (on and WINB[k]) else ("A" if on else "?"), 0, 18, 50, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
        if k % 9 == 0:
            text(ctx, ROWS[k]["day"][:4], 60, cy + 10, 22, C["white"], 0.7, MONO, True, "center")
    pk = back(prog(t, s0 + 0.1, 0.3))
    ctx.save(); ctx.translate(540, 440); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
    card(ctx, -330, -50, 660, 100, (0x05, 0x05, 0x05), 0.92, 18, shadow=False, border=HCOL)
    text(ctx, f"B WINS {nb} OF 27 ROUNDS", 0, 20, fit(ctx, "B WINS 19 OF 27 ROUNDS", 60, 620), HCOL, 1, HEAD, True, "center")
    ctx.restore()
    if t > T["So"] - 0.15:
        q = back(prog(t, T["So"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 950); ctx.rotate(-0.04); ctx.scale(max(q, 1e-3), max(q, 1e-3))
        card(ctx, -340, -60, 680, 120, GOLD, 1, 22, border=C["ink"])
        text(ctx, "SO PATIENCE PAYS?", 0, 26, 70, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "ALL 27 ROUNDS", t, s0, [HCOL, C["ink"], C["grey"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


QM0, QM1 = di("2009-02-02"), di("2010-03-12")


def start_line(ctx, box, i0, i1, lvl, col=GOLD, label="THE START"):
    bx, by, bw, bh = box
    seg = CL[i0:i1 + 1]; lo, hi = float(seg.min()) * 0.96, float(seg.max()) * 1.04
    yy = by + bh - (lvl - lo) / (hi - lo) * bh
    for j in range(int(bw / 34)):
        rect(ctx, bx + j * 34, yy - 2, 20, 4, col, 0.9)
    text(ctx, label, bx + bw - 10, yy + 34, 24, col, 1, MONO, True, "right", outline=4, ocol=C["ink"])
    return lo, hi


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["bottom"] - 0.15:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THAT MARCH MORNING?", W / 2, 470, 120, GOLD, r, 980, 0, 14)
        if t > T["Two2"] - 0.15:
            pk = back(prog(t, T["Two2"] - 0.15, 0.35))
            cal_page(ctx, 540, 820, 0.9 * pk + 1e-3, "MAR 2009" if t > T["nine"] - 0.1 else "MAR 20??", "10", 1, -0.06 + 0.03 * math.sin(t * 4))
    else:
        box = (130, 560, 820, 330)
        k = ease(prog(t, T["bottom"] - 0.15, 1.4))
        zoom_chart(ctx, box, QM0, QM1, k, t, [(I_M09 + 1, "A BUYS", LCOL, T["bottom"])],
                   labels=(("MAR 2009", "2009-03-10"), ("MAR 2010", "2010-03-01")))
        start_line(ctx, box, QM0, QM1, CL[I_M09P], GOLD, "THE START: MAR 9 CLOSE")
        tag(ctx, 540, 450, "MAR 10, 2009 · +6% · A DAY AFTER THE BOTTOM", C["cream"], back(prog(t, T["bottom"] - 0.1, 0.3)), 32, -0.03, C["ink"])
        if t > T["never"] - 0.1:
            stamp_box(ctx, ["THE DIP NEVER CAME"], 540, 1010, T["never"] - 0.05, t, STAMP_OR, 760, 60, -0.06)
        if t > T["cash"] - 0.15:
            hourglass(ctx, 900, 1110, 0.4, t)
            tag(ctx, 540, 1120, "B: IN CASH ALL YEAR", HCOL, back(prog(t, T["cash"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective" if t < T["bottom"] else "night", lambda e: "shock" if (e != "talk" and t > T["never"]) else e,
          prop=prop_magnifier if t < T["bottom"] else None)


QT0, QT1 = di("2020-03-02"), di("2021-04-09")


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x14, 0x2A), (0x02, 0x04, 0x0A))
    tag(ctx, 540, 450, "MARCH 24 + APRIL 6, 2020", C["white"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    box = (130, 560, 820, 330)
    k = ease(prog(t, s0 + 0.1, 1.3))
    zoom_chart(ctx, box, QT0, QT1, k, t, [(I_M24 + 1, "A BUYS", LCOL, s0 + 0.5), (I_A06 + 1, "A BUYS", LCOL, s0 + 0.9)],
               labels=(("MAR 2020", "2020-03-10"), ("APR 2021", "2021-04-01")))
    start_line(ctx, box, QT0, QT1, CL[I_M24 - 1], GOLD, "START: MAR 23")
    if t > T["same"] - 0.15:
        stamp_box(ctx, ["NO DIP. AGAIN."], 540, 1060, T["same"] - 0.1, t, STAMP_OR, 620, 64, -0.05)
    bunting(ctx, "2020", t, s0, [C["blue"], C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Twenty2"] - 0.1:
        a = back(prog(t, T["Twenty2"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"WAIT MAX 1 MONTH, THEN BUY ANYWAY: {money(_R['var']['21'])} · WAITING WINS"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "27 ROUNDS · $10,000 EACH · 1 YEAR", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "A: JUMPED IN", money(A_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "B: WAITED FOR THE DIP", money(B_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "ALL ROUNDS ADDED UP", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["20 DIPS CAME BACK.", "7 DIDN'T: THE BOTTOM WAS IN."], W / 2, 540, T["Twenty2"] - 0.05, t, STAMP_GR, 940, 60, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["bottom2"], 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #44", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "news": s_news, "count": s_count, "rules": s_rules, "y2008": s_y2008,
            "rounds": s_rounds, "remember": s_remember, "y2020": s_y2020, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #45 overrides (Bollinger Bands)
LCOL = (0xC0, 0x7C, 0xFF)   # A: THE BANDS (violet)
HCOL = (0x4F, 0xC3, 0xF7)   # B: BUY & HOLD (blue)


def bb_chart(ctx, box, i0, i1, k, t, marks=True, a=1.0, labels=(), tmark=None):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    seg = np.r_[CL[i0:i1 + 1], BLO[i0:i1 + 1], BUP[i0:i1 + 1]]
    lo, hi = float(np.nanmin(seg)) * 0.98, float(np.nanmax(seg)) * 1.02
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    # band fill
    xs_u, ys_u = series_xy(BUP, i0, i1, up, box, lo, hi, 1); xs_l, ys_l = series_xy(BLO, i0, i1, up, box, lo, hi, 1)
    ctx.new_path(); ctx.move_to(xs_u[0], ys_u[0])
    for x_, y_ in zip(xs_u, ys_u):
        ctx.line_to(x_, y_)
    for x_, y_ in zip(xs_l[::-1], ys_l[::-1]):
        ctx.line_to(x_, y_)
    ctx.close_path(); ctx.set_source_rgba(*rgba(LCOL, 0.16 * a)); ctx.fill()
    poly(ctx, xs_u, ys_u, LCOL, 4, 0.9 * a, glow=False); poly(ctx, xs_l, ys_l, LCOL, 4, 0.9 * a, glow=False)
    xs, ys = series_xy(BMID, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, GOLD, 3, 0.8 * a, glow=False)
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    if marks:
        for bi, si in zip(TB_I, TS_I):
            for mi, lab, col, dy in ((bi, "BUY", GRNC, 60), (si, "SELL", REDC, -60)):
                if i0 <= mi <= up and (tmark is None or t >= tmark):
                    sx = sx_of(mi, i0, i1, box); sy = by + bh - (OP[mi] - lo) / (hi - lo) * bh
                    ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
                    card(ctx, sx - 44, sy + dy - 20, 88, 40, col, 1, 8, border=C["ink"])
                    text(ctx, lab, sx, sy + dy + 10, 24, C["ink"], 1, HEAD, True, "center")
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return lo, hi


def prop_band(ctx, x, y, px, t):
    fl = motion(t)[3]
    ctx.save(); ctx.translate(x + 60, y - 120)
    if fl:
        ctx.scale(-1, 1)
    ctx.rotate(math.sin(t * 4) * 0.1)
    card(ctx, -70, -50, 140, 100, (0x0C, 0x10, 0x1C), 1, 12, border=C["white"])
    for k, col in enumerate((LCOL, GOLD, LCOL)):
        ctx.new_path(); ctx.move_to(-55, -25 + k * 25)
        for j in range(12):
            ctx.line_to(-55 + j * 10, -25 + k * 25 + math.sin(j * 0.8 + t * 3) * 8)
        ctx.set_source_rgba(*rgba(col)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #45", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["big"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    # IN-MARKET barcode
    xs_ = None
    for bi, si in zip(TB_I, TS_I):
        if s0_ <= bi <= up:
            x1 = sx_of(bi, s0_, xe, RBOX); x2 = sx_of(min(si, up), s0_, xe, RBOX)
            rect(ctx, x1, by + bh - 16, max(2, x2 - x1), 16, LCOL, 0.55 * a)
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "lab", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("BOLLINGER BANDS", LCOL))):
        rect(ctx, bx + bw - 300, by + 20 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 265, by + 30 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-06-30"); XE2 = di("2014-12-31")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x20, 0x0C, 0x3A), (0x05, 0x02, 0x0C))
    god_rays(ctx, W / 2, 480, t, 0.08, LCOL, 14, 1400)
    for k in range(3):
        ctx.new_path()
        for j in range(60):
            x_ = j * 19; y_ = 1180 + (k - 1) * 90 + math.sin(j * 0.25 + t * 2) * 50
            (ctx.move_to if j == 0 else ctx.line_to)(x_, y_)
        ctx.set_source_rgba(*rgba(LCOL if k != 1 else GOLD, 0.35)); ctx.set_line_width(6); ctx.stroke()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 500); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "65 WINS", 0, 0, 250, GRNC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "20 LOSSES", 0, 0, 200, REDC, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 920, "BOLLINGER BANDS · SPY · 20 YEARS", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "lab", lambda e: "shock" if e != "talk" else e, prop=prop_band)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "lab", lambda e: "shock", prop=prop_band)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SEPTEMBER TRADE", hidden="SEP ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -320, -70, 640, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -290, -22, fit(ctx, "EVIDENCE: " + label, 30, 580, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -290, 0, 580, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -290 + ((t * 0.9) % 1) * 580
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["bands"], di("2005-06-30"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.5, T["B"] - 0.6, "BANDS", "HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Watch"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    elif t > s0:
        bb_chart(ctx, (180, 620, 720, 260), di("2018-01-02"), di("2018-04-30"), 1.0, t, marks=False)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.3, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


QB0, QB1 = di("2018-01-02"), di("2018-04-30")


def s_bands(ctx, t, s0, s1):
    grid_bg(ctx, (0x1E, 0x12, 0x36), (0x0B, 0x07, 0x16))
    tag(ctx, 540, 440, "BOLLINGER BANDS (20 DAYS, 2 STDEV)", LCOL, back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, 1.6))
    bb_chart(ctx, (130, 540, 820, 330), QB0, QB1, k, t, marks=t > T["Buy"] - 0.2, labels=(("JAN 2018", "2018-01-10"), ("APR 2018", "2018-04-20")))
    for kk, (title, col, x, tt) in enumerate((("BELOW LOWER BAND: BUY", GRNC, 290, T["Buy"]), ("BACK TO MIDDLE: SELL", REDC, 790, T["Sell"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1060); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -55, 470, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_wins(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x14), (0x03, 0x08, 0x04))
    sun(ctx, 900, 250, 60, t, 0.6)
    pts = [(s0 + 0.1, di("2005-06-30")), (T["Then"], di("2007-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "$10,000 · SPY · FROM 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["Small"] - 0.15:
        tag(ctx, 540, 530, "SMALL BOUNCES, SMALL WINS", GRNC, back(prog(t, T["Small"] - 0.15, 0.3)), 42, 0.02, C["ink"])
        nw = 0
        for kk, (bi, w) in enumerate(zip(TB_I, TWIN)):
            if TRD[kk][0] > "2007-12-31":
                break
            tt = T["Small"] + kk * 0.12
            if t >= tt:
                card(ctx, 120 + (kk % 12) * 72, 1060 + (kk // 12) * 66, 58, 54, GRNC if w else REDC, 1, 10, shadow=False, border=C["ink"])
    bunting(ctx, "2005-2007", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2008-01-02")), (T["ahead"], di("2009-03-09"))]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["white"])
    if t > T["half"] - 0.15:
        tag(ctx, 540, 530, "HALF THE TIME IN CASH", GOLD, back(prog(t, T["half"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    if t > T["ahead"] - 0.15:
        stamp_box(ctx, ["WAY AHEAD!"], 540, 1090, T["ahead"] - 0.1, t, STAMP_GR, 520, 70, -0.05)
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t > T["ahead"] else "fire", lambda e: "smug" if e != "talk" else e)


QS0, QS1 = di("2008-08-01"), di("2008-11-14")


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["That"] - 0.1:
        pk = back(prog(t, s0 + 0.05, 0.35))
        ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -360, -60, 720, 120, (0x05, 0x05, 0x05), 0.92, 22, shadow=False, border=GOLD)
        text(ctx, "SO THE BANDS WORK?", 0, 26, 70, GOLD, 1, HEAD, True, "center")
        ctx.restore()
    elif t < T["bought"] - 0.15:
        r = back(prog(t, T["That"] - 0.1, 0.35))
        big_title(ctx, "THAT SEPTEMBER TRADE?", W / 2, 500, 110, GOLD, r, 980, 0, 14)
    else:
        box = (130, 560, 820, 330)
        k = ease(prog(t, T["bought"] - 0.15, T["Sold"] - T["bought"] + 0.5))
        lo, hi = bb_chart(ctx, box, QS0, QS1, k, t, marks=True, labels=(("AUG 2008", "2008-08-11"), ("NOV 2008", "2008-11-07")))
        tag(ctx, 540, 450, "BOUGHT: SEP 5, 2008", GRNC, back(prog(t, T["bought"] - 0.1, 0.3)), 40, -0.03, C["ink"])
        if t > T["Lehman"] - 0.1:
            sx = sx_of(I_LEH, QS0, QS1, box)
            for j in range(10):
                rect(ctx, sx - 2, box[1] + j * 34, 4, 20, REDC, 0.9)
            tag(ctx, sx + 120, box[1] + 30, "LEHMAN: SEP 15", REDC, back(prog(t, T["Lehman"] - 0.1, 0.3)), 26, 0.03, C["white"])
        if t > T["twentytwo"] - 0.15:
            pk = back(prog(t, T["twentytwo"] - 0.15, 0.35))
            ctx.save(); ctx.translate(560, 1040); ctx.rotate(-0.05); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            text(ctx, f"{SEP_R * 100:.1f}%", 0, 0, 130, REDC, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
            ctx.restore()
            tag(ctx, 560, 1120, "SOLD OCT 31", C["white"], pk, 30, 0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective" if t < T["bought"] else "fire", lambda e: "shock" if (e != "talk" and t > T["twentytwo"]) else e,
          prop=prop_magnifier if t < T["bought"] else None)


def s_erased(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x06, 0x02, 0x04))
    big_title(ctx, "ONE LOSS =", W / 2, 470, 120, C["white"], back(prog(t, s0 + 0.05, 0.35)), 900, -0.03, 14)
    for kk in range(9):
        tt = T["eight"] - 0.3 + kk * 0.08
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        cx = 180 + (kk % 5) * 180; cy = 660 + (kk // 5) * 200
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -70, -70, 140, 140, GRNC if kk < 8 else (0x30, 0x36, 0x40), 1, 20, border=C["ink"])
        text(ctx, "WIN" if kk < 8 else "+", 0, 18, 50, C["ink"], 1, HEAD, True, "center")
        if kk < 8 and t > T["eight"] + 0.6:
            xmark(ctx, 0, 0, 50, C["red"], 12)
        ctx.restore()
    if t > T["eight"] + 0.3:
        tag(ctx, 540, 1110, "MORE THAN 8 AVERAGE WINS", REDC, back(prog(t, T["eight"] + 0.3, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "THE DAMAGE", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e)


def s_cash(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x14, 0x2A), (0x02, 0x04, 0x0A))
    stars(ctx, t, 30, 180, 1200, 9, 0.4)
    pts = [(s0 + 0.1, di("2009-06-30")), (T["five"] + 0.3, di("2013-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2013-12-31"), years=(2005, 2008, 2011, 2014))
    tag(ctx, 540, 440, "CASH 4 DAYS OUT OF 5", HCOL, back(prog(t, T["Cash"] - 0.15, 0.3)), 50, -0.03, C["ink"])
    bunting(ctx, "AFTER 2009", t, s0, [C["blue"], C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Winning"] - 0.1:
        a = back(prog(t, T["Winning"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1010); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = "85 TRADES · 76% WINNERS · EXIT AT THE UPPER BAND INSTEAD: $35,467"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · MAR 2005 TO 2024 · 85 TRADES", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "BOLLINGER BANDS", money(BB_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "FINAL COUNT", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["WINNING OFTEN", "ISN'T WINNING BIG."], W / 2, 540, T["Winning"] - 0.05, t, STAMP_OR, 880, 70, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["big"] - 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #46", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "bands": s_bands, "wins": s_wins, "crash": s_crash, "remember": s_remember,
            "erased": s_erased, "cash": s_cash, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #46 overrides (Dow 50,000: sell the milestone?)
LCOL = (0xFF, 0x9E, 0x2C)   # A: MILESTONE SELLER (orange)
HCOL = (0x4F, 0xC3, 0xF7)   # B: BUY & HOLD (blue)
STONE = (0xB8, 0xBE, 0xC8)
NAVY0, NAVY1 = (0x0C, 0x18, 0x3A), (0x02, 0x05, 0x10)


def milestone(ctx, cx, cy, s, label, a=1.0, col=STONE, rot=0.0, glow=False, t=0.0):
    """a roadside milestone stone (rounded top) with a carved number (original drawing)"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    if glow:
        for r_, al in ((150, 0.10), (120, 0.14)):
            ctx.new_path(); ctx.arc(0, -40, r_, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, al * a * (0.8 + 0.2 * math.sin(t * 5)))); ctx.fill()
    ctx.save(); ctx.translate(10, 12)
    ctx.new_path(); ctx.move_to(-90, 90); ctx.line_to(-90, -40); ctx.arc(0, -40, 90, math.pi, 0); ctx.line_to(90, 90); ctx.close_path()
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill(); ctx.restore()
    ctx.new_path(); ctx.move_to(-90, 90); ctx.line_to(-90, -40); ctx.arc(0, -40, 90, math.pi, 0); ctx.line_to(90, 90); ctx.close_path()
    ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.arc(-30, -70, 22, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.fill()
    rect(ctx, -110, 84, 220, 22, (0x3A, 0x2A, 0x1A), a)
    text(ctx, label, 0, 10, fit(ctx, label, 64, 150, HEAD), C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_stone(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.08
    milestone(ctx, x + 75, y - 150, 0.62, "50K", 1, GOLD, -0.15 + sw)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #46", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["seventeen"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    # OUT-OF-MARKET bands (sold at a milestone, waiting 3 months)
    for si, bi in zip(MS_SI, MS_BI):
        if s0_ <= si <= up:
            x1 = sx_of(si, s0_, xe, RBOX); x2 = sx_of(min(bi, up), s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, LCOL, 0.20 * a)
            rect(ctx, x1, by + bh - 16, max(3, x2 - x1), 16, LCOL, 0.85 * a)
            ctx.save(); ctx.translate(x1, by - 2); ctx.rotate(math.pi / 4)
            rect(ctx, -9, -9, 18, 18, GOLD, a); ctx.restore()
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("MILESTONE SELLER", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


XE1 = di("2009-06-30"); XE2 = di("2021-12-31")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, NAVY0, NAVY1)
    god_rays(ctx, W / 2, 470, t, 0.09, GOLD, 14, 1400)
    for k in range(26):
        u = ((t * 0.25) + k / 26) % 1
        rect(ctx, (k * 151) % W, 1500 - u * 1500, 5, 30, GOLD, 0.12)
    skyline(ctx, 1240, t, 5, (0x10, 0x1C, 0x3C), True)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "THE DOW", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 610); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "50,000", 0, 0, 270, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    milestone(ctx, 190, 1060, 1.05 * max(p, 1e-3), "50K", 1, STONE, -0.06, True, t)
    if show_tag and tl >= T["SPY"] - 0.15:
        tag(ctx, 540, 800, "SPY HIT 10 ROUND-NUMBER MILESTONES", C["cream"], back(prog(tl, T["SPY"] - 0.15, 0.3)), 34, -0.03)
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 150, "DOW CLOSE NOV 24: 50,018.70", HCOL, back(prog(tl, 0.7, 0.3)), 30, 0.02, C["ink"])


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_stone)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_stone)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE MILESTONE BEFORE 2008", hidden="SPY $1?? · ??? 2007"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["headline"], di("2005-09-30")), (SC["rule"], di("2006-06-30")),
                               (SC["s200"], di("2007-03-30"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.5, T["Hold"] - 0.1, "SELL IT", "HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["One"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    else:
        milestone(ctx, 540, 820, 1.3, "50K", 1, GOLD, 0.04 * math.sin(t * 3), True, t)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.3, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def newspaper(ctx, cx, cy, s, head1, head2, a=1.0, rot=-0.05):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -400, -230, 800, 460, (0xF4, 0xEE, 0xDF), a, 10, border=C["ink"])
    text(ctx, "THE DAILY TICKER", 0, -170, 50, C["ink"], a, HEAD, True, "center")
    rect(ctx, -370, -150, 740, 6, C["ink"], a); rect(ctx, -370, -138, 740, 2, C["ink"], a)
    text(ctx, head1, 0, -50, fit(ctx, head1, 110, 720), C["ink"], a, HEAD, True, "center")
    text(ctx, head2, 0, 60, fit(ctx, head2, 80, 720), (0x6A, 0x5A, 0x4A), a, HEAD, True, "center")
    for j in range(5):
        rect(ctx, -370, 110 + j * 22, 340 if j % 2 else 300, 8, (0x9A, 0x90, 0x80), a)
        rect(ctx, 30, 110 + j * 22, 340, 8, (0x9A, 0x90, 0x80), a)
    ctx.restore()


def s_headline(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x1C, 0x36), (0x06, 0x08, 0x12))
    for k, lv in enumerate(MS_LV):
        tt = s0 + 0.1 + k * 0.12
        pk = back(prog(t, tt, 0.3))
        if pk > 0:
            milestone(ctx, 130 + (k % 5) * 205, 520 + (k // 5) * 270, 0.78 * pk, f"${lv}", 1, STONE, (-1) ** k * 0.04)
    q = back(prog(t, T["headline"] - 0.15, 0.35))
    if q > 0:
        newspaper(ctx, 540, 720, q * 1.0, "A NEW ROUND NUMBER!", "RECORD HIGHS EVERYWHERE", 1, -0.04)
    if t > T["top"] - 0.15:
        stamp_box(ctx, ["THE TOP IS IN!"], 540, 1050, T["top"] - 0.1, t, C["red"], 760, 86, -0.07)
    bunting(ctx, "THE HEADLINE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "shock" if (e != "talk" and t > T["top"]) else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x1E, 0x12, 0x30), (0x06, 0x03, 0x0C))
    race_chart(ctx, t, race_idx(t, [(s0, di("2007-03-30")), (s1, di("2007-07-31"))]), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 450, "$10,000 · SPY · FROM 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    for kk, (title, col, x, tt) in enumerate((("MILESTONE: SELL", REDC, 290, T["sells"]), ("3 MONTHS: BUY BACK", GRNC, 790, T["buys"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1080); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -55, 470, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["sells"] + 0.25:
        text(ctx, "NEXT OPEN", 290, 1165, 24, C["white"], 0.8, MONO, True, "center", outline=5, ocol=C["ink"])
    if t > T["three"]:
        text(ctx, "63 TRADING DAYS", 790, 1165, 24, C["white"], 0.8, MONO, True, "center", outline=5, ocol=C["ink"])
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


Q14A, Q14B = di("2014-06-02"), di("2015-01-30")


def s_s200(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x2A), (0x02, 0x06, 0x08))
    sun(ctx, 920, 250, 55, t, 0.5)
    if t > T["two"] - 0.15:
        tag(ctx, 540, 450, "SPY HITS $200 · AUG 2014", GOLD, back(prog(t, T["two"] - 0.15, 0.3)), 44, -0.03, C["ink"])
    box = (130, 560, 820, 330)
    k = ease(prog(t, s0 + 0.1, T["more"] - s0))
    zoom_chart(ctx, box, Q14A, Q14B, k, t, [(I_14S, "SELL", REDC, T["sells2"] - 0.1), (I_14B, "BUY", GRNC, T["Three"] + 0.3)],
               labels=(("JUN 2014", "2014-06-16"), ("JAN 2015", "2015-01-16")))
    if t > T["sells2"]:
        seg = CL[Q14A:Q14B + 1]; lo, hi = float(seg.min()) * 0.96, float(seg.max()) * 1.04
        yl = box[1] + box[3] - (OP[I_14S] - lo) / (hi - lo) * box[3]
        for j in range(20):
            rect(ctx, box[0] + j * 42, yl - 2, 24, 4, REDC, 0.7)
    if t > T["more"] - 0.12:
        stamp_box(ctx, ["PAID MORE"], 540, 1060, T["more"] - 0.1, t, STAMP_OR, 560, 80, -0.06)
    bunting(ctx, "MILESTONE #2", t, s0, [GOLD, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["more"]) else e, prop=prop_flag)


LAD = [(250, T["Two"]), (350, T["threefifty"]), (400, T["four"])]


def s_ladder(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0E, 0x16), (0x08, 0x02, 0x05))
    pts = [(s0 + 0.1, di("2015-01-30")), (T["Seven"], di("2021-12-31"))]
    race_chart(ctx, t, race_idx(t, pts), XE2, curtain=di("2021-12-31"), years=(2005, 2010, 2015, 2020))
    if t < T["Seven"] - 0.15:
        for k, (lv, tt) in enumerate(LAD):
            pk = back(prog(t, tt - 0.12, 0.35))
            if pk > 0:
                milestone(ctx, 250 + k * 290, 470, 0.62 * pk, f"${lv}", 1, STONE, (-1) ** k * 0.05)
                if t > tt + 0.35:
                    tag(ctx, 250 + k * 290, 540, "HIGHER", REDC, back(prog(t, tt + 0.35, 0.3)), 30, 0.04, C["white"])
    else:
        tag(ctx, 540, 450, "BOUGHT BACK HIGHER", REDC, back(prog(t, T["Seven"] - 0.15, 0.3)), 46, -0.03, C["white"])
    if t > T["Seven"] - 0.1:
        done = [k for k in range(len(MTR)) if "buy" in MTR[k]]
        for j, k in enumerate(done):
            tt = T["Seven"] - 0.1 + j * 0.1
            pk = back(prog(t, tt, 0.3))
            if pk <= 0:
                continue
            cx = 120 + j * 105; cy = 1085
            ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -46, -46, 92, 92, REDC if MS_HIGHER[k] else (0x30, 0x36, 0x40), 1, 14, border=C["ink"])
            text(ctx, f"{MS_LV[k]}", 0, 12, 34, C["white"], 1, HEAD, True, "center")
            ctx.restore()
    bunting(ctx, "2015-2021", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


QM0, QM1 = di("2007-03-01"), di("2009-04-30")


def m07_chart(ctx, t, k, marks):
    box = (130, 560, 820, 330)
    zoom_chart(ctx, box, QM0, QM1, k, t, marks, labels=(("2007", "2007-06-15"), ("2008", "2008-06-16"), ("2009", "2009-03-02")))
    return box


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["May"] - 0.15:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "THAT MILESTONE", W / 2, 520, 120, GOLD, r, 980, -0.03, 14)
        big_title(ctx, "BEFORE 2008?", W / 2, 680, 120, C["white"], back(prog(t, s0 + 0.3, 0.35)), 980, 0.02, 14)
        milestone(ctx, 540, 960, 0.9, "$1??", 1, STONE, 0.04 * math.sin(t * 3), True, t)
    else:
        k = ease(prog(t, T["May"] - 0.15, T["cheaper"] + 0.4 - T["May"])) * (di("2007-09-14") - QM0) / (QM1 - QM0)
        m07_chart(ctx, t, k, [(I_M07S, "SELL", REDC, T["sells3"] - 0.1), (I_M07B, "BUY", GRNC, T["cheaper"] - 0.1)])
        tag(ctx, 540, 450, "SPY HITS $150 · MAY 2007", GOLD, back(prog(t, T["May"] - 0.1, 0.3)), 44, -0.03, C["ink"])
        if t > T["cheaper"] - 0.1:
            tag(ctx, 560, 1070, "BOUGHT BACK CHEAPER · AUG 3", GRNC, back(prog(t, T["cheaper"] - 0.1, 0.3)), 40, 0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "smug" if (e != "talk" and t > T["cheaper"]) else e, prop=prop_magnifier)


def s_genius(ctx, t, s0, s1):
    if t > T["never"] - 0.2:
        rain_bg(ctx, t)
    else:
        bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    f1 = (di("2007-09-14") - QM0) / (QM1 - QM0); f2 = (I_TOP07 + 8 - QM0) / (QM1 - QM0)
    if t < T["top2"]:
        k = lerp(f1, f2, ease(prog(t, T["August"] - 0.2, T["top2"] - T["August"] + 0.2)))
    else:
        k = lerp(f2, 1.0, ease(prog(t, T["never"] - 0.3, 1.0)))
    box = m07_chart(ctx, t, k, [(I_M07S, "SELL", REDC, 0), (I_M07B, "BUY", GRNC, 0)])
    tag(ctx, 540, 450, "SPY HITS $150 · MAY 2007", GOLD, 1, 44, -0.03, C["ink"])
    if t < T["August"]:
        stamp_box(ctx, ["GENIUS?"], 540, 1060, T["Genius"] - 0.05, t, STAMP_GR, 520, 90, -0.06)
    if t > T["top2"] - 0.15:
        seg = CL[QM0:QM1 + 1]; lo, hi = float(seg.min()) * 0.96, float(seg.max()) * 1.04
        sx = sx_of(I_TOP07, QM0, QM1, box); sy = box[1] + box[3] - (CL[I_TOP07] - lo) / (hi - lo) * box[3]
        pk = back(prog(t, T["top2"] - 0.15, 0.3))
        ctx.new_path(); ctx.arc(sx, sy, 22 * pk + 1e-3, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.set_line_width(6); ctx.stroke()
        tag(ctx, sx + 90, sy - 50, "THE TOP · OCT 2007", GOLD, pk, 26, 0.03, C["ink"])
    if t > T["never"] - 0.15:
        tag(ctx, 540, 1070, "HE RODE THE WHOLE CRASH", REDC, back(prog(t, T["never"] - 0.15, 0.3)), 46, 0.03, C["white"])
    bunting(ctx, "2007-2009", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t < T["August"] else "none", lambda e: ("smug" if t < T["August"] else "sad") if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Round"] - 0.1:
        a = back(prog(t, T["Round"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"BUY BACK AFTER 1 MONTH INSTEAD: {money(VAR['21'])} (WINS) · 6 MONTHS: {money(VAR['126'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024 · 10 MILESTONES", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "MILESTONE SELLER", money(MS_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE TOTALS", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["MILESTONES", "AREN'T TOPS."], W / 2, 540, T["Round"] - 0.05, t, STAMP_OR, 820, 80, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Selling"] - 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #47", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "headline": s_headline, "rule": s_rule, "s200": s_s200, "ladder": s_ladder,
            "remember": s_remember, "genius": s_genius, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #47 overrides (after a 20% year, sit out the next?)
LCOL = (0xFF, 0x9E, 0x2C)
HCOL = (0x4F, 0xC3, 0xF7)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #47", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["seventeen"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    # OUT-OF-MARKET bands (sold at a milestone, waiting 3 months)
    for si, bi in zip(MS_SI, MS_BI):
        if s0_ <= si <= up:
            x1 = sx_of(si, s0_, xe, RBOX); x2 = sx_of(min(bi, up), s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, LCOL, 0.20 * a)
            rect(ctx, x1, by + bh - 16, max(3, x2 - x1), 16, LCOL, 0.85 * a)
            ctx.save(); ctx.translate(x1, by - 2); ctx.rotate(math.pi / 4)
            rect(ctx, -9, -9, 18, 18, GOLD, a); ctx.restore()
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("SITS OUT", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")






XE1 = di("2009-06-30"); XE3 = di("2024-12-31")
GRN0, GRN1 = (0x0C, 0x30, 0x1E), (0x02, 0x0A, 0x06)


def prop_cal(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.08
    cal_page(ctx, x + 80, y - 160, 0.45, "NEXT YEAR", "20??", 1, -0.12 + sw)


def year_tile(ctx, cx, cy, y, t, show_dir=True, cash=None, q=False, a=1.0, s=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    up = YR[y] > 0
    col = (0x30, 0x36, 0x40) if (not show_dir or q) else (GRNC if up else REDC)
    card(ctx, -80, -52, 160, 104, col, a, 14, border=C["ink"])
    text(ctx, str(y), 0, -8, 40, C["white"] if not show_dir or q else C["ink"], a, HEAD, True, "center")
    if q:
        text(ctx, "?", 0, 40, 40, GOLD, a, HEAD, True, "center")
    elif show_dir:
        (arrow_up if up else arrow_down)(ctx, 0, 30, 0.18, C["white"], a)
    if cash is not None and cash > 0:
        ctx.save(); ctx.rotate(-0.18); ctx.scale(max(cash, 1e-3), max(cash, 1e-3))
        card(ctx, -70, -22, 140, 44, LCOL, a, 8, shadow=False, border=C["ink"])
        text(ctx, "CASH", 0, 14, 34, C["ink"], a, HEAD, True, "center")
        ctx.restore()
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, GRN0, GRN1)
    god_rays(ctx, W / 2, 470, t, 0.09, GRNC, 14, 1400)
    for k in range(12):
        u = ((t * 0.35) + k / 12) % 1
        arrow_up(ctx, (k * 211) % W + 40, 1700 - u * 1700, 0.22, GRNC, 0.18)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 470); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "+20%", 0, 0, 330, GRNC, 1, HEAD, True, "center", outline=26, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 720); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "SIT OUT NEXT?", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 860, "ONE BIG YEAR IN THE S&P (SPY)", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_cal)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_cal)


def evidence(ctx, cx, cy, t, a=1.0, label="THE VERY LAST YEAR", hidden="20??: ??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["belief"], di("2005-09-30")), (SC["rule"], di("2006-09-29")),
                               (SC["y2010"], di("2009-03-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.5, T["stay"] - 0.1, "CASH OUT", "STAY IN", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Watch"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    else:
        cal_page(ctx, 540, 840, 1.0, "NEXT YEAR", "20??", 1, -0.05 + 0.03 * math.sin(t * 4))
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_belief(ctx, t, s0, s1):
    grid_bg(ctx, (0x20, 0x16, 0x30), (0x07, 0x05, 0x10))
    r = back(prog(t, T["what"] - 0.15, 0.35))
    if r > 0:
        big_title(ctx, "WHAT GOES UP", W / 2, 520, 130, GOLD, r, 980, -0.03, 14)
    if t > T["must"] - 0.15:
        big_title(ctx, "MUST COME DOWN?", W / 2, 690, 120, REDC, back(prog(t, T["must"] - 0.15, 0.35)), 980, 0.02, 14)
    # a ball thrown up, then falling
    if t > T["what"]:
        u = t - T["what"]
        yb = 1080 - 260 * math.sin(min(math.pi, u / (T["down"] + 0.4 - T["what"]) * math.pi))
        ctx.new_path(); ctx.arc(820, yb, 46, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill_preserve()
        ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(8); ctx.stroke()
        text(ctx, "$", 820, yb + 18, 52, C["ink"], 1, HEAD, True, "center")
    if t < T["what"] - 0.15:
        tag(ctx, 540, 600, "EVERYONE SAYS IT", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["ink"])
    bunting(ctx, "THE BELIEF", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x1E, 0x12, 0x30), (0x06, 0x03, 0x0C))
    race_chart(ctx, t, race_idx(t, [(s0, di("2006-09-29")), (s1, di("2009-03-31"))]), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 450, "$10,000 · SPY · FROM 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    for kk, (title, col, x, tt) in enumerate((("YEAR UP 20%+", GRNC, 290, T["twentyp"]), ("NEXT YEAR: CASH", LCOL, 790, T["cash"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1080); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -235, -55, 470, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 52, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["cash"] + 0.25:
        text(ctx, "SELL 1ST OPEN · BUY BACK 1ST OPEN AFTER", 540, 1165, 24, C["white"], 0.8, MONO, True, "center", outline=5, ocol=C["ink"])
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2010(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x2A), (0x02, 0x06, 0x08))
    sun(ctx, 920, 250, 55, t, 0.5)
    p1 = back(prog(t, s0 + 0.05, 0.35))
    cal_page(ctx, 320, 700, 1.0 * p1 + 1e-3, "2009", "UP", 1, -0.07)
    tag(ctx, 320, 900, "BIG YEAR: 20%+", GRNC, p1, 34, -0.03, C["ink"])
    p2 = back(prog(t, T["ten"] - 0.1, 0.35))
    if p2 > 0:
        cal_page(ctx, 760, 700, 1.0 * p2, "2010", "OUT", 1, 0.06)
    if t > T["skips"] - 0.1:
        stamp_box(ctx, ["SKIPPED"], 760, 720, T["skips"] - 0.1, t, STAMP_OR, 380, 60, -0.12)
    if t > T["climbs"] - 0.15:
        pk = ease(prog(t, T["climbs"] - 0.15, 0.6))
        arrow_up(ctx, 760, 980 - 120 * pk, 0.55 * max(pk, 0.01), GRNC)
        tag(ctx, 540, 1090, "THE MARKET CLIMBS ANYWAY", GRNC, back(prog(t, T["climbs"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2009-2010", t, s0, [GOLD, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["climbs"]) else e, prop=prop_flag)


GRID_Y = {y: (150 + ((y - 2005) % 5) * 195, 520 + ((y - 2005) // 5) * 135) for y in range(2005, 2025)}


def s_skips(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0E, 0x16), (0x08, 0x02, 0x05))
    cash_t = {2010: s0, 2014: T["fourteen"], 2018: T["eighteen"], 2020: T["twenty20"], 2022: T["Four"], 2024: T["Four"]}
    for y in range(2005, 2025):
        cx, cy = GRID_Y[y]
        pk = back(prog(t, s0 + 0.05 + (y - 2005) * 0.03, 0.3))
        if pk <= 0:
            continue
        ct = cash_t.get(y)
        cash = back(prog(t, ct - 0.12, 0.3)) if (ct is not None and t > ct - 0.12) else None
        show = y not in cash_t or t > T["Four"] - 0.1
        q = y in (2022, 2024)
        a = 1.0 if (y in cash_t or t < T["Four"] - 0.1) else 0.35
        year_tile(ctx, cx, cy, y, t, show, cash, q, a, 0.95 * pk)
    if t > T["Four"] - 0.1:
        tag(ctx, 540, 1110, "4 OF 6 SKIPPED YEARS STILL WENT UP", GRNC, back(prog(t, T["Four"] - 0.1, 0.3)), 38, -0.02, C["ink"])
    tag(ctx, 540, 445, "SPY CALENDAR YEARS · WITH DIVIDENDS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 32, -0.03, C["ink"])
    bunting(ctx, "SAME MOVE", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


def s_y2022(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2010-06-30")), (T["bear"], di("2022-12-30"))]
    race_chart(ctx, t, race_idx(t, pts), XE3, curtain=di("2022-12-30"), years=(2005, 2010, 2015, 2020))
    tag(ctx, 540, 450, "2022: A BEAR MARKET", REDC, back(prog(t, T["tt22"] - 0.15, 0.3)), 50, -0.03, C["white"])
    if t > T["smart"] - 0.15:
        stamp_box(ctx, ["SKEPTIC: RIGHT!"], 540, 1085, T["smart"] - 0.1, t, STAMP_GR, 640, 70, -0.05)
    bunting(ctx, "2022", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night" if t < T["Finally"] else "crown", lambda e: "smug" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["And"] - 0.12:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "SO BIG YEARS", W / 2, 540, 130, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "REALLY WARN US?", W / 2, 700, 120, GOLD, back(prog(t, T["warn"] - 0.2, 0.35)), 980, 0.02, 14)
    else:
        r = back(prog(t, T["And"] - 0.12, 0.35))
        big_title(ctx, "THAT VERY", W / 2, 520, 130, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "LAST YEAR?", W / 2, 680, 140, GOLD, back(prog(t, T["last2"] - 0.2, 0.35)), 980, 0.02, 14)
        cal_page(ctx, 540, 960, 0.8 * back(prog(t, T["last2"] - 0.1, 0.35)) + 1e-3, "THE LAST ONE", "20??", 1, -0.05 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["last2"]) else e, prop=prop_magnifier)


def s_lastyear(ctx, t, s0, s1):
    bg_fill(ctx, GRN0, GRN1)
    god_rays(ctx, 760, 700, t, 0.07 if t > T["soars"] else 0.0, GRNC, 14, 1200)
    p1 = back(prog(t, s0 + 0.05, 0.35))
    cal_page(ctx, 300, 640, 0.85 * p1 + 1e-3, "2023", "UP", 1, -0.07)
    tag(ctx, 300, 790, "HUGE YEAR: 20%+", GRNC, back(prog(t, T["huge"] - 0.1, 0.3)) if t > T["huge"] - 0.1 else 0, 32, -0.03, C["ink"])
    p2 = back(prog(t, T["tt24"] - 0.2, 0.35))
    if p2 > 0:
        cal_page(ctx, 760, 640, 0.85 * p2, "2024", "OUT", 1, 0.06)
    if t > T["skips2"] - 0.1:
        stamp_box(ctx, ["SKIPPED"], 760, 650, T["skips2"] - 0.1, t, STAMP_OR, 360, 58, -0.12)
    if t > T["soars"] - 0.15:
        k = ease(prog(t, T["soars"] - 0.15, 0.9))
        arrow_up(ctx, 790, 1010 - 90 * k, 0.85 * max(k, 0.01), GRNC)
        if t > T["tf"] - 0.1:
            pp = back(prog(t, T["tf"] - 0.1, 0.35))
            ctx.save(); ctx.translate(360, 1000); ctx.rotate(-0.05); ctx.scale(max(pp, 1e-3), max(pp, 1e-3))
            text(ctx, f"+{YR[2024] * 100:.0f}%", 0, 0, 150, GRNC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
            ctx.restore()
            text(ctx, "SPY 2024 · WITH DIVIDENDS", 360, 1050, 24, C["white"], 0.85, MONO, True, "center", outline=5, ocol=C["ink"])
    if t > T["Without"] - 0.1:
        stamp_box(ctx, ["WITHOUT HIM"], 760, 1120, T["Without"] - 0.05, t, C["red"], 560, 64, -0.05)
    bunting(ctx, "THE LAST YEAR", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "shock" if (e != "talk" and t > T["soars"]) else e)


def footnote(ctx, t):
    if t >= T["Big"] - 0.1:
        a = back(prog(t, T["Big"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"EVERY TRIGGER LOSES: +10% {money(THS['0.1'])} · +25% {money(THS['0.25'])} · +30% {money(THS['0.3'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 TO 2024 · 6 YEARS IN CASH", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "SITS OUT", money(SO_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "STAYS IN", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "SCOREBOARD", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["BIG YEARS AREN'T", "WARNINGS."], W / 2, 540, T["Big"] - 0.05, t, STAMP_OR, 860, 76, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["warnings"] + 0.1, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #48", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "belief": s_belief, "rule": s_rule, "y2010": s_y2010, "skips": s_skips,
            "y2022": s_y2022, "remember": s_remember, "lastyear": s_lastyear, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #48 overrides (Ichimoku cloud)
LCOL = (0xFF, 0x9E, 0x2C)
CLOUDC = (0xC0, 0x7C, 0xFF)
HCOL = (0x4F, 0xC3, 0xF7)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #48", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["seventeen"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    # OUT-OF-MARKET bands (sold at a milestone, waiting 3 months)
    for si, bi in zip(MS_SI, MS_BI):
        if s0_ <= si <= up:
            x1 = sx_of(si, s0_, xe, RBOX); x2 = sx_of(min(bi, up), s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, LCOL, 0.20 * a)
            rect(ctx, x1, by + bh - 16, max(3, x2 - x1), 16, LCOL, 0.85 * a)
            ctx.save(); ctx.translate(x1, by - 2); ctx.rotate(math.pi / 4)
            rect(ctx, -9, -9, 18, 18, GOLD, a); ctx.restore()
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("THE CLOUD", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")






XE1 = di("2009-06-30"); XE3 = di("2024-12-31")
VIO0, VIO1 = (0x22, 0x10, 0x3A), (0x06, 0x03, 0x0E)
CLG, CLR = (0x22, 0xC5, 0x7B), (0xE0, 0x4A, 0x6A)


def cloud_puff(ctx, cx, cy, s, col=(0xEE, 0xE8, 0xFF), a=1.0, t=0.0):
    """a fluffy cartoon cloud (original drawing)"""
    ctx.save(); ctx.translate(cx, cy + math.sin(t * 2 + cx) * 6); ctx.scale(s, s)
    for ox, oy, r in ((-70, 10, 55), (-20, -25, 70), (45, -5, 60), (85, 20, 45), (0, 25, 60)):
        ctx.new_path(); ctx.arc(ox, oy, r + 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    for ox, oy, r in ((-70, 10, 55), (-20, -25, 70), (45, -5, 60), (85, 20, 45), (0, 25, 60)):
        ctx.new_path(); ctx.arc(ox, oy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
    ctx.new_path(); ctx.arc(-35, -45, 22, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()
    ctx.restore()


def prop_cloud(ctx, x, y, px, t):
    cloud_puff(ctx, x + 90, y - 170, 0.55, CLOUDC, 1, t)


def cloud_chart(ctx, box, i0, i1, k, t, marks=True, a=1.0, labels=(), tmark=None):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    seg = np.r_[CL[i0:i1 + 1], TOPC[i0:i1 + 1], BOTC[i0:i1 + 1]]
    lo, hi = float(np.nanmin(seg)) * 0.98, float(np.nanmax(seg)) * 1.02
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    for j in range(i0, up):
        x1 = sx_of(j, i0, i1, box); x2 = sx_of(j + 1, i0, i1, box)
        yt = by + bh - (TOPC[j] - lo) / (hi - lo) * bh; yb_ = by + bh - (BOTC[j] - lo) / (hi - lo) * bh
        col = CLG if CL[j] > TOPC[j] else (CLR if CL[j] < BOTC[j] else (0x90, 0x90, 0xA0))
        rect(ctx, x1, yt, max(1.5, x2 - x1 + 0.6), max(2, yb_ - yt), col, 0.33 * a)
    xs, ys = series_xy(TOPC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, CLOUDC, 3, 0.7 * a, glow=False)
    xs, ys = series_xy(BOTC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, CLOUDC, 3, 0.7 * a, glow=False)
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    if marks:
        for bi, si in zip(TB_I, TS_I):
            for mi, lab, col, dy in ((bi, "BUY", GRNC, 60), (si, "SELL", REDC, -60)):
                if i0 <= mi <= up and mi < N - 1 and (tmark is None or t >= tmark):
                    sx = sx_of(mi, i0, i1, box); sy = by + bh - (OP[mi] - lo) / (hi - lo) * bh
                    ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
                    card(ctx, sx - 40, sy + dy - 18, 80, 36, col, 1, 8, border=C["ink"])
                    text(ctx, lab, sx, sy + dy + 9, 22, C["ink"], 1, HEAD, True, "center")
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return lo, hi


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, VIO0, VIO1)
    god_rays(ctx, W / 2, 470, t, 0.08, CLOUDC, 14, 1400)
    for k in range(3):
        ctx.new_path()
        for j in range(60):
            x_ = j * 19; y_ = 1120 + k * 40 + math.sin(j * 0.22 + t * 1.6) * 50
            (ctx.move_to if j == 0 else ctx.line_to)(x_, y_)
        ctx.set_source_rgba(*rgba(CLG if k != 1 else CLOUDC, 0.30)); ctx.set_line_width(26 if k == 1 else 6); ctx.stroke()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 300); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "ICHIMOKU", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 560); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "54 TRADES", 0, 0, 220, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "WORTH IT?", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    cloud_puff(ctx, 170, 1010, 0.8 * max(p, 1e-3), (0xEE, 0xE8, 0xFF), 1, t)
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 880, "THE ICHIMOKU CLOUD · SPY · 20 YEARS", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "lab", lambda e: "shock" if e != "talk" else e, prop=prop_cloud)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "lab", lambda e: "shock", prop=prop_cloud)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE DAY IN OCTOBER", hidden="OCT ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2006-03-31")), (SC["crash"], di("2007-09-28")),
                               (T["bottom"], I_BOT09)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x26, 0x30), (0x03, 0x08, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Circle"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["A"] - 0.5, T["just"] - 0.1, "THE CLOUD", "HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Circle"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, a=rc, years=(2005, 2007, 2009)); ctx.restore()
    else:
        cloud_puff(ctx, 540, 820, 1.3, CLOUDC, 1, t)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Circle"] else None)


QR0, QR1 = di("2007-06-01"), di("2008-09-30")


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x1E, 0x12, 0x36), (0x0B, 0x07, 0x16))
    tag(ctx, 540, 440, "THE CLOUD (9, 26, 52) · SPY 2007-2008", CLOUDC, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, 1.8))
    cloud_chart(ctx, (130, 540, 820, 330), QR0, QR1, k, t, marks=t > T["buy"] - 0.2, labels=(("2007", "2007-07-02"), ("2008", "2008-06-02")))
    for kk, (title, col, x, tt) in enumerate((("ABOVE THE CLOUD: BUY", GRNC, 280, T["buy"]), ("BELOW THE CLOUD: SELL", REDC, 800, T["sell"]))):
        pk = back(prog(t, tt - 0.12, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1060); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -215, -55, 430, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 390), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    pts = [(s0 + 0.1, di("2007-09-28")), (T["bottom"], I_BOT09)]
    race_chart(ctx, t, race_idx(t, pts), XE1, years=(2005, 2007, 2009))
    tag(ctx, 540, 440, "2008: MOSTLY IN CASH", C["cream"], back(prog(t, T["sits"] - 0.15, 0.3)) if t > T["sits"] - 0.15 else 0, 46, -0.03, C["ink"])
    if t > T["sixtytwo"] - 0.12:
        pk = back(prog(t, T["sixtytwo"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(-0.05); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -300, -62, 600, 124, LCOL, 1, 22, border=C["ink"])
        text(ctx, f"+{(SV[I_BOT09] / HV[I_BOT09] - 1) * 100:.0f}% AHEAD", 0, 26, 76, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
        text(ctx, "MARCH 9, 2009", 540, 1170, 26, C["white"], 0.85, MONO, True, "center", outline=5, ocol=C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t > T["ahead"] - 0.3 else "fire", lambda e: "smug" if e != "talk" else e)


QC0, QC1 = di("2010-04-01"), di("2012-12-31")


def s_chop(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x2A), (0x02, 0x06, 0x08))
    tag(ctx, 540, 440, "2010-2012: CHOPPY", GOLD, back(prog(t, T["choppy"] - 0.15, 0.3)) if t > T["choppy"] - 0.15 else 0, 46, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["up2"] + 0.5 - s0))
    cloud_chart(ctx, (130, 540, 820, 330), QC0, QC1, k, t, marks=True, labels=(("2010", "2010-07-01"), ("2011", "2011-07-01"), ("2012", "2012-07-02")))
    for kk, (lab, tt, x) in enumerate((("UP", T["Up"], 220), ("DOWN", T["down"], 540), ("UP AGAIN", T["up2"], 860))):
        pk = back(prog(t, tt - 0.1, 0.3))
        if pk > 0:
            tag(ctx, x, 1060 + (kk % 2) * 50, lab, GRNC if kk != 1 else REDC, pk, 46, (-1) ** kk * 0.05, C["ink"])
    bunting(ctx, "THE CHOP", t, s0, [GOLD, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_flag)


def s_grid(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0E, 0x16), (0x08, 0x02, 0x05))
    tag(ctx, 540, 440, "EVERY CLOUD TRADE", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    n = len(CWIN)
    for j, w in enumerate(CWIN):
        tt = s0 + 0.15 + j * 0.035
        pk = back(prog(t, tt, 0.25))
        if pk <= 0:
            continue
        cx = 150 + (j % 9) * 98; cy = 540 + (j // 9) * 92
        col = (0x30, 0x36, 0x40) if t < T["lose"] - 0.1 else (GRNC if w else REDC)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -38, -38, 76, 76, col, 1, 12, border=C["ink"]); ctx.restore()
    if t > T["lose"] - 0.1:
        tag(ctx, 540, 1110, f"{n - sum(CWIN)} OF {n} TRADES LOST", REDC, back(prog(t, T["lose"] - 0.1, 0.3)), 46, 0.02, C["white"])
    bunting(ctx, "TRADE AFTER TRADE", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x20, 0x08), (0x06, 0x05, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["Oct3"] - 0.12:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "THAT OCTOBER", W / 2, 520, 130, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "DAY?", W / 2, 690, 150, GOLD, back(prog(t, T["Oct2"] - 0.1, 0.35)), 980, 0.02, 14)
        cal_page(ctx, 540, 960, 0.8 * back(prog(t, T["Oct2"], 0.35)) + 1e-3, "OCT 20??", "??", 1, -0.05 + 0.03 * math.sin(t * 4))
    else:
        up = race_idx(t, [(T["Oct3"], di("2013-12-31")), (T["front"], I_LEAD)])
        race_chart(ctx, t, up, XE3, curtain=I_LEAD, years=(2005, 2010, 2015, 2020))
        tag(ctx, 540, 450, "OCT 16, 2014", GOLD, back(prog(t, T["Oct3"] - 0.1, 0.3)), 50, -0.03, C["ink"])
        if t > T["last"] - 0.15:
            tag(ctx, 540, 1080, "THE CLOUD'S LAST DAY IN FRONT", LCOL, back(prog(t, T["last"] - 0.15, 0.3)), 42, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["front"]) else e, prop=prop_magnifier)


def s_never(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    up = race_idx(t, [(s0 + 0.1, I_LEAD), (T["Covid"] + 0.3, di("2020-12-31"))])
    race_chart(ctx, t, up, XE3, curtain=di("2020-12-31"), years=(2005, 2010, 2015, 2020))
    if t > T["never"] - 0.15:
        tag(ctx, 540, 450, "NEVER IN FRONT AGAIN", REDC, back(prog(t, T["never"] - 0.15, 0.3)), 48, -0.03, C["white"])
    if t > T["dodging"] - 0.15:
        tag(ctx, 540, 1080, "SOLD FEB 26, 2020 · BACK APR 27, CHEAPER", C["cream"], back(prog(t, T["dodging"] - 0.15, 0.3)), 32, 0.02, C["ink"])
    bunting(ctx, "2014-2020", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"WORST DROP: CLOUD {_R['dd'] * 100:.0f}% VS HOLD {_R['bhdd'] * 100:.0f}% · {sum(CWIN)} OF {len(CWIN)} TRADES WON"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · APR 2005 TO 2024 · 54 TRADES", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE CLOUD", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "FINAL TALLY", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x04, 0x02, 0x0A), 0.8)
    stamp_box(ctx, ["IT DODGED CRASHES,", "NOT THE CHOP."], W / 2, 540, T["Verd"] - 0.05, t, STAMP_OR, 860, 74, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["It2"] - 0.2, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #49", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "crash": s_crash, "chop": s_chop, "grid": s_grid,
            "remember": s_remember, "never": s_never, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #51 overrides (Parabolic SAR)
LCOL = (0xFF, 0x7A, 0x2E)      # THE DOTS (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
DOTG, DOTR = (0x22, 0xE5, 0x8B), (0xFF, 0x4D, 0x6A)
XE1 = di("2009-12-31"); XE3 = di("2024-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #51", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    for bi in P_B:                       # a tick for every buy
        if s0_ <= bi <= up:
            rect(ctx, sx_of(bi, s0_, xe, RBOX) - 1, by + bh - 14, 3, 14, LCOL, 0.8 * a)
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("THE DOTS", LCOL))):
        rect(ctx, bx + bw - 300, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 265, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


def sar_chart(ctx, box, i0, i1, k, t, marks=False, a=1.0, labels=(), tmark=None, small=False):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    seg = np.r_[CL[i0:i1 + 1], SARV[i0:i1 + 1]]
    lo, hi = float(np.nanmin(seg)) * 0.985, float(np.nanmax(seg)) * 1.015
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    r_ = 5 if (i1 - i0) > 200 else 7
    for j in range(i0, up + 1):
        x_ = sx_of(j, i0, i1, box); y_ = by + bh - (SARV[j] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(x_, y_, r_, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(DOTG if UPV[j] else DOTR, a)); ctx.fill()
    if marks:
        for bi, si in zip(P_B, P_S + [N - 1]):
            for mi, lab, col, dy in ((bi, "BUY", GRNC, 56), (si, "SELL", REDC, -56)):
                if i0 <= mi <= up and mi < N - 1 and (tmark is None or t >= tmark):
                    sx = sx_of(mi, i0, i1, box); sy = by + bh - (OP[mi] - lo) / (hi - lo) * bh
                    ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
                    if not small:
                        card(ctx, sx - 40, sy + dy - 18, 80, 36, col, 1, 8, border=C["ink"])
                        text(ctx, lab, sx, sy + dy + 9, 22, C["ink"], 1, HEAD, True, "center")
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return lo, hi


def dot_ball(ctx, cx, cy, s, col, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy + math.sin(t * 3 + cx) * 6); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 58, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 48, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
    ctx.new_path(); ctx.arc(-16, -18, 13, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()
    ctx.restore()


def prop_dot(ctx, x, y, px, t):
    dot_ball(ctx, x + 110, y - 150, 0.7, DOTR if int(t * 1.5) % 2 else DOTG, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x10, 0x14, 0x30), (0x02, 0x03, 0x0A))
    god_rays(ctx, W / 2, 520, t, 0.08, LCOL, 14, 1400)
    for j in range(24):                    # decorative parabolic dot arcs (not a chart)
        u = j / 23
        x_ = 60 + u * 960; y_ = 1180 - 240 * (1 - (2 * u - 1) ** 2) + math.sin(t * 3 + j) * 4
        ctx.new_path(); ctx.arc(x_, y_ - 40 * ((int(t * 2) + j) % 2), 9, 0, 2 * math.pi)
        ctx.set_source_rgba(*rgba(DOTG if j < 12 else DOTR, 0.55)); ctx.fill()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 400); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "250", 0, 0, 330, LCOL, 1, HEAD, True, "center", outline=26, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 600); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "TRADES.", 0, 0, 190, C["white"], 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 770); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "ONE INDICATOR.", 0, 0, 120, GOLD, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 900, "PARABOLIC SAR · SPY · 2005-2024", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_dot)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_dot)


def evidence(ctx, cx, cy, t, a=1.0, label="THE SMOOTHEST YEAR", hidden="20??: +??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2006-06-30")), (SC["y2008"], di("2007-10-09"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 40 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.2, T["just"] - 0.1, "THE DOTS", "HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Watch"] - 0.2, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2009-03-31"), a=rc); ctx.restore()
    else:
        dot_ball(ctx, 400, 820, 1.4, DOTG, t); dot_ball(ctx, 680, 820, 1.4, DOTR, t)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


QR0, QR1 = di("2019-01-02"), di("2019-06-28")


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "PARABOLIC SAR · SPY 2019 (EXAMPLE)", LCOL, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["out"] + 0.3 - s0))
    sar_chart(ctx, (130, 560, 820, 360), QR0, QR1, k, t, marks=t > T["inn"] - 0.2, small=True, labels=(("JAN", "2019-01-15"), ("MAR", "2019-03-01"), ("MAY", "2019-05-01")))
    for kk, (title, col, x, tt) in enumerate((("DOTS UNDER: IN", GRNC, 280, T["inn"]), ("DOTS ABOVE: OUT", REDC, 800, T["out"]))):
        pk = back(prog(t, tt - 0.2, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1100); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -230, -55, 460, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 52, 410), C["ink"] if kk == 0 else C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-10-09")), (T["hard"] + 0.2, di("2008-12-31"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-01-02"))
    for kk, tt in enumerate((T["f1"], T["f2"], T["f3"])):
        pk = back(prog(t, tt - 0.1, 0.3))
        if pk > 0:
            tag(ctx, 250 + kk * 290, 470 + (kk % 2) * 20, "FLIP!", DOTR if kk % 2 == 0 else DOTG, pk, 50, (-1) ** kk * 0.06, C["ink"])
    if t > T["hard"] - 0.15:
        tag(ctx, 540, 1090, f"2008: DOTS {_R['r08'] * 100:.0f}% · HOLD {_R['r08_bh'] * 100:.0f}%", C["cream"], back(prog(t, T["hard"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


QW0, QW1 = di("2015-03-02"), di("2015-08-31")


def s_cost(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    tag(ctx, 540, 470, "EVERY FLIP HAS A COST · 2015", GOLD, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["bounce"] + 0.3 - s0))
    sar_chart(ctx, (130, 560, 820, 360), QW0, QW1, k, t, marks=True, small=True, labels=(("MAR", "2015-03-16"), ("MAY", "2015-05-01"), ("JUL", "2015-07-01")))
    for kk, (lab, tt, col) in enumerate((("SELLS AFTER A DROP", T["drop"], REDC), ("BUYS AFTER A BOUNCE", T["bounce"], GRNC))):
        pk = back(prog(t, tt - 0.15, 0.3))
        if pk > 0:
            tag(ctx, 540, 1060 + kk * 70, lab, col, pk, 42, (-1) ** kk * 0.03, C["ink"] if kk else C["white"])
    bunting(ctx, "THE COST", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "sad" if e != "talk" else e)


def s_grid(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0E, 0x16), (0x08, 0x02, 0x05))
    tag(ctx, 540, 470, "EVERY BUY-BACK, 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    for j, h_ in enumerate(P_HI):
        tt = s0 + 0.1 + j * 0.008
        if t < tt:
            continue
        cx = 140 + (j % 25) * 33; cy = 570 + (j // 25) * 42
        col = (0x30, 0x36, 0x40) if t < T["higher"] - 0.1 else (GOLD if h_ else (0x50, 0x5A, 0x66))
        ctx.new_path(); ctx.arc(cx, cy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
    if t > T["higher"] - 0.1:
        tag(ctx, 540, 1060, f"{sum(P_HI)} OF {len(P_HI)}: BOUGHT BACK HIGHER", GOLD, back(prog(t, T["higher"] - 0.1, 0.3)), 42, 0.02, C["ink"])
    bunting(ctx, "3 OUT OF 4", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


Q21A, Q21B = di("2021-01-04"), di("2021-12-31")


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x1A), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["Tw21"] - 0.12:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "THAT SMOOTH", W / 2, 520, 130, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "YEAR...", W / 2, 690, 160, GOLD, back(prog(t, T["smooth"] - 0.1, 0.35)), 980, 0.02, 14)
        cal_page(ctx, 540, 960, 0.8 * back(prog(t, T["smooth"], 0.35)) + 1e-3, "20??", "?", 1, -0.05 + 0.03 * math.sin(t * 4))
    else:
        k = ease(prog(t, T["Tw21"], T["straight"] + 0.4 - T["Tw21"]))
        sar_chart(ctx, (130, 560, 820, 360), Q21A, Q21B, k, t, marks=False, labels=(("JAN", "2021-01-15"), ("MAY", "2021-05-03"), ("SEP", "2021-09-01")))
        tag(ctx, 540, 470, "2021", GOLD, back(prog(t, T["Tw21"] - 0.1, 0.3)), 56, -0.03, C["ink"])
        if t > T["twentynine"] - 0.12:
            pk = back(prog(t, T["twentynine"] - 0.12, 0.35))
            ctx.save(); ctx.translate(540, 1090); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -330, -62, 660, 124, HCOL, 1, 22, border=C["ink"])
            text(ctx, f"MARKET +{_R['r21_bh'] * 100:.0f}%", 0, 26, 76, C["ink"], 1, HEAD, True, "center")
            ctx.restore()
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["twentynine"]) else e, prop=prop_magnifier)


def s_flips(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    sar_chart(ctx, (130, 560, 820, 360), Q21A, Q21B, 1.0, t, marks=True, small=True, labels=(("JAN", "2021-01-15"), ("MAY", "2021-05-03"), ("SEP", "2021-09-01")))
    n = int(clamp((t - T["The94"]) / max(0.3, T["sixteen"] + 0.3 - T["The94"])) * _R["n21"])
    tag(ctx, 540, 470, f"FLIPS: {n}", DOTR, back(prog(t, s0 + 0.05, 0.3)), 56, -0.03, C["white"])
    if t > T["two"] - 0.12:
        pk = back(prog(t, T["two"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1090); ctx.rotate(0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -330, -62, 660, 124, LCOL, 1, 22, border=C["ink"])
        text(ctx, f"THE DOTS +{_R['r21'] * 100:.0f}%", 0, 26, 76, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2021", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"AT 0.10% FEES: {money(_R['fee_0.001'])} · SLOWER DOTS (0.01/0.1): {money(_R['scan']['0.01/0.1'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 36, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · FEB 2005 TO 2024 · 250 TRADES", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE DOTS", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE BILL", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.8)
    stamp_box(ctx, ["250 TRADES.", "BARELY BEAT CASH."], W / 2, 540, T["Verd"] - 0.05, t, STAMP_OR, 860, 78, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["flipping"] - 0.2, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #52", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "cost": s_cost, "grid": s_grid,
            "remember": s_remember, "flips": s_flips, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #52 overrides (down 2% in a day: panic sell, or hold?)
LCOL = (0xFF, 0x7A, 0x2E)      # PANIC SELLER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
XE1 = di("2009-12-31"); XE2 = di("2016-12-30"); XE3 = di("2024-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #52", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(4000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for j in range(22):
        rect(ctx, bx + j * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    for si in E_I:                        # a red tick for every panic sale
        if s0_ <= si <= up:
            rect(ctx, sx_of(si, s0_, xe, RBOX) - 1, by + bh - 14, 3, 14, REDC, 0.7 * a)
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("PANIC SELLER", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


def cz_chart(ctx, box, i0, i1, k, t, a=1.0, labels=(), marks=(), hl=None):
    """daily candles (dividend-adjusted) with SELL/BUY markers at the real fills"""
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    lo = float(LO[i0:i1 + 1].min()) * 0.985; hi = float(HI[i0:i1 + 1].max()) * 1.015
    yy = lambda v: by + bh - (v - lo) / (hi - lo) * bh
    n = i1 - i0 + 1; cw = bw / n
    upto = i0 + int((n - 1) * clamp(k))
    for j in range(i0, upto + 1):
        cx = bx + (j - i0 + 0.5) * cw
        col = GRNC if CL[j] >= OP[j] else REDC
        if hl is not None and j == hl:
            ctx.new_path(); ctx.arc(cx, yy((HI[j] + LO[j]) / 2), cw * 1.1, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, 0.25 + 0.1 * math.sin(t * 8))); ctx.fill()
        rect(ctx, cx - 2, yy(HI[j]), 4, max(2, yy(LO[j]) - yy(HI[j])), C["white"], 0.8 * a)
        t0_, b0_ = yy(max(OP[j], CL[j])), yy(min(OP[j], CL[j]))
        rect(ctx, cx - cw * 0.32, t0_, cw * 0.64, max(3, b0_ - t0_), col, a)
    for (mi, px, lab, col, dy, tt) in marks:
        if t < tt or mi > upto:
            continue
        p = back(prog(t, tt, 0.3))
        cx = bx + (mi - i0 + 0.5) * cw; cy = yy(px)
        ctx.new_path(); ctx.arc(cx, cy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
        ctx.new_path(); ctx.arc(cx, cy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
        tag(ctx, cx, cy + dy, lab, col, p, 30, 0.0, C["ink"] if col != REDC else C["white"])
    for lab, d in labels:
        text(ctx, lab, bx + (di(d) - i0 + 0.5) * cw, by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return lo, hi


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x03, 0x02, 0x06))
    god_rays(ctx, W / 2, 560, t, 0.08, GRNC, 14, 1400)
    for j in range(9):                     # decorative candles falling then recovering (not a chart)
        x_ = 90 + j * 112; hgt = 70 + 40 * math.sin(j * 1.7)
        y_ = 1150 - 90 * math.sin(j / 8 * math.pi) + math.sin(t * 3 + j) * 5
        candle(ctx, x_, y_, 40, hgt, REDC if j < 5 else GRNC, 0.45, 60)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    wob = 1 + 0.03 * math.sin(t * 6)
    s_ = max(p * sc * wob, 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "DOWN 2%,", 0, 0, 210, REDC, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 520); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "CLOSED GREEN:", 0, 0, 150, GRNC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "31 TIMES", 0, 0, 260, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 900, "SPY · 2005-2024 · DAILY", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_candle)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_candle)


def evidence(ctx, cx, cy, t, a=1.0, label="THE NEXT MORNING", hidden="??? ??, 20?? · +??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2005-09-30")), (SC["race"], di("2006-03-31")), (SC["y2008"], di("2007-10-09"))])


def news_card(ctx, cx, cy, p, t):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.02); ctx.scale(max(p, 1e-3), max(p, 1e-3))
    card(ctx, -360, -80, 720, 160, (0xF4, 0xEE, 0xE0), 1, 16, border=C["ink"])
    rect(ctx, -360, -80, 720, 40, REDC)
    text(ctx, "WED NOV 25 · THE DOW", 0, -50, 28, C["white"], 1, TAGF, False, "center")
    text(ctx, "-1,105", -170, 40, 76, REDC, 1, HEAD, True, "center")
    arrow_up(ctx, 10, 52, 0.55, GRNC)
    text(ctx, "+164", 190, 40, 76, (0x0B, 0x8A, 0x4C), 1, HEAD, True, "center")
    ctx.restore()


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Wed"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.2, T["Or"] - 0.1 if "Or" in T else T["hold"] - 0.3, "PANIC SELL", "HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Wed"] - 0.1, 0.35)); q2 = back(prog(t, T["But"] - 0.1, 0.35))
    if q > 0 and q2 <= 0:
        news_card(ctx, 540, 500, q * 0.72, t)
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2009-03-31"), a=rc); ctx.restore()
    else:
        gcandle(ctx, 400, 820, 1.2, REDC, 1, -0.05); gcandle(ctx, 680, 820, 1.2, GRNC, 1, 0.05)
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["But"] else None)


QR0, QR1 = di("2011-08-01"), di("2011-08-31")


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "THE RULE · REAL EXAMPLE: AUG 2011", LCOL, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["buys"] + 0.4 - s0))
    mk = []
    for si, px, bi, bpx in zip(E_I, E_PX, E_BI, E_BPX):
        if QR0 <= si <= QR1:
            mk.append((si, px, "SELL", REDC, -50, T["drops"]))
            if bi <= QR1:
                mk.append((bi, bpx, "BUY", GRNC, 50, T["buys"]))
    cz_chart(ctx, (130, 560, 820, 360), QR0, QR1, k, t, labels=(("AUG 1", "2011-08-01"), ("AUG 15", "2011-08-15"), ("AUG 29", "2011-08-29")), marks=mk[:2])
    for kk, (title, col, x, tt) in enumerate((("DOWN 2% TODAY: SELL", REDC, 280, T["drops"]), ("NEXT OPEN: BUY BACK", GRNC, 800, T["buys"]))):
        pk = back(prog(t, tt - 0.2, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1100); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -240, -55, 480, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 48, 430), C["white"] if kk == 0 else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_race(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1E, 0x2E), (0x02, 0x05, 0x0A))
    up = race_idx(t, [(s0, di("2006-03-31")), (s1, di("2007-10-09"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-03-31"))
    p = back(prog(t, T["Ten"] - 0.1, 0.3))
    tag(ctx, 540, 470, "$10,000 EACH · 20 YEARS · 0.05% FEES", GOLD, p, 36, -0.03, C["ink"])
    bunting(ctx, "THE RACE", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-10-09")), (T["ahead"] + 0.2, I_LEAD)])
    race_chart(ctx, t, up, XE1, curtain=di("2009-01-02"))
    if t > T["brilliant"] - 0.15:
        tag(ctx, 540, 470, "2008: PANIC LOOKS SMART", LCOL, back(prog(t, T["brilliant"] - 0.15, 0.3)), 44, -0.03, C["ink"])
    if t > T["below"] - 0.15:
        s_ = f"{_R['closed_below_th']} OF {_R['sells']} DAYS: CLOSED UNDER -2%"
        tag(ctx, 540, 1090, s_, C["cream"], back(prog(t, T["below"] - 0.15, 0.3)), 36, 0.02, C["ink"])
    if t > T["ahead"] - 0.15:
        pk = back(prog(t, T["ahead"] - 0.15, 0.35))
        tag(ctx, 800, 560, "HE'S AHEAD!", GOLD, pk, 46, 0.08, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t > T["ahead"] else "fire", lambda e: "smug" if e != "talk" else e)


def s_bleed(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0E, 0x16), (0x08, 0x02, 0x05))
    up = race_idx(t, [(s0 + 0.05, I_LEAD), (s1, XE2)])
    race_chart(ctx, t, up, XE2, curtain=XE2 - 5, years=(2005, 2009, 2013))
    if t > T["bleeding"] - 0.15:
        tag(ctx, 540, 470, "THE SLOW BLEED", REDC, back(prog(t, T["bleeding"] - 0.15, 0.3)), 50, -0.03, C["white"])
    for kk, (lab, tt) in enumerate((("EVERY ESCAPE:", T["Every"]), ("SELL FEE + BUY FEE", T["fees"]))):
        pk = back(prog(t, tt - 0.15, 0.3))
        if pk > 0:
            tag(ctx, 540, 1060 + kk * 66, lab, GOLD if kk else C["cream"], pk, 40, (-1) ** kk * 0.03, C["ink"])
    bunting(ctx, "THEN...", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e, prop=prop_coin)


def s_grid(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    tag(ctx, 540, 470, f"ALL {_R['sells']} BUY-BACKS, 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    for j, h_ in enumerate(E_HI):
        tt = s0 + 0.05 + j * 0.003
        if t < tt:
            continue
        cx = 120 + (j % 30) * 29.3; cy = 560 + (j // 30) * 36
        col = (0x30, 0x36, 0x40) if t < T["higher"] - 0.1 else (GOLD if h_ else (0x50, 0x5A, 0x66))
        ctx.new_path(); ctx.arc(cx, cy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
    if t > T["higher"] - 0.1:
        tag(ctx, 540, 1060, f"{int(E_HI.sum())} OF {_R['sells']}: BOUGHT BACK HIGHER", GOLD, back(prog(t, T["higher"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "HALF THE TIME", t, s0, [GOLD, C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


QS0, QS1 = di("2008-09-08"), di("2008-09-26")


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x1A), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["September"] - 0.12:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "THAT NEXT", W / 2, 520, 140, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "MORNING...", W / 2, 690, 160, GOLD, back(prog(t, T["next3"] - 0.1, 0.35)), 980, 0.02, 14)
        sunrise_k = back(prog(t, T["next3"], 0.4))
        if sunrise_k > 0:
            ctx.new_path(); ctx.arc(540, 1010, 120 * sunrise_k, math.pi, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, 0.9)); ctx.fill()
            rect(ctx, 300, 1010, 480, 8, C["cream"], 0.8)
    else:
        k = ease(prog(t, T["September"], T["minus"] + 0.4 - T["September"]))
        mk = [(I_S918, E_PX[list(E_I).index(I_S918)], "SOLD -2%", REDC, -60, T["minus"])]
        cz_chart(ctx, (130, 560, 820, 360), QS0, QS1, k * (I_S918 - QS0) / (QS1 - QS0), t, labels=(("SEP 8", "2008-09-08"), ("SEP 18", "2008-09-18"), ("SEP 26", "2008-09-26")), marks=mk, hl=I_S918)
        tag(ctx, 540, 470, "SEPTEMBER 18, 2008", GOLD, back(prog(t, T["September"] - 0.1, 0.3)), 50, -0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["minus"]) else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    si = list(E_I).index(I_S918)
    mk = [(I_S918, E_PX[si], "SOLD -2%", REDC, -60, s0 - 1), (I_B919, E_BPX[si], "BUY BACK", GOLD, -60, T["higher2"] - 0.2)]
    kk = (I_S918 - QS0) / (QS1 - QS0)
    k = kk + (1 - kk) * ease(prog(t, T["Next"] - 0.1, 1.2)) if t > T["Next"] - 0.1 else kk
    cz_chart(ctx, (130, 560, 820, 360), QS0, QS1, k, t, labels=(("SEP 8", "2008-09-08"), ("SEP 18", "2008-09-18"), ("SEP 26", "2008-09-26")), marks=mk, hl=I_B919 if t > T["Next"] else I_S918)
    tag(ctx, 540, 470, "SEPTEMBER 18, 2008", GOLD, 1, 50, -0.03, C["ink"])
    if t > T["green2"] - 0.15:
        tag(ctx, 540, 985, "SEP 18 CLOSED GREEN", GRNC, back(prog(t, T["green2"] - 0.15, 0.3)), 40, -0.04, C["ink"])
    if t > T["higher2"] - 0.12:
        pk = back(prog(t, T["higher2"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1118); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -340, -62, 680, 124, GOLD, 1, 22, border=C["ink"])
        text(ctx, f"NEXT OPEN +{RAW_JUMP * 100:.1f}%", 0, 26, 72, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "NEXT MORNING", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "party" if t > T["higher2"] else "none", lambda e: "shock" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"AT -3%: {money(_R['th0.03'])} · AT -4%: {money(_R['th0.04'])} · ZERO FEES: {money(53449)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['sells']} PANIC SALES", W / 2, 400, 34, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "PANIC SELLER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE BILL", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.8)
    stamp_box(ctx, ["PANIC FELT SAFE.", "IT SENT BILLS."], W / 2, 540, T["Verd"] - 0.05, t, STAMP_OR, 860, 78, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["safe"] - 0.2, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #53", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "race": s_race, "y2008": s_y2008, "bleed": s_bleed, "grid": s_grid,
            "remember": s_remember, "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #53 overrides (bear market: buy at -20% or wait for the new bull?)
LCOL = (0xFF, 0x7A, 0x2E)      # TWIN A, buys the bear (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # TWIN B, waits (blue)
BEARC = (0x8B, 0x5A, 0x3C)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #53", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 610, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 625, 38, 330, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 790, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 625, 38, 330, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 790, 78, fit(ctx, money(BH_V), 36, 300, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def bear_head(ctx, cx, cy, s, a=1.0, t=0.0):
    """generic cartoon bear head (original drawing)"""
    ctx.save(); ctx.translate(cx, cy + math.sin(t * 3) * 4); ctx.scale(s, s)
    for ex in (-62, 62):
        ctx.new_path(); ctx.arc(ex, -62, 34, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
        ctx.new_path(); ctx.arc(ex, -62, 26, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(BEARC, a)); ctx.fill()
        ctx.new_path(); ctx.arc(ex, -62, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0xD8, 0xA8, 0x80), a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 92, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 84, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(BEARC, a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 28, 38, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0xD8, 0xA8, 0x80), a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 14, 12, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    for ex in (-30, 30):
        rect(ctx, ex - 14, -26, 28, 8, C["ink"], a)
        ctx.new_path(); ctx.arc(ex, -12, 8, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.restore()


def prop_bear(ctx, x, y, px, t):
    bear_head(ctx, x + 120, y - 160, 0.55, 1.0, t)


def zline(ctx, box, i0, i1, k, t, marks=(), hl=(), labels=(), a=1.0, lo_hi=None):
    """real SPY close (raw price) for a window, with dashed levels and BUY dots at the real fills"""
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    seg = RAWC[i0:i1 + 1]
    lo, hi = lo_hi if lo_hi else (float(seg.min()) * 0.95, float(REC[i1]) * 1.04)
    yy = lambda v: by + bh - (v - lo) / (hi - lo) * bh
    for (lv, lab, col) in hl:
        y_ = yy(lv)
        for j in range(26):
            rect(ctx, bx + j * 32, y_ - 2, 18, 4, col, 0.8 * a)
        text(ctx, lab, bx + bw - 6, y_ - 10, 22, col, a, MONO, True, "right")
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    for (mi, lab, col, dy, tt) in marks:
        if t < tt or mi > up:
            continue
        p = back(prog(t, tt, 0.3))
        cx = sx_of(mi, i0, i1, box); cy = yy(RAWO[mi])
        ctx.new_path(); ctx.arc(cx, cy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
        ctx.new_path(); ctx.arc(cx, cy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
        tag(ctx, cx, cy + dy, lab, col, p, 30, 0.0, C["ink"])
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return lo, hi


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x10, 0x08), (0x04, 0x02, 0x02))
    god_rays(ctx, W / 2, 560, t, 0.08, REDC, 14, 1400)
    for j in range(9):
        x_ = 90 + j * 112; y_ = 900 + j * 35 + math.sin(t * 3 + j) * 5
        candle(ctx, x_, y_, 40, 90, REDC, 0.4, 50)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 400); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "-20%", 0, 0, 340, REDC, 1, HEAD, True, "center", outline=26, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 660); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "BUY THE BEAR?", 0, 0, 150, GOLD, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 800, "SPY · 4 BEAR MARKETS · 2005-2024", C["cream"], back(prog(tl, 1.0, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_bear)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_bear)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE BEAR MARKET", hidden="20?? · -??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


ROUNDS = [("2018", 1), ("2020", 2), ("2022", 3), ("2008", 0)]


def round_board(ctx, t, x0, y0, show, a=1.0, reveal08=False):
    """the race: one tile per bear market, coloured by who won that round (to end of 2024)"""
    for k, (lab, ri) in enumerate(ROUNDS):
        x = x0 + k * 215
        on = show[k] if k < len(show) else False
        win_a = RW[ri]["a_end"] > RW[ri]["b_end"]
        if lab == "2008" and not reveal08:
            card(ctx, x, y0, 190, 150, (0x10, 0x10, 0x10), a, 16, border=GOLD)
            for j in range(6):
                rect(ctx, x + j * 32, y0, 16, 12, GOLD, 0.8 * a)
            text(ctx, "20??", x + 95, y0 + 70, 46, GOLD, a, HEAD, True, "center")
            text(ctx, "?", x + 95, y0 + 130, 50, C["white"], a, HEAD, True, "center")
            continue
        col = (LCOL if win_a else HCOL) if on else (0x30, 0x36, 0x40)
        card(ctx, x, y0, 190, 150, col, a, 16, border=C["ink"])
        text(ctx, lab, x + 95, y0 + 62, 46, C["ink"], a, HEAD, True, "center")
        if on:
            text(ctx, "A WINS" if win_a else "B WINS", x + 95, y0 + 122, 34, C["ink"], a, HEAD, True, "center")


def scoreline(ctx, t, y, na, nb, a=1.0):
    card(ctx, 240, y, 600, 96, (0x05, 0x08, 0x10), 0.92 * a, 20, border=C["grey"])
    text(ctx, f"A  {na}", 400, y + 70, 64, LCOL, a, HEAD, True, "center", outline=8, ocol=C["ink"])
    text(ctx, "-", 540, y + 70, 64, C["white"], a, HEAD, True, "center")
    text(ctx, f"{nb}  B", 680, y + 70, 64, HCOL, a, HEAD, True, "center", outline=8, ocol=C["ink"])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Since"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Buy2"] - 0.2, T["wait"] - 0.3, "BUY AT -20%", "WAIT", 420, T["B"] + 0.3)
    ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300)
        n4 = 4 if t > T["four"] - 0.1 else 0
        round_board(ctx, t, 117, 650, [False] * 4, rc)
        if n4:
            for k in range(4):
                bear_head(ctx, 212 + k * 215, 900, 0.42 * back(prog(t, T["four"] - 0.1 + k * 0.08, 0.3)) + 1e-3, 1, t + k)
        ctx.restore()
    q = back(prog(t, T["One"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 530); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


Q18A, Q18B = di("2018-09-04"), di("2019-04-30")


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "THE RULES · REAL EXAMPLE: 2018-19", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    k = ease(prog(t, s0 + 0.1, T["close"] + 0.4 - s0))
    r = RW[1]; rec_ = float(REC[RS[1]]); low_ = float(RAWC[RL[1]])
    hl = [(rec_, "RECORD", C["white"]), (rec_ * 0.8, "-20%", REDC)]
    if t > T["bull"] - 0.2:
        hl.append((low_ * 1.2, "+20% OFF LOW", GRNC))
    zline(ctx, (130, 560, 820, 360), Q18A, Q18B, k, t, marks=[(RA[1], "A BUYS", LCOL, 55, T["record"] - 0.1), (RB[1], "B BUYS", HCOL, 55, T["close"] - 0.1)],
          hl=hl, labels=(("OCT", "2018-10-01"), ("DEC", "2018-12-03"), ("FEB", "2019-02-01"), ("APR", "2019-04-01")))
    for kk, (title, col, x, tt) in enumerate((("A: -20% = BUY", LCOL, 280, T["record"]), ("B: +20% OFF LOW = BUY", HCOL, 800, T["close"]))):
        pk = back(prog(t, tt - 0.2, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1100); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -240, -55, 480, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 48, 430), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULES", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def round_scene(ctx, t, s0, ri, i0, i1, title, labels, tags, bun):
    k = ease(prog(t, s0 + 0.05, 1.2))
    rec_ = float(REC[RS[ri]])
    zline(ctx, (130, 560, 820, 360), i0, i1, k, t, marks=[(RA[ri], "A", LCOL, -50, s0 + 0.3), (RB[ri], "B", HCOL, -50, s0 + 0.6)],
          hl=[(rec_ * 0.8, "-20%", REDC)], labels=labels)
    tag(ctx, 540, 470, title, GOLD, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    for kk, (lab, tt, col) in enumerate(tags):
        pk = back(prog(t, tt - 0.15, 0.3))
        if pk > 0:
            tag(ctx, 540, 1040 + kk * 70, lab, col, pk, 40, (-1) ** kk * 0.03, C["ink"])
    bunting(ctx, bun, t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)


def s_xmas(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x24, 0x18), (0x02, 0x08, 0x04))
    stars(ctx, t, 40, 160, 1200, 9, 0.5)
    r = RW[1]
    round_scene(ctx, t, s0, 1, Q18A, Q18B, "CHRISTMAS 2018", (("OCT", "2018-10-01"), ("DEC", "2018-12-03"), ("FEB", "2019-02-01"), ("APR", "2019-04-01")),
                [(f"A BUYS DEC 26 AT ${r['a_raw']:.0f}", T["bottom"], LCOL), (f"B PAYS +{r['b_vs_a_raw'] * 100:.0f}% MORE", T["more18"], HCOL)], "ROUND 2018")
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


Q20A, Q20B = di("2020-01-15"), di("2020-05-29")


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    r = RW[2]
    round_scene(ctx, t, s0, 2, Q20A, Q20B, "2020", (("FEB", "2020-02-03"), ("MAR", "2020-03-02"), ("APR", "2020-04-01"), ("MAY", "2020-05-01")),
                [("A WINS AGAIN", T["again"] - 0.2, LCOL)], "ROUND 2020")
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


Q22A, Q22B = di("2022-01-03"), di("2023-07-31")


def s_y2022(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    r = RW[3]
    round_scene(ctx, t, s0, 3, Q22A, Q22B, "2022", (("JAN 22", "2022-01-14"), ("OCT 22", "2022-10-03"), ("JUN 23", "2023-06-01")),
                [("B WAITS ~1 YEAR", T["almost"], HCOL), (f"PAYS +{r['b_vs_a_raw'] * 100:.0f}% MORE", T["more22"], HCOL)], "ROUND 2022")
    hourglass(ctx, 900, 1330, 0.55, t) if False else None
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def s_tally(ctx, t, s0, s1):
    stadium(ctx, t)
    round_board(ctx, t, 117, 580, [True, True, True, False], 1)
    scoreline(ctx, t, 800, 3, 0, back(prog(t, T["Around"] - 0.2, 0.35)))
    tag(ctx, 540, 470, "3 ROUNDS TO A", LCOL, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["ink"])
    bunting(ctx, "SCOREBOARD", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e)


Q08A, Q08B = di("2008-01-02"), di("2009-06-30")


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x06, 0x0A), (0x06, 0x01, 0x02))
    rain_k = 1
    if t < T["July"] - 0.12:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "THE BEAR THAT", W / 2, 520, 120, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "SETTLES IT...", W / 2, 690, 150, GOLD, back(prog(t, T["bear2"] - 0.1, 0.35)), 980, 0.02, 14)
        bear_head(ctx, 540, 960, 1.0 * back(prog(t, T["bear2"], 0.4)) + 1e-3, 1, t)
    else:
        k = ease(prog(t, T["July"], T["half"] + 0.5 - T["July"])) * (RL[0] - Q08A) / (Q08B - Q08A)
        rec_ = float(REC[RS[0]])
        zline(ctx, (130, 560, 820, 360), Q08A, Q08B, k, t, marks=[(RA[0], "A BUYS", LCOL, -50, T["A08"] - 0.1)],
              hl=[(rec_ * 0.8, "-20%", REDC), (rec_ * 0.5, "HALF", C["white"])], labels=(("JAN 08", "2008-01-15"), ("JUL", "2008-07-01"), ("JAN 09", "2009-01-02"), ("JUN", "2009-06-01")),
              lo_hi=(60.0, rec_ * 0.85))
        tag(ctx, 540, 470, "JULY 2008", GOLD, back(prog(t, T["July"] - 0.1, 0.3)), 50, -0.03, C["ink"])
        if t > T["half"] - 0.15:
            tag(ctx, 540, 1060, f"SPY: {RW[0]['low_dd'] * 100:.0f}% FROM ITS RECORD", REDC, back(prog(t, T["half"] - 0.15, 0.3)), 42, 0.02, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["half"]) else e)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x1A, 0x2A), (0x02, 0x04, 0x08))
    kk = (RL[0] - Q08A) / (Q08B - Q08A)
    k = kk + (1 - kk) * ease(prog(t, s0, 1.0))
    rec_ = float(REC[RS[0]]); low_ = float(RAWC[RL[0]])
    zline(ctx, (130, 560, 820, 360), Q08A, Q08B, k, t, marks=[(RA[0], "A BUYS", LCOL, -50, s0 - 1), (RB[0], "B BUYS", HCOL, 55, T["December"] - 0.1)],
          hl=[(rec_ * 0.8, "-20%", REDC), (low_ * 1.2, "+20% OFF LOW", GRNC)], labels=(("JAN 08", "2008-01-15"), ("JUL", "2008-07-01"), ("JAN 09", "2009-01-02"), ("JUN", "2009-06-01")),
          lo_hi=(60.0, rec_ * 0.85))
    tag(ctx, 540, 470, "DECEMBER 9, 2008", GOLD, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["ink"])
    if t > T["quarter"] - 0.12:
        pk = back(prog(t, T["quarter"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1110); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -340, -62, 680, 124, HCOL, 1, 22, border=C["ink"])
        text(ctx, f"B PAYS {abs(RW[0]['b_vs_a_raw']) * 100:.0f}% LESS", 0, 26, 72, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "ROUND 2008", t, s0, [HCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc = _R["scan_up"]
        s_ = f"B WAITS FOR +10%: {money(sc['0.1'][1])} · +30%: {money(sc['0.3'][1])} · A: {money(sc['0.2'][0])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 PER BEAR MARKET · VALUE AT END OF 2024", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "TWIN A: BUYS AT -20%", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "TWIN B: WAITS FOR +20%", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "FINAL COUNT", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.8)
    stamp_box(ctx, ["3 WINS LOST TO", "1 PATIENT WAIT."], W / 2, 540, T["Verd"] - 0.05, t, STAMP_OR, 860, 78, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["lost"] - 0.2, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #54", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "xmas": s_xmas, "y2020": s_y2020, "y2022": s_y2022, "tally": s_tally,
            "remember": s_remember, "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #54 overrides (January Barometer)
LCOL = (0xFF, 0x7A, 0x2E)      # BAROMETER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
XE1 = di("2010-12-31"); XE3 = di("2024-12-31")
MONTHS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #54", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_                                # orange bands = in cash
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(2, x2 - x1), bh, CASHC, 0.18 * a)
            j = k
        j += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("JANUARY RULE", LCOL))):
        rect(ctx, bx + bw - 330, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 295, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x10, 0x16, 0x34), (0x02, 0x03, 0x0A))
    god_rays(ctx, W / 2, 560, t, 0.08, REDC, 14, 1400)
    for j in range(6):                      # drifting calendar pages (decorative)
        x_ = 110 + j * 172; y_ = 1020 + 40 * math.sin(t * 1.5 + j)
        cal_page(ctx, x_, y_, 0.38, "JAN" if j == 0 else ["FEB", "MAR", "APR", "MAY", "JUN"][j - 1], "?", 0.35, -0.08 + 0.03 * j)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 300); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "RED JANUARY.", 0, 0, 150, REDC, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "SKIP 11", 0, 0, 230, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 770); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "MONTHS?", 0, 0, 160, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 880, "THE JANUARY BAROMETER · SPY 2005-2024", C["cream"], back(prog(tl, 1.0, 0.3)), 30, -0.03)


def prop_jan(ctx, x, y, px, t):
    cal_page(ctx, x + 125, y - 170, 0.62, "JAN", "-", 1, -0.1 + 0.05 * math.sin(t * 4))


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e, prop=prop_jan)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "grad", lambda e: "shock", prop=prop_jan)


def evidence(ctx, cx, cy, t, a=1.0, label="ONE QUIET JANUARY", hidden="JAN 20?? · -?.??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2005-12-30")), (SC["race"], di("2006-06-30")), (SC["y2008"], di("2007-12-31"))])


def quote_card(ctx, cx, cy, p):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.02); ctx.scale(max(p, 1e-3), max(p, 1e-3))
    card(ctx, -400, -70, 800, 140, (0xF4, 0xEE, 0xE0), 1, 16, border=C["ink"])
    text(ctx, '"AS JANUARY GOES,', 0, -8, 50, C["ink"], 1, HEAD, True, "center")
    text(ctx, 'SO GOES THE YEAR."', 0, 50, 50, REDC, 1, HEAD, True, "center")
    ctx.restore()


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Wall"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Skip2"] - 0.2, T["stay"] - 0.3, "SKIP 11 MONTHS", "STAY IN", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Wall"] - 0.1, 0.35)); q2 = back(prog(t, T["Keep"] - 0.1, 0.35))
    if q > 0 and q2 <= 0:
        quote_card(ctx, 540, 510, q * 0.8)
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2008-01-31"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Keep"] else None)


def month_strip(ctx, t, y0, red, tsell, a=1.0):
    for m in range(12):
        x = 80 + m * 78
        p = back(prog(t, SC["rule"] + 0.05 + m * 0.04, 0.3))
        if p <= 0:
            continue
        col = (REDC if red else GRNC) if m == 0 else ((0x30, 0x36, 0x40) if not (red and t > tsell) else CASHC)
        ctx.save(); ctx.translate(x + 34, y0 + 50); ctx.scale(p, p)
        card(ctx, -34, -50, 68, 100, col, a, 10, border=C["ink"])
        text(ctx, MONTHS[m], 0, 18, 46, C["ink"] if m == 0 or (red and t > tsell) else C["white"], a, HEAD, True, "center")
        ctx.restore()
    if red and t > tsell:
        tag(ctx, 580, y0 + 150, "FEB-DEC: IN CASH", CASHC, back(prog(t, tsell, 0.3)), 40, 0.02, C["ink"])


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "THE RULE · CHECKED EVERY JANUARY 31", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    month_strip(ctx, t, 560, t > T["red1"] - 0.1, T["sell"] - 0.1)
    pc = back(prog(t, T["red1"] - 0.1, 0.35))
    if pc > 0:
        cal_page(ctx, 540, 870, 0.85 * pc + 1e-3, "JANUARY", "-", 1, -0.05 + 0.02 * math.sin(t * 3))
        arrow_down(ctx, 720, 860, 1.0, REDC, pc)
    for kk, (title, col, x, tt) in enumerate((("RED JAN: SELL FEB 1", REDC, 280, T["sell"]), ("BACK IN: NEXT JAN", GRNC, 800, T["next"]))):
        pk = back(prog(t, tt - 0.2, 0.4))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 1100); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -240, -55, 480, 110, col, 1, 22, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 48, 430), C["white"] if kk == 0 else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_race(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1E, 0x2E), (0x02, 0x05, 0x0A))
    up = race_idx(t, [(s0, di("2006-06-30")), (s1, di("2007-12-31"))])
    race_chart(ctx, t, up, XE1, curtain=di("2008-01-31"))
    tag(ctx, 540, 470, "$10,000 · 2005-2024 · 0.05% FEES", GOLD, back(prog(t, T["Ten"] - 0.1, 0.3)), 36, -0.03, C["ink"])
    bunting(ctx, "THE RACE", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2008-01-31")), (T["way"] + 0.2, I_LEAD)])
    race_chart(ctx, t, up, XE1, curtain=di("2009-01-02"))
    if t > T["red08"] - 0.15:
        tag(ctx, 540, 470, f"JANUARY 2008: {YR[2008]['jan'] * 100:.1f}%", REDC, back(prog(t, T["red08"] - 0.15, 0.3)), 44, -0.03, C["white"])
    if t > T["dodges"] - 0.15:
        tag(ctx, 540, 1090, "SOLD FEB 1 · DODGED THE CRASH", C["cream"], back(prog(t, T["dodges"] - 0.15, 0.3)), 38, 0.02, C["ink"])
    if t > T["way"] - 0.15:
        tag(ctx, 800, 560, "WAY AHEAD!", GOLD, back(prog(t, T["way"] - 0.15, 0.35)), 46, 0.08, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t > T["way"] else "fire", lambda e: "smug" if e != "talk" else e)


def s_y2009(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x14), (0x02, 0x08, 0x04))
    up = race_idx(t, [(s0 + 0.05, I_LEAD), (s1 - 0.2, di("2009-12-31"))])
    race_chart(ctx, t, up, XE1, curtain=di("2010-01-04"))
    if t > T["red09"] - 0.15:
        tag(ctx, 540, 470, f"JANUARY 2009: {YR[2009]['jan'] * 100:.1f}%", REDC, back(prog(t, T["red09"] - 0.15, 0.3)), 44, -0.03, C["white"])
    if t > T["rockets"] - 0.15:
        tag(ctx, 540, 1090, f"REST OF 2009: +{YR[2009]['rest'] * 100:.0f}% WITHOUT HIM", GRNC, back(prog(t, T["rockets"] - 0.15, 0.3)), 38, 0.02, C["ink"])
    bunting(ctx, "2009", t, s0, [GRNC, C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def s_grid(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    tag(ctx, 540, 470, "EVERY RED JANUARY, 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    reds = [y for y in _R["jan_down"]]
    for k, y in enumerate(reds):
        p = back(prog(t, s0 + 0.1 + k * 0.08, 0.3))
        if p <= 0:
            continue
        x = 150 + (k % 5) * 195; yy = 640 + (k // 5) * 220
        up_ = YR[y]["rest"] > 0
        col = (0x30, 0x36, 0x40) if t < T["rose"] - 0.1 else (GRNC if up_ else REDC)
        ctx.save(); ctx.translate(x, yy); ctx.scale(p, p)
        card(ctx, -80, -80, 160, 170, col, 1, 16, border=C["ink"])
        rect(ctx, -80, -80, 160, 40, REDC)
        text(ctx, "JAN", 0, -48, 30, C["white"], 1, HEAD, True, "center")
        text(ctx, str(y), 0, 20, 50, C["ink"] if t > T["rose"] - 0.1 else C["white"], 1, HEAD, True, "center")
        if t > T["rose"] - 0.1:
            text(ctx, "UP" if up_ else "DOWN", 0, 70, 30, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["eight"] - 0.1:
        tag(ctx, 540, 1100, f"REST OF YEAR ROSE: {len(_R['jan_down_rest_up'])} OF {len(reds)}", GRNC, back(prog(t, T["eight"] - 0.1, 0.3)), 42, 0.02, C["ink"])
    bunting(ctx, "10 RED JANUARIES", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x1A), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    if t < T["Tw20"] - 0.12:
        r = back(prog(t, s0 + 0.05, 0.35))
        big_title(ctx, "THAT QUIET", W / 2, 520, 140, C["white"], r, 980, -0.03, 14)
        big_title(ctx, "JANUARY...", W / 2, 690, 160, GOLD, back(prog(t, T["quiet2"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        cal_page(ctx, 540, 720, 1.1 * back(prog(t, T["Tw20"] - 0.1, 0.35)) + 1e-3, "JAN 2020", "?" if t < T["four"] - 0.1 else "", 1, -0.04 + 0.02 * math.sin(t * 3))
        if t > T["four"] - 0.12:
            pk = back(prog(t, T["four"] - 0.12, 0.35))
            ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            text(ctx, f"{YR[2020]['jan'] * 100:.2f}%", 0, 40, 170, REDC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
            ctx.restore()
            tag(ctx, 540, 1080, "SPY DEC 31, 2019 $321.86 · JAN 31, 2020 $321.73", C["cream"], pk, 30, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["four"]) else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    box = (130, 560, 820, 360); bx, by, bw, bh = box
    i0, i1 = di("2020-01-02"), I_E20
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.95, float(RAWC[i0:i1 + 1].max()) * 1.05
    rect(ctx, sx_of(I_F20, i0, i1, box), by, bw - (sx_of(I_F20, i0, i1, box) - bx), bh, CASHC, 0.16)
    k = ease(prog(t, s0 + 0.05, T["climbs"] + 0.6 - s0))
    up = int(i0 + 2 + (i1 - i0 - 2) * k)
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    if t > T["sells20"] - 0.15:
        sx = sx_of(I_F20, i0, i1, box); sy = by + bh - (RAWO[I_F20] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        tag(ctx, sx + 40, sy - 50, "SOLD FEB 3", REDC, back(prog(t, T["sells20"] - 0.15, 0.3)), 30, 0.0, C["white"])
    for lab, d in (("JAN", "2020-01-15"), ("APR", "2020-04-01"), ("JUL", "2020-07-01"), ("OCT", "2020-10-01")):
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    tag(ctx, 540, 470, "2020 · THE RULE SAT IN CASH", CASHC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["fifteen"] - 0.12:
        pk = back(prog(t, T["fifteen"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1100); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -360, -62, 720, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"FEB-DEC 2020: +{RAW20 * 100:.0f}% (PRICE)"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 680), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2020", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "party" if t > T["fifteen"] else "none", lambda e: "shock" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc = _R["scan"]
        s_ = f"ONLY JANS UNDER -2%: {money(sc['-0.02'])} · UNDER -5% (3 SELLS): {money(sc['-0.05'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['tim'] * 100:.0f}% OF DAYS INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "JANUARY RULE", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.8)
    stamp_box(ctx, ["JANUARY ONLY", "PREDICTED JANUARY."], W / 2, 540, T["Verd"] - 0.05, t, STAMP_OR, 860, 78, -0.05)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 845); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -50, 600, 100, C["red"], 1, 50)
        text(ctx, "FOLLOW for case #55", 0, 18, 46, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "race": s_race, "y2008": s_y2008, "y2009": s_y2009, "grid": s_grid,
            "remember": s_remember, "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #55 overrides (sell a -5% week, buy back after a +5% week)
LCOL = (0xFF, 0x7A, 0x2E)      # SELL & WAIT (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
XE1 = di("2011-12-30")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #55", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2007, 2009, 2011), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_                                # orange bands = in cash
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(2, x2 - x1), bh, CASHC, 0.2 * a)
            j = k
        j += 1
    for si in Q_SELL:                       # red tick at every sale
        if s0_ <= si <= up:
            xs_ = sx_of(si, s0_, xe, RBOX)
            rect(ctx, xs_ - 3, by - 14, 6, 26, REDC, a)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("SELL & WAIT", LCOL))):
        rect(ctx, bx + bw - 300, by + bh - 70 + k * 30, 26, 10, col)
        text(ctx, lab, bx + bw - 265, by + bh - 60 + k * 30, 22, col, 1, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x2A, 0x1C), (0x01, 0x07, 0x05))
    god_rays(ctx, W / 2, 470, t, 0.09, GRNC, 14, 1400)
    for j in range(7):                      # rising green candles (decorative, no axes)
        x_ = 90 + j * 150; y_ = 1700 - ((t * 120 + j * 230) % 1300)
        gcandle(ctx, x_, y_, 0.35, GRNC, 0.22, 0.0)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 450); ctx.rotate(-0.04); ctx.scale(s_, s_)
    text(ctx, "+5.6%", 0, 0, 300, GRNC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 620); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "IN ONE WEEK", 0, 0, 110, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "BUY BACK?", 0, 0, 190, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 960, "S&P 500 · BEST WEEK SINCE APRIL 2025", C["cream"], back(prog(tl, 0.7, 0.3)), 32, -0.03)


def prop_upcandle(ctx, x, y, px, t):
    ctx.save(); ctx.translate(x + 150, y - 150)
    gcandle(ctx, 0, 0, 0.55, GRNC, 1, -0.12 + 0.1 * math.sin(t * 5))
    ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_upcandle)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_upcandle)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2005-06-30")), (SC["race"], di("2005-12-30")), (SC["y2008"], di("2007-06-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["hold"] - 0.3, "SELL THE CRASH", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["One"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1, "ONE LONG WAIT", "?? YEARS ??"); ctx.restore()
        hourglass(ctx, 900, 560, 0.45 * q + 1e-3, t)
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2007-07-02"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, SC["rule"] + 0.02, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def week_card(ctx, cx, cy, p, label, sub, col, up_, rot=0.0):
    if p <= 0:
        return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(p, 1e-3), max(p, 1e-3))
    card(ctx, -230, -150, 460, 300, (0x10, 0x14, 0x22), 1, 22, border=col)
    gcandle(ctx, -140, 10, 0.5, col, 1, 0.0)
    (arrow_up if up_ else arrow_down)(ctx, -140, 10, 0.28, C["white"], 0.9)
    text(ctx, label, 60, -40, fit(ctx, label, 70, 280), col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
    text(ctx, sub, 60, 60, fit(ctx, sub, 54, 290), C["white"], 1, HEAD, True, "center", outline=8, ocol=C["ink"])
    ctx.restore()


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "THE RULE · CHECKED EVERY FRIDAY CLOSE", GOLD, back(prog(t, s0 + 0.05, 0.3)), 32, -0.03, C["ink"])
    week_card(ctx, 300, 720, back(prog(t, T["Down"] - 0.1, 0.35)), "-5% WEEK", "SELL", REDC, False, -0.03)
    week_card(ctx, 780, 720, back(prog(t, T["Up2"] - 0.1, 0.35)), "+5% WEEK", "BUY BACK", GRNC, True, 0.03)
    if t > T["sell"] - 0.1:
        tag(ctx, 300, 940, "NEXT MONDAY'S OPEN", REDC, back(prog(t, T["sell"] - 0.1, 0.3)), 30, 0.02, C["white"])
    if t > T["buyb"] - 0.1:
        tag(ctx, 780, 940, "NEXT MONDAY'S OPEN", GRNC, back(prog(t, T["buyb"] - 0.1, 0.3)), 30, -0.02, C["ink"])
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_news(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x10, 0x2A), (0x06, 0x03, 0x0A))
    for k in range(26):
        u = ((t * 0.25) + k / 26) % 1
        rect(ctx, (k * 173) % W, 1500 - u * 1500, 3, 30, (0xFF, 0xFF, 0xFF), 0.08)
    tag(ctx, 540, 470, "IT FIRED ON THE REAL S&P 500", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    week_card(ctx, 300, 720, back(prog(t, s0 + 0.1, 0.35)), "-8.6%", "NOV 16-20", REDC, False, -0.03)
    week_card(ctx, 780, 720, back(prog(t, T["It37"] - 0.15, 0.35)), "+5.6%", "NOV 23-27", GRNC, True, 0.03)
    if t > T["sold"] - 0.1:
        stamp_box(ctx, ["SOLD MON"], 300, 950, T["sold"] - 0.1, t, REDC, 360, 52, -0.06)
    if t > T["buys37"] - 0.1:
        stamp_box(ctx, ["BUYS MON"], 780, 950, T["buys37"] - 0.1, t, STAMP_GR, 360, 52, 0.05)
    bunting(ctx, "THIS MONTH", t, s0, [C["red"], C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e)


def s_race(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1E, 0x2E), (0x02, 0x05, 0x0A))
    up = race_idx(t, [(s0, di("2005-12-30")), (s1, di("2007-06-29"))])
    race_chart(ctx, t, up, XE1, curtain=di("2007-07-02"))
    tag(ctx, 540, 470, "$10,000 · SPY 2005-2024 · 0.05% FEES", GOLD, back(prog(t, T["ten"] - 0.1, 0.3)), 36, -0.03, C["ink"])
    bunting(ctx, "THE RACE", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-06-29")), (T["buys08"], Q_B08), (T["foolish"] + 0.3, di("2008-12-31"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-01-02"))
    if t > T["sells08"] - 0.15:
        tag(ctx, 540, 470, "SOLD JULY 30, 2007", REDC, back(prog(t, T["sells08"] - 0.15, 0.3)), 44, -0.03, C["white"])
    if t > T["third"] - 0.15:
        tag(ctx, 540, 1090, f"BACK IN OCT 2008: {abs(Q_RAW07) * 100:.0f}% CHEAPER", GRNC, back(prog(t, T["third"] - 0.15, 0.3)), 38, 0.02, C["ink"])
    if t > T["foolish"] - 0.15:
        tag(ctx, 800, 560, "WAY AHEAD!", GOLD, back(prog(t, T["foolish"] - 0.15, 0.35)), 46, 0.08, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "crown" if t > T["foolish"] - 0.1 else "fire", lambda e: "smug" if e != "talk" else e)


def s_whip(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    up = race_idx(t, [(s0 + 0.05, di("2008-12-31")), (T["three"] + 0.4, di("2011-12-30"))])
    race_chart(ctx, t, up, XE1, curtain=di("2012-01-03"))
    trips = [r for r in Q_RT if "2008-10" <= r["sell"] <= "2011-10"]
    ts = [T["o1"], T["i1"], T["o2"], T["i2"]]
    for k in range(12):
        tt = ts[k] if k < 4 else T["i2"] + 0.12 * (k - 3)
        p = back(prog(t, tt - 0.1, 0.3))
        if p <= 0:
            continue
        x = 95 + k * 81
        out_ = k % 2 == 0
        ctx.save(); ctx.translate(x, 1095); ctx.rotate(0.06 * math.sin(t * 8 + k)); ctx.scale(p, p)
        card(ctx, -36, -32, 72, 64, REDC if out_ else GRNC, 1, 10, border=C["ink"])
        text(ctx, "OUT" if out_ else "IN", 0, 12, 30, C["white"] if out_ else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["six"] - 0.12:
        tag(ctx, 540, 470, f"{len(trips)} ROUND TRIPS · OCT 2008 - OCT 2011", GOLD, back(prog(t, T["six"] - 0.12, 0.3)), 36, -0.03, C["ink"])
    bunting(ctx, "WHIPLASH", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "shock" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x16, 0x2A), (0x02, 0x04, 0x08))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    r = back(prog(t, s0 + 0.05, 0.35))
    big_title(ctx, "THAT LONG", W / 2, 560, 150, C["white"], r, 980, -0.03, 14)
    big_title(ctx, "WAIT...", W / 2, 740, 190, GOLD, back(prog(t, T["long2"] - 0.1, 0.35)), 980, 0.02, 14)
    hourglass(ctx, 860, 960, 0.6 * r + 1e-3, t * 2)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


QZ0, QZ1 = di("2015-01-02"), di("2020-06-30")
QBOX = (130, 560, 820, 360)


def wait_zoom(ctx, t, up, show_buy, show_covid):
    bx, by, bw, bh = QBOX
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[QZ0:QZ1 + 1].min()) * 0.93, float(RAWC[QZ0:QZ1 + 1].max()) * 1.05
    up = max(QZ0 + 2, min(up, QZ1))
    if up > Q_S15:
        xa = sx_of(Q_S15, QZ0, QZ1, QBOX); xb = sx_of(min(up, Q_B20), QZ0, QZ1, QBOX)
        rect(ctx, xa, by, xb - xa, bh, CASHC, 0.2)
        if xb - xa > 260:
            text(ctx, "IN CASH", (xa + xb) / 2, by + 40, 30, CASHC, 0.9, MONO, True, "center")
    xs, ys = series_xy(RAWC, QZ0, QZ1, up, QBOX, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for lab, d in (("2015", "2015-01-02"), ("2016", "2016-01-04"), ("2017", "2017-01-03"), ("2018", "2018-01-02"), ("2019", "2019-01-02"), ("2020", "2020-01-02")):
        text(ctx, lab, sx_of(di(d), QZ0, QZ1, QBOX), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    if up >= Q_S15 and t > T["sells15"] - 0.15:
        sx = sx_of(Q_S15, QZ0, QZ1, QBOX); sy = by + bh - (RAWO[Q_S15] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        tag(ctx, sx + 20, sy + 70, f"SOLD AUG 24, 2015 · ${RAWO[Q_S15]:.0f}", REDC, back(prog(t, T["sells15"] - 0.15, 0.3)), 26, 0.0, C["white"])
    if show_covid:
        ci = di("2020-03-23"); cx_ = sx_of(ci, QZ0, QZ1, QBOX); cy_ = by + bh - (RAWC[ci] - lo) / (hi - lo) * bh
        tag(ctx, cx_ - 120, cy_ + 60, "COVID CRASH", REDC, back(prog(t, T["Covid"] - 0.15, 0.3)), 26, 0.04, C["white"])
    if show_buy:
        bxx = sx_of(Q_B20, QZ0, QZ1, QBOX); byy = by + bh - (RAWO[Q_B20] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(bxx, byy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill()
        tag(ctx, bxx - 170, byy - 80, f"BUY MAR 30, 2020 · ${RAWO[Q_B20]:.0f}", GRNC, back(prog(t, T["buys111"] - 0.15, 0.3)), 26, 0.0, C["ink"])


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2015-06-30")), (T["sells15"], Q_S15), (T["half"] + 0.3, di("2020-02-14"))])
    wait_zoom(ctx, t, up, False, False)
    tag(ctx, 540, 470, "AUGUST 2015 · A -5% WEEK", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["next"] - 0.15:                 # waiting counter (calendar years since the sale, from the chart index)
        yrs = (DATES[max(up, Q_S15)] - DATES[Q_S15]).days / 365.25
        pk = back(prog(t, T["next"] - 0.15, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -380, -62, 760, 124, GOLD, 1, 22, border=C["ink"])
        s_ = f"NO +5% WEEK: {yrs:.1f} YEARS"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 700), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE WAIT", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t > T["four"]) else e)


def s_covid(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x08, 0x02, 0x04))
    up = race_idx(t, [(s0 + 0.05, di("2020-02-14")), (T["buys111"], Q_B20), (s1 - 0.3, QZ1)])
    wait_zoom(ctx, t, up, t > T["buys111"] - 0.15, t > T["Covid"] - 0.15)
    tag(ctx, 540, 470, f"STILL IN CASH · {Q_YRS:.1f} YEARS", CASHC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["third2"] - 0.12:
        pk = back(prog(t, T["third2"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"BOUGHT BACK +{Q_RAW15 * 100:.0f}% HIGHER (PRICE)"
        text(ctx, s_, 0, 26, fit(ctx, s_, 60, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["third2"]) else ("shock" if e != "talk" else e))


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"4% WEEKS: {money(Q_SCAN['-0.04/0.04'])} · 6%: {money(Q_SCAN['-0.06/0.06'])} · 7%: {money(Q_SCAN['-0.07/0.07'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['tim'] * 100:.0f}% OF DAYS INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "SELL & WAIT", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["THE CRASH NEVER", "BEAT HIM."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_OR, 860, 76, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["THE WAIT DID."], W / 2, 720, T["big"] - 0.1, t, C["red"], 760, 84, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 860); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -46, 600, 92, C["red"], 1, 46)
        text(ctx, "FOLLOW for case #56", 0, 16, 44, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "news": s_news, "race": s_race, "y2008": s_y2008, "whip": s_whip,
            "remember": s_remember, "payoff": s_payoff, "covid": s_covid, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #56 overrides (3x S&P fund vs plain S&P)
LCOL = (0xFF, 0x7A, 0x2E)      # 3X FUND (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # PLAIN S&P (blue)
XE1 = di("2017-06-30")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #56", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 610, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 625, 38, 330, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 790, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 625, 38, 330, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(Q_THREE_V), 790, 78, fit(ctx, money(Q_THREE_V), 36, 300, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2009, 2013, 2017), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(16000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = 0.0
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("PLAIN S&P", HCOL), ("3X FUND", LCOL))):
        rect(ctx, bx + 20, by + 22 + k * 30, 26, 10, col)
        text(ctx, lab, bx + 55, by + 32 + k * 30, 22, col, 1, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x34, 0x08, 0x10), (0x08, 0x01, 0x04))
    god_rays(ctx, W / 2, 470, t, 0.09, REDC, 14, 1400)
    for j in range(7):                      # falling red candles (decorative, no axes)
        x_ = 90 + j * 150; y_ = -200 + ((t * 140 + j * 230) % 1900)
        gcandle(ctx, x_, y_, 0.35, REDC, 0.2, 0.0)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 300); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "3X S&P FUND", 0, 0, 140, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 560); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "-85.5%", 0, 0, 280, REDC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "IN ONE YEAR", 0, 0, 150, GOLD, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 1.0:
        tag(ctx, 540, 900, "2008 · SIMULATED 3X DAILY FUND (UPRO-STYLE)", C["cream"], back(prog(tl, 1.0, 0.3)), 28, -0.03)


def prop_downcandle(ctx, x, y, px, t):
    ctx.save(); ctx.translate(x + 150, y - 150)
    gcandle(ctx, 0, 0, 0.55, REDC, 1, 0.12 + 0.1 * math.sin(t * 5))
    ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_downcandle)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_downcandle)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2005-12-30"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Tri2"] - 0.1, T["plain"] - 0.2, "3X FUND", "PLAIN S&P", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["One"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1, "ONE STRANGE YEAR", "20?? · ??%"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2006-01-03"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, SC["rule"] + 0.02, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def day_pair(ctx, cx, cy, p, spy_pct, three_pct, rot=0.0):
    if p <= 0:
        return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(p, 1e-3), max(p, 1e-3))
    card(ctx, -440, -110, 880, 220, (0x10, 0x14, 0x22), 1, 22, border=C["grey"])
    up_ = spy_pct > 0; col = GRNC if up_ else REDC
    text(ctx, "S&P", -300, -40, 48, HCOL, 1, HEAD, True, "center")
    text(ctx, f"{spy_pct:+d}%", -300, 50, 96, col, 1, HEAD, True, "center", outline=10, ocol=C["ink"])
    text(ctx, "=", -60, 30, 90, C["white"], 1, HEAD, True, "center")
    text(ctx, "3X FUND", 220, -40, 48, LCOL, 1, HEAD, True, "center")
    text(ctx, f"{three_pct:+d}%", 220, 60, 130, col, 1, HEAD, True, "center", outline=12, ocol=C["ink"])
    ctx.restore()


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "$10,000 EACH · JAN 3, 2005 · HELD TO 2024", GOLD, back(prog(t, T["Ten"] - 0.1, 0.3)), 34, -0.03, C["ink"])
    if t < T["three"] - 0.1:
        for kk, (lab, col, x) in enumerate((("3X FUND", LCOL, 300), ("PLAIN S&P", HCOL, 780))):
            pk = back(prog(t, T["Ten"] + 0.1 + kk * 0.35, 0.35)) * (1 - ease(prog(t, T["three"] - 0.35, 0.25)))
            if pk > 0:
                ctx.save(); ctx.translate(x, 800 + 14 * math.sin(t * 3 + kk)); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
                card(ctx, -200, -150, 400, 300, (0x10, 0x14, 0x22), 1, 22, border=col)
                coin(ctx, 0, -40, 70, t) if False else gcoin(ctx, 0, -40, 1.0, t) if "gcoin" in globals() else None
                text(ctx, "$10,000", 0, 80, 70, GOLD, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
                text(ctx, lab, 0, -100, 40, col, 1, HEAD, True, "center")
                ctx.restore()
    day_pair(ctx, 540, 700, back(prog(t, T["three"] - 0.15, 0.35)), 1, 3, -0.02)
    day_pair(ctx, 540, 960, back(prog(t, T["every"] - 0.15, 0.35)), -1, -3, 0.02)
    if t > T["every"] + 0.4:
        tag(ctx, 540, 1110, "FEE 0.91%/YR + BORROWING AT T-BILL RATE", C["cream"], back(prog(t, T["every"] + 0.4, 0.3)), 28, 0.02, C["ink"])
    bunting(ctx, "THE RULES", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2007(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1E, 0x2E), (0x02, 0x05, 0x0A))
    up = race_idx(t, [(s0, di("2005-12-30")), (T["ahead"] + 0.2, Q_I07)])
    race_chart(ctx, t, up, XE1, curtain=di("2008-01-02"))
    if t > T["ahead"] - 0.15:
        tag(ctx, 800, 560, "3X AHEAD!", GOLD, back(prog(t, T["ahead"] - 0.15, 0.35)), 46, 0.08, C["ink"])
    bunting(ctx, "THE RACE", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, Q_I07), (T["March"] + 0.4, Q_ILOW)])
    race_chart(ctx, t, up, XE1, curtain=Q_ILOW + 1)
    tag(ctx, 540, 470, "2008 CRASH", REDC, back(prog(t, T["crash"] - 0.15, 0.3)), 48, -0.03, C["white"])
    if t > T["eight"] - 0.15:
        pk = back(prog(t, T["eight"] - 0.15, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -380, -62, 760, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"MAR 9, 2009: $10,000 -> {money(Q_LOW)}"
        text(ctx, s_, 0, 26, fit(ctx, s_, 62, 700, HEAD), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e)


def s_comeback(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x14), (0x02, 0x08, 0x04))
    if t < T["crawls"] - 0.1:
        big_title(ctx, "GAME OVER?", W / 2, 640, 200, C["white"], back(prog(t, s0 + 0.05, 0.35)), 980, -0.03, 16)
    else:
        up = race_idx(t, [(T["crawls"] - 0.1, Q_ILOW), (T["catch"] + 0.4, Q_ICATCH)])
        race_chart(ctx, t, up, XE1, curtain=Q_ICATCH + 1)
        if t > T["catch"] - 0.15:
            tag(ctx, 540, 1090, f"CAUGHT THE PLAIN S&P: JAN 2017 · {_R['catch_years']:.0f} YEARS", GRNC, back(prog(t, T["catch"] - 0.15, 0.3)), 34, 0.02, C["ink"])
    bunting(ctx, "2009-2016", t, s0, [GRNC, C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def val_zoom(ctx, t, i0, i1, k, box, series_list, labels=()):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    up = int(i0 + 2 + (i1 - i0 - 2) * clamp(k))
    lo = min(float(s[i0:i1 + 1].min()) for s, _ in series_list) * 0.9
    hi = max(float(s[i0:i1 + 1].max()) for s, _ in series_list) * 1.06
    pts = []
    for s, col in series_list:
        xs, ys = series_xy(s, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, col, 7, 1, glow=True); pts.append((xs[-1], ys[-1]))
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return up, pts


def s_covid(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x08, 0x02, 0x04))
    i0, i1 = di("2020-01-02"), di("2020-06-30")
    k = clamp((t - s0 - 0.1) / max(0.5, T["s76"] + 0.3 - s0))
    val_zoom(ctx, t, i0, i1, k, (130, 560, 820, 360), [(SV, LCOL)],
             (("JAN", "2020-01-15"), ("FEB", "2020-02-14"), ("MAR", "2020-03-16"), ("APR", "2020-04-15"), ("MAY", "2020-05-15"), ("JUN", "2020-06-15")))
    tag(ctx, 540, 470, "2020 · THE 3X FUND", LCOL, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["s76"] - 0.12:
        pk = back(prog(t, T["s76"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -380, -62, 760, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"FEB 19 - MAR 23: {_R['c20_3'] * 100:.0f}%"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 700), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "shock" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x16, 0x2A), (0x02, 0x04, 0x08))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    big_title(ctx, "THAT STRANGE", W / 2, 580, 150, C["white"], back(prog(t, s0 + 0.05, 0.35)), 980, -0.03, 14)
    big_title(ctx, "YEAR...", W / 2, 770, 200, GOLD, back(prog(t, T["strange2"] - 0.1, 0.35)), 980, 0.02, 14)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = Q_I10, Q_I11
    n1 = HV / HV[i0] * 100; n3 = SV / SV[i0] * 100
    k = clamp((t - s0 - 0.1) / max(0.5, T["Lost"] - s0))
    val_zoom(ctx, t, i0, i1, k, (130, 560, 820, 360), [(n1, HCOL), (n3, LCOL)],
             (("JAN", "2011-01-14"), ("APR", "2011-04-15"), ("JUL", "2011-07-15"), ("OCT", "2011-10-14"), ("DEC", "2011-12-15")))
    bx, by, bw, bh = (130, 560, 820, 360)
    tag(ctx, 540, 470, "2011 · BOTH START AT 100", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["nowhere"] - 0.15:
        tag(ctx, 300, 1090, f"S&P: {_R['r2011_1'] * 100:+.1f}%", HCOL, back(prog(t, T["nowhere"] - 0.15, 0.3)), 46, -0.03, C["ink"])
    if t > T["eleven2"] - 0.15:
        tag(ctx, 780, 1090, f"3X: {_R['r2011_3'] * 100:+.1f}%", REDC, back(prog(t, T["eleven2"] - 0.15, 0.3)), 50, 0.03, C["white"])
    bunting(ctx, "2011", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["eleven2"]) else e)


def s_decay(ctx, t, s0, s1):
    grid_bg(ctx, (0x22, 0x10, 0x10), (0x06, 0x02, 0x02))
    tag(ctx, 540, 470, "EXAMPLE: UP 10%, THEN DOWN 10%", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    rows = (("S&P", HCOL, ["$100", "$110", "$99"]), ("3X", LCOL, ["$100", "$130", "$91"]))
    for r_, (lab, col, vals) in enumerate(rows):
        y_ = 660 + r_ * 220
        p0 = back(prog(t, s0 + 0.15 + r_ * 0.25, 0.3))
        if p0 <= 0:
            continue
        text(ctx, lab, 140, y_ + 20, 60, col, p0, HEAD, True, "center", outline=8, ocol=C["ink"])
        for j, v in enumerate(vals):
            pj = back(prog(t, s0 + 0.3 + r_ * 0.25 + j * 0.35, 0.3))
            if pj <= 0:
                continue
            x_ = 340 + j * 260
            colv = C["white"] if j < 2 else (REDC if v != "$100" else C["white"])
            ctx.save(); ctx.translate(x_, y_); ctx.scale(pj, pj)
            card(ctx, -110, -60, 220, 120, (0x10, 0x14, 0x22), 1, 16, border=col)
            text(ctx, v, 0, 26, 64, colv, 1, HEAD, True, "center")
            ctx.restore()
    if t > T["eats"] - 0.15:
        tag(ctx, 540, 1100, "3X LOST 9%. THE S&P LOST 1%.", REDC, back(prog(t, T["eats"] - 0.15, 0.3)), 40, 0.02, C["white"])
    bunting(ctx, "THE LEAK", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "lab" if False else "tophat", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"2X FUND: {money(Q_TWO_V)} · 3X LOW: {money(Q_LOW)} (MAR 2009) · SIMULATED"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 EACH · 2005-2024 · DIVIDENDS + FEES IN", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "PLAIN S&P", money(Q_ONE_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "3X FUND", money(Q_THREE_V), LCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["3X WON."], W / 2, 450, T["Verd"] - 0.05, t, STAMP_GR, 640, 96, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["IF YOU SURVIVED", "A 92% LOSS."], W / 2, 700, T["big"] - 0.1, t, C["red"], 820, 72, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 880); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -46, 600, 92, C["red"], 1, 46)
        text(ctx, "FOLLOW for case #57", 0, 16, 44, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2007": s_y2007, "crash": s_crash, "comeback": s_comeback, "covid": s_covid,
            "remember": s_remember, "payoff": s_payoff, "decay": s_decay, "score": s_score, "verdict": s_verdict, "loop": s_loop}


# ================================================================ #57 overrides (yield-curve inversion: the recession alarm)
LCOL = (0xFF, 0x7A, 0x2E)      # ALARM RULE (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
XE1 = di("2009-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #57", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.25 * a)
            j = k
        j += 1
    for si in Q_SELL:
        if s0_ <= si <= up:
            xs_ = sx_of(si, s0_, xe, RBOX)
            rect(ctx, xs_ - 3, by - 14, 6, 26, REDC, a)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
    text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 6, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    for k, (lab, col) in enumerate((("BUY & HOLD", HCOL), ("ALARM RULE", LCOL))):
        rect(ctx, bx + 20, by + 22 + k * 30, 26, 10, col)
        text(ctx, lab, bx + 55, by + 32 + k * 30, 22, col, 1, MONO, True, "left")


def curve_icon(ctx, cx, cy, s, inverted, col, t, a=1.0):
    """schematic yield curve: rates (y) vs maturity (x). Normal = rising, inverted = falling. No numbers."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.new_path()
    for k in range(41):
        u = k / 40
        yv = (1 - math.exp(-4 * u)) * 160
        yy = (-yv + 80) if not inverted else (yv - 80)
        yy += math.sin(t * 3 + u * 6) * 4
        x_ = -200 + 400 * u
        ctx.line_to(x_, yy) if k else ctx.move_to(x_, yy)
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(26); ctx.stroke_preserve()
    ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def bell(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.sin(t * 18) * 0.18); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-70, 50); ctx.curve_to(-70, -60, -40, -90, 0, -90); ctx.curve_to(40, -90, 70, -60, 70, 50)
    ctx.line_to(90, 70); ctx.line_to(-90, 70); ctx.close_path()
    ctx.set_source_rgba(*rgba(REDC, a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 86, 18, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill()
    for sg in (-1, 1):
        for r in (110, 140):
            ctx.new_path(); ctx.arc(0, -10, r, -math.pi / 2 + sg * 0.5 - 0.25, -math.pi / 2 + sg * 0.5 + 0.25)
            ctx.set_source_rgba(*rgba(GOLD, a * (0.5 + 0.5 * math.sin(t * 12)))); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x0A, 0x22), (0x06, 0x02, 0x08))
    god_rays(ctx, W / 2, 470, t, 0.08, REDC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 290); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "YIELD CURVE:", 0, 0, 130, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 450); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "UPSIDE DOWN", 0, 0, 130, REDC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 720); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "2+ YEARS", 0, 0, 230, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.9:
        tag(ctx, 540, 870, "2-YEAR YIELD ABOVE 10-YEAR · JUL 2022 - AUG 2024", C["cream"], back(prog(tl, 0.9, 0.3)), 26, -0.03)


def prop_curve(ctx, x, y, px, t):
    ctx.save(); ctx.translate(x + 150, y - 140); ctx.rotate(-0.1 + 0.08 * math.sin(t * 4))
    card(ctx, -80, -60, 160, 120, C["cream"], 1, 14, border=C["ink"])
    curve_icon(ctx, 0, 0, 0.32, True, REDC, t)
    ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e, prop=prop_curve)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "night", lambda e: "shock", prop=prop_curve)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2005-06-30")), (SC["race"], di("2005-12-01")), (SC["y2006"], di("2005-12-28"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.38 * sh, 1 - 0.38 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["ignore"] - 0.25, "SELL ON THE ALARM", "IGNORE IT", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["One"] - 0.1, 0.35))
    if q > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q * 0.78, 1e-3), max(q * 0.78, 1e-3))
        evidence(ctx, 0, 0, t, 1, "ONE ALL-CLEAR SIGNAL", "??? 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2006-01-03"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, SC["rule"] + 0.02, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "THE RULE · 10-YEAR MINUS 2-YEAR TREASURY YIELD", GOLD, back(prog(t, s0 + 0.05, 0.3)), 28, -0.03, C["ink"])
    for kk, (lab, sub, col, x, tt, inv) in enumerate((("INVERTED", "SELL", REDC, 300, T["Short"], True), ("NORMAL AGAIN", "BUY", GRNC, 780, T["Flip"], False))):
        pk = back(prog(t, tt - 0.15, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 760); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -220, -190, 440, 380, (0x10, 0x14, 0x22), 1, 22, border=col)
        text(ctx, lab, 0, -130, fit(ctx, lab, 56, 400), col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
        curve_icon(ctx, 0, -10, 0.8, inv, col, t)
        text(ctx, "SHORT", -150, 90, 24, C["grey"], 1, MONO, True, "center"); text(ctx, "LONG", 150, 90, 24, C["grey"], 1, MONO, True, "center")
        ctx.restore()
        if (kk == 0 and t > T["sell"] - 0.1) or (kk == 1 and t > T["buyr"] - 0.1):
            stamp_box(ctx, [sub], x, 1010, (T["sell"] if kk == 0 else T["buyr"]) - 0.1, t, REDC if kk == 0 else STAMP_GR, 260, 60, -0.05 if kk == 0 else 0.05)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_alarm(ctx, t, s0, s1):
    bg_fill(ctx, (0x30, 0x08, 0x10), (0x08, 0x02, 0x04))
    god_rays(ctx, W / 2, 700, t, 0.07, REDC, 12, 1300)
    bell(ctx, 540, 760, 1.4 * back(prog(t, s0 + 0.05, 0.35)) + 1e-3, t)
    big_title(ctx, "THE RECESSION", W / 2, 470, 120, C["white"], back(prog(t, T["recess0"] - 0.2, 0.35)), 980, -0.03, 14)
    big_title(ctx, "ALARM", W / 2, 1030, 170, REDC, back(prog(t, T["recess0"] + 0.1, 0.35)), 980, 0.03, 16)
    bunting(ctx, "WALL STREET SAYS", t, s0, [C["red"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_race(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1E, 0x2E), (0x02, 0x05, 0x0A))
    up = race_idx(t, [(s0, di("2005-06-30")), (s1, di("2005-12-28"))])
    race_chart(ctx, t, up, XE1, curtain=di("2006-01-03"))
    tag(ctx, 540, 470, "$10,000 · SPY 2005-2024 · 0.05% FEES", GOLD, back(prog(t, T["ten"] - 0.1, 0.3)), 36, -0.03, C["ink"])
    bunting(ctx, "THE RACE", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_y2006(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    up = race_idx(t, [(s0 + 0.05, di("2005-12-28")), (T["Ten"] + 0.3, di("2007-05-31"))])
    race_chart(ctx, t, up, XE1, curtain=di("2007-06-01"))
    if t > T["six"] - 0.15:
        bell(ctx, 900, 520, 0.45, t)
    ts = [T["s1"], T["b1"], T["s2"], T["b2"]]
    for k in range(10):
        tt = ts[k] if k < 4 else T["b2"] + 0.12 * (k - 3)
        p = back(prog(t, tt - 0.1, 0.3))
        if p <= 0:
            continue
        x = 115 + k * 94; out_ = k % 2 == 0
        ctx.save(); ctx.translate(x, 1095); ctx.rotate(0.06 * math.sin(t * 8 + k)); ctx.scale(p, p)
        card(ctx, -40, -32, 80, 64, REDC if out_ else GRNC, 1, 10, border=C["ink"])
        text(ctx, "SELL" if out_ else "BUY", 0, 12, 28, C["white"] if out_ else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["Ten"] - 0.12 and t < T["And"] - 0.1:
        tag(ctx, 540, 470, f"{_R['sells_0607']} SELLS · DEC 2005 - JUN 2007", GOLD, back(prog(t, T["Ten"] - 0.12, 0.3)), 38, -0.03, C["ink"])
    if t > T["And"] - 0.1:
        tag(ctx, 540, 470, "RECESSION: DEC 2007 - JUN 2009 (NBER)", REDC, back(prog(t, T["And"] - 0.1, 0.3)), 34, -0.03, C["white"])
    bunting(ctx, "2006", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "shock" if e != "talk" else e)


def raw_zoom(ctx, t, i0, i1, up, box, band=None, marks=(), labels=()):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.93, float(RAWC[i0:i1 + 1].max()) * 1.05
    up = max(i0 + 2, min(up, i1))
    if band is not None and up > band[0]:
        xa = sx_of(band[0], i0, i1, box); xb = sx_of(min(up, band[1]), i0, i1, box)
        rect(ctx, xa, by, xb - xa, bh, CASHC, 0.22)
        if xb - xa > 220:
            text(ctx, "IN CASH", (xa + xb) / 2, by + 40, 30, CASHC, 0.9, MONO, True, "center")
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    for mi, px_, lab, col, tt, dx, dy, ink in marks:
        if up >= mi and t > tt - 0.15:
            sx = sx_of(mi, i0, i1, box); sy = by + bh - (px_ - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            tag(ctx, sx + dx, sy + dy, lab, col, back(prog(t, tt - 0.15, 0.3)), 26, 0.0, ink)


def s_y2022(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2022-01-03"), di("2024-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2022-03-31")), (T["sells22"], Q_S22), (T["forty"] + 0.3, Q_B24 + 30)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(Q_S22, Q_B24),
             marks=((Q_S22, RAWO[Q_S22], f"SOLD JUL 2022 · ${RAWO[Q_S22]:.0f}", REDC, T["sells22"], 40, 80, C["white"]),
                    (Q_B24, RAWO[Q_B24], f"BACK AUG 2024 · ${RAWO[Q_B24]:.0f}", GRNC, T["forty"], -190, -70, C["ink"])),
             labels=(("2022", "2022-01-14"), ("2023", "2023-01-13"), ("2024", "2024-01-12")))
    tag(ctx, 540, 470, "2022 · THE CURVE INVERTS AGAIN", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["forty"] - 0.12:
        pk = back(prog(t, T["forty"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"SPY WITHOUT HIM: +{Q_RAW22 * 100:.0f}% (PRICE)"
        text(ctx, s_, 0, 26, fit(ctx, s_, 62, 720), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2022-2024", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t > T["sits"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x16, 0x2A), (0x02, 0x04, 0x08))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    big_title(ctx, "THAT", W / 2, 560, 150, C["white"], back(prog(t, s0 + 0.05, 0.35)), 980, -0.03, 14)
    big_title(ctx, "ALL-CLEAR...", W / 2, 750, 170, GRNC, back(prog(t, T["allclear2"] - 0.1, 0.35)), 980, 0.02, 14)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    i0, i1 = di("2006-06-01"), di("2009-06-30")
    up = race_idx(t, [(s0 + 0.05, di("2007-03-30")), (T["buys"], Q_B07), (T["top"] + 0.2, Q_TOP + 5)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360),
             marks=((Q_B07, RAWO[Q_B07], f"BUY JUN 11, 2007 · ${RAWO[Q_B07]:.0f}", GRNC, T["buys"], -60, 90, C["ink"]),
                    (Q_TOP, RAWC[Q_TOP], "THE TOP · OCT 9, 2007", GOLD, T["top"], 60, -60, C["ink"])),
             labels=(("2007", "2007-01-12"), ("2008", "2008-01-14"), ("2009", "2009-01-14")))
    tag(ctx, 540, 470, "JUNE 2007 · THE CURVE FLIPS BACK", GRNC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["Four"] - 0.12:
        tag(ctx, 540, 1095, f"{_R['months_before_top']:.0f} MONTHS BEFORE THE TOP", GOLD, back(prog(t, T["Four"] - 0.12, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "2007", t, s0, [GRNC, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "party" if t < T["top"] else "grad", lambda e: "smug" if (e != "talk" and t < T["top"]) else ("shock" if e != "talk" else e))


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-06-29")), (T["f55"] + 0.3, Q_LOW09)])
    race_chart(ctx, t, up, XE1, curtain=Q_LOW09 + 1)
    if t > T["f55"] - 0.12:
        tag(ctx, 540, 1095, f"WORST DROP: ALARM {_R['mdd'] * 100:.0f}% · HOLD {_R['mdd_bh'] * 100:.0f}%", REDC, back(prog(t, T["f55"] - 0.12, 0.3)), 38, 0.02, C["white"])
    if t > T["Same"] - 0.12:
        tag(ctx, 540, 470, "SAME AS DOING NOTHING", GOLD, back(prog(t, T["Same"] - 0.12, 0.3)), 46, -0.03, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc = _R["scan"]
        s_ = f"CONFIRM 5 DAYS: {money(sc['5'])} · 1 MONTH: {money(sc['21'])} · 3 MONTHS: {money(sc['63'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['sells']} SELLS · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "ALARM RULE", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["RIGHT ABOUT", "THE RECESSION."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 820, 72, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["WRONG ABOUT", "THE MONEY."], W / 2, 720, T["big"] - 0.1, t, C["red"], 820, 72, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #58", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "alarm": s_alarm, "race": s_race, "y2006": s_y2006, "y2022": s_y2022,
            "remember": s_remember, "payoff": s_payoff, "crash": s_crash, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #58 overrides (worst November since 2008 -> skip the next month?)
LCOL = (0xFF, 0x7A, 0x2E)      # SKIPPER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
XE1 = di("2009-12-31"); XE2 = di("2019-06-28"); XE3 = di("2020-12-31")
MON3 = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #58", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.28 * a)
            j = k
        j += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 6, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + bw - 300, by + bh - 70, 26, 10, HCOL); text(ctx, "BUY & HOLD", bx + bw - 265, by + bh - 60, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + bw - 300, by + bh - 40, 26, 10, LCOL); text(ctx, "SKIPPER", bx + bw - 265, by + bh - 30, 22, LCOL, 1, MONO, True, "left")


def month_page(ctx, cx, cy, s, mon, pct, col, a=1.0, rot=-0.06, stamp_txt=None, stamp_col=None):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -150, -160, 300, 320, C["white"], a, 16, border=C["ink"])
    rect(ctx, -150, -160, 300, 80, col, a)
    text(ctx, mon, 0, -105, 46, C["white"] if col != GOLD else C["ink"], a, HEAD, True, "center")
    text(ctx, pct, 0, 70, fit(ctx, pct, 110, 270), col if col != GOLD else C["ink"], a, HEAD, True, "center")
    if stamp_txt:
        ctx.save(); ctx.translate(0, 120); ctx.rotate(-0.15)
        rrect(ctx, -120, -30, 240, 60, 10); ctx.set_source_rgba(*rgba(stamp_col, a)); ctx.set_line_width(7); ctx.stroke()
        text(ctx, stamp_txt, 0, 16, fit(ctx, stamp_txt, 40, 220), stamp_col, a, HEAD, True, "center")
        ctx.restore()
    ctx.restore()


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SPRING MONTH", hidden="??? 20?? · +??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2E, 0x08, 0x12), (0x06, 0x02, 0x04))
    god_rays(ctx, W / 2, 470, t, 0.08, REDC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 430); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "31", 0, 0, 380, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 650); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "MONTHS", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "THIS BAD", 0, 0, 150, REDC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.9:
        tag(ctx, 540, 960, "SPY MONTHS DOWN 3.7%+ · 2005-2024", C["cream"], back(prog(tl, 0.9, 0.3)), 28, -0.03)


def prop_month(ctx, x, y, px, t):
    ctx.save(); ctx.translate(x + 190, y - 190); ctx.rotate(-0.1 + 0.08 * math.sin(t * 4))
    month_page(ctx, 0, 0, 0.75, "NOV", "-3.7%", REDC, 1, 0)
    ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "none", lambda e: "shock" if e != "talk" else e, prop=prop_month)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "none", lambda e: "shock", prop=prop_month)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["rule"], di("2006-12-29")), (SC["y2008"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Nov"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Skip"] - 0.1, T["stay"] - 0.3, "SKIP NEXT MONTH", "STAY PUT", 420, T["B"] + 0.3)
    ctx.restore()
    q = back(prog(t, T["Nov"] - 0.1, 0.35)); q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q > 0 and q2 <= 0:
        month_page(ctx, 300, 560, 0.62 * q + 1e-3, "NOV 2026", "-3.7%", REDC, 1, -0.06 + 0.02 * math.sin(t * 3))
        if t > T["worst"] - 0.12:
            pk = back(prog(t, T["worst"] - 0.12, 0.35))
            ctx.save(); ctx.translate(730, 540); ctx.rotate(0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -230, -80, 460, 160, (0x10, 0x10, 0x16), 1, 18, border=REDC)
            text(ctx, "WORST NOVEMBER", 0, -18, 40, C["white"], 1, HEAD, True, "center")
            text(ctx, "SINCE 2008?", 0, 44, 52, REDC, 1, HEAD, True, "center")
            ctx.restore()
        tag(ctx, 540, 700, "S&P 500 · OCT 30 7,580 -> NOV 27 7,297 · 1 DAY LEFT", C["cream"], q, 24, 0.0)
    if q2 > 0:
        ctx.save(); ctx.translate(540, 540); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 150); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2008-01-02"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "$10,000 · SPY 2005-2024 · 0.05% FEES", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    items = (("BAD MONTH", "-3.7%+", REDC, 200, T["rule"] + 0.2, "SELL"), ("NEXT MONTH", "CASH", CASHC, 540, T["sit"] - 0.2, "SKIP"),
             ("MONTH AFTER", "BACK IN", GRNC, 880, T["buy"] - 0.2, "BUY"))
    for kk, (top, big, col, x, tt, st) in enumerate(items):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 760); ctx.rotate((-0.05, 0.0, 0.05)[kk] + 0.02 * math.sin(t * 3 + kk)); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -150, -170, 300, 340, C["white"], 1, 16, border=C["ink"])
        rect(ctx, -150, -170, 300, 80, col, 1)
        text(ctx, top, 0, -115, fit(ctx, top, 40, 280), C["white"] if kk != 1 else C["ink"], 1, HEAD, True, "center")
        text(ctx, big, 0, 40, fit(ctx, big, 92, 270), col if kk != 1 else (0xC0, 0x70, 0x00), 1, HEAD, True, "center")
        ctx.restore()
        if kk < 2 and t > (T["sit"] if kk == 0 else T["buy"]) - 0.2:
            arrow_x = x + 170
            text(ctx, ">", arrow_x, 790, 80, GOLD, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
    for kk, (st, col, x, tt) in enumerate((("SELL", REDC, 200, T["sell"]), ("SKIP", (0xD0, 0x50, 0x00), 540, T["sit"]), ("BUY", STAMP_GR, 880, T["buy"]))):
        if t > tt - 0.1:
            stamp_box(ctx, [st], x, 1010, tt - 0.1, t, col, 240, 60, (-0.05, 0.03, 0.05)[kk])
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    if t < T["stays"] - 0.1:
        up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["October"], Q_S08), (T["crash"] + 0.3, di("2009-03-09"))])
        race_chart(ctx, t, up, XE1, curtain=di("2009-03-10"))
    else:
        up = race_idx(t, [(T["stays"] - 0.1, di("2009-03-09")), (T["decade"] + 0.5, Q_LEAD1)])
        race_chart(ctx, t, up, XE2, curtain=Q_LEAD1 + 1, years=(2005, 2009, 2013, 2017))
    if t > T["October"] - 0.12 and t < T["stays"] - 0.1:
        tag(ctx, 540, 1095, f"OCT 2008: SPY {OCT08 * 100:.1f}% · HE WAS IN CASH", REDC, back(prog(t, T["October"] - 0.12, 0.3)), 36, 0.02, C["white"])
    if t > T["stays"] - 0.12:
        tag(ctx, 540, 1095, "IN FRONT: FEB 2008 - JAN 2019", GOLD, back(prog(t, T["stays"] - 0.12, 0.3)), 44, 0.02, C["ink"])
    tag(ctx, 540, 470, "THE RACE", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire" if t < T["stays"] else "race", lambda e: e, prop=prop_flag if t > T["stays"] else None)


def s_coin(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x10, 0x2A), (0x03, 0x03, 0x0A))
    tag(ctx, 540, 470, "AFTER EACH -3.7% MONTH · THE NEXT MONTH", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 30, -0.03, C["ink"])
    t_a, t_b = T["t31"], T["sixteen"]
    for k, (m, r, nx) in enumerate(BADM):
        col_, row_ = k % 8, k // 8
        x = 120 + col_ * 120; y = 580 + row_ * 115
        p = back(prog(t, s0 + 0.05 + k * 0.03, 0.3))
        if p <= 0:
            continue
        reveal = t > t_a + (t_b - t_a) * k / 31
        col = (GRNC if nx > 0 else REDC) if reveal else (0x30, 0x36, 0x40)
        ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
        card(ctx, -52, -46, 104, 92, col, 1, 12, border=C["ink"])
        yy, mm = m.split("-")
        text(ctx, MON3[int(mm) - 1], 0, -6, 28, C["ink"] if reveal else C["white"], 1, HEAD, True, "center")
        text(ctx, yy, 0, 30, 24, C["ink"] if reveal else C["grey"], 1, MONO, True, "center")
        ctx.restore()
    if t > T["sixteen"] - 0.1:
        pk = back(prog(t, T["sixteen"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -58, 800, 116, (0x08, 0x08, 0x10), 1, 20, border=GOLD)
        text(ctx, "UP 16", -190, 22, 70, GRNC, 1, HEAD, True, "center"); text(ctx, "·", 0, 22, 70, C["white"], 1, HEAD, True, "center")
        text(ctx, "DOWN 15", 200, 22, 70, REDC, 1, HEAD, True, "center")
        ctx.restore()
    if t > T["coin"] - 0.15:
        pc = back(prog(t, T["coin"] - 0.15, 0.3))
        ctx.save(); ctx.translate(540, 760 - 120 * math.sin(clamp((t - T["coin"]) / 0.9) * math.pi)); ctx.scale(max(pc, 1e-3) * abs(math.cos(t * 9)) + 0.05, max(pc, 1e-3))
        coin(ctx, 0, 0, 130, t); ctx.restore()
    bunting(ctx, "THE ODD PART", t, s0, [GOLD, C["ink"], GRNC, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["flip"]) else e, prop=prop_coin)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x18), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT SPRING", W / 2, 520, 140, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "MONTH...", W / 2, 690, 150, GRNC, back(prog(t, T["spring2"] - 0.1, 0.35)), 980, 0.02, 14)
    month_page(ctx, 540, 960, 0.7 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "??? 20??", "+??%", GOLD, 1, -0.06 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x20, 0x0A, 0x14), (0x06, 0x02, 0x04))
    i0, i1 = di("2020-01-02"), di("2020-06-30")
    up = race_idx(t, [(s0 + 0.05, di("2020-02-28")), (T["dodging"], di("2020-03-23")), (T["crash2"] + 0.3, di("2020-03-31")),
                      (T["April"] + 0.3, di("2020-04-30")), (s1, di("2020-05-08"))])
    raw_zoom(ctx, t, i0, i1, up, (130, 760, 820, 300), band=(Q_S20, Q_B20),
             marks=((Q_S20, RAWO[Q_S20], "SOLD MAR 2", REDC, T["skips1"], 60, -60, C["white"]),),
             labels=(("JAN", "2020-01-15"), ("FEB", "2020-02-14"), ("MAR", "2020-03-16"), ("APR", "2020-04-15"), ("MAY", "2020-05-15"), ("JUN", "2020-06-15")))
    pages = (("FEB", FEB20, T["ugly"], None, None), ("MAR", MAR20, T["March"], "SKIPPED", STAMP_GR), ("APR", None, T["April"], "SKIPPED", REDC))
    for k, (mn, rr, tt, st, sc_) in enumerate(pages):
        pk = back(prog(t, tt - 0.15, 0.35))
        if pk <= 0:
            continue
        lab = f"{rr * 100:.1f}%" if rr is not None else "?"
        col = REDC if rr is not None and rr < 0 else GOLD
        month_page(ctx, 230 + k * 310, 560, 0.62 * pk + 1e-3, mn + " 2020", lab, col, 1, (-0.06, 0.0, 0.06)[k],
                   st if (st and t > tt + 0.3) else None, sc_)
    tag(ctx, 540, 1150, "SPY PRICE 2020 · ORANGE = IN CASH", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 28, 0.0, C["ink"])
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "race" if t < T["March2"] else "night", lambda e: "smug" if (e != "talk" and t < T["March2"]) else e)


def s_april(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    god_rays(ctx, W / 2, 900, t, 0.06, GRNC, 12, 1300)
    x0 = di("2018-06-01")
    up = race_idx(t, [(s0 + 0.05, di("2020-04-01")), (T["He"], di("2020-04-30")), (T["Never"] + 0.6, di("2020-12-31"))])
    race_chart(ctx, t, up, XE3, curtain=di("2021-01-04") if False else None, years=(2019, 2020), x0=x0)
    if t > T["best"] - 0.12:
        pk = back(prog(t, T["best"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 480); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -66, 840, 132, GRNC, 1, 22, border=C["ink"])
        s_ = f"APRIL 2020: +{APR20 * 100:.1f}%"
        text(ctx, s_, 0, -2, fit(ctx, s_, 70, 780), C["ink"], 1, HEAD, True, "center")
        text(ctx, "BEST SPY MONTH 2005-2024", 0, 44, 30, C["ink"], 1, MONO, True, "center")
        ctx.restore()
    if t > T["Never"] - 0.12:
        tag(ctx, 540, 1095, "LAST DAY IN FRONT: APR 7, 2020", REDC, back(prog(t, T["Never"] - 0.12, 0.3)), 42, 0.02, C["white"])
    bunting(ctx, "APRIL 2020", t, s0, [GRNC, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc = _R["scan"]
        s_ = f"-3% LINE: {money(sc['-0.03'])} · -5%: {money(sc['-0.05'])} · NO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['sells']} SELLS · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE SKIPPER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["A BAD MONTH"], W / 2, 450, T["Verd"] - 0.05, t, C["red"], 820, 80, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["SAYS NOTHING", "ABOUT THE NEXT."], W / 2, 690, T["big"] - 0.1, t, STAMP_GR, 860, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #59", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "coin": s_coin, "remember": s_remember,
            "y2020": s_y2020, "april": s_april, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #59 overrides (bullish engulfing: buy the candle, sell a week later)
LCOL = (0x22, 0xE5, 0x8B)      # CANDLE (green)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
XE1 = di("2009-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #59", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ticks=None, show_bh=True):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    if ticks:
        for k in ticks:
            if s0_ <= TB[k] <= up:
                xs_ = sx_of(TB[k], s0_, xe, RBOX)
                rect(ctx, xs_ - 3, by - 14, 6, 26, GRNC if TRET[k] > 0 else REDC, a)
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]) if show_bh else 0, np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    if show_bh:
        xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
        poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True)
    poly(ctx, xs2, ys2, LCOL, 6, 1, glow=True)
    if show_bh:
        off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
        mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    if show_bh:
        rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "BUY & HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "THE CANDLE", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")
    return vmin, vmax


def evidence(ctx, cx, cy, t, a=1.0, label="ONE WEEK IN AUGUST", hidden="AUG ??, 20?? · -??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def engulf_pair(ctx, cx, cy, s, t, pr, pg, a=1.0):
    """schematic: small red candle, then a big green candle that swallows it (pg grows 0..1)"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    if pr > 0:
        ctx.save(); ctx.translate(-120, 0); ctx.scale(max(pr, 1e-3), max(pr, 1e-3))
        rect(ctx, -5, -150, 10, 300, C["white"], 0.9 * a)
        card(ctx, -50, -100, 100, 200, REDC, a, 8, shadow=False, border=C["ink"])
        ctx.restore()
    if pg > 0:
        hh = 150 + 120 * ease(pg)
        ctx.save(); ctx.translate(120, 0)
        rect(ctx, -6, -hh - 60, 12, 2 * hh + 120, C["white"], 0.9 * a)
        card(ctx, -75, -hh, 150, 2 * hh, GRNC, a, 10, shadow=False, border=C["ink"])
        ctx.restore()
        if pg >= 1:
            for yy in (-100, 100):
                rect(ctx, -170, yy - 2, 380, 4, GOLD, 0.6 * a * (0.6 + 0.4 * math.sin(t * 8)))
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x24, 0x18), (0x01, 0x06, 0x04))
    god_rays(ctx, W / 2, 470, t, 0.08, GRNC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 420); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "153", 0, 0, 340, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 620); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "BUY CANDLES", 0, 0, 140, GRNC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 800); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "TRUST THEM?", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.9:
        tag(ctx, 540, 940, "BULLISH ENGULFING · SPY 2005-2024", C["cream"], back(prog(tl, 0.9, 0.3)), 28, -0.03)


def prop_engulf(ctx, x, y, px, t):
    ctx.save(); ctx.translate(x + 170, y - 170); ctx.rotate(-0.08 + 0.06 * math.sin(t * 4))
    card(ctx, -110, -130, 220, 260, C["cream"], 1, 16, border=C["ink"])
    engulf_pair(ctx, 0, 0, 0.38, t, 1, 1)
    ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_engulf)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_engulf)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["candle"], di("2006-06-30")), (SC["y2008"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.1, T["just"] - 0.3, "FOLLOW THE CANDLE", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2008-01-02"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_candle(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    pr = back(prog(t, s0 + 0.1, 0.35)); pg = prog(t, T["green"] - 0.1, T["swallows"] + 0.4 - T["green"])
    engulf_pair(ctx, 540, 800, 1.3, t, pr, pg)
    if t > T["red"] - 0.1:
        tag(ctx, 380, 1090, "RED DAY", REDC, back(prog(t, T["red"] - 0.1, 0.3)), 40, -0.04, C["white"])
    if t > T["green"] - 0.1:
        tag(ctx, 720, 1090, "GREEN DAY SWALLOWS IT", GRNC, back(prog(t, T["swallows"] - 0.1, 0.3)), 34, 0.04, C["ink"])
    big_title(ctx, "BULLISH ENGULFING", W / 2, 480, 120, GOLD, back(prog(t, T["bullish"] - 0.15, 0.35)), 980, -0.03, 14)
    bunting(ctx, "THE CANDLE", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x1C, 0x30), (0x03, 0x05, 0x0A))
    tag(ctx, 540, 470, "$10,000 · SPY 2005-2024 · 0.05% FEES", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    days = ["SIGNAL", "DAY 1", "2", "3", "4", "5", "DAY 6"]
    for k, dname in enumerate(days):
        p = back(prog(t, s0 + 0.1 + k * 0.08, 0.3))
        if p <= 0:
            continue
        x = 110 + k * 143
        col = GRNC if k == 0 else ((0x2A, 0x6B, 0x4B) if 1 <= k <= 5 and t > T["buy"] else (0x30, 0x36, 0x40))
        ctx.save(); ctx.translate(x, 700); ctx.scale(p, p)
        card(ctx, -62, -60, 124, 120, col, 1, 12, border=C["ink"])
        text(ctx, dname, 0, 12, fit(ctx, dname, 34, 110), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["buy"] - 0.1:
        stamp_box(ctx, ["BUY AT THE OPEN"], 330, 900, T["buy"] - 0.1, t, STAMP_GR, 420, 48, -0.05)
    if t > T["sell"] - 0.1:
        stamp_box(ctx, ["SELL AT THE OPEN"], 760, 1030, T["sell"] - 0.1, t, C["red"], 420, 48, 0.05)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["Most"] + 0.4, di("2009-01-02"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-01-05"), ticks=T08 if t > T["nine"] - 0.1 else None)
    if t > T["nine"] - 0.12:
        tag(ctx, 540, 470, "2008: 9 CANDLE TRADES", GOLD, back(prog(t, T["nine"] - 0.12, 0.3)), 44, -0.03, C["ink"])
    if t > T["Most"] - 0.12:
        tag(ctx, 540, 1095, "7 LOST · 2 WON", REDC, back(prog(t, T["Most"] - 0.12, 0.3)), 48, 0.02, C["white"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["Most"]) else e)


def s_trades(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x10, 0x2A), (0x03, 0x03, 0x0A))
    tag(ctx, 540, 470, f"{_R['trades']} TRADES · 2005-2024", C["cream"], back(prog(t, T["t138"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    ta, tb_ = T["t138"], T["fewer"] + 0.3
    for k in range(138):
        col_, row_ = k % 14, k // 14
        x = 105 + col_ * 67; y = 570 + row_ * 52
        p = back(prog(t, s0 + 0.05 + k * 0.006, 0.25))
        if p <= 0:
            continue
        rev = t > ta + (tb_ - ta) * k / 138
        col = (GRNC if TRET[k] > 0 else REDC) if rev else (0x30, 0x36, 0x40)
        ctx.new_path(); ctx.arc(x, y, 21 * p, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
    if t > T["fewer"] - 0.1:
        nw = sum(1 for r in TRET if r > 0)
        pk = back(prog(t, T["fewer"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -58, 800, 116, (0x08, 0x08, 0x10), 1, 20, border=GOLD)
        text(ctx, f"WON {nw}", -190, 22, 70, GRNC, 1, HEAD, True, "center"); text(ctx, "·", 0, 22, 70, C["white"], 1, HEAD, True, "center")
        text(ctx, f"LOST {138 - nw}", 200, 22, 70, REDC, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "20 YEARS", t, s0, [GOLD, C["ink"], GRNC, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x16, 0x06), (0x08, 0x04, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT WEEK", W / 2, 540, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "IN AUGUST...", W / 2, 720, 150, GOLD, back(prog(t, T["Now"] + 0.6, 0.35)), 980, 0.02, 14)
    cal_page(ctx, 540, 990, 0.75 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "AUG 20??", "?", 1, -0.06 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_aug(ctx, t, s0, s1):
    bg_fill(ctx, (0x20, 0x0A, 0x14), (0x06, 0x02, 0x04))
    i0, i1 = di("2015-08-03"), di("2015-08-31")
    k = clamp((t - s0) / max(0.1, (T["sells"] + 0.3 - s0))) * (Q_SELL15 - i0) / (i1 - i0)
    if t > T["Ten"]:
        k = (Q_SELL15 - i0 + (i1 - Q_SELL15) * clamp((t - T["Ten"]) / 1.5)) / (i1 - i0)
    cz_chart(ctx, (130, 600, 820, 380), i0, i1, k, t, 1,
             labels=(("AUG 3", "2015-08-03"), ("AUG 14", "2015-08-14"), ("AUG 24", "2015-08-24"), ("AUG 31", "2015-08-31")),
             marks=((Q_SIG, CL[Q_SIG], "THE CANDLE", GOLD, 90, T["Friday"]), (Q_BUY, OP[Q_BUY], "BUY", GRNC, -70, T["Monday"]),
                    (Q_SELL15, OP[Q_SELL15], "SELL", REDC, 80, T["sells"])), hl=Q_SIG if t > T["Friday"] else None)
    tag(ctx, 540, 470, "AUGUST 2015 · SPY DAILY CANDLES", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    if t > T["Ten"] - 0.12:
        pk = back(prog(t, T["Ten"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -60, 800, 120, REDC, 1, 22, border=C["ink"])
        s_ = f"{(RAWO[Q_SELL15] / RAWO[Q_BUY] - 1) * 100:.1f}% IN ONE WEEK"
        text(ctx, s_, 0, 24, fit(ctx, s_, 70, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "AUGUST 2015", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "shock" if (e != "talk" and t > T["sells"]) else e)


def s_peak(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1A, 0x2E), (0x02, 0x04, 0x08))
    up = race_idx(t, [(s0 + 0.05, di("2005-12-30")), (T["Never"] + 0.6, N - 1)])
    xe = N - 1
    vmin, vmax = race_chart(ctx, t, up, xe, years=(2005, 2010, 2015, 2020, 2024), show_bh=False)
    if t > T["peaked"] - 0.1:
        bx, by, bw, bh = RBOX
        px_ = sx_of(Q_PEAK, 0, xe, RBOX); py_ = by + bh - (SV[Q_PEAK] - vmin) / (vmax - vmin) * bh
        ctx.new_path(); ctx.arc(px_, py_, 16 + 4 * math.sin(t * 8), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
        tag(ctx, 540, 555, f"PEAK: {money(SV[Q_PEAK])} · SEP 2005", GOLD, back(prog(t, T["peaked"] - 0.1, 0.3)), 28, 0.0, C["ink"])
    if t > T["Never"] - 0.1:
        tag(ctx, 540, 1095, "NEVER ABOVE IT AGAIN", REDC, back(prog(t, T["Never"] - 0.1, 0.3)), 46, 0.02, C["white"])
    tag(ctx, 540, 470, "HIS ACCOUNT · 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "HIS ACCOUNT", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc = _R["scan"]
        s_ = f"HOLD 1 DAY: {money(sc['1'])} · 2 WEEKS: {money(sc['10'])} · 1 MONTH: {money(sc['21'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['trades']} TRADES · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE CANDLE", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["IT SWALLOWED", "THE RED DAY."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 820, 72, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["THEN HIS MONEY."], W / 2, 700, T["big"] - 0.1, t, C["red"], 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #60", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "candle": s_candle, "rule": s_rule, "y2008": s_y2008, "trades": s_trades,
            "remember": s_remember, "aug": s_aug, "peak": s_peak, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #60 overrides (Super Bowl indicator)
LCOL = (0xFF, 0x7A, 0x2E)      # SUPER BOWL RULE (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
NFCC = (0x2E, 0x7D, 0xF0); AFCC = (0xE0, 0x3A, 0x4A)
XE1 = di("2009-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #60", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.22 * a)
            j = k
        j += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 6, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "BUY & HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "SUPER BOWL RULE", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def football(ctx, cx, cy, s, t, rot=0.0, a=1.0):
    """generic brown football with white laces (no logos)"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-150, 0); ctx.curve_to(-90, -95, 90, -95, 150, 0); ctx.curve_to(90, 95, -90, 95, -150, 0); ctx.close_path()
    ctx.set_source_rgba(*rgba((0x8A, 0x4B, 0x22), a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(10); ctx.stroke()
    for sx in (-105, 105):
        rect(ctx, sx - 6, -38, 12, 76, C["white"], a)
    rect(ctx, -55, -6, 110, 12, C["white"], a)
    for k in range(5):
        rect(ctx, -40 + k * 20 - 3, -20, 6, 40, C["white"], a)
    ctx.restore()


def evidence(ctx, cx, cy, t, a=1.0, label="ONE UPSET", hidden="FEB ?, 20?? · ?? - ??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def conf_tile(ctx, cx, cy, s, year, conf, col, a=1.0, rot=0.0, sub=None):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -90, -80, 180, 160, col, a, 14, border=C["ink"])
    text(ctx, str(year), 0, -28, 34, C["white"], a, MONO, True, "center")
    text(ctx, conf, 0, 40, 62, C["white"], a, HEAD, True, "center", outline=6, ocol=C["ink"])
    if sub:
        text(ctx, sub, 0, 72, 22, C["white"], a, MONO, True, "center")
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0C, 0x2A, 0x14), (0x02, 0x08, 0x04))
    for k in range(7):                                   # yard lines
        rect(ctx, 0, 1000 + k * 140, W, 6, C["white"], 0.10)
    god_rays(ctx, W / 2, 470, t, 0.08, GOLD, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 400); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "20", 0, 0, 330, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 600); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "SUPER BOWLS", 0, 0, 140, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 780); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "STOCK SIGNAL?", 0, 0, 140, GRNC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.9:
        tag(ctx, 540, 920, "NFC WIN = BUY · SPY 2005-2024", C["cream"], back(prog(tl, 0.9, 0.3)), 28, -0.03)


def prop_ball(ctx, x, y, px, t):
    football(ctx, x + 150, y - 170 + math.sin(t * 5) * 10, 0.75, t, -0.5 + 0.2 * math.sin(t * 3))


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_ball)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_ball)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["legend"], di("2005-12-30")), (SC["y0507"], di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.1, T["just"] - 0.3, "FOLLOW THE GAME", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2008-02-01"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_legend(ctx, t, s0, s1):
    stadium(ctx, t)
    tag(ctx, 540, 470, "THE LEGEND", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    for kk, (conf, col, x, tt, up_, lab) in enumerate((("NFC WINS", NFCC, 290, T["NFC1"], True, "STOCKS UP"), ("AFC WINS", AFCC, 790, T["AFC1"], False, "STOCKS DOWN"))):
        pk = back(prog(t, tt - 0.15, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 740); ctx.rotate(-0.04 if kk == 0 else 0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -220, -190, 440, 380, (0x10, 0x14, 0x22), 1, 22, border=col)
        rect(ctx, -220, -190, 440, 90, col, 1)
        text(ctx, conf, 0, -125, 64, C["white"], 1, HEAD, True, "center", outline=6, ocol=C["ink"])
        if t > (T["rise"] if kk == 0 else T["fall"]) - 0.15:
            (arrow_up if up_ else arrow_down)(ctx, 0, 40, 1.0, GRNC if up_ else REDC)
            text(ctx, lab, 0, 165, 44, GRNC if up_ else REDC, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE LEGEND", t, s0, [NFCC, C["white"], AFCC, GOLD])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e, prop=prop_ball)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "$10,000 · SPY FEB 2005 - 2024 · 0.05% FEES", GOLD, back(prog(t, s0 + 0.05, 0.3)), 32, -0.03, C["ink"])
    for kk, (title, sub, col, y, tt) in enumerate((("NFC WINS", "BUY MONDAY'S OPEN", NFCC, 660, s0 + 0.1), ("AFC WINS", "SELL · SIT IN CASH", AFCC, 900, T["NFC2"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -90, 840, 180, col, 1, 22, border=C["ink"])
        text(ctx, title, -390, 18, 72, C["white"], 1, HEAD, True, "left", outline=6, ocol=C["ink"])
        text(ctx, sub, 390, 14, fit(ctx, sub, 44, 400), C["white"], 1, HEAD, True, "right")
        ctx.restore()
    if t > T["NFC2"]:
        tag(ctx, 540, 1060, "UNTIL THE NEXT SUPER BOWL", C["cream"], back(prog(t, T["NFC2"], 0.3)), 36, 0.02, C["ink"])
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y0507(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    up = race_idx(t, [(s0 + 0.05, 3), (T["afc_c"] + 0.3, di("2007-02-05")), (T["climbs"] + 0.4, di("2008-02-01"))])
    race_chart(ctx, t, up, XE1, curtain=di("2008-02-04"))
    for k, (yr, tt) in enumerate(((2005, T["afc_a"]), (2006, T["afc_b"]), (2007, T["afc_c"]))):
        pk = back(prog(t, tt - 0.12, 0.35))
        if pk > 0:
            conf_tile(ctx, 220 + k * 320, 1110, 0.85 * pk + 1e-3, yr, "AFC", AFCC, 1, (-0.05, 0.0, 0.05)[k], "IN CASH")
    if t > T["climbs"] - 0.12:
        tag(ctx, 540, 470, f"SPY FEB 2005 - FEB 2008: +{_R['r0507'] * 100:.0f}%", GRNC, back(prog(t, T["climbs"] - 0.12, 0.3)), 40, -0.03, C["ink"])
    else:
        tag(ctx, 540, 470, "THE RACE", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "2005-2007", t, s0, [AFCC, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t > T["sits"]) else e)


def s_tally(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x10, 0x2A), (0x03, 0x03, 0x0A))
    tag(ctx, 540, 470, "THE 12 AFC YEARS · SPY UNTIL THE NEXT GAME", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 28, -0.03, C["ink"])
    for k, r in enumerate(AFC_ROWS):
        p = back(prog(t, s0 + 0.1 + k * 0.08, 0.3))
        if p <= 0:
            continue
        rev = t > T["Stocks"] + (T["ten"] + 0.4 - T["Stocks"]) * k / 12
        col = (GRNC if r["r"] > 0 else REDC) if rev else AFCC
        sub = (f"{r['r'] * 100:+.0f}%" if rev else "AFC")
        x = 150 + (k % 4) * 260; y = 610 + (k // 4) * 160
        ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
        card(ctx, -115, -62, 230, 124, col, 1, 14, border=C["ink"])
        text(ctx, str(r["y"]), 0, -12, 34, C["white"], 1, MONO, True, "center")
        text(ctx, sub, 0, 42, 46, C["white"] if not rev or r["r"] < 0 else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["eight"] - 0.12:
        pk = back(prog(t, T["eight"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -58, 800, 116, (0x08, 0x08, 0x10), 1, 20, border=GOLD)
        text(ctx, "LEGEND RIGHT: 8 OF 20", 0, 24, 66, GOLD, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE TALLY", t, s0, [GOLD, C["ink"], GRNC, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["ten"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x18), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "UPSET...", W / 2, 700, 170, GOLD, back(prog(t, T["upset2"] - 0.1, 0.35)), 980, 0.02, 14)
    football(ctx, 540, 950, 1.0 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, t, -0.3 + 0.15 * math.sin(t * 3))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_game(ctx, t, s0, s1):
    stadium(ctx, t)
    pk = back(prog(t, s0 + 0.05, 0.35))
    ctx.save(); ctx.translate(540, 620); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
    card(ctx, -440, -170, 880, 340, (0x08, 0x0A, 0x10), 1, 22, border=GOLD)
    text(ctx, "SUPER BOWL · FEB 3, 2008", 0, -110, 36, GOLD, 1, MONO, True, "center")
    if t > T["Giants"] - 0.1:
        text(ctx, "GIANTS (NFC)", -200, -30, 46, C["white"], 1, HEAD, True, "center"); text(ctx, "17", -200, 100, 120, GRNC, 1, HEAD, True, "center")
    if t > T["unbeaten"] - 0.1:
        text(ctx, "PATRIOTS (AFC)", 200, -30, 46, C["white"], 1, HEAD, True, "center"); text(ctx, "14", 200, 100, 120, REDC, 1, HEAD, True, "center")
        tag(ctx, 200, 150, "18-0 BEFORE THE GAME", AFCC, back(prog(t, T["unbeaten"] - 0.1, 0.3)), 22, 0.0, C["white"])
    ctx.restore()
    if t > T["NFCx"] - 0.1:
        stamp_box(ctx, ["NFC WINS!"], W / 2, 900, T["NFCx"] - 0.1, t, STAMP_GR, 600, 90, -0.05)
    if t > T["buys"] - 0.12:
        tag(ctx, 540, 1080, f"BUY · MON FEB 4, 2008 · ${RAWO[Q_B08]:.0f}", GRNC, back(prog(t, T["buys"] - 0.12, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "FEB 2008", t, s0, [NFCC, C["white"], AFCC, GOLD])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e, prop=prop_ball)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2008-01-02"), di("2009-03-31")
    up = race_idx(t, [(s0 + 0.05, Q_B08 + 5), (T["crash"] + 0.3, di("2008-10-10")), (T["next_"] + 0.3, Q_S09 + 3)])
    raw_zoom(ctx, t, i0, i1, up, (130, 620, 820, 340),
             marks=((Q_B08, RAWO[Q_B08], "BUY", GRNC, s0, 0, -60, C["ink"]),
                    (Q_S09, RAWO[Q_S09], "NEXT SUPER BOWL: SELL", REDC, T["next_"], -150, -70, C["white"])),
             labels=(("2008", "2008-01-15"), ("JUL", "2008-07-01"), ("2009", "2009-01-15")))
    tag(ctx, 540, 470, "SPY PRICE · FEB 2008 - FEB 2009", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    if t > T["Forty"] - 0.12:
        pk = back(prog(t, T["Forty"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -62, 840, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"{_R['r08'] * 100:.0f}% WITH DIVIDENDS · PRICE {_R['raw08'] * 100:.0f}%"
        text(ctx, s_, 0, 20, fit(ctx, s_, 60, 780), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"FLIPPED (AFC = BUY): {money(_R['flip'])} · NO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · FEB 2005 - 2024 · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "SUPER BOWL RULE", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["GREAT GAME."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 820, 86, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["TERRIBLE SIGNAL."], W / 2, 700, T["big"] - 0.1, t, C["red"], 860, 86, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #61", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "legend": s_legend, "rule": s_rule, "y0507": s_y0507, "tally": s_tally,
            "remember": s_remember, "game": s_game, "crash": s_crash, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #61 overrides (turn of the month: twin vs twin)
LCOL = (0xFF, 0x7A, 0x2E)      # TWIN A: 4 magic days (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # TWIN B: the other 17 days (blue)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-12-31"); XE2 = di("2014-06-30")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #61", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(13000.0, 1.10 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 8, 1, glow=True)
    if ring is not None and ring <= up:
        rx = sx_of(ring, s0_, xe, RBOX); ry = by + bh - (SV[ring] - vmin) / (vmax - vmin) * bh
        rr = 26 + 6 * math.sin(t * 8)
        ctx.new_path(); ctx.arc(rx, ry, rr, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, 0.95)); ctx.set_line_width(7); ctx.stroke()
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "party", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + bh - 62, 26, 10, LCOL); text(ctx, "TWIN A · 4 MAGIC DAYS", bx + 55, by + bh - 52, 22, LCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + bh - 32, 26, 10, HCOL); text(ctx, "TWIN B · THE OTHER 17", bx + 55, by + bh - 22, 22, HCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="ONE YEAR", hidden="20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def day_cell(ctx, cx, cy, s, num, hot, a=1.0, glow=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    if hot and glow > 0:
        card(ctx, -58, -58, 116, 116, GOLD, 0.35 * glow * a, 18, shadow=False)
    card(ctx, -48, -48, 96, 96, GOLD if hot else (0x26, 0x2C, 0x3C), a, 14, border=C["ink"])
    text(ctx, str(num), 0, 20, 52, C["ink"] if hot else C["grey"], a, MONO, True, "center")
    ctx.restore()


def month_turn(ctx, t, y0, t_show, t_hot, a=1.0):
    """two calendar rows: end of one month (27..30) and start of the next (1..4) with the 4 magic days glowing"""
    days = [(27, False), (28, False), (29, False), (30, True), (1, True), (2, True), (3, True), (4, False)]
    for k, (dn, hot) in enumerate(days):
        p = back(prog(t, t_show + k * 0.05, 0.3))
        if p <= 0:
            continue
        x = 105 + k * 124; y = y0 + (0 if k < 4 else 0)
        hh = hot and t > t_hot + (0.0 if k == 3 else 0.12 * (k - 3))
        day_cell(ctx, x, y, p, dn, hh, a, glow=0.5 + 0.5 * math.sin(t * 6))
    if t > t_show:
        text(ctx, "END OF MONTH", 290, y0 - 80, 34, C["white"], a * ease(prog(t, t_show, 0.3)), TAGF, False, "center")
        text(ctx, "NEXT MONTH", 785, y0 - 80, 34, C["white"], a * ease(prog(t, t_show, 0.3)), TAGF, False, "center")
        rect(ctx, 537, y0 - 70, 6, 140, C["white"], 0.5 * a)


def cal_month(ctx, cx, cy, s, top, big, a=1.0, rot=-0.06, col=None):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -150, -160, 300, 320, C["white"], a, 16, border=C["ink"])
    rect(ctx, -150, -160, 300, 80, col or REDC, a)
    text(ctx, top, 0, -105, fit(ctx, top, 44, 270), C["white"], a, HEAD, True, "center")
    text(ctx, big, 0, 90, fit(ctx, big, 170, 270), C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_page(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.08
    cal_month(ctx, x + 85, y - 165, 0.5, "NOVEMBER", "END", 1, -0.12 + sw)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x07, 0x2A, 0x1E), (0x01, 0x07, 0x05))
    god_rays(ctx, W / 2, 430, t, 0.08, GRNC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 420); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "+5.6%", 0, 0, 300, GRNC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 610); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "BUY THE", 0, 0, 140, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "MONTH-END?", 0, 0, 150, GOLD, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 930, "S&P 500 · LAST WEEK (NOV 20 - 27)", C["cream"], back(prog(tl, 0.7, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_page)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_page)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["trick"], di("2005-12-30")), (SC["rule"], di("2006-12-29")), (SC["y2008"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Four"] - 0.1, T["Or"] - 0.2, "4 MAGIC DAYS", "THE OTHER 17", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2008-01-02"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_trick(ctx, t, s0, s1):
    grid_bg(ctx, (0x2A, 0x20, 0x08), (0x08, 0x06, 0x01))
    tag(ctx, 540, 470, "WALL STREET'S OLDEST CALENDAR TRICK", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    race_mini = race_idx(t, [(s0, di("2005-12-30")), (s1, di("2006-06-30"))])
    month_turn(ctx, t, 720, s0 + 0.15, T["turn"] - 0.1)
    if t > T["turn"] - 0.1:
        big_title(ctx, "THE TURN OF THE MONTH", W / 2, 960, 96, GOLD, back(prog(t, T["turn"] - 0.1, 0.35)), 980, -0.02, 12)
    bunting(ctx, "THE TRICK", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e, prop=prop_page)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "$10,000 EACH · SPY 2005 - 2024 · CLOSE FILLS", GOLD, back(prog(t, s0 + 0.05, 0.3)), 30, -0.03, C["ink"])
    for kk, (title, sub, col, y, tt) in enumerate((("TWIN A", "LAST DAY + FIRST 3 DAYS", LCOL, 660, s0 + 0.1),
                                                  ("TWIN B", "EVERY OTHER DAY", HCOL, 900, T["TwinB"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -95, 880, 190, col, 1, 22, border=C["ink"])
        text(ctx, title, -405, -12, 64, C["ink"], 1, HEAD, True, "left")
        text(ctx, sub, -405, 62, fit(ctx, sub, 54, 820), C["white"], 1, HEAD, True, "left", outline=6, ocol=C["ink"])
        for j in range(4 if kk == 0 else 0):
            day_cell(ctx, 250 + j * 50, -30, 0.42, (30, 1, 2, 3)[j], True)
        ctx.restore()
    if t > T["Same"] - 0.1:
        tag(ctx, 540, 1075, "SAME FEES: 0.05% EACH WAY", C["cream"], back(prog(t, T["Same"] - 0.1, 0.3)), 36, 0.02, C["ink"])
    bunting(ctx, "THE TWINS", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["hits"] + 0.2, di("2008-09-30")), (T["leads"] + 0.2, Q_E08)])
    race_chart(ctx, t, up, XE1, curtain=Q_E08 + 1)
    if t > T["drops"] - 0.1:
        tag(ctx, 540, 470, "2008: TWIN A DROPS FAR LESS", LCOL, back(prog(t, T["drops"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    else:
        tag(ctx, 540, 470, "2008 HITS BOTH", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["leads"] - 0.1:
        stamp_box(ctx, ["TWIN A LEADS!"], W / 2, 1080, T["leads"] - 0.1, t, LCOL, 620, 74, -0.05)
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_lead(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    up = race_idx(t, [(s0 + 0.05, Q_E08), (T["still"] + 0.3, Q_L12)])
    race_chart(ctx, t, up, XE2, curtain=Q_L12 + 1, years=(2005, 2007, 2009, 2011, 2013))
    if t > T["twelve"] - 0.1:
        tag(ctx, 540, 470, "END OF 2012: TWIN A STILL IN FRONT", LCOL, back(prog(t, T["twelve"] - 0.1, 0.3)), 34, -0.03, C["ink"])
    else:
        tag(ctx, 540, 470, "2009 - 2012", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["real"] - 0.15:
        stamp_box(ctx, ["LOOKS REAL?"], W / 2, 1080, T["real"] - 0.15, t, STAMP_GR, 560, 74, 0.04)
    bunting(ctx, "THE LEAD", t, s0, [LCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x18), (0x02, 0x08, 0x05))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "ONE YEAR...", W / 2, 700, 170, GOLD, back(prog(t, T["year91"] - 0.1, 0.35)), 980, 0.02, 14)
    cal_month(ctx, 540, 960, 0.9 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "YEAR", "20??", 1, -0.06 + 0.03 * math.sin(t * 4), GOLD)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def bar13(ctx, t, x, label, val, col, t0, vmax=0.36, base=1080, hpx=440, lab_txt=None):
    p = ease(prog(t, t0, 0.6))
    if p <= 0:
        return
    h = max(4, hpx * val / vmax * p)
    card(ctx, x - 100, base - h, 200, h, col, 1, 14, border=C["ink"])
    text(ctx, label, x, base + 50, fit(ctx, label, 36, 260, TAGF), C["white"], 1, TAGF, False, "center")
    s_ = lab_txt or f"+{val * 100:.0f}%"
    text(ctx, s_, x, base - h - 22, fit(ctx, s_, 56, 280), col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])


def s_y2013(ctx, t, s0, s1):
    stadium(ctx, t)
    tag(ctx, 540, 470, "2013 · ONE YEAR", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t < T["soars"] - 0.1:
        cal_month(ctx, 540, 800, 1.1 * back(prog(t, s0 + 0.1, 0.35)) + 1e-3, "THE YEAR", "2013", 1, -0.05 + 0.03 * math.sin(t * 4), GOLD)
    bar13(ctx, t, 200, "THE MARKET", YR61["2013"][2], GRNC, T["soars"] - 0.1)
    bar13(ctx, t, 540, "TWIN B", YR61["2013"][1], HCOL, T["most"] - 0.2, lab_txt="MOST OF IT")
    bar13(ctx, t, 880, "TWIN A", YR61["2013"][0], LCOL, T["three110"] - 0.15)
    bunting(ctx, "2013", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["three110"]) else e)


def s_never(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x08, 0x10), (0x06, 0x01, 0x03))
    up = race_idx(t, [(s0 + 0.05, Q_S13), (T["never"] + 0.4, Q_E13)])
    race_chart(ctx, t, up, XE2, curtain=Q_E13 + 1, years=(2005, 2007, 2009, 2011, 2013), ring=Q_L13 if t > T["never"] else None)
    if t > T["never"] - 0.1:
        tag(ctx, 540, 470, "LAST DAY IN FRONT: SEP 6, 2013", REDC, back(prog(t, T["never"] - 0.1, 0.3)), 38, -0.03, C["white"])
        stamp_box(ctx, ["NEVER AGAIN"], W / 2, 1080, T["never"] - 0.05, t, C["red"], 560, 74, -0.04)
    bunting(ctx, "THE FLIP", t, s0, [C["red"], C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"NO FEES: {money(_R['fees']['0.0'][0])} vs {money(_R['fees']['0.0'][1])} · ALL DAYS: {money(ALL_V)}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 EACH · 2005 - 2024 · SAME FEES", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "TWIN A · 4 MAGIC DAYS", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "TWIN B · THE OTHER 17", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["4 MAGIC DAYS?"], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 820, 86, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["THE MAGIC RAN OUT."], W / 2, 700, T["big"] - 0.1, t, C["red"], 880, 86, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #62", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "trick": s_trick, "rule": s_rule, "y2008": s_y2008, "lead": s_lead,
            "remember": s_remember, "y2013": s_y2013, "never": s_never, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #62 overrides (calm before the storm: VIX < 12 seller)
LCOL = (0xFF, 0x7A, 0x2E)      # CALM SELLER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
BLUEC = (0x8E, 0xC8, 0xFF)
CASHC = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2008-12-31"); XE2 = di("2017-12-29")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #62", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.22 * a)
            j = k
        j += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.10 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "night", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "CALM SELLER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SLEEPY YEAR", hidden="20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def calm_sea(ctx, t, y0=1180, a=1.0):
    for k in range(4):
        yy = y0 + k * 40
        ctx.new_path(); ctx.move_to(0, yy)
        for xx in range(0, W + 40, 40):
            ctx.line_to(xx, yy + math.sin(xx / 90 + t * 1.2 + k) * 6)
        ctx.set_source_rgba(*rgba(BLUEC, (0.35 - k * 0.07) * a)); ctx.set_line_width(5); ctx.stroke()


def storm_cloud(ctx, cx, cy, s, t, a=1.0, bolt=True):
    cloud(ctx, cx, cy, s, (0x55, 0x5C, 0x70), a)
    if bolt and int(t * 3) % 3 == 0:
        ctx.save(); ctx.translate(cx + 10 * s, cy + 40 * s); ctx.scale(s, s)
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(-30, 80); ctx.line_to(0, 80); ctx.line_to(-25, 170); ctx.line_to(45, 55); ctx.line_to(12, 55); ctx.line_to(35, 0); ctx.close_path()
        ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill(); ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0A, 0x1E, 0x3A), (0x02, 0x05, 0x0E))
    stars(ctx, t, 40, 40, 1100, 3, 0.7)
    moon(ctx, 880, 260, 60)
    calm_sea(ctx, t, 1500)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 440); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "553", 0, 0, 330, BLUEC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 640); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "EERILY CALM", 0, 0, 140, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 810); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "DAYS", 0, 0, 150, GOLD, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 940, "VIX FEAR GAUGE UNDER 12 · 2005-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 28, -0.03)


def prop_gauge(ctx, x, y, px, t):
    fear_gauge(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.62, t, 0.07, 1)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e, prop=prop_gauge)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "night", lambda e: "shock", prop=prop_gauge)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["warning"], di("2005-12-30")), (SC["rule"], di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["Or"] - 0.2, "SELL THE CALM", "IGNORE IT", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2007-06-29"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_warning(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x1A, 0x30), (0x03, 0x05, 0x0C))
    calm_sea(ctx, t, 1150)
    tag(ctx, 540, 470, "THE OLD WARNING", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t < T["calm24"] - 0.1:
        fear_gauge(ctx, 540, 860, 1.3 * back(prog(t, s0 + 0.1, 0.35)) + 1e-3, t, 0.07, 1)
        text(ctx, "FEAR: LOW", 540, 960, 60, GRNC, back(prog(t, s0 + 0.3, 0.3)), HEAD, True, "center", outline=8, ocol=C["ink"])
    big_title(ctx, "CALM", W / 2, 680, 190, BLUEC, back(prog(t, T["calm24"] - 0.1, 0.35)), 960, -0.03, 14)
    big_title(ctx, "BEFORE THE STORM", W / 2, 860, 120, C["white"], back(prog(t, T["calm24"] + 0.3, 0.35)), 980, 0.02, 12)
    if t > T["storm27"] - 0.15:
        storm_cloud(ctx, 780 + 20 * math.sin(t), 1040, 1.1 * back(prog(t, T["storm27"] - 0.15, 0.35)) + 1e-3, t)
    bunting(ctx, "THE WARNING", t, s0, [BLUEC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "$10,000 · SPY 2005 - 2024 · 0.05% FEES", GOLD, back(prog(t, s0 + 0.05, 0.3)), 32, -0.03, C["ink"])
    for kk, (title, sub, col, y, tt, val) in enumerate((("VIX UNDER 12", "SELL NEXT OPEN", GRNC, 660, T["VIX"] - 0.1, 0.06),
                                                       ("VIX OVER 20", "BUY BACK NEXT OPEN", REDC, 920, T["When"] - 0.1, 0.62))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.03 if kk == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -100, 880, 200, col, 1, 22, border=C["ink"])
        text(ctx, title, -170, -10, 70, C["ink"], 1, HEAD, True, "left")
        text(ctx, sub, -170, 64, fit(ctx, sub, 46, 590), C["white"], 1, HEAD, True, "left", outline=6, ocol=C["ink"])
        fear_gauge(ctx, -300, 50, 0.6, t, val, 1)
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def sale_grid(ctx, t, t_green, t_red, y0=640):
    for k, p_ in enumerate(PAIRS62):
        pk = back(prog(t, SC["storm"] + 0.1 + k * 0.05, 0.3))
        if pk <= 0:
            continue
        cheap = p_["adj"] < 0
        on = (cheap and t > t_green) or ((not cheap) and t > t_red)
        col = (GRNC if cheap else REDC) if on else (0x2A, 0x30, 0x44)
        x = 165 + (k % 4) * 250; y = y0 + (k // 4) * 150
        ctx.save(); ctx.translate(x, y); ctx.scale(pk, pk)
        card(ctx, -112, -60, 224, 120, col, 1, 14, border=C["ink"])
        text(ctx, p_["s"][:7].replace("-", " · "), 0, -10, 30, C["white"] if not on or not cheap else C["ink"], 1, MONO, True, "center")
        lab = ("CHEAPER" if cheap else "PRICIER") if on else "SOLD"
        text(ctx, lab, 0, 40, 38, C["white"] if not on or not cheap else C["ink"], 1, HEAD, True, "center")
        ctx.restore()


def s_storm(ctx, t, s0, s1):
    rain_bg(ctx, t)
    tag(ctx, 540, 470, "HIS 12 CALM SALES · BUYING BACK", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    sale_grid(ctx, t, T["cheaper"] - 0.1, 99)
    if t > T["smart"] - 0.15:
        stamp_box(ctx, ["LOOKS SMART?"], W / 2, 1110, T["smart"] - 0.15, t, STAMP_GR, 560, 74, -0.04)
    bunting(ctx, "THE STORMS", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if e != "talk" else e)


def s_calm(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    if t < T["pays"] - 0.15:
        up = race_idx(t, [(s0 + 0.05, di("2007-06-29")), (T["going"], di("2015-06-30"))])
        race_chart(ctx, t, up, XE2, curtain=di("2016-11-30"), years=(2005, 2008, 2011, 2014, 2017))
        tag(ctx, 540, 470, "OTHER TIMES, THE CALM KEEPS GOING", LCOL, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    else:
        sale_grid(ctx, t, -1, T["pays"] - 0.1)
        tag(ctx, 540, 470, "...AND HE PAYS UP TO GET BACK IN", REDC, back(prog(t, T["pays"] - 0.15, 0.3)), 34, -0.03, C["white"])
    bunting(ctx, "THE CALM", t, s0, [BLUEC, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "sad" if (e != "talk" and t > T["pays"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x18, 0x30), (0x02, 0x04, 0x0A))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "SLEEPY YEAR...", W / 2, 700, 160, GOLD, back(prog(t, T["sleepy2"] - 0.1, 0.35)), 980, 0.02, 14)
    cal_page(ctx, 540, 960, 0.9 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "YEAR", "20??", 1, -0.06 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def vix17(ctx, t, up, box):
    bx, by, bw, bh = box
    i0, i1 = Q_J17 - 20, Q_D17
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = 8.0, 20.0
    y12 = by + bh - (12 - lo) / (hi - lo) * bh
    rect(ctx, bx, y12, bw, by + bh - y12, GRNC, 0.12)
    for jj in range(int(bw / 40)):
        rect(ctx, bx + jj * 40, y12 - 2, 22, 4, GRNC, 0.8)
    text(ctx, "UNDER 12 = SELL ZONE", bx + bw - 10, by + bh - 12, 26, GRNC, 0.9, MONO, True, "right")
    up = max(i0 + 2, min(up, i1))
    xs, ys = series_xy(np.clip(VIXV, lo, hi), i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, BLUEC, 6, 1, glow=True)
    for lab, d in (("JAN", "2017-01-15"), ("JUN", "2017-06-15"), ("DEC", "2017-12-10")):
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")


def s_y2017(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x1E, 0x3A), (0x02, 0x05, 0x0E))
    calm_sea(ctx, t, 1150)
    tag(ctx, 540, 470, "2017 · VIX FEAR GAUGE", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    up = race_idx(t, [(s0 + 0.1, Q_J17), (T["most"] + 0.5, Q_D17)])
    vix17(ctx, t, up, (130, 600, 820, 360))
    if t > T["most"] - 0.1:
        tag(ctx, 540, 1110, f"UNDER 12 ON {_R['vix17_under12']} OF 251 DAYS", GRNC, back(prog(t, T["most"] - 0.1, 0.3)), 38, 0.02, C["ink"])
    bunting(ctx, "2017", t, s0, [BLUEC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if e != "talk" else e)


def s_cash17(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    i0, i1 = di("2016-11-01"), di("2018-02-28")
    up = race_idx(t, [(s0 + 0.05, Q_S16 + 5), (T["climbs"] + 0.3, Q_D17), (T["without"] + 0.3, Q_B18 + 3)])
    raw_zoom(ctx, t, i0, i1, up, (130, 600, 820, 360), band=(Q_S16, Q_B18),
             marks=((Q_S16, RAWO[Q_S16], "SOLD DEC 2016", REDC, s0 + 0.2, 90, 70, C["white"]),
                    (Q_B18, RAWO[Q_B18], "BACK FEB 2018", GRNC, T["without"], -170, -60, C["ink"])),
             labels=(("2017", "2017-01-15"), ("JUL", "2017-07-01"), ("2018", "2018-01-12")))
    tag(ctx, 540, 470, "SPY PRICE · HE WAITS FOR A STORM", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    if t > T["t22"] - 0.12:
        pk = back(prog(t, T["t22"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1070); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"SPY 2017: +{_R['spy17'] * 100:.0f}% WITHOUT HIM"
        text(ctx, s_, 0, 24, fit(ctx, s_, 62, 740), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "IN CASH", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"BEST OF 9 LINE PAIRS (11/15): {money(_R['scan']['11/15'])} · NO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "CALM SELLER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["THE STORM CAME."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 820, 86, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["NOT ON SCHEDULE."], W / 2, 700, T["big"] - 0.1, t, C["red"], 860, 86, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #63", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "warning": s_warning, "rule": s_rule, "storm": s_storm, "calm": s_calm,
            "remember": s_remember, "y2017": s_y2017, "cash17": s_cash17, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #63 overrides (Keltner Channel breakout)
LCOL = (0xFF, 0x7A, 0x2E)      # KELTNER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
VIOC = (0xB0, 0x7C, 0xFF)      # channel colour
CASHC = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30"); XE2 = di("2013-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #63", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.22 * a)
            j = k
        j += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.10 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "KELTNER CHANNEL", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="THE LAST YEAR", hidden="20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()



def kel_chart(ctx, t, i0, i1, up, box, marks=True, tmark=None, a=1.0, labels=(), lab_lines=False):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    lo = float(min(CL[i0:i1 + 1].min(), KLO[i0:i1 + 1].min())) * 0.98; hi = float(max(CL[i0:i1 + 1].max(), KUP[i0:i1 + 1].max())) * 1.02
    up = max(i0 + 2, min(up, i1))
    j = i0
    while j <= up:
        if INN[j]:
            k = j
            while k <= up and INN[k]:
                k += 1
            x1 = sx_of(j, i0, i1, box); x2 = sx_of(k, i0, i1, box)
            rect(ctx, x1, by, max(3, x2 - x1), bh, GRNC, 0.13 * a)
            j = k
        j += 1
    xu, yu = series_xy(KUP, i0, i1, up, box, lo, hi, 1); xl, yl = series_xy(KLO, i0, i1, up, box, lo, hi, 1)
    ctx.new_path(); ctx.move_to(xu[0], yu[0])
    for x_, y_ in zip(xu, yu):
        ctx.line_to(x_, y_)
    for x_, y_ in zip(xl[::-1], yl[::-1]):
        ctx.line_to(x_, y_)
    ctx.close_path(); ctx.set_source_rgba(*rgba(VIOC, 0.16 * a)); ctx.fill()
    poly(ctx, xu, yu, VIOC, 4, a); poly(ctx, xl, yl, VIOC, 4, a)
    xm, ym = series_xy(KMID, i0, i1, up, box, lo, hi, 1)
    for q in range(0, len(xm) - 1, 3):
        ctx.new_path(); ctx.move_to(xm[q], ym[q]); ctx.line_to(xm[min(q + 1, len(xm) - 1)], ym[min(q + 1, len(xm) - 1)])
        ctx.set_source_rgba(*rgba(GOLD, a)); ctx.set_line_width(4); ctx.stroke()
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, a, glow=True)
    if lab_lines:
        text(ctx, "TOP BAND", bx + bw - 6, yu[-1] - 14, 24, VIOC, a, MONO, True, "right")
        text(ctx, "MIDDLE LINE", bx + bw - 6, ym[-1] + 34, 24, GOLD, a, MONO, True, "right")
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7 * a, MONO, True, "center")
    if marks:
        for lst, col, lab in ((K_B, GRNC, "BUY"), (K_S, REDC, "SELL")):
            for i in lst:
                if i0 <= i <= up and (tmark is None or t > tmark[0 if lab == "BUY" else 1]):
                    sx = sx_of(i, i0, i1, box); sy = by + bh - (OP[i] - lo) / (hi - lo) * bh
                    ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
                    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(3); ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.stroke()
                    text(ctx, lab, sx, sy + (-22 if lab == "BUY" else 40), 22, col, a, MONO, True, "center", outline=5, ocol=C["ink"])


def prop_tag63(ctx, x, y, px, t):
    price_tag(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.6, "-12%", GRNC, C["ink"], 1, -0.15 + 0.06 * math.sin(t * 3))


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    god_rays(ctx, W / 2, 430, t, 0.07, VIOC, 14, 1400)
    for k in range(3):                                   # three soft channel lines in the background
        yy = 1060 + k * 70
        ctx.new_path(); ctx.move_to(0, yy)
        for xx in range(0, W + 40, 40):
            ctx.line_to(xx, yy - xx * 0.12 + math.sin(xx / 120 + t) * 10)
        ctx.set_source_rgba(*rgba(VIOC if k != 1 else GOLD, 0.25)); ctx.set_line_width(6); ctx.stroke()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 330); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "WORST DROP EVER:", 0, 0, 120, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 720); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "-12%", 0, 0, 330, GRNC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 900, "ONE FAMOUS CHART CHANNEL · 20 YEARS", C["cream"], back(prog(tl, 0.7, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_tag63)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_tag63)


RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["channel"], di("2005-12-30")), (SC["rule"], di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["The15"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Ride"] - 0.1, T["Or"] - 0.2, "RIDE THE CHANNEL", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["The15"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2007-12-31"), a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["The15"] else None)


W06 = (di("2006-05-15"), di("2006-12-29"))


def s_channel(ctx, t, s0, s1):
    grid_bg(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    tag(ctx, 540, 470, "THE KELTNER CHANNEL", VIOC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["white"])
    up = race_idx(t, [(s0 + 0.1, W06[0] + 10), (T["band"] + 0.6, W06[1])])
    kel_chart(ctx, t, W06[0], W06[1], up, (130, 600, 820, 380), marks=False, lab_lines=t > T["band"] - 0.1,
              labels=(("JUN 2006", "2006-06-15"), ("SEP", "2006-09-15"), ("DEC", "2006-12-10")))
    if t > T["favorite"] - 0.1:
        tag(ctx, 540, 1110, "A CHART TRADERS' FAVORITE", GOLD, back(prog(t, T["favorite"] - 0.1, 0.3)), 38, 0.02, C["ink"])
    bunting(ctx, "THE CHANNEL", t, s0, [VIOC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    kel_chart(ctx, t, W06[0], W06[1], W06[1], (130, 650, 820, 330), marks=True, tmark=(T["Buy"] - 0.1, T["Sell"] - 0.1),
              labels=(("JUN 2006", "2006-06-15"), ("SEP", "2006-09-15"), ("DEC", "2006-12-10")))
    for kk, (title, col, x, tt) in enumerate((("CLOSE ABOVE TOP BAND: BUY", GRNC, 540, s0 + 0.05), ("UNDER MIDDLE LINE: SELL", REDC, 540, T["Fall"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 450 if kk == 0 else 545
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.02 if kk == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -40, 860, 80, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 22, fit(ctx, title, 52, 820), C["ink"] if kk == 0 else C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["cash"] + 0.3, di("2009-03-09"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-03-10"), x0=Q_W0)
    if t > T["trade"] - 0.15:
        stamp_box(ctx, ["2008: ZERO TRADES"], W / 2, 470, T["trade"] - 0.15, t, STAMP_GR, 640, 70, -0.04)
    else:
        tag(ctx, 540, 470, "2008: NO BREAKOUT", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t > T["cash"]) else e)


def crash_card(ctx, x, y, s, title, pct, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    card(ctx, -150, -120, 300, 240, (0x10, 0x14, 0x22), a, 18, border=GRNC)
    text(ctx, title, 0, -60, fit(ctx, title, 40, 270), C["white"], a, HEAD, True, "center")
    text(ctx, "HE WAS IN:", 0, 0, 28, C["grey"], a, MONO, True, "center")
    text(ctx, pct, 0, 85, 84, GRNC, a, HEAD, True, "center", outline=8, ocol=C["ink"])
    ctx.restore()


def s_crashes(ctx, t, s0, s1):
    rain_bg(ctx, t)
    tag(ctx, 540, 470, "THE BIG CRASHES", REDC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["white"])
    cs = (("2008-09", "2009-03-09"), ("2020-02-20", "2020-03-23"), ("2022-01-04", "2022-10-12"))
    for k, ((a_, b_), lab) in enumerate(zip(cs, ("2008", "COVID 2020", "2022"))):
        i0, i1 = di(a_), di(b_)
        pk = back(prog(t, s0 + 0.15 + k * 0.25, 0.35))
        if pk > 0:
            crash_card(ctx, 190 + k * 350, 760, pk + 1e-3, lab, f"{INN[i0:i1 + 1].mean() * 100:.0f}%")
    if t > T["barely"] - 0.1:
        tag(ctx, 540, 1060, "OF THOSE DAYS", C["cream"], back(prog(t, T["barely"] - 0.1, 0.3)), 34, 0.02, C["ink"])
    bunting(ctx, "THE CRASHES", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if e != "talk" else e)


W19 = (di("2019-01-02"), di("2019-12-31"))


def s_middle(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    tag(ctx, 540, 470, "2019: EVERY RALLY ENDS AT THE MIDDLE LINE", GOLD, back(prog(t, s0 + 0.05, 0.3)), 30, -0.03, C["ink"])
    up = race_idx(t, [(s0 + 0.05, W19[0] + 10), (T["never"], W19[1])])
    kel_chart(ctx, t, W19[0], W19[1], up, (130, 600, 820, 380), labels=(("JAN 2019", "2019-01-20"), ("JUL", "2019-07-01"), ("DEC", "2019-12-10")))
    if t > T["three"] - 0.15:
        pk = back(prog(t, T["three"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -58, 880, 116, (0x08, 0x08, 0x10), 1, 20, border=GOLD)
        s_ = f"LONGEST TRADE IN 20 YEARS: {_R['longest']['days']} DAYS"
        text(ctx, s_, 0, 22, fit(ctx, s_, 60, 840), GOLD, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE MIDDLE LINE", t, s0, [GOLD, C["ink"], VIOC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["never"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "LAST YEAR...", W / 2, 700, 170, GOLD, back(prog(t, T["last2"] - 0.1, 0.35)), 980, 0.02, 14)
    cal_page(ctx, 540, 960, 0.9 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "YEAR", "20??", 1, -0.06 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


W24 = (di("2024-01-02"), di("2024-12-31"))


def s_y2024(ctx, t, s0, s1):
    grid_bg(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    tag(ctx, 540, 470, "2024 · EVERY BUY AND SELL", VIOC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    up = race_idx(t, [(s0 + 0.05, W24[0] + 10), (T["half"] + 0.5, W24[1])])
    kel_chart(ctx, t, W24[0], W24[1], up, (130, 600, 820, 380), labels=(("JAN 2024", "2024-01-20"), ("JUL", "2024-07-01"), ("DEC", "2024-12-10")))
    if t > T["half"] - 0.1:
        tag(ctx, 540, 1110, f"IN THE MARKET {YT63['2024'][2] * 100:.0f}% OF 2024", GRNC, back(prog(t, T["half"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2024", t, s0, [VIOC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def s_bars24(ctx, t, s0, s1):
    stadium(ctx, t)
    tag(ctx, 540, 470, "2024 · ONE YEAR", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    for x, lab, v, col, tt in ((300, "S&P (SPY)", YT63["2024"][1], HCOL, T["t25"] - 0.15), (780, "HIM", YT63["2024"][0], LCOL, T["one"] - 0.15)):
        p = ease(prog(t, tt, 0.6))
        if p <= 0:
            continue
        h = max(6, 440 * v / 0.28 * p)
        card(ctx, x - 120, 1080 - h, 240, h, col, 1, 14, border=C["ink"])
        text(ctx, lab, x, 1130, 40, C["white"], 1, TAGF, False, "center")
        s_ = f"+{v * 100:.0f}%"
        text(ctx, s_, x, 1080 - h - 24, 80, col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
    bunting(ctx, "2024", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "shock" if (e != "talk" and t > T["one"]) else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"1 ATR BANDS: {money(_R['scan']['1.0'])} · 50-DAY MIDDLE: {money(_R['scan2']['ema50'])} · NO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · APR 2005 - 2024 · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "KELTNER CHANNEL", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SAFE FROM EVERY CRASH."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 900, 80, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["AND EVERY RALLY."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 860, 86, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #64", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "channel": s_channel, "rule": s_rule, "y2008": s_y2008, "crashes": s_crashes,
            "middle": s_middle, "remember": s_remember, "y2024": s_y2024, "bars24": s_bars24, "score": s_score, "verdict": s_verdict,
            "loop": s_loop}
# ================================================================ #64 overrides (oil crash -> sell stocks for 3 months)
LCOL = (0xFF, 0x7A, 0x2E)      # OIL WATCHER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
OILC = (0x2B, 0x33, 0x40)      # barrel body
OILR = (0xFF, 0xB0, 0x40)      # barrel rim / oil accent
CASHC = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30")


def barrel(ctx, cx, cy, s, t, a=1.0, label="OIL", rot=0.0):
    """an original oil-drum drawing with a light rim so it reads on dark backgrounds"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -108, -148, 216, 296, OILR, a, 30, shadow=True)               # rim (light outline)
    card(ctx, -100, -140, 200, 280, OILC, a, 26, shadow=False)
    for yy in (-80, 0, 80):
        rect(ctx, -100, yy - 7, 200, 14, (0x4A, 0x55, 0x66), a)
    ctx.new_path(); ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, -560, 100, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*rgba((0x3A, 0x44, 0x55), a)); ctx.fill()
    text(ctx, label, 0, 28, 74, OILR, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    # dripping drop
    dy = (t * 120) % 140
    ctx.new_path(); ctx.move_to(60, 140 + dy); ctx.curve_to(48, 162 + dy, 72, 162 + dy, 60, 140 + dy)
    ctx.arc(60, 160 + dy, 12, 0, 2 * math.pi); ctx.set_source_rgba(0.05, 0.05, 0.08, a * (1 - dy / 140)); ctx.fill()
    ctx.restore()


def prop_barrel(ctx, x, y, px, t):
    barrel(ctx, x + 170, y - 150 + math.sin(t * 5) * 6, 0.45, t, 1, "OIL", -0.12 + 0.05 * math.sin(t * 3))


def prop_tag64(ctx, x, y, px, t):
    price_tag(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.6, "-20%", REDC, C["white"], 1, -0.15 + 0.06 * math.sin(t * 3))


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev1"]
    tag(ctx, 160, 66, "CASE #64", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev1"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["won"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.22 * a)
            j = k
        j += 1
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.10 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 5, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "OIL WATCHER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SUMMER MORNING", hidden="??? ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x12, 0x08), (0x08, 0x03, 0x02))
    god_rays(ctx, W / 2, 430, t, 0.07, OILR, 14, 1400)
    for k in range(3):                                   # three falling price lines in the background
        yy = 980 + k * 80
        ctx.new_path(); ctx.move_to(0, yy - 120)
        for xx in range(0, W + 40, 40):
            ctx.line_to(xx, yy - 120 + xx * 0.16 + math.sin(xx / 110 + t * 1.3 + k) * 12)
        ctx.set_source_rgba(*rgba(REDC if k != 1 else OILR, 0.22)); ctx.set_line_width(6); ctx.stroke()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "OIL -20%", 0, 0, 230, REDC, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 650); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "13 TIMES", 0, 0, 250, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "SINCE 2005", 0, 0, 96, C["white"], 1, HEAD, True, "center", outline=10, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 930, "WTI CRUDE · NOVEMBER 2026: NEARLY -21%", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)
    barrel(ctx, 900, 1130, 0.75 * s_, t, 1, "OIL", 0.12 + 0.05 * math.sin(t * 3))


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_tag64)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_tag64)


CUR08 = di("2008-07-31")
RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["rule"], di("2006-06-30")), (T["three"], CUR08)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["Or"] - 0.2, "SELL STOCKS", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=CUR08, a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def prop_glass(ctx, x, y, px, t):
    hourglass(ctx, x + 175, y - 160, 0.42, t)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x2A, 0x16, 0x08), (0x0A, 0x05, 0x02))
    race_chart(ctx, t, RACE1(t), XE1, curtain=CUR08, x0=Q_W0)
    for kk, (title, col, tt) in enumerate((("OIL -20% IN A MONTH: SELL", REDC, T["drops"] - 0.1),
                                           ("WAIT 3 MONTHS: BUY BACK", GRNC, T["sits"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 450 if kk == 0 else 545
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -40, 860, 80, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 22, fit(ctx, title, 52, 820), C["white"] if kk == 0 else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0, [OILR, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_glass if t > T["sits"] else prop_barrel)


def zoom_scene(ctx, t, s0, k, y0, y1, title, t_sell, t_buy, t_high, costume, bgc, flipped=False):
    p = OP_[k]; si, bi = O_S[k], O_B[k]
    bg_fill(ctx, *bgc)
    i0, i1 = di(y0), di(y1)
    up = race_idx(t, [(s0 + 0.05, si - 5), (t_sell + 0.2, si + 3), (t_buy + 0.1, bi + 3), (t_buy + 0.9, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(si, bi),
             marks=((si, RAWO[si], f"SOLD · ${RAWO[si]:.0f}", REDC, t_sell, 30, 80, C["white"]),
                    (bi, RAWO[bi], f"BACK · ${RAWO[bi]:.0f}", LCOL, t_buy, -150, -70, C["ink"])),
             labels=())
    tag(ctx, 540, 470, title, OILR, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > t_high - 0.12:
        pk = back(prog(t, t_high - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, REDC, 1, 22, border=C["ink"])
        s_ = "BOUGHT BACK HIGHER"
        text(ctx, s_, 0, 26, fit(ctx, s_, 66, 720), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    barrel(ctx, 960, 460, 0.32, t, 1, "OIL", 0.1)
    bunting(ctx, title.split(" ")[0], t, s0, [OILR, C["ink"], REDC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, costume, lambda e: "sad" if (e != "talk" and t > t_high) else e)


def s_y2012(ctx, t, s0, s1):
    zoom_scene(ctx, t, s0, 2, "2012-04-02", "2012-10-31", "2012 · OIL SINKS", T["sells40"], T["buys"], T["higher44"], "night",
               ((0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A)))


def s_y2016(ctx, t, s0, s1):
    zoom_scene(ctx, t, s0, 5, "2015-11-16", "2016-06-30", "2016 · OIL SINKS AGAIN", s0 + 0.25, s0 + 0.8, T["higher47"], "race",
               ((0x0A, 0x1C, 0x2A), (0x02, 0x06, 0x0A)))


def s_y2018(ctx, t, s0, s1):
    zoom_scene(ctx, t, s0, 6, "2018-10-01", "2019-05-31", "2018 · AND AGAIN", s0 + 0.2, s0 + 0.65, T["higher51"], "tophat",
               ((0x1E, 0x0A, 0x14), (0x08, 0x02, 0x05)))


def s_wash(ctx, t, s0, s1):
    bg_fill(ctx, (0x16, 0x10, 0x2A), (0x05, 0x03, 0x0C))
    tag(ctx, 540, 470, "ALL 11 OIL EXITS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    order = list(range(1, 11)) + [0]                  # 2008 last
    for n_, k in enumerate(order):
        p = OP_[k]
        col_i, row = n_ % 4, n_ // 4
        cx = 190 + col_i * 233; cy = 640 + row * 175
        tt = s0 + 0.2 + n_ * 0.28
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        if k == 0:
            glow = t > T["But"] - 0.1
            card(ctx, -100, -70, 200, 140, GOLD if glow else (0x05, 0x05, 0x05), 1, 14, border=C["white"] if glow else C["grey"])
            text(ctx, "???", 0, 0, 56, C["ink"] if glow else C["grey"], 1, HEAD, True, "center")
            text(ctx, "ONE EXIT", 0, 48, 26, C["ink"] if glow else C["grey"], 1, MONO, True, "center")
        else:
            cheap = O_CHEAP[k]; high = O_HIGH[k]
            col = GRNC if cheap else (REDC if high else C["grey"])
            card(ctx, -100, -70, 200, 140, col, 1, 14, border=C["ink"])
            text(ctx, p["s"][:4], 0, 0, 56, C["ink"] if col != REDC else C["white"], 1, HEAD, True, "center")
            lab = "CHEAPER" if cheap else ("HIGHER" if high else "SAME")
            text(ctx, lab, 0, 48, 26, C["ink"] if col != REDC else C["white"], 1, MONO, True, "center")
        ctx.restore()
    if t > T["Win"] - 0.1:
        tag(ctx, 540, 1150, "WIN SOME · LOSE SOME", C["cream"], back(prog(t, T["Win"] - 0.1, 0.3)), 34, 0.02, C["ink"])
    bunting(ctx, "THE EXITS", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["But"]) else e, prop=prop_magnifier)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    god_rays(ctx, W / 2, 900, t, 0.06, GOLD, 12, 1200)
    if t < T["August"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THAT", W / 2, 560, 150, C["white"], r, 960, -0.02, 14)
        big_title(ctx, "SUMMER MORNING...", W / 2, 740, 140, GOLD, back(prog(t, T["summer2"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        cal_page(ctx, 540, 720, 1.25 * back(prog(t, T["August"] - 0.12, 0.35)) + 1e-3, "AUGUST", "12", 1, -0.06 + 0.03 * math.sin(t * 4))
        if t > T["two72"] - 0.1:
            tag(ctx, 540, 1000, "TUESDAY · 2008", REDC, back(prog(t, T["two72"] - 0.1, 0.3)), 50, 0.03, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


OI0, OI1 = di("2008-01-02"), di("2008-08-29")


def s_oil08(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x12, 0x08), (0x08, 0x03, 0x02))
    box = (130, 600, 820, 360); bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = 80.0, 160.0
    up = race_idx(t, [(s0 + 0.05, OI0 + 20), (T["record"], I_OREC + 2), (T["sells82"], I_S08)])
    xs, ys = series_xy(OILV, OI0, OI1, up, box, lo, hi, 1); poly(ctx, xs, ys, OILR, 7, 1, glow=True)
    for lab, d in (("JAN 2008", "2008-01-20"), ("APR", "2008-04-10"), ("JUL", "2008-07-08")):
        text(ctx, lab, sx_of(di(d), OI0, OI1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    if up >= I_OREC and t > T["record"] - 0.2:
        sx = sx_of(I_OREC, OI0, OI1, box); sy = by + bh - (OILV[I_OREC] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
        tag(ctx, sx - 120, sy - 40, f"RECORD ${OILV[I_OREC]:.0f}", GOLD, back(prog(t, T["record"] - 0.2, 0.3)), 28, 0.0, C["ink"])
    if t > T["sells82"] - 0.1:
        sx = sx_of(I_S08, OI0, OI1, box); sy = by + bh - (OILV[I_S08 - 1] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        tag(ctx, sx - 110, sy + 70, f"${OILV[I_S08 - 1]:.0f} · {OCH[I_S08 - 1] * 100:.0f}%", REDC, back(prog(t, T["sells82"] - 0.1, 0.3)), 28, 0.0, C["white"])
        stamp_box(ctx, ["HE SELLS."], W / 2, 1110, T["sells82"] - 0.05, t, C["red"], 560, 80, -0.04)
    tag(ctx, 540, 470, "OIL (WTI) · 2008", OILR, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "AUGUST 2008", t, s0, [OILR, C["ink"], REDC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if (e != "talk" and t > T["sells82"]) else e, prop=prop_barrel)


ZI0, ZI1 = di("2008-06-02"), di("2009-06-30")


def zoom08(ctx, t, up, show_buy):
    marks = [(I_S08, RAWO[I_S08], f"SOLD AUG 12 · ${RAWO[I_S08]:.0f}", REDC, SC["lehman"], 20, -70, C["white"]),
             (I_LEH, RAWC[I_LEH], "LEHMAN FALLS", C["grey"], T["Lehman"], 60, 70, C["ink"])]
    if show_buy:
        marks.append((I_B09, RAWO[I_B09], f"BACK APR 20 · ${RAWO[I_B09]:.0f}", GRNC, T["back"], -120, -70, C["ink"]))
    raw_zoom(ctx, t, ZI0, ZI1, up, (130, 560, 820, 360), band=(I_S08, I_B09), marks=tuple(marks),
             labels=(("JUL 2008", "2008-07-15"), ("NOV", "2008-11-14"), ("MAR 2009", "2009-03-13")))


def s_lehman(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, I_S08 + 2), (T["Lehman"], I_LEH + 3), (T["winter"] + 0.3, I_LOW9)])
    zoom08(ctx, t, up, False)
    tag(ctx, 540, 470, "SPY · HE'S IN CASH", CASHC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "THE CRASH", t, s0, [C["red"], C["ink"], CASHC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "smug" if e != "talk" else e)


def s_comeback(ctx, t, s0, s1):
    grid_bg(ctx, (0x0E, 0x22, 0x18), (0x02, 0x08, 0x05))
    up = race_idx(t, [(s0 + 0.05, I_LOW9), (T["back"] + 0.3, I_B09 + 2), (T["third"] + 0.6, ZI1)])
    zoom08(ctx, t, up, True)
    tag(ctx, 540, 470, "8 MONTHS LATER", GRNC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["third"] - 0.12:
        pk = back(prog(t, T["third"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -62, 840, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"PRICE {OP_[0]['raw'] * 100:.0f}% · WITH DIVIDENDS {OP_[0]['adj'] * 100:.0f}%"
        text(ctx, s_, 0, 24, fit(ctx, s_, 56, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE COMEBACK", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["won"] - 0.1:
        a = back(prog(t, T["won"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"NO 2008 SELLS: {money(_R['no2008'])} · -15% TRIGGER: {money(_R['scan']['15%/63'])} · -25%: {money(_R['scan']['25%/63'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['sells']} OIL SELLS", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE OIL WATCHER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["HE WON."], W / 2, 470, T["won"] - 0.05, t, STAMP_GR, 640, 90, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["ONE EXIT DID THE WORK."], W / 2, 700, T["bigv"] - 0.1, t, (0xD0, 0x50, 0x00), 900, 76, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["won"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #65", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2012": s_y2012, "y2016": s_y2016, "y2018": s_y2018, "wash": s_wash,
            "remember": s_remember, "oil08": s_oil08, "lehman": s_lehman, "comeback": s_comeback, "score": s_score,
            "verdict": s_verdict, "loop": s_loop}
# ================================================================ #65 overrides (moon legend: buy new moon, sell full moon)
LCOL = (0xC0, 0x8A, 0xFF)      # MOON TRADER (violet)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
TWC = (0x22, 0xE5, 0x8B)       # TWIN (green)
MOONY = (0xFF, 0xF1, 0xB8)     # moonlight
NIGHT1, NIGHT2 = (0x10, 0x14, 0x3A), (0x02, 0x03, 0x10)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30")


def phase_moon(ctx, cx, cy, r, p, a=1.0, glow=True):
    """original moon drawing. p: 0 = new, 0.5 = full, 0.25 first quarter (lit right), 0.75 last quarter (lit left)"""
    lit = 0.5 - 0.5 * math.cos(2 * math.pi * p)
    if glow and lit > 0.2:
        g = cairo.RadialGradient(cx, cy, r * 0.6, cx, cy, r * 2.3)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35 * a * lit); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, r * 2.3, 0, 2 * math.pi); ctx.fill()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0x2A, 0x2F, 0x4A), a)); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    right = (p % 1) < 0.5
    ctx.new_path(); ctx.move_to(cx, cy - r)
    if right:
        ctx.arc(cx, cy, r, -math.pi / 2, math.pi / 2)
    else:
        ctx.arc(cx, cy, r, math.pi / 2, 3 * math.pi / 2)
    ctx.close_path(); ctx.set_source_rgba(*rgba(MOONY, a)); ctx.fill()
    # terminator ellipse: width |cos| * r, lit if lit>0.5 else dark
    k = abs(math.cos(2 * math.pi * p))
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(k, 0.001), 1); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*rgba(MOONY if lit > 0.5 else (0x2A, 0x2F, 0x4A), a)); ctx.fill()
    # craters
    for dx, dy, rr in ((-0.3, -0.25, 0.16), (0.25, 0.2, 0.12), (0.05, -0.5, 0.08), (-0.2, 0.4, 0.1)):
        ctx.new_path(); ctx.arc(cx + dx * r, cy + dy * r, rr * r, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.5, 0.4, 0.18 * a); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(MOONY, 0.55 * a)); ctx.set_line_width(max(2, r * 0.05)); ctx.stroke()


def prop_moon(ctx, x, y, px, t):
    phase_moon(ctx, x + 170, y - 165 + math.sin(t * 5) * 8, 46, 0.5, 1, True)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev3"]
    tag(ctx, 160, 66, "CASE #65", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev3"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None, twin=False):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    arrs = [HV, SV] + ([TV] if twin else [])
    vmax = max(14000.0, 1.10 * float(max(np.nanmax(x[s0_:hi]) for x in arrs)))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(x[s0_:hi]) for x in arrs)))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    if twin:
        xs3, ys3 = series_xy(TV, s0_, xe, up, RBOX, vmin, vmax, 1); poly(ctx, xs3, ys3, TWC, 6, 1, glow=True)
        mini_rocco(ctx, xs3[-1], ys3[-1] - 4, 4, "party", t, "neutral", False, True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "night", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "MOON TRADER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")
    if twin:
        rect(ctx, bx + 20, by + 82, 26, 10, TWC); text(ctx, "HIS TWIN", bx + 55, by + 92, 22, TWC, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="THE OTHER HALF", hidden="?? DAYS · ???"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def night_bg(ctx, t):
    bg_fill(ctx, NIGHT1, NIGHT2)
    stars(ctx, t, 60, 0, 1500, 3, 0.7)


def hook_draw(ctx, t, tl, show_tag=True):
    night_bg(ctx, t)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    phase_moon(ctx, 800, 1000, 120 * s_, 0.5, 1, True)
    ctx.save(); ctx.translate(540, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "247", 0, 0, 340, MOONY, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 530); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "FULL MOONS.", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 730); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "SELL?", 0, 0, 200, REDC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 860, "SPY · 2005-2024 · ONE OLD LEGEND", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "night", lambda e: "shock")


CUR = di("2008-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["legend"], di("2006-06-30")), (SC["wins"], CUR)])


def s_guess(ctx, t, s0, s1):
    night_bg(ctx, t)
    sh = ease(prog(t, T["The17"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.1, T["Or"] - 0.2, "FOLLOW THE MOON", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["The17"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=CUR, a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [MOONY, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["The17"] else None)


def s_legend(ctx, t, s0, s1):
    night_bg(ctx, t)
    race_chart(ctx, t, RACE1(t), XE1, curtain=CUR, x0=Q_W0)
    for kk, (title, col, tt, ph) in enumerate((("NEW MOON: BUY", GRNC, T["buy"] - 0.1, 0.0), ("FULL MOON: SELL", REDC, T["sell"] - 0.1, 0.5))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 450 if kk == 0 else 545
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -40, 860, 80, col, 1, 18, border=C["ink"])
        text(ctx, title, 40, 22, fit(ctx, title, 52, 700), C["ink"] if kk == 0 else C["white"], 1, HEAD, True, "center")
        phase_moon(ctx, -370, 0, 30, ph, 1, False)
        ctx.restore()
    if t > T["Two38"] - 0.1:
        tag(ctx, 540, 1110, "2 WEEKS IN · 2 WEEKS OUT", MOONY, back(prog(t, T["Two38"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE LEGEND", t, s0, [MOONY, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_moon)


def s_wins(ctx, t, s0, s1):
    night_bg(ctx, t)
    tag(ctx, 540, 470, "EVERY MOON CYCLE, 2005-2024", MOONY, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    cols = 19
    for k_ in range(len(MW)):
        cx = 135 + (k_ % cols) * 45; cy = 580 + (k_ // cols) * 36
        tt = s0 + 0.15 + k_ * 0.007
        if t < tt:
            continue
        col = GRNC if MW_WIN[k_] else REDC
        ctx.new_path(); ctx.arc(cx, cy, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, 0.95)); ctx.fill()
    if t > T["win"] - 0.15:
        nw = sum(MW_WIN)
        tag(ctx, 540, 1100, f"GREEN = WINNING CYCLE: {nw} OF {len(MW)}", GRNC, back(prog(t, T["win"] - 0.15, 0.3)), 34, 0.02, C["ink"])
    if t > T["magical"] - 0.1:
        g = back(prog(t, T["magical"] - 0.1, 0.35))
        big_title(ctx, "MAGIC?", W / 2, 1010, 110, MOONY, g, 600, -0.05, 12)
    bunting(ctx, "THE CYCLES", t, s0, [MOONY, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def win_zoom(ctx, t, s0, y0, y1, wins, title, t_num, label, costume, bgc, extra=None):
    bg_fill(ctx, *bgc)
    i0, i1 = di(y0), di(y1)
    box = (130, 560, 820, 360); bx, by, bw, bh = box
    up = race_idx(t, [(s0 + 0.05, i0 + 5), (t_num + 0.3, i1)])
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.96, float(RAWC[i0:i1 + 1].max()) * 1.03
    for a_, b_ in wins:
        if up > a_:
            xa = sx_of(a_, i0, i1, box); xb = sx_of(min(up, b_), i0, i1, box)
            rect(ctx, xa, by, max(3, xb - xa), bh, LCOL, 0.22)
            phase_moon(ctx, xa, by + 26, 16, 0.0, 1, False)
            if up >= b_:
                phase_moon(ctx, xb, by + 26, 16, 0.5, 1, False)
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    if extra:
        for lab, d in extra:
            text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    tag(ctx, 540, 470, title, MOONY, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > t_num - 0.12:
        pk = back(prog(t, t_num - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, REDC, 1, 22, border=C["ink"])
        text(ctx, label, 0, 26, fit(ctx, label, 66, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, title.split(" ")[0], t, s0, [LCOL, C["ink"], MOONY, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, costume, lambda e: "sad" if (e != "talk" and t > t_num) else e)


def s_oct08(ctx, t, s0, s1):
    w = [(a, b) for a, b, r in MW if di("2008-08-25") <= a <= di("2008-11-30")]
    win_zoom(ctx, t, s0, "2008-08-25", "2008-11-28", w, "2008 · ONE MOON CYCLE", T["fourteen"], f"IN ONE CYCLE: {_R['win'][[x[0] for x in _R['win']].index('2008-09-30')][2] * 100:.0f}%",
             "fire", ((0x2A, 0x08, 0x10), (0x08, 0x02, 0x04)), (("SEP", "2008-09-10"), ("OCT", "2008-10-10"), ("NOV", "2008-11-10")))


def s_xmas18(ctx, t, s0, s1):
    w = [(a, b) for a, b, r in MW if di("2018-11-20") <= a <= di("2019-01-20")]
    win_zoom(ctx, t, s0, "2018-11-20", "2019-01-31", w, "2018 · A CHRISTMAS MOON", T["ten"], f"IN 2 WEEKS: {_R['win'][[x[0] for x in _R['win']].index('2018-12-10')][2] * 100:.0f}%",
             "party", ((0x0A, 0x22, 0x14), (0x02, 0x08, 0x04)), (("DEC 2018", "2018-12-05"), ("JAN 2019", "2019-01-15")))
    xmas_tree(ctx, 960, 470, 0.35, t)


def s_y2022(ctx, t, s0, s1):
    w = [(a, b) for a, b, r in MW if di("2022-01-03") <= a <= di("2022-12-30")]
    win_zoom(ctx, t, s0, "2022-01-03", "2022-12-30", w, "2022 · EVERY MOON WINDOW", T["bites"], f"HIS 2022: {Y22 * 100:.0f}%",
             "night", ((0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A)), (("JAN 2022", "2022-01-20"), ("JUL", "2022-07-01"), ("DEC", "2022-12-10")))


def s_remember(ctx, t, s0, s1):
    night_bg(ctx, t)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "OTHER HALF...", W / 2, 700, 160, MOONY, back(prog(t, T["other80"] - 0.1, 0.35)), 980, 0.02, 14)
    # phase strip: his half dim, the other half glowing
    for k in range(8):
        ph = k / 8
        cx = 130 + k * 117; cy = 930
        other = 0.5 <= ph < 1.0
        on = t > T["The82"] - 0.1
        a = 1.0 if (not on or other) else 0.3
        phase_moon(ctx, cx, cy, 44, ph, a, False)
    if t > T["The82"] - 0.1:
        tag(ctx, 770, 1050, "FULL -> NEW: HE'S OUT", MOONY, back(prog(t, T["The82"] - 0.1, 0.3)), 32, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_twin(ctx, t, s0, s1):
    night_bg(ctx, t)
    for k, (lab, l2, col, x, tt) in enumerate((("HIM", "NEW -> FULL", LCOL, 300, s0 + 0.05), ("HIS TWIN", "FULL -> NEW", TWC, 780, T["opposite"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 500); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -95, 420, 190, col, 1, 22, border=C["ink"])
        text(ctx, lab, 0, -18, fit(ctx, lab, 70, 380), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 0, 52, 40, C["ink"], 1, MONO, True, "center")
        ctx.restore()
    up = race_idx(t, [(s0 + 0.1, Q_W0 + 2), (T["sky"], di("2008-06-30"))])
    if t > T["opposite"]:
        race_chart(ctx, t, up, XE1, curtain=CUR, x0=Q_W0, twin=True)
    if t > T["Same103"] - 0.1:
        tag(ctx, 540, 1100, "SAME SKY · SAME MARKET", MOONY, back(prog(t, T["Same103"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE TWIN", t, s0, [TWC, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["opposite"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['trades']} MOON TRADES", W / 2, 390, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 410, 900, 160, "MOON TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 580, 900, 160, "HIS TWIN (OPPOSITE)", money(TW_V), TWC, T["rev2"], t)
    redacted_counter(ctx, 90, 750, 900, 160, "JUST HOLDING", money(BH_V), HCOL, T["rev3"], t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"MOON TRADER WITH ZERO FEES: {money(_R['nofee'])} · {_R['winrate'] * 100:.0f}% WINNING CYCLES"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SAME MOON.", "OPPOSITE HALVES."], W / 2, 500, T["Verd"] - 0.05, t, C["red"], 860, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["NOT MAGIC. LUCK."], W / 2, 760, T["bigv"] - 0.1, t, (0xD0, 0x50, 0x00), 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #66", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "legend": s_legend, "wins": s_wins, "oct08": s_oct08, "xmas18": s_xmas18, "y2022": s_y2022,
            "remember": s_remember, "twin": s_twin, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #66 overrides ("gaps always fill": buy a 1% gap-down open, sell at the fill)
LCOL = (0xFF, 0x7A, 0x2E)      # GAP TRADER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
GAPC = (0xFF, 0xD2, 0x4A)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30")


def gap_pair(ctx, cx, cy, s, t, filled=True, a=1.0, k=1.0):
    """schematic: yesterday's green candle, a dashed 'yesterday's close' line, today's candle opening below it.
    k (0..1) grows today's candle; filled -> it reaches the dashed line (gold check), else it closes lower."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    candle(ctx, -230, -170, 110, 200, GRNC, a, 40)                     # yesterday: body top at -170 = its close
    for xx in range(-280, 300, 36):
        rect(ctx, xx, -174, 22, 6, GAPC, a)
    text(ctx, "YESTERDAY'S CLOSE", 300, -190, 30, GAPC, a, MONO, True, "right")
    # today: opens at -60 (1% lower)
    o = -60
    if filled:
        top = o - (o - (-170)) * clamp(k)
        card(ctx, 60, top, 110, max(6, o - top), GRNC, a, 8, shadow=False, border=C["ink"])
        rect(ctx, 111, top - 40, 8, 40 + (o - top) + 40, C["ink"], a)
        if k >= 1:
            check(ctx, 230, -150, 34, GRNC, a, 10)
    else:
        bot = o + 220 * clamp(k)
        rect(ctx, 111, o - 30, 8, (bot - o) + 70, C["ink"], a)
        card(ctx, 60, o, 110, max(6, bot - o), REDC, a, 8, shadow=False, border=C["ink"])
        if k >= 1:
            xmark(ctx, 230, -150, 26, REDC, 10)
    # the gap bracket
    rect(ctx, 20, -170, 6, 110, C["white"], 0.7 * a)
    text(ctx, "GAP", -5, -100, 30, C["white"], a, MONO, True, "right")
    ctx.restore()


def prop_tag66(ctx, x, y, px, t):
    price_tag(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.6, "-1%", REDC, C["white"], 1, -0.15 + 0.06 * math.sin(t * 3))


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #66", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None, twin=False):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), s0_, xe, RBOX), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(14000.0, 1.10 * float(max(np.nanmax(HV[s0_:hi]), np.nanmax(SV[s0_:hi]))))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    for i in GAPI:                                       # gold ticks on gap days
        if s0_ <= i <= up:
            x_ = sx_of(i, s0_, xe, RBOX); rect(ctx, x_ - 2, by + bh - 18, 4, 18, GAPC, 0.9 * a)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "GAP TRADER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="ONE NUMBER", hidden="?? IN 10"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x03, 0x02, 0x06))
    god_rays(ctx, W / 2, 430, t, 0.07, REDC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "1% GAP DOWN.", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "ALWAYS FILLS?", 0, 0, 160, GAPC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    gap_pair(ctx, 560, 880, 1.25 * s_, t, True, 1, 0.55 + 0.45 * abs(math.sin(t * 1.3)) if tl > 0.2 else 0.55)
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 1100, "SPY · EVERY 1% GAP-DOWN SINCE 2005", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_tag66)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_tag66)


CUR = di("2008-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["rule"], di("2006-06-30")), (SC["y2008"], CUR)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trade"] - 0.1, T["Or"] - 0.2, "TRADE THE FILL", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=CUR, a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    rows = (("OPENS 1% LOWER: BUY THE OPEN", GRNC, T["Buy"] - 0.1, C["ink"]),
            ("BACK TO YESTERDAY'S CLOSE: SELL", GAPC, T["Sell33"] - 0.1, C["ink"]),
            ("NO FILL? SELL AT THE CLOSE", REDC, T["No"] - 0.1, C["white"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 440 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -38, 880, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 48, 840), fg, 1, HEAD, True, "center")
        ctx.restore()
    filled = t < T["No"] - 0.1
    k = ease(prog(t, T["climbs"] - 0.2, 1.2)) if filled else ease(prog(t, T["bell"] - 0.1, 1.0))
    gap_pair(ctx, 560, 940, 1.15, t, filled, 1, k)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_tag66 if t < T["Sell33"] else None)


def gap_line(ctx, t, i0, i1, up, gaps, box, show_dots=True, labels=()):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.95, float(RAWC[i0:i1 + 1].max()) * 1.04
    up = max(i0 + 2, min(up, i1))
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    nshow = 0
    for i in gaps:
        if i <= up and show_dots:
            sx = sx_of(i, i0, i1, box); sy = by + bh - (RAWO[i] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GAPC)); ctx.fill()
            ctx.new_path(); ctx.arc(sx, sy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
            nshow += 1
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return nshow


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2008-01-02"), di("2008-12-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 3), (T["f43"] + 0.4, i1)])
    ns = gap_line(ctx, t, i0, i1, up, G08, (130, 580, 820, 360), labels=(("JAN 2008", "2008-01-25"), ("JUN", "2008-06-15"), ("DEC", "2008-12-05")))
    pk = back(prog(t, s0 + 0.05, 0.3))
    ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
    card(ctx, -330, -50, 660, 100, GAPC, 1, 18, border=C["ink"])
    text(ctx, f"2008 GAP-DOWNS: {ns}", 0, 24, 60, C["ink"], 1, HEAD, True, "center")
    ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GAPC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["f43"]) else e)


def s_oct15(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x08, 0x02, 0x04))
    i0, i1 = di("2008-10-06"), di("2008-10-22")
    box = (150, 580, 780, 380); bx, by, bw, bh = box
    k = ease(prog(t, s0 + 0.05, 1.6))
    lo, hi = cz_chart(ctx, box, i0, i1, k, t, 1, labels=(("OCT 6", "2008-10-07"), ("OCT 15", "2008-10-15"), ("OCT 22", "2008-10-21")), hl=I_O15)
    if t > T["no62"] - 0.1:                              # dashed "yesterday's close" for Oct 15
        n_ = i1 - i0 + 1; cw = bw / n_; cx = bx + (I_O15 - i0 + 0.5) * cw
        yy = by + bh - (CL[I_O15 - 1] - lo) / (hi - lo) * bh
        for xx in range(int(cx - 150), int(cx + 60), 26):
            rect(ctx, xx, yy - 3, 16, 6, GAPC, 1)
        tag(ctx, cx - 60, yy - 40, "NEVER CAME BACK", GAPC, back(prog(t, T["no62"] - 0.1, 0.3)), 26, 0.0, C["ink"])
    tag(ctx, 540, 470, "OCTOBER 15, 2008", REDC, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["white"])
    if t > T["eight66"] - 0.12:
        pk = back(prog(t, T["eight66"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"THAT TRADE: {_R['worst'][0]['r'] * 100:.1f}%"
        text(ctx, s_, 0, 26, fit(ctx, s_, 66, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "OCT 15", t, s0, [C["red"], C["ink"], GAPC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["eight66"]) else e)


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2020-01-02"), di("2020-12-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 3), (T["ret"] + 0.6, i1)])
    ns = gap_line(ctx, t, i0, i1, up, G20, (130, 580, 820, 360), labels=(("JAN 2020", "2020-01-25"), ("JUN", "2020-06-15"), ("DEC", "2020-12-05")))
    tag(ctx, 540, 470, f"2020 GAP-DOWNS: {ns}", GAPC, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    if t > T["bruises"] - 0.12:
        tag(ctx, 540, 1110, "AND THE BRUISES", REDC, back(prog(t, T["bruises"] - 0.12, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "2020", t, s0, [GAPC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["bruises"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "ONE NUMBER...", W / 2, 700, 160, GOLD, back(prog(t, T["one85"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["How"] - 0.1:
        pk = back(prog(t, T["How"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 940); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -70, 800, 140, (0x05, 0x05, 0x05), 1, 18, border=GOLD)
        text(ctx, "SAME-DAY FILLS:", 0, -12, 40, C["white"], 1, MONO, True, "center")
        text(ctx, "?? IN 10", 0, 50, 56, (0x70, 0x76, 0x7B), 1, MONO, True, "center")
        ctx.restore()
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_reveal(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    pk = back(prog(t, s0 + 0.05, 0.35))
    ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
    card(ctx, -360, -60, 720, 120, GRNC, 1, 22, border=C["ink"])
    text(ctx, "FILLED: 4 IN 10", 0, 28, 74, C["ink"], 1, HEAD, True, "center")
    ctx.restore()
    if t > T["Six"] - 0.12:
        pk2 = back(prog(t, T["Six"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(max(pk2, 1e-3), max(pk2, 1e-3))
        card(ctx, -360, -50, 720, 100, REDC, 1, 22, border=C["ink"])
        text(ctx, "NO FILL: 6 IN 10", 0, 24, 62, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    cols = 16
    for k_, f_ in enumerate(GFILL):                     # all 256 gaps, coloured
        cx = 165 + (k_ % cols) * 50; cy = 700 + (k_ // cols) * 26
        tt = s0 + 0.15 + k_ * 0.006
        if t < tt:
            continue
        ctx.new_path(); ctx.arc(cx, cy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC if f_ else REDC, 0.95)); ctx.fill()
    if t > T["doesnt"] - 0.1:
        tag(ctx, 540, 1150, f"{_R['fills']} OF {_R['trades']} GAPS FILLED SAME DAY", C["cream"], back(prog(t, T["doesnt"] - 0.1, 0.3)), 30, 0.02, C["ink"])
    bunting(ctx, "THE NUMBER", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if (e != "talk" and t > T["Six"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['days']} DAYS IN THE MARKET", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE GAP TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"SAME GAPS, HELD TO THE CLOSE: {money(_R['hold_close'])} · ZERO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["HE MADE MONEY."], W / 2, 470, T["money"] - 0.1, t, STAMP_GR, 760, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["HOLDING MADE FAR MORE."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 900, 76, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #67", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "oct15": s_oct15, "y2020": s_y2020, "remember": s_remember,
            "reveal": s_reveal, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #67 overrides ("December rally?": 12 month-twins, each owns SPY one month a year)
DECC = (0xFF, 0x7A, 0x2E)      # DECEMBER'S TWIN (orange)
JULC = (0xFF, 0xD2, 0x4A)      # the hidden summer twin (gold)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLDING (blue)
FIELDC = (0x8A, 0x93, 0xA6)
LCOL = DECC
STAMP_GR = (0x0B, 0x8A, 0x4C)
SNOWC = (0xE8, 0xF0, 0xFF)


def snow(ctx, t, n=40, a=0.7, seed=3):
    for k in range(n):
        x = (k * 97 + seed * 31) % W + math.sin(t * 0.8 + k) * 20
        y = ((k * 211 + t * (60 + (k % 5) * 18)) % (H + 40)) - 20
        r = 3 + (k % 4) * 1.5
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(SNOWC, a * (0.5 + 0.5 * ((k % 3) / 2)))); ctx.fill()


def prop_cal67(ctx, x, y, px, t):
    sw = math.sin(t * 4) * 0.08
    cal_month(ctx, x + 175, y - 190, 0.55, "DECEMBER", "?", 1, -0.12 + sw, col=REDC)


def race12(ctx, t, up, xe, curtain=None, a=1.0, x0=0, years=(2005, 2006, 2007, 2008, 2009), named=False, box=None):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(11000.0, 1.06 * max(float(np.nanmax(MV[m][x0:hi])) for m in MON))
    vmin = min(9000.0, 0.96 * min(float(np.nanmin(MV[m][x0:hi])) for m in MON))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    for m in MON:
        if m in ("DEC", "JUL"):
            continue
        xs, ys = series_xy(MV[m], x0, xe, up, box, vmin, vmax, 2)
        poly(ctx, xs, ys, FIELDC, 3, 0.55 * a)
    xj, yj = series_xy(MV["JUL"], x0, xe, up, box, vmin, vmax, 2)
    poly(ctx, xj, yj, JULC, 6, a, glow=True)
    xd, yd = series_xy(MV["DEC"], x0, xe, up, box, vmin, vmax, 2)
    poly(ctx, xd, yd, DECC, 8, a, glow=True)
    off = 0 if abs(yj[-1] - yd[-1]) > 50 else 50
    mini_rocco(ctx, xj[-1], yj[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xd[-1], yd[-1] - 4, 4, "party", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + bw - 300, by + bh - 82
    rect(ctx, lx, ly, 26, 10, DECC); text(ctx, "DECEMBER'S TWIN", lx + 35, ly + 10, 21, DECC, a, MONO, True, "left")
    rect(ctx, lx, ly + 28, 26, 10, JULC); text(ctx, "JULY'S TWIN" if named else "??? TWIN", lx + 35, ly + 38, 21, JULC, a, MONO, True, "left")
    rect(ctx, lx, ly + 56, 26, 6, FIELDC); text(ctx, "10 OTHER TWINS", lx + 35, ly + 64, 21, FIELDC, a, MONO, True, "left")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev3"]
    tag(ctx, 160, 66, "CASE #67", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev3"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="SUMMER", hidden="??? TWIN · $??,???"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x30, 0x08, 0x1C), (0x05, 0x02, 0x08))
    god_rays(ctx, W / 2, 470, t, 0.08, REDC, 14, 1400)
    snow(ctx, t, 36, 0.55)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 300); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "WORST SINCE", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "2008", 0, 0, 330, REDC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 800); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "DEC RALLY?", 0, 0, 170, GRNC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 950, "S&P 500 · NOVEMBER 2026", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_cal67)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_cal67)


XE1 = di("2009-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], 30), (SC["rule"], di("2006-12-31")), (SC["decstrong"], CUR67)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    snow(ctx, t, 20, 0.3, 7)
    sh = ease(prog(t, T["The15"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Best"] - 0.1, T["Or"] - 0.2, "BEST MONTH", "ORDINARY", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["surprise"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race12(ctx, t, RACE1(t), XE1, curtain=CUR67, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], DECC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["surprise"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    for k, m in enumerate(MON):
        tt = s0 + 0.05 + k * 0.12
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        cx = 145 + (k % 6) * 158; cy = 345 + (k // 6) * 140
        hl = (m == "DEC" and t > T["one32"] - 0.1)
        col = DECC if m == "DEC" else (JULC if m == "JUL" else (0x3A, 0x44, 0x5C))
        big = m if m != "JUL" else "???"
        cal_month(ctx, cx, cy, 0.4 * pk * (1.12 if hl else 1.0) + 1e-3, "TWIN", big, 1, 0.04 * math.sin(t * 2 + k), col=col)
    if t > T["fees"] - 0.1:
        tag(ctx, 540, 560, "ONE MONTH A YEAR EACH · OPEN TO OPEN · 0.05% FEES", C["cream"], back(prog(t, T["fees"] - 0.1, 0.3)), 24, -0.02, C["ink"])
    race12(ctx, t, RACE1(t), XE1, curtain=CUR67, box=(110, 680, 860, 300))
    bunting(ctx, "12 TWINS", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


XE2 = di("2017-12-29")


def s_decstrong(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x22, 0x18), (0x02, 0x06, 0x04))
    snow(ctx, t, 18, 0.25, 11)
    up = race_idx(t, [(s0 + 0.05, CUR67), (T["top"] + 0.3, XE2)])
    race12(ctx, t, up, XE2, years=(2005, 2009, 2013, 2017), box=(110, 640, 860, 330))
    pk = back(prog(t, T["Up42"] - 0.1, 0.35))
    if pk > 0:
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, DECC, 1, 22, border=C["ink"])
        s_ = f"UP {_R['up']['DEC']} OF {_R['n']['DEC']} DECEMBERS"
        text(ctx, s_, 0, 26, fit(ctx, s_, 70, 740), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
        text(ctx, "DIVIDENDS INCLUDED", 540, 565, 22, C["white"], 0.75 * pk, MONO, True, "center", outline=4, ocol=C["ink"])
    if t > T["hangs"] - 0.1:
        tag(ctx, 540, 1105, "NEAR THE TOP OF THE PACK", GRNC, back(prog(t, T["hangs"] - 0.1, 0.3)), 36, 0.02, C["ink"])
    bunting(ctx, "DECEMBER", t, s0, [DECC, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e)


def s_y2018(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2018-11-01"), di("2019-01-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 3), (T["month64"] + 0.3, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 580, 820, 360), band=None,
             marks=((I_D18a, RAWO[I_D18a], f"DEC 3 · ${RAWO[I_D18a]:.0f}", DECC, T["eighteen"], 40, -70, C["ink"]),
                    (I_D18b, RAWO[I_D18b], f"JAN 2 · ${RAWO[I_D18b]:.0f}", REDC, T["down58"], -200, 60, C["white"])),
             labels=(("NOV 2018", "2018-11-12"), ("DEC", "2018-12-14"), ("JAN 2019", "2019-01-18")))
    tag(ctx, 540, 470, "DECEMBER 2018", REDC, back(prog(t, s0 + 0.05, 0.3)), 50, -0.03, C["white"])
    if t > T["twelve60"] - 0.12:
        pk = back(prog(t, T["twelve60"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"ONE MONTH: {DECR[2018]:.1f}%"
        text(ctx, s_, 0, 26, fit(ctx, s_, 70, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "DEC 2018", t, s0, [C["red"], C["ink"], DECC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["twelve60"]) else e)


XE3 = di("2024-12-31")
CUR22 = di("2022-12-30")


def s_y2022(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    snow(ctx, t, 26, 0.35, 5)
    up = race_idx(t, [(s0 + 0.05, XE2), (T["stumbles"] + 0.3, CUR22)])
    race12(ctx, t, up, XE3, curtain=CUR22, years=(2005, 2010, 2015, 2020), box=(110, 640, 860, 330))
    tag(ctx, 540, 480, "DECEMBER 2022", REDC, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["white"])
    if t > T["stumbles"] - 0.12:
        pk = back(prog(t, T["stumbles"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -380, -62, 760, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"ONE MONTH: {DECR[2022]:.1f}%"
        text(ctx, s_, 0, 26, fit(ctx, s_, 70, 700), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "DEC 2022", t, s0, [DECC, C["ink"], C["red"], C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["stumbles"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    sun(ctx, 860, 360, 70 * back(prog(t, s0 + 0.05, 0.4)) + 1, t)
    big_title(ctx, "ABOUT", W / 2, 480, 140, C["white"], back(prog(t, s0 + 0.03, 0.35)), 960, -0.02, 14)
    big_title(ctx, "SUMMER...", W / 2, 650, 170, JULC, back(prog(t, T["summer72"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["One73"] - 0.1 and t < T["July"] - 0.12:
        tag(ctx, 540, 830, "THE MONTH NOBODY BRAGS ABOUT", C["cream"], back(prog(t, T["One73"] - 0.1, 0.3)), 34, -0.02, C["ink"])
    if t > T["July"] - 0.12:
        pk = back(prog(t, T["July"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -330, -110, 660, 220, JULC, 1, 30, border=C["ink"])
        text(ctx, "JULY", 0, 70, 210, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], DECC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_july(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x5A, 0x8C), (0x05, 0x1A, 0x2C))
    sun(ctx, 880, 300, 60, t)
    calm_sea(ctx, t, 1180, 0.9)
    tag(ctx, 540, 460, "JULY'S TWIN · EVERY JULY 2005-2024", JULC, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    for k in range(20):
        y_ = 2005 + k; r = JULR[y_]
        tt = T["climbs"] - 0.2 + k * 0.08
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        cx = 150 + (k % 5) * 195; cy = 590 + (k // 5) * 112
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        hl = (r == min(JULR.values()) and t > T["worst92"] - 0.1)
        card(ctx, -88, -46, 176, 92, GRNC if r > 0 else REDC, 1, 14, border=(GOLD if hl else C["ink"]))
        text(ctx, str(y_), 0, -8, 30, C["ink"] if r > 0 else C["white"], 1, MONO, True, "center")
        text(ctx, f"{r:+.1f}%", 0, 30, 30, C["ink"] if r > 0 else C["white"], 1, MONO, True, "center")
        ctx.restore()
    if t > T["s16"] - 0.1:
        tag(ctx, 300, 1075, f"UP {_R['up']['JUL']} OF {_R['n']['JUL']}", GRNC, back(prog(t, T["s16"] - 0.1, 0.3)), 44, -0.03, C["ink"])
    if t > T["worst92"] - 0.1:
        tag(ctx, 770, 1075, f"WORST: {_R['worst']['JUL'] * 100:.1f}%", REDC, back(prog(t, T["worst92"] - 0.1, 0.3)), 44, 0.03, C["white"])
    bunting(ctx, "JULY", t, s0, [JULC, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 EACH · 2005 - 2024 · ONE MONTH A YEAR", W / 2, 395, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 415, 900, 180, "DECEMBER'S TWIN", money(DEC_V), DECC, T["rev1"], t)
    redacted_counter(ctx, 90, 610, 900, 180, "JULY'S TWIN", money(JUL_V), JULC, T["rev2"], t)
    redacted_counter(ctx, 90, 805, 900, 180, "JUST HOLDING ALL YEAR", money(BH_V), HCOL, T["rev3"], t)
    if t > T["Sixth"] - 0.1:
        tag(ctx, 830, 440, f"RANK {RANK.index('DEC') + 1} OF 12", REDC, back(prog(t, T["Sixth"] - 0.1, 0.3)), 34, 0.06, C["white"])
    if t > T["rev2"] + 0.2:
        tag(ctx, 830, 635, "RANK 1 OF 12", GRNC, back(prog(t, T["rev2"] + 0.2, 0.3)), 34, 0.06, C["ink"])
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if (e != "talk" and t > T["rev3"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"NOVEMBER'S TWIN: #2, UP {_R['up']['NOV']} OF 20 · SEPTEMBER: LAST ({money(FIN['SEP'])})"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["DECEMBER ISN'T MAGIC."], W / 2, 470, T["Dec122"] - 0.1, t, C["red"], 900, 74, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["STAYING IN IS."], W / 2, 700, T["bigv"] - 0.1, t, STAMP_GR, 760, 90, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #68", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "decstrong": s_decstrong, "y2018": s_y2018, "y2022": s_y2022,
            "remember": s_remember, "july": s_july, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #68 overrides (classic book rule: buy a new 1-year high, +20% target, -8% stop)
LCOL = (0xFF, 0x7A, 0x2E)      # THE RULE (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
TGTC = (0xFF, 0xD2, 0x4A)
CASHC = (0xFF, 0x9F, 0x43)
STAMP_GR = (0x0B, 0x8A, 0x4C)


def target_icon(ctx, cx, cy, s, t, a=1.0, hit=True):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for k, col in enumerate((C["white"], REDC, C["white"], REDC, TGTC)):
        r = 120 - k * 24
        ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve()
        ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(5); ctx.stroke()
    if hit:   # arrow stuck in the bullseye
        ctx.save(); ctx.rotate(-0.7)
        rect(ctx, 0, -6, 190, 12, (0x8B, 0x5A, 0x2B), a)
        ctx.new_path(); ctx.move_to(190, -22); ctx.line_to(240, -22); ctx.line_to(220, 0); ctx.line_to(240, 22); ctx.line_to(190, 22); ctx.close_path()
        ctx.set_source_rgba(*rgba(GRNC, a)); ctx.fill()
        ctx.restore()
    ctx.restore()


def prop_target(ctx, x, y, px, t):
    target_icon(ctx, x + 200, y - 200 + math.sin(t * 5) * 8, 0.75, t)


def race2(ctx, t, up, xe, curtain=None, a=1.0, x0=0, years=(2006, 2007, 2008, 2009), box=None, bands=True):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    if bands:   # orange 'in cash' bands
        i = x0
        while i <= up:
            if not INN[i]:
                j = i
                while j <= up and not INN[j]:
                    j += 1
                xa = sx_of(i, x0, xe, box); xb = sx_of(j, x0, xe, box)
                if xb - xa > 1:
                    rect(ctx, xa, by, xb - xa, bh, CASHC, 0.16 * a)
                i = j
            i += 1
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(13000.0, 1.08 * float(max(np.nanmax(HV[x0:hi]), np.nanmax(SV[x0:hi]))))
    vmin = min(7000.0, 0.88 * float(min(np.nanmin(HV[x0:hi]), np.nanmin(SV[x0:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, x0, xe, up, box, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, x0, xe, up, box, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 7, a, glow=True); poly(ctx, xs2, ys2, LCOL, 8, a, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, RLAB, lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLD", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #68", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="AN UNLUCKY FRIDAY", hidden="FRIDAY · ??/??/20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x26, 0x22), (0x01, 0x06, 0x06))
    god_rays(ctx, W / 2, 470, t, 0.08, TGTC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 440); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "9 OF 13", 0, 0, 300, TGTC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 690); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "HIT +20%", 0, 0, 200, GRNC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 860, "SPY · ONE CLASSIC RULE · 2006-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_target)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_target)


XE1 = di("2009-12-31")
CUR1 = di("2007-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["rule"], di("2006-09-29")), (SC["y2008"], CUR1)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["An"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Legends"] - 0.1, T["Or"] - 0.2, "LEGEND'S RULE", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["unlucky"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["unlucky"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    if t < T["buy"] - 0.1:
        tag(ctx, 540, 420, "FROM A CLASSIC TRADING BOOK", C["cream"], back(prog(t, T["classic"] - 0.1, 0.3)), 40, -0.02, C["ink"])
    rows = (("NEW 1-YEAR HIGH: BUY", GRNC, T["buy"] - 0.1, C["ink"]),
            ("UP 20%: TAKE PROFIT", TGTC, T["Take"] - 0.1, C["ink"]),
            ("DOWN 8%: CUT THE LOSS", REDC, T["Cut"] - 0.1, C["white"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -38, 880, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 840), fg, 1, HEAD, True, "center")
        ctx.restore()
    race2(ctx, t, RACE1(t), XE1, curtain=CUR1, box=(110, 660, 860, 320))
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_target if t < T["Take"] else None)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2007-06-01"), di("2009-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2007-10-01")), (T["crash"], di("2009-03-31")), (T["miles"] + 0.4, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 600, 820, 340), band=(I_S08, I_B09),
             marks=((I_S08, RAWO[I_S08], "STOP: SOLD JAN 2008", REDC, T["fires55"], 60, -60, C["white"]),
                    (I_B09, RAWO[I_B09], "NEW HIGH: BACK OCT 2009", GRNC, T["miles"], -230, -70, C["ink"])),
             labels=(("2007", "2007-08-15"), ("2008", "2008-07-01"), ("2009", "2009-07-01")))
    tag(ctx, 540, 480, "2008", REDC, back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["white"])
    if t > T["miles"] - 0.12:
        pk = back(prog(t, T["miles"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -410, -62, 820, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"AT THE 2009 LOW: {LEAD09:.1f}X THE HOLDER"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 760), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["skips"]) else e)


XE2 = di("2019-12-31")
CUR2 = di("2019-12-31")


def s_neck(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2009-12-31")), (T["neck79"] + 0.3, CUR2)])
    race2(ctx, t, up, XE2, years=(2006, 2010, 2014, 2018), box=(110, 640, 860, 330))
    tag(ctx, 540, 480, "THE GAP MELTS", GOLD, back(prog(t, T["melts"] - 0.1, 0.3)), 52, -0.03, C["ink"])
    if t > T["neck"] - 0.1:
        tag(ctx, 540, 1105, "2012-2019: NECK AND NECK", C["cream"], back(prog(t, T["neck"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2010-2019", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "neutral" if e != "talk" else e)


def s_friday(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x06, 0x10), (0x06, 0x01, 0x03))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    big_title(ctx, "THAT UNLUCKY", W / 2, 470, 130, C["white"], back(prog(t, s0 + 0.03, 0.35)), 960, -0.02, 14)
    big_title(ctx, "FRIDAY...", W / 2, 640, 170, REDC, back(prog(t, T["Friday84"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["March"] - 0.12:
        pk = back(prog(t, T["March"] - 0.12, 0.35))
        cal_month(ctx, 540, 900, 0.9 * pk + 1e-3, "FRI · MARCH 2020", "13", 1, -0.05 + 0.03 * math.sin(t * 3), col=REDC)
    if t > T["fires91"] - 0.1:
        stamp_box(ctx, ["STOP: SOLD"], 760, 1060, T["fires91"] - 0.1, t, C["red"], 440, 60, -0.12)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_covid(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    i0, i1 = di("2020-01-02"), di("2020-09-30")
    up = race_idx(t, [(s0 + 0.05, I_S20 + 2), (T["bottoms"], I_BOT20 + 3), (T["August"] + 0.4, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 600, 820, 340), band=(I_S20, I_B20),
             marks=((I_S20, RAWO[I_S20], f"SOLD MAR 13 · ${RAWO[I_S20]:.0f}", REDC, s0 + 0.2, 60, -70, C["white"]),
                    (I_BOT20, RAWC[I_BOT20], "BOTTOM MAR 23", GOLD, T["bottoms"], 40, 50, C["ink"]),
                    (I_B20, RAWO[I_B20], f"BACK AUG 11 · ${RAWO[I_B20]:.0f}", GRNC, T["August"], -230, -60, C["ink"])),
             labels=(("JAN 2020", "2020-01-31"), ("APR", "2020-04-15"), ("JUL", "2020-07-15")))
    tag(ctx, 540, 480, "2020", REDC, back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["white"])
    if t > T["behind"] - 0.1 and t < T["quarter"] - 0.12:
        tag(ctx, 540, 1100, "BEHIND THE HOLDER FROM APRIL ON", REDC, back(prog(t, T["behind"] - 0.1, 0.3)), 36, 0.02, C["white"])
    if t > T["quarter"] - 0.12:
        pk = back(prog(t, T["quarter"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -410, -62, 820, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"PAID +{RAW20 * 100:.0f}% MORE (SPY PRICE)"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 760), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "sad" if (e != "talk" and t > T["behind"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2006 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE LEGEND'S RULE", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"OTHER TARGETS/STOPS: +25/-8 {money(_R['v_0.25_0.08'])} · +20/-5 {money(_R['v_0.2_0.05'])} · +15/-8 {money(_R['v_0.15_0.08'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SAVED BY THE STOP."], W / 2, 470, T["Saved"] - 0.1, t, STAMP_GR, 860, 80, -0.05)
    if t > T["Then132"] - 0.1:
        stamp_box(ctx, ["THEN SUNK BY IT."], W / 2, 700, T["Then132"] - 0.1, t, C["red"], 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #69", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "neck": s_neck, "friday": s_friday, "covid": s_covid,
            "score": s_score, "verdict": s_verdict, "loop": s_loop}
RLAB = "VOLUME TRADER"
# ================================================================ #69 overrides (On-balance volume vs its 20-day average)
LCOL = (0xB2, 0x6B, 0xFF)      # THE VOLUME TRADER (violet)
LCOL = (0xFF, 0x7A, 0x2E)      # keep the strategy line orange (LESSONS 37)
HCOL = (0x4F, 0xC3, 0xF7)
VOLC = (0xB2, 0x6B, 0xFF)      # theme colour for the volume line
STAMP_GR = (0x0B, 0x8A, 0x4C)


def vol_bars(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -130, -130, 260, 260, (0x12, 0x14, 0x24), a, 22, border=C["ink"])
    hs = (60, 95, 80, 150)
    for k, h in enumerate(hs):
        hh = h * (0.85 + 0.15 * math.sin(t * 5 + k))
        card(ctx, -100 + k * 52, 100 - hh, 40, hh, VOLC if k < 3 else GRNC, a, 6, shadow=False, border=C["ink"])
    ctx.restore()


def prop_vol(ctx, x, y, px, t):
    vol_bars(ctx, x + 205, y - 200 + math.sin(t * 5) * 8, 0.62, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x1E, 0x0C, 0x36), (0x04, 0x02, 0x0A))
    god_rays(ctx, W / 2, 470, t, 0.08, VOLC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "140 TRADES", 0, 0, 220, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 600); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "LASTED 1 DAY", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 790, "SPY · ONE VOLUME LINE · 2005-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e, prop=prop_vol)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "grad", lambda e: "shock", prop=prop_vol)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #69", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="THE TEN BEST DAYS", hidden="IN?  OUT?  ?? OF 10"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2009-12-31")
CUR1 = di("2008-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["obvline"], di("2006-06-30")), (SC["crashes"], CUR1)])


def legend69(ctx, box):
    bx, by, bw, bh = box
    rect(ctx, bx + 20, by + 18, 26, 10, LCOL); text(ctx, "VOLUME TRADER", bx + 55, by + 28, 22, LCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 48, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 58, 22, HCOL, 1, MONO, True, "left")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trust"] - 0.1, T["Or"] - 0.2, "TRUST VOLUME", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, years=(2005, 2006, 2007, 2008, 2009), bands=False)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], VOLC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


OB0, OB1 = di("2016-01-04"), di("2016-07-29")


def obv_chart(ctx, t, i0, i1, up, box, a=1.0, show_ma=True, dots=True):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    up = max(i0 + 2, min(up, i1))
    h1 = bh * 0.45; box1 = (bx, by, bw, h1); box2 = (bx, by + h1 + 30, bw, bh - h1 - 30)
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.98, float(RAWC[i0:i1 + 1].max()) * 1.02
    xs, ys = series_xy(RAWC, i0, i1, up, box1, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, a, glow=True)
    text(ctx, "SPY PRICE", bx + 10, by + 26, 22, C["white"], 0.7 * a, MONO, True, "left")
    seg = np.r_[OBV[i0:i1 + 1], OBVMA[i0:i1 + 1]]
    lo2, hi2 = float(np.nanmin(seg)), float(np.nanmax(seg)); pad = (hi2 - lo2) * 0.08; lo2 -= pad; hi2 += pad
    for i in range(i0, up):            # IN shading under the OBV panel
        if INN[i]:
            x_ = sx_of(i, i0, i1, box2); rect(ctx, x_, box2[1], bw / (i1 - i0) + 1, box2[3], GRNC, 0.12 * a)
    xo, yo = series_xy(OBV, i0, i1, up, box2, lo2, hi2, 1); poly(ctx, xo, yo, VOLC, 6, a, glow=True)
    if show_ma:
        xm, ym = series_xy(OBVMA, i0, i1, up, box2, lo2, hi2, 1); poly(ctx, xm, ym, GOLD, 4, a)
    text(ctx, "VOLUME LINE (OBV)", bx + 10, box2[1] + 26, 22, VOLC, a, MONO, True, "left")
    if show_ma:
        text(ctx, "20-DAY AVERAGE", bx + bw - 10, box2[1] + 26, 22, GOLD, a, MONO, True, "right")
    if dots:
        for i in range(i0 + 1, up):
            if INN[i] != INN[i - 1]:
                sx = sx_of(i, i0, i1, box1); sy = by + h1 - (RAWO[i] - lo) / (hi - lo) * h1
                ctx.new_path(); ctx.arc(sx, sy, 8, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC if INN[i] else REDC, a)); ctx.fill()


def s_obvline(ctx, t, s0, s1):
    grid_bg(ctx, (0x1A, 0x10, 0x30), (0x05, 0x03, 0x0C))
    up = race_idx(t, [(s0 + 0.05, OB0 + 3), (T["favorite"] + 0.6, OB1)])
    obv_chart(ctx, t, OB0, OB1, up, (130, 560, 820, 440), 1, show_ma=False, dots=False)
    tag(ctx, 540, 450, "VOLUME MOVES BEFORE PRICE?", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["onbal"] - 0.1:
        tag(ctx, 540, 1110, "ON-BALANCE VOLUME", VOLC, back(prog(t, T["onbal"] - 0.1, 0.3)), 46, 0.02, C["white"])
    bunting(ctx, "THE LINE", t, s0, [VOLC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    rows = (("LINE ABOVE ITS 20-DAY AVERAGE: BUY", GRNC, T["rises"] - 0.1, C["ink"]),
            ("LINE BELOW IT: SELL", REDC, T["drops"] - 0.1, C["white"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -460, -38, 920, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 870), fg, 1, HEAD, True, "center")
        ctx.restore()
    obv_chart(ctx, t, OB0, OB1, OB1, (130, 540, 820, 460), 1, show_ma=t > T["tday"] - 0.2, dots=t > T["buy"] - 0.1)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def day_card(ctx, cx, cy, i, r, stamp_txt, stamp_col, k, a=1.0):
    ctx.save(); ctx.translate(cx, cy)
    card(ctx, -215, -42, 430, 84, (0x1A, 0x1E, 0x2C), a, 14, border=C["ink"])
    text(ctx, DATES[i].strftime("%b %d, %Y").upper(), -195, 12, 28, C["white"], a, MONO, True, "left")
    text(ctx, f"{r * 100:+.1f}%", 60, 12, 32, GRNC if r > 0 else REDC, a, MONO, True, "left")
    if k > 0:
        ctx.save(); ctx.translate(150, 0); ctx.rotate(-0.12); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        card(ctx, -58, -26, 116, 52, stamp_col, a, 10, shadow=False, border=C["ink"])
        text(ctx, stamp_txt, 0, 12, fit(ctx, stamp_txt, 30, 104), C["white"] if stamp_col != GOLD else C["ink"], a, HEAD, True, "center")
        ctx.restore()
    ctx.restore()


def s_crashes(ctx, t, s0, s1):
    rain_bg(ctx, t)
    tag(ctx, 540, 450, "THE 10 WORST DAYS OF THE TEST", REDC, back(prog(t, T["worst"] - 0.1, 0.3)) if t > T["worst"] - 0.1 else back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    for k, i in enumerate(WORST10):
        tt = s0 + 0.15 + k * 0.1
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        cx = 300 + (k % 2) * 480; cy = 560 + (k // 2) * 100
        ks = back(prog(t, T["dodges"] - 0.1 + k * 0.12, 0.3)) if t > T["dodges"] - 0.1 else 0
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        day_card(ctx, cx, cy, i, _dr[i], "DODGED" if WORST_OUT[k] else "HELD", STAMP_GR if WORST_OUT[k] else C["red"], ks)
        ctx.restore()
    if t > T["shield"] - 0.12:
        tag(ctx, 540, 1110, f"DODGED {sum(WORST_OUT)} OF 10", GRNC, back(prog(t, T["shield"] - 0.12, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "THE CRASHES", t, s0, [C["red"], C["ink"], VOLC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["eight"]) else e)


XE2 = di("2024-12-31")
CUR2 = di("2019-12-31")


def s_bill(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2009-12-31")), (T["tiny"] + 0.5, CUR2)])
    race2(ctx, t, up, XE2, curtain=CUR2, years=(2005, 2010, 2015, 2020), box=(110, 640, 860, 330), bands=False)
    pk = back(prog(t, T["f357"] - 0.1, 0.35))
    if pk > 0:
        ctx.save(); ctx.translate(540, 480); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -330, -60, 660, 120, VOLC, 1, 22, border=C["ink"])
        text(ctx, f"{_R['n']} TRADES", 0, 26, 76, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["tiny"] - 0.1:
        r = np.array([x["r"] for x in TRS]); lw = (r <= 0).mean()
        tag(ctx, 540, 1105, f"{lw * 100:.0f}% LOSERS · AVG LOSS {r[r <= 0].mean() * 100:.1f}%", REDC, back(prog(t, T["tiny"] - 0.1, 0.3)), 36, 0.02, C["white"])
    bunting(ctx, "THE BILL", t, s0, [VOLC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["tiny"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["He"] - 0.12:
        big_title(ctx, "THOSE TEN", W / 2, 520, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 960, -0.02, 14)
        big_title(ctx, "BEST DAYS...", W / 2, 700, 160, GRNC, back(prog(t, T["best87"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        tag(ctx, 540, 450, "THE 10 BEST DAYS OF THE TEST", GRNC, back(prog(t, T["He"] - 0.12, 0.3)), 40, -0.03, C["ink"])
        for k, i in enumerate(BEST10):
            pk = back(prog(t, T["He"] - 0.1 + k * 0.06, 0.3))
            if pk <= 0:
                continue
            cx = 300 + (k % 2) * 480; cy = 560 + (k // 2) * 100
            ks = back(prog(t, T["nine"] - 0.15 + k * 0.08, 0.3)) if t > T["nine"] - 0.15 else 0
            ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
            day_card(ctx, cx, cy, i, _dr[i], "MISSED" if BEST_OUT[k] else "IN", C["red"] if BEST_OUT[k] else STAMP_GR, ks)
            ctx.restore()
        if t > T["nine"] + 0.4:
            tag(ctx, 540, 1110, f"SAT OUT {sum(BEST_OUT)} OF 10", REDC, back(prog(t, T["nine"] + 0.4, 0.3)), 50, 0.02, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def mini_zoom(ctx, t, i0, i1, up, box, label, days):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 60, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.95, float(RAWC[i0:i1 + 1].max()) * 1.04
    up = max(i0 + 2, min(up, i1))
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, 1, glow=True)
    n = 0
    for i in days:
        if i0 <= i <= up:
            sx = sx_of(i, i0, i1, box); sy = by + bh - (RAWC[i] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
            ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
            n += 1
    text(ctx, f"{label}: {n} BEST DAYS", bx + 10, by + bh + 32, 26, GOLD, 1, MONO, True, "left")


def s_inside(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x06, 0x01, 0x03))
    a0, a1 = di("2008-09-01"), di("2009-04-30"); b0, b1 = di("2020-02-03"), di("2020-05-29")
    upa = race_idx(t, [(s0 + 0.05, a0 + 3), (T["two102"], a1)])
    upb = race_idx(t, [(T["two102"] - 0.1, b0 + 3), (T["dodging"] + 0.3, b1)])
    mini_zoom(ctx, t, a0, a1, upa, (130, 470, 820, 260), "2008-09 CRASH", [i for i in BEST10 if a0 <= i <= a1])
    if t > T["two102"] - 0.15:
        mini_zoom(ctx, t, b0, b1, upb, (130, 820, 820, 220), "2020 CRASH", [i for i in BEST10 if b0 <= i <= b1])
    bunting(ctx, "SAME CRASHES", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "sad" if (e != "talk" and t > T["dodging"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE VOLUME TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"ZERO FEES: {money(_R['fee_0.0'])} · 10-DAY AVG: {money(_R['L_10'])} · 30-DAY: {money(_R['L_30'])} · 50-DAY: {money(_R['L_50'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["VOLUME TALKED."], W / 2, 470, T["Volume"] - 0.1, t, C["red"], 760, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["THE MARKET DIDN'T LISTEN."], W / 2, 700, T["bigv"] - 0.1, t, STAMP_GR, 940, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #70", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "obvline": s_obvline, "rule": s_rule, "crashes": s_crashes, "bill": s_bill,
            "remember": s_remember, "inside": s_inside, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #70 overrides (Bitcoin -10% day -> sell the S&P for a month)
LCOL = (0xFF, 0x7A, 0x2E)      # strategy line orange (LESSONS 37)
HCOL = (0x4F, 0xC3, 0xF7)
BTCC = (0xF7, 0x93, 0x1A)      # theme colour (generic coin, no logo)
STAMP_GR = (0x0B, 0x8A, 0x4C)
RLAB = "BITCOIN SELLER"
CASHC = (0xFF, 0x9F, 0x43)


def btc_coin(ctx, cx, cy, r, t, a=1.0, spin=True):
    sq = abs(math.cos(t * 2.2)) * 0.25 + 0.75 if spin else 1.0
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sq, 1)
    ctx.new_path(); ctx.arc(0, 0, r + 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["white"], 0.9 * a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(BTCC, a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.78, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0xC8, 0x6A, 0x05), a)); ctx.set_line_width(max(r * 0.08, 2)); ctx.stroke()
    text(ctx, "BTC", 0, r * 0.22, r * 0.62, C["white"], a, HEAD, True, "center", outline=max(int(r * 0.06), 2), ocol=C["ink"])
    ctx.restore()


def prop_btc(ctx, x, y, px, t):
    btc_coin(ctx, x + 200, y - 210 + math.sin(t * 5) * 8, 62, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x12, 0x04), (0x06, 0x02, 0x01))
    god_rays(ctx, W / 2, 470, t, 0.08, BTCC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "BITCOIN -10%", 0, 0, fit(ctx, "BITCOIN -10%", 170, 960), C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "40 TIMES", 0, 0, 240, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 720, "IN 10 YEARS OF DATA · 2015-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)
    if show_tag and tl >= T["Today"] - 0.1:
        pk = back(prog(tl, T["Today"] - 0.1, 0.3))
        ctx.save(); ctx.translate(540, 845); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -50, 860, 100, REDC, 1, 20, border=C["ink"])
        s2 = "TODAY: BITCOIN -10%, UNDER $54,000"
        text(ctx, s2, 0, 18, fit(ctx, s2, 50, 800), C["white"], 1, HEAD, True, "center")
        ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_btc)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_btc)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #70", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE FRIDAY IN AUGUST", hidden="FRI · AUG ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2018-12-31")
CUR1 = di("2017-12-29")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["rule"], di("2015-12-31")), (SC["sells"] - 0.2, CUR1)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["Or"] - 0.2, "SELL STOCKS", "IGNORE IT", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, years=(2015, 2016, 2017, 2018), bands=True)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], BTCC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x22, 0x14, 0x06), (0x07, 0x04, 0x01))
    rows = (("BITCOIN -10% IN A DAY: SELL THE S&P", REDC, T["drops"] - 0.1, C["white"]),
            ("SIT OUT 1 MONTH, THEN BUY BACK", CASHC, T["sit"] - 0.1, C["ink"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -460, -38, 920, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 870), fg, 1, HEAD, True, "center")
        ctx.restore()
    race2(ctx, t, RACE1(t), XE1, curtain=CUR1, years=(2015, 2016, 2017, 2018), box=(110, 560, 860, 340), bands=True)
    if t < T["drops"] - 0.1:
        btc_coin(ctx, 540, 360, 70 * back(prog(t, s0, 0.3)) + 1e-3, t)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def sale_tile(ctx, cx, cy, p, k, a=1.0):
    ctx.save(); ctx.translate(cx, cy)
    col = (0x1A, 0x1E, 0x2C) if k <= 0 else (REDC if p["adj"] > 0 else STAMP_GR)
    card(ctx, -92, -40, 184, 80, col, a, 12, border=C["ink"])
    d = pd.Timestamp(p["s"])
    text(ctx, d.strftime("%b %Y").upper(), 0, -2, 26, C["white"], a, MONO, True, "center")
    if k > 0:
        s_ = "HIGHER" if p["adj"] > 0 else "CHEAPER"
        text(ctx, s_, 0, 28, 22, C["white"], a * k, TAGF, False, "center")
    ctx.restore()


def s_sells(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    tag(ctx, 540, 450, f"{len(PAIRS)} SALES · EACH BOUGHT BACK A MONTH LATER", CASHC, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    for k, p in enumerate(PAIRS):
        pk = back(prog(t, s0 + 0.1 + k * 0.05, 0.3))
        if pk <= 0:
            continue
        cx = 175 + (k % 5) * 182; cy = 560 + (k // 5) * 96
        kk = ease(prog(t, T["three"] - 0.2 + k * 0.05, 0.3)) if t > T["three"] - 0.2 else 0
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        sale_tile(ctx, cx, cy, p, kk)
        ctx.restore()
    if t > T["higher"] - 0.12:
        tag(ctx, 540, 1105, f"{sum(HIGHER)} OF {len(PAIRS)} BOUGHT BACK HIGHER", REDC, back(prog(t, T["higher"] - 0.12, 0.3)), 46, 0.02, C["white"])
    bunting(ctx, "THE SALES", t, s0, [CASHC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["stings"]) else e)


def s_covid(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2020-02-03"), di("2020-05-29")
    up = race_idx(t, [(s0 + 0.05, di("2020-03-05")), (T["ran"], I_S20 + 2), (T["bottom"] + 0.3, I_BOT20 + 3), (T["seven"] + 0.3, I_B20 + 25)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380), band=(I_S20, I_B20),
             marks=((I_S20, RAWO[I_S20], "SOLD MAR 13", REDC, T["ran"], -40, -70, C["white"]),
                    (I_BOT20, RAWC[I_BOT20], "THE BOTTOM", GOLD, T["bottom"], 40, 70, C["ink"]),
                    (I_B20, RAWO[I_B20], "BACK APR 14", GRNC, T["came68"], 40, -70, C["ink"])),
             labels=(("FEB", "2020-02-14"), ("MAR", "2020-03-16"), ("APR", "2020-04-15"), ("MAY", "2020-05-15")))
    pk = back(prog(t, T["btcs"] - 0.1, 0.3)) if t > T["btcs"] - 0.1 else 0
    if pk > 0:
        ctx.save(); ctx.translate(540, 455); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -50, 800, 100, BTCC, 1, 20, border=C["ink"])
        s_ = f"MAR 12, 2020 · BITCOIN {BTC_W20 * 100:.0f}% IN A DAY"
        text(ctx, s_, 0, 18, fit(ctx, s_, 46, 740), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["seven"] - 0.12:
        tag(ctx, 540, 1100, f"BOUGHT BACK {P20['adj'] * 100:.0f}% HIGHER", REDC, back(prog(t, T["seven"] - 0.12, 0.3)), 48, 0.02, C["white"])
    bunting(ctx, "MARCH 2020", t, s0, [C["red"], C["ink"], BTCC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["worst"]) else e)


def btc_meter(ctx, t, cx, cy, k, a=1.0):
    """horizontal bar: Bitcoin's drop vs the -10% line (scale 0..-12%)"""
    bw = 820; x0 = cx - bw / 2
    card(ctx, x0 - 30, cy - 90, bw + 60, 200, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    v = _R["aug19_drop"] * k
    xl = x0 + bw * 10 / 12
    rect(ctx, x0, cy - 20, bw, 40, (0x30, 0x34, 0x44), a)
    rect(ctx, x0, cy - 20, bw * (-v) / 0.12, 40, BTCC, a)
    for jj in range(9):
        rect(ctx, xl - 3, cy - 70 + jj * 16, 6, 9, C["white"], 0.9 * a)
    text(ctx, "THE LINE: -10.00%", xl, cy - 46, 26, C["white"], a, MONO, True, "center", outline=5, ocol=C["ink"])
    text(ctx, f"{v * 100:.2f}%", x0 + 10, cy + 72, 40, BTCC, a, MONO, True, "left", outline=6, ocol=C["ink"])


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Tw79"] - 0.12:
        big_title(ctx, "THAT FRIDAY", W / 2, 540, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "IN AUGUST...", W / 2, 720, 160, GOLD, back(prog(t, T["Fri76"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        pk = back(prog(t, T["Tw79"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 520); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -70, 800, 140, (0xF4, 0xEC, 0xD8), 1, 18, border=C["ink"])
        text(ctx, "FRIDAY · AUG 19, 2022", 0, 20, fit(ctx, "FRIDAY · AUG 19, 2022", 70, 740), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
        k = ease(prog(t, T["btc81"] - 0.1, 1.4)) if t > T["btc81"] - 0.1 else 0
        btc_meter(ctx, t, 540, 800, k, back(prog(t, T["btc81"] - 0.2, 0.3)) if t > T["btc81"] - 0.2 else 0)
        if t > T["barely"] - 0.12:
            tag(ctx, 540, 1010, "OVER THE LINE BY 0.04 POINTS", GOLD, back(prog(t, T["barely"] - 0.12, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], BTCC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    i0, i1 = di("2022-06-01"), di("2022-12-30")
    up = race_idx(t, [(s0 + 0.05, I_S22 - 5), (T["sold"], I_S22 + 2), (T["October"] + 0.2, I_B22 + 2), (T["cheaper"] + 0.3, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380), band=(I_S22, I_B22),
             marks=((I_S22, RAWO[I_S22], "SOLD MON AUG 22", REDC, T["Monday"], -20, -70, C["white"]),
                    (I_B22, RAWO[I_B22], "BACK OCT 13", GRNC, T["October"], 40, 70, C["ink"])),
             labels=(("JUN", "2022-06-15"), ("AUG", "2022-08-15"), ("OCT", "2022-10-14"), ("DEC", "2022-12-15")))
    tag(ctx, 540, 455, "SPY · SUMMER-FALL 2022", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    if t > T["sixteen"] - 0.12:
        pk = back(prog(t, T["sixteen"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -380, -62, 760, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"BOUGHT BACK {-P22['adj'] * 100:.0f}% CHEAPER"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 700), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE PAYOFF", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if (e != "talk" and t > T["sixteen"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"SAME RULE AT -7%: {money(_R['scan']['7%/21'])} · AT -15%: {money(_R['scan']['15%/21'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · FEB 2015 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE BITCOIN SELLER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["THE ALARM WORKED."], W / 2, 470, T["alarm"] - 0.1, t, STAMP_GR, 820, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["NUDGE THE 10%... IT LOSES."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 940, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #71", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "sells": s_sells, "covid": s_covid, "remember": s_remember,
            "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #71 overrides (fear gauge: buy the panic vs wait for calm)
LCOL = (0xFF, 0x7A, 0x2E)      # A = panic buyer (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # B = calm buyer (blue)
CALMC = (0x5E, 0xE6, 0xD0)
STAMP_GR = (0x0B, 0x8A, 0x4C)
CASHC = (0xFF, 0x9F, 0x43)
RLAB = "A · PANIC BUYER"


def prop_gauge(ctx, x, y, px, t):
    fear_gauge(ctx, x + 205, y - 200 + math.sin(t * 5) * 8, 0.55, t, val=0.27)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x20, 0x2A), (0x01, 0x05, 0x08))
    god_rays(ctx, W / 2, 470, t, 0.07, CALMC, 14, 1400)
    calm_sea(ctx, t, 1180, 0.5)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "FEAR: 18", 0, 0, 250, CALMC, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "TOO LATE?", 0, 0, 190, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 770, "VIX FEAR GAUGE · DEC 2, 2026 CLOSE: 18.38", C["cream"], back(prog(tl, 0.7, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_gauge)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_gauge)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #71", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE ENDLESS WAIT", hidden="?? MONTHS IN CASH"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def race71(ctx, t, up, xe, curtain=None, a=1.0, x0=X0, years=(2009, 2010, 2011), box=None):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(13000.0, 1.1 * float(max(np.nanmax(HV[x0:hi]), np.nanmax(SV[x0:hi]))))
    vmin = 0.0
    for ri, bi in zip(RA_I, RB_I):
        if x0 <= ri <= up:
            sx = sx_of(ri, x0, xe, box); rect(ctx, sx - 2, by, 4, bh, LCOL, 0.35 * a)
        if x0 <= bi <= up:
            sx = sx_of(bi, x0, xe, box); rect(ctx, sx - 2, by, 4, bh, HCOL, 0.35 * a)
    xs1, ys1 = series_xy(HV, x0, xe, up, box, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, x0, xe, up, box, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 7, a, glow=True); poly(ctx, xs2, ys2, LCOL, 8, a, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, RLAB, lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "B · CALM BUYER", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")


XE1 = di("2012-06-29")
CUR1 = di("2011-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], X0 + 30), (SC["rule"], di("2009-03-09")), (SC["rounds"] - 0.3, CUR1)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x22, 0x2A), (0x02, 0x06, 0x08))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Buy"] - 0.1, T["Or"] - 0.2, "BUY THE PANIC", "WAIT FOR CALM", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race71(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], CALMC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x0A, 0x1C, 0x26), (0x02, 0x05, 0x08))
    rows = (("A: VIX CLOSES OVER 35, BUY $10K NEXT MORNING", LCOL, T["A23"] - 0.1, C["ink"]),
            ("B: WAIT UNTIL IT CLOSES BACK UNDER 20", HCOL, T["B44"] - 0.1, C["ink"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -460, -38, 920, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 870), fg, 1, HEAD, True, "center")
        ctx.restore()
    race71(ctx, t, RACE1(t), XE1, curtain=CUR1, box=(110, 560, 860, 340))
    if t > T["last41"] - 0.1 and t < T["Twin43"]:
        tag(ctx, 540, 1110, "LAST MONTH: VIX CLOSED AT 35.89 (NOV 20)", REDC, back(prog(t, T["last41"] - 0.1, 0.3)), 34, 0.02, C["white"])
    bunting(ctx, "THE TWINS", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def round_tile(ctx, cx, cy, r, k, hide, a=1.0):
    ctx.save(); ctx.translate(cx, cy)
    col = (0x1A, 0x1E, 0x2C)
    if k > 0:
        col = (0x30, 0x30, 0x38) if hide else LCOL
    card(ctx, -150, -62, 300, 124, col, a, 14, border=C["ink"])
    d = pd.Timestamp(r["sig"])
    text(ctx, d.strftime("%b %Y").upper(), 0, -18, 34, C["white"] if k <= 0 or hide else C["ink"], a, HEAD, True, "center")
    text(ctx, f"VIX {r['vix']:.0f}", 0, 16, 26, C["white"] if k <= 0 or hide else C["ink"], a, MONO, True, "center")
    if k > 0:
        s_ = "???" if hide else "A CHEAPER"
        text(ctx, s_, 0, 50, 26, GOLD if hide else C["ink"], a * k, TAGF, False, "center")
    ctx.restore()


def s_rounds(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    storm_cloud(ctx, 860, 300, 0.6, t, 0.5)
    tag(ctx, 540, 440, "9 PANICS · 9 ROUNDS · $10K EACH", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    for k, r in enumerate(RND):
        pk = back(prog(t, s0 + 0.15 + k * 0.1, 0.3))
        if pk <= 0:
            continue
        cx = 220 + (k % 3) * 320; cy = 580 + (k // 3) * 150
        kk = ease(prog(t, T["Round"] + k * 0.18, 0.3)) if t > T["Round"] else 0
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        round_tile(ctx, cx, cy, r, kk, k == 0)
        ctx.restore()
    if t > T["better"] - 0.12:
        tag(ctx, 540, 1100, "THE PANIC BUYER PAID LESS", LCOL, back(prog(t, T["better"] - 0.12, 0.3)), 48, 0.02, C["ink"])
    bunting(ctx, "THE ROUNDS", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_y2020(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2020-01-02"), di("2021-03-31")
    up = race_idx(t, [(s0 + 0.05, I_A20 + 2), (T["year74"], I_B20x - 40), (T["paid"], I_B20x + 2), (T["third"] + 0.4, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380), band=None,
             marks=((I_A20, RAWO[I_A20], "A BUYS FEB 28", LCOL, s0 + 0.2, 60, -70, C["ink"]),
                    (I_B20x, RAWO[I_B20x], "B BUYS FEB 16, 2021", HCOL, T["paid"], -170, -70, C["ink"])),
             labels=(("2020", "2020-01-15"), ("JUL", "2020-07-15"), ("2021", "2021-01-15")))
    if up > I_A20:
        xa = sx_of(I_A20, i0, i1, (130, 560, 820, 380)); xb = sx_of(min(up, I_B20x), i0, i1, (130, 560, 820, 380))
        rect(ctx, xa, 560, xb - xa, 380, HCOL, 0.12)
    tag(ctx, 540, 455, "2020 · B WAITS FOR CALM", HCOL, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["third"] - 0.12:
        tag(ctx, 540, 1100, f"B PAID {R20['paid_adj'] * 100:.0f}% MORE", REDC, back(prog(t, T["third"] - 0.12, 0.3)), 52, 0.02, C["white"])
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["third"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    big_title(ctx, "THAT ENDLESS", W / 2, 540, 140, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
    big_title(ctx, "WAIT...", W / 2, 720, 170, GOLD, back(prog(t, T["endless83"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["Two85"] - 0.1:
        tag(ctx, 540, 900, "2008", REDC, back(prog(t, T["Two85"] - 0.1, 0.3)), 90, 0.03, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], CALMC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x0A, 0x22), (0x03, 0x02, 0x06))
    i0, i1 = di("2008-06-02"), di("2010-03-31")
    box = (130, 560, 820, 380)
    up = race_idx(t, [(s0 + 0.05, I_A08 + 2), (T["vanish"], I_LOW08 + 2), (T["fifteen103"], I_B08 - 20), (T["cheaper"], I_B08 + 2), (T["win"] + 0.3, i1)])
    if up > I_A08:
        xa = sx_of(I_A08, i0, i1, box); xb = sx_of(min(up, I_B08), i0, i1, box)
        rect(ctx, xa, box[1], xb - xa, box[3], HCOL, 0.12)
    raw_zoom(ctx, t, i0, i1, up, box, band=None,
             marks=((I_A08, RAWO[I_A08], "A BUYS SEP 18, 2008", LCOL, s0 + 0.2, 120, -70, C["ink"]),
                    (I_LOW08, RAWC[I_LOW08], f"A: {R08['A_dd'] * 100:.0f}%", REDC, T["forty95"], 40, 70, C["white"]),
                    (I_B08, RAWO[I_B08], "B BUYS DEC 23, 2009", HCOL, T["fin106"], -150, -70, C["ink"])),
             labels=(("2008", "2008-07-15"), ("2009", "2009-01-15"), ("2010", "2010-01-15")))
    tag(ctx, 540, 455, "2008-2009 · THE LONGEST WAIT", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["fifteen103"] - 0.12 and t < T["cheaper"] - 0.12:
        tag(ctx, 540, 1100, f"B IN CASH: {R08['cal_months']:.0f} MONTHS", HCOL, back(prog(t, T["fifteen103"] - 0.12, 0.3)), 50, 0.02, C["ink"])
    if t > T["cheaper"] - 0.12:
        pk = back(prog(t, T["cheaper"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, HCOL, 1, 22, border=C["ink"])
        s_ = f"B PAID {-R08['paid_adj'] * 100:.1f}% LESS · HIS ONLY WIN"
        text(ctx, s_, 0, 24, fit(ctx, s_, 60, 720), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE PAYOFF", t, s0, [HCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and T["sat99"] < t < T["cheaper"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = "VIX 40 / UNDER 20: A WINS 5-0 · VIX 35 / UNDER 25: B AHEAD BY $405"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10K PER PANIC · 9 ROUNDS · 2008-2024", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "A · THE PANIC BUYER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "B · THE CALM BUYER", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["CALM FEELS SAFE."], W / 2, 470, T["Calm129"] - 0.1, t, STAMP_GR, 760, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["IT CHARGED A FEE."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 860, 76, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #72", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "rounds": s_rounds, "y2020": s_y2020, "remember": s_remember,
            "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #72 overrides (Supertrend 10/3)
LCOL = (0xFF, 0x7A, 0x2E)
HCOL = (0x4F, 0xC3, 0xF7)
STAMP_GR = (0x0B, 0x8A, 0x4C)
CASHC = (0xFF, 0x9F, 0x43)
RLAB = "SUPERTREND TRADER"


def st_mini(ctx, cx, cy, s, t, a=1.0):
    """schematic price with a green line under, flipping to red above (not data)"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -140, -110, 280, 220, (0x0C, 0x10, 0x1C), a, 20, border=C["ink"])
    px = [-110, -70, -30, 10, 40, 70, 110]; py = [40, 10, -30, -50, -10, 30, 60]
    ctx.new_path(); ctx.move_to(px[0], py[0])
    for x_, y_ in zip(px[1:], py[1:]):
        ctx.line_to(x_, y_)
    ctx.set_source_rgba(*rgba(C["white"], a)); ctx.set_line_width(8); ctx.stroke()
    ph = (math.sin(t * 2) * 0.5 + 0.5)
    ctx.new_path(); ctx.move_to(-110, 75); ctx.line_to(-30, 35); ctx.line_to(10, 5)
    ctx.set_source_rgba(*rgba(GRNC, a)); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.move_to(40, -60); ctx.line_to(110, -40)
    ctx.set_source_rgba(*rgba(REDC, a * (0.5 + 0.5 * ph))); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def prop_st(ctx, x, y, px, t):
    st_mini(ctx, x + 205, y - 200 + math.sin(t * 5) * 8, 0.55, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x26, 0x16), (0x01, 0x06, 0x03))
    god_rays(ctx, W / 2, 470, t, 0.08, GRNC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "80 BUY SIGNALS", 0, 0, fit(ctx, "80 BUY SIGNALS", 200, 1000), GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "FOLLOW THEM?", 0, 0, fit(ctx, "FOLLOW THEM?", 170, 980), C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 770, "SPY · SUPERTREND (10, 3) · 2005-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "lab", lambda e: "shock" if e != "talk" else e, prop=prop_st)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "lab", lambda e: "shock", prop=prop_st)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #72", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE RATIO", hidden="?? OUT OF ??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2008-12-31")
CUR1 = di("2007-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], XS0 + 20), (SC["line"] - 0.2, di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x26, 0x18), (0x02, 0x08, 0x04))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One17"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trust"] - 0.1, T["Or"] - 0.2, "SUPERTREND", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One17"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, x0=XS0, years=(2006, 2007, 2008), bands=True)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One17"] else None)


def st_chart(ctx, t, i0, i1, up, box, a=1.0, dots=True, tmark=None):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    up = max(i0 + 2, min(up, i1))
    seg = np.r_[CL[i0:i1 + 1], STV[i0:i1 + 1]]
    lo, hi = float(seg.min()) * 0.98, float(seg.max()) * 1.02
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, a, glow=True)
    j = i0
    while j < up:
        k = j
        while k < up and STD[k] == STD[j]:
            k += 1
        xs2, ys2 = series_xy(STV, i0, i1, k, box, lo, hi, 1)
        n0 = j - i0
        poly(ctx, xs2[n0:], ys2[n0:], GRNC if STD[j] == 1 else REDC, 6, a)
        j = k
    if dots:
        for i in FLIPS:
            if i0 < i <= up:
                sx = sx_of(i, i0, i1, box); sy = by + bh - (OP[i] - lo) / (hi - lo) * bh
                ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC if INN[i] else REDC, a)); ctx.fill()
                ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(3); ctx.stroke()


def s_line(ctx, t, s0, s1):
    grid_bg(ctx, (0x08, 0x22, 0x16), (0x02, 0x06, 0x04))
    i0, i1 = di("2018-08-01"), di("2019-06-28")
    up = race_idx(t, [(s0 + 0.05, i0 + 5), (T["sell40"] + 0.3, i1)])
    st_chart(ctx, t, i0, i1, up, (130, 560, 820, 400), dots=t > T["buy35"] - 0.1)
    tag(ctx, 540, 450, "SUPERTREND · A LINE THAT FLIPS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    if t > T["green"] - 0.1:
        tag(ctx, 330, 1100, "GREEN UNDER = BUY", GRNC, back(prog(t, T["green"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["red"] - 0.1:
        tag(ctx, 760, 1100, "RED ABOVE = SELL", REDC, back(prog(t, T["red"] - 0.1, 0.3)), 40, 0.03, C["white"])
    bunting(ctx, "THE LINE", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2007-09-04"), di("2009-06-30")
    up = race_idx(t, [(s0 + 0.05, di("2008-01-31")), (T["t37"] + 0.4, di("2009-01-30")), (T["ahead"], i1)])
    st_chart(ctx, t, i0, i1, up, (130, 560, 820, 380))
    tag(ctx, 540, 450, "2007-2009 · THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["fourteen"] - 0.12:
        tag(ctx, 300, 1090, f"2008: {_R['y2008'] * 100:.0f}%", GRNC, back(prog(t, T["fourteen"] - 0.12, 0.3)), 50, -0.03, C["ink"])
    if t > T["t37"] - 0.12:
        tag(ctx, 770, 1090, f"MARKET: {_R['y2008_bh'] * 100:.0f}%", REDC, back(prog(t, T["t37"] - 0.12, 0.3)), 50, 0.03, C["white"])
    if t > T["way"] - 0.12:
        tag(ctx, 540, 1000, "MARCH 2009: WAY AHEAD", GOLD, back(prog(t, T["way"] - 0.12, 0.3)), 44, -0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["fourteen"]) else e)


def s_flip(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2011-06-01"), di("2013-12-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 10), (T["flipping"] + 0.4, i1)])
    st_chart(ctx, t, i0, i1, up, (130, 560, 820, 400))
    tag(ctx, 540, 450, "2011-2013 · THE MARKET CLIMBS", GRNC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    nflip = sum(1 for i in FLIPS if i0 < i <= up)
    if t > T["line73"] - 0.1:
        tag(ctx, 540, 1100, f"FLIPS: {nflip}", GOLD, back(prog(t, T["line73"] - 0.1, 0.3)), 52, 0.02, C["ink"])
    bunting(ctx, "FLIP, FLIP, FLIP", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_flag)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Every"] - 0.12:
        big_title(ctx, "THAT", W / 2, 560, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "RATIO...", W / 2, 740, 170, GOLD, back(prog(t, T["ratio78"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        tag(ctx, 540, 450, "EVERY SELL, THEN THE BUY BACK", C["cream"], back(prog(t, T["Every"] - 0.12, 0.3)), 38, -0.03)
        for k, (i_s, i_b, hi_) in enumerate(_BS):
            pk = back(prog(t, T["Every"] - 0.1 + k * 0.012, 0.25))
            if pk <= 0:
                continue
            cx = 160 + (k % 10) * 84; cy = 560 + (k // 10) * 66
            kk = t > T["Three"] - 0.15 + k * 0.012
            col = (0x30, 0x34, 0x44) if not kk else (REDC if hi_ else GRNC)
            ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -32, -26, 64, 52, col, 1, 10, shadow=False, border=C["ink"])
            ctx.restore()
        if t > T["higher"] - 0.12:
            tag(ctx, 540, 1110, f"{_R['rebuy_higher']} OF {_R['rebuys']} BUYBACKS COST MORE", REDC, back(prog(t, T["higher"] - 0.12, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


XE2 = di("2015-12-31")
CUR2 = di("2014-12-31")


def s_leak(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x16, 0x2A), (0x02, 0x04, 0x08))
    up = race_idx(t, [(s0 + 0.05, di("2010-12-31")), (T["August"], I_LAST), (T["again"] + 0.3, CUR2)])
    race2(ctx, t, up, XE2, curtain=CUR2, x0=XS0, years=(2005, 2008, 2011, 2014), box=(110, 560, 860, 360), bands=True)
    if t > T["August"] - 0.1:
        tag(ctx, 540, 450, "LAST DAY IN FRONT: AUG 30, 2013", GOLD, back(prog(t, T["August"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["slice"] - 0.5 and t < T["After"] - 0.1:
        tag(ctx, 540, 450, "EACH FLIP: A SMALL SLICE", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    bunting(ctx, "THE LEAK", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["never"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"ATR 7: {money(_R['variants']['7/3'])} · MULTIPLIER 2: {money(_R['variants']['10/2'])} · ZERO FEES: {money(_R['fee0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · APR 2005 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE SUPERTREND TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["GREEN LINE, RED LINE."], W / 2, 470, T["Green"] - 0.1, t, STAMP_GR, 880, 78, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["SAME SLOW LEAK."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #73", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "line": s_line, "y2008": s_y2008, "flip": s_flip, "remember": s_remember,
            "leak": s_leak, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #73 overrides (Sahm rule recession alarm)
LCOL = (0xFF, 0x7A, 0x2E)
HCOL = (0x4F, 0xC3, 0xF7)
STAMP_GR = (0x0B, 0x8A, 0x4C)
CASHC = (0xFF, 0x9F, 0x43)
RLAB = "ALARM SELLER"


def prop_bell(ctx, x, y, px, t):
    bell(ctx, x + 200, y - 210 + math.sin(t * 5) * 6, 0.55, t)


def sahm_chart(ctx, t, i0, i1, up, box, a=1.0, cap=2.5, years=(), dots=(), label_line=True):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    lo, hi = -0.5, cap
    up = max(i0 + 2, min(up, i1))
    vals = np.clip(SAHM, lo, hi)
    yl = by + bh - (0.5 - lo) / (hi - lo) * bh
    rect(ctx, bx, by, bw, yl - by, REDC, 0.10 * a)
    for jj in range(int(bw / 40)):
        rect(ctx, bx + jj * 40, yl - 2, 22, 4, REDC, 0.85 * a)
    if label_line:
        text(ctx, "ALARM LINE 0.50", bx + bw - 10, yl - 12, 24, REDC, a, MONO, True, "right")
    xs, ys = series_xy(vals, i0, i1, up, box, lo, hi, 1)
    poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    # red where the alarm is ringing
    j = i0
    while j < up:
        if SAHM[j] >= 0.5:
            k = j
            while k < up and SAHM[k] >= 0.5:
                k += 1
            xs2, ys2 = series_xy(vals, i0, i1, k, box, lo, hi, 1)
            n0 = j - i0
            poly(ctx, xs2[n0:], ys2[n0:], REDC, 8, a)
            j = k
        j += 1
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), i0, i1, box), by + bh + 42, 24, C["white"], 0.75 * a, MONO, True, "center")
    for i, tt in dots:
        if up >= i and t > tt - 0.12:
            sx = sx_of(i, i0, i1, box); sy = by + bh - (min(SAHM[i], hi) - lo) / (hi - lo) * bh
            pk = back(prog(t, tt - 0.12, 0.3))
            ctx.new_path(); ctx.arc(sx, sy, 16 * max(pk, 0.01), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill()
            ctx.new_path(); ctx.arc(sx, sy, 16 * max(pk, 0.01), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(4); ctx.stroke()
    if cap < float(np.nanmax(SAHM[i0:up + 1])):
        text(ctx, f"(CAPPED AT {cap:.1f})", bx + 10, by + 30, 20, C["grey"], 0.8 * a, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2E, 0x08, 0x10), (0x07, 0x01, 0x03))
    god_rays(ctx, W / 2, 470, t, 0.08, REDC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 250); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "JOBS DAY:", 0, 0, 130, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 470); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "JOBLESS +0.5", 0, 0, fit(ctx, "JOBLESS +0.5", 190, 1000), GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 680); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "SELL?", 0, 0, 180, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 830, "JOBS REPORT · DEC 4, 2026 · LAST READ: 4.1%", C["cream"], back(prog(tl, 0.8, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_bell)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_bell)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #73", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="THE 2020 ALARM", hidden="RANG: ??? 2020"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2008-12-31")
CUR1 = di("2007-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["sahm"] - 0.2, di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x26, 0x0A, 0x14), (0x07, 0x02, 0x04))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell9"] - 0.1, T["Or"] - 0.2, "SELL", "SIT TIGHT", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, x0=0, years=(2005, 2006, 2007, 2008), bands=True)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_sahm(ctx, t, s0, s1):
    grid_bg(ctx, (0x22, 0x0C, 0x14), (0x06, 0x02, 0x04))
    i0, i1 = 0, N - 1
    up = race_idx(t, [(s0 + 0.05, di("2006-01-03")), (T["report"] + 0.3, i1)])
    sahm_chart(ctx, t, i0, i1, up, (130, 560, 820, 380), years=(2005, 2010, 2015, 2020, 2024))
    tag(ctx, 540, 450, "THE SAHM RULE · A RECESSION ALARM", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    if t > T["report"] - 0.12:
        tag(ctx, 540, 1100, "BUILT FROM THE JOBS REPORT", GOLD, back(prog(t, T["report"] - 0.12, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "THE ALARM", t, s0, [REDC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    for k, (lab, col, fg, tt, y) in enumerate((("RINGS (0.50+) = SELL", REDC, C["white"], T["rings"], 560),
                                                ("QUIET (UNDER 0.50) = BUY BACK", GRNC, C["ink"], T["quiet"], 760))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.025 if k == 0 else 0.025); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -75, 880, 150, col, 1, 24, border=C["ink"])
        text(ctx, lab, 0, 28, fit(ctx, lab, 76, 820), fg, 1, HEAD, True, "center")
        ctx.restore()
    ring = t < T["quiet"] - 0.1
    bell(ctx, 540, 1000, 0.85 * back(prog(t, s0 + 0.05, 0.35)) + 1e-3, t if ring else 0.0, 1.0 if ring else 0.55)
    bunting(ctx, "THE RULE", t, s0, [REDC, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    x0, xe = di("2007-01-03"), di("2010-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["May54"], Z_S08 + 3), (T["twice"], Z_LOW09), (T["Then67"], Z_LOW09 + 40)])
    race2(ctx, t, up, xe, x0=x0, years=(2007, 2008, 2009, 2010), box=(110, 560, 860, 360), bands=True)
    tag(ctx, 540, 450, "2008 · THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["May54"] - 0.12:
        tag(ctx, 320, 1095, "ALARM: MAY 2008", REDC, back(prog(t, T["May54"] - 0.12, 0.3)), 44, -0.03, C["white"])
    if t > T["twice"] - 0.12:
        r = _R["maxlead"]["ratio"]
        tag(ctx, 560, 1005, f"MARCH 2009: {r:.1f}X THE MONEY", GOLD, back(prog(t, T["twice"] - 0.12, 0.3)), 40, 0.03, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["twice"]) else e)


def s_quiet(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x10, 0x26), (0x02, 0x03, 0x08))
    stars(ctx, t, 60, 160, 1200, 11, 0.8)
    i0, i1 = di("2008-01-02"), di("2020-02-28")
    up = race_idx(t, [(s0 + 0.05, di("2010-06-30")), (T["ring73"], i1)])
    sahm_chart(ctx, t, i0, i1, up, (130, 560, 820, 360), years=(2008, 2011, 2014, 2017, 2020), label_line=False)
    yrs = int(clamp((t - s0) / max(0.5, T["ring73"] - s0)) * 12 + 1e-6)
    tag(ctx, 540, 450, f"YEARS WITHOUT A RING: {yrs}", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "SILENCE", t, s0, [C["grey"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x06), (0x08, 0x03, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["It79"] - 0.12:
        big_title(ctx, "THAT", W / 2, 560, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "2020 ALARM...", W / 2, 740, 160, REDC, back(prog(t, T["tw76"] - 0.1, 0.35)), 980, 0.02, 14)
        bell(ctx, 540, 1000, 0.7 * back(prog(t, T["alarm78"] - 0.1, 0.3)) + 1e-3, t)
    else:
        i0, i1 = di("2020-01-02"), di("2020-07-31")
        up = race_idx(t, [(T["It79"], di("2020-03-31")), (T["seven"], Z_S20 + 2), (T["bottom87"] + 0.3, i1)])
        raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380),
                 marks=((Z_BOT20, RAWC[Z_BOT20], f"BOTTOM · MAR 23 · ${RAWC[Z_BOT20]:.0f}", GRNC, T["It79"] + 0.3, 150, 60, C["ink"]),
                        (Z_S20, RAWO[Z_S20], f"ALARM · SOLD MAY 11 · ${RAWO[Z_S20]:.0f}", REDC, T["May82"], -120, -70, C["white"])),
                 labels=(("FEB", "2020-02-14"), ("APR", "2020-04-15"), ("JUN", "2020-06-15")))
        tag(ctx, 540, 450, "2020 · SPY PRICE", C["cream"], back(prog(t, T["It79"] - 0.1, 0.3)), 40, -0.03)
        if t > T["seven"] - 0.12:
            tag(ctx, 540, 1100, "7 WEEKS AFTER THE BOTTOM", GOLD, back(prog(t, T["seven"] - 0.12, 0.3)), 46, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_buyback(ctx, t, s0, s1):
    bg_fill(ctx, (0x16, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2020-03-02"), di("2021-06-30")
    up = race_idx(t, [(s0 + 0.05, Z_S20 + 5), (T["bought"], Z_B21), (T["higher99"], i1)])
    rt = RT73[1]
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(Z_S20, Z_B21),
             marks=((Z_S20, RAWO[Z_S20], f"SOLD · ${RAWO[Z_S20]:.0f}", REDC, s0 + 0.1, 30, 80, C["white"]),
                    (Z_B21, RAWO[Z_B21], f"BACK MAY 2021 · ${RAWO[Z_B21]:.0f}", GRNC, T["bought"], -200, -60, C["ink"])),
             labels=(("2020", "2020-03-16"), ("2021", "2021-01-15")))
    tag(ctx, 540, 450, "2020-2021 · IN CASH FOR A YEAR", CASHC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["f45"] - 0.12 and t < T["His"] - 0.05:
        s_ = f"PAID +{rt['adj'] * 100:.0f}% MORE (RAW PRICE +{rt['raw'] * 100:.0f}%)"
        tag(ctx, 540, 1095, s_, REDC, back(prog(t, T["f45"] - 0.12, 0.3)), 38, 0.02, C["white"])
    if t > T["His"] - 0.05:
        stamp_box(ctx, ["HIS LEAD: GONE."], W / 2, 1060, T["lead"] - 0.05, t, C["red"], 760, 70, -0.04)
    bunting(ctx, "THE BUY BACK", t, s0, [LCOL, C["ink"], REDC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if (e != "talk" and t > T["f45"]) else e)


def s_y2024(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x1E, 0x24), (0x01, 0x05, 0x07))
    i0, i1 = di("2024-04-01"), di("2024-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2024-07-31")), (T["rang106"], Z_S24 + 2), (T["climbing"], i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(Z_S24, Z_B24),
             marks=((Z_S24, RAWO[Z_S24], f"ALARM · SOLD AUG 12 · ${RAWO[Z_S24]:.0f}", REDC, T["rang106"], 0, 90, C["white"]),
                    (Z_B24, RAWO[Z_B24], f"BACK NOV 11 · ${RAWO[Z_B24]:.0f}", GRNC, T["climbing"], -150, -60, C["ink"])),
             labels=(("MAY", "2024-05-15"), ("AUG", "2024-08-15"), ("NOV", "2024-11-15")))
    tag(ctx, 540, 450, "2024 · IT RINGS AGAIN", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["False_"] - 0.1:
        stamp_box(ctx, ["FALSE ALARM."], W / 2, 1075, T["False_"] - 0.1, t, C["red"], 600, 72, 0.04)
    bunting(ctx, "2024", t, s0, [REDC, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "shock" if (e != "talk" and t > T["False_"]) else e, prop=prop_bell if t < T["False_"] else None)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc_ = _R["scan"]
        s_ = f"ALARM AT 0.4: {money(sc_['0.4'])} · AT 0.6: {money(sc_['0.6'])} · NO DELAY: {money(_R['lag0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · FEES INCLUDED", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "THE ALARM SELLER", money(CL_V), LCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["GREAT AT RECESSIONS."], W / 2, 470, T["Great"] - 0.1, t, STAMP_GR, 900, 74, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["BAD AT STOCKS."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 760, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #74", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "sahm": s_sahm, "rule": s_rule, "y2008": s_y2008, "quiet": s_quiet,
            "remember": s_remember, "buyback": s_buyback, "y2024": s_y2024, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #74 overrides ("double every 7 years" promise vs real money)
LCOL = (0xFF, 0x7A, 0x2E)
PCOL = (0xFF, 0xD2, 0x3F)
HCOL = PCOL
STAMP_GR = (0x0B, 0x8A, 0x4C)
RLAB = "REAL MONEY"


def x2_card(ctx, cx, cy, s, t, a=1.0, label="X2"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.08 + 0.05 * math.sin(t * 4)); ctx.scale(s, s)
    card(ctx, -95, -75, 190, 150, PCOL, a, 22, border=C["ink"])
    text(ctx, label, 0, 40, 110, C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_x2(ctx, x, y, px, t):
    x2_card(ctx, x + 200, y - 205 + math.sin(t * 5) * 6, 0.6, t)


def dashed_poly(ctx, xs, ys, col, w, a=1.0, dash=18, gap=12):
    ctx.save(); ctx.new_path(); ctx.move_to(xs[0], ys[0])
    for x_, y_ in zip(xs[1:], ys[1:]):
        ctx.line_to(x_, y_)
    ctx.set_dash([dash, gap]); ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(w); ctx.stroke(); ctx.restore()


def race74(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, ring=None, gapfill=False):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(13000.0, 1.08 * float(max(PROM[x0:hi].max(), REAL[x0:hi].max())))
    vmin = min(9000.0, 0.88 * float(min(PROM[x0:hi].min(), REAL[x0:hi].min())))
    xs1, ys1 = series_xy(PROM, x0, xe, up, box, vmin, vmax, 1)
    xs2, ys2 = series_xy(REAL, x0, xe, up, box, vmin, vmax, 1)
    if gapfill:
        ctx.new_path(); ctx.move_to(xs1[0], ys1[0])
        for x_, y_ in zip(xs1[1:], ys1[1:]):
            ctx.line_to(x_, y_)
        for x_, y_ in zip(reversed(xs2), reversed(ys2)):
            ctx.line_to(x_, y_)
        ctx.close_path(); ctx.set_source_rgba(*rgba(C["red"], 0.18 * a)); ctx.fill()
    dashed_poly(ctx, xs1, ys1, PCOL, 7, a)
    poly(ctx, xs2, ys2, LCOL, 8, a, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "grad", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if ring is not None and up >= ring[0] and t > ring[1] - 0.1:
        sx = sx_of(ring[0], x0, xe, box); sy = by + bh - (REAL[ring[0]] - vmin) / (vmax - vmin) * bh
        pk = back(prog(t, ring[1] - 0.1, 0.35))
        ctx.new_path(); ctx.arc(sx, sy, 34 * max(pk, 0.01) * (1 + 0.08 * math.sin(t * 8)), 0, 2 * math.pi)
        ctx.set_source_rgba(*rgba(GOLD)); ctx.set_line_width(7); ctx.stroke()
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, "REAL MONEY", lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 12, 10, PCOL); rect(ctx, lx + 16, ly + 30, 10, 10, PCOL)
    text(ctx, "THE PROMISE: 10%/YR", lx + 35, ly + 40, 22, PCOL, a, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0A, 0x1C, 0x34), (0x02, 0x05, 0x0C))
    god_rays(ctx, W / 2, 470, t, 0.08, PCOL, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 250); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "DOUBLE EVERY 7 YRS:", 0, 0, fit(ctx, "DOUBLE EVERY 7 YRS:", 110, 980), C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 490); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "13 YEARS", 0, 0, 240, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 700); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "BEHIND", 0, 0, 170, REDC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 850, "$10,000 IN THE S&P (SPY) · 2005-2024", C["cream"], back(prog(tl, 0.8, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e, prop=prop_x2)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "grad", lambda e: "shock", prop=prop_x2)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #74", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SPRING MORNING", hidden="??? ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XS1 = 0; XE1 = di("2008-12-31"); CUR1 = di("2007-06-29")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x1C, 0x30), (0x02, 0x05, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One13"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Caught"] - 0.1, T["Or"] - 0.2, "CAUGHT UP", "NEVER", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One13"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (SC["promise"] - 0.2, di("2006-06-30"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race74(ctx, t, up, XS1, XE1, a=rc, years=(2005, 2006, 2007, 2008), curtain=CUR1)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One13"] else None)


def s_promise(ctx, t, s0, s1):
    grid_bg(ctx, (0x10, 0x18, 0x34), (0x03, 0x05, 0x0C))
    pk = back(prog(t, s0 + 0.05, 0.35))
    if pk > 0:
        ctx.save(); ctx.translate(540, 520); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -90, 840, 180, PCOL, 1, 26, border=C["ink"])
        text(ctx, "+10% A YEAR", 0, 45, 130, C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    # schematic promise staircase: $10K -> $20K -> $40K every ~7.2 years (not data)
    q = back(prog(t, T["doubling"] - 0.15, 0.35))
    if q > 0:
        bx, by, bw, bh = 150, 700, 780, 330
        card(ctx, bx - 20, by - 20, bw + 40, bh + 60, (0x0C, 0x10, 0x1C), 0.92 * q, 16, border=C["grey"])
        k = clamp((t - T["doubling"]) / 1.2)
        xs = [bx + bw * i / 60 for i in range(int(60 * k) + 1)]
        ys = [by + bh - (1.1 ** (20 * i / 60) - 1) / (1.1 ** 20 - 1) * (bh - 30) for i in range(int(60 * k) + 1)]
        if len(xs) > 1:
            dashed_poly(ctx, xs, ys, PCOL, 8, q)
        for yy, lab in ((7.27, "$20K · YEAR 7"), (14.55, "$40K · YEAR 14")):
            fx = yy / 20
            if k >= fx:
                sx = bx + bw * fx; sy = by + bh - (1.1 ** yy - 1) / (1.1 ** 20 - 1) * (bh - 30)
                ctx.new_path(); ctx.arc(sx, sy, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
                tag(ctx, sx - 40, sy - 55, lab, C["cream"], back(prog(t, T["doubling"] + fx * 1.2, 0.3)), 26, -0.02)
    bunting(ctx, "THE PROMISE", t, s0, [PCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_x2)


def s_race(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2005-06-30")), (T["line45"] + 0.3, di("2007-10-09"))])
    race74(ctx, t, up, 0, XE1, box=(110, 560, 860, 380), years=(2005, 2006, 2007, 2008), curtain=di("2007-10-31"))
    tag(ctx, 540, 450, "$10,000 · FIRST OPEN OF 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    if t > T["racing"] - 0.1:
        tag(ctx, 540, 1105, "REAL MONEY vs THE PROMISE", GOLD, back(prog(t, T["racing"] - 0.1, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "THE RACE", t, s0, [LCOL, C["ink"], PCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    x0, xe = di("2006-01-03"), di("2010-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2008-06-30")), (T["way"], Y_WST), (SC["double"], Y_WST + 30)])
    race74(ctx, t, up, x0, xe, box=(110, 560, 860, 380), years=(2006, 2007, 2008, 2009, 2010), gapfill=True)
    tag(ctx, 540, 450, "2008 · THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["way"] - 0.12:
        s_ = f"MARCH 2009: {_R['worst_ratio'] * 100:.0f}% OF THE PROMISE"
        tag(ctx, 540, 1105, s_, REDC, back(prog(t, T["way"] - 0.12, 0.3)), 42, 0.02, C["white"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["way"]) else e)


def s_double(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x16, 0x06), (0x07, 0x04, 0x01))
    stars(ctx, t, 30, 180, 1150, 3, 0.4)
    tag(ctx, 540, 450, "THE FIRST DOUBLE: $10K TO $20K", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    bx, bw = 150, 780
    for k, (lab, yrs, col, tt, y) in enumerate((("PROMISED", 7.27, PCOL, s0 + 0.1, 600), ("REAL", _R["double_years"], LCOL, T["Nine"] - 0.1, 800))):
        if t < tt:
            continue
        g = ease(prog(t, tt, 0.8))
        w = bw * (yrs / 10.5) * g
        text(ctx, lab, bx, y - 30, 40, col, 1, HEAD, True, "left", outline=8, ocol=C["ink"])
        card(ctx, bx, y, max(w, 10), 90, col, 1, 18, border=C["ink"])
        if g > 0.6:
            s_ = f"{yrs * g:.1f} YEARS"
            text(ctx, s_, bx + max(w, 10) - 20, y + 64, 52, C["ink"], 1, HEAD, True, "right")
    if t > T["not62"] - 0.1:
        stamp_box(ctx, ["NOT SEVEN."], W / 2, 1060, T["not62"] - 0.1, t, C["red"], 560, 72, -0.04)
    bunting(ctx, "DOUBLE?", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if (e != "talk" and t > T["Nine"]) else e)


def s_closing(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x1E, 0x18), (0x02, 0x06, 0x05))
    up = race_idx(t, [(s0 + 0.05, di("2016-12-30")), (SC["remember"], di("2020-12-31"))])
    race74(ctx, t, up, 0, di("2021-12-31"), box=(110, 560, 860, 380), years=(2005, 2009, 2013, 2017, 2021), gapfill=True,
           curtain=di("2021-01-04"))
    tag(ctx, 540, 450, "THE GAP STARTS CLOSING", GRNC, back(prog(t, s0 + 0.05, 0.3)), 42, -0.03, C["ink"])
    bunting(ctx, "CLOSING IN", t, s0, [GRNC, C["ink"], PCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def cal_page74(ctx, cx, cy, s, mon, day, yr, a=1.0, rot=-0.05):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -170, -190, 340, 380, C["cream"], a, 22, border=C["ink"])
    rect(ctx, -170, -190, 340, 90, REDC, a)
    text(ctx, mon, 0, -122, 66, C["white"], a, HEAD, True, "center")
    text(ctx, day, 0, 80, 190, C["ink"], a, HEAD, True, "center")
    text(ctx, yr, 0, 160, 50, C["ink"], a, MONO, True, "center")
    ctx.restore()


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x26, 0x10), (0x04, 0x08, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["April"] - 0.12:
        big_title(ctx, "THAT SPRING", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "MORNING...", W / 2, 790, 170, GRNC, back(prog(t, T["spring71"] - 0.05, 0.35)), 980, 0.02, 14)
    else:
        pk = back(prog(t, T["April"] - 0.12, 0.35))
        cal_page74(ctx, 540, 780, max(pk, 1e-3) * 1.1, "APRIL", "15", "2021" if t > T["tw75"] - 0.1 else "20??", 1.0, -0.05 + 0.03 * math.sin(t * 3))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_touch(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    x0, xe = di("2020-01-02"), di("2021-08-31")
    up = race_idx(t, [(s0 + 0.05, di("2020-12-31")), (T["touches"], Y_CAU), (T["line91"] + 0.3, Y_CAU + 20)])
    race74(ctx, t, up, x0, xe, box=(110, 560, 860, 380), years=(2020, 2021), ring=(Y_CAU, T["touches"]), gapfill=True)
    tag(ctx, 540, 450, "APRIL 15, 2021", GRNC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["seven84"] - 0.1:
        tag(ctx, 540, 1105, "FIRST TIME SINCE NOV 2007", GOLD, back(prog(t, T["seven84"] - 0.1, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "CAUGHT UP?", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if (e != "talk" and t > T["touches"]) else e)


def s_y2022(ctx, t, s0, s1):
    bg_fill(ctx, (0x16, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    x0, xe = di("2021-01-04"), di("2024-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2021-12-31")), (T["below"] + 0.3, di("2022-12-30")), (SC["score"], di("2023-06-30"))])
    race74(ctx, t, up, x0, xe, box=(110, 560, 860, 380), years=(2021, 2022, 2023, 2024), gapfill=True, curtain=di("2023-07-03"))
    tag(ctx, 540, 450, "2022 · THE BEAR MARKET", REDC, back(prog(t, s0 + 0.05, 0.3)), 42, -0.03, C["white"])
    if t > T["knocks"] - 0.1:
        tag(ctx, 540, 1105, "BELOW THE PROMISE AGAIN", REDC, back(prog(t, T["knocks"] - 0.1, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "2022", t, s0, [C["red"], C["ink"], PCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["knocks"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=PCOL)
        s_ = f"REAL: {_R['cagr'] * 100:.1f}%/YR · ALL 7.2-YEAR SPANS SINCE 2005: {_R['win72_pct'] * 100:.0f}% DOUBLED"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · JAN 2005 - DEC 2024", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE PROMISE (10% A YEAR)", money(BH_V), PCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "THE REAL MONEY (SPY)", money(CL_V), LCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["IT KEPT ITS WORD."], W / 2, 470, T["kept"] - 0.1, t, STAMP_GR, 860, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["ON ITS OWN SCHEDULE."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 900, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #75", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "promise": s_promise, "race": s_race, "y2008": s_y2008, "double": s_double,
            "closing": s_closing, "remember": s_remember, "touch": s_touch, "y2022": s_y2022, "score": s_score, "verdict": s_verdict,
            "loop": s_loop}
# ================================================================ #75 overrides (floor-trader pivot points, S1 day trade)
LCOL = (0xFF, 0x7A, 0x2E)
HCOL = (0x4F, 0xC3, 0xF7)
NFCOL = (0x8A, 0xF5, 0xC0)
STAMP_GR = (0x0B, 0x8A, 0x4C)
NICK = (0xC9, 0xCE, 0xD6)


def nickel_coin(ctx, cx, cy, s, t, a=1.0, label="5¢"):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s * (0.8 + 0.2 * abs(math.cos(t * 2.2))), s)
    ctx.new_path(); ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(NICK, a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 72, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0xA8, 0xAE, 0xB8), a)); ctx.set_line_width(6); ctx.stroke()
    text(ctx, "5C", 0, 30, 86, C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_nickel(ctx, x, y, px, t):
    nickel_coin(ctx, x + 200, y - 205 + math.sin(t * 5) * 6, 0.5, t)


def race75(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, show_acc=True, show_nf=False):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    ser = ([ACC] if show_acc else []) + ([NOFEE] if show_nf else [])
    vmax = max(12500.0, 1.08 * max(float(s_[x0:hi].max()) for s_ in ser))
    vmin = min(7500.0, 0.85 * min(float(s_[x0:hi].min()) for s_ in ser))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.35)
    text(ctx, "$10K START", bx + 8, yb - 10, 20, C["white"], 0.7, MONO, True, "left")
    if show_nf:
        xs, ys = series_xy(NOFEE, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, NFCOL, 7, a, glow=True)
        mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "grad", t, "neutral", False, True)
    if show_acc:
        xs, ys = series_xy(ACC, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, LCOL, 8, a, glow=True)
        mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    if show_acc:
        rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, "PIVOT DAY TRADER", lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left"); ly += 30
    if show_nf:
        rect(ctx, lx, ly, 26, 10, NFCOL); text(ctx, "SAME TRADES, NO FEES", lx + 35, ly + 10, 22, NFCOL, a, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0C, 0x24, 0x2A), (0x02, 0x06, 0x08))
    god_rays(ctx, W / 2, 470, t, 0.08, NFCOL, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 380); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "2,206", 0, 0, 290, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 630); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "DAY TRADES", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 800, "SPY · ONE FAMOUS LINE · 2005-2024", C["cream"], back(prog(tl, 0.8, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_nickel)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_nickel)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #75", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE NICKEL", hidden="$0.0? PER $???"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2008-12-31"); CUR1 = di("2006-12-29")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x26), (0x02, 0x06, 0x08))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["A12"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Profit"] - 0.1, T["Or"] - 0.2, "PROFIT", "LOSS", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["A12"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (SC["pivots"] - 0.2, di("2005-09-30"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race75(ctx, t, up, 0, XE1, a=rc, years=(2005, 2006, 2007, 2008), curtain=CUR1)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], NFCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["A12"] else None)


def cndl(ctx, x, o, h, l, c, w=70, a=1.0):
    col = GRNC if c >= o else REDC
    ctx.new_path(); ctx.move_to(x, h); ctx.line_to(x, l); ctx.set_source_rgba(*rgba(C["white"], a)); ctx.set_line_width(6); ctx.stroke()
    card(ctx, x - w / 2, min(o, c), w, max(abs(c - o), 6), col, a, 6, shadow=False, border=C["ink"])


def s_pivots(ctx, t, s0, s1):
    grid_bg(ctx, (0x0C, 0x20, 0x28), (0x02, 0x06, 0x08))
    tag(ctx, 540, 450, "PIVOT POINTS · A DAY TRADER CLASSIC", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    # schematic: yesterday's candle and the lines it creates (not data)
    k = back(prog(t, s0 + 0.1, 0.35))
    cndl(ctx, 230, 760, 600, 930, 700, 90, max(k, 0.01))
    for lab, yy, tt, col in (("HIGH", 600, T["high"], C["white"]), ("LOW", 930, T["low"], C["white"]), ("CLOSE", 700, T["close29"], C["white"])):
        if t > tt - 0.1:
            text(ctx, lab, 300, yy + 10, 30, col, back(prog(t, tt - 0.1, 0.3)), MONO, True, "left")
    lines = (("R1", 620, C["grey"]), ("PIVOT", 745, GOLD), ("S1 · BUY ZONE", 870, GRNC))
    for j, (lab, yy, col) in enumerate(lines):
        p = ease(prog(t, T["lines"] + j * 0.45, 0.4))
        if p <= 0:
            continue
        for jj in range(int(13 * p)):
            rect(ctx, 440 + jj * 40, yy - 3, 24, 6, col, 0.95)
        text(ctx, lab, 960, yy - 14, 30, col, p, MONO, True, "right")
    bunting(ctx, "THE LINES", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    yS = 820
    for jj in range(22):
        rect(ctx, 140 + jj * 40, yS - 3, 24, 6, GRNC, 0.95)
    text(ctx, "S1", 980, yS + 10, 30, GRNC, 1, MONO, True, "right")
    # schematic intraday path dipping to S1 then drifting to the close
    k = clamp((t - T["dips"] + 0.2) / 1.6)
    pts = [(140, 640), (230, 700), (300, 690), (380, 760), (450, 820), (530, 780), (620, 800), (700, 740), (790, 770), (880, 720), (950, 735)]
    n = max(2, int(len(pts) * k))
    if t > T["dips"] - 0.3:
        poly(ctx, [p_[0] for p_ in pts[:n]], [p_[1] for p_ in pts[:n]], C["white"], 6, 1, glow=True)
    if t > T["buy40"] - 0.1:
        ctx.new_path(); ctx.arc(450, 820, 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill()
        tag(ctx, 450, 920, "BUY AT S1", GRNC, back(prog(t, T["buy40"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["sell45"] - 0.1:
        ctx.new_path(); ctx.arc(950, 735, 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        tag(ctx, 780, 600, "SELL AT THE BELL", REDC, back(prog(t, T["sell45"] - 0.1, 0.3)), 40, 0.03, C["white"])
    if t > T["closing"] - 0.2:
        bell(ctx, 950, 1040, 0.55 * back(prog(t, T["closing"] - 0.2, 0.3)) + 1e-3, t)
    tag(ctx, 540, 450, "ONE DAY · IN AND OUT", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_test(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2005-12-30")), (SC["fires"], di("2007-12-31"))])
    race75(ctx, t, up, 0, di("2010-12-31"), box=(110, 560, 860, 380), years=(2005, 2007, 2009), curtain=di("2008-01-02"))
    tag(ctx, 540, 450, "$10,000 · SPY · 20 YEARS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    bunting(ctx, "THE TEST", t, s0, [LCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_fires(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x10, 0x06), (0x07, 0x03, 0x01))
    tag(ctx, 540, 450, "IT FIRES ON 4 OF EVERY 10 DAYS", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    lit = (1, 3, 6, 8)
    for k in range(10):
        pk = back(prog(t, s0 + 0.1 + k * 0.06, 0.3))
        if pk <= 0:
            continue
        cx = 150 + (k % 5) * 195; cy = 640 + (k // 5) * 230
        on = k in lit and t > T["four56"] - 0.1
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -80, -95, 160, 190, GOLD if on else (0x30, 0x34, 0x44), 1, 16, border=C["ink"])
        text(ctx, "DAY", 0, -40, 28, C["ink"] if on else C["grey"], 1, MONO, True, "center")
        text(ctx, str(k + 1), 0, 50, 90, C["ink"] if on else C["grey"], 1, HEAD, True, "center")
        ctx.restore()
    n = int(clamp((t - s0) / max(0.5, s1 - s0)) * _R["trades"])
    text(ctx, f"TRADES: {n:,}", 540, 1120, 50, C["white"], 1, MONO, True, "center", outline=8, ocol=C["ink"])
    bunting(ctx, "HOW OFTEN?", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e)


def s_bleed(ctx, t, s0, s1):
    rain_bg(ctx, t)
    # win meter (with fees)
    wr = _R["winrate"]
    g = ease(prog(t, s0 + 0.05, 0.8))
    card(ctx, 140, 470, 800, 90, (0x10, 0x12, 0x1C), 1, 20, border=C["grey"])
    card(ctx, 140, 470, max(800 * wr * g, 10), 90, LCOL, 1, 20, border=C["ink"])
    for jj in range(4):
        rect(ctx, 538, 460 + jj * 30, 4, 18, C["white"], 0.9)
    text(ctx, f"WINS: {wr * 100 * g:.0f}%", 160, 530, 46, C["ink"], 1, HEAD, True, "left")
    text(ctx, "HALF", 560, 610, 26, C["white"], 0.8, MONO, True, "left")
    for k, y in enumerate(range(2005, 2025)):
        tt = T["Eighteen"] - 0.1 + k * 0.05
        pk = back(prog(t, tt, 0.25))
        if pk <= 0:
            continue
        r_ = YR75[str(y)] if str(y) in YR75 else YR75[y]
        cx = 175 + (k % 5) * 182; cy = 700 + (k // 5) * 105
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -80, -42, 160, 84, GRNC if r_ >= 0 else REDC, 1, 12, border=C["ink"])
        text(ctx, str(y), 0, 14, 40, C["ink"] if r_ >= 0 else C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE BLEED", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if (e != "talk" and t > T["Eighteen"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x22, 0x10), (0x08, 0x06, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Every"] - 0.12:
        big_title(ctx, "THAT", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "NICKEL...", W / 2, 790, 180, NICK, back(prog(t, T["nickel75"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        nickel_coin(ctx, 540, 720, 1.5 * back(prog(t, T["Every"] - 0.1, 0.35)) + 1e-3, t)
        if t > T["five"] - 0.1:
            tag(ctx, 540, 470, "$0.05 PER $100 (0.05%)", GOLD, back(prog(t, T["five"] - 0.1, 0.3)), 44, -0.03, C["ink"])
        if t > T["in84"] - 0.1:
            tag(ctx, 540, 1000, "WHEN YOU BUY · AND WHEN YOU SELL", C["cream"], back(prog(t, T["in84"] - 0.1, 0.3)), 36, 0.02)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], NICK, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_paid(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x08, 0x10), (0x06, 0x02, 0x04))
    god_rays(ctx, W / 2, 700, t, 0.06, REDC, 12, 1200)
    k = clamp((t - T["Until"]) / max(0.5, T["times"] + 0.3 - T["Until"]))
    n = int(k * _R["payments"])
    text(ctx, "PAID", W / 2, 560, 110, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    text(ctx, f"{n:,}", W / 2, 800, 230, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    text(ctx, "TIMES", W / 2, 960, 110, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    for q in range(int(k * 14)):
        nickel_coin(ctx, 150 + (q * 137) % 800, 1080 + (q % 3) * 18, 0.28, t + q)
    bunting(ctx, "TINY?", t, s0, [C["red"], C["ink"], NICK, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_nofee(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    up = race_idx(t, [(s0 + 0.05, di("2012-12-31")), (T["ten103"], N - 1)])
    race75(ctx, t, up, 0, N - 1, box=(110, 560, 860, 380), years=(2005, 2010, 2015, 2020, 2024), show_acc=False, show_nf=True)
    if t < T["Zero"] - 0.1:
        tag(ctx, 540, 450, "SAME 2,206 TRADES · NO NICKEL", NFCOL, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["ten103"] - 0.1:
        tag(ctx, 540, 1105, f"NO FEES: {money(_R['nofee'])}", NFCOL, back(prog(t, T["ten103"] - 0.1, 0.3)), 46, 0.02, C["ink"])
    if t > T["Zero"] - 0.1:
        stamp_box(ctx, ["ZERO EDGE."], W / 2, 470, T["Zero"] - 0.1, t, C["red"], 560, 74, -0.04)
    bunting(ctx, "NO NICKEL", t, s0, [NFCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["Zero"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"FEE 0.01%: {money(_R['fee1bp'])} · NO FEE: {money(_R['nofee'])} · 0.10%: {money(_R['fee10'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "PIVOT DAY TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING SPY", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["THE LINE IS REAL."], W / 2, 470, T["line124"] - 0.1, t, STAMP_GR, 860, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["THE EDGE ISN'T."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 780, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #76", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "pivots": s_pivots, "rule": s_rule, "test": s_test, "fires": s_fires, "bleed": s_bleed,
            "remember": s_remember, "paid": s_paid, "nofee": s_nofee, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #76 overrides (jobs-report twins: bad-news months vs boom months)
ACOL = (0xFF, 0x7A, 0x2E)   # Twin A (bad news)
BCOL = (0x4F, 0xC3, 0xF7)   # Twin B (boom)
HCOL = (0x22, 0xE5, 0x8B)   # holding
STAMP_GR = (0x0B, 0x8A, 0x4C)
PAPER = (0xF4, 0xEE, 0xDF)
RBOX76 = (110, 600, 860, 340)


def report_sheet(ctx, cx, cy, s, big, col, a=1.0, rot=-0.06, title="JOBS REPORT"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -150, -190, 300, 380, PAPER, a, 12, border=C["ink"])
    rect(ctx, -150, -190, 300, 62, C["ink"], a)
    text(ctx, title, 0, -147, fit(ctx, title, 34, 270, MONO), C["white"], a, MONO, True, "center")
    for j in range(4):
        rect(ctx, -115, -100 + j * 26, 230 if j % 2 else 190, 9, (0x9A, 0x90, 0x80), a)
    text(ctx, big, 0, 40, fit(ctx, big, 86, 270), col, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    if col == C["red"] or col == REDC:
        arrow_down(ctx, 0, 125, 0.42, col, a)
    else:
        arrow_up(ctx, 0, 125, 0.42, col, a)
    ctx.restore()


def prop_report(ctx, x, y, px, t):
    report_sheet(ctx, x + 205, y - 235 + math.sin(t * 5) * 6, 0.5, "-6,000", C["red"], 1, -0.12 + 0.05 * math.sin(t * 3))


def race76(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, ticks=True):
    box = box or RBOX76
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(BADV[x0:hi].max()), float(BOOMV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(BADV[x0:hi].min()), float(BOOMV[x0:hi].min())))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.35)
    text(ctx, "$10K START", bx + bw - 8, yb - 10, 20, C["white"], 0.7, MONO, True, "right")
    if ticks:
        for i in NEG_I:
            if x0 <= i <= up:
                rect(ctx, sx_of(i, x0, xe, box) - 2, by + bh - 16, 4, 16, ACOL, 0.9 * a)
        for i in BOOM_I:
            if x0 <= i <= up:
                rect(ctx, sx_of(i, x0, xe, box) - 2, by + bh - 34, 4, 16, BCOL, 0.9 * a)
    xs, ys = series_xy(BOOMV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, BCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "party", t, "neutral", False, True)
    xs, ys = series_xy(BADV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, ACOL, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, ACOL); text(ctx, "TWIN A · BAD NEWS", lx + 35, ly + 10, 22, ACOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, BCOL); text(ctx, "TWIN B · BOOM", lx + 35, ly + 40, 22, BCOL, a, MONO, True, "left")
    return vmin, vmax


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x0C, 0x10), (0x07, 0x02, 0x04))
    god_rays(ctx, W / 2, 470, t, 0.08, C["red"], 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 390); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "-6,000", 0, 0, 280, C["red"], 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 640); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "JOBS", 0, 0, 200, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 800, "2005-2024: 36 JOB-LOSS REPORTS", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if e != "talk" else e, prop=prop_report)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "doctor", lambda e: "shock", prop=prop_report)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev3"]
    tag(ctx, 160, 66, "CASE #76", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev3"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence76(ctx, cx, cy, t, a=1.0, label="THE WORST JOBS REPORT EVER", hidden="-??,???,??? JOBS"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -360, -70, 720, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -330, -22, fit(ctx, "EVIDENCE: " + label, 30, 660, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -330, 0, 660, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -330 + ((t * 0.9) % 1) * 660
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE76a = di("2010-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x10, 0x16), (0x06, 0x02, 0x04))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["worst14"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Bad6"] - 0.1, T["Or"] - 0.2, "BAD NEWS", "BOOM", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["worst14"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence76(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (s1 - 0.2, di("2006-06-30"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race76(ctx, t, up, 0, XE76a, a=rc, years=(2005, 2007, 2009), curtain=J_A08 - 40)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], ACOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["worst14"] else None)


def twin_card(ctx, cx, cy, s, lab, line1, line2, col, a=1.0, rot=-0.03):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    card(ctx, -430, -120, 860, 240, col, a, 24, border=C["ink"])
    text(ctx, lab, -400, -40, 62, C["ink"], a, HEAD, True, "left")
    text(ctx, line1, -400, 30, fit(ctx, line1, 46, 800), C["ink"], a, HEAD, True, "left")
    text(ctx, line2, -400, 90, fit(ctx, line2, 34, 800, MONO), C["ink"], a, MONO, True, "left")
    ctx.restore()


def month_strip(ctx, t, t0, y, col, lit, a=1.0):
    mon = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    for k, m in enumerate(mon):
        pk = back(prog(t, t0 + k * 0.05, 0.25))
        if pk <= 0:
            continue
        on = k in lit
        cx = 130 + k * 75
        ctx.save(); ctx.translate(cx, y); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -32, -42, 64, 84, col if on else (0x30, 0x34, 0x44), 1, 10, shadow=False, border=C["ink"])
        text(ctx, m, 0, 14, 40, C["ink"] if on else C["grey"], 1, HEAD, True, "center")
        ctx.restore()


def s_twinA(ctx, t, s0, s1):
    bg_fill(ctx, (0x26, 0x12, 0x08), (0x07, 0x03, 0x02))
    tag(ctx, 540, 450, "$10,000 EACH · SPY 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    twin_card(ctx, 540, 620, back(prog(t, T["A22"] - 0.15, 0.35)), "TWIN A", "OWNS THE S&P ONLY AFTER A JOB-LOSS REPORT",
              "BUYS THE OPEN ON REPORT DAY · OUT AT THE NEXT", ACOL)
    pk = back(prog(t, T["jobloss"] - 0.2, 0.35))
    if pk > 0:
        report_sheet(ctx, 820, 930, 0.75 * pk + 1e-3, "-JOBS", C["red"], 1, 0.06)
        month_strip(ctx, t, T["jobloss"] - 0.1, 1110, ACOL, (2, 3, 7))
    bunting(ctx, "TWIN A", t, s0, [ACOL, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_twinB(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x1C, 0x2A), (0x02, 0x05, 0x08))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    twin_card(ctx, 540, 560, 0.62, "TWIN A", "AFTER JOB LOSSES", f"{len(NEG_I)} REPORTS = {len(NEG_I)} MONTHS IN", ACOL, 1, -0.02)
    twin_card(ctx, 540, 790, back(prog(t, T["B37"] - 0.15, 0.35)), "TWIN B", "OWNS THE S&P ONLY AFTER A BLOWOUT REPORT",
              "+300,000 JOBS OR MORE · SAME TIMING", BCOL, 1, 0.02)
    pk = back(prog(t, T["three42"] - 0.2, 0.35))
    if pk > 0:
        report_sheet(ctx, 250, 1040, 0.62 * pk + 1e-3, "+300K", GRNC, 1, -0.06)
        tag(ctx, 640, 1060, f"{len(BOOM_I)} REPORTS = {len(BOOM_I)} MONTHS IN", BCOL, pk, 34, 0.02, C["ink"])
    bunting(ctx, "TWIN B", t, s0, [BCOL, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, J_A08), (T["half64"], J_LOW), (s1, J_B10 - 3)])
    vmin, vmax = race76(ctx, t, up, 0, XE76a, years=(2005, 2007, 2009), curtain=J_B10 + 5)
    tag(ctx, 540, 470, "2008: JOB LOSSES, REPORT AFTER REPORT", C["red"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["white"])
    if t > T["cut"] - 0.1:
        bx, by, bw, bh = RBOX76
        xl = sx_of(J_LOW, 0, XE76a, RBOX76); yl = by + bh - (BADV[J_LOW] - vmin) / (vmax - vmin) * bh
        stamp_box(ctx, ["CUT IN HALF"], xl + 60, yl - 120, T["cut"] - 0.1, t, C["red"], 440, 56, -0.06)
    if t > T["hasnt"] - 0.15:
        tag(ctx, 540, 1080, "TWIN B: NOT STARTED (CASH)", BCOL, back(prog(t, T["hasnt"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], ACOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["half64"]) else e)


XE76b = di("2019-12-31")


def s_boom(ctx, t, s0, s1):
    grid_bg(ctx, (0x08, 0x22, 0x1A), (0x02, 0x06, 0x05))
    up = race_idx(t, [(s0 + 0.05, J_B10 + 20), (T["still75"], J_Y18), (s1, J_Y18 + 40)])
    race76(ctx, t, up, 0, XE76b, years=(2005, 2009, 2013, 2017), curtain=J_Y18 + 60)
    tag(ctx, 540, 470, "THE HIRING BOOM · BLOWOUT REPORTS", BCOL, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    if t > T["ten77"] - 0.12:
        pk = back(prog(t, T["ten77"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, BCOL, 1, 22, border=C["ink"])
        s_ = f"JUNE 2018: TWIN B {money(BOOMV[J_Y18])}"
        text(ctx, s_, 0, 22, fit(ctx, s_, 58, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE BOOM", t, s0, [BCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if (e != "talk" and t > T["still75"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x22, 0x10), (0x08, 0x06, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["May86"] - 0.12:
        big_title(ctx, "THAT WORST", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "REPORT...", W / 2, 790, 180, C["red"], back(prog(t, T["worst83"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["May86"] - 0.1, 0.35))
        h1 = "-20,500,000 JOBS" if t > T["minus89"] - 0.1 else "MAY 8, 2020"
        newspaper(ctx, 540, 720, 1.05 * q + 1e-3, h1, "WORST JOBS REPORT EVER", 1, -0.04)
        if t > T["minus89"] - 0.1:
            tag(ctx, 540, 450, "FRIDAY, MAY 8, 2020 · 8:30 AM", GOLD, back(prog(t, T["minus89"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    i0, i1 = di("2020-02-03"), di("2020-07-31")
    box = (130, 560, 820, 360)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.93, float(RAWC[i0:i1 + 1].max()) * 1.05
    up = race_idx(t, [(s0 + 0.05, J_M20 + 1), (T["Four102"], J_E20), (s1, J_E20 + 10)])
    xa = sx_of(J_A20, i0, i1, box); xb = sx_of(min(up, J_E20), i0, i1, box)
    rect(ctx, xa, by, xb - xa, bh, ACOL, 0.20)
    text(ctx, "TWIN A OWNS", (xa + xb) / 2, by + bh - 20, 26, ACOL, 0.95, MONO, True, "center")
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for lab, d in (("FEB", "2020-02-14"), ("MAR", "2020-03-16"), ("APR", "2020-04-15"), ("MAY", "2020-05-15"), ("JUN", "2020-06-15"), ("JUL", "2020-07-15")):
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    for mi, lab, col, tt, dx, dy, ink in ((J_M20, "MAY 8 · REPORT DAY", C["red"], T["owns"], -40, 90, C["white"]),
                                         (J_E20, "JUNE 5", GRNC, T["Four102"], -40, 70, C["ink"])):
        if up >= mi and t > tt - 0.15:
            sx = sx_of(mi, i0, i1, box); sy = by + bh - (RAWO[mi] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            tag(ctx, sx + dx, sy + dy, lab, col, back(prog(t, tt - 0.15, 0.3)), 26, 0.0, ink)
    tag(ctx, 540, 470, "MAY 2020 · THE DAY OF THE REPORT", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["nine106"] - 0.12:
        pk = back(prog(t, T["nine106"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"+{L20['adj']:.0f}% IN 4 WEEKS"
        text(ctx, s_, 0, 26, fit(ctx, s_, 70, 720), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "MAY 2020", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["nine106"]) else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev3"] + 0.4:
        a = back(prog(t, T["rev3"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=BCOL)
        f2, f25 = FOOT76["200"], FOOT76["250"]
        s_ = f"BOOM >=250K ({f25[0]} MO): {money(f25[1])} · >=200K ({f2[0]} MO): {money(f2[1])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 EACH · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 425, 900, 180, f"TWIN B · BOOM ({len(BOOM_I)} MONTHS)", money(B_V), BCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 610, 900, 180, f"TWIN A · BAD NEWS ({len(NEG_I)} MONTHS)", money(A_V), ACOL, T["rev2"], t)
    redacted_counter(ctx, 90, 795, 900, 180, "JUST HOLDING SPY", money(BH_V), HCOL, T["rev3"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1125)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["BAD NEWS PAID BETTER."], W / 2, 470, T["bad129"] - 0.1, t, STAMP_GR, 900, 70, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["HOLDING PAID BEST."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 820, 76, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #77", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "twinA": s_twinA, "twinB": s_twinB, "crash": s_crash, "boom": s_boom,
            "remember": s_remember, "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #77 overrides ("Don't fight the Fed": own SPY only after cuts)
FCOL = (0xFF, 0x7A, 0x2E)   # obey-the-Fed investor
HCOL = (0x4F, 0xC3, 0xF7)   # holder
OPC = (0xC0, 0x8A, 0xFF)    # the opposite twin
CASHC77 = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
MARBLE = (0xE8, 0xE4, 0xDA)
RBOX77 = (110, 600, 860, 340)


def fed_building(ctx, cx, cy, s, t, a=1.0, label="FED"):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-230, -120); ctx.line_to(0, -220); ctx.line_to(230, -120); ctx.close_path()
    ctx.set_source_rgba(*rgba(MARBLE, a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(8); ctx.stroke()
    text(ctx, label, 0, -138, 56, C["ink"], a, HEAD, True, "center")
    card(ctx, -240, -120, 480, 34, MARBLE, a, 4, shadow=False, border=C["ink"])
    for k in range(5):
        x = -190 + k * 95
        card(ctx, x - 22, -84, 44, 190, MARBLE, a, 4, shadow=False, border=C["ink"])
    card(ctx, -260, 106, 520, 40, MARBLE, a, 4, shadow=False, border=C["ink"])
    ctx.restore()


def rate_sign(ctx, cx, cy, s, up, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -120, -120, 240, 240, C["red"] if up else GRNC, a, 30, border=C["ink"])
    (arrow_up if up else arrow_down)(ctx, 0, 0, 0.9, C["white"], a)
    ctx.restore()


def prop_fed(ctx, x, y, px, t):
    fed_building(ctx, x + 215, y - 210 + math.sin(t * 5) * 5, 0.38, t)


def race77(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, ticks=True, band=None):
    box = box or RBOX77
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(EQ77[x0:hi].max()), float(HV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(EQ77[x0:hi].min()), float(HV[x0:hi].min())))
    # cash bands (where he is out)
    k = x0; inside = False
    while k <= up:
        if not IN77[k]:
            j = k
            while j <= up and not IN77[j]:
                j += 1
            xa, xb = sx_of(k, x0, xe, box), sx_of(j - 1, x0, xe, box)
            rect(ctx, xa, by, max(xb - xa, 2), bh, CASHC77, 0.16 * a)
            if xb - xa > 150:
                text(ctx, "CASH", (xa + xb) / 2, by + bh - 50, 24, CASHC77, 0.85 * a, MONO, True, "center")
            k = j
        k += 1
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.3)
    if ticks:
        for i in HIKE_I:
            if x0 <= i <= up:
                rect(ctx, sx_of(i, x0, xe, box) - 2, by + bh - 16, 4, 16, C["red"], 0.9 * a)
        for i in CUT_I:
            if x0 <= i <= up:
                rect(ctx, sx_of(i, x0, xe, box) - 2, by + bh - 34, 4, 16, GRNC, 0.9 * a)
    xs, ys = series_xy(HV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, HCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "tophat", t, "neutral", False, True)
    xs, ys = series_xy(EQ77, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, FCOL, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "doctor", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, FCOL); text(ctx, "OBEYS THE FED", lx + 35, ly + 10, 22, FCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLDS", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")
    text(ctx, "| HIKE", bx + bw - 10, ly + 10, 20, C["red"], a, MONO, True, "right")
    text(ctx, "| CUT", bx + bw - 10, ly + 36, 20, GRNC, a, MONO, True, "right")
    return vmin, vmax


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0E, 0x16, 0x34), (0x02, 0x04, 0x0C))
    god_rays(ctx, W / 2, 470, t, 0.08, GOLD, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 370); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "50 FED", 0, 0, 250, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 560); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "RATE MOVES", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 740); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "FOLLOW THEM?", 0, 0, 130, C["red"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 870, "32 HIKES · 18 CUTS · 2005-2024", C["cream"], back(prog(tl, 0.8, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_fed)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_fed)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #77", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


XE77a = di("2009-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x16, 0x30), (0x02, 0x04, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One14"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Obey"] - 0.1, T["Or"] - 0.2, "OBEY", "IGNORE", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One14"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3))
        evidence76(ctx, 0, 0, t, 1, "ONE SEPTEMBER RATE CUT", "SEPT ??, 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (s1 - 0.2, di("2005-12-30"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race77(ctx, t, up, 0, XE77a, a=rc, years=(2005, 2007, 2009), curtain=di("2006-12-29"))
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], FCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One14"] else None)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x12, 0x2A), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    big_title(ctx, "DON'T FIGHT", W / 2, 520, 130, C["white"], back(prog(t, T["dont24"] - 0.15, 0.35)), 980, -0.02, 14)
    big_title(ctx, "THE FED.", W / 2, 670, 150, GOLD, back(prog(t, T["Fed27"] - 0.15, 0.35)), 980, 0.02, 14)
    if t < T["dont24"] - 0.15:
        fed_building(ctx, 540, 700, 0.9 * back(prog(t, s0 + 0.05, 0.35)) + 1e-3, t)
    pc = back(prog(t, T["cuts29"] - 0.15, 0.35))
    if pc > 0:
        rate_sign(ctx, 210, 900, 0.62 * pc + 1e-3, False, 1, -0.05)
        tag(ctx, 520, 900, "CUT = OWN THE S&P", GRNC, pc, 44, -0.02, C["ink"])
    ph = back(prog(t, T["Hikes36"] - 0.15, 0.35))
    if ph > 0:
        rate_sign(ctx, 210, 1080, 0.62 * ph + 1e-3, True, 1, 0.05)
        tag(ctx, 520, 1080, "HIKE = SIT IN CASH", CASHC77, ph, 44, 0.02, C["ink"])
    bunting(ctx, "THE RULE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_y2005(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x18, 0x06), (0x07, 0x05, 0x01))
    up = race_idx(t, [(s0 + 0.05, 30), (T["quarter"], F_B07 - 2), (s1, F_B07 - 1)])
    race77(ctx, t, up, 0, XE77a, years=(2005, 2007, 2009), curtain=F_B07 + 5)
    tag(ctx, 540, 470, "2005-2007 · THE FED IS HIKING", C["red"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["quarter"] - 0.15:
        pk = back(prog(t, T["quarter"] - 0.15, 0.35))
        r_ = _R["cash_2005"]
        tag(ctx, 540, 1080, f"SPY +{(RAWC[F_B07 - 1] / RAWC[0] - 1) * 100:.0f}% WITHOUT HIM (PRICE)", HCOL, pk, 42, 0.02, C["ink"])
    bunting(ctx, "2005", t, s0, [C["red"], C["ink"], CASHC77, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t > T["quarter"]) else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, F_B07), (T["half66"], F_LOW), (s1, F_LOW + 30)])
    vmin, vmax = race77(ctx, t, up, 0, XE77a, years=(2005, 2007, 2009), curtain=F_LOW + 60)
    tag(ctx, 540, 470, "THE CUTS BEGIN · HE BUYS", GRNC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bx, by, bw, bh = RBOX77
    if up >= F_B07 and t > T["buys60"] - 0.15:
        xb = sx_of(F_B07, 0, XE77a, RBOX77); yb_ = by + bh - (EQ77[F_B07] - vmin) / (vmax - vmin) * bh
        ctx.new_path(); ctx.arc(xb, yb_, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill()
        tag(ctx, xb - 40, yb_ - 60, "BUY", GRNC, back(prog(t, T["buys60"] - 0.15, 0.3)), 30, 0.0, C["ink"])
    if t > T["half66"] - 0.1:
        stamp_box(ctx, ["OVER HALF GONE"], 540, 1080, T["half66"] - 0.1, t, C["red"], 620, 60, -0.05)
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], FCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["half66"]) else e)


def s_cash15(ctx, t, s0, s1):
    grid_bg(ctx, (0x06, 0x1C, 0x22), (0x01, 0x05, 0x06))
    up = race_idx(t, [(s0 + 0.05, F_S15), (T["forty78"], F_B19), (s1, F_B19 + 10)])
    race77(ctx, t, up, 0, di("2019-12-31"), years=(2005, 2009, 2013, 2017), curtain=F_B19 + 40)
    tag(ctx, 540, 470, "DEC 2015 · THE HIKES ARE BACK", C["red"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["forty78"] - 0.12:
        pk = back(prog(t, T["forty78"] - 0.12, 0.35))
        tag(ctx, 540, 1080, f"MISSED: SPY +{(RAWC[F_B19] / RAWC[F_S15] - 1) * 100:.0f}% (PRICE)", HCOL, pk, 44, 0.02, C["ink"])
    bunting(ctx, "CASH AGAIN", t, s0, [CASHC77, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["forty78"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x22, 0x10), (0x08, 0x06, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["bought85"] - 0.15:
        big_title(ctx, "THAT", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "SEPTEMBER CUT...", W / 2, 790, 150, GRNC, back(prog(t, T["Sept82"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["bought85"] - 0.15, 0.35))
        cal_page74(ctx, 540, 720, 1.1 * q + 1e-3, "SEPT", "19", "2007", 1, -0.05)
        tag(ctx, 540, 1030, "BUYS THE MORNING AFTER THE CUT", GRNC, back(prog(t, T["morning87"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x06, 0x0E), (0x06, 0x01, 0x03))
    i0, i1 = di("2007-06-01"), di("2009-06-30")
    box = (130, 560, 820, 360)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.93, float(RAWC[i0:i1 + 1].max()) * 1.05
    up = race_idx(t, [(s0 + 0.05, F_B07 + 2), (T["peaked"], F_TOP + 3), (T["falling"] + 0.3, i1)])
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for i in CUT_I:
        if i0 <= i <= up:
            xc = sx_of(i, i0, i1, box)
            rect(ctx, xc - 3, by + bh - 26, 6, 26, GRNC, 0.95)
    if up >= i0 + 5 and t > T["Fed101"] - 0.2:
        text(ctx, "| = FED CUT", bx + bw - 10, by + 36, 24, GRNC, 1, MONO, True, "right")
    for lab, d in (("2007", "2007-07-02"), ("2008", "2008-07-01"), ("2009", "2009-04-01")):
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    for mi, px_, lab, col, tt, dx, dy, ink in ((F_B07, RAWO[F_B07], "HE BUYS · SEPT 19", GRNC, s0 + 0.1, 0, 95, C["ink"]),
                                              (F_TOP, RAWC[F_TOP], "THE PEAK · OCT 9", GOLD, T["peaked"], 230, -10, C["ink"])):
        if up >= mi and t > tt - 0.15:
            sx = sx_of(mi, i0, i1, box); sy = by + bh - (px_ - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            tag(ctx, sx + dx, sy + dy, lab, col, back(prog(t, tt - 0.15, 0.3)), 26, 0.0, ink)
    tag(ctx, 540, 470, "SPY PRICE · 2007-2009", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    if t > T["falling"] - 0.15:
        tag(ctx, 540, 1090, f"BOTTOM: {_R['buy07']['low_raw']:.0f}% FROM HIS BUY", C["red"], back(prog(t, T["falling"] - 0.15, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "THE CUT", t, s0, [C["red"], C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["peaked"]) else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev3"] + 0.4:
        a = back(prog(t, T["rev3"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=OPC)
        s_ = f"OPPOSITE = OWNS ONLY AFTER HIKES · OBEYER IN MARKET {_R['time_in'] * 100:.0f}% · NO FEES {money(_R['nofee'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 425, 900, 180, "OBEYS THE FED", money(F_V), FCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 610, 900, 180, "JUST HOLDS SPY", money(BH_V), HCOL, T["rev2"], t)
    redacted_counter(ctx, 90, 795, 900, 180, "DOES THE EXACT OPPOSITE", money(OPP_V), OPC, T["rev3"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1125)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["DON'T FIGHT THE FED."], W / 2, 470, T["Dont128"] - 0.1, t, STAMP_GR, 880, 72, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["DON'T FOLLOW IT EITHER."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 900, 70, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #78", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2005": s_y2005, "crash": s_crash, "cash15": s_cash15,
            "remember": s_remember, "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #78 overrides (Coppock Curve)
KCOL = (0xFF, 0x7A, 0x2E)   # Coppock trader
HCOL = (0x4F, 0xC3, 0xF7)   # holder
NVC = (0xC0, 0x8A, 0xFF)    # buy 2009 & never sell
CASHC78 = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
RBOX78 = (110, 600, 860, 340)


def mini_curve(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -150, -110, 300, 220, (0x0C, 0x10, 0x1C), a, 18, border=C["ink"])
    for jj in range(10):
        rect(ctx, -130 + jj * 28, -2, 16, 4, C["white"], 0.5 * a)
    pts = [(-130 + k * 13, -70 * math.sin(k / 20 * 2 * math.pi + 0.6) * (1 if k < 12 else 0.9)) for k in range(21)]
    poly(ctx, [p[0] for p in pts], [p[1] for p in pts], GOLD, 7, a, glow=False)
    ctx.new_path(); ctx.arc(pts[14][0], pts[14][1], 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC, a)); ctx.fill()
    ctx.restore()


def prop_curve(ctx, x, y, px, t):
    mini_curve(ctx, x + 215, y - 215 + math.sin(t * 5) * 6, 0.55, t)


def race78(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, show_nev=False):
    box = box or RBOX78
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(EQ78[x0:hi].max()), float(HV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(EQ78[x0:hi].min()), float(HV[x0:hi].min())))
    k = x0
    while k <= up:
        if not IN78[k]:
            j = k
            while j <= up and not IN78[j]:
                j += 1
            xa, xb = sx_of(k, x0, xe, box), sx_of(j - 1, x0, xe, box)
            rect(ctx, xa, by, max(xb - xa, 2), bh, CASHC78, 0.14 * a)
            if xb - xa > 150:
                text(ctx, "CASH", (xa + xb) / 2, by + bh - 20, 24, CASHC78, 0.85 * a, MONO, True, "center")
            k = j
        k += 1
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.3)
    xs, ys = series_xy(HV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, HCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "tophat", t, "neutral", False, True)
    xs, ys = series_xy(EQ78, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, KCOL, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "detective", t, "neutral", False, True)
    for i, lab, col in ((K_B09, "BUY", GRNC), (K_S10, "SELL", C["red"]), (K_B23, "BUY", GRNC), (K_S24, "SELL", C["red"])):
        if x0 <= i <= up:
            sx = sx_of(i, x0, xe, box); sy = by + bh - (EQ78[i] - vmin) / (vmax - vmin) * bh
            ctx.new_path(); ctx.arc(sx, sy, 12, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
            text(ctx, lab, sx, sy + 44, 22, col, a, MONO, True, "center", outline=4, ocol=C["ink"])
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, KCOL); text(ctx, "COPPOCK TRADER", lx + 35, ly + 10, 22, KCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLDS", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")
    return vmin, vmax


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x22, 0x1A, 0x06), (0x07, 0x05, 0x01))
    god_rays(ctx, W / 2, 470, t, 0.08, GOLD, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 390); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "2 BUY SIGNALS", 0, 0, 170, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 560); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "IN 18 YEARS", 0, 0, 140, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 740); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "TRUST THEM?", 0, 0, 140, C["red"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 870, "SPY 2007-2024 · ONE FAMOUS CURVE", C["cream"], back(prog(tl, 0.8, 0.3)), 32, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "lab", lambda e: "shock" if e != "talk" else e, prop=prop_curve)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "lab", lambda e: "shock", prop=prop_curve)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #78", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


XE78a = di("2010-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x18, 0x14, 0x30), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One11"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trust5"] - 0.1, T["Or"] - 0.2, "TRUST IT", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One11"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3))
        evidence76(ctx, 0, 0, t, 1, "ONE SELL SIGNAL", "SELL: ??? 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], K0 + 20), (s1 - 0.2, di("2007-09-28"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race78(ctx, t, up, K0, XE78a, a=rc, years=(2007, 2008, 2009, 2010), curtain=di("2007-12-31"))
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], KCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One11"] else None)


def wave_schematic(ctx, t, box, kshow, a=1.0, marks=True):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 40, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    y0 = by + bh / 2
    for jj in range(int(bw / 40)):
        rect(ctx, bx + jj * 40, y0 - 2, 22, 4, C["white"], 0.45 * a)
    text(ctx, "ZERO", bx + bw - 8, y0 - 12, 22, C["white"], 0.7 * a, MONO, True, "right")
    n = 120
    xs = [bx + bw * k / (n - 1) for k in range(n)]
    ys = [y0 - bh * 0.42 * math.sin(k / (n - 1) * 2 * math.pi * 1.25 + 0.4) for k in range(n)]
    m = max(2, int(n * kshow))
    poly(ctx, xs[:m], ys[:m], GOLD, 7, a, glow=True)
    return xs, ys, m


def s_curve(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x1A, 0x2C), (0x02, 0x04, 0x08))
    tag(ctx, 540, 450, "THE COPPOCK CURVE · MONTHLY", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    box = (130, 560, 820, 300)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    i0, i1 = K0, N - 1
    lo, hi = -80.0, 60.0
    up = race_idx(t, [(s0 + 0.05, K0 + 30), (s1, N - 1)])
    yz = by + bh - (0 - lo) / (hi - lo) * bh
    for jj in range(21):
        rect(ctx, bx + jj * 40, yz - 2, 22, 4, C["white"], 0.4)
    xs, ys = series_xy(np.clip(COP, lo, hi), i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, GOLD, 6, 1, glow=True)
    for lab, d in (("2008", "2008-07-01"), ("2012", "2012-07-01"), ("2016", "2016-07-01"), ("2020", "2020-07-01"), ("2024", "2024-07-01")):
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    if t > T["grief"] - 0.2:
        pk = back(prog(t, T["grief"] - 0.2, 0.35))
        ctx.save(); ctx.translate(540, 1060); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -70, 880, 140, (0x2A, 0x24, 0x40), 1, 22, border=C["ink"])
        text(ctx, "BUILT ON HOW LONG GRIEF LASTS", 0, -8, fit(ctx, "BUILT ON HOW LONG GRIEF LASTS", 52, 820), C["white"], 1, HEAD, True, "center")
        text(ctx, "(SO THE STORY GOES)", 0, 44, 28, C["grey"], 1, MONO, True, "center")
        ctx.restore()
    bunting(ctx, "THE CURVE", t, s0, [GOLD, C["ink"], C["cream"], C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x12, 0x2A), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    box = (140, 560, 800, 320)
    k = clamp((t - s0) / max(0.5, T["sell_r"] + 0.5 - s0))
    xs, ys, m = wave_schematic(ctx, t, box, k)
    nb = int(len(xs) * 0.62); ns = int(len(xs) * 0.18)
    if t > T["buy_r"] - 0.15 and m > nb:
        ctx.new_path(); ctx.arc(xs[nb], ys[nb], 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill()
        tag(ctx, 540, 1010, "BELOW ZERO + TURNS UP = BUY", GRNC, back(prog(t, T["buy_r"] - 0.15, 0.3)), 42, -0.02, C["ink"])
    if t > T["sell_r"] - 0.15:
        ctx.new_path(); ctx.arc(xs[ns], ys[ns], 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["red"])); ctx.fill()
        tag(ctx, 540, 1110, "ABOVE ZERO + TURNS DOWN = SELL", C["red"], back(prog(t, T["sell_r"] - 0.15, 0.3)), 40, 0.02, C["white"])
    tag(ctx, 540, 460, "THE RULE (SCHEMATIC)", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, K0 + 60), (T["twice"], K_LOW), (s1, K_LOW + 20)])
    race78(ctx, t, up, K0, XE78a, years=(2007, 2008, 2009, 2010), curtain=K_LOW + 40)
    tag(ctx, 540, 470, "$10,000 · 2008: THE CURVE SAYS WAIT", CASHC78, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    if t > T["twice"] - 0.12:
        pk = back(prog(t, T["twice"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, KCOL, 1, 22, border=C["ink"])
        s_ = f"MARCH 2009: {_R['max_lead']:.1f}X THE HOLDER"
        text(ctx, s_, 0, 22, fit(ctx, s_, 60, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], CASHC78, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "smug" if (e != "talk" and t > T["twice"]) else e)


def s_buy09(ctx, t, s0, s1):
    grid_bg(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    up = race_idx(t, [(s0 + 0.05, K_LOW + 20), (T["first"], K_B09 + 5), (s1, K_B09 + 60)])
    race78(ctx, t, up, K0, XE78a, years=(2007, 2008, 2009, 2010), curtain=K_B09 + 80)
    tag(ctx, 540, 470, "SPRING 2009 · FIRST BUY SIGNAL", GRNC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["bottom37"] - 0.12:
        tag(ctx, 540, 1080, f"BUY JUNE 1, 2009 · {_R['buy1_after_bottom_days']} DAYS AFTER THE LOW", GRNC, back(prog(t, T["bottom37"] - 0.12, 0.3)), 36, 0.02, C["ink"])
    bunting(ctx, "THE BUY", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x10), (0x08, 0x02, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["July"] - 0.15:
        big_title(ctx, "THAT", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "SELL SIGNAL...", W / 2, 790, 170, C["red"], back(prog(t, T["sell42"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["July"] - 0.15, 0.35))
        cal_page74(ctx, 540, 720, 1.1 * q + 1e-3, "JULY", "1", "2010", 1, -0.05)
        if t > T["sells"] - 0.1:
            stamp_box(ctx, ["SOLD"], 760, 560, T["sells"] - 0.1, t, C["red"], 300, 80, 0.12)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_gap(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x18, 0x06), (0x07, 0x05, 0x01))
    up = race_idx(t, [(s0 + 0.05, K_S10 + 10), (T["later"], K_B23), (s1, K_B23 + 5)])
    race78(ctx, t, up, K0, di("2023-12-29"), years=(2008, 2012, 2016, 2020), curtain=K_B23 + 10)
    yrs = (DATES[min(up, K_B23)] - DATES[K_S10]).days / 365.25
    tag(ctx, 540, 470, f"NO BUY SIGNAL: {max(yrs, 0):.1f} YEARS", GOLD, 1, 42, -0.03, C["ink"])
    if t > T["quadruples"] - 0.15:
        pk = back(prog(t, T["quadruples"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, HCOL, 1, 22, border=C["ink"])
        s_ = f"SPY PRICE: {_R['gap_raw']:.2f}X  (WITH DIVIDENDS {_R['gap_adj']:.1f}X)"
        text(ctx, s_, 0, 20, fit(ctx, s_, 48, 790), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE SILENCE", t, s0, [GOLD, C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t < T["Meanwhile"]) else ("shock" if e != "talk" else e))


def footnote(ctx, t, y=1015):
    if t >= T["rev3"] + 0.4:
        a = back(prog(t, T["rev3"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=NVC)
        s_ = f"COPPOCK IN THE MARKET {_R['time_in'] * 100:.0f}% · NO FEES {money(_R['nofee'])} · START {_R['start']} (WARM-UP)"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2007 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 425, 900, 180, "COPPOCK TRADER", money(K_V), KCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 610, 900, 180, "JUST HOLDS SPY", money(BH_V), HCOL, T["rev2"], t)
    redacted_counter(ctx, 90, 795, 900, 180, "BUYS JUNE 2009 · NEVER SELLS", money(NEV_V), NVC, T["rev3"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1125)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["GREAT BUY SIGNAL."], W / 2, 470, T["Great"] - 0.1, t, STAMP_GR, 820, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["TERRIBLE SELL SIGNAL."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 900, 72, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #79", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "curve": s_curve, "rule": s_rule, "crash": s_crash, "buy09": s_buy09,
            "remember": s_remember, "gap": s_gap, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #79 overrides (Sell the bubble: 10% above the 200-day line)
BCOL = (0xFF, 0x7A, 0x2E)   # bubble seller
HCOL = (0x4F, 0xC3, 0xF7)   # holder
LCOL = BCOL
CASHC79 = (0xFF, 0xB0, 0x40)
BUBC = (0x9E, 0xE6, 0xFF)
STAMP_OR = (0xD0, 0x50, 0x00)
RBOX79 = (110, 600, 860, 340)


def bubble(ctx, cx, cy, r, t, a=1.0, label="AI", wob=True):
    ctx.save(); ctx.translate(cx, cy)
    sx = 1 + (0.04 * math.sin(t * 5) if wob else 0); sy = 1 - (0.04 * math.sin(t * 5) if wob else 0)
    ctx.scale(sx, sy)
    ctx.new_path(); ctx.arc(0, 0, r * 1.12, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(BUBC, 0.10 * a)); ctx.fill()
    pat = cairo.RadialGradient(-r * 0.3, -r * 0.35, r * 0.1, 0, 0, r)
    pat.add_color_stop_rgba(0, 1, 1, 1, 0.10 * a); pat.add_color_stop_rgba(0.7, 0.62, 0.9, 1, 0.22 * a); pat.add_color_stop_rgba(1, 0.85, 0.6, 1, 0.55 * a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source(pat); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85 * a); ctx.set_line_width(max(3, r * 0.06)); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, r * 0.72, math.pi * 1.1, math.pi * 1.45); ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(max(3, r * 0.08))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.arc(r * 0.45, r * 0.42, r * 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.fill()
    if label:
        text(ctx, label, 0, r * 0.22, r * 0.62, C["white"], a, HEAD, True, "center", outline=max(4, int(r * 0.07)), ocol=C["ink"])
    ctx.restore()


def prop_bubble(ctx, x, y, px, t):
    bubble(ctx, x + 250, y - 250 + math.sin(t * 2.5) * 10, 92, t)


def dline(ctx, xs, ys, col, w, a=1.0, dash=(18, 12)):
    if len(xs) < 2:
        return
    ctx.save(); ctx.new_path(); ctx.move_to(xs[0], ys[0])
    for x_, y_ in zip(xs[1:], ys[1:]):
        ctx.line_to(x_, y_)
    ctx.set_dash(list(dash)); ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def race79(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None):
    box = box or RBOX79
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(EQ79[x0:hi].max()), float(HV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(EQ79[x0:hi].min()), float(HV[x0:hi].min())))
    k = x0
    while k <= up:
        if not IN79[k]:
            j = k
            while j <= up and not IN79[j]:
                j += 1
            xa, xb = sx_of(k, x0, xe, box), sx_of(j - 1, x0, xe, box)
            rect(ctx, xa, by, max(xb - xa, 2), bh, CASHC79, 0.14 * a)
            if xb - xa > 150:
                text(ctx, "CASH", (xa + xb) / 2, by + bh - 20, 24, CASHC79, 0.85 * a, MONO, True, "center")
            k = j
        k += 1
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.3)
    xs, ys = series_xy(HV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, HCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "tophat", t, "neutral", False, True)
    xs, ys = series_xy(EQ79, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, BCOL, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "party", t, "neutral", False, True)
    for i in S79:
        if x0 <= i <= up:
            sx = sx_of(i, x0, xe, box); sy = by + bh - (EQ79[i] - vmin) / (vmax - vmin) * bh
            bubble(ctx, sx, sy, 13, t, a, None, False)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, BCOL); text(ctx, "BUBBLE SELLER", lx + 35, ly + 10, 22, BCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLDS", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")
    return vmin, vmax


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x24, 0x0E, 0x2E), (0x06, 0x02, 0x0A))
    god_rays(ctx, W / 2, 470, t, 0.08, (0xC0, 0x8A, 0xFF), 14, 1400)
    for k in range(9):   # drifting background bubbles
        bx_ = (130 + k * 113 + 40 * math.sin(t * 0.7 + k)) % W
        by_ = 1150 - ((t * 60 + k * 140) % 1050)
        bubble(ctx, bx_, by_, 18 + (k % 3) * 10, t + k, 0.35, None)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 350); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "NVIDIA", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 560); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "ALMOST -8%", 0, 0, fit(ctx, "ALMOST -8%", 190, 960), C["red"], 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 740); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "SELL THE BUBBLE?", 0, 0, 118, GOLD, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 870, "FRI DEC 4 · AI STOCKS SLIDE", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_bubble)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_bubble)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #79", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


R0_79 = 0
XE79a = di("2010-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x18, 0x10, 0x2C), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Circle"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell8"] - 0.1, T["Or"] - 0.2, "SELL THE HYPE", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Circle"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3))
        evidence76(ctx, 0, 0, t, 1, "ONE DECEMBER SALE", "SOLD: DEC ??, 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], R0_79 + 20), (s1 - 0.2, di("2007-06-29"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race79(ctx, t, up, R0_79, XE79a, a=rc, years=(2006, 2008, 2010), curtain=di("2007-07-31"))
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], BCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Circle"] else None)


RI0 = di("2011-10-03"); RI1 = di("2012-07-31"); RS = di("2012-03-14"); RB = di("2012-06-04")


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x14, 0x2A), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    box = (140, 560, 800, 340)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    sma = SMA79; px_ = RAWC
    vmin = 0.97 * min(sma[RI0:RI1].min(), px_[RI0:RI1].min()); vmax = 1.04 * max(1.1 * sma[RI0:RI1].max(), px_[RI0:RI1].max())
    up = race_idx(t, [(s0 + 0.05, RI0 + 5), (T["sell34"], RS + 1), (T["line42"], RB + 1), (s1, RI1)])
    xs, ys = series_xy(sma, RI0, RI1, RI1, box, vmin, vmax, 1); dline(ctx, xs, ys, HCOL, 5)
    xs, ys = series_xy(sma * 1.10, RI0, RI1, RI1, box, vmin, vmax, 1); dline(ctx, xs, ys, C["red"], 4, 0.9, (10, 10))
    text(ctx, "200-DAY AVERAGE", bx + bw - 10, ys[-1] + 150, 24, HCOL, 1, MONO, True, "right")
    if t > T["ten28"] - 0.1:
        tag(ctx, bx + 190, by + 30, "+10% LINE", C["red"], back(prog(t, T["ten28"] - 0.1, 0.3)), 26, -0.03, C["white"])
    xs, ys = series_xy(px_, RI0, RI1, up, box, vmin, vmax, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for i, lab, col, tt in ((RS, "SELL", C["red"], T["sell34"]), (RB, "BUY BACK", GRNC, T["Back35"])):
        if up >= i and t > tt - 0.15:
            sx = sx_of(i, RI0, RI1, box); sy = by + bh - (px_[i] - vmin) / (vmax - vmin) * bh
            ctx.new_path(); ctx.arc(sx, sy, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            text(ctx, lab, sx, sy + (-28 if lab == "SELL" else 52), 24, col, 1, MONO, True, "center", outline=4, ocol=C["ink"])
    if t > T["sell34"] - 0.15:
        tag(ctx, 540, 1020, "10% ABOVE THE 200-DAY = SELL", C["red"], back(prog(t, T["sell34"] - 0.15, 0.3)), 40, -0.02, C["white"])
    if t > T["Back35"] - 0.15:
        tag(ctx, 540, 1110, "BACK TO THE LINE = BUY", GRNC, back(prog(t, T["Back35"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    tag(ctx, 540, 460, "THE RULE · REAL EXAMPLE 2012", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, R0_79 + 30), (T["Then50"], di("2007-12-31")), (T["crash62"] + 0.3, I_LOW79), (s1, I_LOW79 + 30)])
    race79(ctx, t, up, R0_79, XE79a, years=(2006, 2008, 2010), curtain=I_LOW79 + 60)
    tag(ctx, 540, 470, "$10,000 · FROM OCT 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    if t > T["No54"] - 0.12:
        pk = back(prog(t, T["No54"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, BCOL, 1, 22, border=C["ink"])
        s_ = "2008: NO ALARM. NO SELL."
        text(ctx, s_, 0, 22, fit(ctx, s_, 62, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], CASHC79, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["rides"]) else e)


def tile79(ctx, cx, cy, k, state, a=1.0):
    r = ROWS79[k]
    yr = r["s"][:4]
    if state == 0:
        card(ctx, cx - 140, cy - 68, 280, 136, (0x2A, 0x2E, 0x3A), a, 14, border=C["grey"])
        text(ctx, f"SOLD {yr}", cx, cy - 14, 30, C["white"], a, MONO, True, "center")
        text(ctx, "BUYBACK: ?", cx, cy + 36, 30, C["grey"], a, MONO, True, "center")
        return
    cheap = r["adj"] < 0
    col = GRNC if cheap else C["red"]
    card(ctx, cx - 140, cy - 68, 280, 136, col, a, 14, border=C["ink"])
    text(ctx, f"SOLD {yr}", cx, cy - 18, 30, C["ink"], a, MONO, True, "center")
    if cheap:
        s_ = f"CHEAPER {r['adj'] * 100:.1f}%" if abs(r['adj']) < 0.01 else f"CHEAPER {r['adj'] * 100:.0f}%"
    else:
        s_ = f"+{r['adj'] * 100:.0f}% · {r['months']:.0f} MO"
    text(ctx, s_, cx, cy + 36, fit(ctx, s_, 40, 250), C["ink"] if cheap else C["white"], a, HEAD, True, "center")


def s_odd(ctx, t, s0, s1):
    grid_bg(ctx, (0x1A, 0x12, 0x2E), (0x05, 0x03, 0x0A))
    tag(ctx, 540, 470, "HIS 8 BUYBACKS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    cheap = [k for k in range(8) if ROWS79[k]["adj"] < 0]; dear = [k for k in range(8) if ROWS79[k]["adj"] >= 0]
    for k in range(9):
        cx = 210 + (k % 3) * 330; cy = 610 + (k // 3) * 160
        if k == 8:
            card(ctx, cx - 140, cy - 68, 280, 136, (0x05, 0x05, 0x05), 1, 14, border=GOLD)
            text(ctx, "SOLD 20??", cx, cy - 14, 30, GOLD, 1, MONO, True, "center")
            text(ctx, "CLASSIFIED", cx, cy + 36, 30, C["grey"], 1, MONO, True, "center")
            continue
        st = 0
        if k in cheap and t > T["five68"] + 0.12 * cheap.index(k):
            st = 1
        if k in dear and t > T["Twice"] - 0.1 + 0.15 * dear.index(k):
            st = 1
        pk = 1.0
        if st:
            tt = (T["five68"] + 0.12 * cheap.index(k)) if k in cheap else (T["Twice"] - 0.1 + 0.15 * dear.index(k))
            pk = 0.85 + 0.15 * back(prog(t, tt, 0.3))
        ctx.save(); ctx.translate(cx, cy); ctx.scale(pk, pk); ctx.translate(-cx, -cy)
        tile79(ctx, cx, cy, k, st); ctx.restore()
    if t > T["cheaper"] - 0.1:
        tag(ctx, 540, 1110, f"{len(cheap)} OF 8 BOUGHT BACK CHEAPER", GRNC, back(prog(t, T["cheaper"] - 0.1, 0.3)), 38, -0.02, C["ink"])
    bunting(ctx, "THE ODD PART", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: ("smug" if t < T["Twice"] else "shock") if e != "talk" else e)


def ai_chip(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.rotate(0.05 * math.sin(t * 3))
    for k in range(5):
        for sgn in (-1, 1):
            rect(ctx, -80 + k * 36, sgn * 95 - (12 if sgn < 0 else 0), 16, 24, GOLD, a)
            rect(ctx, sgn * 95 - (12 if sgn < 0 else 0), -80 + k * 36, 24, 16, GOLD, a)
    card(ctx, -95, -95, 190, 190, (0x16, 0x1A, 0x22), a, 18, border=GOLD)
    text(ctx, "AI", 0, 30, 90, GRNC, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    ctx.restore()


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x10), (0x08, 0x02, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Dec90"] - 0.15:
        big_title(ctx, "THAT", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "DECEMBER SALE...", W / 2, 790, 150, GOLD, back(prog(t, T["Dec88"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["Dec90"] - 0.15, 0.35))
        cal_page74(ctx, 360, 720, 1.0 * q + 1e-3, "DECEMBER", "20", "2023", 1, -0.05)
        if t > T["AI93"] - 0.15:
            qa = back(prog(t, T["AI93"] - 0.15, 0.35))
            god_rays(ctx, 790, 640, t, 0.10 * qa, GRNC, 10, 300)
            ai_chip(ctx, 790, 640, 1.0 * qa + 1e-3, t)
            if t > T["soaring"] - 0.1:
                tag(ctx, 790, 820, "SOARING", GRNC, back(prog(t, T["soaring"] - 0.1, 0.3)), 36, 0.03, C["ink"])
        if t > T["sells98"] - 0.1:
            stamp_box(ctx, ["SOLD"], 380, 560, T["sells98"] - 0.1, t, C["red"], 300, 80, 0.12)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


ZN0 = di("2023-09-01"); ZN1 = N - 1


def s_never(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x18, 0x06), (0x07, 0x05, 0x01))
    box = (140, 580, 800, 360)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 80, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    sma = SMA79; px_ = RAWC
    vmin = 0.95 * min(sma[ZN0:].min(), px_[ZN0:].min()); vmax = 1.04 * px_[ZN0:].max()
    up = race_idx(t, [(s0 + 0.05, I_LAST79 + 3), (s0 + 1.5, I_LAST79 + 60), (T["Not109"], N - 60), (s1, N - 1)])
    up = max(ZN0 + 2, min(up, N - 1))
    xs, ys = series_xy(sma, ZN0, ZN1, up, box, vmin, vmax, 1); dline(ctx, xs, ys, HCOL, 5)
    xs, ys = series_xy(px_, ZN0, ZN1, up, box, vmin, vmax, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    i = I_LAST79; sx = sx_of(i, ZN0, ZN1, box); sy = by + bh - (px_[i] - vmin) / (vmax - vmin) * bh
    bubble(ctx, sx, sy, 22, t, 1, None)
    text(ctx, "SOLD", sx, sy - 34, 26, C["red"], 1, MONO, True, "center", outline=4, ocol=C["ink"])
    xb = sx_of(i, ZN0, ZN1, box); xe_ = sx_of(up, ZN0, ZN1, box)
    rect(ctx, xb, by, max(2, xe_ - xb), bh, CASHC79, 0.12)
    text(ctx, "200-DAY LINE", bx + bw - 10, by + bh - 16, 24, HCOL, 1, MONO, True, "right")
    for lab, d in (("2024", "2024-01-02"), ("JUL", "2024-07-01"), ("DEC", "2024-12-02")):
        text(ctx, lab, sx_of(di(d), ZN0, ZN1, box), by + bh + 44, 24, C["white"], 0.75, MONO, True, "center")
    days = int((DATES[up] - DATES[I_LAST79]).days)
    tag(ctx, 540, 480, f"WAITING FOR THE LINE: {max(days, 0)} DAYS", GOLD, 1, 38, -0.03, C["ink"])
    if t > T["Not109"] - 0.15:
        pk = back(prog(t, T["Not109"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 1100); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, HCOL, 1, 22, border=C["ink"])
        s_ = f"SPY PRICE SINCE HIS SALE: +{_R['after_last_raw'] * 100:.0f}%"
        text(ctx, s_, 0, 20, fit(ctx, s_, 54, 790), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "STILL WAITING", t, s0, [GOLD, C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=BCOL)
        v = _R["var"]
        s_ = f"OTHER LINES: +8% {money(v['0.08'])} · +15% {money(v['0.15'])} · +20% {money(v['0.2'])} · NEVER AHEAD"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY OCT 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 460, 900, 200, "BUBBLE SELLER", money(B_V), BCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 690, 900, 200, "JUST HOLDS SPY", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t, 960)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SELLING: EASY."], W / 2, 470, T["Selling"] - 0.1, t, STAMP_OR, 760, 80, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["GETTING BACK IN: HARD."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 920, 68, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #80", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "crash": s_crash, "odd": s_odd, "remember": s_remember,
            "never": s_never, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #80 overrides (Scary Fridays: sell before the weekend)
WCOL = (0xFF, 0x7A, 0x2E)   # weekend seller
HCOL = (0x4F, 0xC3, 0xF7)   # sits tight
LCOL = WCOL
STAMP_OR = (0xD0, 0x50, 0x00)
LBOX80 = (110, 600, 860, 340)
LMIN80, LMAX80 = -8.0, 6.0


def fri_page(ctx, cx, cy, s, t, a=1.0, rot=-0.06):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -120, -140, 240, 280, C["cream"], a, 18, border=C["ink"])
    rect(ctx, -120, -140, 240, 70, C["red"], a)
    text(ctx, "FRIDAY", 0, -88, 44, C["white"], a, HEAD, True, "center")
    text(ctx, "-1%", 0, 60, 110, C["red"], a, HEAD, True, "center", outline=6, ocol=C["ink"])
    ctx.restore()


def prop_fri(ctx, x, y, px, t):
    fri_page(ctx, x + 260, y - 250 + math.sin(t * 3) * 8, 0.85, t)


def lead_chart(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, marks=()):
    box = box or LBOX80
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    yz = by + bh - (0 - LMIN80) / (LMAX80 - LMIN80) * bh
    xs, ys = series_xy(np.clip(LEAD80, LMIN80, LMAX80), x0, xe, up, box, LMIN80, LMAX80, 1)
    for clip_y, clip_h, col in ((by, yz - by, GRNC), (yz, by + bh - yz, C["red"])):
        ctx.save(); ctx.rectangle(bx, clip_y, bw, clip_h); ctx.clip()
        ctx.new_path(); ctx.move_to(xs[0], yz)
        for x_, y_ in zip(xs, ys):
            ctx.line_to(x_, y_)
        ctx.line_to(xs[-1], yz); ctx.close_path(); ctx.set_source_rgba(*rgba(col, 0.35 * a)); ctx.fill()
        ctx.restore()
    for jj in range(22):
        rect(ctx, bx + jj * 40, yz - 2, 22, 4, C["white"], 0.5)
    poly(ctx, xs, ys, WCOL, 6, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "detective", t, "neutral", False, True)
    for i, col in marks:
        if x0 <= i <= up:
            sx = sx_of(i, x0, xe, box); sy = by + bh - (np.clip(LEAD80[i], LMIN80, LMAX80) - LMIN80) / (LMAX80 - LMIN80) * bh
            ctx.new_path(); ctx.arc(sx, sy, 12, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    text(ctx, "WEEKEND SELLER AHEAD", bx + 18, by + 30, 22, GRNC, a, MONO, True, "left")
    text(ctx, "BEHIND", bx + 18, by + bh - 14, 22, C["red"], a, MONO, True, "left")


def gap_card(ctx, cx, cy, s, t, flab, mlab, gap, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -400, -150, 800, 350, (0x10, 0x14, 0x20), a, 20, border=C["ink"])
    up_ = gap > 0
    # Friday red candle
    rect(ctx, -250, -60, 70, 120, C["red"], a); rect(ctx, -218, -90, 6, 180, C["red"], a)
    text(ctx, flab, -215, 172, 26, C["white"], a, MONO, True, "center")
    yc = 60
    dline(ctx, [-180, 260], [yc, yc], C["white"], 4, 0.7 * a, (10, 8))
    text(ctx, "FRI CLOSE: SOLD", -10, yc - 14, 22, C["white"], 0.8 * a, MONO, True, "center")
    ym = yc - (80 if up_ else -0) - (0 if up_ else -0)
    yo = yc - 75 if up_ else yc + 40
    col = GRNC if up_ else C["red"]
    rect(ctx, 150, yo - 40, 70, 80, col, a)
    text(ctx, mlab, 185, 172, 26, C["white"], a, MONO, True, "center")
    s_ = f"MONDAY OPEN {gap * 100:+.1f}%"
    text(ctx, s_, 0, -100, fit(ctx, s_, 52, 740), col, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    ctx.restore()


def dline(ctx, xs, ys, col, w, a=1.0, dash=(18, 12)):
    if len(xs) < 2:
        return
    ctx.save(); ctx.new_path(); ctx.move_to(xs[0], ys[0])
    for x_, y_ in zip(xs[1:], ys[1:]):
        ctx.line_to(x_, y_)
    ctx.set_dash(list(dash)); ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x16, 0x10, 0x30), (0x03, 0x02, 0x0A))
    stars(ctx, t, 60, 0, 1200, 3, 0.7)
    ctx.new_path(); ctx.arc(860, 230, 70, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.96, 0.8, 0.9); ctx.fill()
    ctx.new_path(); ctx.arc(890, 210, 64, 0, 2 * math.pi); ctx.set_source_rgba(0.09, 0.06, 0.19, 1); ctx.fill()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 430); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "132", 0, 0, 330, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 650); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "SCARY FRIDAYS", 0, 0, 150, C["red"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 800, "SPY FRIDAYS DOWN 1%+ · 2005-2024", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e, prop=prop_fri)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "night", lambda e: "shock", prop=prop_fri)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #80", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, WCOL, a, 8, shadow=False)
        text(ctx, money(W_V), 805, 78, fit(ctx, money(W_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


XE80a = di("2010-12-31")
MK80 = ((I_M08, GOLD), (I_M20, GOLD), (I_M24, GOLD))


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x10, 0x2C), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One14"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell5"] - 0.1, T["Or"] - 0.2, "SELL FRIDAY", "SIT TIGHT", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One14"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3))
        evidence76(ctx, 0, 0, t, 1, "ONE AUGUST MONDAY", "MON AUG ??, 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (s1 - 0.2, di("2006-12-29"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        lead_chart(ctx, t, up, 0, XE80a, a=rc, years=(2006, 2008, 2010), curtain=di("2007-02-28"))
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], WCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One14"] else None)


def week_tile(ctx, cx, cy, lab, col, sub, subcol, a=1.0, w=128, h=170):
    card(ctx, cx - w / 2, cy - h / 2, w, h, col, a, 14, border=C["ink"])
    text(ctx, lab, cx, cy - 20, 40, C["ink"], a, HEAD, True, "center")
    if sub:
        text(ctx, sub, cx, cy + 46, fit(ctx, sub, 30, w - 14, MONO), subcol, a, MONO, True, "center")


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x14, 0x2A), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    tag(ctx, 540, 460, "THE RULE", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN", "MON"]
    for k, dname in enumerate(days):
        cx = 92 + k * 128; cy = 680
        tt = s0 + 0.08 * k
        if t < tt:
            continue
        pk = back(prog(t, tt, 0.3))
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        if k == 4:
            week_tile(ctx, cx, cy, dname, C["red"] if t > T["Fri31"] - 0.1 else C["cream"], "-1%" if t > T["Fri31"] - 0.1 else "", C["white"])
        elif k in (5, 6):
            week_tile(ctx, cx, cy, dname, (0x55, 0x5B, 0x66), "CASH" if t > T["close35"] else "", C["white"])
        elif k == 7:
            week_tile(ctx, cx, cy, dname, GRNC if t > T["Buy36"] - 0.1 else C["cream"], "OPEN" if t > T["Buy36"] - 0.1 else "", C["ink"])
        else:
            week_tile(ctx, cx, cy, dname, C["cream"], "", C["ink"])
        ctx.restore()
    if t > T["sell32"] - 0.15:
        tag(ctx, 540, 900, "FRIDAY DOWN 1%+ = SELL AT THE CLOSE", C["red"], back(prog(t, T["sell32"] - 0.15, 0.3)), 38, -0.02, C["white"])
    if t > T["Buy36"] - 0.15:
        tag(ctx, 540, 1000, "BUY BACK AT MONDAY'S OPEN", GRNC, back(prog(t, T["Buy36"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    if t < T["Mon55"] - 0.15:
        up = race_idx(t, [(s0 + 0.05, 30), (T["Oct48"], I_F08), (T["Mon55"], I_F08 + 1)])
        lead_chart(ctx, t, up, 0, XE80a, years=(2006, 2008, 2010), curtain=I_M08 + 50, marks=MK80)
        tag(ctx, 540, 470, "$10,000 · FROM JAN 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    else:
        pk = back(prog(t, T["Mon55"] - 0.15, 0.35))
        gap_card(ctx, 540, 720, 1.05 * pk + 1e-3, t, "FRI OCT 10", "MON OCT 13", G08["gap_raw"])
        tag(ctx, 540, 470, "OCTOBER 2008", C["cream"], 1, 40, -0.03)
    bunting(ctx, "OCTOBER 2008", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["six57"]) else e)


def flip_coin(ctx, cx, cy, r, t, a=1.0):
    sx = abs(math.cos(t * 6)) + 0.08
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sx, 1)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(8); ctx.stroke()
    text(ctx, "?", 0, r * 0.35, r, C["ink"], a, HEAD, True, "center")
    ctx.restore()


def s_trails(ctx, t, s0, s1):
    grid_bg(ctx, (0x10, 0x16, 0x28), (0x03, 0x05, 0x0A))
    up = race_idx(t, [(s0 + 0.05, I_M08 + 25), (s1, di("2019-12-31"))])
    lead_chart(ctx, t, up, 0, di("2020-12-31"), years=(2006, 2010, 2014, 2018), curtain=di("2020-01-31"), marks=MK80)
    tag(ctx, 540, 470, "HE TRAILS FOR YEARS", C["red"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["coin67"] - 0.3:
        pk = back(prog(t, T["coin67"] - 0.3, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -70, 880, 140, (0x10, 0x14, 0x20), 1, 20, border=C["ink"])
        flip_coin(ctx, -340, 0, 50, t)
        text(ctx, f"MONDAY OPENED LOWER {_R['lower']} · HIGHER {_R['higher']}", 60, 14, fit(ctx, f"MONDAY OPENED LOWER {_R['lower']} · HIGHER {_R['higher']}", 40, 680), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "COIN FLIP", t, s0, [GOLD, C["ink"], C["grey"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "sad" if e != "talk" else e)


def s_m2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x0C, 0x10), (0x08, 0x02, 0x03))
    if t < T["jumps"] - 0.2:
        q = back(prog(t, s0 + 0.03, 0.35))
        cal_page74(ctx, 300, 640, 0.9 * q + 1e-3, "MARCH", "6", "2020 · FRI", 1, -0.05)
        if t > T["sells75"] - 0.1:
            stamp_box(ctx, ["SOLD"], 320, 520, T["sells75"] - 0.1, t, C["red"], 260, 70, 0.12)
        if t > T["Mon76"] - 0.15:
            pk = back(prog(t, T["Mon76"] - 0.15, 0.35))
            gap_card(ctx, 600, 1000, 0.8 * pk + 1e-3, t, "FRI MAR 6", "MON MAR 9", G20["gap_raw"])
    else:
        up = race_idx(t, [(T["jumps"] - 0.2, I_F20 - 5), (T["jumps"] + 0.4, I_M20 + 2), (T["slips"], I_M20 + 40), (s1, di("2023-12-29"))])
        lead_chart(ctx, t, up, di("2017-01-03"), di("2024-12-31"), years=(2017, 2019, 2021, 2023), curtain=di("2024-01-31"), marks=MK80)
        if t > T["slips"] - 0.1:
            tag(ctx, 540, 1080, "...AND BEHIND AGAIN", C["red"], back(prog(t, T["slips"] - 0.1, 0.3)), 40, 0.02, C["white"])
        else:
            tag(ctx, 540, 1080, "AHEAD!", GRNC, back(prog(t, T["jumps"] - 0.2, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "MARCH 2020", t, s0, [C["red"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: ("smug" if T["jumps"] < t < T["slips"] else "shock") if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x10), (0x08, 0x02, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Aug93"] - 0.15:
        big_title(ctx, "THAT AUGUST", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "MONDAY...", W / 2, 790, 170, GOLD, back(prog(t, T["Aug91"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["Aug93"] - 0.15, 0.35))
        cal_page74(ctx, 330, 700, 0.95 * q + 1e-3, "AUGUST", "2", "2024 · FRI", 1, -0.05)
        if t > T["sells98"] - 0.1:
            stamp_box(ctx, ["SOLD"], 340, 580, T["sells98"] - 0.1, t, C["red"], 260, 70, 0.12)
        if t > T["Tokyo"] - 0.15:
            pk = back(prog(t, T["Tokyo"] - 0.15, 0.35))
            ctx.save(); ctx.translate(790, 700); ctx.rotate(0.04); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -190, -120, 380, 240, (0x10, 0x10, 0x16), 1, 18, border=C["red"])
            text(ctx, "TOKYO", 0, -50, 54, C["white"], 1, HEAD, True, "center")
            text(ctx, "MON AUG 5", 0, 0, 28, C["grey"], 1, MONO, True, "center")
            text(ctx, "NIKKEI -12%", 0, 80, 64, C["red"], 1, HEAD, True, "center", outline=6, ocol=C["ink"])
            ctx.restore()
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_never(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x1E, 0x14), (0x01, 0x05, 0x03))
    if t < T["He108"] - 0.15:
        pk = back(prog(t, s0 + 0.03, 0.35))
        gap_card(ctx, 540, 720, 1.05 * pk + 1e-3, t, "FRI AUG 2", "MON AUG 5", G24["gap_raw"])
    else:
        up = race_idx(t, [(T["He108"] - 0.15, I_F24 - 3), (T["He108"] + 0.4, I_M24 + 2), (s1, N - 1)])
        lead_chart(ctx, t, up, di("2017-01-03"), di("2024-12-31"), years=(2017, 2019, 2021, 2023), marks=MK80)
        tag(ctx, 540, 1080, "AHEAD EVER SINCE AUG 5, 2024", GRNC, back(prog(t, T["never109"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "MONDAY", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=WCOL)
        v = _R["var"]
        s_ = f"OTHER LINES: -1.25% {money(v['-0.0125'])} · -2% {money(v['-0.02'])} · WITHOUT MAR 2020 {money(_R['no2020'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 460, 900, 200, "SITS TIGHT", money(BH_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 690, 900, 200, "WEEKEND SELLER", money(W_V), WCOL, T["rev2"], t)
    footnote(ctx, t, 960)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["WON. BY A HAIR."], W / 2, 470, T["Verd"] - 0.1, t, STAMP_OR, 760, 80, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["2 MONDAYS DID IT."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 860, 72, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #81", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "trails": s_trails, "m2020": s_m2020,
            "remember": s_remember, "never": s_never, "score": s_score, "verdict": s_verdict, "loop": s_loop}
# ================================================================ #81 overrides (Three white soldiers / three black crows)
KCOL81 = (0xFF, 0x7A, 0x2E)   # crow follower
HCOL = (0x4F, 0xC3, 0xF7)     # holder
LCOL = KCOL81
STAMP_OR = (0xD0, 0x50, 0x00)
RBOX81 = (110, 600, 860, 340)


def crow(ctx, cx, cy, s, t, a=1.0, flap=True):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    w = math.sin(t * 9) * 0.5 if flap else 0.2
    for pas, col, lw in ((0, (0xB8, 0xA8, 0xE8), 10), (1, (0x08, 0x08, 0x0C), 0)):
        ctx.save()
        if pas == 0:
            ctx.scale(1.12, 1.12)
        ctx.new_path(); ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(0, 0, 46, 0, 2 * math.pi); ctx.restore()
        ctx.move_to(30, -18); ctx.arc(40, -26, 22, 0, 2 * math.pi)
        ctx.move_to(-40, 0); ctx.line_to(-80, -12); ctx.line_to(-74, 14); ctx.close_path()
        ctx.move_to(-10, -6); ctx.line_to(-30, -40 - 40 * w); ctx.line_to(16, -14); ctx.close_path()
        ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
        ctx.restore()
    ctx.new_path(); ctx.move_to(58, -30); ctx.line_to(84, -22); ctx.line_to(58, -16); ctx.close_path(); ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill()
    ctx.new_path(); ctx.arc(46, -30, 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.new_path(); ctx.arc(47, -30, 2.5, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, a); ctx.fill()
    ctx.restore()


def prop_crow(ctx, x, y, px, t):
    crow(ctx, x + 260, y - 250 + math.sin(t * 3) * 10, 1.7, t)


def candle3(ctx, cx, cy, s, t, up, a=1.0, k=3):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    col = GRNC if up else C["red"]
    for j in range(k):
        x = -120 + j * 120; yb = (60 - j * 60) if up else (-60 + j * 60)
        rect(ctx, x + 22, yb - 110, 6, 220, col, a)
        rect(ctx, x, yb - 80, 50, 160, col, a)
    ctx.restore()


def race81(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None):
    box = box or RBOX81
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(EQ81[x0:hi].max()), float(HV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(EQ81[x0:hi].min()), float(HV[x0:hi].min())))
    k = x0
    while k <= up:
        if not IN81[k]:
            j = k
            while j <= up and not IN81[j]:
                j += 1
            xa, xb = sx_of(k, x0, xe, box), sx_of(j - 1, x0, xe, box)
            rect(ctx, xa, by, max(xb - xa, 2), bh, (0x70, 0x60, 0xA0), 0.16 * a)
            k = j
        k += 1
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.3)
    xs, ys = series_xy(HV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, HCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "tophat", t, "neutral", False, True)
    xs, ys = series_xy(EQ81, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, KCOL81, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "detective", t, "neutral", False, True)
    for i in SELL81:
        if x0 <= i <= up and (xe - x0) < 3000:
            sx = sx_of(i, x0, xe, box); sy = by + bh - (EQ81[i] - vmin) / (vmax - vmin) * bh
            crow(ctx, sx, sy - 26, 0.28, t, a, False)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, KCOL81); text(ctx, "FOLLOWS THE CANDLES", lx + 35, ly + 10, 22, KCOL81, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLDS", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x3A, 0x18, 0x2A), (0x06, 0x03, 0x0A))
    ctx.new_path(); ctx.arc(540, 1050, 380, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.55, 0.3, 0.10); ctx.fill()
    for k in range(6):
        crow(ctx, (120 + k * 190 + t * 40 * (1 + k % 2)) % (W + 200) - 100, 960 + 60 * math.sin(k * 1.7) - 20 * k, 0.6, t + k, 0.6)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 420); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "23", 0, 0, 330, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 610); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "BLACK CROWS", 0, 0, 160, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "IN 20 YEARS", 0, 0, 110, C["red"], 1, HEAD, True, "center", outline=12, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 870, "SPY CANDLES · 2005-2024", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_crow)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "detective", lambda e: "shock", prop=prop_crow)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #81", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


XE81a = di("2010-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x1C, 0x10, 0x26), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.1, T["Or"] - 0.2, "FOLLOW CROWS", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3))
        evidence76(ctx, 0, 0, t, 1, "ONE FLOCK IN JUNE", "JUNE ??, 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (s1 - 0.2, di("2006-12-29"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race81(ctx, t, up, 0, XE81a, a=rc, years=(2006, 2008, 2010), curtain=di("2007-02-28"))
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], KCOL81, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x14, 0x2A), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    tag(ctx, 540, 460, "THE RULE · DAILY CANDLES", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    if t < T["Three31"] - 0.15:
        pk = back(prog(t, T["green21"] - 0.2, 0.35))
        candle3(ctx, 540, 720, 1.1 * pk + 1e-3, t, True)
        if t > T["soldiers"] - 0.2:
            tag(ctx, 540, 900, "3 WHITE SOLDIERS", C["cream"], back(prog(t, T["soldiers"] - 0.2, 0.3)), 44, -0.02)
        if t > T["buy30"] - 0.15:
            tag(ctx, 540, 1000, "= BUY AT THE NEXT OPEN", GRNC, back(prog(t, T["buy30"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    else:
        pk = back(prog(t, T["Three31"] - 0.15, 0.35))
        candle3(ctx, 540, 720, 1.1 * pk + 1e-3, t, False)
        if t > T["crows38"] - 0.3:
            for j in range(3):
                crow(ctx, 540 - 120 * 1.1 + j * 132 + 14, 720 + (-60 + j * 60 - 130) * 1.1, 0.8, t + j)
            tag(ctx, 540, 900, "3 BLACK CROWS", C["cream"], back(prog(t, T["crows38"] - 0.3, 0.3)), 44, -0.02)
        if t > T["sell39"] - 0.15:
            tag(ctx, 540, 1000, "= SELL AT THE NEXT OPEN", C["red"], back(prog(t, T["sell39"] - 0.15, 0.3)), 40, 0.02, C["white"])
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, 30), (T["crows53"], I_S08 - 1), (T["sits57"], I_S08 + 5), (s1, I_N08 - 60)])
    race81(ctx, t, up, 0, XE81a, years=(2006, 2008, 2010), curtain=I_N08 - 40)
    tag(ctx, 540, 470, "$10,000 · FROM JAN 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    if t > T["New47"] - 0.12:
        pk = back(prog(t, T["New47"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, KCOL81, 1, 22, border=C["ink"])
        s_ = "DEC 31, 2007: 3 BLACK CROWS" if t < T["sells55"] else "SOLD JAN 2, 2008 · OUT ALL YEAR"
        text(ctx, s_, 0, 22, fit(ctx, s_, 56, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], KCOL81, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["sits57"]) else e)


def s_ahead(ctx, t, s0, s1):
    grid_bg(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    up = race_idx(t, [(s0 + 0.05, I_N08 - 40), (T["fifty66"], I_N08), (T["stays71"], I_N08 + 40), (T["fourteen"] + 0.3, I_LEADEND), (s1, I_LEADEND)])
    race81(ctx, t, up, 0, di("2022-12-30"), years=(2006, 2010, 2014, 2018, 2022), curtain=I_LEADEND + 5)
    if t > T["fifty66"] - 0.12:
        tag(ctx, 540, 470, f"NOV 2008: {_R['max_ratio']:.2f}X THE HOLDER", GRNC, back(prog(t, T["fifty66"] - 0.12, 0.3)), 40, -0.03, C["ink"])
    yrs = (DATES[max(up, di("2008-09-29"))] - DATES[di("2008-09-29")]).days / 365.25
    if t > T["stays71"] - 0.1:
        tag(ctx, 540, 1080, f"IN FRONT FOR {yrs:.1f} YEARS", GOLD, 1, 42, 0.02, C["ink"])
    bunting(ctx, "IN FRONT", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "smug" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x10), (0x08, 0x02, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["June81"] - 0.15:
        big_title(ctx, "THAT JUNE", W / 2, 600, 160, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "FLOCK...", W / 2, 790, 180, GOLD, back(prog(t, T["June79"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["June81"] - 0.15, 0.35))
        cal_page74(ctx, 300, 700, 0.95 * q + 1e-3, "JUNE", "13", "2022", 1, -0.05)
        if t > T["Three84"] - 0.15:
            pk = back(prog(t, T["Three84"] - 0.15, 0.35))
            candle3(ctx, 760, 720, 0.75 * pk + 1e-3, t, False)
            for j in range(3):
                crow(ctx, 760 - 90 + j * 90 + 10, 720 + (-60 + j * 60 - 130) * 0.75, 0.6 * pk + 1e-3, t + j)
        if t > T["sells88"] - 0.1:
            stamp_box(ctx, ["SOLD"], 320, 560, T["sells88"] - 0.1, t, C["red"], 260, 70, 0.12)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


ZB0 = di("2022-05-02"); ZB1 = di("2022-10-31")


def s_bounce(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x18, 0x06), (0x07, 0x05, 0x01))
    box = (140, 580, 800, 360)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 80, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    px_ = RAWC; vmin = 0.95 * px_[ZB0:ZB1].min(); vmax = 1.04 * px_[ZB0:ZB1].max()
    up = race_idx(t, [(s0 + 0.05, I_S22 + 2), (T["bounce"], I_H22), (T["Sept99"], I_B22 + 1), (s1, ZB1)])
    up = max(ZB0 + 2, min(up, ZB1))
    k0, k1 = sx_of(I_S22, ZB0, ZB1, box), sx_of(min(up, I_B22), ZB0, ZB1, box)
    rect(ctx, k0, by, max(2, k1 - k0), bh, (0x70, 0x60, 0xA0), 0.2)
    text(ctx, "OUT", (k0 + k1) / 2, by + bh - 16, 24, (0xC0, 0xB0, 0xF0), 1, MONO, True, "center")
    xs, ys = series_xy(px_, ZB0, ZB1, up, box, vmin, vmax, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for i, lab, col in ((I_S22, "SOLD", C["red"]), (I_B22, "BUY BACK", GRNC)):
        if up >= i:
            sx = sx_of(i, ZB0, ZB1, box); sy = by + bh - (px_[i] - vmin) / (vmax - vmin) * bh
            ctx.new_path(); ctx.arc(sx, sy, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            text(ctx, lab, sx, sy + (52 if lab == "SOLD" else -28), 24, col, 1, MONO, True, "center", outline=4, ocol=C["ink"])
    for lab, d in (("JUN", "2022-06-15"), ("AUG", "2022-08-15"), ("OCT", "2022-10-14")):
        text(ctx, lab, sx_of(di(d), ZB0, ZB1, box), by + bh + 44, 24, C["white"], 0.75, MONO, True, "center")
    tag(ctx, 540, 480, "SPY PRICE · SUMMER 2022", C["cream"], 1, 38, -0.03)
    if t > T["seventeen"] - 0.15:
        tag(ctx, 540, 1100, "JUNE LOW -> AUGUST: +17%", GRNC, back(prog(t, T["seventeen"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE BOUNCE", t, s0, [GOLD, C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def s_alarms(ctx, t, s0, s1):
    bg_fill(ctx, (0x16, 0x0C, 0x20), (0x04, 0x02, 0x08))
    up = race_idx(t, [(s0 + 0.05, I_B22), (s1, di("2023-12-29"))])
    race81(ctx, t, up, di("2021-01-04"), di("2024-03-28"), years=(2021, 2022, 2023), curtain=di("2024-01-31"))
    tag(ctx, 540, 470, "2023: 2 MORE CROW SELLS", C["red"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["false104"] - 0.1:
        tag(ctx, 540, 1080, "BOTH BOUGHT BACK HIGHER", C["red"], back(prog(t, T["false104"] - 0.1, 0.3)), 40, 0.02, C["white"])
    bunting(ctx, "FALSE ALARMS", t, s0, [C["red"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=KCOL81)
        v = _R["var"]
        s_ = f"STRICTER CANDLES: 60% BODY {money(v['0.6'])} · 70% {money(v['0.7'])} · LOOSER 40% {money(v['0.4'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 460, 900, 200, "FOLLOWS THE CANDLES", money(K_V81), KCOL81, T["rev1"], t)
    redacted_counter(ctx, 90, 690, 900, 200, "JUST HOLDS SPY", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t, 960)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["CALLED ONE CRASH."], W / 2, 470, T["Verd"] - 0.1, t, STAMP_OR, 820, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["THEN CRIED WOLF."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 820, 76, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #82", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "crash": s_crash, "ahead": s_ahead, "remember": s_remember,
            "bounce": s_bounce, "alarms": s_alarms, "score": s_score, "verdict": s_verdict, "loop": s_loop}
