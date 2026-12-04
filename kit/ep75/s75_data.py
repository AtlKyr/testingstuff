AUDIO = "final_mix_75.wav"
_R = json.load(open("results75.json"))
_c = pd.read_csv("sim75.csv", index_col=0, parse_dates=True)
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
# ---- #75: floor-trader pivot points. S1 = 2P - H, P = (H+L+C)/3 of yesterday (adjusted OHLC). Low touches S1 -> buy at S1 (or at the
#      open if it opens below), sell at the close. 0.05%/side, cash 0%, SPY 2005-01-04 .. 2024. ACC = account, NOFEE = same trades, no fees.
ACC = SV; NOFEE = _c["nofee"].values
assert _R["trades"] == 2206 and round(_R["nofee"], -2) == 10100 and round(CL_V, -2) == 1100 and round(BH_V, -2) == 70900
assert _R["winrate"] < 0.5 and _R["red_years"] == 18 and round(_R["fire_share"] * 10) == 4 and _R["payments"] > 4000
YR75 = _R["yr"]


def wi(i):
    return WORDS[i]["start"]


_A = [(0,'Two'),(4,'six'),(6,'trades.'),(7,'Profit,'),(8,'A?'),(9,'Or'),(10,'loss,'),(11,'B?'),(12,'A'),(13,'nickel'),(16,'Day'),(20,'pivot'),
      (22,'lines'),(26,'high,'),(27,'low'),(29,'close.'),(30,'The'),(31,'rule:'),(34,'dips'),(38,'support'),(40,'buy.'),(43,'closing'),
      (45,'sell.'),(46,'Ten'),(49,'twenty'),(52,'SPY.'),(53,'It'),(54,'fires'),(56,'four'),(61,'Wins?'),(62,'Fewer'),(64,'half.'),
      (65,'Eighteen'),(72,'red.'),(73,'Now,'),(75,'nickel.'),(76,'Every'),(79,'five'),(84,'in'),(86,'out.'),(87,'Tiny.'),(88,'Until'),
      (93,'four'),(95,'times.'),(96,'Without'),(103,'ten'),(107,'Zero'),(109,'With'),(111,'one'),(116,'Just'),(119,'seventy'),
      (123,'The'),(124,'line'),(126,'real.'),(127,'The'),(128,'edge'),(129,"isn't.")]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Two0=wi(0), six=wi(4), trades6=wi(6), Profit=wi(7), A=wi(8), Or=wi(9), loss=wi(10), B=wi(11), A12=wi(12), nickel13=wi(13),
         Day=wi(16), pivot=wi(20), lines=wi(22), high=wi(26), low=wi(27), close29=wi(29), The30=wi(30), rule31=wi(31), dips=wi(34),
         support=wi(38), buy40=wi(40), closing=wi(43), sell45=wi(45), Ten46=wi(46), tw49=wi(49), SPY52=wi(52), It53=wi(53), fires=wi(54),
         four56=wi(56), Wins=wi(61), Fewer=wi(62), half=wi(64), Eighteen=wi(65), red72=wi(72), Now=wi(73), nickel75=wi(75), Every=wi(76),
         five=wi(79), in84=wi(84), out86=wi(86), Tiny=wi(87), Until=wi(88), four93=wi(93), times=wi(95), Without=wi(96), ten103=wi(103),
         Zero=wi(107), With=wi(109), s1=wi(111), Just116=wi(116), s70=wi(119), The123=wi(123), line124=wi(124), real=wi(126),
         The127=wi(127), edge128=wi(128), isnt=wi(129))
T["rev1"] = T["s1"] + 0.1
T["rev2"] = T["s70"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["The123"]; T["bigv"] = T["The127"]; T["money"] = T["The127"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["With"]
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
