# ================================================================ #79 overrides (Sell the bubble: 10% above the 200-day line)
BCOL = (0xFF, 0x7A, 0x2E)   # bubble seller
HCOL = (0x4F, 0xC3, 0xF7)   # holder
LCOL = BCOL
CASHC79 = (0xFF, 0xB0, 0x40)
BUBC = (0x9E, 0xE6, 0xFF)
STAMP_OR = (0xD0, 0x50, 0x00)
RBOX79 = (110, 600, 860, 340)


def bubble(ctx, cx, cy, r, t, a=1.0, label="AI", wob=True):
    ctx.save(); ctx.translate(cx, cy)
    sx = 1 + (0.04 * math.sin(t * 5) if wob else 0); sy = 1 - (0.04 * math.sin(t * 5) if wob else 0)
    ctx.scale(sx, sy)
    ctx.new_path(); ctx.arc(0, 0, r * 1.12, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(BUBC, 0.10 * a)); ctx.fill()
    pat = cairo.RadialGradient(-r * 0.3, -r * 0.35, r * 0.1, 0, 0, r)
    pat.add_color_stop_rgba(0, 1, 1, 1, 0.10 * a); pat.add_color_stop_rgba(0.7, 0.62, 0.9, 1, 0.22 * a); pat.add_color_stop_rgba(1, 0.85, 0.6, 1, 0.55 * a)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source(pat); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85 * a); ctx.set_line_width(max(3, r * 0.06)); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, r * 0.72, math.pi * 1.1, math.pi * 1.45); ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(max(3, r * 0.08))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.arc(r * 0.45, r * 0.42, r * 0.08, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.fill()
    if label:
        text(ctx, label, 0, r * 0.22, r * 0.62, C["white"], a, HEAD, True, "center", outline=max(4, int(r * 0.07)), ocol=C["ink"])
    ctx.restore()


def prop_bubble(ctx, x, y, px, t):
    bubble(ctx, x + 250, y - 250 + math.sin(t * 2.5) * 10, 92, t)


def dline(ctx, xs, ys, col, w, a=1.0, dash=(18, 12)):
    if len(xs) < 2:
        return
    ctx.save(); ctx.new_path(); ctx.move_to(xs[0], ys[0])
    for x_, y_ in zip(xs[1:], ys[1:]):
        ctx.line_to(x_, y_)
    ctx.set_dash(list(dash)); ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def race79(ctx, t, up, x0, xe, box=None, a=1.0, years=(), curtain=None):
    box = box or RBOX79
    bx, by, bw, bh = box
    card(ctx, bx - 30, by - 30, bw + 60, bh + 100, (0x0C, 0x10, 0x1C), 0.92 * a, 18, border=C["grey"])
    up = max(x0 + 2, min(up, N - 1))
    if curtain is not None:
        up = min(up, curtain)
    for yr in years:
        text(ctx, str(yr), sx_of(di(f"{yr}-07-01"), x0, xe, box), by + bh + 42, 26, C["white"], 0.75, MONO, True, "center")
    hi = up + 1
    vmax = max(12500.0, 1.08 * max(float(EQ79[x0:hi].max()), float(HV[x0:hi].max())))
    vmin = min(7500.0, 0.85 * min(float(EQ79[x0:hi].min()), float(HV[x0:hi].min())))
    k = x0
    while k <= up:
        if not IN79[k]:
            j = k
            while j <= up and not IN79[j]:
                j += 1
            xa, xb = sx_of(k, x0, xe, box), sx_of(j - 1, x0, xe, box)
            rect(ctx, xa, by, max(xb - xa, 2), bh, CASHC79, 0.14 * a)
            if xb - xa > 150:
                text(ctx, "CASH", (xa + xb) / 2, by + bh - 20, 24, CASHC79, 0.85 * a, MONO, True, "center")
            k = j
        k += 1
    yb = by + bh - (10000 - vmin) / (vmax - vmin) * bh
    for jj in range(22):
        rect(ctx, bx + jj * 40, yb - 2, 22, 4, C["white"], 0.3)
    xs, ys = series_xy(HV, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, HCOL, 7, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "tophat", t, "neutral", False, True)
    xs, ys = series_xy(EQ79, x0, xe, up, box, vmin, vmax, 1); poly(ctx, xs, ys, BCOL, 8, a, glow=True)
    mini_rocco(ctx, xs[-1], ys[-1] - 4, 4, "party", t, "neutral", False, True)
    for i in S79:
        if x0 <= i <= up:
            sx = sx_of(i, x0, xe, box); sy = by + bh - (EQ79[i] - vmin) / (vmax - vmin) * bh
            bubble(ctx, sx, sy, 13, t, a, None, False)
    if curtain is not None:
        xc = sx_of(curtain, x0, xe, box) + 14
        if xc < bx + bw - 120:
            curtain_box(ctx, t, xc, by - 10, bx + bw + 10, bh + 20, "CLASSIFIED")
    lx, ly = bx + 20, by + 18
    rect(ctx, lx, ly, 26, 10, BCOL); text(ctx, "BUBBLE SELLER", lx + 35, ly + 10, 22, BCOL, a, MONO, True, "left")
    rect(ctx, lx, ly + 30, 26, 10, HCOL); text(ctx, "JUST HOLDS", lx + 35, ly + 40, 22, HCOL, a, MONO, True, "left")
    return vmin, vmax


def hook_draw(ctx, t, tl, show_tag=True):
    bg_fill(ctx, (0x24, 0x0E, 0x2E), (0x06, 0x02, 0x0A))
    god_rays(ctx, W / 2, 470, t, 0.08, (0xC0, 0x8A, 0xFF), 14, 1400)
    for k in range(9):   # drifting background bubbles
        bx_ = (130 + k * 113 + 40 * math.sin(t * 0.7 + k)) % W
        by_ = 1150 - ((t * 60 + k * 140) % 1050)
        bubble(ctx, bx_, by_, 18 + (k % 3) * 10, t + k, 0.35, None)
    p = back(prog(tl, -0.35, 0.3)); sc = 1.0 + 0.1 * (1 - ease(prog(tl, -0.05, 0.3)))
    s_ = max(p * sc * (1 + 0.03 * math.sin(t * 6)), 1e-3)
    shake = math.sin(t * 40) * 6 * (1 - prog(tl, 0, 0.5))
    ctx.save(); ctx.translate(540 + shake, 350); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "NVIDIA", 0, 0, 170, C["white"], 1, HEAD, True, "center", outline=18, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540 + shake, 560); ctx.rotate(0.02); ctx.scale(s_, s_)
    text(ctx, "ALMOST -8%", 0, 0, fit(ctx, "ALMOST -8%", 190, 960), C["red"], 1, HEAD, True, "center", outline=20, ocol=C["ink"])
    ctx.restore()
    ctx.save(); ctx.translate(540, 740); ctx.rotate(-0.03); ctx.scale(s_, s_)
    text(ctx, "SELL THE BUBBLE?", 0, 0, 118, GOLD, 1, HEAD, True, "center", outline=14, ocol=C["ink"])
    ctx.restore()
    if show_tag and tl >= 0.8:
        tag(ctx, 540, 870, "FRI DEC 4 · AI STOCKS SLIDE", C["cream"], back(prog(tl, 0.8, 0.3)), 34, -0.03)


def s_hook(ctx, t, s0, s1):
    hook_draw(ctx, t, t)
    rocco(ctx, t, "party", lambda e: "shock" if e != "talk" else e, prop=prop_bubble)


def s_loop(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.03 + (t - s0) * 0.05, False)
    rocco(ctx, t, "party", lambda e: "shock", prop=prop_bubble)


def hud(ctx, t):
    a = ease(prog(t, SC["guess"], 0.4))
    if a <= 0:
        return
    rv = t >= T["rev2"]
    tag(ctx, 160, 66, "CASE #79", C["cream"], a, 26, -0.03)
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


R0_79 = 0
XE79a = di("2010-12-31")


def s_guess(ctx, t, s0, s1):
    bg_fill(ctx, (0x18, 0x10, 0x2C), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 5, 0.4)
    sh = ease(prog(t, T["Circle"] - 0.15, 0.35))
    ctx.save(); ctx.translate(W / 2, 420 - 70 * sh); ctx.scale(1 - 0.45 * sh, 1 - 0.45 * sh); ctx.translate(-W / 2, -420)
    ab_cards3(ctx, t, T["Sell8"] - 0.1, T["Or"] - 0.2, "SELL THE HYPE", "JUST HOLD", 420, T["B"] + 0.3)
    ctx.restore()
    q2 = back(prog(t, T["Circle"] - 0.1, 0.35))
    if q2 > 0:
        ctx.save(); ctx.translate(540, 520); ctx.scale(max(q2 * 0.95, 1e-3), max(q2 * 0.95, 1e-3))
        evidence76(ctx, 0, 0, t, 1, "ONE DECEMBER SALE", "SOLD: DEC ??, 20??"); ctx.restore()
    rc = ease(prog(t, T["B"] - 0.2, 0.4))
    if rc > 0:
        up = race_idx(t, [(T["B"], R0_79 + 20), (s1 - 0.2, di("2007-06-29"))])
        ctx.save(); ctx.translate(0, (1 - rc) * 300 + 60)
        race79(ctx, t, up, R0_79, XE79a, a=rc, years=(2006, 2008, 2010), curtain=di("2007-07-31"))
        ctx.restore()
    sticker(ctx, t, T["B"] + 0.1, T["B"] + 2.2, "guess", y=1085)
    bunting(ctx, "YOUR GUESS", t, s0, [GOLD, C["ink"], BCOL, C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if (e != "talk" and t > T["B"]) else e, prop=prop_magnifier if t > T["Circle"] else None)


RI0 = di("2011-10-03"); RI1 = di("2012-07-31"); RS = di("2012-03-14"); RB = di("2012-06-04")


def s_rule(ctx, t, s0, s1):
    bg_fill(ctx, (0x12, 0x14, 0x2A), (0x03, 0x03, 0x0A))
    stars(ctx, t, 30, 180, 1150, 9, 0.4)
    box = (140, 560, 800, 340)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 70, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    sma = SMA79; px_ = RAWC
    vmin = 0.97 * min(sma[RI0:RI1].min(), px_[RI0:RI1].min()); vmax = 1.04 * max(1.1 * sma[RI0:RI1].max(), px_[RI0:RI1].max())
    up = race_idx(t, [(s0 + 0.05, RI0 + 5), (T["sell34"], RS + 1), (T["line42"], RB + 1), (s1, RI1)])
    xs, ys = series_xy(sma, RI0, RI1, RI1, box, vmin, vmax, 1); dline(ctx, xs, ys, HCOL, 5)
    xs, ys = series_xy(sma * 1.10, RI0, RI1, RI1, box, vmin, vmax, 1); dline(ctx, xs, ys, C["red"], 4, 0.9, (10, 10))
    text(ctx, "200-DAY AVERAGE", bx + bw - 10, ys[-1] + 150, 24, HCOL, 1, MONO, True, "right")
    if t > T["ten28"] - 0.1:
        tag(ctx, bx + 190, by + 30, "+10% LINE", C["red"], back(prog(t, T["ten28"] - 0.1, 0.3)), 26, -0.03, C["white"])
    xs, ys = series_xy(px_, RI0, RI1, up, box, vmin, vmax, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    for i, lab, col, tt in ((RS, "SELL", C["red"], T["sell34"]), (RB, "BUY BACK", GRNC, T["Back35"])):
        if up >= i and t > tt - 0.15:
            sx = sx_of(i, RI0, RI1, box); sy = by + bh - (px_[i] - vmin) / (vmax - vmin) * bh
            ctx.new_path(); ctx.arc(sx, sy, 14, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col)); ctx.fill()
            text(ctx, lab, sx, sy + (-28 if lab == "SELL" else 52), 24, col, 1, MONO, True, "center", outline=4, ocol=C["ink"])
    if t > T["sell34"] - 0.15:
        tag(ctx, 540, 1020, "10% ABOVE THE 200-DAY = SELL", C["red"], back(prog(t, T["sell34"] - 0.15, 0.3)), 40, -0.02, C["white"])
    if t > T["Back35"] - 0.15:
        tag(ctx, 540, 1110, "BACK TO THE LINE = BUY", GRNC, back(prog(t, T["Back35"] - 0.15, 0.3)), 40, 0.02, C["ink"])
    tag(ctx, 540, 460, "THE RULE · REAL EXAMPLE 2012", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    bunting(ctx, "THE RULE", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "doctor", lambda e: "smug" if e != "talk" else e)


def s_crash(ctx, t, s0, s1):
    rain_bg(ctx, t)
    up = race_idx(t, [(s0 + 0.05, R0_79 + 30), (T["Then50"], di("2007-12-31")), (T["crash62"] + 0.3, I_LOW79), (s1, I_LOW79 + 30)])
    race79(ctx, t, up, R0_79, XE79a, years=(2006, 2008, 2010), curtain=I_LOW79 + 60)
    tag(ctx, 540, 470, "$10,000 · FROM OCT 2005", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 38, -0.03)
    if t > T["No54"] - 0.12:
        pk = back(prog(t, T["No54"] - 0.12, 0.35))
        ctx.save(); ctx.translate(540, 1080); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, BCOL, 1, 22, border=C["ink"])
        s_ = "2008: NO ALARM. NO SELL."
        text(ctx, s_, 0, 22, fit(ctx, s_, 62, 780), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "2008", t, s0, [C["red"], C["ink"], CASHC79, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "fire", lambda e: "sad" if (e != "talk" and t > T["rides"]) else e)


def tile79(ctx, cx, cy, k, state, a=1.0):
    r = ROWS79[k]
    yr = r["s"][:4]
    if state == 0:
        card(ctx, cx - 140, cy - 68, 280, 136, (0x2A, 0x2E, 0x3A), a, 14, border=C["grey"])
        text(ctx, f"SOLD {yr}", cx, cy - 14, 30, C["white"], a, MONO, True, "center")
        text(ctx, "BUYBACK: ?", cx, cy + 36, 30, C["grey"], a, MONO, True, "center")
        return
    cheap = r["adj"] < 0
    col = GRNC if cheap else C["red"]
    card(ctx, cx - 140, cy - 68, 280, 136, col, a, 14, border=C["ink"])
    text(ctx, f"SOLD {yr}", cx, cy - 18, 30, C["ink"], a, MONO, True, "center")
    if cheap:
        s_ = f"CHEAPER {r['adj'] * 100:.1f}%" if abs(r['adj']) < 0.01 else f"CHEAPER {r['adj'] * 100:.0f}%"
    else:
        s_ = f"+{r['adj'] * 100:.0f}% · {r['months']:.0f} MO"
    text(ctx, s_, cx, cy + 36, fit(ctx, s_, 40, 250), C["ink"] if cheap else C["white"], a, HEAD, True, "center")


def s_odd(ctx, t, s0, s1):
    grid_bg(ctx, (0x1A, 0x12, 0x2E), (0x05, 0x03, 0x0A))
    tag(ctx, 540, 470, "HIS 8 BUYBACKS", C["cream"], back(prog(t, s0 + 0.05, 0.3)), 40, -0.03)
    cheap = [k for k in range(8) if ROWS79[k]["adj"] < 0]; dear = [k for k in range(8) if ROWS79[k]["adj"] >= 0]
    for k in range(9):
        cx = 210 + (k % 3) * 330; cy = 610 + (k // 3) * 160
        if k == 8:
            card(ctx, cx - 140, cy - 68, 280, 136, (0x05, 0x05, 0x05), 1, 14, border=GOLD)
            text(ctx, "SOLD 20??", cx, cy - 14, 30, GOLD, 1, MONO, True, "center")
            text(ctx, "CLASSIFIED", cx, cy + 36, 30, C["grey"], 1, MONO, True, "center")
            continue
        st = 0
        if k in cheap and t > T["five68"] + 0.12 * cheap.index(k):
            st = 1
        if k in dear and t > T["Twice"] - 0.1 + 0.15 * dear.index(k):
            st = 1
        pk = 1.0
        if st:
            tt = (T["five68"] + 0.12 * cheap.index(k)) if k in cheap else (T["Twice"] - 0.1 + 0.15 * dear.index(k))
            pk = 0.85 + 0.15 * back(prog(t, tt, 0.3))
        ctx.save(); ctx.translate(cx, cy); ctx.scale(pk, pk); ctx.translate(-cx, -cy)
        tile79(ctx, cx, cy, k, st); ctx.restore()
    if t > T["cheaper"] - 0.1:
        tag(ctx, 540, 1110, f"{len(cheap)} OF 8 BOUGHT BACK CHEAPER", GRNC, back(prog(t, T["cheaper"] - 0.1, 0.3)), 38, -0.02, C["ink"])
    bunting(ctx, "THE ODD PART", t, s0, [GRNC, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "grad", lambda e: ("smug" if t < T["Twice"] else "shock") if e != "talk" else e)


def ai_chip(ctx, cx, cy, s, t, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.rotate(0.05 * math.sin(t * 3))
    for k in range(5):
        for sgn in (-1, 1):
            rect(ctx, -80 + k * 36, sgn * 95 - (12 if sgn < 0 else 0), 16, 24, GOLD, a)
            rect(ctx, sgn * 95 - (12 if sgn < 0 else 0), -80 + k * 36, 24, 16, GOLD, a)
    card(ctx, -95, -95, 190, 190, (0x16, 0x1A, 0x22), a, 18, border=GOLD)
    text(ctx, "AI", 0, 30, 90, GRNC, a, HEAD, True, "center", outline=6, ocol=C["ink"])
    ctx.restore()


def s_remember(ctx, t, s0, s1):
    bg_fill(ctx, (0x2A, 0x10, 0x10), (0x08, 0x02, 0x02))
    stars(ctx, t, 40, 160, 1200, 7, 0.6)
    if t < T["Dec90"] - 0.15:
        big_title(ctx, "THAT", W / 2, 600, 150, C["white"], back(prog(t, s0 + 0.03, 0.35)), 980, -0.02, 14)
        big_title(ctx, "DECEMBER SALE...", W / 2, 790, 150, GOLD, back(prog(t, T["Dec88"] - 0.1, 0.35)), 980, 0.02, 14)
    else:
        q = back(prog(t, T["Dec90"] - 0.15, 0.35))
        cal_page74(ctx, 360, 720, 1.0 * q + 1e-3, "DECEMBER", "20", "2023", 1, -0.05)
        if t > T["AI93"] - 0.15:
            qa = back(prog(t, T["AI93"] - 0.15, 0.35))
            god_rays(ctx, 790, 640, t, 0.10 * qa, GRNC, 10, 300)
            ai_chip(ctx, 790, 640, 1.0 * qa + 1e-3, t)
            if t > T["soaring"] - 0.1:
                tag(ctx, 790, 820, "SOARING", GRNC, back(prog(t, T["soaring"] - 0.1, 0.3)), 36, 0.03, C["ink"])
        if t > T["sells98"] - 0.1:
            stamp_box(ctx, ["SOLD"], 380, 560, T["sells98"] - 0.1, t, C["red"], 300, 80, 0.12)
    bunting(ctx, "THE CLUE", t, s0, [GOLD, C["ink"], C["red"], C["cream"]])
    hud(ctx, t)
    rocco(ctx, t, "detective", lambda e: "shock" if e != "talk" else e, prop=prop_magnifier)


ZN0 = di("2023-09-01"); ZN1 = N - 1


def s_never(ctx, t, s0, s1):
    bg_fill(ctx, (0x22, 0x18, 0x06), (0x07, 0x05, 0x01))
    box = (140, 580, 800, 360)
    bx, by, bw, bh = box
    card(ctx, bx - 20, by - 20, bw + 40, bh + 80, (0x0C, 0x10, 0x1C), 0.92, 16, border=C["grey"])
    sma = SMA79; px_ = RAWC
    vmin = 0.95 * min(sma[ZN0:].min(), px_[ZN0:].min()); vmax = 1.04 * px_[ZN0:].max()
    up = race_idx(t, [(s0 + 0.05, I_LAST79 + 3), (s0 + 1.5, I_LAST79 + 60), (T["Not109"], N - 60), (s1, N - 1)])
    up = max(ZN0 + 2, min(up, N - 1))
    xs, ys = series_xy(sma, ZN0, ZN1, up, box, vmin, vmax, 1); dline(ctx, xs, ys, HCOL, 5)
    xs, ys = series_xy(px_, ZN0, ZN1, up, box, vmin, vmax, 1); poly(ctx, xs, ys, C["white"], 6, 1, glow=True)
    i = I_LAST79; sx = sx_of(i, ZN0, ZN1, box); sy = by + bh - (px_[i] - vmin) / (vmax - vmin) * bh
    bubble(ctx, sx, sy, 22, t, 1, None)
    text(ctx, "SOLD", sx, sy - 34, 26, C["red"], 1, MONO, True, "center", outline=4, ocol=C["ink"])
    xb = sx_of(i, ZN0, ZN1, box); xe_ = sx_of(up, ZN0, ZN1, box)
    rect(ctx, xb, by, max(2, xe_ - xb), bh, CASHC79, 0.12)
    text(ctx, "200-DAY LINE", bx + bw - 10, by + bh - 16, 24, HCOL, 1, MONO, True, "right")
    for lab, d in (("2024", "2024-01-02"), ("JUL", "2024-07-01"), ("DEC", "2024-12-02")):
        text(ctx, lab, sx_of(di(d), ZN0, ZN1, box), by + bh + 44, 24, C["white"], 0.75, MONO, True, "center")
    days = int((DATES[up] - DATES[I_LAST79]).days)
    tag(ctx, 540, 480, f"WAITING FOR THE LINE: {max(days, 0)} DAYS", GOLD, 1, 38, -0.03, C["ink"])
    if t > T["Not109"] - 0.15:
        pk = back(prog(t, T["Not109"] - 0.15, 0.35))
        ctx.save(); ctx.translate(540, 1100); ctx.rotate(0.02); ctx.scale(max(pk, 1e-3), max(pk, 1e-3))
        card(ctx, -420, -58, 840, 116, HCOL, 1, 22, border=C["ink"])
        s_ = f"SPY PRICE SINCE HIS SALE: +{_R['after_last_raw'] * 100:.0f}%"
        text(ctx, s_, 0, 20, fit(ctx, s_, 54, 790), C["ink"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "STILL WAITING", t, s0, [GOLD, C["ink"], HCOL, C["grey"]])
    hud(ctx, t)
    rocco(ctx, t, "night", lambda e: "sad" if e != "talk" else e)


def footnote(ctx, t, y=1015):
    if t >= T["rev2"] + 0.4:
        a = back(prog(t, T["rev2"] + 0.4, 0.35))
        ctx.save(); ctx.translate(540, y); ctx.scale(max(a, 1e-3), max(a, 1e-3))
        card(ctx, -480, -42, 960, 84, (0x05, 0x05, 0x05), 0.92, 14, shadow=False, border=BCOL)
        v = _R["var"]
        s_ = f"OTHER LINES: +8% {money(v['0.08'])} · +15% {money(v['0.15'])} · +20% {money(v['0.2'])} · NEVER AHEAD"
        text(ctx, s_, 0, 14, fit(ctx, s_, 30, 910, MONO), C["white"], 1, MONO, True, "center")
        ctx.restore()


def s_score(ctx, t, s0, s1):
    stadium(ctx, t)
    text(ctx, "$10,000 · SPY OCT 2005 - 2024 · 0.05% A SIDE", W / 2, 400, 30, GOLD, 1, MONO, True, "center", outline=6, ocol=C["ink"])
    redacted_counter(ctx, 90, 460, 900, 200, "BUBBLE SELLER", money(B_V), BCOL, T["rev1"], t)
    redacted_counter(ctx, 90, 690, 900, 200, "JUST HOLDS SPY", money(BH_V), HCOL, T["rev2"], t)
    footnote(ctx, t, 960)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1110)
    bunting(ctx, "THE SCORE", t, s0)
    hud(ctx, t)
    rocco(ctx, t, "crown", lambda e: "shock" if (e != "talk" and t > T["rev1"]) else e, prop=prop_coin)


def s_verdict(ctx, t, s0, s1):
    hook_draw(ctx, t, 0.3, False)
    rect(ctx, 0, 0, W, H, (0x02, 0x03, 0x0A), 0.9)
    stamp_box(ctx, ["SELLING: EASY."], W / 2, 470, T["Selling"] - 0.1, t, STAMP_OR, 760, 80, -0.05)
    if t > T["bigv"] - 0.1:
        stamp_box(ctx, ["GETTING BACK IN: HARD."], W / 2, 690, T["bigv"] - 0.1, t, C["red"], 920, 68, 0.04)
    footnote(ctx, t, 830)
    sticker(ctx, t, T["rev2"] + 0.35, END + 0.05, "right", y=1100)
    fb = back(prog(t, T["money"] + 0.3, 0.35))
    if fb > 0:
        pulse = 1 + 0.04 * math.sin(t * 8)
        ctx.save(); ctx.translate(W / 2, 960); ctx.scale(max(fb * pulse, 1e-3), max(fb * pulse, 1e-3))
        card(ctx, -300, -42, 600, 84, C["red"], 1, 42)
        text(ctx, "FOLLOW for case #80", 0, 15, 42, C["white"], 1, HEAD, True, "center")
        ctx.restore()
    bunting(ctx, "VERDICT", t, s0, [C["green"], C["white"], GOLD, C["red"]])
    hud(ctx, t)
    rocco(ctx, t, "tophat", lambda e: "smug" if e != "talk" else e)


SCENE_FN = {"hook": s_hook, "guess": s_guess, "rule": s_rule, "crash": s_crash, "odd": s_odd, "remember": s_remember,
            "never": s_never, "score": s_score, "verdict": s_verdict, "loop": s_loop}
