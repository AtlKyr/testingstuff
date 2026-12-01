# ================================================================ #66 overrides ("gaps always fill": buy a 1% gap-down open, sell at the fill)
LCOL = (0xFF, 0x7A, 0x2E)      # GAP TRADER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
GAPC = (0xFF, 0xD2, 0x4A)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30")


def gap_pair(ctx, cx, cy, s, t, filled=True, a=1.0, k=1.0):
    """schematic: yesterday's green candle, a dashed 'yesterday's close' line, today's candle opening below it.
    k (0..1) grows today's candle; filled -> it reaches the dashed line (gold check), else it closes lower."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    candle(ctx, -230, -170, 110, 200, GRNC, a, 40)                     # yesterday: body top at -170 = its close
    for xx in range(-280, 300, 36):
        rect(ctx, xx, -174, 22, 6, GAPC, a)
    text(ctx, "YESTERDAY'S CLOSE", 300, -190, 30, GAPC, a, MONO, True, "right")
    # today: opens at -60 (1% lower)
    o = -60
    if filled:
        top = o - (o - (-170)) * clamp(k)
        card(ctx, 60, top, 110, max(6, o - top), GRNC, a, 8, shadow=False, border=C["ink"])
        rect(ctx, 111, top - 40, 8, 40 + (o - top) + 40, C["ink"], a)
        if k >= 1:
            check(ctx, 230, -150, 34, GRNC, a, 10)
    else:
        bot = o + 220 * clamp(k)
        rect(ctx, 111, o - 30, 8, (bot - o) + 70, C["ink"], a)
        card(ctx, 60, o, 110, max(6, bot - o), REDC, a, 8, shadow=False, border=C["ink"])
        if k >= 1:
            xmark(ctx, 230, -150, 26, REDC, 10)
    # the gap bracket
    rect(ctx, 20, -170, 6, 110, C["white"], 0.7 * a)
    text(ctx, "GAP", -5, -100, 30, C["white"], a, MONO, True, "right")
    ctx.restore()


def prop_tag66(ctx, x, y, px, t):
    price_tag(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.6, "-1%", REDC, C["white"], 1, -0.15 + 0.06 * math.sin(t * 3))


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #66", C["cream"], a, 26, -0.03)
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


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None, twin=False):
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
    for i in GAPI:                                       # gold ticks on gap days
        if s0_ <= i <= up:
            x_ = sx_of(i, s0_, xe, RBOX); rect(ctx, x_ - 2, by + bh - 18, 4, 18, GAPC, 0.9 * a)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "GAP TRADER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="ONE NUMBER", hidden="?? IN 10"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x03, 0x02, 0x06))
    god_rays(ctx, W / 2, 430, t, 0.07, REDC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "1% GAP DOWN.", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "ALWAYS FILLS?", 0, 0, 160, GAPC, 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    gap_pair(ctx, 560, 880, 1.25 * s_, t, True, 1, 0.55 + 0.45 * abs(math.sin(t * 1.3)) if tl > 0.2 else 0.55)
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 1100, "SPY · EVERY 1% GAP-DOWN SINCE 2005", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_tag66)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_tag66)


CUR = di("2008-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["rule"], di("2006-06-30")), (SC["y2008"], CUR)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trade"] - 0.1, T["Or"] - 0.2, "TRADE THE FILL", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=CUR, a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    rows = (("OPENS 1% LOWER: BUY THE OPEN", GRNC, T["Buy"] - 0.1, C["ink"]),
            ("BACK TO YESTERDAY'S CLOSE: SELL", GAPC, T["Sell33"] - 0.1, C["ink"]),
            ("NO FILL? SELL AT THE CLOSE", REDC, T["No"] - 0.1, C["white"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 440 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -38, 880, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 48, 840), fg, 1, HEAD, True, "center")
        ctx.restore()
    filled = t < T["No"] - 0.1
    k = ease(prog(t, T["climbs"] - 0.2, 1.2)) if filled else ease(prog(t, T["bell"] - 0.1, 1.0))
    gap_pair(ctx, 560, 940, 1.15, t, filled, 1, k)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_tag66 if t < T["Sell33"] else None)


def gap_line(ctx, t, i0, i1, up, gaps, box, show_dots=True, labels=()):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.95, float(RAWC[i0:i1 + 1].max()) * 1.04
    up = max(i0 + 2, min(up, i1))
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    nshow = 0
    for i in gaps:
        if i <= up and show_dots:
            sx = sx_of(i, i0, i1, box); sy = by + bh - (RAWO[i] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GAPC)); ctx.fill()
            ctx.new_path(); ctx.arc(sx, sy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
            nshow += 1
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    return nshow


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2008-01-02"), di("2008-12-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 3), (T["f43"] + 0.4, i1)])
    ns = gap_line(ctx, t, i0, i1, up, G08, (130, 580, 820, 360), labels=(("JAN 2008", "2008-01-25"), ("JUN", "2008-06-15"), ("DEC", "2008-12-05")))
    pk = back(prog(t, s0 + 0.05, 0.3))
    ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
    card(ctx, -330, -50, 660, 100, GAPC, 1, 18, border=C["ink"])
    text(ctx, f"2008 GAP-DOWNS: {ns}", 0, 24, 60, C["ink"], 1, HEAD, True, "center")
    ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GAPC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["f43"]) else e)


def s_oct15(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x08, 0x02, 0x04))
    i0, i1 = di("2008-10-06"), di("2008-10-22")
    box = (150, 580, 780, 380); bx, by, bw, bh = box
    k = ease(prog(t, s0 + 0.05, 1.6))
    lo, hi = cz_chart(ctx, box, i0, i1, k, t, 1, labels=(("OCT 6", "2008-10-07"), ("OCT 15", "2008-10-15"), ("OCT 22", "2008-10-21")), hl=I_O15)
    if t > T["no62"] - 0.1:                              # dashed "yesterday's close" for Oct 15
        n_ = i1 - i0 + 1; cw = bw / n_; cx = bx + (I_O15 - i0 + 0.5) * cw
        yy = by + bh - (CL[I_O15 - 1] - lo) / (hi - lo) * bh
        for xx in range(int(cx - 150), int(cx + 60), 26):
            rect(ctx, xx, yy - 3, 16, 6, GAPC, 1)
        tag(ctx, cx - 60, yy - 40, "NEVER CAME BACK", GAPC, back(prog(t, T["no62"] - 0.1, 0.3)), 26, 0.0, C["ink"])
    tag(ctx, 540, 470, "OCTOBER 15, 2008", REDC, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["white"])
    if t > T["eight66"] - 0.12:
        pk = back(prog(t, T["eight66"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"THAT TRADE: {_R['worst'][0]['r'] * 100:.1f}%"
        text(ctx, s_, 0, 26, fit(ctx, s_, 66, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "OCT 15", t, s0, [C["red"], C["ink"], GAPC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["eight66"]) else e)


def s_y2020(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2020-01-02"), di("2020-12-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 3), (T["ret"] + 0.6, i1)])
    ns = gap_line(ctx, t, i0, i1, up, G20, (130, 580, 820, 360), labels=(("JAN 2020", "2020-01-25"), ("JUN", "2020-06-15"), ("DEC", "2020-12-05")))
    tag(ctx, 540, 470, f"2020 GAP-DOWNS: {ns}", GAPC, back(prog(t, s0 + 0.05, 0.3)), 46, -0.03, C["ink"])
    if t > T["bruises"] - 0.12:
        tag(ctx, 540, 1110, "AND THE BRUISES", REDC, back(prog(t, T["bruises"] - 0.12, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "2020", t, s0, [GAPC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["bruises"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "ONE NUMBER...", W / 2, 700, 160, GOLD, back(prog(t, T["one85"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["How"] - 0.1:
        pk = back(prog(t, T["How"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 940); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -70, 800, 140, (0x05, 0x05, 0x05), 1, 18, border=GOLD)
        text(ctx, "SAME-DAY FILLS:", 0, -12, 40, C["white"], 1, MONO, True, "center")
        text(ctx, "?? IN 10", 0, 50, 56, (0x70, 0x76, 0x7B), 1, MONO, True, "center")
        ctx.restore()
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_reveal(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    pk = back(prog(t, s0 + 0.05, 0.35))
    ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
    card(ctx, -360, -60, 720, 120, GRNC, 1, 22, border=C["ink"])
    text(ctx, "FILLED: 4 IN 10", 0, 28, 74, C["ink"], 1, HEAD, True, "center")
    ctx.restore()
    if t > T["Six"] - 0.12:
        pk2 = back(prog(t, T["Six"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(max(pk2, 1e-3), max(pk2, 1e-3))
        card(ctx, -360, -50, 720, 100, REDC, 1, 22, border=C["ink"])
        text(ctx, "NO FILL: 6 IN 10", 0, 24, 62, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    cols = 16
    for k_, f_ in enumerate(GFILL):                     # all 256 gaps, coloured
        cx = 165 + (k_ % cols) * 50; cy = 700 + (k_ // cols) * 26
        tt = s0 + 0.15 + k_ * 0.006
        if t < tt:
            continue
        ctx.new_path(); ctx.arc(cx, cy, 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC if f_ else REDC, 0.95)); ctx.fill()
    if t > T["doesnt"] - 0.1:
        tag(ctx, 540, 1150, f"{_R['fills']} OF {_R['trades']} GAPS FILLED SAME DAY", C["cream"], back(prog(t, T["doesnt"] - 0.1, 0.3)), 30, 0.02, C["ink"])
    bunting(ctx, "THE NUMBER", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if (e != "talk" and t > T["Six"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['days']} DAYS IN THE MARKET", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE GAP TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"SAME GAPS, HELD TO THE CLOSE: {money(_R['hold_close'])} · ZERO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["HE MADE MONEY."], W / 2, 470, T["money"] - 0.1, t, STAMP_GR, 760, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["HOLDING MADE FAR MORE."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 900, 76, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #67", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "oct15": s_oct15, "y2020": s_y2020, "remember": s_remember,
            "reveal": s_reveal, "score": s_score, "verdict": s_verdict, "loop": s_loop}
