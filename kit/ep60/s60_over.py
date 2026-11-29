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
    tag(ctx, 540, 470, "THE 12 AFC YEARS · SPY UNTIL THE NEXT GAME", C["cream"], back(prog(t, T["twelve"] - 0.15, 0.3)), 28, -0.03, C["ink"])
    for k, r in enumerate(AFC_ROWS):
        p = back(prog(t, T["twelve"] - 0.1 + k * 0.05, 0.3))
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
