AUDIO = "final_mix_69.wav"
_R = json.load(open("results69.json"))
_c = pd.read_csv("sim69.csv", index_col=0, parse_dates=True)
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
MV = {m: CL for m in MON}
FIN = {m: 1.0 for m in MON}; RANK = MON
DEC_V = JUL_V = 1.0; BH_V = _R["bh"]
DECR = {y: 0.0 for y in range(2005, 2025)}; JULR = dict(DECR)
I_D18a = di("2018-12-03"); I_D18b = di("2019-01-02"); I_D22a = di("2022-12-01"); I_D22b = di("2023-01-03")
CUR67 = di("2008-12-31")

# ---- #68 defaults (chained scene code)
TR68 = []; LEAD09 = 1.0; RAW20 = 0.0; LAST_AHEAD = 1
I_S08 = I_B09 = I_S20 = I_B20 = I_BOT20 = I_LOW09 = 1
# ---- #69: On-balance volume (OBV = running sum of +volume on up closes, -volume on down closes). OBV above its 20-day average at the
#      close -> hold SPY from the next open; below -> sell at the next open. 0.05% per side, cash 0%, 2005-03-30 .. 2024 (60-bar warm-up).
OBV = _c["OBV"].values; OBVMA = _c["MA"].values
TRS = _R["trades"]
assert _R["n"] == 357 and sum(t["days"] <= 1 for t in TRS) == 140
assert round(CL_V, -1) == 14250 and round(BH_V, -3) == 72000
_dr = np.r_[np.nan, CL[1:] / CL[:-1] - 1]
_o = np.argsort(np.nan_to_num(_dr, nan=0.0))
BEST10 = [int(i) for i in _o[::-1][:10]]; WORST10 = [int(i) for i in _o[:10]]
BEST_IN = [bool(INN[i] and INN[i - 1]) for i in BEST10]; WORST_IN = [bool(INN[i] and INN[i - 1]) for i in WORST10]
BEST_OUT = [bool((not INN[i]) and (not INN[i - 1])) for i in BEST10]; WORST_OUT = [bool((not INN[i]) and (not INN[i - 1])) for i in WORST10]
assert sum(BEST_OUT) == 9 and sum(BEST_IN) == 1 and sum(WORST_OUT) == 8 and sum(WORST_IN) == 2
assert all((DATES[i] >= pd.Timestamp("2008-09-01") and DATES[i] <= pd.Timestamp("2009-03-31")) or (DATES[i] >= pd.Timestamp("2020-02-20") and DATES[i] <= pd.Timestamp("2020-04-30")) for i in BEST10)
TRWIN = [t["r"] > 0 for t in TRS]


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'A'), (2, 'forty'), (3, 'trades'), (5, 'one'), (6, 'day.'), (7, 'Trust'), (9, 'A?'), (10, 'Or'), (13, 'B?'), (14, 'Watch'), (16, 'ten'),
      (17, 'best'), (19, 'Traders'), (21, 'volume'), (22, 'moves'), (23, 'before'), (26, 'on-balance'), (30, 'favorite'), (32, 'The'), (33, 'rule:'),
      (37, 'rises'), (38, 'above'), (40, 'twenty-day'), (42, 'buy.'), (45, 'drops'), (46, 'below,'), (47, 'sell.'), (48, 'Then'), (50, 'crashes'),
      (55, 'looks'), (56, 'smart.'), (58, 'dodges'), (59, 'eight'), (63, 'worst'), (69, 'A'), (71, 'shield?'), (72, "Here's"), (74, 'bill:'),
      (77, 'fifty-seven'), (79, 'chopped'), (82, 'tiny'), (84, 'Now,'), (86, 'ten'), (87, 'best'), (89, 'He'), (90, 'sat'), (92, 'nine'), (95, 'Every'),
      (99, 'inside'), (102, 'two'), (103, 'crashes'), (106, 'dodging.'), (107, 'Twenty'), (110, 'The'), (113, 'fourteen'), (118, 'Just'),
      (120, 'seventy-two'), (122, 'Volume'), (123, 'talked.'), (124, 'The'), (125, 'market'), (127, 'listen.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(A0=wi(0), forty=wi(2), trades3=wi(3), one5=wi(5), day6=wi(6), Trust=wi(7), A=wi(9), Or=wi(10), B=wi(13), Watch=wi(14), ten16=wi(16),
         best17=wi(17), Traders=wi(19), volume21=wi(21), moves=wi(22), before=wi(23), onbal=wi(26), favorite=wi(30), The32=wi(32), rule=wi(33),
         rises=wi(37), above=wi(38), tday=wi(40), buy=wi(42), drops=wi(45), below=wi(46), sell=wi(47), Then=wi(48), crashes50=wi(50), looks=wi(55),
         smart=wi(56), dodges=wi(58), eight=wi(59), worst=wi(63), A69=wi(69), shield=wi(71), Heres=wi(72), bill=wi(74), f357=wi(77), chopped=wi(79),
         tiny=wi(82), Now=wi(84), ten86=wi(86), best87=wi(87), He=wi(89), sat=wi(90), nine=wi(92), Every=wi(95), inside=wi(99), two102=wi(102),
         crashes103=wi(103), dodging=wi(106), Tw107=wi(107), The110=wi(110), fourteen=wi(113), Just=wi(118), s72=wi(120), Volume=wi(122),
         talked=wi(123), The124=wi(124), market=wi(125), listen=wi(127))
T["rev1"] = T["fourteen"] + 0.1
T["rev2"] = T["s72"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["Volume"]; T["bigv"] = T["The124"]; T["money"] = T["talked"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["Tw107"]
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
for _k in ("Worst","Nov","e2008","Dec6","rally","Best","A","Or","B","The15","surprise","summer20","Twelve","twins","owns","one32","month33","fees",
           "Decs38","strong","Up42","f14","Decembers","For","hangs","top","Then","Dec55","eighteen","down58","twelve60","month64","Tw65","t22","stumbles",
           "Now","summer72","One73","nobody","July","While","beach","climbs","Up86","s16","worst92","four","Tw98","Decs101","eleven","Sixth","twelve109",
           "Julys","sixteen112","Just","s70","Dec122","magic","Staying","is127","rev3"):
    T.setdefault(_k, 0.0)
for _k in ("Nine","f13","target","Legends","A","Or","B","An","unlucky","Friday","The19","classic","book","buy","new","oneyear","Take","twenty42","Cut",
           "minus","eight49","Two","stop54","fires55","skips","crash","At","bottom","miles","Then69","gap","melts","neck","neck79","Back","unlucky83","Friday84",
           "March","thirteenth","stop90","fires91","Ten","market","bottoms","By","midApril","behind","His","August","over","quarter","Tw115","The118",
           "f41","Just","s67","Saved","stop131","Then132","sunk","it135"):
    T.setdefault(_k, 0.0)
