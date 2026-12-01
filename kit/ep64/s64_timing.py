SCENES = [
    (0.0, "hook"), (T["Sell"] - 0.12, "guess"), (T["The19"] - 0.12, "rule"), (T["Tw35"] - 0.12, "y2012"), (T["Tw45"] - 0.12, "y2016"),
    (T["Tw49"] - 0.12, "y2018"), (T["His"] - 0.12, "wash"), (T["Now"] - 0.12, "remember"), (T["Oil75"] - 0.12, "oil08"),
    (T["A83"] - 0.12, "lehman"), (T["He94"] - 0.12, "comeback"), (T["Tw103"] - 0.15, "score"), (T["Verd"] - 0.12, "verdict"),
    (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["bleed"] = SC["wash"]


def hop(t, tt, h=130, d=0.5):
    hp = prog(t, tt, d)
    return math.sin(math.pi * hp) * h if 0 < hp < 1 else 0.0


def idle(u):
    return abs(math.sin(u * 2.4)) * 16


def hook_motion(tl):
    px = 24; x = 330 + math.sin(tl * 1.6) * 40; y = 1380
    lift = idle(tl) + (hop(tl, -0.2, 70, 0.45) + hop(tl, 0.55, 60) + hop(tl, 2.1, 60) if tl < 2.8 else 0)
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
        x, flip, moving = R_(); lift += hop(t, T["A"], 40) + hop(t, T["B"], 40) + hop(t, T["summer"], 40)
    elif name == "rule":
        x, flip, moving = L_(); lift += hop(t, T["sells29"], 40) + hop(t, T["three"], 40)
    elif name == "y2012":
        x, flip, moving = R_(); lift += hop(t, T["higher44"], 40)
    elif name == "y2016":
        x, flip, moving = L_(); lift += hop(t, T["higher47"], 40)
    elif name == "y2018":
        x, flip, moving = R_(); lift += hop(t, T["higher51"], 30)
    elif name == "wash":
        x = 40 + (math.sin(u * 1.6) * 0.5 + 0.5) * 560; moving = True; flip = math.cos(u * 1.6) < 0; y = 1410; lift = 0
    elif name == "remember":
        x, flip, moving = R_(); lift += hop(t, T["summer2"], 40) + hop(t, T["August"], 40)
    elif name == "oil08":
        x, flip, moving = L_(); lift += hop(t, T["sells82"], 40)
    elif name == "lehman":
        x, flip, moving = R_(); lift += hop(t, T["Lehman"], 30)
    elif name == "comeback":
        x, flip, moving = L_(); lift += hop(t, T["back"], 40) + hop(t, T["third"], 40)
    elif name == "score":
        x, flip, moving = L_(); y = 1380; lift += hop(t, T["rev1"], 35) + hop(t, T["rev2"], 35)
    elif name == "verdict":
        x, flip, moving = R_(); lift += hop(t, T["won"], 80) + hop(t, T["bigv"], 100, 0.55)
    return x, y, px, flip, moving, lift
