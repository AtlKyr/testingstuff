# ================================================================ #72 overrides (Supertrend 10/3)
LCOL = (0xFF, 0x7A, 0x2E)
HCOL = (0x4F, 0xC3, 0xF7)
STAMP_GR = (0x0B, 0x8A, 0x4C)
CASHC = (0xFF, 0x9F, 0x43)
RLAB = "SUPERTREND TRADER"


def st_mini(ctx, cx, cy, s, t, a=1.0):
    """schematic price with a green line under, flipping to red above (not data)"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -140, -110, 280, 220, (0x0C, 0x10, 0x1C), a, 20, border=C["ink"])
    px = [-110, -70, -30, 10, 40, 70, 110]; py = [40, 10, -30, -50, -10, 30, 60]
    ctx.new_path(); ctx.move_to(px[0], py[0])
    for x_, y_ in zip(px[1:], py[1:]):
        ctx.line_to(x_, y_)
    ctx.set_source_rgba(*rgba(C["white"], a)); ctx.set_line_width(8); ctx.stroke()
    ph = (math.sin(t * 2) * 0.5 + 0.5)
    ctx.new_path(); ctx.move_to(-110, 75); ctx.line_to(-30, 35); ctx.line_to(10, 5)
    ctx.set_source_rgba(*rgba(GRNC, a)); ctx.set_line_width(9); ctx.stroke()
    ctx.new_path(); ctx.move_to(40, -60); ctx.line_to(110, -40)
    ctx.set_source_rgba(*rgba(REDC, a * (0.5 + 0.5 * ph))); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def prop_st(ctx, x, y, px, t):
    st_mini(ctx, x + 205, y - 200 + math.sin(t * 5) * 8, 0.55, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x26, 0x16), (0x01, 0x06, 0x03))
    god_rays(ctx, W / 2, 470, t, 0.08, GRNC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "80 BUY SIGNALS", 0, 0, fit(ctx, "80 BUY SIGNALS", 200, 1000), GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "FOLLOW THEM?", 0, 0, fit(ctx, "FOLLOW THEM?", 170, 980), C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 770, "SPY · SUPERTREND (10, 3) · 2005-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "lab", lambda e: "shock" if e != "talk" else e, prop=prop_st)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "lab", lambda e: "shock", prop=prop_st)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #72", C["cream"], a, 26, -0.03)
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


def evidence(ctx, cx, cy, t, a=1.0, label="ONE RATIO", hidden="?? OUT OF ??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2008-12-31")
CUR1 = di("2007-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], XS0 + 20), (SC["line"] - 0.2, di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x26, 0x18), (0x02, 0x08, 0x04))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One17"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trust"] - 0.1, T["Or"] - 0.2, "SUPERTREND", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One17"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, x0=XS0, years=(2006, 2007, 2008), bands=True)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One17"] else None)


def st_chart(ctx, t, i0, i1, up, box, a=1.0, dots=True, tmark=None):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    up = max(i0 + 2, min(up, i1))
    seg = np.r_[CL[i0:i1 + 1], STV[i0:i1 + 1]]
    lo, hi = float(seg.min()) * 0.98, float(seg.max()) * 1.02
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, a, glow=True)
    j = i0
    while j < up:
        k = j
        while k < up and STD[k] == STD[j]:
            k += 1
        xs2, ys2 = series_xy(STV, i0, i1, k, box, lo, hi, 1)
        n0 = j - i0
        poly(ctx, xs2[n0:], ys2[n0:], GRNC if STD[j] == 1 else REDC, 6, a)
        j = k
    if dots:
        for i in FLIPS:
            if i0 < i <= up:
                sx = sx_of(i, i0, i1, box); sy = by + bh - (OP[i] - lo) / (hi - lo) * bh
                ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC if INN[i] else REDC, a)); ctx.fill()
                ctx.new_path(); ctx.arc(sx, sy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(3); ctx.stroke()


def s_line(ctx, t, s0, s1):
    grid_bg(ctx, (0x08, 0x22, 0x16), (0x02, 0x06, 0x04))
    i0, i1 = di("2018-08-01"), di("2019-06-28")
    up = race_idx(t, [(s0 + 0.05, i0 + 5), (T["sell40"] + 0.3, i1)])
    st_chart(ctx, t, i0, i1, up, (130, 560, 820, 400), dots=t > T["buy35"] - 0.1)
    tag(ctx, 540, 450, "SUPERTREND · A LINE THAT FLIPS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    if t > T["green"] - 0.1:
        tag(ctx, 330, 1100, "GREEN UNDER = BUY", GRNC, back(prog(t, T["green"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["red"] - 0.1:
        tag(ctx, 760, 1100, "RED ABOVE = SELL", REDC, back(prog(t, T["red"] - 0.1, 0.3)), 40, 0.03, C["white"])
    bunting(ctx, "THE LINE", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2007-09-04"), di("2009-06-30")
    up = race_idx(t, [(s0 + 0.05, di("2008-01-31")), (T["t37"] + 0.4, di("2009-01-30")), (T["ahead"], i1)])
    st_chart(ctx, t, i0, i1, up, (130, 560, 820, 380))
    tag(ctx, 540, 450, "2007-2009 · THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["fourteen"] - 0.12:
        tag(ctx, 300, 1090, f"2008: {_R['y2008'] * 100:.0f}%", GRNC, back(prog(t, T["fourteen"] - 0.12, 0.3)), 50, -0.03, C["ink"])
    if t > T["t37"] - 0.12:
        tag(ctx, 770, 1090, f"MARKET: {_R['y2008_bh'] * 100:.0f}%", REDC, back(prog(t, T["t37"] - 0.12, 0.3)), 50, 0.03, C["white"])
    if t > T["way"] - 0.12:
        tag(ctx, 540, 1000, "MARCH 2009: WAY AHEAD", GOLD, back(prog(t, T["way"] - 0.12, 0.3)), 44, -0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["fourteen"]) else e)


def s_flip(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2011-06-01"), di("2013-12-31")
    up = race_idx(t, [(s0 + 0.05, i0 + 10), (T["flipping"] + 0.4, i1)])
    st_chart(ctx, t, i0, i1, up, (130, 560, 820, 400))
    tag(ctx, 540, 450, "2011-2013 · THE MARKET CLIMBS", GRNC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    nflip = sum(1 for i in FLIPS if i0 < i <= up)
    if t > T["line73"] - 0.1:
        tag(ctx, 540, 1100, f"FLIPS: {nflip}", GOLD, back(prog(t, T["line73"] - 0.1, 0.3)), 52, 0.02, C["ink"])
    bunting(ctx, "FLIP, FLIP, FLIP", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_flag)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Every"] - 0.12:
        big_title(ctx, "THAT", W / 2, 560, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "RATIO...", W / 2, 740, 170, GOLD, back(prog(t, T["ratio78"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        tag(ctx, 540, 450, "EVERY SELL, THEN THE BUY BACK", C["cream"], back(prog(t, T["Every"] - 0.12, 0.3)), 38, -0.03)
        for k, (i_s, i_b, hi_) in enumerate(_BS):
            pk = back(prog(t, T["Every"] - 0.1 + k * 0.012, 0.25))
            if pk <= 0:
                continue
            cx = 160 + (k % 10) * 84; cy = 560 + (k // 10) * 66
            kk = t > T["Three"] - 0.15 + k * 0.012
            col = (0x30, 0x34, 0x44) if not kk else (REDC if hi_ else GRNC)
            ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
            card(ctx, -32, -26, 64, 52, col, 1, 10, shadow=False, border=C["ink"])
            ctx.restore()
        if t > T["higher"] - 0.12:
            tag(ctx, 540, 1110, f"{_R['rebuy_higher']} OF {_R['rebuys']} BUYBACKS COST MORE", REDC, back(prog(t, T["higher"] - 0.12, 0.3)), 44, 0.02, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


XE2 = di("2015-12-31")
CUR2 = di("2014-12-31")


def s_leak(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x16, 0x2A), (0x02, 0x04, 0x08))
    up = race_idx(t, [(s0 + 0.05, di("2010-12-31")), (T["August"], I_LAST), (T["again"] + 0.3, CUR2)])
    race2(ctx, t, up, XE2, curtain=CUR2, x0=XS0, years=(2005, 2008, 2011, 2014), box=(110, 560, 860, 360), bands=True)
    if t > T["August"] - 0.1:
        tag(ctx, 540, 450, "LAST DAY IN FRONT: AUG 30, 2013", GOLD, back(prog(t, T["August"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    if t > T["slice"] - 0.5 and t < T["After"] - 0.1:
        tag(ctx, 540, 450, "EACH FLIP: A SMALL SLICE", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    bunting(ctx, "THE LEAK", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["never"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"ATR 7: {money(_R['variants']['7/3'])} · MULTIPLIER 2: {money(_R['variants']['10/2'])} · ZERO FEES: {money(_R['fee0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · APR 2005 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE SUPERTREND TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["GREEN LINE, RED LINE."], W / 2, 470, T["Green"] - 0.1, t, STAMP_GR, 880, 78, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["SAME SLOW LEAK."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #73", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "line": s_line, "y2008": s_y2008, "flip": s_flip, "remember": s_remember,
            "leak": s_leak, "score": s_score, "verdict": s_verdict, "loop": s_loop}
