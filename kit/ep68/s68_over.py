# ================================================================ #68 overrides (classic book rule: buy a new 1-year high, +20% target, -8% stop)
LCOL = (0xFF, 0x7A, 0x2E)      # THE RULE (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
TGTC = (0xFF, 0xD2, 0x4A)
CASHC = (0xFF, 0x9F, 0x43)
STAMP_GR = (0x0B, 0x8A, 0x4C)


def target_icon(ctx, cx, cy, s, t, a=1.0, hit=True):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for k, col in enumerate((C["white"], REDC, C["white"], REDC, TGTC)):
        r = 120 - k * 24
        ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill_preserve()
        ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(5); ctx.stroke()
    if hit:   # arrow stuck in the bullseye
        ctx.save(); ctx.rotate(-0.7)
        rect(ctx, 0, -6, 190, 12, (0x8B, 0x5A, 0x2B), a)
        ctx.new_path(); ctx.move_to(190, -22); ctx.line_to(240, -22); ctx.line_to(220, 0); ctx.line_to(240, 22); ctx.line_to(190, 22); ctx.close_path()
        ctx.set_source_rgba(*rgba(GRNC, a)); ctx.fill()
        ctx.restore()
    ctx.restore()


def prop_target(ctx, x, y, px, t):
    target_icon(ctx, x + 200, y - 200 + math.sin(t * 5) * 8, 0.75, t)


def race2(ctx, t, up, xe, curtain=None, a=1.0, x0=0, years=(2006, 2007, 2008, 2009), box=None, bands=True):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    if bands:   # orange 'in cash' bands
        i = x0
        while i <= up:
            if not INN[i]:
                j = i
                while j <= up and not INN[j]:
                    j += 1
                xa = sx_of(i, x0, xe, box); xb = sx_of(j, x0, xe, box)
                if xb - xa > 1:
                    rect(ctx, xa, by, xb - xa, bh, CASHC, 0.16 * a)
                i = j
            i += 1
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(13000.0, 1.08 * float(max(np.nanmax(HV[x0:hi]), np.nanmax(SV[x0:hi]))))
    vmin = min(7000.0, 0.88 * float(min(np.nanmin(HV[x0:hi]), np.nanmin(SV[x0:hi]))))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, x0, xe, up, box, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, x0, xe, up, box, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 7, a, glow=True); poly(ctx, xs2, ys2, LCOL, 8, a, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "race", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, "THE RULE", lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLD", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #68", C["cream"], a, 26, -0.03)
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


def evidence(ctx, cx, cy, t, a=1.0, label="AN UNLUCKY FRIDAY", hidden="FRIDAY · ??/??/20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x26, 0x22), (0x01, 0x06, 0x06))
    god_rays(ctx, W / 2, 470, t, 0.08, TGTC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 440); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "9 OF 13", 0, 0, 300, TGTC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 690); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "HIT +20%", 0, 0, 200, GRNC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 860, "SPY · ONE CLASSIC RULE · 2006-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_target)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_target)


XE1 = di("2009-12-31")
CUR1 = di("2007-12-31")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["rule"], di("2006-09-29")), (SC["y2008"], CUR1)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["An"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Legends"] - 0.1, T["Or"] - 0.2, "LEGEND'S RULE", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["unlucky"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["unlucky"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    if t < T["buy"] - 0.1:
        tag(ctx, 540, 420, "FROM A CLASSIC TRADING BOOK", C["cream"], back(prog(t, T["classic"] - 0.1, 0.3)), 40, -0.02, C["ink"])
    rows = (("NEW 1-YEAR HIGH: BUY", GRNC, T["buy"] - 0.1, C["ink"]),
            ("UP 20%: TAKE PROFIT", TGTC, T["Take"] - 0.1, C["ink"]),
            ("DOWN 8%: CUT THE LOSS", REDC, T["Cut"] - 0.1, C["white"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -38, 880, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 840), fg, 1, HEAD, True, "center")
        ctx.restore()
    race2(ctx, t, RACE1(t), XE1, curtain=CUR1, box=(110, 660, 860, 320))
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_target if t < T["Take"] else None)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2007-06-01"), di("2009-12-31")
    up = race_idx(t, [(s0 + 0.05, di("2007-10-01")), (T["crash"], di("2009-03-31")), (T["miles"] + 0.4, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 600, 820, 340), band=(I_S08, I_B09),
             marks=((I_S08, RAWO[I_S08], "STOP: SOLD JAN 2008", REDC, T["fires55"], 60, -60, C["white"]),
                    (I_B09, RAWO[I_B09], "NEW HIGH: BACK OCT 2009", GRNC, T["miles"], -230, -70, C["ink"])),
             labels=(("2007", "2007-08-15"), ("2008", "2008-07-01"), ("2009", "2009-07-01")))
    tag(ctx, 540, 480, "2008", REDC, back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["white"])
    if t > T["miles"] - 0.12:
        pk = back(prog(t, T["miles"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -410, -62, 820, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"AT THE 2009 LOW: {LEAD09:.1f}X THE HOLDER"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 760), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if (e != "talk" and t > T["skips"]) else e)


XE2 = di("2019-12-31")
CUR2 = di("2019-12-31")


def s_neck(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    up = race_idx(t, [(s0 + 0.05, di("2009-12-31")), (T["neck79"] + 0.3, CUR2)])
    race2(ctx, t, up, XE2, years=(2006, 2010, 2014, 2018), box=(110, 640, 860, 330))
    tag(ctx, 540, 480, "THE GAP MELTS", GOLD, back(prog(t, T["melts"] - 0.1, 0.3)), 52, -0.03, C["ink"])
    if t > T["neck"] - 0.1:
        tag(ctx, 540, 1105, "2012-2019: NECK AND NECK", C["cream"], back(prog(t, T["neck"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2010-2019", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "neutral" if e != "talk" else e)


def s_friday(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x06, 0x10), (0x06, 0x01, 0x03))
    stars(ctx, t, 40, 160, 1200, 7, 0.5)
    big_title(ctx, "THAT UNLUCKY", W / 2, 470, 130, C["white"], back(prog(t, s0 + 0.03, 0.35)), 960, -0.02, 14)
    big_title(ctx, "FRIDAY...", W / 2, 640, 170, REDC, back(prog(t, T["Friday84"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["March"] - 0.12:
        pk = back(prog(t, T["March"] - 0.12, 0.35))
        cal_month(ctx, 540, 900, 0.9 * pk + 1e-3, "FRI · MARCH 2020", "13", 1, -0.05 + 0.03 * math.sin(t * 3), col=REDC)
    if t > T["fires91"] - 0.1:
        stamp_box(ctx, ["STOP: SOLD"], 760, 1060, T["fires91"] - 0.1, t, C["red"], 440, 60, -0.12)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_covid(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    i0, i1 = di("2020-01-02"), di("2020-09-30")
    up = race_idx(t, [(s0 + 0.05, I_S20 + 2), (T["bottoms"], I_BOT20 + 3), (T["August"] + 0.4, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 600, 820, 340), band=(I_S20, I_B20),
             marks=((I_S20, RAWO[I_S20], f"SOLD MAR 13 · ${RAWO[I_S20]:.0f}", REDC, s0 + 0.2, 60, -70, C["white"]),
                    (I_BOT20, RAWC[I_BOT20], "BOTTOM MAR 23", GOLD, T["bottoms"], 40, 50, C["ink"]),
                    (I_B20, RAWO[I_B20], f"BACK AUG 11 · ${RAWO[I_B20]:.0f}", GRNC, T["August"], -230, -60, C["ink"])),
             labels=(("JAN 2020", "2020-01-31"), ("APR", "2020-04-15"), ("JUL", "2020-07-15")))
    tag(ctx, 540, 480, "2020", REDC, back(prog(t, s0 + 0.05, 0.3)), 60, -0.03, C["white"])
    if t > T["behind"] - 0.1 and t < T["quarter"] - 0.12:
        tag(ctx, 540, 1100, "BEHIND THE HOLDER FROM APRIL ON", REDC, back(prog(t, T["behind"] - 0.1, 0.3)), 36, 0.02, C["white"])
    if t > T["quarter"] - 0.12:
        pk = back(prog(t, T["quarter"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -410, -62, 820, 124, REDC, 1, 22, border=C["ink"])
        s_ = f"PAID +{RAW20 * 100:.0f}% MORE (SPY PRICE)"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 760), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], GOLD, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "sad" if (e != "talk" and t > T["behind"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · 2006 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE LEGEND'S RULE", money(CL_V), LCOL, T["rev1"], t)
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
        s_ = f"OTHER TARGETS/STOPS: +25/-8 {money(_R['v_0.25_0.08'])} · +20/-5 {money(_R['v_0.2_0.05'])} · +15/-8 {money(_R['v_0.15_0.08'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SAVED BY THE STOP."], W / 2, 470, T["Saved"] - 0.1, t, STAMP_GR, 860, 80, -0.05)
    if t > T["Then132"] - 0.1:
        stamp_box(ctx, ["THEN SUNK BY IT."], W / 2, 700, T["Then132"] - 0.1, t, C["red"], 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #69", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2008": s_y2008, "neck": s_neck, "friday": s_friday, "covid": s_covid,
            "score": s_score, "verdict": s_verdict, "loop": s_loop}
