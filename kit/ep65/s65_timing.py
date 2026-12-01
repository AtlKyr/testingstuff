SCENES = [
    (0.0, "hook"), (T["Follow"] - 0.12, "guess"), (T["The26"] - 0.12, "legend"), (T["Most"] - 0.12, "wins"), (T["Then"] - 0.12, "oct08"),
    (T["Christmas"] - 0.12, "xmas18"), (T["Tw72"] - 0.12, "y2022"), (T["Now"] - 0.12, "remember"), (T["His"] - 0.12, "twin"),
    (T["Tw107"] - 0.15, "score"), (T["Verd"] - 0.12, "verdict"), (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["bleed"] = SC["wins"]


def hop(t, tt, h=130, d=0.5):
    hp = prog(t, tt, d)
    return math.sin(math.pi * hp) * h if 0 < hp < 1 else 0.0


def idle(u):
    return abs(math.sin(u * 2.4)) * 16


def hook_motion(tl):
    px = 24; x = 330 + math.sin(tl * 1.6) * 40; y = 1380
    lift = idle(tl) + (hop(tl, -0.2, 70, 0.45) + hop(tl, 0.55, 60) + hop(tl, 2.6, 60) if tl < 3.2 else 0)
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
        x, flip, moving = R_(); lift += hop(t, T["A"], 40) + hop(t, T["B"], 40) + hop(t, T["half"], 40)
    elif name == "legend":
        x, flip, moving = L_(); lift += hop(t, T["new"], 40) + hop(t, T["full36"], 40)
    elif name == "wins":
        x = 40 + (math.sin(u * 1.6) * 0.5 + 0.5) * 560; moving = True; flip = math.cos(u * 1.6) < 0; y = 1410; lift = 0
    elif name == "oct08":
        x, flip, moving = R_(); lift += hop(t, T["fourteen"], 40)
    elif name == "xmas18":
        x, flip, moving = L_(); lift += hop(t, T["ten"], 40)
    elif name == "y2022":
        x, flip, moving = R_(); lift += hop(t, T["bites"], 30)
    elif name == "remember":
        x, flip, moving = L_(); lift += hop(t, T["half81"], 40)
    elif name == "twin":
        x, flip, moving = R_(); lift += hop(t, T["opposite"], 40) + hop(t, T["sky"], 30)
    elif name == "score":
        x, flip, moving = L_(); y = 1380; lift += hop(t, T["rev1"], 30) + hop(t, T["rev3"], 30)
    elif name == "verdict":
        x, flip, moving = R_(); lift += hop(t, T["Verd"], 80) + hop(t, T["bigv"], 100, 0.55)
    return x, y, px, flip, moving, lift
