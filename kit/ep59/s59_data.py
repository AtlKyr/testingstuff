AUDIO = "final_mix_59.wav"
_R = json.load(open("results59.json"))
_c = pd.read_csv("sim59.csv", index_col=0, parse_dates=True)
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
# ---- #59: bullish engulfing candle, buy next open, sell 5 trading days later
CL_V = _R["final"]; BH_V = _R["bh"]
TRL = _R["trade_list"]
TB = [int(x["bi"]) for x in TRL]; TX = [int(x["xi"]) for x in TRL]; TRET = [float(x["r"]) for x in TRL]
T08 = [k for k, x in enumerate(TRL) if x["b"].startswith("2008")]
Q_SIG, Q_BUY, Q_SELL15 = di("2015-08-14"), di("2015-08-17"), di("2015-08-24")
Q_PEAK = di(_R["peak_d"])
RAWO_D = RAWO
assert _R["signals"] == 153 and _R["trades"] == 138 and _R["win"] < 0.5 and len(TRL) == 138
assert len(T08) == 9 and sum(TRET[k] < 0 for k in T08) == 7
assert TRL[[x["s"] for x in TRL].index("2015-08-14")]["x"] == "2015-08-24" and round(RAWO[Q_SELL15] / RAWO[Q_BUY] * 100 - 100) == -10
assert _R["peak_d"].startswith("2005") and round(CL_V, -2) == 7400 and round(BH_V, -2) == 70200
assert abs(BH_V - 70213.719) < 1


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'A'), (2, 'fifty-three'), (5, 'Trust'), (7, 'Follow'), (10, 'A?'), (12, 'just'), (14, 'B?'), (15, 'Watch'), (19, 'August.'),
      (20, 'The'), (23, 'green'), (26, 'swallows'), (28, 'red'), (32, 'Traders'), (35, 'bullish'), (37, 'The'), (38, 'rule:'),
      (39, 'buy'), (43, 'sell'), (47, 'Two'), (52, 'nine'), (57, 'Most'), (61, 'Twenty'), (65, 'thirty-eight'), (67, 'He'),
      (69, 'fewer'), (72, 'Now,'), (76, 'August.'), (77, 'August'), (80, 'Friday,'), (84, 'Monday,'), (87, 'Next'), (90, 'sells'),
      (95, 'free'), (97, 'Ten'), (103, 'And'), (105, 'account?'), (107, 'peaked'), (112, 'Never'), (114, 'Twenty'), (117, 'Candle:'),
      (118, 'seven'), (122, 'Holder:'), (123, 'seventy'), (127, 'It'), (128, 'swallowed'), (132, 'Then'), (134, 'money.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(A0=wi(0), f153=wi(2), Trust=wi(5), Follow=wi(7), A=wi(10), just=wi(12), B=wi(14), Watch=wi(15), Aug0=wi(19), The=wi(20),
         green=wi(23), swallows=wi(26), red=wi(28), Traders=wi(32), bullish=wi(35), The37=wi(37), rule=wi(38), buy=wi(39), sell=wi(43),
         Two=wi(47), nine=wi(52), Most=wi(57), Tw61=wi(61), t138=wi(65), He=wi(67), fewer=wi(69), Now=wi(72), Aug1=wi(77), Friday=wi(80),
         Monday=wi(84), Next=wi(87), sells=wi(90), free=wi(95), Ten=wi(97), And=wi(103), account=wi(105), peaked=wi(107), Never=wi(112),
         Tw114=wi(114), Candle=wi(117), seven=wi(118), Holder=wi(122), seventy=wi(123), Verd=wi(127), swallowed=wi(128), Then=wi(132))
T["rev1"] = T["seven"] + 0.1
T["rev2"] = T["seventy"] + 0.1
T["follow"] = END + 0.1
T["big"] = T["Then"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw114"]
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
           "April2", "best", "watched", "cash", "Tw113", "skipper", "f53", "Just", "bad2", "nothing", "next_"):
    T.setdefault(_k, 0.0)
