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
    ctx.save(); ctx.translate(x + 160, y - 150); ctx.rotate(-0.1 + 0.08 * math.sin(t * 4))
    month_page(ctx, 0, 0, 0.5, "NOV", "-3.7%", REDC, 1, 0)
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
    sticker(ctx, t, T["B"] + 0.1, T["Nov"] - 0.05, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    tag(ctx, 540, 470, "$10,000 · SPY 2005-2024 · 0.05% FEES", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    items = (("BAD MONTH", "-3.7%+", REDC, 200, T["bad"] - 0.3, "SELL"), ("NEXT MONTH", "CASH", CASHC, 540, T["sit"] - 0.2, "SKIP"),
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
