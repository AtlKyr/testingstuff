import sys; sys.path.insert(0,'..'); from gen_data import gen
defaults = '''EQ80 = SV; RAT80 = np.ones(N); LEAD80 = np.zeros(N); W_V = 1.0
G08 = G20 = G24 = dict(fri="2008-10-10", mon="2008-10-13", fri_r=-0.02, gap=0.0, gap_raw=0.0); FRI80 = [1]
I_F08 = I_M08 = I_F20 = I_M20 = I_F24 = I_M24 = 1
'''
new = '''# ---- #81: Three white soldiers / three black crows on RAW candles (3 strong candles in a row: body > 50% of the day's range, closes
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
'''
gen(80, 81, defaults, new)
