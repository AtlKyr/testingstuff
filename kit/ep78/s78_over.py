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
