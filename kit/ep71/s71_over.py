# ================================================================ #71 overrides (fear gauge: buy the panic vs wait for calm)
LCOL = (0xFF, 0x7A, 0x2E)      # A = panic buyer (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # B = calm buyer (blue)
CALMC = (0x5E, 0xE6, 0xD0)
STAMP_GR = (0x0B, 0x8A, 0x4C)
CASHC = (0xFF, 0x9F, 0x43)
RLAB = "A · PANIC BUYER"


def prop_gauge(ctx, x, y, px, t):
    fear_gauge(ctx, x + 205, y - 200 + math.sin(t * 5) * 8, 0.55, t, val=0.27)


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x06, 0x20, 0x2A), (0x01, 0x05, 0x08))
    god_rays(ctx, W / 2, 470, t, 0.07, CALMC, 14, 1400)
    calm_sea(ctx, t, 1180, 0.5)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "FEAR: 18", 0, 0, 250, CALMC, 1, HEAD, True, "center", outline=22, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 590); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "TOO LATE?", 0, 0, 190, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 770, "VIX FEAR GAUGE · DEC 2, 2026 CLOSE: 18.38", C["cream"], back(prog(tl, 0.7, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_gauge)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_gauge)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #71", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$???,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["money"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def evidence(ctx, cx, cy, t, a=1.0, label="ONE ENDLESS WAIT", hidden="?? MONTHS IN CASH"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def race71(ctx, t, up, xe, curtain=None, a=1.0, x0=X0, years=(2009, 2010, 2011), box=None):
    box = box or RBOX
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for k in range(1, 5):
        rect(ctx, bx, by + k * bh / 5, bw, 2, C["white"], 0.08)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-01-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(13000.0, 1.1 * float(max(np.nanmax(HV[x0:hi]), np.nanmax(SV[x0:hi]))))
    vmin = 0.0
    for ri, bi in zip(RA_I, RB_I):
        if x0 <= ri <= up:
            sx = sx_of(ri, x0, xe, box); rect(ctx, sx - 2, by, 4, bh, LCOL, 0.35 * a)
        if x0 <= bi <= up:
            sx = sx_of(bi, x0, xe, box); rect(ctx, sx - 2, by, 4, bh, HCOL, 0.35 * a)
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
    rect(ctx, lx, ly, 26, 10, LCOL); text(ctx, RLAB, lx + 35, ly + 10, 22, LCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "B · CALM BUYER", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")


XE1 = di("2012-06-29")
CUR1 = di("2011-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], X0 + 30), (SC["rule"], di("2009-03-09")), (SC["rounds"] - 0.3, CUR1)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x08, 0x22, 0x2A), (0x02, 0x06, 0x08))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Watch"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Buy"] - 0.1, T["Or"] - 0.2, "BUY THE PANIC", "WAIT FOR CALM", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Watch"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 535); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race71(ctx, t, RACE1(t), XE1, curtain=CUR1, a=rc)
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], CALMC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Watch"] else None)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x0A, 0x1C, 0x26), (0x02, 0x05, 0x08))
    rows = (("A: VIX CLOSES OVER 35, BUY $10K NEXT MORNING", LCOL, T["A23"] - 0.1, C["ink"]),
            ("B: WAIT UNTIL IT CLOSES BACK UNDER 20", HCOL, T["B44"] - 0.1, C["ink"]))
    for kk, (title, col, tt, fg) in enumerate(rows):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 330 + kk * 92
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk % 2 == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -460, -38, 920, 76, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 20, fit(ctx, title, 50, 870), fg, 1, HEAD, True, "center")
        ctx.restore()
    race71(ctx, t, RACE1(t), XE1, curtain=CUR1, box=(110, 560, 860, 340))
    if t > T["last41"] - 0.1 and t < T["Twin43"]:
        tag(ctx, 540, 1110, "LAST MONTH: VIX CLOSED AT 35.89 (NOV 20)", REDC, back(prog(t, T["last41"] - 0.1, 0.3)), 34, 0.02, C["white"])
    bunting(ctx, "THE TWINS", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def round_tile(ctx, cx, cy, r, k, hide, a=1.0):
    ctx.save(); ctx.translate(cx, cy)
    col = (0x1A, 0x1E, 0x2C)
    if k > 0:
        col = (0x30, 0x30, 0x38) if hide else LCOL
    card(ctx, -150, -62, 300, 124, col, a, 14, border=C["ink"])
    d = pd.Timestamp(r["sig"])
    text(ctx, d.strftime("%b %Y").upper(), 0, -18, 34, C["white"] if k <= 0 or hide else C["ink"], a, HEAD, True, "center")
    text(ctx, f"VIX {r['vix']:.0f}", 0, 16, 26, C["white"] if k <= 0 or hide else C["ink"], a, MONO, True, "center")
    if k > 0:
        s_ = "???" if hide else "A CHEAPER"
        text(ctx, s_, 0, 50, 26, GOLD if hide else C["ink"], a * k, TAGF, False, "center")
    ctx.restore()


def s_rounds(ctx, t, s0, s1):
    bg_fill(ctx, (0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A))
    storm_cloud(ctx, 860, 300, 0.6, t, 0.5)
    tag(ctx, 540, 440, "9 PANICS · 9 ROUNDS · $10K EACH", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    for k, r in enumerate(RND):
        pk = back(prog(t, s0 + 0.15 + k * 0.1, 0.3))
        if pk <= 0:
            continue
        cx = 220 + (k % 3) * 320; cy = 580 + (k // 3) * 150
        kk = ease(prog(t, T["Round"] + k * 0.18, 0.3)) if t > T["Round"] else 0
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3)); ctx.translate(-cx, -cy)
        round_tile(ctx, cx, cy, r, kk, k == 0)
        ctx.restore()
    if t > T["better"] - 0.12:
        tag(ctx, 540, 1100, "THE PANIC BUYER PAID LESS", LCOL, back(prog(t, T["better"] - 0.12, 0.3)), 48, 0.02, C["ink"])
    bunting(ctx, "THE ROUNDS", t, s0, [LCOL, C["ink"], HCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_y2020(ctx, t, s0, s1):
    rain_bg(ctx, t)
    i0, i1 = di("2020-01-02"), di("2021-03-31")
    up = race_idx(t, [(s0 + 0.05, I_A20 + 2), (T["year74"], I_B20x - 40), (T["paid"], I_B20x + 2), (T["third"] + 0.4, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 380), band=None,
             marks=((I_A20, RAWO[I_A20], "A BUYS FEB 28", LCOL, s0 + 0.2, 60, -70, C["ink"]),
                    (I_B20x, RAWO[I_B20x], "B BUYS FEB 16, 2021", HCOL, T["paid"], -170, -70, C["ink"])),
             labels=(("2020", "2020-01-15"), ("JUL", "2020-07-15"), ("2021", "2021-01-15")))
    if up > I_A20:
        xa = sx_of(I_A20, i0, i1, (130, 560, 820, 380)); xb = sx_of(min(up, I_B20x), i0, i1, (130, 560, 820, 380))
        rect(ctx, xa, 560, xb - xa, 380, HCOL, 0.12)
    tag(ctx, 540, 455, "2020 · B WAITS FOR CALM", HCOL, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["third"] - 0.12:
        tag(ctx, 540, 1100, f"B PAID {R20['paid_adj'] * 100:.0f}% MORE", REDC, back(prog(t, T["third"] - 0.12, 0.3)), 52, 0.02, C["white"])
    bunting(ctx, "2020", t, s0, [C["red"], C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["third"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    big_title(ctx, "THAT ENDLESS", W / 2, 540, 140, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
    big_title(ctx, "WAIT...", W / 2, 720, 170, GOLD, back(prog(t, T["endless83"] - 0.1, 0.35)), 980, 0.02, 14)
    if t > T["Two85"] - 0.1:
        tag(ctx, 540, 900, "2008", REDC, back(prog(t, T["Two85"] - 0.1, 0.3)), 90, 0.03, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], CALMC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_payoff(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x0A, 0x22), (0x03, 0x02, 0x06))
    i0, i1 = di("2008-06-02"), di("2010-03-31")
    box = (130, 560, 820, 380)
    up = race_idx(t, [(s0 + 0.05, I_A08 + 2), (T["vanish"], I_LOW08 + 2), (T["fifteen103"], I_B08 - 20), (T["cheaper"], I_B08 + 2), (T["win"] + 0.3, i1)])
    if up > I_A08:
        xa = sx_of(I_A08, i0, i1, box); xb = sx_of(min(up, I_B08), i0, i1, box)
        rect(ctx, xa, box[1], xb - xa, box[3], HCOL, 0.12)
    raw_zoom(ctx, t, i0, i1, up, box, band=None,
             marks=((I_A08, RAWO[I_A08], "A BUYS SEP 18, 2008", LCOL, s0 + 0.2, 120, -70, C["ink"]),
                    (I_LOW08, RAWC[I_LOW08], f"A: {R08['A_dd'] * 100:.0f}%", REDC, T["forty95"], 40, 70, C["white"]),
                    (I_B08, RAWO[I_B08], "B BUYS DEC 23, 2009", HCOL, T["fin106"], -150, -70, C["ink"])),
             labels=(("2008", "2008-07-15"), ("2009", "2009-01-15"), ("2010", "2010-01-15")))
    tag(ctx, 540, 455, "2008-2009 · THE LONGEST WAIT", GOLD, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > T["fifteen103"] - 0.12 and t < T["cheaper"] - 0.12:
        tag(ctx, 540, 1100, f"B IN CASH: {R08['cal_months']:.0f} MONTHS", HCOL, back(prog(t, T["fifteen103"] - 0.12, 0.3)), 50, 0.02, C["ink"])
    if t > T["cheaper"] - 0.12:
        pk = back(prog(t, T["cheaper"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, HCOL, 1, 22, border=C["ink"])
        s_ = f"B PAID {-R08['paid_adj'] * 100:.1f}% LESS · HIS ONLY WIN"
        text(ctx, s_, 0, 24, fit(ctx, s_, 60, 720), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE PAYOFF", t, s0, [HCOL, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and T["sat99"] < t < T["cheaper"]) else e)


def footnote(ctx, t):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=LCOL)
        s_ = "VIX 40 / UNDER 20: A WINS 5-0 · VIX 35 / UNDER 25: B AHEAD BY $405"
        text(ctx, s_, 0, 14, fit(ctx, s_, 32, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10K PER PANIC · 9 ROUNDS · 2008-2024", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "A · THE PANIC BUYER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "B · THE CALM BUYER", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["CALM FEELS SAFE."], W / 2, 470, T["Calm129"] - 0.1, t, STAMP_GR, 760, 86, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["IT CHARGED A FEE."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 860, 76, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #72", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "rounds": s_rounds, "y2020": s_y2020, "remember": s_remember,
            "payoff": s_payoff, "score": s_score, "verdict": s_verdict, "loop": s_loop}
