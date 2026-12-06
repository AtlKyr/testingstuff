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
    fri_page(ctx, x + 215, y - 250 + math.sin(t * 3) * 8, 0.8, t)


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
