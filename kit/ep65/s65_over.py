# ================================================================ #65 overrides (moon legend: buy new moon, sell full moon)
LCOL = (0xC0, 0x8A, 0xFF)      # MOON TRADER (violet)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
TWC = (0x22, 0xE5, 0x8B)       # TWIN (green)
MOONY = (0xFF, 0xF1, 0xB8)     # moonlight
NIGHT1, NIGHT2 = (0x10, 0x14, 0x3A), (0x02, 0x03, 0x10)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30")


def phase_moon(ctx, cx, cy, r, p, a=1.0, glow=True):
    """original moon drawing. p: 0 = new, 0.5 = full, 0.25 first quarter (lit right), 0.75 last quarter (lit left)"""
    lit = 0.5 - 0.5 * math.cos(2 * math.pi * p)
    if glow and lit > 0.2:
        g = cairo.RadialGradient(cx, cy, r * 0.6, cx, cy, r * 2.3)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35 * a * lit); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, r * 2.3, 0, 2 * math.pi); ctx.fill()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba((0x2A, 0x2F, 0x4A), a)); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    right = (p % 1) < 0.5
    ctx.new_path(); ctx.move_to(cx, cy - r)
    if right:
        ctx.arc(cx, cy, r, -math.pi / 2, math.pi / 2)
    else:
        ctx.arc(cx, cy, r, math.pi / 2, 3 * math.pi / 2)
    ctx.close_path(); ctx.set_source_rgba(*rgba(MOONY, a)); ctx.fill()
    # terminator ellipse: width |cos| * r, lit if lit>0.5 else dark
    k = abs(math.cos(2 * math.pi * p))
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(k, 0.001), 1); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*rgba(MOONY if lit > 0.5 else (0x2A, 0x2F, 0x4A), a)); ctx.fill()
    # craters
    for dx, dy, rr in ((-0.3, -0.25, 0.16), (0.25, 0.2, 0.12), (0.05, -0.5, 0.08), (-0.2, 0.4, 0.1)):
        ctx.new_path(); ctx.arc(cx + dx * r, cy + dy * r, rr * r, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.5, 0.4, 0.18 * a); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(MOONY, 0.55 * a)); ctx.set_line_width(max(2, r * 0.05)); ctx.stroke()


def prop_moon(ctx, x, y, px, t):
    phase_moon(ctx, x + 170, y - 165 + math.sin(t * 5) * 8, 46, 0.5, 1, True)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev3"]
    tag(ctx, 160, 66, "CASE #65", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev3"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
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
    arrs = [HV, SV] + ([TV] if twin else [])
    vmax = max(14000.0, 1.10 * float(max(np.nanmax(x[s0_:hi]) for x in arrs)))
    vmin = min(6000.0, 0.85 * float(min(np.nanmin(x[s0_:hi]) for x in arrs)))
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    if by < yb < by + bh:
        for jj in range(22):
            rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.25)
        text(ctx, "$10K", bx + 8, yb - 8, 20, C["white"], 0.6, MONO, True, "left")
    xs1, ys1 = series_xy(HV, s0_, xe, up, RBOX, vmin, vmax, 1)
    xs2, ys2 = series_xy(SV, s0_, xe, up, RBOX, vmin, vmax, 1)
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    if twin:
        xs3, ys3 = series_xy(TV, s0_, xe, up, RBOX, vmin, vmax, 1); poly(ctx, xs3, ys3, TWC, 6, 1, glow=True)
        mini_rocco(ctx, xs3[-1], ys3[-1] - 4, 4, "party", t, "neutral", False, True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "night", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "MOON TRADER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")
    if twin:
        rect(ctx, bx + 20, by + 82, 26, 10, TWC); text(ctx, "HIS TWIN", bx + 55, by + 92, 22, TWC, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="THE OTHER HALF", hidden="?? DAYS · ???"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def night_bg(ctx, t):
    bg_fill(ctx, NIGHT1, NIGHT2)
    stars(ctx, t, 60, 0, 1500, 3, 0.7)


def hook_draw(ctx, t, tl, show_tag=True):
    night_bg(ctx, t)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    phase_moon(ctx, 800, 1000, 120 * s_, 0.5, 1, True)
    ctx.save(); ctx.translate(540, 360); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "247", 0, 0, 340, MOONY, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 530); ctx.rotate(-0.02); ctx.scale(s_, s_)
    text(ctx, "FULL MOONS.", 0, 0, 150, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 730); ctx.rotate(0.03); ctx.scale(s_, s_)
    text(ctx, "SELL?", 0, 0, 200, REDC, 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 860, "SPY · 2005-2024 · ONE OLD LEGEND", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "night", lambda e: "shock" if e != "talk" else e)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "night", lambda e: "shock")


CUR = di("2008-06-30")
RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["legend"], di("2006-06-30")), (SC["wins"], CUR)])


def s_guess(ctx, t, s0, s1):
    night_bg(ctx, t)
    sh = ease(prog(t, T["The17"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Follow"] - 0.1, T["Or"] - 0.2, "FOLLOW THE MOON", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["The17"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=CUR, a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [MOONY, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["The17"] else None)


def s_legend(ctx, t, s0, s1):
    night_bg(ctx, t)
    race_chart(ctx, t, RACE1(t), XE1, curtain=CUR, x0=Q_W0)
    for kk, (title, col, tt, ph) in enumerate((("NEW MOON: BUY", GRNC, T["buy"] - 0.1, 0.0), ("FULL MOON: SELL", REDC, T["sell"] - 0.1, 0.5))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 450 if kk == 0 else 545
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -40, 860, 80, col, 1, 18, border=C["ink"])
        text(ctx, title, 40, 22, fit(ctx, title, 52, 700), C["ink"] if kk == 0 else C["white"], 1, HEAD, True, "center")
        phase_moon(ctx, -370, 0, 30, ph, 1, False)
        ctx.restore()
    if t > T["Two38"] - 0.1:
        tag(ctx, 540, 1110, "2 WEEKS IN · 2 WEEKS OUT", MOONY, back(prog(t, T["Two38"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE LEGEND", t, s0, [MOONY, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_moon)


def s_wins(ctx, t, s0, s1):
    night_bg(ctx, t)
    tag(ctx, 540, 470, "EVERY MOON CYCLE, 2005-2024", MOONY, back(prog(t, s0 + 0.05, 0.3)), 38, -0.03, C["ink"])
    cols = 19
    for k_ in range(len(MW)):
        cx = 135 + (k_ % cols) * 45; cy = 580 + (k_ // cols) * 36
        tt = s0 + 0.15 + k_ * 0.007
        if t < tt:
            continue
        col = GRNC if MW_WIN[k_] else REDC
        ctx.new_path(); ctx.arc(cx, cy, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, 0.95)); ctx.fill()
    if t > T["win"] - 0.15:
        nw = sum(MW_WIN)
        tag(ctx, 540, 1100, f"GREEN = WINNING CYCLE: {nw} OF {len(MW)}", GRNC, back(prog(t, T["win"] - 0.15, 0.3)), 34, 0.02, C["ink"])
    if t > T["magical"] - 0.1:
        g = back(prog(t, T["magical"] - 0.1, 0.35))
        big_title(ctx, "MAGIC?", W / 2, 1010, 110, MOONY, g, 600, -0.05, 12)
    bunting(ctx, "THE CYCLES", t, s0, [MOONY, C["ink"], GRNC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def win_zoom(ctx, t, s0, y0, y1, wins, title, t_num, label, costume, bgc, extra=None):
    bg_fill(ctx, *bgc)
    i0, i1 = di(y0), di(y1)
    box = (130, 560, 820, 360); bx, by, bw, bh = box
    up = race_idx(t, [(s0 + 0.05, i0 + 5), (t_num + 0.3, i1)])
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = float(RAWC[i0:i1 + 1].min()) * 0.96, float(RAWC[i0:i1 + 1].max()) * 1.03
    for a_, b_ in wins:
        if up > a_:
            xa = sx_of(a_, i0, i1, box); xb = sx_of(min(up, b_), i0, i1, box)
            rect(ctx, xa, by, max(3, xb - xa), bh, LCOL, 0.22)
            phase_moon(ctx, xa, by + 26, 16, 0.0, 1, False)
            if up >= b_:
                phase_moon(ctx, xb, by + 26, 16, 0.5, 1, False)
    xs, ys = series_xy(RAWC, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    if extra:
        for lab, d in extra:
            text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    tag(ctx, 540, 470, title, MOONY, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > t_num - 0.12:
        pk = back(prog(t, t_num - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -400, -62, 800, 124, REDC, 1, 22, border=C["ink"])
        text(ctx, label, 0, 26, fit(ctx, label, 66, 740), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, title.split(" ")[0], t, s0, [LCOL, C["ink"], MOONY, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, costume, lambda e: "sad" if (e != "talk" and t > t_num) else e)


def s_oct08(ctx, t, s0, s1):
    w = [(a, b) for a, b, r in MW if di("2008-08-25") <= a <= di("2008-11-30")]
    win_zoom(ctx, t, s0, "2008-08-25", "2008-11-28", w, "2008 · ONE MOON CYCLE", T["fourteen"], f"IN ONE CYCLE: {_R['win'][[x[0] for x in _R['win']].index('2008-09-30')][2] * 100:.0f}%",
             "fire", ((0x2A, 0x08, 0x10), (0x08, 0x02, 0x04)), (("SEP", "2008-09-10"), ("OCT", "2008-10-10"), ("NOV", "2008-11-10")))


def s_xmas18(ctx, t, s0, s1):
    w = [(a, b) for a, b, r in MW if di("2018-11-20") <= a <= di("2019-01-20")]
    win_zoom(ctx, t, s0, "2018-11-20", "2019-01-31", w, "2018 · A CHRISTMAS MOON", T["ten"], f"IN 2 WEEKS: {_R['win'][[x[0] for x in _R['win']].index('2018-12-10')][2] * 100:.0f}%",
             "party", ((0x0A, 0x22, 0x14), (0x02, 0x08, 0x04)), (("DEC 2018", "2018-12-05"), ("JAN 2019", "2019-01-15")))
    xmas_tree(ctx, 960, 470, 0.35, t)


def s_y2022(ctx, t, s0, s1):
    w = [(a, b) for a, b, r in MW if di("2022-01-03") <= a <= di("2022-12-30")]
    win_zoom(ctx, t, s0, "2022-01-03", "2022-12-30", w, "2022 · EVERY MOON WINDOW", T["bites"], f"HIS 2022: {Y22 * 100:.0f}%",
             "night", ((0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A)), (("JAN 2022", "2022-01-20"), ("JUL", "2022-07-01"), ("DEC", "2022-12-10")))


def s_remember(ctx, t, s0, s1):
    night_bg(ctx, t)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "OTHER HALF...", W / 2, 700, 160, MOONY, back(prog(t, T["other80"] - 0.1, 0.35)), 980, 0.02, 14)
    # phase strip: his half dim, the other half glowing
    for k in range(8):
        ph = k / 8
        cx = 130 + k * 117; cy = 930
        other = 0.5 <= ph < 1.0
        on = t > T["The82"] - 0.1
        a = 1.0 if (not on or other) else 0.3
        phase_moon(ctx, cx, cy, 44, ph, a, False)
    if t > T["The82"] - 0.1:
        tag(ctx, 770, 1050, "FULL -> NEW: HE'S OUT", MOONY, back(prog(t, T["The82"] - 0.1, 0.3)), 32, 0.02, C["ink"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


def s_twin(ctx, t, s0, s1):
    night_bg(ctx, t)
    for k, (lab, l2, col, x, tt) in enumerate((("HIM", "NEW -> FULL", LCOL, 300, s0 + 0.05), ("HIS TWIN", "FULL -> NEW", TWC, 780, T["opposite"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(x, 500); ctx.rotate(-0.03 if k == 0 else 0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -210, -95, 420, 190, col, 1, 22, border=C["ink"])
        text(ctx, lab, 0, -18, fit(ctx, lab, 70, 380), C["ink"], 1, HEAD, True, "center")
        text(ctx, l2, 0, 52, 40, C["ink"], 1, MONO, True, "center")
        ctx.restore()
    up = race_idx(t, [(s0 + 0.1, Q_W0 + 2), (T["sky"], di("2008-06-30"))])
    if t > T["opposite"]:
        race_chart(ctx, t, up, XE1, curtain=CUR, x0=Q_W0, twin=True)
    if t > T["Same103"] - 0.1:
        tag(ctx, 540, 1100, "SAME SKY · SAME MARKET", MOONY, back(prog(t, T["Same103"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "THE TWIN", t, s0, [TWC, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "shock" if (e != "talk" and t > T["opposite"]) else e)


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['trades']} MOON TRADES", W / 2, 390, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 410, 900, 160, "MOON TRADER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 580, 900, 160, "HIS TWIN (OPPOSITE)", money(TW_V), TWC, T["rev2"], t)
    redacted_counter(ctx, 90, 750, 900, 160, "JUST HOLDING", money(BH_V), HCOL, T["rev3"], t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"MOON TRADER WITH ZERO FEES: {money(_R['nofee'])} · {_R['winrate'] * 100:.0f}% WINNING CYCLES"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SAME MOON.", "OPPOSITE HALVES."], W / 2, 500, T["Verd"] - 0.05, t, C["red"], 860, 76, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["NOT MAGIC. LUCK."], W / 2, 760, T["bigv"] - 0.1, t, (0xD0, 0x50, 0x00), 820, 80, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev3"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #66", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "legend": s_legend, "wins": s_wins, "oct08": s_oct08, "xmas18": s_xmas18, "y2022": s_y2022,
            "remember": s_remember, "twin": s_twin, "score": s_score, "verdict": s_verdict, "loop": s_loop}
