# ================================================================ #59 overrides (bullish engulfing: buy the candle, sell a week later)
LCOL = (0x22, 0xE5, 0x8B)      # CANDLE (green)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
CASHC = (0xFF, 0xB0, 0x40)
XE1 = di("2009-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #59", C["cream"], a, 26, -0.03)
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


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ticks=None, show_bh=True):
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
    if ticks:
        for k in ticks:
            if s0_ <= TB[k] <= up:
                xs_ = sx_of(TB[k], s0_, xe, RBOX)
                rect(ctx, xs_ - 3, by - 14, 6, 26, GRNC if TRET[k] > 0 else REDC, a)
    hi = up + 1
    vmax = max(14000.0, 1.12 * float(max(np.nanmax(HV[s0_:hi]) if show_bh else 0, np.nanmax(SV[s0_:hi]))))
    vmin = min(5000.0, 0.85 * float(min(np.nanmin(HV[s0_:hi]), np.nanmin(SV[s0_:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    if show_bh:
        xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
        poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True)
    poly(ctx, xs2, ys2, LCOL, 6, 1, glow=True)
    if show_bh:
        off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
        mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "detective", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    if show_bh:
        rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "BUY & HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "THE CANDLE", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")
    return vmin, vmax


def evidence(ctx, cx, cy, t, a=1.0, label="ONE WEEK IN AUGUST", hidden="AUG ??, 20?? · -??%"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def engulf_pair(ctx, cx, cy, s, t, pr, pg, a=1.0):
    """schematic: small red candle, then a big green candle that swallows it (pg grows 0..1)"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    if pr > 0:
        ctx.save(); ctx.translate(-120, 0); ctx.scale(max(pr, 1e-3), max(pr, 1e-3))
        rect(ctx, -5, -150, 10, 300, C["white"], 0.9 * a)
        card(ctx, -50, -100, 100, 200, REDC, a, 8, shadow=False, border=C["ink"])
        ctx.restore()
    if pg > 0:
        hh = 150 + 120 * ease(pg)
        ctx.save(); ctx.translate(120, 0)
        rect(ctx, -6, -hh - 60, 12, 2 * hh + 120, C["white"], 0.9 * a)
        card(ctx, -75, -hh, 150, 2 * hh, GRNC, a, 10, shadow=False, border=C["ink"])
        ctx.restore()
        if pg >= 1:
            for yy in (-100, 100):
                rect(ctx, -170, yy - 2, 380, 4, GOLD, 0.6 * a * (0.6 + 0.4 * math.sin(t * 8)))
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x24, 0x18), (0x01, 0x06, 0x04))
    god_rays(ctx, W / 2, 470, t, 0.08, GRNC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 420); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "153", 0, 0, 340, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 620); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "BUY CANDLES", 0, 0, 140, GRNC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 800); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "TRUST THEM?", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.9:
        tag(ctx, 540, 940, "BULLISH ENGULFING · SPY 2005-2024", C["cream"], back(prog(tl, 0.9, 0.3)), 28, -0.03)


def prop_engulf(ctx, x, y, px, t):
    ctx.save(); ctx.translate(x + 170, y - 170); ctx.rotate(-0.08 + 0.06 * math.sin(t * 4))
    card(ctx, -110, -130, 220, 260, C["cream"], 1, 16, border=C["ink"])
    engulf_pair(ctx, 0, 0, 0.38, t, 1, 1)
    ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_engulf)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_engulf)


RACE1 = lambda t: race_idx(t, [(T["B"], 2), (SC["candle"], di("2006-06-30")), (SC["y2008"], di("2007-12-31"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.1, T["just"] - 0.3, "FOLLOW THE CANDLE", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2008-01-02"), a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_candle(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    pr = back(prog(t, s0 + 0.1, 0.35)); pg = prog(t, T["green"] - 0.1, T["swallows"] + 0.4 - T["green"])
    engulf_pair(ctx, 540, 800, 1.3, t, pr, pg)
    if t > T["red"] - 0.1:
        tag(ctx, 380, 1090, "RED DAY", REDC, back(prog(t, T["red"] - 0.1, 0.3)), 40, -0.04, C["white"])
    if t > T["green"] - 0.1:
        tag(ctx, 720, 1090, "GREEN DAY SWALLOWS IT", GRNC, back(prog(t, T["swallows"] - 0.1, 0.3)), 34, 0.04, C["ink"])
    big_title(ctx, "BULLISH ENGULFING", W / 2, 480, 120, GOLD, back(prog(t, T["bullish"] - 0.15, 0.35)), 980, -0.03, 14)
    bunting(ctx, "THE CANDLE", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x1C, 0x30), (0x03, 0x05, 0x0A))
    tag(ctx, 540, 470, "$10,000 · SPY 2005-2024 · 0.05% FEES", GOLD, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    days = ["SIGNAL", "DAY 1", "2", "3", "4", "5", "DAY 6"]
    for k, dname in enumerate(days):
        p = back(prog(t, s0 + 0.1 + k * 0.08, 0.3))
        if p <= 0:
            continue
        x = 110 + k * 143
        col = GRNC if k == 0 else ((0x2A, 0x6B, 0x4B) if 1 <= k <= 5 and t > T["buy"] else (0x30, 0x36, 0x40))
        ctx.save(); ctx.translate(x, 700); ctx.scale(p, p)
        card(ctx, -62, -60, 124, 120, col, 1, 12, border=C["ink"])
        text(ctx, dname, 0, 12, fit(ctx, dname, 34, 110), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["buy"] - 0.1:
        stamp_box(ctx, ["BUY AT THE OPEN"], 330, 900, T["buy"] - 0.1, t, STAMP_GR, 420, 48, -0.05)
    if t > T["sell"] - 0.1:
        stamp_box(ctx, ["SELL AT THE OPEN"], 760, 1030, T["sell"] - 0.1, t, C["red"], 420, 48, 0.05)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x14, 0x06), (0x08, 0x04, 0x01))
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["Most"] + 0.4, di("2009-01-02"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-01-05"), ticks=T08 if t > T["nine"] - 0.1 else None)
    if t > T["nine"] - 0.12:
        tag(ctx, 540, 470, "2008: 9 CANDLE TRADES", GOLD, back(prog(t, T["nine"] - 0.12, 0.3)), 44, -0.03, C["ink"])
    if t > T["Most"] - 0.12:
        tag(ctx, 540, 1095, "7 LOST · 2 WON", REDC, back(prog(t, T["Most"] - 0.12, 0.3)), 48, 0.02, C["white"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["Most"]) else e)


def s_trades(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x10, 0x2A), (0x03, 0x03, 0x0A))
    tag(ctx, 540, 470, f"{_R['trades']} TRADES · 2005-2024", C["cream"], back(prog(t, T["t138"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    ta, tb_ = T["t138"], T["fewer"] + 0.3
    for k in range(138):
        col_, row_ = k % 14, k // 14
        x = 105 + col_ * 67; y = 570 + row_ * 52
        p = back(prog(t, s0 + 0.05 + k * 0.006, 0.25))
        if p <= 0:
            continue
        rev = t > ta + (tb_ - ta) * k / 138
        col = (GRNC if TRET[k] > 0 else REDC) if rev else (0x30, 0x36, 0x40)
        ctx.new_path(); ctx.arc(x, y, 21 * p, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
    if t > T["fewer"] - 0.1:
        nw = sum(1 for r in TRET if r > 0)
        pk = back(prog(t, T["fewer"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -58, 800, 116, (0x08, 0x08, 0x10), 1, 20, border=GOLD)
        text(ctx, f"WON {nw}", -190, 22, 70, GRNC, 1, HEAD, True, "center"); text(ctx, "·", 0, 22, 70, C["white"], 1, HEAD, True, "center")
        text(ctx, f"LOST {138 - nw}", 200, 22, 70, REDC, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "20 YEARS", t, s0, [GOLD, C["ink"], GRNC, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x16, 0x06), (0x08, 0x04, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT WEEK", W / 2, 540, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "IN AUGUST...", W / 2, 720, 150, GOLD, back(prog(t, T["Now"] + 0.6, 0.35)), 980, 0.02, 14)
    cal_page(ctx, 540, 990, 0.75 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "AUG 20??", "?", 1, -0.06 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_aug(ctx, t, s0, s1):
    bg_fill(ctx, (0x20, 0x0A, 0x14), (0x06, 0x02, 0x04))
    i0, i1 = di("2015-08-03"), di("2015-08-31")
    k = clamp((t - s0) / max(0.1, (T["sells"] + 0.3 - s0))) * (Q_SELL15 - i0) / (i1 - i0)
    if t > T["Ten"]:
        k = (Q_SELL15 - i0 + (i1 - Q_SELL15) * clamp((t - T["Ten"]) / 1.5)) / (i1 - i0)
    cz_chart(ctx, (130, 600, 820, 380), i0, i1, k, t, 1,
             labels=(("AUG 3", "2015-08-03"), ("AUG 14", "2015-08-14"), ("AUG 24", "2015-08-24"), ("AUG 31", "2015-08-31")),
             marks=((Q_SIG, CL[Q_SIG], "THE CANDLE", GOLD, -70, T["Friday"]), (Q_BUY, OP[Q_BUY], "BUY", GRNC, -110, T["Monday"]),
                    (Q_SELL15, OP[Q_SELL15], "SELL", REDC, 80, T["sells"])), hl=Q_SIG if t > T["Friday"] else None)
    tag(ctx, 540, 470, "AUGUST 2015 · SPY DAILY CANDLES", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 36, -0.03, C["ink"])
    if t > T["Ten"] - 0.12:
        pk = back(prog(t, T["Ten"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -60, 800, 120, REDC, 1, 22, border=C["ink"])
        s_ = f"{(RAWO[Q_SELL15] / RAWO[Q_BUY] - 1) * 100:.1f}% IN ONE WEEK"
        text(ctx, s_, 0, 24, fit(ctx, s_, 70, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "AUGUST 2015", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "shock" if (e != "talk" and t > T["sells"]) else e)


def s_peak(ctx, t, s0, s1):
    bg_fill(ctx, (0x0E, 0x1A, 0x2E), (0x02, 0x04, 0x08))
    up = race_idx(t, [(s0 + 0.05, di("2005-12-30")), (T["Never"] + 0.6, N - 1)])
    xe = N - 1
    vmin, vmax = race_chart(ctx, t, up, xe, years=(2005, 2010, 2015, 2020, 2024), show_bh=False)
    if t > T["peaked"] - 0.1:
        bx, by, bw, bh = RBOX
        px_ = sx_of(Q_PEAK, 0, xe, RBOX); py_ = by + bh - (SV[Q_PEAK] - vmin) / (vmax - vmin) * bh
        ctx.new_path(); ctx.arc(px_, py_, 16 + 4 * math.sin(t * 8), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
        tag(ctx, px_ + 230, py_ - 60, f"PEAK: {money(SV[Q_PEAK])} · SEP 2005", GOLD, back(prog(t, T["peaked"] - 0.1, 0.3)), 28, 0.0, C["ink"])
    if t > T["Never"] - 0.1:
        tag(ctx, 540, 1095, "NEVER ABOVE IT AGAIN", REDC, back(prog(t, T["Never"] - 0.1, 0.3)), 46, 0.02, C["white"])
    tag(ctx, 540, 470, "HIS ACCOUNT · 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "HIS ACCOUNT", t, s0, [LCOL, C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc = _R["scan"]
        s_ = f"HOLD 1 DAY: {money(sc['1'])} · 2 WEEKS: {money(sc['10'])} · 1 MONTH: {money(sc['21'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005-2024 · {_R['trades']} TRADES · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE CANDLE", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "BUY & HOLD", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["IT SWALLOWED", "THE RED DAY."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 820, 72, -0.05)
    if t > T["big"] - 0.1:
        stamp_box(ctx, ["THEN HIS MONEY."], W / 2, 700, T["big"] - 0.1, t, C["red"], 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #60", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "candle": s_candle, "rule": s_rule, "y2008": s_y2008, "trades": s_trades,
            "remember": s_remember, "aug": s_aug, "peak": s_peak, "score": s_score, "verdict": s_verdict, "loop": s_loop}
