SCENES = [
    (0.0, "hook"), (T["Follow"] - 0.12, "guess"), (T["Three19"] - 0.12, "rule"), (T["Ten40"] - 0.12, "crash"),
    (T["By63"] - 0.12, "ahead"), (T["Now77"] - 0.12, "remember"), (T["days89"] - 0.12, "bounce"), (T["Then101"] - 0.12, "alarms"),
    (T["Final109"] - 0.15, "score"), (T["The122"] - 0.12, "verdict"), (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["twist2"] = SC["bounce"]; SC["y2008"] = SC["crash"]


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
        x, flip, moving = R_(); lift += hop(t, T["A"], 40) + hop(t, T["B"], 40) + hop(t, T["Watch"], 40)
    elif name == "rule":
        x, flip, moving = L_(); lift += hop(t, T["buy30"], 40) + hop(t, T["sell39"], 40)
    elif name == "crash":
        x, flip, moving = R_(); lift += hop(t, T["crows53"], 40) + hop(t, T["sells55"], 35)
    elif name == "ahead":
        x = 40 + (math.sin(u * 1.6) * 0.5 + 0.5) * 560; moving = True; flip = math.cos(u * 1.6) < 0; y = 1410; lift = 0
    elif name == "remember":
        x, flip, moving = R_(); lift += hop(t, T["June81"], 40) + hop(t, T["sells88"], 45)
    elif name == "bounce":
        x, flip, moving = L_(); lift += hop(t, T["seventeen"], 40) + hop(t, T["higher100"], 40)
    elif name == "alarms":
        x, flip, moving = R_(); lift += hop(t, T["false104"], 40)
    elif name == "score":
        x, flip, moving = R_(); y = 1380; lift += hop(t, T["rev1"], 30) + hop(t, T["rev2"], 30)
    elif name == "verdict":
        x, flip, moving = L_(); lift += hop(t, T["Verd"], 40) + hop(t, T["bigv"], 45, 0.55)
    return x, y, px, flip, moving, lift
