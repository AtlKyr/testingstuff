import sys; sys.path.insert(0,'..'); from gen_data import gen
defaults = '''EQ79 = SV; IN79 = INN; SMA79 = CL; EXT79 = np.zeros(N); B_V = 1.0
ROWS79 = [dict(s="2009-07-24", b="2010-05-21", adj=0.0, raw=0.0, months=1.0, ext=0.1)] * 9
S79 = [1] * 9; B79 = [2] * 9; I_LAST79 = I_S13 = I_S20b = I_LOW79 = 1; RAWSMA79 = RAWC
'''
new = '''# ---- #80: "Scary Fridays": SPY Friday adj close <= -1% vs the prior close -> sell at that close, buy back at the next session's open.
#      0.05%/side, cash 0%, $10,000 at the 2005-01-03 close vs buy & hold from the same close.
EQ80 = SV; RAT80 = _c["ratio"].values; LEAD80 = (RAT80 - 1) * 100
W_V = _R["final"]; BH_V = _R["bh"]; CL_V = W_V
assert round(W_V, -2) == 72600 and round(BH_V, -2) == 70900 and _R["sells"] == 132 and _R["lower"] == 60 and _R["higher"] == 72
assert _R["no2020"] < BH_V and _R["no2024"] < BH_V and _R["last_behind"] == "2024-08-02"
G08 = _R["g2008-10-10"]; G20 = _R["g2020-03-06"]; G24 = _R["g2024-08-02"]
FRI80 = [di(g["fri"]) for g in _R["rows"]]
I_F08 = di("2008-10-10"); I_M08 = di("2008-10-13"); I_F20 = di("2020-03-06"); I_M20 = di("2020-03-09"); I_F24 = di("2024-08-02"); I_M24 = di("2024-08-05")


def wi(i):
    return WORDS[i]["start"]


_A = [(0,'A'),(2,'thirty-two'),(4,'Fridays.'),(5,'Sell'),(9,'A?'),(10,'Or'),(13,'B?'),(14,'One'),(15,'August'),(16,'Monday'),(20,'The'),
      (21,'rule:'),(31,'Friday,'),(32,'sell'),(35,'close.'),(36,'Buy'),(39,"Monday's"),(41,'Ten'),(48,'October'),(53,'sells,'),(55,'Monday'),
      (57,'six'),(60,'For'),(63,'trails.'),(64,'Mondays'),(67,'coin'),(69,'Then'),(70,'March'),(73,'Friday,'),(75,'sells.'),(76,'Monday'),
      (78,'down'),(80,'seven'),(83,'jumps'),(85,'He'),(86,'slips'),(89,'Now,'),(91,'August'),(93,'August'),(96,'Friday,'),(98,'sells.'),
      (99,'Overnight,'),(100,'Tokyo'),(102,'Monday'),(104,'down'),(106,'four'),(108,'He'),(109,'never'),(112,'Final'),(114,'Sat'),
      (116,'seventy'),(120,'Weekend'),(122,'seventy-two'),(126,'Weekend'),(128,'won,'),(131,'hair.'),(132,'Two'),(133,'Mondays')]
for _i, _w in _A:
    assert WORDS[_i]["text"] == _w, (_i, WORDS[_i]["text"], _w)
T = dict(A0=wi(0), f132=wi(2), Fridays4=wi(4), Sell5=wi(5), A=wi(9), Or=wi(10), B=wi(13), One14=wi(14), Aug15=wi(15), Mon16=wi(16),
         The20=wi(20), rule21=wi(21), Fri31=wi(31), sell32=wi(32), close35=wi(35), Buy36=wi(36), Mons39=wi(39), Ten41=wi(41),
         Oct48=wi(48), sells53=wi(53), Mon55=wi(55), six57=wi(57), For60=wi(60), trails63=wi(63), Mondays64=wi(64), coin67=wi(67),
         Then69=wi(69), March70=wi(70), Fri73=wi(73), sells75=wi(75), Mon76=wi(76), down78=wi(78), seven80=wi(80), jumps=wi(83),
         He85=wi(85), slips=wi(86), Now89=wi(89), Aug91=wi(91), Aug93=wi(93), Fri96=wi(96), sells98=wi(98), Overnight=wi(99),
         Tokyo=wi(100), Mon102=wi(102), down104=wi(104), four106=wi(106), He108=wi(108), never109=wi(109), Final112=wi(112),
         Sat114=wi(114), seventy116=wi(116), Weekend120=wi(120), sevtwo=wi(122), Weekend126=wi(126), won128=wi(128), hair=wi(131),
         Two132=wi(132), Mondays133=wi(133))
T["rev1"] = T["seventy116"] + 0.1
T["rev2"] = T["sevtwo"] + 0.1
T["follow"] = END + 0.1
T["Verd"] = T["Weekend126"]; T["bigv"] = T["Two132"]; T["money"] = T["Two132"]; T["won"] = T["Verd"]; T["safe"] = T["Verd"]; T["lost"] = T["Verd"]
T["Final"] = T["Final112"]; T["Now"] = T["Now89"]; T["rev3"] = T["rev2"]
'''
gen(79, 80, defaults, new)
