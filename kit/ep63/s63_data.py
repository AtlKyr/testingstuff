AUDIO = "final_mix_63.wav"
_R = json.load(open("results63.json"))
_c = pd.read_csv("sim63.csv", index_col=0, parse_dates=True)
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
# ---- #63: Keltner Channel breakout (EMA20 +/- 2 ATR10): close > top band -> buy next open; close < middle line -> sell next open
CL_V = _R["final"]; BH_V = _R["bh"]; MS_V = CL_V
HV = _c["bh"].values; SV = _c["eq"].values; INN = _c["IN"].values.astype(bool)
KMID = _c["ema"].values; KUP = _c["up"].values; KLO = _c["lo"].values
K_B = [i for i in range(1, N) if INN[i] and not INN[i - 1]]; K_S = [i for i in range(1, N) if (not INN[i]) and INN[i - 1]]
YT63 = _R["yt"]; Q_W0 = 61
assert str(DATES[0].date()) == "2005-01-03" and round(_R["mdd"] * 100) == -12 and round(CL_V, -2) == 15900 and round(BH_V, -2) == 71700
assert YT63["2024"][2] > 0.5 and round(YT63["2024"][1] * 100) == 25 and round(YT63["2024"][0] * 100) == 1 and YT63["2008"][3] == 0
assert _R["longest"]["days"] <= 63 and len(K_B) == _R["trades"] and _R["start"] == "2005-04-01"


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Its'), (1, 'worst'), (5, 'twelve'), (7, 'Ride'), (9, 'channel,'), (10, 'A?'), (11, 'Or'), (13, 'hold,'), (14, 'B?'), (15, 'The'),
      (16, 'last'), (20, "It's"), (22, 'Keltner'), (27, 'favorite:'), (29, 'band'), (33, 'Close'), (36, 'top'), (38, 'Buy.'), (39, 'Fall'),
      (43, 'middle'), (45, 'Sell.'), (46, 'Two'), (48, 'eight:'), (50, 'breakout,'), (53, 'trade.'), (54, 'He'), (58, 'crash'), (61, 'cash.'),
      (62, 'In'), (64, 'big'), (67, 'barely'), (69, 'But'), (71, 'rally'), (75, 'middle'), (77, 'He'), (78, 'never'), (84, 'three'),
      (86, 'Now,'), (88, 'last'), (90, 'Two'), (92, 'twenty-four.'), (93, "He's"), (99, 'half'), (102, 'The'), (106, 'jumps'),
      (107, 'twenty-five'), (109, 'He'), (111, 'one'), (113, 'Twenty'), (116, 'Keltner'), (118, 'fifteen'), (122, 'Just'), (124, 'seventy-one'),
      (128, 'Safe'), (131, 'crash.'), (132, 'And'), (135, 'rally.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Its=wi(0), worst=wi(1), twelve=wi(5), Ride=wi(7), channel=wi(9), A=wi(10), Or=wi(11), hold=wi(13), B=wi(14), The15=wi(15),
         last=wi(16), Its20=wi(20), Keltner=wi(22), favorite=wi(27), band=wi(29), Close=wi(33), top=wi(36), Buy=wi(38), Fall=wi(39),
         middle=wi(43), Sell=wi(45), Two=wi(46), eight=wi(48), breakout=wi(50), trade=wi(53), He54=wi(54), crash58=wi(58), cash=wi(61),
         In=wi(62), big=wi(64), barely=wi(67), But=wi(69), rally=wi(71), middle2=wi(75), He77=wi(77), never=wi(78), three=wi(84), Now=wi(86),
         last2=wi(88), Two90=wi(90), t24=wi(92), Hes=wi(93), half=wi(99), The102=wi(102), jumps=wi(106), t25=wi(107), He109=wi(109),
         one=wi(111), Tw113=wi(113), Kel2=wi(116), f15=wi(118), Just=wi(122), s71=wi(124), Verd=wi(128), crash131=wi(131), And=wi(132))
T["rev1"] = T["f15"] + 0.1
T["rev2"] = T["s71"] + 0.1
T["follow"] = END + 0.1
T["bigv"] = T["And"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw113"]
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
