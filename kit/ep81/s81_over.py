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
