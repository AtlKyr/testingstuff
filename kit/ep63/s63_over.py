# ================================================================ #63 overrides (Keltner Channel breakout)
LCOL = (0xFF, 0x7A, 0x2E)      # KELTNER (orange)
HCOL = (0x4F, 0xC3, 0xF7)      # BUY & HOLD (blue)
VIOC = (0xB0, 0x7C, 0xFF)      # channel colour
CASHC = (0xFF, 0xB0, 0x40)
STAMP_GR = (0x0B, 0x8A, 0x4C)
XE1 = di("2009-06-30"); XE2 = di("2013-12-31")


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #63", C["cream"], a, 26, -0.03)
    text(ctx, "WINNER:", 640, 76, 26, C["white"], a, MONO, True, "right", outline=6, ocol=C["ink"])
    if not rv:
        card(ctx, 655, 38, 300, 54, (0x05, 0x05, 0x05), a, 8, shadow=False, border=C["grey"])
        text(ctx, "$??,???", 805, 78, 36, C["grey"], a, MONO, True, "center")
    else:
        p = back(prog(t, T["rev2"], 0.35))
        card(ctx, 655, 38, 300, 54, HCOL, a, 8, shadow=False)
        text(ctx, money(BH_V), 805, 78, fit(ctx, money(BH_V), 36, 280, MONO) * max(p, 0.01), C["ink"], a, MONO, True, "center")
    k = clamp((t - SC["guess"]) / (T["Verd"] + 0.4 - SC["guess"]))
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
    poly(ctx, xs1, ys1, HCOL, 8, 1, glow=True); poly(ctx, xs2, ys2, LCOL, 7, 1, glow=True)
    off = 0 if abs(ys1[-1] - ys2[-1]) > 60 else 60
    mini_rocco(ctx, xs1[-1], ys1[-1] - 4 - off, 4, "tophat", t, "neutral", False, True)
    mini_rocco(ctx, xs2[-1], ys2[-1] - 4, 4, "fire", t, "neutral", False, True)
    if curtain is not None:
        xc = sx_of(curtain, s0_, xe, RBOX) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    rect(ctx, bx + 20, by + 22, 26, 10, HCOL); text(ctx, "JUST HOLD", bx + 55, by + 32, 22, HCOL, 1, MONO, True, "left")
    rect(ctx, bx + 20, by + 52, 26, 10, LCOL); text(ctx, "KELTNER CHANNEL", bx + 55, by + 62, 22, LCOL, 1, MONO, True, "left")


def evidence(ctx, cx, cy, t, a=1.0, label="THE LAST YEAR", hidden="20??"):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.03)
    card(ctx, -340, -70, 680, 140, (0xC8, 0x9B, 0x5A), a, 16, border=C["ink"])
    text(ctx, "EVIDENCE: " + label, -310, -22, fit(ctx, "EVIDENCE: " + label, 30, 620, TAGF), C["ink"], a, TAGF, False, "left")
    rect(ctx, -310, 0, 620, 52, (0x05, 0x05, 0x05), a)
    text(ctx, hidden, 0, 42, 34, (0x70, 0x76, 0x7B), a, MONO, True, "center")
    sx = -310 + ((t * 0.9) % 1) * 620
    rect(ctx, sx - 5, 0, 10, 52, GOLD, 0.7 * a)
    ctx.restore()



def kel_chart(ctx, t, i0, i1, up, box, marks=True, tmark=None, a=1.0, labels=(), lab_lines=False):
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92 * a, 16, border=C["grey"])
    lo = float(min(CL[i0:i1 + 1].min(), KLO[i0:i1 + 1].min())) * 0.98; hi = float(max(CL[i0:i1 + 1].max(), KUP[i0:i1 + 1].max())) * 1.02
    up = max(i0 + 2, min(up, i1))
    j = i0
    while j <= up:
        if INN[j]:
            k = j
            while k <= up and INN[k]:
                k += 1
            x1 = sx_of(j, i0, i1, box); x2 = sx_of(k, i0, i1, box)
            rect(ctx, x1, by, max(3, x2 - x1), bh, GRNC, 0.13 * a)
            j = k
        j += 1
    xu, yu = series_xy(KUP, i0, i1, up, box, lo, hi, 1); xl, yl = series_xy(KLO, i0, i1, up, box, lo, hi, 1)
    ctx.new_path(); ctx.move_to(xu[0], yu[0])
    for x_, y_ in zip(xu, yu):
        ctx.line_to(x_, y_)
    for x_, y_ in zip(xl[::-1], yl[::-1]):
        ctx.line_to(x_, y_)
    ctx.close_path(); ctx.set_source_rgba(*rgba(VIOC, 0.16 * a)); ctx.fill()
    poly(ctx, xu, yu, VIOC, 4, a); poly(ctx, xl, yl, VIOC, 4, a)
    xm, ym = series_xy(KMID, i0, i1, up, box, lo, hi, 1)
    for q in range(0, len(xm) - 1, 3):
        ctx.new_path(); ctx.move_to(xm[q], ym[q]); ctx.line_to(xm[min(q + 1, len(xm) - 1)], ym[min(q + 1, len(xm) - 1)])
        ctx.set_source_rgba(*rgba(GOLD, a)); ctx.set_line_width(4); ctx.stroke()
    xs, ys = series_xy(CL, i0, i1, up, box, lo, hi, 1); poly(ctx, xs, ys, C["white"], 5, a, glow=True)
    if lab_lines:
        text(ctx, "TOP BAND", bx + bw - 6, yu[-1] - 14, 24, VIOC, a, MONO, True, "right")
        text(ctx, "MIDDLE LINE", bx + bw - 6, ym[-1] + 34, 24, GOLD, a, MONO, True, "right")
    for lab, d in labels:
        text(ctx, lab, sx_of(di(d), i0, i1, box), by + bh + 40, 24, C["white"], 0.7 * a, MONO, True, "center")
    if marks:
        for lst, col, lab in ((K_B, GRNC, "BUY"), (K_S, REDC, "SELL")):
            for i in lst:
                if i0 <= i <= up and (tmark is None or t > tmark[0 if lab == "BUY" else 1]):
                    sx = sx_of(i, i0, i1, box); sy = by + bh - (OP[i] - lo) / (hi - lo) * bh
                    ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, a)); ctx.fill()
                    ctx.set_source_rgba(*rgba(C["ink"], a)); ctx.set_line_width(3); ctx.new_path(); ctx.arc(sx, sy, 11, 0, 2 * math.pi); ctx.stroke()
                    text(ctx, lab, sx, sy + (-22 if lab == "BUY" else 40), 22, col, a, MONO, True, "center", outline=5, ocol=C["ink"])


def prop_tag63(ctx, x, y, px, t):
    price_tag(ctx, x + 175, y - 175 + math.sin(t * 5) * 8, 0.6, "-12%", GRNC, C["ink"], 1, -0.15 + 0.06 * math.sin(t * 3))


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    god_rays(ctx, W / 2, 430, t, 0.07, VIOC, 14, 1400)
    for k in range(3):                                   # three soft channel lines in the background
        yy = 1060 + k * 70
        ctx.new_path(); ctx.move_to(0, yy)
        for xx in range(0, W + 40, 40):
            ctx.line_to(xx, yy - xx * 0.12 + math.sin(xx / 120 + t) * 10)
        ctx.set_source_rgba(*rgba(VIOC if k != 1 else GOLD, 0.25)); ctx.set_line_width(6); ctx.stroke()
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540, 330); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "WORST DROP EVER:", 0, 0, 120, C["white"], 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 720); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "-12%", 0, 0, 330, GRNC, 1, HEAD, True, "center", outline=24, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.7:
        tag(ctx, 540, 900, "ONE FAMOUS CHART CHANNEL · 20 YEARS", C["cream"], back(prog(tl, 0.7, 0.3)), 28, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "fire", lambda e: "shock" if e != "talk" else e, prop=prop_tag63)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "fire", lambda e: "shock", prop=prop_tag63)


RACE1 = lambda t: race_idx(t, [(T["B"], Q_W0 + 2), (SC["channel"], di("2005-12-30")), (SC["rule"], di("2006-12-29"))])


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x10, 0x18, 0x30), (0x03, 0x04, 0x0C))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["The15"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Ride"] - 0.1, T["Or"] - 0.2, "RIDE THE CHANNEL", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["The15"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.78, 1e-3), max(q2 * 0.78, 1e-3)); evidence(ctx, 0, 0, t, 1); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60); race_chart(ctx, t, RACE1(t), XE1, curtain=di("2007-12-31"), a=rc, x0=Q_W0); ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["The15"] else None)


W06 = (di("2006-05-15"), di("2006-12-29"))


def s_channel(ctx, t, s0, s1):
    grid_bg(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    tag(ctx, 540, 470, "THE KELTNER CHANNEL", VIOC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["white"])
    up = race_idx(t, [(s0 + 0.1, W06[0] + 10), (T["band"] + 0.6, W06[1])])
    kel_chart(ctx, t, W06[0], W06[1], up, (130, 600, 820, 380), marks=False, lab_lines=t > T["band"] - 0.1,
              labels=(("JUN 2006", "2006-06-15"), ("SEP", "2006-09-15"), ("DEC", "2006-12-10")))
    if t > T["favorite"] - 0.1:
        tag(ctx, 540, 1110, "A CHART TRADERS' FAVORITE", GOLD, back(prog(t, T["favorite"] - 0.1, 0.3)), 38, 0.02, C["ink"])
    bunting(ctx, "THE CHANNEL", t, s0, [VIOC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "lab", lambda e: "smug" if e != "talk" else e)


def s_rule(ctx, t, s0, s1):
    grid_bg(ctx, (0x14, 0x16, 0x36), (0x05, 0x06, 0x14))
    kel_chart(ctx, t, W06[0], W06[1], W06[1], (130, 650, 820, 330), marks=True, tmark=(T["Buy"] - 0.1, T["Sell"] - 0.1),
              labels=(("JUN 2006", "2006-06-15"), ("SEP", "2006-09-15"), ("DEC", "2006-12-10")))
    for kk, (title, col, x, tt) in enumerate((("CLOSE ABOVE TOP BAND: BUY", GRNC, 540, s0 + 0.05), ("UNDER MIDDLE LINE: SELL", REDC, 540, T["Fall"] - 0.1))):
        pk = back(prog(t, tt, 0.35))
        if pk <= 0:
            continue
        y = 450 if kk == 0 else 545
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.02 if kk == 0 else 0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -430, -40, 860, 80, col, 1, 18, border=C["ink"])
        text(ctx, title, 0, 22, fit(ctx, title, 52, 820), C["ink"] if kk == 0 else C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE RULE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "smug" if e != "talk" else e, prop=prop_flag)


def s_y2008(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, di("2007-12-31")), (T["cash"] + 0.3, di("2009-03-09"))])
    race_chart(ctx, t, up, XE1, curtain=di("2009-03-10"), x0=Q_W0)
    if t > T["trade"] - 0.15:
        stamp_box(ctx, ["2008: ZERO TRADES"], W / 2, 470, T["trade"] - 0.15, t, STAMP_GR, 640, 70, -0.04)
    else:
        tag(ctx, 540, 470, "2008: NO BREAKOUT", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["ink"])
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], LCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sleep" if (e != "talk" and t > T["cash"]) else e)


def crash_card(ctx, x, y, s, title, pct, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    card(ctx, -150, -120, 300, 240, (0x10, 0x14, 0x22), a, 18, border=GRNC)
    text(ctx, title, 0, -60, fit(ctx, title, 40, 270), C["white"], a, HEAD, True, "center")
    text(ctx, "HE WAS IN:", 0, 0, 28, C["grey"], a, MONO, True, "center")
    text(ctx, pct, 0, 85, 84, GRNC, a, HEAD, True, "center", outline=8, ocol=C["ink"])
    ctx.restore()


def s_crashes(ctx, t, s0, s1):
    rain_bg(ctx, t)
    tag(ctx, 540, 470, "THE BIG CRASHES", REDC, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["white"])
    cs = (("2008-09", "2009-03-09"), ("2020-02-20", "2020-03-23"), ("2022-01-04", "2022-10-12"))
    for k, ((a_, b_), lab) in enumerate(zip(cs, ("2008", "COVID 2020", "2022"))):
        i0, i1 = di(a_), di(b_)
        pk = back(prog(t, s0 + 0.15 + k * 0.25, 0.35))
        if pk > 0:
            crash_card(ctx, 190 + k * 350, 760, pk + 1e-3, lab, f"{INN[i0:i1 + 1].mean() * 100:.0f}%")
    if t > T["barely"] - 0.1:
        tag(ctx, 540, 1060, "OF THOSE DAYS", C["cream"], back(prog(t, T["barely"] - 0.1, 0.3)), 34, 0.02, C["ink"])
    bunting(ctx, "THE CRASHES", t, s0, [C["red"], C["ink"], GRNC, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "smug" if e != "talk" else e)


W19 = (di("2019-01-02"), di("2019-12-31"))


def s_middle(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x16, 0x06), (0x08, 0x04, 0x01))
    tag(ctx, 540, 470, "2019: EVERY RALLY ENDS AT THE MIDDLE LINE", GOLD, back(prog(t, s0 + 0.05, 0.3)), 30, -0.03, C["ink"])
    up = race_idx(t, [(s0 + 0.05, W19[0] + 10), (T["never"], W19[1])])
    kel_chart(ctx, t, W19[0], W19[1], up, (130, 600, 820, 380), labels=(("JAN 2019", "2019-01-20"), ("JUL", "2019-07-01"), ("DEC", "2019-12-10")))
    if t > T["three"] - 0.15:
        pk = back(prog(t, T["three"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 1110); ctx.rotate(-0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -440, -58, 880, 116, (0x08, 0x08, 0x10), 1, 20, border=GOLD)
        s_ = f"LONGEST TRADE IN 20 YEARS: {_R['longest']['days']} DAYS"
        text(ctx, s_, 0, 22, fit(ctx, s_, 60, 840), GOLD, 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "THE MIDDLE LINE", t, s0, [GOLD, C["ink"], VIOC, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "race", lambda e: "sad" if (e != "talk" and t > T["never"]) else e)


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    r = back(prog(t, s0 + 0.03, 0.35))
    big_title(ctx, "THAT", W / 2, 520, 150, C["white"], r, 960, -0.02, 14)
    big_title(ctx, "LAST YEAR...", W / 2, 700, 170, GOLD, back(prog(t, T["last2"] - 0.1, 0.35)), 980, 0.02, 14)
    cal_page(ctx, 540, 960, 0.9 * back(prog(t, s0 + 0.2, 0.35)) + 1e-3, "YEAR", "20??", 1, -0.06 + 0.03 * math.sin(t * 4))
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], LCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


W24 = (di("2024-01-02"), di("2024-12-31"))


def s_y2024(ctx, t, s0, s1):
    grid_bg(ctx, (0x1C, 0x10, 0x36), (0x05, 0x03, 0x0C))
    tag(ctx, 540, 470, "2024 · EVERY BUY AND SELL", VIOC, back(prog(t, s0 + 0.05, 0.3)), 40, -0.03, C["white"])
    up = race_idx(t, [(s0 + 0.05, W24[0] + 10), (T["half"] + 0.5, W24[1])])
    kel_chart(ctx, t, W24[0], W24[1], up, (130, 600, 820, 380), labels=(("JAN 2024", "2024-01-20"), ("JUL", "2024-07-01"), ("DEC", "2024-12-10")))
    if t > T["half"] - 0.1:
        tag(ctx, 540, 1110, f"IN THE MARKET {YT63['2024'][2] * 100:.0f}% OF 2024", GRNC, back(prog(t, T["half"] - 0.1, 0.3)), 40, 0.02, C["ink"])
    bunting(ctx, "2024", t, s0, [VIOC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "smug" if e != "talk" else e)


def s_bars24(ctx, t, s0, s1):
    stadium(ctx, t)
    tag(ctx, 540, 470, "2024 · ONE YEAR", GOLD, back(prog(t, s0 + 0.05, 0.3)), 44, -0.03, C["ink"])
    for x, lab, v, col, tt in ((300, "S&P (SPY)", YT63["2024"][1], HCOL, T["t25"] - 0.15), (780, "HIM", YT63["2024"][0], LCOL, T["one"] - 0.15)):
        p = ease(prog(t, tt, 0.6))
        if p <= 0:
            continue
        h = max(6, 440 * v / 0.28 * p)
        card(ctx, x - 120, 1080 - h, 240, h, col, 1, 14, border=C["ink"])
        text(ctx, lab, x, 1130, 40, C["white"], 1, TAGF, False, "center")
        s_ = f"+{v * 100:.0f}%"
        text(ctx, s_, x, 1080 - h - 24, 80, col, 1, HEAD, True, "center", outline=8, ocol=C["ink"])
    bunting(ctx, "2024", t, s0, [GRNC, C["ink"], GOLD, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "party", lambda e: "shock" if (e != "talk" and t > T["one"]) else e)


def footnote(ctx, t):
    if t >= T["Verd"] - 0.1:
        a = back(prog(t, T["Verd"] - 0.1, 0.35))
        ctx.save(); ctx.translate(540, 985); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=HCOL)
        s_ = f"1 ATR BANDS: {money(_R['scan']['1.0'])} · 50-DAY MIDDLE: {money(_R['scan2']['ema50'])} · NO FEES: {money(_R['fees']['0.0'])}"
        text(ctx, s_, 0, 14, fit(ctx, s_, 34, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, f"$10,000 · APR 2005 - 2024 · {_R['tim'] * 100:.0f}% INVESTED", W / 2, 400, 32, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 420, 900, 190, "KELTNER CHANNEL", money(CL_V), LCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 625, 900, 190, "JUST HOLDING", money(BH_V), HCOL, T["rev2"], t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev2"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SAFE FROM EVERY CRASH."], W / 2, 470, T["Verd"] - 0.05, t, STAMP_GR, 900, 80, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["AND EVERY RALLY."], W / 2, 700, T["bigv"] - 0.1, t, C["red"], 860, 86, 0.04)
    footnote(ctx, t)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    fb = back(prog(t, T["Verd"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 885); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #64", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "channel": s_channel, "rule": s_rule, "y2008": s_y2008, "crashes": s_crashes,
            "middle": s_middle, "remember": s_remember, "y2024": s_y2024, "bars24": s_bars24, "score": s_score, "verdict": s_verdict,
            "loop": s_loop}
