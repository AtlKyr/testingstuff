# ================================================================ #69 overrides (On-balance volume vs its 20-day average)
LCOL = (0xB2, 0x6B, 0xFF)      # THE VOLUME TRADER (violet)
LCOL = (0xFF, 0x7A, 0x2E)      # keep the strategy line orange (LESSONS 37)
HCOL = (0x4F, 0xC3, 0xF7)
VOLC = (0xB2, 0x6B, 0xFF)      # theme colour for the volume line
STAMP_GR = (0x0B, 0x8A, 0x4C)


def vol_bars(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    card(ctx, -130, -130, 260, 260, (0x12, 0x14, 0x24), a, 22, border=C["ink"])
    hs = (60, 95, 80, 150)
    for k, h in enumerate(hs):
        hh = h * (0.85 + 0.15 * math.sin(t * 5 + k))
        card(ctx, -100 + k * 52, 100 - hh, 40, hh, VOLC if k < 3 else GRNC, a, 6, shadow=False, border=C["ink"])
    ctx.restore()


def prop_vol(ctx, x, y, px, t):
    vol_bars(ctx, x + 205, y - 200 + math.sin(t * 5) * 8, 0.62, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x1E, 0x0C, 0x36), (0x04, 0x02, 0x0A))
    god_rays(ctx, W / 2, 470, t, 0.08, VOLC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "140 TRADES", 0, 0, 220, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 600); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "LASTED 1 DAY", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 790, "SPY · ONE VOLUME LINE · 2005-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "grad", lambda e: "shock" if e != "talk" else e, prop=prop_vol)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "grad", lambda e: "shock", prop=prop_vol)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #69", C["cream"], a, 26, -0.03)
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


def evidence(ctx, cx, cy, t, a=1.0, label="THE TEN BEST DAYS", hidden="IN?  OUT?  ?? OF 10"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2009-12-31")
CUR1 = di("2008-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["obvline"], di("2006-06-30")), (SC["crashes"], CUR1)])


def legend69(ctx, box):
    bx, by, bw, bh = box
    rect(ctx, bx + 20, by + 18, 26, 10, LCOL); text(ctx, "VOLUME TRADER", bx + 55, by + 28, 22, LCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 48, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 58, 22, HCOL, 1, MONO, True, "left")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Trust"] - 0.1, T["Or"] - 0.2, "TRUST VOLUME", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, years=(2005, 2006, 2007, 2008, 2009), bands=False)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], VOLC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


OB0, OB1 = di("2016-01-04"), di("2016-07-29")


def obv_chart(ctx, t, i0, i1, up, box, a=1.0, show_ma=True, dots=True):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    up = max(i0 + 2, min(up, i1))
    h1 = bh * 0.45; box1 = (bx, by, bw, h1); box2 = (bx, by + h1 + 30, bw, bh - h1 - 30)
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.98, float(RAWC[i0:i1 + 1].max()) * 1.02
    xs, ys = series_xy(RAWC, i0, i1, up, box1, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, a, glow=True)
    text(ctx, "SPY PRICE", bx + 10, by + 26, 22, C["white"], 0.7 * a, MONO, True, "left")
    seg = np.r_[OBV[i0:i1 + 1], OBVMA[i0:i1 + 1]]
    lo2, hi2 = float(np.nanmin(seg)), float(np.nanmax(seg)); pad = (hi2 - lo2) * 0.08; lo2 -= pad; hi2 += pad
    for i in range(i0, up):            # IN shading under the OBV panel
        if INN[i]:
            x_ = sx_of(i, i0, i1, box2); rect(ctx, x_, box2[1], bw / (i1 - i0) + 1, box2[3], GRNC, 0.12 * a)
    xo, yo = series_xy(OBV, i0, i1, up, box2, lo2, hi2, 1); poly(ctx, xo, yo, VOLC, 6, a, glow=True)
    if show_ma:
        xm, ym = series_xy(OBVMA, i0, i1, up, box2, lo2, hi2, 1); poly(ctx, xm, ym, GOLD, 4, a)
    text(ctx, "VOLUME LINE (OBV)", bx + 10, box2[1] + 26, 22, VOLC, a, MONO, True, "left")
    if show_ma:
        text(ctx, "20-DAY AVERAGE", bx + bw - 10, box2[1] + 26, 22, GOLD, a, MONO, True, "right")
    if dots:
        for i in range(i0 + 1, up):
            if INN[i] != INN[i - 1]:
                sx = sx_of(i, i0, i1, box1); sy = by + h1 - (RAWO[i] - lo) / (hi - lo) * h1
                ctx.new_path(); ctx.arc(sx, sy, 8, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GRNC if INN[i] else REDC, a)); ctx.fill()


def s_obvline(ctx, t, s0, s1):
    grid_bg(ctx, (0x1A, 0x10, 0x30), (0x05, 0x03, 0x0C))
    up = race_idx(t, [(s0 + 0.05, OB0 + 3), (T["favorite"] + 0.6, OB1)])
    obv_chart(ctx, t, OB0, OB1, up, (130, 560, 820, 440), 1, show_ma=False, dots=False)
    tag(ctx, 540, 450, "VOLUME MOVES BEFORE PRICE?", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["onbal"] - 0.1:
        tag(ctx, 540, 1110, "ON-BALANCE VOLUME", VOLC, back(prog(t, T["onbal"] - 0.1, 0.3)), 46, 0.02, C["white"])
    bunting(ctx, "THE LINE", t, s0, [VOLC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    rows = (("LINE ABOVE ITS 20-DAY AVERAGE: BUY", GRNC, T["rises"] - 0.1, C["ink"]),
            ("LINE BELOW IT: SELL", REDC, T["drops"] - 0.1, C["white"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -460, -38, 920, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 870), fg, 1, HEAD, True, "center")
        ctx.restore()
    obv_chart(ctx, t, OB0, OB1, OB1, (130, 540, 820, 460), 1, show_ma=t > T["tday"] - 0.2, dots=t > T["buy"] - 0.1)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def day_card(ctx, cx, cy, i, r, stamp_txt, stamp_col, k, a=1.0):
    ctx.save(); ctx.translate(cx, cy)
    card(ctx, -215, -42, 430, 84, (0x1A, 0x1E, 0x2C), a, 14, border=C["ink"])
    text(ctx, DATES[i].strftime("%b %d, %Y").upper(), -195, 12, 28, C["white"], a, MONO, True, "left")
    text(ctx, f"{r * 100:+.1f}%", 60, 12, 32, GRNC if r > 0 else REDC, a, MONO, True, "left")
    if k > 0:
        ctx.save(); ctx.translate(150, 0); ctx.rotate(-0.12); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        card(ctx, -58, -26, 116, 52, stamp_col, a, 10, shadow=False, border=C["ink"])
        text(ctx, stamp_txt, 0, 12, fit(ctx, stamp_txt, 30, 104), C["white"] if stamp_col != GOLD else C["ink"], a, HEAD, True, "center")
        ctx.restore()
    ctx.restore()


def s_crashes(ctx, t, s0, s1):
    rain_bg(ctx, t)
    tag(ctx, 540, 450, "THE 10 WORST DAYS OF THE TEST", REDC, back(prog(t, T["worst"] - 0.1, 0.3)) if t > T["worst"] - 0.1 else back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    for k, i in enumerate(WORST10):
        tt = s0 + 0.15 + k * 0.1
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        cx = 300 + (k % 2) * 480; cy = 560 + (k // 2) * 100
        ks = back(prog(t, T["dodges"] - 0.1 + k * 0.12, 0.3)) if t > T["dodges"] - 0.1 else 0
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        day_card(ctx, cx, cy, i, _dr[i], "DODGED" if WORST_OUT[k] else "HELD", STAMP_GR if WORST_OUT[k] else C["red"], ks)
        ctx.restore()
    if t > T["shield"] - 0.12:
        tag(ctx, 540, 1110, f"DODGED {sum(WORST_OUT)} OF 10", GRNC, back(prog(t, T["shield"] - 0.12, 0.3)), 50, 0.02, C["ink"])
    bunting(ctx, "THE CRASHES", t, s0, [C["red"], C["ink"], VOLC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["eight"]) else e)


XE2 = di("2024-12-31")
CUR2 = di("2019-12-31")


def s_bill(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2009-12-31")), (T["tiny"] + 0.5, CUR2)])
    race2(ctx, t, up, XE2, curtain=CUR2, years=(2005, 2010, 2015, 2020), box=(110, 640, 860, 330), bands=False)
    pk = back(prog(t, T["f357"] - 0.1, 0.35))
    if pk > 0:
        ctx.save(); ctx.translate(540, 480); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -330, -60, 660, 120, VOLC, 1, 22, border=C["ink"])
        text(ctx, f"{_R['n']} TRADES", 0, 26, 76, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["tiny"] - 0.1:
        r = np.array([x["r"] for x in TRS]); lw = (r <= 0).mean()
        tag(ctx, 540, 1105, f"{lw * 100:.0f}% LOSERS · AVG LOSS {r[r <= 0].mean() * 100:.1f}%", REDC, back(prog(t, T["tiny"] - 0.1, 0.3)), 36, 0.02, C["white"])
    bunting(ctx, "THE BILL", t, s0, [VOLC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["tiny"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["He"] - 0.12:
        big_title(ctx, "THOSE TEN", W / 2, 520, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 960, -0.02, 14)
        big_title(ctx, "BEST DAYS...", W / 2, 700, 160, GRNC, back(prog(t, T["best87"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        tag(ctx, 540, 450, "THE 10 BEST DAYS OF THE TEST", GRNC, back(prog(t, T["He"] - 0.12, 0.3)), 40, -0.03, C["ink"])
        for k, i in enumerate(BEST10):
            pk = back(prog(t, T["He"] - 0.1 + k * 0.06, 0.3))
            if pk <= 0:
                continue
            cx = 300 + (k % 2) * 480; cy = 560 + (k // 2) * 100
            ks = back(prog(t, T["nine"] - 0.15 + k * 0.08, 0.3)) if t > T["nine"] - 0.15 else 0
            ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
            day_card(ctx, cx, cy, i, _dr[i], "MISSED" if BEST_OUT[k] else "IN", C["red"] if BEST_OUT[k] else STAMP_GR, ks)
            ctx.restore()
        if t > T["nine"] + 0.4:
            tag(ctx, 540, 1110, f"SAT OUT {sum(BEST_OUT)} OF 10", REDC, back(prog(t, T["nine"] + 0.4, 0.3)), 50, 0.02, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def mini_zoom(ctx, t, i0, i1, up, box, label, days):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 60, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.95, float(RAWC[i0:i1 + 1].max()) * 1.04
    up = max(i0 + 2, min(up, i1))
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, 1, glow=True)
    n = 0
    for i in days:
        if i0 <= i <= up:
            sx = sx_of(i, i0, i1, box); sy = by + bh - (RAWC[i] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
            ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"])); ctx.set_line_width(3); ctx.stroke()
            n += 1
    text(ctx, f"{label}: {n} BEST DAYS", bx + 10, by + bh + 32, 26, GOLD, 1, MONO, True, "left")


def s_inside(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x08, 0x10), (0x06, 0x01, 0x03))
    a0, a1 = di("2008-09-01"), di("2009-04-30"); b0, b1 = di("2020-02-03"), di("2020-05-29")
    upa = race_idx(t, [(s0 + 0.05, a0 + 3), (T["two102"], a1)])
    upb = race_idx(t, [(T["two102"] - 0.1, b0 + 3), (T["dodging"] + 0.3, b1)])
    mini_zoom(ctx, t, a0, a1, upa, (130, 470, 820, 260), "2008-09 CRASH", [i for i in BEST10 if a0 <= i <= a1])
    if t > T["two102"] - 0.15:
        mini_zoom(ctx, t, b0, b1, upb, (130, 820, 820, 220), "2020 CRASH", [i for i in BEST10 if b0 <= i <= b1])
    bunting(ctx, "SAME CRASHES", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "sad" if (e != "talk" and t > T["dodging"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2005 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE VOLUME TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"ZERO FEES: {money(_R['fee_0.0'])} · 10-DAY AVG: {money(_R['L_10'])} · 30-DAY: {money(_R['L_30'])} · 50-DAY: {money(_R['L_50'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["VOLUME TALKED."], W / 2, 470, T["Volume"] - 0.1, t, C["red"], 760, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["THE MARKET DIDN'T LISTEN."], W / 2, 700, T["bigv"] - 0.1, t, STAMP_GR, 940, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #70", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "obvline": s_obvline, "rule": s_rule, "crashes": s_crashes, "bill": s_bill,
            "remember": s_remember, "inside": s_inside, "score": s_score, "verdict": s_verdict, "loop": s_loop}
