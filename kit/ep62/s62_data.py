AUDIO = "final_mix_62.wav"
_R = json.load(open("results62.json"))
_c = pd.read_csv("sim62.csv", index_col=0, parse_dates=True)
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
CL_V = _R["final"]; MS_V = CL_V; BH_V = _R["bh"]; BB_V = MS_V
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
# ---- #62: calm-before-the-storm seller (VIX close < 12 -> sell next open; VIX close >= 20 -> buy back next open)
CL_V = _R["final"]; BH_V = _R["bh"]; MS_V = CL_V
HV = _c["bh"].values; SV = _c["eq"].values; INN = _c["IN"].values.astype(bool); VIXV = _c["vix"].values
PAIRS62 = _R["pairs"]
Q_S16 = di("2016-12-07"); Q_B18 = di("2018-02-06"); Q_J17 = di("2017-01-03"); Q_D17 = di("2017-12-29")
assert str(DATES[0].date()) == "2005-01-03" and _R["lowdays"] == 553 and round(CL_V, -2) == 53900 and round(BH_V, -2) == 70200
assert round(_R["spy17"] * 100) == 22 and _R["in17"] == 0 and _R["vix17_under12"] > 125
assert sum(1 for p in PAIRS62 if p["adj"] < 0) == 5 and len(PAIRS62) == 12 and max(_R["scan"].values()) < BH_V


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Five'), (2, 'fifty-three'), (3, 'eerily'), (6, 'Sell'), (8, 'calm,'), (9, 'A?'), (10, 'Or'), (11, 'ignore'), (13, 'B?'), (14, 'One'),
      (15, 'sleepy'), (19, 'Traders'), (23, 'warning:'), (24, 'calm'), (27, 'storm.'), (28, 'His'), (32, 'VIX'), (37, 'twelve,'), (39, 'sells.'),
      (40, 'When'), (45, 'twenty,'), (47, 'buys'), (50, 'Sometimes'), (52, 'storm'), (54, 'comes,'), (60, 'cheaper.'), (64, 'smart.'),
      (65, 'Other'), (68, 'calm'), (71, 'going,'), (74, 'pays'), (80, 'Now,'), (83, 'sleepy'), (85, 'Two'), (87, 'seventeen.'), (88, 'Fear'),
      (91, 'twelve'), (93, 'most'), (97, 'He'), (100, 'cash'), (105, 'never'), (107, 'The'), (109, 'climbs'), (110, 'twenty-two'),
      (112, 'without'), (114, 'Twenty'), (117, 'Calm'), (119, 'fifty-three'), (123, 'Just'), (125, 'seventy'), (129, 'The'), (130, 'storm'),
      (133, 'Just'), (137, 'schedule.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Five=wi(0), f53=wi(2), eerily=wi(3), Sell=wi(6), calm8=wi(8), A=wi(9), Or=wi(10), ignore=wi(11), B=wi(13), One=wi(14), sleepy=wi(15),
         Traders=wi(19), warning=wi(23), calm24=wi(24), storm27=wi(27), His=wi(28), VIX=wi(32), twelve=wi(37), sells=wi(39), When=wi(40),
         twenty=wi(45), buys=wi(47), Sometimes=wi(50), storm52=wi(52), comes=wi(54), cheaper=wi(60), smart=wi(64), Other=wi(65), calm68=wi(68),
         going=wi(71), pays=wi(74), Now=wi(80), sleepy2=wi(83), Two=wi(85), seventeen=wi(87), Fear=wi(88), twelve2=wi(91), most=wi(93),
         He=wi(97), cash=wi(100), never=wi(105), The107=wi(107), climbs=wi(109), t22=wi(110), without=wi(112), Tw114=wi(114), Calm=wi(117),
         f53b=wi(119), Just=wi(123), s70=wi(125), Verd=wi(129), storm130=wi(130), Just2=wi(133))
T["rev1"] = T["f53b"] + 0.1
T["rev2"] = T["s70"] + 0.1
T["follow"] = END + 0.1
T["big"] = T["Just2"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw114"]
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
