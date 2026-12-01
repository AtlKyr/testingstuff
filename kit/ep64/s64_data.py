AUDIO = "final_mix_64.wav"
_R = json.load(open("results64.json"))
_c = pd.read_csv("sim64.csv", index_col=0, parse_dates=True)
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
# ---- #64: oil crash rule. WTI (FRED DCOILWTICO) 21-day change <= -20% at yesterday's close -> sell SPY at the open,
#      sit out 63 trading days (timer resets on every new signal), then buy back at the open.
KMID = KUP = KLO = CL; K_B = []; K_S = []; YT63 = {}; Q_W0 = 61
CL_V = _R["final"]; BH_V = _R["bh"]; MS_V = CL_V
HV = _c["bh"].values; SV = _c["eq"].values; INN = _c["IN"].values.astype(bool)
OILV = _c["oil"].values; OCH = _c["ch"].values
OP_ = _R["pairs"]
O_S = [di(p["s"]) for p in OP_]; O_B = [di(p["b"]) for p in OP_]
O_CHEAP = [p["adj"] < -0.01 for p in OP_]; O_HIGH = [p["adj"] > 0.01 for p in OP_]
I_S08 = di("2008-08-12"); I_B09 = di("2009-04-20"); I_LEH = di("2008-09-15"); I_LOW9 = di("2009-03-09"); I_OREC = di("2008-07-03")
assert round(CL_V, -3) == 98000 and round(BH_V, -3) == 70000 and _R["sells"] == 11
assert _R["pairs"][0]["s"] == "2008-08-12" and _R["pairs"][0]["b"] == "2009-04-20"
assert -0.36 < _R["pairs"][0]["adj"] < -0.30 and -0.36 < _R["pairs"][0]["raw"] < -0.30      # "a third cheaper" on adj AND raw
assert all(_R["pairs"][k]["adj"] > 0 and _R["pairs"][k]["raw"] > 0 for k in (2, 5, 6))      # 2012, 2016, 2018 bought back higher
assert _R["no2008"] < BH_V and _R["scan"]["15%/63"] < BH_V and _R["scan"]["25%/63"] < BH_V
assert round(OILV[I_OREC]) == 145 and OCH[I_S08 - 1] <= -0.20
assert 7.9 < (I_B09 - I_S08) / 21 < 8.6 + 0.4   # ~8 months
EP13 = 13   # oil -20% episodes 2005-2024 (scan64 output), asserted below from sim
_sig = OCH <= -0.20; _ep = 0; _last = -99
for _i in range(N):
    if _sig[_i]:
        if _i - _last > 21:
            _ep += 1
        _last = _i
assert _ep == EP13, _ep


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Oil'), (3, 'twenty'), (5, 'Thirteen'), (8, 'Sell'), (10, 'A?'), (11, 'Or'), (13, 'B?'), (14, 'One'), (15, 'summer'),
      (19, 'The'), (20, 'rule:'), (22, 'drops'), (27, 'month?'), (29, 'sells,'), (31, 'sits'), (33, 'three'), (35, 'Twenty'), (36, 'twelve:'),
      (38, 'sinks,'), (40, 'sells,'), (42, 'buys'), (44, 'higher.'), (45, 'Twenty'), (47, 'higher'), (49, 'Twenty'), (51, 'higher.'),
      (52, 'His'), (55, 'cancel'), (57, 'Win'), (59, 'lose'), (61, 'But'), (62, 'one'), (65, 'different.'), (66, 'Now,'), (68, 'summer'),
      (70, 'August'), (72, 'two'), (74, 'eight.'), (75, 'Oil'), (77, 'plunging'), (80, 'record.'), (81, 'He'), (82, 'sells.'), (83, 'A'),
      (86, 'Lehman'), (88, 'The'), (91, 'falling'), (93, 'winter.'), (94, 'He'), (96, 'back'), (97, 'eight'), (101, 'third'), (103, 'Twenty'),
      (107, 'oil'), (109, 'ninety-eight'), (111, 'Just'), (113, 'seventy'), (115, 'He'), (116, 'won.'), (117, 'And'), (118, 'one'), (119, 'early')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Oil=wi(0), twenty=wi(3), Thirteen=wi(5), Sell=wi(8), A=wi(10), Or=wi(11), B=wi(13), One=wi(14), summer=wi(15),
         The19=wi(19), rule=wi(20), drops=wi(22), month=wi(27), sells29=wi(29), sits=wi(31), three=wi(33), Tw35=wi(35), twelve=wi(36),
         sinks=wi(38), sells40=wi(40), buys=wi(42), higher44=wi(44), Tw45=wi(45), higher47=wi(47), Tw49=wi(49), higher51=wi(51),
         His=wi(52), cancel=wi(55), Win=wi(57), lose=wi(59), But=wi(61), one62=wi(62), different=wi(65), Now=wi(66), summer2=wi(68),
         August=wi(70), two72=wi(72), eight74=wi(74), Oil75=wi(75), plunging=wi(77), record=wi(80), He81=wi(81), sells82=wi(82), A83=wi(83),
         Lehman=wi(86), The88=wi(88), falling=wi(91), winter=wi(93), He94=wi(94), back=wi(96), eight97=wi(97), third=wi(101), Tw103=wi(103),
         oil107=wi(107), n98=wi(109), Just=wi(111), s70=wi(113), He115=wi(115), won=wi(116), And=wi(117), one118=wi(118))
T["rev1"] = T["n98"] + 0.1
T["rev2"] = T["s70"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["He115"]; T["bigv"] = T["one118"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw103"]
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
for _k in ("Its", "worst", "twelve", "Ride", "channel", "hold", "The15", "last", "Its20", "Keltner", "favorite", "band", "Close", "top",
           "Buy", "Fall", "middle", "Two", "eight", "breakout", "trade", "He54", "crash58", "cash", "In", "big", "barely", "rally", "middle2",
           "He77", "never", "last2", "Two90", "t24", "Hes", "half", "The102", "jumps", "t25", "He109", "one", "Tw113", "Kel2", "f15", "s71",
           "crash131"):
    T.setdefault(_k, 0.0)
