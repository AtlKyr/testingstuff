AUDIO = "final_mix_66.wav"
_R = json.load(open("results66.json"))
_c = pd.read_csv("sim66.csv", index_col=0, parse_dates=True)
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
# ---- #66: "gaps always fill". SPY opens >= 1% below yesterday's close (raw) -> buy that open; sell at yesterday's close if the day's
#      high reaches it (filled), else sell at the close. Same-day round trip, 0.05% per side.
KMID = KUP = KLO = CL; K_B = []; K_S = []; YT63 = {}; Q_W0 = 61
OILV = CL; OCH = np.zeros(N); OP_ = [dict(s="2008-08-12", b="2009-04-20", adj=0, raw=0)] * 11; O_S = [1] * 11; O_B = [2] * 11
O_CHEAP = O_HIGH = [False] * 11; I_S08 = I_B09 = I_LEH = I_LOW9 = I_OREC = 1
TV = CL; MW = []; MW_WIN = []; Y22 = 0.0; I_W08 = I_W18 = (1, 2)
CL_V = _R["final"]; BH_V = _R["bh"]; MS_V = CL_V
HV = _c["bh"].values; SV = _c["eq"].values; INN = np.ones(N, bool)
RAWH = _s["High"].values
GAPI = [i for i in range(1, N) if RAWO[i] <= RAWC[i - 1] * 0.99]
GFILL = [bool(RAWH[i] >= RAWC[i - 1]) for i in GAPI]
assert len(GAPI) == _R["trades"] == 256 and sum(GFILL) == _R["fills"] == 101
assert round(_R["fill"] * 10) == 4 and round((1 - _R["fill"]) * 10) == 6
assert round(CL_V, -2) == 16600 and round(BH_V, -3) == 70000
assert _R["YR"]["2008"][0] == 43 and _R["worst"][0]["d"] == "2008-10-15" and round(-_R["worst"][0]["r"] * 100) == 8
I_O15 = di("2008-10-15")
G08 = [i for i in GAPI if DATES[i].year == 2008]; G20 = [i for i in GAPI if DATES[i].year == 2020]


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'A'), (1, 'one'), (3, 'gap'), (5, 'Does'), (8, 'fill?'), (9, 'Trade'), (12, 'A?'), (13, 'Or'), (16, 'B?'), (17, 'One'),
      (18, 'number'), (19, 'busts'), (23, 'The'), (24, 'rule:'), (25, 'SPY'), (29, 'lower?'), (30, 'Buy'), (33, 'Sell'), (36, 'climbs'),
      (39, "yesterday's"), (41, 'No'), (42, 'fill'), (45, 'bell?'), (46, 'Sell'), (49, 'close.'), (50, 'Two'), (54, 'forty-three'),
      (55, 'gaps'), (60, 'October'), (62, 'no'), (66, 'eight'), (71, 'close.'), (72, 'Twenty'), (75, 'gaps'), (76, 'return,'),
      (81, 'bruises.'), (82, 'Now,'), (85, 'one'), (86, 'number.'), (87, 'How'), (94, 'same'), (96, 'Four'), (99, 'ten.'), (100, 'Six'),
      (105, "doesn't."), (106, 'Twenty'), (109, 'The'), (112, 'sixteen'), (116, 'Just'), (118, 'seventy'), (120, 'He'), (122, 'money.'),
      (123, 'Holding'), (125, 'far')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(A0=wi(0), one1=wi(1), gap=wi(3), Does=wi(5), fill8=wi(8), Trade=wi(9), A=wi(12), Or=wi(13), B=wi(16), One=wi(17),
         number=wi(18), busts=wi(19), The23=wi(23), rule=wi(24), SPY=wi(25), lower=wi(29), Buy=wi(30), Sell33=wi(33), climbs=wi(36),
         yest=wi(39), No=wi(41), fill42=wi(42), bell=wi(45), Sell46=wi(46), close49=wi(49), Two=wi(50), f43=wi(54), gaps55=wi(55),
         October=wi(60), no62=wi(62), eight66=wi(66), close71=wi(71), Tw72=wi(72), gaps75=wi(75), ret=wi(76), bruises=wi(81), Now=wi(82),
         one85=wi(85), number86=wi(86), How=wi(87), same=wi(94), Four=wi(96), ten99=wi(99), Six=wi(100), doesnt=wi(105), Tw106=wi(106),
         The109=wi(109), sixteen=wi(112), Just=wi(116), s70=wi(118), He120=wi(120), money=wi(122), Holding=wi(123), far=wi(125))
T["rev1"] = T["sixteen"] + 0.1
T["rev2"] = T["s70"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["He120"]; T["bigv"] = T["Holding"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw106"]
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
for _k in ("Two0", "f247", "full3", "Follow", "The17", "other", "half", "The26", "legend", "buy", "new", "sell", "full36", "Two38", "two41",
           "for44", "Most", "win", "Sounds", "magical", "Then", "one58", "minus61", "fourteen", "Christmas", "minus67", "ten", "t22", "bites",
           "other80", "half81", "The82", "sits", "His", "twin", "opposite", "full96", "sells98", "new101", "Same103", "sky", "Same105",
           "Tw107", "The110", "seven", "His117", "f54", "Same125", "opp127", "Thats129", "magic", "Thats132", "luck", "rev3"):
    T.setdefault(_k, 0.0)
