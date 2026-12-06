SCENES = [
    (0.0, "hook"), (T["Sell8"] - 0.12, "guess"), (T["The20"] - 0.12, "rule"), (T["Ten43"] - 0.12, "crash"),
    (T["And63"] - 0.12, "odd"), (T["Now86"] - 0.12, "remember"), (T["The99"] - 0.12, "never"), (T["Final114"] - 0.15, "score"),
    (T["Selling"] - 0.12, "verdict"), (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["twist2"] = SC["never"]


def hop(t, tt, h=130, d=0.5):
    hp = prog(t, tt, d)
    return math.sin(math.pi * hp) * h if 0 < hp < 1 else 0.0


def idle(u):
    return abs(math.sin(u * 2.4)) * 16


def hook_motion(tl):
    px = 24; x = 330 + math.sin(tl * 1.6) * 40; y = 1430
    lift = idle(tl) + (hop(tl, -0.2, 70, 0.45) + hop(tl, 0.8, 60) + hop(tl, 1.6, 60) if tl < 3.6 else 0)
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
        x, flip, moving = R_(); lift += hop(t, T["A"], 40) + hop(t, T["B"], 40) + hop(t, T["Circle"], 40)
    elif name == "rule":
        x, flip, moving = L_(); lift += hop(t, T["sell34"], 40) + hop(t, T["Back35"], 40)
    elif name == "crash":
        x, flip, moving = R_(); lift += hop(t, T["alarm"], 35)
    elif name == "odd":
        x, flip, moving = L_(); lift += hop(t, T["five68"], 40) + hop(t, T["Twice"], 40)
    elif name == "remember":
        x, flip, moving = R_(); lift += hop(t, T["Dec90"], 40) + hop(t, T["sells98"], 45)
    elif name == "never":
        x = 40 + (math.sin(u * 1.6) * 0.5 + 0.5) * 560; moving = True; flip = math.cos(u * 1.6) < 0; y = 1410; lift = 0
    elif name == "score":
        x, flip, moving = R_(); y = 1380; lift += hop(t, T["rev1"], 30) + hop(t, T["rev2"], 30)
    elif name == "verdict":
        x, flip, moving = L_(); lift += hop(t, T["Selling"], 40) + hop(t, T["bigv"], 45, 0.55)
    return x, y, px, flip, moving, lift
