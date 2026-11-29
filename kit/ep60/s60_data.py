AUDIO = "final_mix_60.wav"
_R = json.load(open("results60.json"))
_c = pd.read_csv("sim60.csv", index_col=0, parse_dates=True)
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
# ---- #60: Super Bowl indicator (NFC win -> own SPY until the next Super Bowl; AFC win -> cash)
CL_V = _R["final"]; BH_V = _R["bh"]
ROWS60 = _R["rows"]; MI60 = {int(k): v - _R["mi"]["2005"] for k, v in _R["mi"].items()}
Q_B08, Q_S09 = di("2008-02-04"), di("2009-02-02")
AFC_ROWS = [r for r in ROWS60 if r["w"] == "AFC"]
assert str(DATES[0].date()) == "2005-02-07" and DATES[MI60[2008]] == pd.Timestamp("2008-02-04")
assert _R["afc_n"] == 12 and _R["afc_up"] == 10 and _R["right"] == 8 and round(_R["r08"] * 100) == -40 and abs(_R["raw08"] + 0.40) < 0.02
assert round(CL_V, -2) == 11200 and round(BH_V, -3) == 71000 and _R["r0507"] > 0.2
assert [r["w"] for r in ROWS60[:4]] == ["AFC", "AFC", "AFC", "NFC"]


def wi(i):
    return WORDS[i]["start"]


_A = [(0, 'Twenty'), (1, 'Super'), (3, 'Can'), (8, 'Follow'), (11, 'A?'), (13, 'just'), (15, 'B?'), (16, 'One'), (17, 'upset'),
      (20, 'The'), (21, 'legend:'), (23, 'NFC'), (27, 'rise'), (31, 'AFC'), (35, 'fall.'), (36, 'So'), (42, 'NFC'), (44, 'Two'),
      (51, 'AFC,'), (52, 'AFC,'), (53, 'AFC.'), (55, 'sits'), (60, 'climbs'), (62, 'In'), (68, 'twelve'), (70, 'Stocks'), (74, 'ten'),
      (78, 'The'), (83, 'eight'), (88, 'Now,'), (90, 'upset.'), (91, 'February'), (96, 'Giants'), (99, 'unbeaten'), (101, 'NFC!'),
      (103, 'buys'), (106, 'Then'), (108, 'crash.'), (109, 'Forty'), (114, 'next'), (116, 'Twenty'), (119, 'Super'), (122, 'eleven'),
      (126, 'Just'), (128, 'seventy-one'), (130, 'Great'), (132, 'Terrible'), (133, 'signal.')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(Tw0=wi(0), Super=wi(1), Can=wi(3), Follow=wi(8), A=wi(11), just=wi(13), B=wi(15), One=wi(16), upset=wi(17), The=wi(20),
         legend=wi(21), NFC1=wi(23), rise=wi(27), AFC1=wi(31), fall=wi(35), So=wi(36), NFC2=wi(42), Two=wi(44), afc_a=wi(51),
         afc_b=wi(52), afc_c=wi(53), sits=wi(55), climbs=wi(60), In=wi(62), twelve=wi(68), Stocks=wi(70), ten=wi(74), The78=wi(78),
         eight=wi(83), Now=wi(88), upset2=wi(90), February=wi(91), Giants=wi(96), unbeaten=wi(99), NFCx=wi(101), buys=wi(103),
         Then=wi(106), crash=wi(108), Forty=wi(109), next_=wi(114), Tw116=wi(116), Super2=wi(119), eleven=wi(122), Just=wi(126),
         s71=wi(128), Verd=wi(130), Terrible=wi(132))
T["rev1"] = T["eleven"] + 0.1
T["rev2"] = T["s71"] + 0.1
T["follow"] = END + 0.1
T["big"] = T["Terrible"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]; T["Final"] = T["Tw116"]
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
