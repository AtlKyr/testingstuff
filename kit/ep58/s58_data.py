AUDIO = "final_mix_58.wav"
_R = json.load(open("results58.json"))
_c = pd.read_csv("sim58.csv", index_col=0, parse_dates=True)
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
# ---- #58: skip the month after a -3.7% month (S&P November 2026 so far -3.73%)
CL_V = _R["final"]; BH_V = _R["bh"]
Q_TR = _R["trades"]
Q_SELL = [di(x["d"]) for x in Q_TR if x["k"] == "S"]; Q_BUYS = [di(x["d"]) for x in Q_TR if x["k"] == "B"]
BADM = [(m, r, nx) for m, r, nx in _R["nxt"]]          # the 31 bad months and the next month's %
Q_S20, Q_B20 = di("2020-03-02"), di("2020-05-01"); Q_S08, Q_B08 = di("2008-10-01"), di("2008-11-03")
Q_LASTUP = di("2020-04-07"); Q_LEAD0, Q_LEAD1 = di("2008-02-04"), di("2019-01-17")
_m = pd.read_csv("../spy.csv", index_col=0, parse_dates=True)["Adj Close"].resample("ME").last().pct_change()
APR20 = float(_m.loc["2020-04-30"]); MAR20 = float(_m.loc["2020-03-31"]); FEB20 = float(_m.loc["2020-02-29"]); OCT08 = float(_m.loc["2008-10-31"])
# spoken / shown numbers asserted against the backtest before TTS
assert _R["n_bad"] == 31 and _R["up_next"] == 16 and _R["n_next"] == 31 and len(BADM) == 31
assert round(CL_V, -2) == 53900 and round(BH_V, -2) == 70200
assert _R["top_skips"][0][0] == "2020-04" and abs(APR20 - _m.max()) < 1e-12 and round(APR20 * 100, 1) == 12.7
assert FEB20 <= -0.037 and MAR20 <= -0.037 and OCT08 <= -0.037 and round(OCT08 * 100, 1) == -16.5
_r = (pd.Series(SV, index=DATES) / pd.Series(HV, index=DATES))
assert (_r.loc["2008-10-01":"2019-01-16"] >= 1).all() and _r.loc["2020-04-08":].max() < 1 and _r.loc["2020-04-07"] >= 1


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Thirty-one'), (8, 'Skip'), (12, 'A?'), (14, 'stay'), (16, 'B?'), (17, "November's"), (21, 'seven'), (25, 'worst'), (29, 'eight.'),
      (30, 'Watch'), (32, 'spring'), (34, 'The'), (35, 'rule:'), (40, 'bad,'), (41, 'sell,'), (42, 'sit'), (46, 'buy'), (48, 'Two'),
      (54, 'October'), (55, 'crash,'), (57, 'stays'), (61, 'decade.'), (62, 'After'), (64, 'thirty-one'), (69, 'rose'), (71, 'sixteen'),
      (73, 'A'), (74, 'coin'), (75, 'flip.'), (76, 'Now,'), (78, 'spring'), (80, 'February'), (83, 'ugly.'), (85, 'skips'), (86, 'March,'),
      (87, 'dodging'), (89, 'crash.'), (90, 'March'), (92, 'ugly'), (96, 'skips'), (97, 'April.'), (98, 'April'), (101, 'best'),
      (106, 'He'), (107, 'watched'), (109, 'cash.'), (110, 'Never'), (113, 'Twenty'), (117, 'skipper:'), (118, 'fifty-three'),
      (122, 'Just'), (124, 'seventy'), (128, 'A'), (129, 'bad'), (132, 'nothing'), (135, 'next.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Thirty=wi(0), Skip=wi(8), A=wi(12), stay=wi(14), B=wi(16), Nov=wi(17), seven=wi(21), worst=wi(25), eight=wi(29),
         Watch=wi(30), spring=wi(32), The=wi(34), rule=wi(35), bad=wi(40), sell=wi(41), sit=wi(42), buy=wi(46), Two=wi(48),
         October=wi(54), crash=wi(55), stays=wi(57), decade=wi(61), After=wi(62), t31=wi(64), rose=wi(69), sixteen=wi(71),
         Acoin=wi(73), coin=wi(74), flip=wi(75), Now=wi(76), spring2=wi(78), February=wi(80), ugly=wi(83), skips1=wi(85), March=wi(86),
         dodging=wi(87), crash2=wi(89), March2=wi(90), ugly2=wi(92), skips2=wi(96), April=wi(97), April2=wi(98), best=wi(101),
         He=wi(106), watched=wi(107), cash=wi(109), Never=wi(110), Tw113=wi(113), skipper=wi(117), f53=wi(118), Just=wi(122),
         seventy=wi(124), Verd=wi(128), bad2=wi(129), nothing=wi(132), next_=wi(135))
T["rev1"] = T["f53"] + 0.1
T["rev2"] = T["seventy"] + 0.1
T["follow"] = END + 0.1
T["big"] = T["nothing"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw113"]
for _k in ("Two", "threefifty", "four", "fiftyfour", "Worth", "October", "Circle", "Oct2", "Oct3", "front", "last", "never",
           "dodging", "Covid", "lose", "Up", "down", "up2", "sixtytwo", "ahead2", "bottom", "choppy", "sixteenth", "It2", "forty",
           "buy", "sell", "rule", "In", "Trade", "It", "Two0", "fifty", "trades", "One", "famous", "Follow", "just", "Watch",
           "smoothest", "Parabolic", "dots", "inn", "When", "flip", "out", "Two8", "eight", "f1", "f2", "f3", "It46", "falls",
           "hard", "cost", "drop", "bounce", "Three", "smooth", "Tw21", "y21", "climbs", "twentynine", "straight", "The94",
           "sixteen", "anyway", "It100", "two", "bill", "twelve", "seventeen", "Round", "Selling", "seventy2", "upside", "two0",
           "ignore", "allclear", "Short", "long0", "Flip", "buyr", "Wall", "recess0", "Twenty", "ten", "six", "rings", "s1", "b1",
           "s2", "b2", "Ten", "And", "recess1", "Tw22", "sells22", "sits", "The76", "allclear2", "June", "curve", "flips", "buys",
           "Four", "top", "It105", "rides", "f55", "Same", "Tw117", "alarm2", "f41", "Holder", "recess2", "Wrong", "money"):
    T.setdefault(_k, 0.0)
