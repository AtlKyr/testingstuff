AUDIO = "final_mix_67.wav"
_R = json.load(open("results67.json"))
_c = pd.read_csv("sim67.csv", index_col=0, parse_dates=True)
_a = pd.read_csv("../spy.csv", index_col=0, parse_dates=True)
_s = _a.loc[_c.index[0]:]
DATES = _c.index
N = len(DATES)
HV = _c["bh"].values; SV = _c["DEC"].values; NF = HV; FE = SV
INN = np.ones(N, bool)
_f = (_s["Adj Close"] / _s["Close"]).values
OP = _s["Open"].values * _f; CL = _s["Adj Close"].values; RAWC = _s["Close"].values; RAWO = _s["Open"].values
HI = _s["High"].values * _f; LO = _s["Low"].values * _f
BMID = BLO = BUP = CL
S0 = 0
CL_V = _R["fin"]["DEC"]; MS_V = CL_V; BH_V = _R["bh"]; BB_V = MS_V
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
# ---- #66 tail defaults (old module-level code in the chained scene file)
KMID = KUP = KLO = CL; K_B = []; K_S = []; YT63 = {}; Q_W0 = 61
OILV = CL; OCH = np.zeros(N); OP_ = [dict(s="2008-08-12", b="2009-04-20", adj=0, raw=0)] * 11; O_S = [1] * 11; O_B = [2] * 11
O_CHEAP = O_HIGH = [False] * 11; I_S08 = I_B09 = I_LEH = I_LOW9 = I_OREC = 1
TV = CL; MW = []; MW_WIN = []; Y22 = 0.0; I_W08 = I_W18 = (1, 2)
RAWH = _s["High"].values
GAPI = []; GFILL = []; I_O15 = di("2008-10-15"); G08 = []; G20 = []
# ---- #67: December rally? 12 month-twins, each owns SPY one calendar month a year (first open of the month -> first open of the
#      next month, 0.05% per side, cash 0%), 2005-2024. Buy & hold first open -> last close.
MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
MV = {m: _c[m].values for m in MON}
FIN = _R["fin"]; RANK = _R["rank"]
DEC_V = FIN["DEC"]; JUL_V = FIN["JUL"]; BH_V = _R["bh"]
DECR = dict((y, r) for y, r in _R["dec"]); JULR = dict((y, r) for y, r in _R["jul"])
assert round(DEC_V, -2) == 11300 and round(JUL_V, -2) == 16600 and round(BH_V, -3) == 70000
assert _R["up"]["DEC"] == 14 and _R["up"]["JUL"] == 16 and RANK.index("DEC") == 5 and RANK[0] == "JUL"
assert round(-DECR[2018]) == 12 and DECR[2022] < 0 and -_R["worst"]["JUL"] < 0.04
I_D18a = di("2018-12-03"); I_D18b = di("2019-01-02"); I_D22a = di("2022-12-01"); I_D22b = di("2023-01-03")
CUR67 = di("2008-12-31")


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Worst'), (1, 'November'), (5, 'eight.'), (6, 'December'), (7, 'rally'), (9, 'Best'), (11, 'A?'), (12, 'Or'), (14, 'B?'),
      (15, 'The'), (16, 'surprise'), (20, 'summer.'), (21, 'Twelve'), (22, 'twins:'), (25, 'owns'), (32, 'one'), (33, 'month'), (36, 'fees'),
      (38, "December's"), (41, 'strong.'), (42, 'Up'), (43, 'fourteen'), (46, 'Decembers.'), (47, 'For'), (50, 'hangs'), (53, 'top.'),
      (54, 'Then'), (55, 'December'), (57, 'eighteen:'), (58, 'down'), (60, 'twelve'), (64, 'month.'), (65, 'Twenty'), (66, 'twenty-two:'),
      (68, 'stumbles'), (70, 'Now,'), (72, 'summer.'), (73, 'One'), (75, 'nobody'), (78, 'July.'), (79, 'While'), (83, 'beach,'),
      (85, 'climbs.'), (86, 'Up'), (87, 'sixteen'), (92, 'worst'), (96, 'four'), (98, 'Twenty'), (101, "December's"), (103, 'eleven'),
      (107, 'Sixth'), (109, 'twelve.'), (110, "July's"), (112, 'sixteen'), (116, 'Just'), (120, 'seventy'), (122, 'December'),
      (124, 'magic.'), (125, 'Staying'), (127, 'is.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Worst=wi(0), Nov=wi(1), e2008=wi(5), Dec6=wi(6), rally=wi(7), Best=wi(9), A=wi(11), Or=wi(12), B=wi(14), The15=wi(15),
         surprise=wi(16), summer20=wi(20), Twelve=wi(21), twins=wi(22), owns=wi(25), one32=wi(32), month33=wi(33), fees=wi(36),
         Decs38=wi(38), strong=wi(41), Up42=wi(42), f14=wi(43), Decembers=wi(46), For=wi(47), hangs=wi(50), top=wi(53), Then=wi(54),
         Dec55=wi(55), eighteen=wi(57), down58=wi(58), twelve60=wi(60), month64=wi(64), Tw65=wi(65), t22=wi(66), stumbles=wi(68),
         Now=wi(70), summer72=wi(72), One73=wi(73), nobody=wi(75), July=wi(78), While=wi(79), beach=wi(83), climbs=wi(85), Up86=wi(86),
         s16=wi(87), worst92=wi(92), four=wi(96), Tw98=wi(98), Decs101=wi(101), eleven=wi(103), Sixth=wi(107), twelve109=wi(109),
         Julys=wi(110), sixteen112=wi(112), Just=wi(116), s70=wi(120), Dec122=wi(122), magic=wi(124), Staying=wi(125), is127=wi(127))
T["rev1"] = T["eleven"] + 0.1
T["rev2"] = T["sixteen112"] + 0.1
T["rev3"] = T["s70"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["Dec122"]; T["bigv"] = T["Staying"]; T["money"] = T["magic"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["Tw98"]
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
for _k in ("A0","one1","gap","Does","fill8","Trade","A","Or","B","One","number","busts","The23","rule","SPY","lower","Buy","Sell33","climbs",
           "yest","No","fill42","bell","Sell46","close49","Two","f43","gaps55","October","no62","eight66","close71","Tw72","gaps75","ret","bruises","Now",
           "one85","number86","How","same","Four","ten99","Six","doesnt","Tw106","The109","sixteen","Just","s70","He120","money","Holding","far"):
    T.setdefault(_k, 0.0)
