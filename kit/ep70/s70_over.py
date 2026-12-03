# ================================================================ #70 overrides (Bitcoin -10% day -> sell the S&P for a month)
LCOL = (0xFF, 0x7A, 0x2E)      # strategy line orange (LESSONS 37)
HCOL = (0x4F, 0xC3, 0xF7)
BTCC = (0xF7, 0x93, 0x1A)      # theme colour (generic coin, no logo)
STAMP_GR = (0x0B, 0x8A, 0x4C)
RLAB = "BITCOIN SELLER"
CASHC = (0xFF, 0x9F, 0x43)


def btc_coin(ctx, cx, cy, r, t, a=1.0, spin=True):
    sq = abs(math.cos(t * 2.2)) * 0.25 + 0.75 if spin else 1.0
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sq, 1)
    ctx.new_path(); ctx.arc(0, 0, r + 10, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(C["white"], 0.9 * a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(BTCC, a)); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.78, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0xC8, 0x6A, 0x05), a)); ctx.set_line_width(max(r * 0.08, 2)); ctx.stroke()
    text(ctx, "BTC", 0, r * 0.22, r * 0.62, C["white"], a, HEAD, True, "center", outline=max(int(r * 0.06), 2), ocol=C["ink"])
    ctx.restore()


def prop_btc(ctx, x, y, px, t):
    btc_coin(ctx, x + 200, y - 210 + math.sin(t * 5) * 8, 62, t)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x12, 0x04), (0x06, 0x02, 0x01))
    god_rays(ctx, W / 2, 470, t, 0.08, BTCC, 14, 1400)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "BITCOIN -10%", 0, 0, fit(ctx, "BITCOIN -10%", 170, 960), C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "40 TIMES", 0, 0, 240, GOLD, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 720, "IN 10 YEARS OF DATA · 2015-2024", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)
    if show_tag and tl >= T["Today"] - 0.1:
        pk = back(prog(tl, T["Today"] - 0.1, 0.3))
        ctx.save(); ctx.translate(540, 845); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -50, 860, 100, REDC, 1, 20, border=C["ink"])
        s2 = "TODAY: BITCOIN -10%, UNDER $54,000"
        text(ctx, s2, 0, 18, fit(ctx, s2, 50, 800), C["white"], 1, HEAD, True, "center")
        ctx.restore()


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "race", lambda e: "shock" if e != "talk" else e, prop=prop_btc)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "race", lambda e: "shock", prop=prop_btc)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #70", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE FRIDAY IN AUGUST", hidden="FRI · AUG ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


XE1 = di("2018-12-31")
CUR1 = di("2017-12-29")
RACE1 = lambda t: race_idx(t, [(T["B"], 20), (SC["rule"], di("2015-12-31")), (SC["sells"] - 0.2, CUR1)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["Or"] - 0.2, "SELL STOCKS", "IGNORE IT", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race2(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc, years=(2015, 2016, 2017, 2018), bands=True)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], BTCC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x22, 0x14, 0x06), (0x07, 0x04, 0x01))
    rows = (("BITCOIN -10% IN A DAY: SELL THE S&P", REDC, T["drops"] - 0.1, C["white"]),
            ("SIT OUT 1 MONTH, THEN BUY BACK", CASHC, T["sit"] - 0.1, C["ink"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -460, -38, 920, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 870), fg, 1, HEAD, True, "center")
        ctx.restore()
    race2(ctx, t, RACE1(t), XE1, curtain=CUR1, years=(2015, 2016, 2017, 2018), box=(110, 560, 860, 340), bands=True)
    if t < T["drops"] - 0.1:
        btc_coin(ctx, 540, 360, 70 * back(prog(t, s0, 0.3)) + 1e-3, t)
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def sale_tile(ctx, cx, cy, p, k, a=1.0):
    ctx.save(); ctx.translate(cx, cy)
    col = (0x1A, 0x1E, 0x2C) if k <= 0 else (REDC if p["adj"] > 0 else STAMP_GR)
    card(ctx, -92, -40, 184, 80, col, a, 12, border=C["ink"])
    d = pd.Timestamp(p["s"])
    text(ctx, d.strftime("%b %Y").upper(), 0, -2, 26, C["white"], a, MONO, True, "center")
    if k > 0:
        s_ = "HIGHER" if p["adj"] > 0 else "CHEAPER"
        text(ctx, s_, 0, 28, 22, C["white"], a * k, TAGF, False, "center")
    ctx.restore()


def s_sells(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    tag(ctx, 540, 450, f"{len(PAIRS)} SALES · EACH BOUGHT BACK A MONTH LATER", CASHC, back(prog(t, s0 + 0.05, 0.3)), 34, -0.03, C["ink"])
    for k, p in enumerate(PAIRS):
        pk = back(prog(t, s0 + 0.1 + k * 0.05, 0.3))
        if pk <= 0:
            continue
        cx = 175 + (k % 5) * 182; cy = 560 + (k // 5) * 96
        kk = ease(prog(t, T["three"] - 0.2 + k * 0.05, 0.3)) if t > T["three"] - 0.2 else 0
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        sale_tile(ctx, cx, cy, p, kk)
        ctx.restore()
    if t > T["higher"] - 0.12:
        tag(ctx, 540, 1105, f"{sum(HIGHER)} OF {len(PAIRS)} BOUGHT BACK HIGHER", REDC, back(prog(t, T["higher"] - 0.12, 0.3)), 46, 0.02, C["white"])
    bunting(ctx, "THE SALES", t, s0, [CASHC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if (e != "talk" and t > T["stings"]) else e)


def s_covid(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2020-02-03"), di("2020-05-29")
    up = race_idx(t, [(s0 + 0.05, di("2020-03-05")), (T["ran"], I_S20 + 2), (T["bottom"] + 0.3, I_BOT20 + 3), (T["seven"] + 0.3, I_B20 + 25)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380), band=(I_S20, I_B20),
             marks=((I_S20, RAWO[I_S20], "SOLD MAR 13", REDC, T["ran"], -40, -70, C["white"]),
                    (I_BOT20, RAWC[I_BOT20], "THE BOTTOM", GOLD, T["bottom"], 40, 70, C["ink"]),
                    (I_B20, RAWO[I_B20], "BACK APR 14", GRNC, T["came68"], 40, -70, C["ink"])),
             labels=(("FEB", "2020-02-14"), ("MAR", "2020-03-16"), ("APR", "2020-04-15"), ("MAY", "2020-05-15")))
    pk = back(prog(t, T["btcs"] - 0.1, 0.3)) if t > T["btcs"] - 0.1 else 0
    if pk > 0:
        ctx.save(); ctx.translate(540, 455); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -50, 800, 100, BTCC, 1, 20, border=C["ink"])
        s_ = f"MAR 12, 2020 · BITCOIN {BTC_W20 * 100:.0f}% IN A DAY"
        text(ctx, s_, 0, 18, fit(ctx, s_, 46, 740), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    if t > T["seven"] - 0.12:
        tag(ctx, 540, 1100, f"BOUGHT BACK {P20['adj'] * 100:.0f}% HIGHER", REDC, back(prog(t, T["seven"] - 0.12, 0.3)), 48, 0.02, C["white"])
    bunting(ctx, "MARCH 2020", t, s0, [C["red"], C["ink"], BTCC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "shock" if (e != "talk" and t > T["worst"]) else e)


def btc_meter(ctx, t, cx, cy, k, a=1.0):
    """horizontal bar: Bitcoin's drop vs the -10% line (scale 0..-12%)"""
    bw = 820; x0 = cx - bw / 2
    card(ctx, x0 - 30, cy - 90, bw + 60, 200, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    v = _R["aug19_drop"] * k
    xl = x0 + bw * 10 / 12
    rect(ctx, x0, cy - 20, bw, 40, (0x30, 0x34, 0x44), a)
    rect(ctx, x0, cy - 20, bw * (-v) / 0.12, 40, BTCC, a)
    for jj in range(9):
        rect(ctx, xl - 3, cy - 70 + jj * 16, 6, 9, C["white"], 0.9 * a)
    text(ctx, "THE LINE: -10.00%", xl, cy - 46, 26, C["white"], a, MONO, True, "center", outline=5, ocol=C["ink"])
    text(ctx, f"{v * 100:.2f}%", x0 + 10, cy + 72, 40, BTCC, a, MONO, True, "left", outline=6, ocol=C["ink"])


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Tw79"] - 0.12:
        big_title(ctx, "THAT FRIDAY", W / 2, 540, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "IN AUGUST...", W / 2, 720, 160, GOLD, back(prog(t, T["Fri76"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        pk = back(prog(t, T["Tw79"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 520); ctx.rotate(-0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -70, 800, 140, (0xF4, 0xEC, 0xD8), 1, 18, border=C["ink"])
        text(ctx, "FRIDAY · AUG 19, 2022", 0, 20, fit(ctx, "FRIDAY · AUG 19, 2022", 70, 740), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
        k = ease(prog(t, T["btc81"] - 0.1, 1.4)) if t > T["btc81"] - 0.1 else 0
        btc_meter(ctx, t, 540, 800, k, back(prog(t, T["btc81"] - 0.2, 0.3)) if t > T["btc81"] - 0.2 else 0)
        if t > T["barely"] - 0.12:
            tag(ctx, 540, 1010, "OVER THE LINE BY 0.04 POINTS", GOLD, back(prog(t, T["barely"] - 0.12, 0.3)), 44, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], BTCC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x06, 0x22, 0x18), (0x01, 0x06, 0x04))
    i0, i1 = di("2022-06-01"), di("2022-12-30")
    up = race_idx(t, [(s0 + 0.05, I_S22 - 5), (T["sold"], I_S22 + 2), (T["October"] + 0.2, I_B22 + 2), (T["cheaper"] + 0.3, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380), band=(I_S22, I_B22),
             marks=((I_S22, RAWO[I_S22], "SOLD MON AUG 22", REDC, T["Monday"], -20, -70, C["white"]),
                    (I_B22, RAWO[I_B22], "BACK OCT 13", GRNC, T["October"], 40, 70, C["ink"])),
             labels=(("JUN", "2022-06-15"), ("AUG", "2022-08-15"), ("OCT", "2022-10-14"), ("DEC", "2022-12-15")))
    tag(ctx, 540, 455, "SPY · SUMMER-FALL 2022", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    if t > T["sixteen"] - 0.12:
        pk = back(prog(t, T["sixteen"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -380, -62, 760, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"BOUGHT BACK {-P22['adj'] * 100:.0f}% CHEAPER"
        text(ctx, s_, 0, 26, fit(ctx, s_, 64, 700), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE PAYOFF", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: "smug" if (e != "talk" and t > T["sixteen"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = f"SAME RULE AT -7%: {money(_R['scan']['7%/21'])} · AT -15%: {money(_R['scan']['15%/21'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · FEB 2015 - 2024 · SAME DATES", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE BITCOIN SELLER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["THE ALARM WORKED."], W / 2, 470, T["alarm"] - 0.1, t, STAMP_GR, 820, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["NUDGE THE 10%... IT LOSES."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 940, 70, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #71", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "sells": s_sells, "covid": s_covid, "remember": s_remember,
            "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
