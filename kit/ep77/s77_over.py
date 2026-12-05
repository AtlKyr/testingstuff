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
