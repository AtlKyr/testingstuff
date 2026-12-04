# ================================================================ #73 overrides (Sahm rule recession alarm)
LCOL = (0xFF, 0x7A, 0x2E)
HCOL = (0x4F, 0xC3, 0xF7)
STAMP_GR = (0x0B, 0x8A, 0x4C)
CASHC = (0xFF, 0x9F, 0x43)
RLAB = "ALARM SELLER"


def prop_bell(ctx, x, y, px, t):
    bell(ctx, x + 200, y - 210 + math.sin(t * 5) * 6, 0.55, t)


def sahm_chart(ctx, t, i0, i1, up, box, a=1.0, cap=2.5, years=(), dots=(), label_line=True):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    lo, hi = -0.5, cap
    up = max(i0 + 2, min(up, i1))
    vals = np.clip(SAHM, lo, hi)
    yl = by + bh - (0.5 - lo) / (hi - lo) * bh
    rect(ctx, bx, by, bw, yl - by, REDC, 0.10 * a)
    for jj in range(int(bw / 40)):
        rect(ctx, bx + jj * 40, yl - 2, 22, 4, REDC, 0.85 * a)
    if label_line:
        text(ctx, "ALARM LINE 0.50", bx + bw - 10, yl - 12, 24, REDC, a, MONO, True, "right")
    xs, ys = series_xy(vals, i0, i1, up, box, lo, hi, 1)
    poly(ctx, xs, ys, C["white"], 6, a, glow=True)
    # red where the alarm is ringing
    j = i0
    while j < up:
        if SAHM[j] >= 0.5:
            k = j
            while k < up and SAHM[k] >= 0.5:
                k += 1
            xs2, ys2 = series_xy(vals, i0, i1, k, box, lo, hi, 1)
            n0 = j - i0
            poly(ctx, xs2[n0:], ys2[n0:], REDC, 8, a)
            j = k
        j += 1
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), i0, i1, box), by + bh + 42, 24, C["white"], 0.75 * a, MONO, True, "center")
    for i, tt in dots:
        if up >= i and t > tt - 0.12:
            sx = sx_of(i, i0, i1, box); sy = by + bh - (min(SAHM[i], hi) - lo) / (hi - lo) * bh
            pk = back(prog(t, tt - 0.12, 0.3))
            ctx.new_path(); ctx.arc(sx, sy, 16 * max(pk, 0.01), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD, a)); ctx.fill()
            ctx.new_path(); ctx.arc(sx, sy, 16 * max(pk, 0.01), 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(4); ctx.stroke()
    if cap < float(np.nanmax(SAHM[i0:up + 1])):
        text(ctx, f"(CAPPED AT {cap:.1f})", bx + 10, by + 30, 20, C["grey"], 0.8 * a, MONO, True, "left")


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2E, 0x08, 0x10), (0x07, 0x01, 0x03))
    god_rays(ctx, W / 2, 470, t, 0.08, REDC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 250); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "JOBS DAY:", 0, 0, 130, C["white"], 1, HEAD, True, "center", outline=16, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 470); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "JOBLESS +0.5", 0, 0, fit(ctx, "JOBLESS +0.5", 190, 1000), GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 680); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "SELL?", 0, 0, 180, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 830, "JOBS REPORT · DEC 4, 2026 · LAST READ: 4.1%", C["cream"], back(prog(tl, 0.8, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_bell)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_bell)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #73", C["cream"], a, 26, -0.03)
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


def evidence(ctx, cx, cy, t, a=1.0, label="THE 2020 ALARM", hidden="RANG: ??? 2020"):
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
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["sahm"] - 0.2, di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x26, 0x0A, 0x14), (0x07, 0x02, 0x04))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell9"] - 0.1, T["Or"] - 0.2, "SELL", "SIT TIGHT", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, x0=0, years=(2005, 2006, 2007, 2008), bands=True)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_sahm(ctx, t, s0, s1):
    grid_bg(ctx, (0x22, 0x0C, 0x14), (0x06, 0x02, 0x04))
    i0, i1 = 0, N - 1
    up = race_idx(t, [(s0 + 0.05, di("2006-01-03")), (T["report"] + 0.3, i1)])
    sahm_chart(ctx, t, i0, i1, up, (130, 560, 820, 380), years=(2005, 2010, 2015, 2020, 2024))
    tag(ctx, 540, 450, "THE SAHM RULE · A RECESSION ALARM", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    if t > T["report"] - 0.12:
        tag(ctx, 540, 1100, "BUILT FROM THE JOBS REPORT", GOLD, back(prog(t, T["report"] - 0.12, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "THE ALARM", t, s0, [REDC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x14, 0x2A), (0x03, 0x04, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    for k, (lab, col, fg, tt, y) in enumerate((("RINGS (0.50+) = SELL", REDC, C["white"], T["rings"], 560),
                                                ("QUIET (UNDER 0.50) = BUY BACK", GRNC, C["ink"], T["quiet"], 760))):
        if t < tt - 0.15:
            continue
        pk = back(prog(t, tt - 0.15, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.025 if k == 0 else 0.025); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -75, 880, 150, col, 1, 24, border=C["ink"])
        text(ctx, lab, 0, 28, fit(ctx, lab, 76, 820), fg, 1, HEAD, True, "center")
        ctx.restore()
    ring = t < T["quiet"] - 0.1
    bell(ctx, 540, 1000, 0.85 * back(prog(t, s0 + 0.05, 0.35)) + 1e-3, t if ring else 0.0, 1.0 if ring else 0.55)
    bunting(ctx, "THE RULE", t, s0, [REDC, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    x0, xe = di("2007-01-03"), di("2010-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["May54"], Z_S08 + 3), (T["twice"], Z_LOW09), (T["Then67"], Z_LOW09 + 40)])
    race2(ctx, t, up, xe, x0=x0, years=(2007, 2008, 2009, 2010), box=(110, 560, 860, 360), bands=True)
    tag(ctx, 540, 450, "2008 · THE CRASH", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["May54"] - 0.12:
        tag(ctx, 320, 1095, "ALARM: MAY 2008", REDC, back(prog(t, T["May54"] - 0.12, 0.3)), 44, -0.03, C["white"])
    if t > T["twice"] - 0.12:
        r = _R["maxlead"]["ratio"]
        tag(ctx, 560, 1005, f"MARCH 2009: {r:.1f}X THE MONEY", GOLD, back(prog(t, T["twice"] - 0.12, 0.3)), 40, 0.03, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["twice"]) else e)


def s_quiet(ctx, t, s0, s1):
    bg_fill(ctx, (0x0A, 0x10, 0x26), (0x02, 0x03, 0x08))
    stars(ctx, t, 60, 160, 1200, 11, 0.8)
    i0, i1 = di("2008-01-02"), di("2020-02-28")
    up = race_idx(t, [(s0 + 0.05, di("2010-06-30")), (T["ring73"], i1)])
    sahm_chart(ctx, t, i0, i1, up, (130, 560, 820, 360), years=(2008, 2011, 2014, 2017, 2020), label_line=False)
    yrs = int(clamp((t - s0) / max(0.5, T["ring73"] - s0)) * 12 + 1e-6)
    tag(ctx, 540, 450, f"YEARS WITHOUT A RING: {yrs}", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "SILENCE", t, s0, [C["grey"], C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if e != "talk" else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x06), (0x08, 0x03, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["It79"] - 0.12:
        big_title(ctx, "THAT", W / 2, 560, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "2020 ALARM...", W / 2, 740, 160, REDC, back(prog(t, T["tw76"] - 0.1, 0.35)), 980, 0.02, 14)
        bell(ctx, 540, 1000, 0.7 * back(prog(t, T["alarm78"] - 0.1, 0.3)) + 1e-3, t)
    else:
        i0, i1 = di("2020-01-02"), di("2020-07-31")
        up = race_idx(t, [(T["It79"], di("2020-03-31")), (T["seven"], Z_S20 + 2), (T["bottom87"] + 0.3, i1)])
        raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380),
                 marks=((Z_BOT20, RAWC[Z_BOT20], f"BOTTOM · MAR 23 · ${RAWC[Z_BOT20]:.0f}", GRNC, T["It79"] + 0.3, 150, 60, C["ink"]),
                        (Z_S20, RAWO[Z_S20], f"ALARM · SOLD MAY 11 · ${RAWO[Z_S20]:.0f}", REDC, T["May82"], -120, -70, C["white"])),
                 labels=(("FEB", "2020-02-14"), ("APR", "2020-04-15"), ("JUN", "2020-06-15")))
        tag(ctx, 540, 450, "2020 · SPY PRICE", C["cream"], back(prog(t, T["It79"] - 0.1, 0.3)), 40, -0.03)
        if t > T["seven"] - 0.12:
            tag(ctx, 540, 1100, "7 WEEKS AFTER THE BOTTOM", GOLD, back(prog(t, T["seven"] - 0.12, 0.3)), 46, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_buyback(ctx, t, s0, s1):
    bg_fill(ctx, (0x16, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    i0, i1 = di("2020-03-02"), di("2021-06-30")
    up = race_idx(t, [(s0 + 0.05, Z_S20 + 5), (T["bought"], Z_B21), (T["higher99"], i1)])
    rt = RT73[1]
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(Z_S20, Z_B21),
             marks=((Z_S20, RAWO[Z_S20], f"SOLD · ${RAWO[Z_S20]:.0f}", REDC, s0 + 0.1, 30, 80, C["white"]),
                    (Z_B21, RAWO[Z_B21], f"BACK MAY 2021 · ${RAWO[Z_B21]:.0f}", GRNC, T["bought"], -200, -60, C["ink"])),
             labels=(("2020", "2020-03-16"), ("2021", "2021-01-15")))
    tag(ctx, 540, 450, "2020-2021 · IN CASH FOR A YEAR", CASHC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["f45"] - 0.12 and t < T["His"] - 0.05:
        s_ = f"PAID +{rt['adj'] * 100:.0f}% MORE (RAW PRICE +{rt['raw'] * 100:.0f}%)"
        tag(ctx, 540, 1095, s_, REDC, back(prog(t, T["f45"] - 0.12, 0.3)), 38, 0.02, C["white"])
    if t > T["His"] - 0.05:
        stamp_box(ctx, ["HIS LEAD: GONE."], W / 2, 1060, T["lead"] - 0.05, t, C["red"], 760, 70, -0.04)
    bunting(ctx, "THE BUY BACK", t, s0, [LCOL, C["ink"], REDC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "none", lambda e: "sad" if (e != "talk" and t > T["f45"]) else e)


def s_y2024(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x1E, 0x24), (0x01, 0x05, 0x07))
    i0, i1 = di("2024-04-01"), di("2024-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2024-07-31")), (T["rang106"], Z_S24 + 2), (T["climbing"], i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(Z_S24, Z_B24),
             marks=((Z_S24, RAWO[Z_S24], f"ALARM · SOLD AUG 12 · ${RAWO[Z_S24]:.0f}", REDC, T["rang106"], 0, 90, C["white"]),
                    (Z_B24, RAWO[Z_B24], f"BACK NOV 11 · ${RAWO[Z_B24]:.0f}", GRNC, T["climbing"], -150, -60, C["ink"])),
             labels=(("MAY", "2024-05-15"), ("AUG", "2024-08-15"), ("NOV", "2024-11-15")))
    tag(ctx, 540, 450, "2024 · IT RINGS AGAIN", REDC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    if t > T["False_"] - 0.1:
        stamp_box(ctx, ["FALSE ALARM."], W / 2, 1075, T["False_"] - 0.1, t, C["red"], 600, 72, 0.04)
    bunting(ctx, "2024", t, s0, [REDC, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "shock" if (e != "talk" and t > T["False_"]) else e, prop=prop_bell if t < T["False_"] else None)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        sc_ = _R["scan"]
        s_ = f"ALARM AT 0.4: {money(sc_['0.4'])} · AT 0.6: {money(sc_['0.6'])} · NO DELAY: {money(_R['lag0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY 2005 - 2024 · FEES INCLUDED", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "THE ALARM SELLER", money(CL_V), LCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["GREAT AT RECESSIONS."], W / 2, 470, T["Great"] - 0.1, t, STAMP_GR, 900, 74, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["BAD AT STOCKS."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 760, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #74", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "sahm": s_sahm, "rule": s_rule, "y2008": s_y2008, "quiet": s_quiet,
            "remember": s_remember, "buyback": s_buyback, "y2024": s_y2024, "score": s_score, "verdict": s_verdict, "loop": s_loop}
