SCENES = [
    (0.0, "hook"), (T["Sell9"] - 0.12, "guess"), (T["Its"] - 0.12, "sahm"), (T["When36"] - 0.12, "rule"), (T["Two48"] - 0.12, "y2008"),
    (T["Then67"] - 0.12, "quiet"), (T["Now"] - 0.12, "remember"), (T["He88"] - 0.12, "buyback"), (T["Tw103"] - 0.12, "y2024"),
    (T["Buy114"] - 0.15, "score"), (T["Great"] - 0.12, "verdict"), (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["bleed"] = SC["quiet"]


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
        x, flip, moving = R_(); lift += hop(t, T["A"], 40) + hop(t, T["B"], 40) + hop(t, T["alarm17"], 40)
    elif name == "sahm":
        x, flip, moving = L_(); lift += hop(t, T["Sahm"], 40) + hop(t, T["report"], 40)
    elif name == "rule":
        x, flip, moving = R_(); lift += hop(t, T["rings"], 40) + hop(t, T["quiet"], 40)
    elif name == "y2008":
        x, flip, moving = L_(); lift += hop(t, T["May54"], 40) + hop(t, T["twice"], 45)
    elif name == "quiet":
        x = 40 + (math.sin(u * 1.6) * 0.5 + 0.5) * 560; moving = True; flip = math.cos(u * 1.6) < 0; y = 1410; lift = 0
    elif name == "remember":
        x, flip, moving = R_(); lift += hop(t, T["alarm78"], 40) + hop(t, T["seven"], 40)
    elif name == "buyback":
        x, flip, moving = L_(); lift += hop(t, T["f45"], 40) + hop(t, T["Gone"], 35)
    elif name == "y2024":
        x, flip, moving = R_(); lift += hop(t, T["rang106"], 35) + hop(t, T["False_"], 35)
    elif name == "score":
        x, flip, moving = R_(); y = 1380; lift += hop(t, T["rev1"], 30) + hop(t, T["rev2"], 30)
    elif name == "verdict":
        x, flip, moving = L_(); lift += hop(t, T["Great"], 40) + hop(t, T["bigv"], 45, 0.55)
    return x, y, px, flip, moving, lift
