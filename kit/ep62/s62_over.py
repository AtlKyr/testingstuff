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
