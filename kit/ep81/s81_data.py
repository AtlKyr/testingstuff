AUDIO = "final_mix_81.wav"
_R = json.load(open("results81.json"))
_c = pd.read_csv("sim81.csv", index_col=0, parse_dates=True)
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
# ---- #77 defaults (chained scene code)
EQ77 = SV; IN77 = INN; F_V = OPP_V = 1.0; HIKE_I = CUT_I = []; FEDV = np.zeros(N)
F_B07 = F_TOP = F_LOW = F_S15 = F_B19 = F_S22 = F_B24 = 1
# ---- #78 defaults (chained scene code)
EQ78 = SV; IN78 = INN; COP = np.zeros(N); K_V = NEV_V = 1.0
K0 = K_B09 = K_S10 = K_B23 = K_S24 = K_LOW = 1
# ---- #79 defaults (chained scene code)
EQ79 = SV; IN79 = INN; SMA79 = CL; EXT79 = np.zeros(N); B_V = 1.0
ROWS79 = [dict(s="2009-07-24", b="2010-05-21", adj=0.0, raw=0.0, months=1.0, ext=0.1)] * 9
S79 = [1] * 9; B79 = [2] * 9; I_LAST79 = I_S13 = I_S20b = I_LOW79 = 1; RAWSMA79 = RAWC

# ---- #80 defaults (chained scene code)
EQ80 = SV; RAT80 = np.ones(N); LEAD80 = np.zeros(N); W_V = 1.0
G08 = G20 = G24 = dict(fri="2008-10-10", mon="2008-10-13", fri_r=-0.02, gap=0.0, gap_raw=0.0); FRI80 = [1]
I_F08 = I_M08 = I_F20 = I_M20 = I_F24 = I_M24 = 1

# ---- #81: Three white soldiers / three black crows on RAW candles (3 strong candles in a row: body > 50% of the day's range, closes
#      rising / falling) -> buy / sell at the next open. 0.05%/side, cash 0%, $10,000 from 2005-01-06 vs buy & hold from the same open.
EQ81 = SV; IN81 = INN; SO81 = _c["so"].values.astype(bool); CR81 = _c["cr"].values.astype(bool)
K_V81 = _R["final"]; BH_V = _R["bh"]; CL_V = BH_V
assert round(K_V81, -2) == 60300 and round(BH_V, -2) == 72100 and _R["crows"] == 23 and 1.5 < _R["max_ratio"] < 1.6
TR81 = _R["trades_list"]
SELL81 = [di(t_["s"]) for t_ in TR81 if t_["s"]]; BUY81 = [di(t_["b"]) for t_ in TR81]
I_S08 = di("2008-01-02"); I_B09 = di("2009-01-05"); I_N08 = di("2008-11-20"); I_S22 = di("2022-06-14"); I_B22 = di("2022-09-12")
I_L22 = di("2022-06-17"); I_H22 = di("2022-08-16"); I_S23a = di("2023-05-05"); I_S23b = di("2023-08-18"); I_LEADEND = di("2022-07-21")


def wi(i):
    return WORDS[i]["start"]


_A = [(0,'Twenty-three'),(2,'crows'),(5,'years.'),(6,'Follow'),(9,'A?'),(10,'Or'),(13,'B?'),(14,'Watch'),(16,'flock'),(18,'June.'),
      (19,'Three'),(21,'green'),(29,'soldiers":'),(30,'buy.'),(31,'Three'),(33,'red'),(38,'crows":'),(39,'sell.'),(40,'Ten'),(47,'New'),
      (52,'seven:'),(53,'crows.'),(55,'sells,'),(57,'sits'),(61,'crash'),(63,'By'),(64,'November,'),(66,'fifty'),(69,'Then'),(71,'stays'),
      (75,'fourteen'),(77,'Now,'),(79,'June'),(81,'June'),(83,'twenty-two.'),(84,'Three'),(88,'sells,'),(89,'days'),(92,'seventeen'),
      (94,'bounce.'),(95,'He'),(96,'buys'),(99,'September,'),(100,'higher.'),(101,'Then'),(104,'false'),(105,'alarms'),(108,'twenty-three.'),
      (109,'Final'),(111,'Crows:'),(112,'sixty'),(116,'Just'),(118,'seventy-two'),(122,'The'),(124,'called'),(126,'crash.'),(127,'Then'),
      (129,'cried'),(130,'wolf.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(T23=wi(0), crows2=wi(2), years5=wi(5), Follow=wi(6), A=wi(9), Or=wi(10), B=wi(13), Watch=wi(14), flock16=wi(16), June18=wi(18),
         Three19=wi(19), green21=wi(21), soldiers=wi(29), buy30=wi(30), Three31=wi(31), red33=wi(33), crows38=wi(38), sell39=wi(39),
         Ten40=wi(40), New47=wi(47), seven52=wi(52), crows53=wi(53), sells55=wi(55), sits57=wi(57), crash61=wi(61), By63=wi(63),
         Nov64=wi(64), fifty66=wi(66), Then69=wi(69), stays71=wi(71), fourteen=wi(75), Now77=wi(77), June79=wi(79), June81=wi(81),
         tw83=wi(83), Three84=wi(84), sells88=wi(88), days89=wi(89), seventeen=wi(92), bounce=wi(94), He95=wi(95), buys96=wi(96),
         Sept99=wi(99), higher100=wi(100), Then101=wi(101), false104=wi(104), alarms=wi(105), tw108=wi(108), Final109=wi(109),
         Crows111=wi(111), sixty=wi(112), Just116=wi(116), sevtwo118=wi(118), The122=wi(122), called=wi(124), crash126=wi(126),
         Then127=wi(127), cried=wi(129), wolf=wi(130))
T["rev1"] = T["sixty"] + 0.1
T["rev2"] = T["sevtwo118"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["The122"]; T["bigv"] = T["Then127"]; T["money"] = T["Then127"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["Final109"]; T["Now"] = T["Now77"]; T["rev3"] = T["rev2"]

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
for _k in ('A', 'About80', 'B', 'Doing120', 'Dont128', 'Dont132', 'Fed1', 'Fed101', 'Fed131', 'Fed27', 'Fed28', 'Fifty0', 'Final', 'Follow4', 'From69', 'Hikes36', 'Just114', 'Now', 'Obey', 'One14', 'Or', 'Sept15', 'Sept82', 'Stocks104', 'Stocks48', 'The107', 'The21', 'Then55', 'Three94', 'Tw124', 'Two41', 'Verd', 'bigv', 'bought85', 'buys60', 'cash73', 'crash63', 'cuts29', 'cuts57', 'cutting', 'dont24', 'either', 'falling', 'follow', 'follow133', 'forty78', 'half66', 'hiking', 'lost', 'money', 'morning87', 'peaked', 'quarter', 'rev1', 'rev2', 'rev3', 'safe', 'scoreboard', 'seventy116', 'tw112', 'two91', 'won'):
    T.setdefault(_k, 0.0)
for _k in ('A','And86','B','Buy121','Coppock','Eighty','Final','Final108','Great','July','Just115','Meanwhile','Now','One11','Or','Spring','Ten52','Terrible','The22','The35','The95','Then59','Trust5','Trust6','Two0','Verd','bigv','bottom37','bottom69','buy_r','crash61','eighteen','fifty','first','follow','grief','keeps','later','lost','money','quadruples','rev1','rev2','rev3','rule36','safe','sell17','sell42','sell_r','sells','seven58','sig137','sixteen','thirteen','twice','won'):
    T.setdefault(_k, 0.0)
for _k in ('A','AI93','And63','B','Back35','Circle','Dec18','Dec88','Dec90','Final','Final114','Getting','Just120','No54','Not109','Now','Now86','Nv0','Or','Sell5','Sell8','Selling','Ten43','The20','The99','Then50','Twice','Verd','alarm','bigv','bubble7','cheaper','crash62','easy','eight3','eight53','eight70','five49','five68','follow','fortytwo','hard','hype','line42','lost','money','never103','odd','pays','rev1','rev2','rev3','rides','rule21','safe','sell34','sells98','seventy','sinks39','soaring','ten28','tw113','tw92','twoh','won','year81'):
    T.setdefault(_k, 0.0)
for _k in ('A','A0','Aug15','Aug91','Aug93','B','Buy36','Final','Final112','For60','Fri31','Fri73','Fri96','Fridays4','He108','He85','March70','Mon102','Mon16','Mon55','Mon76','Mondays133','Mondays64','Mons39','Now','Now89','Oct48','One14','Or','Overnight','Sat114','Sell5','Ten41','The20','Then69','Tokyo','Two132','Verd','Weekend120','Weekend126','bigv','close35','coin67','down104','down78','f132','follow','four106','hair','jumps','lost','money','never109','rev1','rev2','rev3','rule21','safe','sell32','sells53','sells75','sells98','seven80','seventy116','sevtwo','six57','slips','trails63','won','won128'):
    T.setdefault(_k, 0.0)
