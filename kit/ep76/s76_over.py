# ================================================================ #76 overrides (jobs-report twins: bad-news months vs boom months)
ACOL = (0xFF, 0x7A, 0x2E)   # Twin A (bad news)
BCOL = (0x4F, 0xC3, 0xF7)   # Twin B (boom)
HCOL = (0x22, 0xE5, 0x8B)   # holding
STAMP_GR = (0x0B, 0x8A, 0x4C)
PAPER = (0xF4, 0xEE, 0xDF)
RBOX76 = (110, 600, 860, 340)


def report_sheet(ctx, cx, cy, s, big, col, a=1.0, rot=-0.06, title="JOBS REPORT"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -150, -190, 300, 380, PAPER, a, 12, border=C["ink"])
    rect(ctx, -150, -190, 300, 62, C["ink"], a)
    text(ctx, title, 0, -147, fit(ctx, title, 34, 270, MONO), C["white"], a, MONO, True, "center")
    for j in range(4):
        rect(ctx, -115, -100 + j * 26, 230 if j % 2 else 190, 9, (0x9A, 0x90, 0x80), a)
    text(ctx, big, 0, 40, fit(ctx, big, 86, 270), col, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    if col == C["red"] or col == REDC:
        arrow_down(ctx, 0, 125, 0.42, col, a)
    else:
        arrow_up(ctx, 0, 125, 0.42, col, a)
    ctx.restore()


def prop_report(ctx, x, y, px, t):
    report_sheet(ctx, x + 205, y - 235 + math.sin(t * 5) * 6, 0.5, "-6,000", C["red"], 1, -0.12 + 0.05 * math.sin(t * 3))


def race76(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None, ticks=True):
    box = box or RBOX76
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(BADV[x0:hi].max()), float(BOOMV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(BADV[x0:hi].min()), float(BOOMV[x0:hi].min())))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.35)
    text(ctx, "$10K START", bx + bw - 8, yb - 10, 20, C["white"], 0.7, MONO, True, "right")
    if ticks:
        for i in NEG_I:
            if x0 <= i <= up:
                rect(ctx, sx_of(i, x0, xe, box) - 2, by + bh - 16, 4, 16, ACOL, 0.9 * a)
        for i in BOOM_I:
            if x0 <= i <= up:
                rect(ctx, sx_of(i, x0, xe, box) - 2, by + bh - 34, 4, 16, BCOL, 0.9 * a)
    xs, ys = series_xy(BOOMV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, BCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "party", t, "neutral", False, True)
    xs, ys = series_xy(BADV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, ACOL, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, ACOL); text(ctx, "TWIN A · BAD NEWS", lx + 35, ly + 10, 22, ACOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, BCOL); text(ctx, "TWIN B · BOOM", lx + 35, ly + 40, 22, BCOL, a, MONO, True, "left")
    return vmin, vmax


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x0C, 0x10), (0x07, 0x02, 0x04))
    god_rays(ctx, W / 2, 470, t, 0.08, C["red"], 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 390); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "-6,000", 0, 0, 280, C["red"], 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 640); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "JOBS", 0, 0, 200, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 800, "2005-2024: 36 JOB-LOSS REPORTS", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if e != "talk" else e, prop=prop_report)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "doctor", lambda e: "shock", prop=prop_report)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev3"]
    tag(ctx, 160, 66, "CASE #76", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev3"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence76(ctx, cx, cy, t, a=1.0, label="THE WORST JOBS REPORT EVER", hidden="-??,???,??? JOBS"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -360, -70, 720, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -330, -22, fit(ctx, "EVIDENCE: " + label, 30, 660, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -330, 0, 660, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -330 + ((t * 0.9) % 1) * 660
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE76a = di("2010-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x10, 0x16), (0x06, 0x02, 0x04))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["worst14"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Bad6"] - 0.1, T["Or"] - 0.2, "BAD NEWS", "BOOM", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["worst14"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence76(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], 20), (s1 - 0.2, di("2006-06-30"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race76(ctx, t, up, 0, XE76a, a=rc, years=(2005, 2007, 2009), curtain=J_A08 - 40)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], ACOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["worst14"] else None)


def twin_card(ctx, cx, cy, s, lab, line1, line2, col, a=1.0, rot=-0.03):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    card(ctx, -430, -120, 860, 240, col, a, 24, border=C["ink"])
    text(ctx, lab, -400, -40, 62, C["ink"], a, HEAD, True, "left")
    text(ctx, line1, -400, 30, fit(ctx, line1, 46, 800), C["ink"], a, HEAD, True, "left")
    text(ctx, line2, -400, 90, fit(ctx, line2, 34, 800, MONO), C["ink"], a, MONO, True, "left")
    ctx.restore()


def month_strip(ctx, t, t0, y, col, lit, a=1.0):
    mon = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    for k, m in enumerate(mon):
        pk = back(prog(t, t0 + k * 0.05, 0.25))
        if pk <= 0:
            continue
        on = k in lit
        cx = 130 + k * 75
        ctx.save(); ctx.translate(cx, y); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -32, -42, 64, 84, col if on else (0x30, 0x34, 0x44), 1, 10, shadow=False, border=C["ink"])
        text(ctx, m, 0, 14, 40, C["ink"] if on else C["grey"], 1, HEAD, True, "center")
        ctx.restore()


def s_twinA(ctx, t, s0, s1):
    bg_fill(ctx, (0x26, 0x12, 0x08), (0x07, 0x03, 0x02))
    tag(ctx, 540, 450, "$10,000 EACH · SPY 2005-2024", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    twin_card(ctx, 540, 620, back(prog(t, T["A22"] - 0.15, 0.35)), "TWIN A", "OWNS THE S&P ONLY AFTER A JOB-LOSS REPORT",
              "BUYS THE OPEN ON REPORT DAY · OUT AT THE NEXT", ACOL)
    pk = back(prog(t, T["jobloss"] - 0.2, 0.35))
    if pk > 0:
        report_sheet(ctx, 820, 930, 0.75 * pk + 1e-3, "-JOBS", C["red"], 1, 0.06)
        month_strip(ctx, t, T["jobloss"] - 0.1, 1110, ACOL, (2, 3, 7))
    bunting(ctx, "TWIN A", t, s0, [ACOL, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_twinB(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x1C, 0x2A), (0x02, 0x05, 0x08))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    twin_card(ctx, 540, 560, 0.62, "TWIN A", "AFTER JOB LOSSES", f"{len(NEG_I)} REPORTS = {len(NEG_I)} MONTHS IN", ACOL, 1, -0.02)
    twin_card(ctx, 540, 790, back(prog(t, T["B37"] - 0.15, 0.35)), "TWIN B", "OWNS THE S&P ONLY AFTER A BLOWOUT REPORT",
              "+300,000 JOBS OR MORE · SAME TIMING", BCOL, 1, 0.02)
    pk = back(prog(t, T["three42"] - 0.2, 0.35))
    if pk > 0:
        report_sheet(ctx, 250, 1040, 0.62 * pk + 1e-3, "+300K", GRNC, 1, -0.06)
        tag(ctx, 640, 1060, f"{len(BOOM_I)} REPORTS = {len(BOOM_I)} MONTHS IN", BCOL, pk, 34, 0.02, C["ink"])
    bunting(ctx, "TWIN B", t, s0, [BCOL, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, J_A08), (T["half64"], J_LOW), (s1, J_B10 - 3)])
    vmin, vmax = race76(ctx, t, up, 0, XE76a, years=(2005, 2007, 2009), curtain=J_B10 + 5)
    tag(ctx, 540, 470, "2008: JOB LOSSES, REPORT AFTER REPORT", C["red"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["white"])
    if t > T["cut"] - 0.1:
        bx, by, bw, bh = RBOX76
        xl = sx_of(J_LOW, 0, XE76a, RBOX76); yl = by + bh - (BADV[J_LOW] - vmin) / (vmax - vmin) * bh
        stamp_box(ctx, ["CUT IN HALF"], xl + 60, yl - 120, T["cut"] - 0.1, t, C["red"], 440, 56, -0.06)
    if t > T["hasnt"] - 0.15:
        tag(ctx, 540, 1080, "TWIN B: NOT STARTED (CASH)", BCOL, back(prog(t, T["hasnt"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], ACOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["half64"]) else e)


XE76b = di("2019-12-31")


def s_boom(ctx, t, s0, s1):
    grid_bg(ctx, (0x08, 0x22, 0x1A), (0x02, 0x06, 0x05))
    up = race_idx(t, [(s0 + 0.05, J_B10 + 20), (T["still75"], J_Y18), (s1, J_Y18 + 40)])
    race76(ctx, t, up, 0, XE76b, years=(2005, 2009, 2013, 2017), curtain=J_Y18 + 60)
    tag(ctx, 540, 470, "THE HIRING BOOM · BLOWOUT REPORTS", BCOL, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    if t > T["ten77"] - 0.12:
        pk = back(prog(t, T["ten77"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, BCOL, 1, 22, border=C["ink"])
        s_ = f"JUNE 2018: TWIN B {money(BOOMV[J_Y18])}"
        text(ctx, s_, 0, 22, fit(ctx, s_, 58, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE BOOM", t, s0, [BCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "shock" if (e != "talk" and t > T["still75"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x22, 0x10), (0x08, 0x06, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["May86"] - 0.12:
        big_title(ctx, "THAT WORST", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "REPORT...", W / 2, 790, 180, C["red"], back(prog(t, T["worst83"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["May86"] - 0.1, 0.35))
        h1 = "-20,500,000 JOBS" if t > T["minus89"] - 0.1 else "MAY 8, 2020"
        newspaper(ctx, 540, 720, 1.05 * q + 1e-3, h1, "WORST JOBS REPORT EVER", 1, -0.04)
        if t > T["minus89"] - 0.1:
            tag(ctx, 540, 450, "FRIDAY, MAY 8, 2020 · 8:30 AM", GOLD, back(prog(t, T["minus89"] - 0.1, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    i0, i1 = di("2020-02-03"), di("2020-07-31")
    box = (130, 560, 820, 360)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.93, float(RAWC[i0:i1 + 1].max()) * 1.05
    up = race_idx(t, [(s0 + 0.05, J_M20 + 1), (T["Four102"], J_E20), (s1, J_E20 + 10)])
    xa = sx_of(J_A20, i0, i1, box); xb = sx_of(min(up, J_E20), i0, i1, box)
    rect(ctx, xa, by, xb - xa, bh, ACOL, 0.20)
    text(ctx, "TWIN A OWNS", (xa + xb) / 2, by + bh - 20, 26, ACOL, 0.95, MONO, True, "center")
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for lab, d in (("FEB", "2020-02-14"), ("MAR", "2020-03-16"), ("APR", "2020-04-15"), ("MAY", "2020-05-15"), ("JUN", "2020-06-15"), ("JUL", "2020-07-15")):
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    for mi, lab, col, tt, dx, dy, ink in ((J_M20, "MAY 8 · REPORT DAY", C["red"], T["owns"], -40, 90, C["white"]),
                                         (J_E20, "JUNE 5", GRNC, T["Four102"], -40, 70, C["ink"])):
        if up >= mi and t > tt - 0.15:
            sx = sx_of(mi, i0, i1, box); sy = by + bh - (RAWO[mi] - lo) / (hi - lo) * bh
            ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            tag(ctx, sx + dx, sy + dy, lab, col, back(prog(t, tt - 0.15, 0.3)), 26, 0.0, ink)
    tag(ctx, 540, 470, "MAY 2020 · THE DAY OF THE REPORT", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["nine106"] - 0.12:
        pk = back(prog(t, T["nine106"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"+{L20['adj']:.0f}% IN 4 WEEKS"
        text(ctx, s_, 0, 26, fit(ctx, s_, 70, 720), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "MAY 2020", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "shock" if (e != "talk" and t > T["nine106"]) else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev3"] + 0.4:
        a = back(prog(t, T["rev3"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=BCOL)
        f2, f25 = FOOT76["200"], FOOT76["250"]
        s_ = f"BOOM >=250K ({f25[0]} MO): {money(f25[1])} · >=200K ({f2[0]} MO): {money(f2[1])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 EACH · SPY 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 425, 900, 180, f"TWIN B · BOOM ({len(BOOM_I)} MONTHS)", money(B_V), BCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 610, 900, 180, f"TWIN A · BAD NEWS ({len(NEG_I)} MONTHS)", money(A_V), ACOL, T["rev2"], t)
    redacted_counter(ctx, 90, 795, 900, 180, "JUST HOLDING SPY", money(BH_V), HCOL, T["rev3"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1125)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["BAD NEWS PAID BETTER."], W / 2, 470, T["bad129"] - 0.1, t, STAMP_GR, 900, 70, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["HOLDING PAID BEST."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 820, 76, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #77", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "twinA": s_twinA, "twinB": s_twinB, "crash": s_crash, "boom": s_boom,
            "remember": s_remember, "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
