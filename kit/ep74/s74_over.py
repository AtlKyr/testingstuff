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
