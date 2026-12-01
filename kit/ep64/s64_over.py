# ================================================================ #64 overrides (oil crash -> sell stocks for 3 months)
LCOL = (0xFF, 0x7A, 0x2E)      # OIL WATCHER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # JUST HOLD (blue)
OILC = (0x2B, 0x33, 0x40)      # barrel body
OILR = (0xFF, 0xB0, 0x40)      # barrel rim / oil accent
CASHC = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30")


def barrel(ctx, cx, cy, s, t, a=1.0, label="OIL", rot=0.0):
    """an original oil-drum drawing with a light rim so it reads on dark backgrounds"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    card(ctx, -108, -148, 216, 296, OILR, a, 30, shadow=True)               # rim (light outline)
    card(ctx, -100, -140, 200, 280, OILC, a, 26, shadow=False)
    for yy in (-80, 0, 80):
        rect(ctx, -100, yy - 7, 200, 14, (0x4A, 0x55, 0x66), a)
    ctx.new_path(); ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, -560, 100, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*rgba((0x3A, 0x44, 0x55), a)); ctx.fill()
    text(ctx, label, 0, 28, 74, OILR, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    # dripping drop
    dy = (t * 120) % 140
    ctx.new_path(); ctx.move_to(60, 140 + dy); ctx.curve_to(48, 162 + dy, 72, 162 + dy, 60, 140 + dy)
    ctx.arc(60, 160 + dy, 12, 0, 2 * math.pi); ctx.set_source_rgba(0.05, 0.05, 0.08, a * (1 - dy / 140)); ctx.fill()
    ctx.restore()


def prop_barrel(ctx, x, y, px, t):
    barrel(ctx, x + 170, y - 150 + math.sin(t * 5) * 6, 0.45, t, 1, "OIL", -0.12 + 0.05 * math.sin(t * 3))


def prop_tag64(ctx, x, y, px, t):
    price_tag(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.6, "-20%", REDC, C["white"], 1, -0.15 + 0.06 * math.sin(t * 3))


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev1"]
    tag(ctx, 160, 66, "CASE #64", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev1"], 0.35))
        card(ctx, 655, 38, 300, 54, LCOL, a, 8, shadow=False)
        text(ctx, money(CL_V), 805, 78, fit(ctx, money(CL_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["won"] + 0.4 - SC["guess"]))
    rect(ctx, 60, 112, 960, 16, (0, 0, 0), 0.55 * a)
    rect(ctx, 60, 112, 960 * k, 16, C["red"] if k < 1 else C["green"], a)
    text(ctx, f"AUTOPSY PROGRESS {int(k * 100)}%", 540, 147, 20, C["white"], 0.8 * a, MONO, True, "center", outline=5, ocol=C["ink"])


def race_chart(ctx, t, up, xe, curtain=None, a=1.0, years=(2005, 2006, 2007, 2008, 2009), x0=None, ring=None):
    bx, by, bw, bh = RBOX
    s0_ = 0 if x0 is None else x0
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(s0_ + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    j = s0_
    while j <= up:
        if not INN[j]:
            k = j
            while k <= up and not INN[k]:
                k += 1
            x1 = sx_of(j, s0_, xe, RBOX); x2 = sx_of(k, s0_, xe, RBOX)
            rect(ctx, x1, by, max(3, x2 - x1), bh, CASHC, 0.22 * a)
            j = k
        j += 1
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
    poly(ctx, xs1, ys1, HCOL, 9, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 5, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "OIL WATCHER", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="ONE SUMMER MORNING", hidden="??? ??, 20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x2A, 0x12, 0x08), (0x08, 0x03, 0x02))
    god_rays(ctx, W / 2, 430, t, 0.07, OILR, 14, 1400)
    for k in range(3):                                   # three falling price lines in the background
        yy = 980 + k * 80
        ctx.new_path(); ctx.move_to(0, yy - 120)
        for xx in range(0, W + 40, 40):
            ctx.line_to(xx, yy - 120 + xx * 0.16 + math.sin(xx / 110 + t * 1.3 + k) * 12)
        ctx.set_source_rgba(*rgba(REDC if k != 1 else OILR, 0.22)); ctx.set_line_width(6); ctx.stroke()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 330); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "OIL -20%", 0, 0, 230, REDC, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 650); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "13 TIMES", 0, 0, 250, GOLD, 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "SINCE 2005", 0, 0, 96, C["white"], 1, HEAD, True, "center", outline=10, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 930, "WTI CRUDE · NOVEMBER 2026: NEARLY -21%", C["cream"], back(prog(tl, 0.7, 0.3)), 30, -0.03)
    barrel(ctx, 900, 1130, 0.75 * s_, t, 1, "OIL", 0.12 + 0.05 * math.sin(t * 3))


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_tag64)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_tag64)


CUR08 = di("2008-07-31")
RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["rule"], di("2006-06-30")), (T["three"], CUR08)])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["One"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell"] - 0.1, T["Or"] - 0.2, "SELL STOCKS", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["One"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=CUR08, a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["One"] else None)


def prop_glass(ctx, x, y, px, t):
    hourglass(ctx, x + 175, y - 160, 0.42, t)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x2A, 0x16, 0x08), (0x0A, 0x05, 0x02))
    race_chart(ctx, t, RACE1(t), XE1, curtain=CUR08, x0=Q_W0)
    for kk, (title, col, tt) in enumerate((("OIL -20% IN A MONTH: SELL", REDC, T["drops"] - 0.1),
                                           ("WAIT 3 MONTHS: BUY BACK", GRNC, T["sits"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 450 if kk == 0 else 545
        ctx.save(); ctx.translate(540, y); ctx.rotate(-0.02 if kk == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -40, 860, 80, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 22, fit(ctx, title, 52, 820), C["white"] if kk == 0 else C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0, [OILR, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e, prop=prop_glass if t > T["sits"] else prop_barrel)


def zoom_scene(ctx, t, s0, k, y0, y1, title, t_sell, t_buy, t_high, costume, bgc, flipped=False):
    p = OP_[k]; si, bi = O_S[k], O_B[k]
    bg_fill(ctx, *bgc)
    i0, i1 = di(y0), di(y1)
    up = race_idx(t, [(s0 + 0.05, si - 5), (t_sell + 0.2, si + 3), (t_buy + 0.1, bi + 3), (t_buy + 0.9, i1)])
    raw_zoom(ctx, t, i0, i1, up, (130, 560, 820, 360), band=(si, bi),
             marks=((si, RAWO[si], f"SOLD · ${RAWO[si]:.0f}", REDC, t_sell, 30, 80, C["white"]),
                    (bi, RAWO[bi], f"BACK · ${RAWO[bi]:.0f}", LCOL, t_buy, -150, -70, C["ink"])),
             labels=())
    tag(ctx, 540, 470, title, OILR, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    if t > t_high - 0.12:
        pk = back(prog(t, t_high - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -390, -62, 780, 124, REDC, 1, 22, border=C["ink"])
        s_ = "BOUGHT BACK HIGHER"
        text(ctx, s_, 0, 26, fit(ctx, s_, 66, 720), C["white"], 1, HEAD, True, "center")
        ctx.restore()
    barrel(ctx, 960, 460, 0.32, t, 1, "OIL", 0.1)
    bunting(ctx, title.split(" ")[0], t, s0, [OILR, C["ink"], REDC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, costume, lambda e: "sad" if (e != "talk" and t > t_high) else e)


def s_y2012(ctx, t, s0, s1):
    zoom_scene(ctx, t, s0, 2, "2012-04-02", "2012-10-31", "2012 · OIL SINKS", T["sells40"], T["buys"], T["higher44"], "night",
               ((0x14, 0x0A, 0x2A), (0x04, 0x02, 0x0A)))


def s_y2016(ctx, t, s0, s1):
    zoom_scene(ctx, t, s0, 5, "2015-11-16", "2016-06-30", "2016 · OIL SINKS AGAIN", s0 + 0.25, s0 + 0.8, T["higher47"], "race",
               ((0x0A, 0x1C, 0x2A), (0x02, 0x06, 0x0A)))


def s_y2018(ctx, t, s0, s1):
    zoom_scene(ctx, t, s0, 6, "2018-10-01", "2019-05-31", "2018 · AND AGAIN", s0 + 0.2, s0 + 0.65, T["higher51"], "tophat",
               ((0x1E, 0x0A, 0x14), (0x08, 0x02, 0x05)))


def s_wash(ctx, t, s0, s1):
    bg_fill(ctx, (0x16, 0x10, 0x2A), (0x05, 0x03, 0x0C))
    tag(ctx, 540, 470, "ALL 11 OIL EXITS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    order = list(range(1, 11)) + [0]                  # 2008 last
    for n_, k in enumerate(order):
        p = OP_[k]
        col_i, row = n_ % 4, n_ // 4
        cx = 190 + col_i * 233; cy = 640 + row * 175
        tt = s0 + 0.2 + n_ * 0.28
        pk = back(prog(t, tt, 0.3))
        if pk <= 0:
            continue
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        if k == 0:
            glow = t > T["But"] - 0.1
            card(ctx, -100, -70, 200, 140, GOLD if glow else (0x05, 0x05, 0x05), 1, 14, border=C["white"] if glow else C["grey"])
            text(ctx, "???", 0, 0, 56, C["ink"] if glow else C["grey"], 1, HEAD, True, "center")
            text(ctx, "ONE EXIT", 0, 48, 26, C["ink"] if glow else C["grey"], 1, MONO, True, "center")
        else:
            cheap = O_CHEAP[k]; high = O_HIGH[k]
            col = GRNC if cheap else (REDC if high else C["grey"])
            card(ctx, -100, -70, 200, 140, col, 1, 14, border=C["ink"])
            text(ctx, p["s"][:4], 0, 0, 56, C["ink"] if col != REDC else C["white"], 1, HEAD, True, "center")
            lab = "CHEAPER" if cheap else ("HIGHER" if high else "SAME")
            text(ctx, lab, 0, 48, 26, C["ink"] if col != REDC else C["white"], 1, MONO, True, "center")
        ctx.restore()
    if t > T["Win"] - 0.1:
        tag(ctx, 540, 1150, "WIN SOME · LOSE SOME", C["cream"], back(prog(t, T["Win"] - 0.1, 0.3)), 34, 0.02, C["ink"])
    bunting(ctx, "THE EXITS", t, s0, [GRNC, C["ink"], REDC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["But"]) else e, prop=prop_magnifier)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x1A, 0x06), (0x08, 0x05, 0x01))
    god_rays(ctx, W / 2, 900, t, 0.06, GOLD, 12, 1200)
    if t < T["August"] - 0.12:
        r = back(prog(t, s0 + 0.03, 0.35))
        big_title(ctx, "THAT", W / 2, 560, 150, C["white"], r, 960, -0.02, 14)
        big_title(ctx, "SUMMER MORNING...", W / 2, 740, 140, GOLD, back(prog(t, T["summer2"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        cal_page(ctx, 540, 720, 1.25 * back(prog(t, T["August"] - 0.12, 0.35)) + 1e-3, "AUGUST", "12", 1, -0.06 + 0.03 * math.sin(t * 4))
        if t > T["two72"] - 0.1:
            tag(ctx, 540, 1000, "TUESDAY · 2008", REDC, back(prog(t, T["two72"] - 0.1, 0.3)), 50, 0.03, C["white"])
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


OI0, OI1 = di("2008-01-02"), di("2008-08-29")


def s_oil08(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x12, 0x08), (0x08, 0x03, 0x02))
    box = (130, 600, 820, 360); bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    lo, hi = 80.0, 160.0
    up = race_idx(t, [(s0 + 0.05, OI0 + 20), (T["record"], I_OREC + 2), (T["sells82"], I_S08)])
    xs, ys = series_xy(OILV, OI0, OI1, up, box, lo, hi, 1); poly(ctx, xs, ys, OILR, 7, 1, glow=True)
    for lab, d in (("JAN 2008", "2008-01-20"), ("APR", "2008-04-10"), ("JUL", "2008-07-08")):
        text(ctx, lab, sx_of(di(d), OI0, OI1, box), by + bh + 40, 24, C["white"], 0.7, MONO, True, "center")
    if up >= I_OREC and t > T["record"] - 0.2:
        sx = sx_of(I_OREC, OI0, OI1, box); sy = by + bh - (OILV[I_OREC] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(GOLD)); ctx.fill()
        tag(ctx, sx - 120, sy - 40, f"RECORD ${OILV[I_OREC]:.0f}", GOLD, back(prog(t, T["record"] - 0.2, 0.3)), 28, 0.0, C["ink"])
    if t > T["sells82"] - 0.1:
        sx = sx_of(I_S08, OI0, OI1, box); sy = by + bh - (OILV[I_S08 - 1] - lo) / (hi - lo) * bh
        ctx.new_path(); ctx.arc(sx, sy, 13, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(REDC)); ctx.fill()
        tag(ctx, sx - 110, sy + 70, f"${OILV[I_S08 - 1]:.0f} · {OCH[I_S08 - 1] * 100:.0f}%", REDC, back(prog(t, T["sells82"] - 0.1, 0.3)), 28, 0.0, C["white"])
        stamp_box(ctx, ["HE SELLS."], W / 2, 1110, T["sells82"] - 0.05, t, C["red"], 560, 80, -0.04)
    tag(ctx, 540, 470, "OIL (WTI) · 2008", OILR, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "AUGUST 2008", t, s0, [OILR, C["ink"], REDC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if (e != "talk" and t > T["sells82"]) else e, prop=prop_barrel)


ZI0, ZI1 = di("2008-06-02"), di("2009-06-30")


def zoom08(ctx, t, up, show_buy):
    marks = [(I_S08, RAWO[I_S08], f"SOLD AUG 12 · ${RAWO[I_S08]:.0f}", REDC, SC["lehman"], 20, -70, C["white"]),
             (I_LEH, RAWC[I_LEH], "LEHMAN FALLS", C["grey"], T["Lehman"], 60, 70, C["ink"])]
    if show_buy:
        marks.append((I_B09, RAWO[I_B09], f"BACK APR 20 · ${RAWO[I_B09]:.0f}", GRNC, T["back"], -120, -70, C["ink"]))
    raw_zoom(ctx, t, ZI0, ZI1, up, (130, 560, 820, 360), band=(I_S08, I_B09), marks=tuple(marks),
             labels=(("JUL 2008", "2008-07-15"), ("NOV", "2008-11-14"), ("MAR 2009", "2009-03-13")))


def s_lehman(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, I_S08 + 2), (T["Lehman"], I_LEH + 3), (T["winter"] + 0.3, I_LOW9)])
    zoom08(ctx, t, up, False)
    tag(ctx, 540, 470, "SPY · HE'S IN CASH", CASHC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    bunting(ctx, "THE CRASH", t, s0, [C["red"], C["ink"], CASHC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "smug" if e != "talk" else e)


def s_comeback(ctx, t, s0, s1):
    grid_bg(ctx, (0x0E, 0x22, 0x18), (0x02, 0x08, 0x05))
    up = race_idx(t, [(s0 + 0.05, I_LOW9), (T["back"] + 0.3, I_B09 + 2), (T["third"] + 0.6, ZI1)])
    zoom08(ctx, t, up, True)
    tag(ctx, 540, 470, "8 MONTHS LATER", GRNC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    if t > T["third"] - 0.12:
        pk = back(prog(t, T["third"] - 0.12, 0.35))
        ctx.save(); ctx.translate(560, 1095); ctx.rotate(0.03); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -62, 840, 124, GRNC, 1, 22, border=C["ink"])
        s_ = f"PRICE {OP_[0]['raw'] * 100:.0f}% · WITH DIVIDENDS {OP_[0]['adj'] * 100:.0f}%"
        text(ctx, s_, 0, 24, fit(ctx, s_, 56, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE COMEBACK", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e, prop=prop_coin)


def footnote(ctx, t):
    if t >= T["won"] - 0.1:
        a = back(prog(t, T["won"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"NO 2008 SELLS: {money(_R['no2008'])} · -15% TRIGGER: {money(_R['scan']['15%/63'])} · -25%: {money(_R['scan']['25%/63'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · 2005 - 2024 · {_R['sells']} OIL SELLS", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "THE OIL WATCHER", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["HE WON."], W / 2, 470, T["won"] - 0.05, t, STAMP_GR, 640, 90, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["ONE EXIT DID THE WORK."], W / 2, 700, T["bigv"] - 0.1, t, (0xD0, 0x50, 0x00), 900, 76, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["won"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #65", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "y2012": s_y2012, "y2016": s_y2016, "y2018": s_y2018, "wash": s_wash,
            "remember": s_remember, "oil08": s_oil08, "lehman": s_lehman, "comeback": s_comeback, "score": s_score,
            "verdict": s_verdict, "loop": s_loop}
