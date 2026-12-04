SCENES = [
    (0.0, "hook"), (T["Caught"] - 0.12, "guess"), (T["The18"] - 0.12, "promise"), (T["Ten30"] - 0.12, "race"), (T["Two46"] - 0.12, "y2008"),
    (T["The55"] - 0.12, "double"), (T["Then64"] - 0.12, "closing"), (T["Now"] - 0.12, "remember"), (T["For77"] - 0.12, "touch"),
    (T["Then92"] - 0.12, "y2022"), (T["Twenty99"] - 0.15, "score"), (T["The115"] - 0.12, "verdict"), (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["bleed"] = SC["y2008"]


def hop(t, tt, h=130, d=0.5):
    hp = prog(t, tt, d)
    return math.sin(math.pi * hp) * h if 0 < hp < 1 else 0.0


def idle(u):
    return abs(math.sin(u * 2.4)) * 16


def hook_motion(tl):
    px = 24; x = 330 + math.sin(tl * 1.6) * 40; y = 1380
    lift = idle(tl) + (hop(tl, -0.2, 70, 0.45) + hop(tl, 0.75, 60) + hop(tl, 2.3, 60) if tl < 3.6 else 0)
    return x, y, px, False, False, lift


def motion(t):
    name, s0, s1 = scene_at(t)
    u = t - s0
    px, y, flip, moving, lift, x = 19, 1350, False, False, idle(t - s0), 40
    if name == "hook":
        return hook_motion(t)
    if name == "loop":
        return hook_motion(0.03 + (t - s0) * 0.05)
    R_ = lambda: (lerp(1150, 650, ease(prog(u, 0, 0.5))), True, 0 < prog(u, 0, 0.5) < 1)
    L_ = lambda: (lerp(-450, 40, ease(prog(u, 0, 0.5))), False, prog(u, 0, 0.5) < 1)
    if name == "guess":
        x, flip, moving = R_(); lift += hop(t, T["A"], 40) + hop(t, T["B"], 40) + hop(t, T["spring14"], 40)
    elif name == "promise":
        x, flip, moving = L_(); lift += hop(t, T["ten21"], 40) + hop(t, T["doubling"], 40)
    elif name == "race":
        x, flip, moving = R_(); lift += hop(t, T["racing"], 40)
    elif name == "y2008":
        x, flip, moving = L_(); lift += hop(t, T["way"], 40)
    elif name == "double":
        x, flip, moving = R_(); lift += hop(t, T["Nine"], 45) + hop(t, T["not62"], 35)
    elif name == "closing":
        x = 40 + (math.sin(u * 1.8) * 0.5 + 0.5) * 560; moving = True; flip = math.cos(u * 1.8) < 0; y = 1410; lift = 0
    elif name == "remember":
        x, flip, moving = L_(); lift += hop(t, T["spring71"], 40) + hop(t, T["April"], 40)
    elif name == "touch":
        x, flip, moving = R_(); lift += hop(t, T["touches"], 45)
    elif name == "y2022":
        x, flip, moving = L_(); lift += hop(t, T["knocks"], 35)
    elif name == "score":
        x, flip, moving = R_(); y = 1380; lift += hop(t, T["rev1"], 30) + hop(t, T["rev2"], 30)
    elif name == "verdict":
        x, flip, moving = L_(); lift += hop(t, T["kept"], 40) + hop(t, T["bigv"], 45, 0.55)
    return x, y, px, flip, moving, lift
