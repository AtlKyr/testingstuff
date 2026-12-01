AUDIO = "final_mix_65.wav"
_R = json.load(open("results65.json"))
_c = pd.read_csv("sim65.csv", index_col=0, parse_dates=True)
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
# ---- #65: moon legend. Buy at the open after the first trading day on/after each NEW moon (UTC date), sell at the open after the
#      first trading day on/after each FULL moon. Twin = the opposite. Phases from PyEphem.
KMID = KUP = KLO = CL; K_B = []; K_S = []; YT63 = {}; Q_W0 = 61
OILV = CL; OCH = np.zeros(N); OP_ = [dict(s="2008-08-12", b="2009-04-20", adj=0, raw=0)] * 11; O_S = [1] * 11; O_B = [2] * 11
O_CHEAP = O_HIGH = [False] * 11; I_S08 = I_B09 = I_LEH = I_LOW9 = I_OREC = 1
CL_V = _R["final"]; BH_V = _R["bh"]; TW_V = _R["twin"]; MS_V = CL_V
HV = _c["bh"].values; SV = _c["eq"].values; TV = _c["twin"].values; INN = np.ones(N, bool)
MW = [(di(a), di(b), r) for a, b, r in _R["win"]]          # every "in" window (buy open .. sell open)
MW_WIN = [w[2] > 0 for w in MW]
assert _R["fulls_2005_2024"] == 247 and _R["trades"] == 247 and round(CL_V, -2) == 7800 and round(TW_V, -3) == 54000 and round(BH_V, -3) == 70000
assert _R["winrate"] > 0.5 and len(MW) == 247
_w08 = [w for w in _R["win"] if w[0] == "2008-09-30"][0]; assert round(_w08[2] * 100) == -14
_w18 = [w for w in _R["win"] if w[0] == "2018-12-10"][0]; assert round(_w18[2] * 100) == -10
I_W08 = (di("2008-09-30"), di("2008-10-15")); I_W18 = (di("2018-12-10"), di("2018-12-26"))
Y22 = float(SV[di("2022-12-30")] / SV[di("2021-12-31")] - 1)
assert round(Y22 * 100) == -22


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Two'), (2, 'forty-seven'), (3, 'full'), (5, 'Sell'), (9, 'Follow'), (12, 'A?'), (13, 'Or'), (16, 'B?'), (17, 'The'), (18, 'other'),
      (19, 'half'), (26, 'The'), (27, 'legend:'), (28, 'buy'), (31, 'new'), (33, 'sell'), (36, 'full'), (38, 'Two'), (41, 'two'), (44, 'for'),
      (47, 'Most'), (50, 'win.'), (51, 'Sounds'), (52, 'magical.'), (53, 'Then'), (54, 'October'), (58, 'one'), (61, 'minus'), (62, 'fourteen'),
      (64, 'Christmas'), (67, 'minus'), (68, 'ten'), (72, 'Twenty'), (73, 'twenty-two:'), (76, 'bites'), (78, 'Now,'), (80, 'other'),
      (81, 'half.'), (82, 'The'), (86, 'sits'), (88, 'His'), (89, 'twin'), (92, 'opposite:'), (93, 'buys'), (96, 'full'), (98, 'sells'),
      (101, 'new'), (103, 'Same'), (104, 'sky.'), (105, 'Same'), (107, 'Twenty'), (110, 'The'), (113, 'seven'), (117, 'His'),
      (119, 'fifty-four'), (121, 'Just'), (123, 'seventy'), (125, 'Same'), (127, 'opposite'), (129, "That's"), (131, 'magic.'),
      (132, "That's"), (133, 'luck.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Two0=wi(0), f247=wi(2), full3=wi(3), Sell=wi(5), Follow=wi(9), A=wi(12), Or=wi(13), B=wi(16), The17=wi(17), other=wi(18),
         half=wi(19), The26=wi(26), legend=wi(27), buy=wi(28), new=wi(31), sell=wi(33), full36=wi(36), Two38=wi(38), two41=wi(41),
         for44=wi(44), Most=wi(47), win=wi(50), Sounds=wi(51), magical=wi(52), Then=wi(53), October=wi(54), one58=wi(58),
         minus61=wi(61), fourteen=wi(62), Christmas=wi(64), minus67=wi(67), ten=wi(68), Tw72=wi(72), t22=wi(73), bites=wi(76),
         Now=wi(78), other80=wi(80), half81=wi(81), The82=wi(82), sits=wi(86), His=wi(88), twin=wi(89), opposite=wi(92), buys=wi(93),
         full96=wi(96), sells98=wi(98), new101=wi(101), Same103=wi(103), sky=wi(104), Same105=wi(105), Tw107=wi(107), The110=wi(110),
         seven=wi(113), His117=wi(117), f54=wi(119), Just=wi(121), s70=wi(123), Same125=wi(125), opp127=wi(127), Thats129=wi(129),
         magic=wi(131), Thats132=wi(132), luck=wi(133))
T["rev1"] = T["seven"] + 0.1
T["rev2"] = T["f54"] + 0.1
T["rev3"] = T["s70"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["Same125"]; T["bigv"] = T["Thats132"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw107"]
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
for _k in ("Oil", "twenty", "Thirteen", "Sell", "One", "summer", "The19", "drops", "month", "sells29", "three", "Tw35", "sinks", "sells40",
           "buys", "higher44", "Tw45", "higher47", "Tw49", "higher51", "cancel", "Win", "But", "one62", "different", "summer2", "August",
           "two72", "eight74", "Oil75", "plunging", "record", "He81", "sells82", "A83", "Lehman", "The88", "falling", "winter", "He94",
           "back", "eight97", "third", "Tw103", "oil107", "n98", "s70", "He115", "one118"):
    T.setdefault(_k, 0.0)
