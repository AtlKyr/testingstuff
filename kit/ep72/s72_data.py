AUDIO = "final_mix_72.wav"
_R = json.load(open("results72.json"))
_c = pd.read_csv("sim72.csv", index_col=0, parse_dates=True)
_a = pd.read_csv("../spy.csv", index_col=0, parse_dates=True)
_s = _a.loc[_c.index[0]:]
DATES = _c.index
N = len(DATES)
HV = np.nan_to_num(_c["bh"].values, nan=10000.0); SV = np.nan_to_num(_c["eq"].values, nan=10000.0); NF = HV; FE = SV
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
# ---- #69 defaults (chained scene code)
OBV = OBVMA = CL; TRS = []; _dr = np.r_[np.nan, CL[1:] / CL[:-1] - 1]
BEST10 = WORST10 = [1] * 10; BEST_IN = WORST_IN = BEST_OUT = WORST_OUT = [False] * 10; TRWIN = []
# ---- #70 defaults (chained scene code)
PAIRS = [dict(s="2020-03-13", b="2020-04-14", adj=0.07, raw=0.07, btc=-0.1)] * 23; P20 = P22 = PAIRS[0]
SELL_I = BUY_I = [1] * 23; HIGHER = [True] * 23; I_S20 = I_B20 = I_BOT20 = I_S22 = I_B22 = 1; BTC_W20 = -0.37
# ---- #71 defaults (chained scene code)
RND = [dict(sig="2008-09-17", a="2008-09-18", b="2009-12-23", vix=36.0, A_dd=-0.4, paid_adj=0.0, paid_raw=0.0, cal_months=15.0)] * 9
R08 = R20 = RND[0]; VIXV = CL; RA_I = RB_I = [1] * 9; I_A08 = I_B08 = I_A20 = I_B20x = I_LOW08 = X0 = 1
# ---- #72: Supertrend (ATR 10, multiplier 3, Wilder ATR on adjusted prices). Close above the band (green line under price) -> own SPY
#      from the next open; flips red -> sell at the next open. 0.05%/side, cash 0%, 60-bar warm-up -> 2005-04-01 .. 2024.
STV = _c["st"].values; STD = _c["dirn"].values
TRS = _R["trades_list"]
assert _R["trades"] == 80 and round(CL_V, -2) == 31800 and round(BH_V, -2) == 71700
assert round(-_R["y2008"] * 100) == 14 and round(-_R["y2008_bh"] * 100) == 37 and _R["last_lead"] == "2013-08-30"
assert _R["rebuy_higher"] == 61 and _R["rebuys"] == 79 and round(_R["rebuy_higher_raw"] / 79 * 4) == 3
FLIPS = [i for i in range(1, N) if INN[i] != INN[i - 1]]
_BS = []
for a_, b_ in zip(TRS[:-1], TRS[1:]):
    i_s, i_b = di(a_["s"]), di(b_["b"]); _BS.append((i_s, i_b, OP[i_b] > OP[i_s]))
assert sum(x[2] for x in _BS) == 61
I_LAST = di(_R["last_lead"]); XS0 = di("2005-04-01")


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Eighty'), (1, 'buy'), (2, 'signals'), (6, 'Follow'), (9, 'Trust'), (11, 'Supertrend,'), (12, 'A?'), (13, 'Or'), (16, 'B?'),
      (17, 'One'), (18, 'ratio'), (22, 'Supertrend'), (25, 'popular'), (30, 'green'), (33, 'price'), (35, 'buy,'), (36, 'red'), (37, 'above'),
      (40, 'sell.'), (41, 'Two'), (43, 'eight:'), (45, 'slipped'), (49, 'lost'), (50, 'fourteen'), (54, 'market'), (56, 'thirty-seven.'),
      (57, 'By'), (58, 'March'), (64, 'way'), (65, 'ahead.'), (66, 'Then'), (70, 'climbing,'), (73, 'line'), (75, 'flipping.'), (76, 'Now,'),
      (78, 'ratio.'), (79, 'Every'), (80, 'sell'), (83, 'buy'), (85, 'Three'), (88, 'four'), (93, 'higher.'), (94, 'Each'), (95, 'flip'),
      (99, 'slice.'), (100, 'After'), (101, 'August'), (103, 'thirteen,'), (105, 'never'), (107, 'again.'), (108, 'The'), (111, 'thirty-one'),
      (115, 'Just'), (117, 'seventy-one'), (121, 'Green'), (123, 'red'), (125, 'Same'), (127, 'leak.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Eighty=wi(0), buy1=wi(1), signals=wi(2), Follow=wi(6), Trust=wi(9), Sup11=wi(11), A=wi(12), Or=wi(13), B=wi(16), One17=wi(17),
         ratio18=wi(18), Sup22=wi(22), popular=wi(25), green=wi(30), price=wi(33), buy35=wi(35), red=wi(36), above=wi(37), sell40=wi(40),
         Two41=wi(41), eight43=wi(43), slipped=wi(45), lost49=wi(49), fourteen=wi(50), market54=wi(54), t37=wi(56), By=wi(57), March58=wi(58),
         way=wi(64), ahead=wi(65), Then66=wi(66), climbing=wi(70), line73=wi(73), flipping=wi(75), Now=wi(76), ratio78=wi(78), Every=wi(79),
         sell80=wi(80), buy83=wi(83), Three=wi(85), four88=wi(88), higher=wi(93), Each=wi(94), flip95=wi(95), slice=wi(99), After=wi(100),
         August=wi(101), thirteen=wi(103), never=wi(105), again=wi(107), The108=wi(108), s31=wi(111), Just=wi(115), s71=wi(117),
         Green=wi(121), red123=wi(123), Same=wi(125), leak=wi(127))
T["rev1"] = T["s31"] + 0.1
T["rev2"] = T["s71"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["Green"]; T["bigv"] = T["Same"]; T["money"] = T["red123"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["The108"]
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
for _k in ('A0','forty','trades3','one5','day6','Trust','A','Or','B','Watch','ten16','best17','Traders','volume21','moves','before','onbal','favorite','The32','rule','rises','above','tday','buy','drops','below','sell','Then','crashes50','looks','smart','dodges','eight','worst','A69','shield','Heres','bill','f357','chopped','tiny','Now','ten86','best87','He','sat','nine','Every','inside','two102','crashes103','dodging','Tw107','The110','fourteen','Just','s72','Volume','talked','The124','market','listen','rev1','rev2','Verd','bigv','money','won','safe','lost','Final'):
    T.setdefault(_k, 0.0)
for _k in ('Forty','Today','Sell','A','Or','B','Watch','Fri18','Aug20','The21','rule','btc24','drops','sell','morning','sit','month','Two','three','higher','stings','Then','btcs','worst','He62','ran','bottom','came68','seven','Now','Fri76','Tw79','btc81','ten83','four86','barely','line','He92','sold','Monday','came97','October','sixteen','cheaper','Almost','The108','s39','Just','s34','The121','alarm','worked','Nudge','ten126','loses',):
    T.setdefault(_k, 0.0)
for _k in ('Fear','eighteen','Too','buyq','Buy','panic11','A','Or','calm16','B','Watch','endless20','Twin22','A23','ten26','fear33','closes35','t35','last41','Twin43','B44','waits','under','twenty51','Nine','rounds53','Round','panic61','better','In66','B69','almost','year74','paid','third','Now','endless83','Two85','eight87','A88','bought89','September','watched','forty95','vanish','B98','sat99','cash101','fifteen103','fin106','cheaper','His','win','All','nine113','The115','panic116','s36','The122','calm123','s15','Calm129','safe','It132','charged','fee','safe2'):
    T.setdefault(_k, 0.0)
