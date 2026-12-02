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
