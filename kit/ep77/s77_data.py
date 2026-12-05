AUDIO = "final_mix_77.wav"
_R = json.load(open("results77.json"))
_c = pd.read_csv("sim77.csv", index_col=0, parse_dates=True)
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
# ---- #72 defaults (chained scene code)
STV = CL; STD = np.ones(N); FLIPS = []; _BS = []; I_LAST = 1; XS0 = 0
# ---- #73 defaults (chained scene code)
SAHM = np.zeros(N); RT73 = [dict(sell="2008-05-12", buy="2010-07-12", adj=0.0, raw=0.0)] * 3
Z_S08 = Z_B10 = Z_S20 = Z_B21 = Z_S24 = Z_B24 = Z_BOT20 = Z_LOW09 = 1; SAHM_SELLS = [1, 2, 3]
# ---- #74 defaults (chained scene code)
PROM = HV; REAL = SV; Y_BEH = Y_CAU = Y_DBL = Y_WST = Y_B22 = Y_A24 = Y_P2 = 1
# ---- #75 defaults (chained scene code)
ACC = SV; NOFEE = SV; YR75 = {str(y): 0.0 for y in range(2005, 2025)}
# ---- #76 defaults (chained scene code)
BADV = BOOMV = BHV76 = SV; OWN_A = OWN_B = INN; A_V = B_V = 1.0; L20 = L20a = dict(first=0, adj=0.0, raw=0.0)
J_A08 = J_LOW = J_B10 = J_Y18 = J_A20 = J_M20 = J_E20 = 1; NEG_I = BOOM_I = []; FOOT76 = {"200": [0, 0], "250": [0, 0]}
# ---- #77: "Don't fight the Fed": own SPY only while the Fed's LAST rate move was a CUT, cash while it was a HIKE (FRED DFEDTAR to
#      2008-12-15, DFEDTARU after; act at the next trading day's open after the FRED date). 0.05%/side, cash 0%, $10,000, 2005-2024.
EQ77 = SV; IN77 = INN
F_V = _R["final"]; BH_V = _R["bh"]; OPP_V = _R["invert"]; CL_V = F_V
assert round(F_V, -3) == 26000 and round(BH_V, -2) == 70200 and round(OPP_V, -2) == 26900
assert _R["n_hikes"] == 32 and _R["n_cuts"] == 18 and _R["buy07"]["low_adj"] < -50 and _R["buy07"]["low_raw"] < -50 and _R["cash_2015"] > 40
_fa = pd.read_csv("DFEDTAR.csv", index_col=0, parse_dates=True).iloc[:, 0]; _fb = pd.read_csv("DFEDTARU.csv", index_col=0, parse_dates=True).iloc[:, 0]
FEDR = pd.concat([_fa[_fa.index < "2008-12-16"], _fb[_fb.index >= "2008-12-16"]]).astype(float)
_ch = FEDR.diff(); _ev = _ch[_ch != 0].dropna(); _ev = _ev[_ev.index >= DATES[0]]
HIKE_I = [di(d) for d in _ev[_ev > 0].index]; CUT_I = [di(d) for d in _ev[_ev < 0].index]
assert len(HIKE_I) == 32 and len(CUT_I) == 18
FEDV = np.array([float(FEDR[:d].iloc[-1]) for d in DATES])
F_B07 = di("2007-09-19"); F_TOP = di("2007-10-09"); F_LOW = di("2009-03-09"); F_S15 = di("2015-12-17"); F_B19 = di("2019-08-02")
F_S22 = di("2022-03-18"); F_B24 = di("2024-09-20")


def wi(i):
    return WORDS[i]["start"]


_A = [(0,'Fifty'),(1,'Fed'),(4,'Follow'),(6,'Obey'),(9,'A?'),(10,'Or'),(13,'B?'),(14,'One'),(15,'September'),(21,'The'),(24,"don't"),
      (27,'Fed.'),(28,'Fed'),(29,'cuts,'),(36,'Hikes,'),(41,'Two'),(47,'hiking.'),(48,'Stocks'),(52,'quarter'),(55,'Then'),(57,'cuts'),
      (60,'buys.'),(63,'crash'),(66,'half'),(69,'From'),(73,'cash'),(78,'forty'),(80,'About'),(82,'September'),(85,'bought'),
      (87,'morning'),(91,'two'),(94,'Three'),(99,'peaked.'),(101,'Fed'),(103,'cutting.'),(104,'Stocks'),(106,'falling.'),(107,'The'),
      (108,'scoreboard.'),(112,'twenty-six'),(114,'Just'),(116,'seventy'),(120,'Doing'),(124,'Twenty-six'),(128,"Don't"),(131,'Fed.'),
      (132,"Don't"),(133,'follow'),(135,'either.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Fifty0=wi(0), Fed1=wi(1), Follow4=wi(4), Obey=wi(6), A=wi(9), Or=wi(10), B=wi(13), One14=wi(14), Sept15=wi(15), The21=wi(21),
         dont24=wi(24), Fed27=wi(27), Fed28=wi(28), cuts29=wi(29), Hikes36=wi(36), Two41=wi(41), hiking=wi(47), Stocks48=wi(48),
         quarter=wi(52), Then55=wi(55), cuts57=wi(57), buys60=wi(60), crash63=wi(63), half66=wi(66), From69=wi(69), cash73=wi(73),
         forty78=wi(78), About80=wi(80), Sept82=wi(82), bought85=wi(85), morning87=wi(87), two91=wi(91), Three94=wi(94), peaked=wi(99),
         Fed101=wi(101), cutting=wi(103), Stocks104=wi(104), falling=wi(106), The107=wi(107), scoreboard=wi(108), tw112=wi(112),
         Just114=wi(114), seventy116=wi(116), Doing120=wi(120), Tw124=wi(124), Dont128=wi(128), Fed131=wi(131), Dont132=wi(132),
         follow133=wi(133), either=wi(135))
T["rev1"] = T["tw112"] + 0.1
T["rev2"] = T["seventy116"] + 0.1
T["rev3"] = T["Tw124"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["Dont128"]; T["bigv"] = T["Dont132"]; T["money"] = T["Dont132"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["The107"]; T["Now"] = T["About80"]

for _k in ('Double','Thirteen','behind6','Caught','A','Or','never','B','One13','spring14','The18','promise20','ten21','doubling','seven28','Ten30','five41','racing','line45','Two46','eight48','falls','way','The55','double57','Nine','not62','seven63','Then64','gap','closing','Now','spring71','April','tw75','For77','seven84','touches','line91','Then92','tw94','knocks','below','Twenty99','The102','s67','The108','s70','The115','kept','word','Just120','schedule'):
    T.setdefault(_k, 0.0)
for _k in ('Jobs','day2','Unemp','half','sellq','Sell9','A','Or','B','Watch','alarm17','tw21','Its','Sahm','recession','alarm30','report','When36','rings','sells40','When41','quiet','buys46','Two48','eight50','rang52','May54','crash58','At59','bottom61','twice','Then67','twelve','ring73','Now','tw76','alarm78','It79','May82','seven','bottom87','He88','sold89','bought','f45','higher99','His','lead','Gone','Tw103','tw104','rang106','False_','stocks111','climbing','Buy114','s70','The121','s51','Great','spotting','Bad','timing','stocks134'):
    T.setdefault(_k, 0.0)
for _k in ('Eighty','buy1','signals','Follow','Trust','Sup11','A','Or','B','One17','ratio18','Sup22','popular','green','price','buy35','red','above','sell40','Two41','eight43','slipped','lost49','fourteen','market54','t37','By','March58','way','ahead','Then66','climbing','line73','flipping','Now','ratio78','Every','sell80','buy83','Three','four88','higher','Each','flip95','slice','After','August','thirteen','never','again','The108','s31','Just','s71','Green','red123','Same','leak'):
    T.setdefault(_k, 0.0)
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
for _k in ('A', 'A12', 'B', 'Day', 'Eighteen', 'Every', 'Fewer', 'Final', 'It53', 'Just116', 'Now', 'Or', 'Profit', 'SPY52', 'Ten46', 'The123', 'The127', 'The30', 'Tiny', 'Two0', 'Until', 'Verd', 'Wins', 'With', 'Without', 'Zero', 'bigv', 'buy40', 'close29', 'closing', 'dips', 'edge128', 'fires', 'five', 'follow', 'four56', 'four93', 'half', 'high', 'in84', 'isnt', 'line124', 'lines', 'loss', 'lost', 'low', 'money', 'nickel13', 'nickel75', 'out86', 'pivot', 'real', 'red72', 'rev1', 'rev2', 'rule31', 's1', 's70', 'safe', 'sell45', 'six', 'support', 'ten103', 'times', 'trades6', 'tw49', 'won'):
    T.setdefault(_k, 0.0)
for _k in ('A', 'A22', 'B', 'B37', 'Back80', 'Bad6', 'Eight69', 'Final', 'Final108', 'Four102', 'Fri5', 'Holding133', 'Just122', 'May86', 'Month126', 'Now', 'Or', 'Pay0', 'S25', 'Seventy124', 'The13', 'Tw110', 'Tw116', 'Tw55', 'Tw65', 'Tw72', 'Tw96', 'TwA21', 'TwB36', 'Two48', 'Up105', 'Verd', 'bad129', 'best135', 'better132', 'bigv', 'blowout', 'boom10', 'crash59', 'cut', 'eight50', 'ever17', 'fifteen118', 'follow', 'half64', 'hasnt', 'holds', 'jobloss', 'losses', 'lost', 'million94', 'minus89', 'money', 'morning101', 'nine106', 'owns', 'rep54', 'rev1', 'rev2', 'rev3', 'rides', 'safe', 'six2', 'still75', 'ten77', 'three42', 'twelve112', 'won', 'worst14', 'worst83'):
    T.setdefault(_k, 0.0)
