# ================================================================ #75 overrides (floor-trader pivot points, S1 day trade)
LCOL = (0xFF, 0x7A, 0x2E)
HCOL = (0x4F, 0xC3, 0xF7)
NFCOL = (0x8A, 0xF5, 0xC0)
STAMP_GR = (0x0B, 0x8A, 0x4C)
NICK = (0xC9, 0xCE, 0xD6)


def nickel_coin(ctx, cx, cy, s, t, a=1.0, label="5¢"):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s * (0.8 + 0.2 * abs(math.cos(t * 2.2))), s)
    ctx.new_path(); ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(NICK, a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 72, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0xA8, 0xAE, 0xB8), a)); ctx.set_line_width(6); ctx.stroke()
    text(ctx, "5C", 0, 30, 86, C["ink"], a, HEAD, True, "center")
    ctx.restore()


def prop_nickel(ctx, x, y, px, t):
    nickel_coin(ctx, x + 200, y - 205 + math.sin(t * 5) * 6, 0.5, t)


def race75(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, show_acc=True, show_nf=False):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    ser = ([ACC] if show_acc else []) + ([NOFEE] if show_nf else [])
    vmax = max(12500.0, 1.08 * max(float(s_[x0:hi].max()) for s_ in ser))
    vmin = min(7500.0, 0.85 * min(float(s_[x0:hi].min()) for s_ in ser))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.35)
    text(ctx, "$10K START", bx + 8, yb - 10, 20, C["white"], 0.7, MONO, True, "left")
    if show_nf:
        xs, ys = series_xy(NOFEE, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, NFCOL, 7, a, glow=True)
        mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "grad", t, "neutral", False, True)
    if show_acc:
        xs, ys = series_xy(ACC, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, LCOL, 8, a, glow=True)
        mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    if show_acc:
        rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, "PIVOT DAY TRADER", lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left"); ly += 30
    if show_nf:
        rect(ctx, lx, ly, 26, 10, NFCOL); text(ctx, "SAME TRADES, NO FEES", lx + 35, ly + 10, 22, NFCOL, a, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x0C, 0x24, 0x2A), (0x02, 0x06, 0x08))
    god_rays(ctx, W / 2, 470, t, 0.08, NFCOL, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 380); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "2,206", 0, 0, 290, GOLD, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 630); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "DAY TRADES", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 800, "SPY · ONE FAMOUS LINE · 2005-2024", C["cream"], back(prog(tl, 0.8, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_nickel)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_nickel)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #75", C["cream"], a, 26, -0.03)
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


def evidence(ctx, cx, cy, t, a=1.0, label="ONE NICKEL", hidden="$0.0? PER $???"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2008-12-31"); CUR1 = di("2006-12-29")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x22, 0x26), (0x02, 0x06, 0x08))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["A12"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Profit"] - 0.1, T["Or"] - 0.2, "PROFIT", "LOSS", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["A12"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (SC["pivots"] - 0.2, di("2005-09-30"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race75(ctx, t, up, 0, XE1, a=rc, years=(2005, 2006, 2007, 2008), curtain=CUR1)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], NFCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["A12"] else None)


def cndl(ctx, x, o, h, l, c, w=70, a=1.0):
    col = GRNC if c >= o else REDC
    ctx.new_path(); ctx.move_to(x, h); ctx.line_to(x, l); ctx.set_source_rgba(*rgba(C["white"], a)); ctx.set_line_width(6); ctx.stroke()
    card(ctx, x - w / 2, min(o, c), w, max(abs(c - o), 6), col, a, 6, shadow=False, border=C["ink"])


def s_pivots(ctx, t, s0, s1):
    grid_bg(ctx, (0x0C, 0x20, 0x28), (0x02, 0x06, 0x08))
    tag(ctx, 540, 450, "PIVOT POINTS · A DAY TRADER CLASSIC", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    # schematic: yesterday's candle and the lines it creates (not data)
    k = back(prog(t, s0 + 0.1, 0.35))
    cndl(ctx, 230, 760, 600, 930, 700, 90, max(k, 0.01))
    for lab, yy, tt, col in (("HIGH", 600, T["high"], C["white"]), ("LOW", 930, T["low"], C["white"]), ("CLOSE", 700, T["close29"], C["white"])):
        if t > tt - 0.1:
            text(ctx, lab, 300, yy + 10, 30, col, back(prog(t, tt - 0.1, 0.3)), MONO, True, "left")
    lines = (("R1", 620, C["grey"]), ("PIVOT", 745, GOLD), ("S1 · BUY ZONE", 870, GRNC))
    for j, (lab, yy, col) in enumerate(lines):
        p = ease(prog(t, T["lines"] + j * 0.45, 0.4))
        if p <= 0:
            continue
        for jj in range(int(13 * p)):
            rect(ctx, 440 + jj * 40, yy - 3, 24, 6, col, 0.95)
        text(ctx, lab, 960, yy - 14, 30, col, p, MONO, True, "right")
    bunting(ctx, "THE LINES", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    yS = 820
    for jj in range(22):
        rect(ctx, 140 + jj * 40, yS - 3, 24, 6, GRNC, 0.95)
    text(ctx, "S1", 980, yS + 10, 30, GRNC, 1, MONO, True, "right")
    # schematic intraday path dipping to S1 then drifting to the close
    k = clamp((t - T["dips"] + 0.2) / 1.6)
    pts = [(140, 640), (230, 700), (300, 690), (380, 760), (450, 820), (530, 780), (620, 800), (700, 740), (790, 770), (880, 720), (950, 735)]
    n = max(2, int(len(pts) * k))
    if t > T["dips"] - 0.3:
        poly(ctx, [p_[0] for p_ in pts[:n]], [p_[1] for p_ in pts[:n]], C["white"], 6, 1, glow=True)
    if t > T["buy40"] - 0.1:
        ctx.new_path(); ctx.arc(450, 820, 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC)); ctx.fill()
        tag(ctx, 450, 920, "BUY AT S1", GRNC, back(prog(t, T["buy40"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["sell45"] - 0.1:
        ctx.new_path(); ctx.arc(950, 735, 16, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        tag(ctx, 780, 600, "SELL AT THE BELL", REDC, back(prog(t, T["sell45"] - 0.1, 0.3)), 40, 0.03, C["white"])
    if t > T["closing"] - 0.2:
        bell(ctx, 950, 1040, 0.55 * back(prog(t, T["closing"] - 0.2, 0.3)) + 1e-3, t)
    tag(ctx, 540, 450, "ONE DAY · IN AND OUT", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_test(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2005-12-30")), (SC["fires"], di("2007-12-31"))])
    race75(ctx, t, up, 0, di("2010-12-31"), box=(110, 560, 860, 380), years=(2005, 2007, 2009), curtain=di("2008-01-02"))
    tag(ctx, 540, 450, "$10,000 · SPY · 20 YEARS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    bunting(ctx, "THE TEST", t, s0, [LCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: e, prop=prop_flag)


def s_fires(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x10, 0x06), (0x07, 0x03, 0x01))
    tag(ctx, 540, 450, "IT FIRES ON 4 OF EVERY 10 DAYS", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    lit = (1, 3, 6, 8)
    for k in range(10):
        pk = back(prog(t, s0 + 0.1 + k * 0.06, 0.3))
        if pk <= 0:
            continue
        cx = 150 + (k % 5) * 195; cy = 640 + (k // 5) * 230
        on = k in lit and t > T["four56"] - 0.1
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -80, -95, 160, 190, GOLD if on else (0x30, 0x34, 0x44), 1, 16, border=C["ink"])
        text(ctx, "DAY", 0, -40, 28, C["ink"] if on else C["grey"], 1, MONO, True, "center")
        text(ctx, str(k + 1), 0, 50, 90, C["ink"] if on else C["grey"], 1, HEAD, True, "center")
        ctx.restore()
    n = int(clamp((t - s0) / max(0.5, s1 - s0)) * _R["trades"])
    text(ctx, f"TRADES: {n:,}", 540, 1120, 50, C["white"], 1, MONO, True, "center", outline=8, ocol=C["ink"])
    bunting(ctx, "HOW OFTEN?", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e)


def s_bleed(ctx, t, s0, s1):
    rain_bg(ctx, t)
    # win meter (with fees)
    wr = _R["winrate"]
    g = ease(prog(t, s0 + 0.05, 0.8))
    card(ctx, 140, 470, 800, 90, (0x10, 0x12, 0x1C), 1, 20, border=C["grey"])
    card(ctx, 140, 470, max(800 * wr * g, 10), 90, LCOL, 1, 20, border=C["ink"])
    for jj in range(4):
        rect(ctx, 538, 460 + jj * 30, 4, 18, C["white"], 0.9)
    text(ctx, f"WINS: {wr * 100 * g:.0f}%", 160, 530, 46, C["ink"], 1, HEAD, True, "left")
    text(ctx, "HALF", 560, 610, 26, C["white"], 0.8, MONO, True, "left")
    for k, y in enumerate(range(2005, 2025)):
        tt = T["Eighteen"] - 0.1 + k * 0.05
        pk = back(prog(t, tt, 0.25))
        if pk <= 0:
            continue
        r_ = YR75[str(y)] if str(y) in YR75 else YR75[y]
        cx = 175 + (k % 5) * 182; cy = 700 + (k // 5) * 105
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -80, -42, 160, 84, GRNC if r_ >= 0 else REDC, 1, 12, border=C["ink"])
        text(ctx, str(y), 0, 14, 40, C["ink"] if r_ >= 0 else C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE BLEED", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if (e != "talk" and t > T["Eighteen"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x22, 0x10), (0x08, 0x06, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Every"] - 0.12:
        big_title(ctx, "THAT", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "NICKEL...", W / 2, 790, 180, NICK, back(prog(t, T["nickel75"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        nickel_coin(ctx, 540, 720, 1.5 * back(prog(t, T["Every"] - 0.1, 0.35)) + 1e-3, t)
        if t > T["five"] - 0.1:
            tag(ctx, 540, 470, "$0.05 PER $100 (0.05%)", GOLD, back(prog(t, T["five"] - 0.1, 0.3)), 44, -0.03, C["ink"])
        if t > T["in84"] - 0.1:
            tag(ctx, 540, 1000, "WHEN YOU BUY · AND WHEN YOU SELL", C["cream"], back(prog(t, T["in84"] - 0.1, 0.3)), 36, 0.02)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], NICK, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_paid(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x08, 0x10), (0x06, 0x02, 0x04))
    god_rays(ctx, W / 2, 700, t, 0.06, REDC, 12, 1200)
    k = clamp((t - T["Until"]) / max(0.5, T["times"] + 0.3 - T["Until"]))
    n = int(k * _R["payments"])
    text(ctx, "PAID", W / 2, 560, 110, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    text(ctx, f"{n:,}", W / 2, 800, 230, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    text(ctx, "TIMES", W / 2, 960, 110, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    for q in range(int(k * 14)):
        nickel_coin(ctx, 150 + (q * 137) % 800, 1080 + (q % 3) * 18, 0.28, t + q)
    bunting(ctx, "TINY?", t, s0, [C["red"], C["ink"], NICK, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e)


def s_nofee(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    up = race_idx(t, [(s0 + 0.05, di("2012-12-31")), (T["ten103"], N - 1)])
    race75(ctx, t, up, 0, N - 1, box=(110, 560, 860, 380), years=(2005, 2010, 2015, 2020, 2024), show_acc=False, show_nf=True)
    if t < T["Zero"] - 0.1:
        tag(ctx, 540, 450, "SAME 2,206 TRADES · NO NICKEL", NFCOL, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["ten103"] - 0.1:
        tag(ctx, 540, 1105, f"NO FEES: {money(_R['nofee'])}", NFCOL, back(prog(t, T["ten103"] - 0.1, 0.3)), 46, 0.02, C["ink"])
    if t > T["Zero"] - 0.1:
        stamp_box(ctx, ["ZERO EDGE."], W / 2, 470, T["Zero"] - 0.1, t, C["red"], 560, 74, -0.04)
    bunting(ctx, "NO NICKEL", t, s0, [NFCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["Zero"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"FEE 0.01%: {money(_R['fee1bp'])} · NO FEE: {money(_R['nofee'])} · 0.10%: {money(_R['fee10'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "PIVOT DAY TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING SPY", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["THE LINE IS REAL."], W / 2, 470, T["line124"] - 0.1, t, STAMP_GR, 860, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["THE EDGE ISN'T."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 780, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #76", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "pivots": s_pivots, "rule": s_rule, "test": s_test, "fires": s_fires, "bleed": s_bleed,
            "remember": s_remember, "paid": s_paid, "nofee": s_nofee, "score": s_score, "verdict": s_verdict, "loop": s_loop}
