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
