AUDIO = "final_mix_61.wav"
_R = json.load(open("results61.json"))
_c = pd.read_csv("sim61.csv", index_col=0, parse_dates=True)
_a = pd.read_csv("../spy.csv", index_col=0, parse_dates=True)
_s = _a.loc[_c.index[0]:]
DATES = _c.index
N = len(DATES)
HV = _c["bh"].values; SV = _c["eq"].values; NF = HV; FE = SV
INN = _c["IN"].values.astype(bool)
_f = (_s["Adj Close"] / _s["Close"]).values
OP = _s["Open"].values * _f; CL = _s["Adj Close"].values; RAWC = _s["Close"].values; RAWO = _s["Open"].values
HI = _s["High"].values * _f; LO = _s["Low"].values * _f
BMID = BLO = BUP = CL
S0 = 0
CL_V = _R["A"]; MS_V = CL_V; BH_V = _R["bh"]; BB_V = MS_V
HOLD_V = BH_V; RULE_V = MS_V; ONE_V = BH_V; TWO_V = MS_V; REIN_V = BH_V; POCK_V = MS_V
SELLS = []; BUYS = []; ZONES = []
SARV = CL; UPV = np.ones(N, bool)


def di(d):
    return int(min(N - 1, np.searchsorted(DATES, pd.Timestamp(d))))


YR = {}
REC = np.maximum.accumulate(RAWC)
RW = [dict(a_end=0, b_end=0)] * 4; RA = RB = RL = RS = [0, 0, 0, 0]
E_I = np.array([], int); E_PX = []; E_BI = []; E_BPX = []; E_HI = np.array([], bool)
PTR = []; P_B = []; P_S = []; P_HI = []
MS_SI = []; MS_BI = []; MS_LV = []; MTR = []; MS_HIGHER = []
TOPC = CL; BOTC = CL; CTR = []; TB_I = []; TS_I = []; CWIN = []
TRD = []; TWIN = []
VAR = {"21": 0, "126": 0}
I_LEAD = di("2008-11-20"); I_S918 = di("2008-09-18"); I_B919 = di("2008-09-19"); RAW_JUMP = 0.0
I_F20 = di("2020-02-03"); I_E20 = di("2020-12-31"); RAW20 = 0.0
# ---- defaults needed by older module-level code in the chained scene file (#57 data tail)
Q_TR = []; Q_SELL = []; Q_BUYS = []
Q_S22 = Q_B24 = Q_B07 = Q_TOP = 1; Q_LOW09 = di("2009-03-09"); Q_RAW22 = 0.0
SPREAD = np.zeros(N)
CHK_D = "2008-12-19"; I_LOW = di("2009-03-09")
M50 = CL; M200 = CL
# ---- #61: turn of the month (Twin A = last day + first 3 days; Twin B = every other day; close-to-close)
BH_V = _R["B"]; CL_V = _R["A"]; ALL_V = _R["bh"]
HV = _c["bh"].values; SV = _c["eq"].values; INN = np.ones(N, bool)
Q_L12 = di("2012-12-31"); Q_L13 = di("2013-09-06"); Q_E08 = di("2008-12-31"); Q_S13 = di("2013-01-02"); Q_E13 = di("2013-12-31")
YR61 = _R["yret"]
assert str(DATES[0].date()) == "2005-01-03" and round(CL_V, -2) == 11900 and round(BH_V, -2) == 36800
assert round(_R["days_month"] - 4) == 17 and _R["A08"] > _R["B08"] and _R["A12"] > _R["B12"] and _R["last_A_lead"] == "2013-09-06"
assert YR61["2013"][2] > 0.30 and round(YR61["2013"][0] * 100) == 3 and YR61["2013"][1] > 0.5 * YR61["2013"][2]
assert abs((7297.49 / 6910.39 - 1) * 100 - 5.6) < 0.01


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Up'), (5, 'Buy'), (7, 'month-end?'), (8, 'Four'), (9, 'magic'), (11, 'A?'), (12, 'Or'), (15, 'seventeen,'), (16, 'B?'),
      (17, 'One'), (18, 'year'), (19, 'flips'), (23, "It's"), (27, 'calendar'), (30, 'turn'), (33, 'month.'), (34, 'Twin'), (41, 'last'),
      (45, 'first'), (46, 'three'), (51, 'Twin'), (54, 'every'), (57, 'Same'), (59, 'Two'), (61, 'eight'), (62, 'hits'), (65, 'Twin'),
      (67, 'drops'), (71, 'leads.'), (72, 'At'), (78, 'twelve,'), (80, 'still'), (83, 'The'), (84, 'trick'), (86, 'real.'), (87, 'Now,'),
      (90, 'one'), (91, 'year.'), (92, 'Two'), (94, 'thirteen.'), (95, 'The'), (97, 'soars'), (99, 'thirty'), (101, 'Twin'), (104, 'most'),
      (107, 'Twin'), (110, 'three'), (112, 'He'), (113, 'never'), (116, 'Twenty'), (119, 'Twin'), (121, 'eleven'), (125, 'Twin'),
      (127, 'thirty-six'), (131, 'Four'), (134, 'The'), (135, 'magic'), (136, 'ran')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Up=wi(0), Buy=wi(5), monthend=wi(7), Four=wi(8), magic=wi(9), A=wi(11), Or=wi(12), seventeen=wi(15), B=wi(16), One=wi(17),
         year=wi(18), flips=wi(19), Its=wi(23), calendar=wi(27), turn=wi(30), month=wi(33), TwinA=wi(34), last=wi(41), first=wi(45),
         three=wi(46), TwinB=wi(51), every=wi(54), Same=wi(57), Two=wi(59), eight=wi(61), hits=wi(62), Twin65=wi(65), drops=wi(67),
         leads=wi(71), At=wi(72), twelve=wi(78), still=wi(80), The83=wi(83), trick=wi(84), real=wi(86), Now=wi(87), one90=wi(90),
         year91=wi(91), Two92=wi(92), thirteen=wi(94), The95=wi(95), soars=wi(97), thirty=wi(99), Twin101=wi(101), most=wi(104),
         Twin107=wi(107), three110=wi(110), He=wi(112), never=wi(113), Tw116=wi(116), TwA2=wi(119), eleven=wi(121), TwB2=wi(125),
         s36=wi(127), Verd=wi(131), The134=wi(134), magic2=wi(135), ran=wi(136))
T["rev1"] = T["eleven"] + 0.1
T["rev2"] = T["s36"] + 0.1
T["follow"] = END + 0.1
T["big"] = T["The134"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw116"]
for _k in ("Two", "threefifty", "four", "fiftyfour", "Worth", "October", "Circle", "Oct2", "Oct3", "front", "last", "never",
           "dodging", "Covid", "lose", "Up", "down", "up2", "sixtytwo", "ahead2", "bottom", "choppy", "sixteenth", "It2", "forty",
           "buy", "sell", "rule", "In", "Trade", "It", "Two0", "fifty", "trades", "One", "famous", "Follow", "just", "Watch",
           "smoothest", "Parabolic", "dots", "inn", "When", "flip", "out", "Two8", "eight", "f1", "f2", "f3", "It46", "falls",
           "hard", "cost", "drop", "bounce", "Three", "smooth", "Tw21", "y21", "climbs", "twentynine", "straight", "The94",
           "sixteen", "anyway", "It100", "two", "bill", "twelve", "seventeen", "Round", "Selling", "seventy2", "upside", "two0",
           "ignore", "allclear", "Short", "long0", "Flip", "buyr", "Wall", "recess0", "Twenty", "ten", "six", "rings", "s1", "b1",
           "s2", "b2", "Ten", "And", "recess1", "Tw22", "sells22", "sits", "The76", "allclear2", "June", "curve", "flips", "buys",
           "Four", "top", "It105", "rides", "f55", "Same", "Tw117", "alarm2", "f41", "Holder", "recess2", "Wrong", "money",
           "Skip", "stay", "Nov", "seven", "worst", "spring", "bad", "sit", "crash", "stays", "decade", "After", "t31", "rose",
           "Acoin", "coin", "spring2", "February", "ugly", "skips1", "March", "crash2", "March2", "ugly2", "skips2", "April",
           "April2", "best", "watched", "cash", "Tw113", "skipper", "f53", "Just", "bad2", "nothing", "next_",
           "A0", "f153", "Trust", "Aug0", "green", "swallows", "red", "Traders", "bullish", "The37", "nine", "Most", "Tw61", "t138",
           "He", "fewer", "Aug1", "Friday", "Monday", "Next", "sells", "free", "account", "peaked", "Tw114", "Candle", "Then"):
    T.setdefault(_k, 0.0)
SCENES = [
    (0.0, "hook"), (T["Four"] - 0.12, "guess"), (T["Its"] - 0.12, "trick"), (T["TwinA"] - 0.12, "rule"), (T["Two"] - 0.12, "y2008"),
    (T["At"] - 0.12, "lead"), (T["Now"] - 0.12, "remember"), (T["Two92"] - 0.12, "y2013"), (T["He"] - 0.12, "never"),
    (T["Tw116"] - 0.15, "score"), (T["Verd"] - 0.12, "verdict"), (T["follow"], "loop"),
]
BOUNDS = [s for s, _ in SCENES[1:-1]]
SC = {name: s for s, name in SCENES}
SC["question"] = SC["guess"]; SC["twist"] = SC["remember"]; SC["bleed"] = SC["lead"]
