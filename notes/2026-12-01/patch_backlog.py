s=open('backlog_orig.md').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:60],s.count(a)); s=s.replace(a,b)
rep("**26, 27, 28, 29 ve 30 Kas: Chrome", "**26, 27, 28, 29, 30 Kas ve 1 Ara: Chrome")
rep("**1 Ara (tek): #64 A = V1, #65 B = V0, #66 C = V0.**", "1 Ara (tek): #64 V1 / #65 V0 / #66 V0. **2 Ara (çift): #67 A = V0, #68 B = V1, #69 C = V1.**")
news = """\n- **(2026-12-01, Salı):** 30 Kas kapanış S&P 500 +%0,65 → **7.344,73**, Kasım **−%3,1** (7.580,07 → 7.344,73 hesapla doğrulandı) = **üst üste 3. aylık kayıp, Nisan 2025'ten beri en uzun seri** (CappNotes \"per MarketWatch\"; CNBC başlığı \"third straight monthly loss\"); S&P ve Nasdaq **2008'den beri en kötü Kasım** (Motley Fool 30 Kas); Nasdaq 24.479,21 (Kasım −%3,8), Dow 50.823,73 (Kasım −%1,8) (Boston Report/CNBC). **WTI Kasım'da ~−%21, Mart 2020'den beri en büyük aylık düşüş; Brent −%18+** (CappNotes, Briefs, Boston Report–CNBC; WTI Ocak vadeli $82,40). VIX 21,96; 10 yıllık %4,93–4,94; dolar endeksi Kasım +%2,4; Bitcoin Haziran 2022'den beri en kötü ay. Takvim: 1 Ara ISM + JOLTS, 3 Ara Huang Senato ifadesi, 4 Ara Kasım istihdam raporu, FOMC 8–9 Ara (artırım tam fiyatlı). → A: \"Oil just crashed 20%: sell stocks?\" (#64, V1).\n\n**TUTMA EĞRİSİ"""
rep("\n\n**TUTMA EĞRİSİ", news)
rep("#62 %85 · #63 %83.", "#62 %85 · #63 %83 · #64 %86 · #65 %80 · #66 %85.")
rep('"HE WAS THERE. HE MISSED IT.". Tek başlık', '"HE WAS THERE. HE MISSED IT.", "ONE MORNING DID IT.", "HIS TWIN FLIPPED IT.", "ONE NUMBER BUSTS IT.". Tek başlık')
a=s.index("Son üretilen bölümler: #61"); b=s.index("## #64/#65/#66 için not")
s=s[:a]+"""Son üretilen bölümler: #64 (petrol −%20 → hisse sat, A, V1), #65 (ay efsanesi: yeni ayda al / dolunayda sat, B, V0), #66 (\"gaps always fill\" %1 boşluk kuralı, C, V0), 2026-12-01 — **üçü de üretildi ama YÜKLENEMEDİ (Chrome hatası, 6. gün); kullanıcıya elle yükleme için gönderildi.** Sıradaki numara: **#67** (A) / #68 (B) / #69 (C). 2 Aralık çift tarih → #67 A = **V0**, #68 B = **V1**, #69 C = **V1**.

"""+s[b:]
a=s.index("## #64/#65/#66 için not"); b=s.index("## İlk 2 saniye testi")
s=s[:a]+"""## #67/#68/#69 için not
- 1 Ara: ElevenLabs sorunsuz (800/811/742 kredi). Chrome: tek tarayıcı (2e2f69c6…, \"Browser 1\"), tabs_context \"No group with id: 3425984\", tabs_create \"no tab group\", navigate hata → yükleme yok; push en başta gönderildi. Yarın da İLK İŞ dene.
- Subscribr aylık arama hakkı 1 Ara'da YENİLENDİ (1 arama yapıldı) → yarın 2–4 arama yap.
- Trend adayları: 4 Ara istihdam raporu (tarihli) + Sahm kuralı birleşimi; 3 Ara Huang ifadesi (tek hisse verisi yok); dolar endeksi +%2,4 (FRED DTWEXBGS; #64 ile aynı \"makro tetikleyici\" mekaniği → en erken 4 Ara); \"üst üste 3 kırmızı ay\" (takvim-ay kuralı #58/#61 → en erken 3 Ara).
- Format notu: #64 KAZANAN (2008 çıkışı sayesinde, parametreye hassas), #65 ve #66 kaybeden. #61 ikiz + #65 ikiz → ikiz formatı birkaç gün dinlensin. #60 Super Bowl + #65 Ay → \"efsane\" formatı en erken 5 Ara.
- Gizli unsurlar: #64 bir gün (12 Ağu 2008), #65 bir kişi (ikiz/öteki yarı), #66 bir sayı (dolma oranı). Yarın: işlem, kural veya hafta.
- Müzik: #64 funk, #65 marimba, #66 synthwave → #67 ana stil lofi veya trap (son 3: funk/marimba/synthwave); #67–#69 üçü farklı.
- Supermetrics YT2 denenmedi (TRIAL_EXPIRED).

"""+s[b:]
row = """| #63 | 12-01 04:30 | C | **V1** | \"WORST DROP EVER: / -12%\" | \"Its worst drop ever: just twelve percent.\" | HYPE | ? | ? | ? | ? | Gün 14; A/B 3,3–5,2 sn, yarış \"B\"de %11; 49,4 sn; **elle yükleme bekliyor** |"""
new = row + """
| #64 | 12-01 | A | **V1** | \"OIL -20% / 13 TIMES / SINCE 2005\" | \"Oil just fell twenty percent. Thirteen times before.\" | HYPE | ? | ? | ? | ? | Gün 15; A/B 3,9–6,0 sn, yarış \"B\"de %12; 49,1 sn; **elle yükleme bekliyor** |
| #65 | 12-01 | B | **V0** | \"247 / FULL MOONS. / SELL?\" | \"Two hundred forty-seven full moons. Sell at every one?\" | HYPE | ? | ? | ? | ? | Gün 15; A/B 3,8–6,1 sn, yarış \"B\"de %12; 50,3 sn; **elle yükleme bekliyor** |
| #66 | 12-02 04:30 | C | **V0** | \"1% GAP DOWN. / ALWAYS FILLS?\" | \"A one percent gap down. Does it always fill?\" | HYPE | ? | ? | ? | ? | Gün 15; A/B 3,3–5,7 sn, yarış \"B\"de %12; 46,8 sn; **elle yükleme bekliyor** |"""
rep(row, new)
rep("#64 A V1 / #65 B V0 / #66 C V0 (1 Ara). Studio değerleri gelmediği için test sürüyor (30 Kas'ta #52/#53/#54 değerleri istendi).",
    "#64 A V1 / #65 B V0 / #66 C V0 (1 Ara) · #67 A V0 / #68 B V1 / #69 C V1 (2 Ara). Studio değerleri gelmediği için test sürüyor (1 Ara'da #55/#56/#57 değerleri istendi).")
rep("### 2026-11-15 … 2026-11-30 (üretim günleri)\n", """### 2026-12-01
- Aylık hak YENİLENDİ. \"stock market December what to do now\" (Shorts ≤90 sn, 21 gün, outlier ≥2,5): örneklem \"winner_dense\". Brian Feroldi \"Is NVIDIA cheap or expensive at $161?\" (74 sn, 186,7K, 3,7×), Stock Market Analyst \"US Stock Market CRASHES! Nasdaq Down 10%…\" (83 sn, 3,6×), Fox Business \"This will be a 'MONUMENTAL' week…\" (3,6×), Braiden Shaw \"Is NVIDIA Stock a Buy Right Now?\" (20,7K, 3,4×, 44 yorum), Call to Leap \"How I Would Invest $10,000 in 2027\" (87K, 2,8×, 317 yorum). Ders: tek soru + somut fiyat/rakam (\"at $161?\", \"$10,000 in 2027\") ve \"şimdi al mı?\" soruları yorum topluyor; haftalık çöküş özetleri çalışıyor.

### 2026-11-15 … 2026-11-30 (üretim günleri)
""")
o63 = s[s.index("- #63 (C) Keltner"):]; o63 = o63[:o63.index("\n")+1]
rep(o63, o63 + """- #64 (A) Petrol (WTI) 21 günde ≤ −%20 → SPY sat, 3 ay (63 işlem günü) bekle, her yeni sinyalde süre yenilenir (TREND, V1): **$98,255 vs $70,214 (KAZANDI)**; max DD −%21 vs −%55; 11 satış (5 ucuza, 5 pahalıya, 1 aynı); 13 petrol çöküşü (2005–2024); gizli unsur = 12 Ağu 2008 satışı (petrol rekordan −%21) → 20 Nis 2009'da üçte bir ucuza geri (adj −%33 / ham −%34); 2008 satışları olmadan $65,413; Ağustos yerine Ekim 2008'de satsa $71,205; −%15 eşik $37,096, −%25 $58,971, 6 ay bekleme $64,418 → parametreye hassas; kapak \"ONE MORNING DID IT.\"; funk → lofi → trap → funk.
- #65 (B) Ay efsanesi: yeni aydan sonraki açılışta al, dolunaydan sonraki açılışta sat (PyEphem, UTC) (V0): **$7,829 vs $70,214**; 247 dolunay/işlem, döngülerin %55'i kazandı; ücretsiz $10,028 (yerinde saydı); tersini yapan ikiz $54,328; en kötü döngüler Eki 2008 −%14, Ara 2018 −%10, 2022 yılı −%22; gizli unsur = \"ayın öteki yarısı\" (ikiz); kapak \"HIS TWIN FLIPPED IT.\"; marimba → trap → lofi → marimba.
- #66 (C) \"Gaps always fill\": SPY açılışı dünkü kapanışın ≥%1 altındaysa açılışta al, gün içinde dünkü kapanışa dönerse orada sat, dönmezse kapanışta sat (V0): **$16,603 vs $70,214**; 256 boşluk, sadece 101'i (%39,5) aynı gün doldu; 2008'de 43 boşluk; en kötü 15 Eki 2008 −%7,7; aynı boşlukları kapanışa kadar tutmak $6,584; ücretsiz $21,449; eşik %0,5…%2 hepsi $12K–$16,6K; piyasada 256 gün (%5); gizli unsur = tek sayı (dolma oranı 10'da 4); kapak \"ONE NUMBER BUSTS IT.\"; synthwave → trap → lofi → synthwave.
""")
rep("## Son bölümler — linkler ve başlıklar (ayrıntı bölüm dokümanlarında)\n", """## Son bölümler — linkler ve başlıklar (ayrıntı bölüm dokümanlarında)
- #64 (A, 1 Ara 17:30 planı) — YÜKLENMEDİ (elle) · Başlık: Oil Just Crashed 20%. Should You SELL Stocks? · Hook (V1): \"Oil just fell twenty percent. Thirteen times before. Sell stocks, A? Or hold, B? One summer morning decides this.\"
- #65 (B, 1 Ara 23:30 planı) — YÜKLENMEDİ · Başlık: I Traded Every Full Moon for 20 YEARS. Does It Work? · Hook (V0): \"Two hundred forty-seven full moons. Sell at every one? Follow the moon, A? Or just hold, B? The other half of the month holds the answer.\"
- #66 (C, 2 Ara 04:30 planı) — YÜKLENMEDİ · Başlık: Wall Street Says Gaps ALWAYS Fill. I Tested 256 of Them · Hook (V0): \"A one percent gap down. Does it always fill? Trade the fill, A? Or just hold, B? One number busts this whole rule.\"
""")
m63 = s[s.index("- #63 (C): trap → lofi"):]; m63 = m63[:m63.index("\n")+1]
rep(m63, m63 + """- #64 (A): funk → lofi (\"His exits\", 20,6 sn) → trap (\"Oil is plunging\", 29,2 sn) → funk (skor, 39,8 sn) ✔
- #65 (B): marimba → trap (Ekim 2008, 17,9 sn) → lofi (\"Now, that other half\", 28,8 sn) → marimba (skor, 38,1 sn) ✔
- #66 (C): synthwave → trap (15 Ekim 2008, 21,2 sn) → lofi (\"about that one number\", 29,1 sn) → synthwave (skor, 37,5 sn) ✔
""")
rep("- [ ] **2026-12-04** — YENİ:", """- [x] **2026-12-01** — Kasım'ın kapanışı (S&P −%3,1, 3. kırmızı ay, 2008'den beri en kötü Kasım) yerine petrol −%21 açısı → #64.
- [ ] **2026-12-17/18** — YENİ: **Quad witching** (18 Ara, Aralık opsiyon vadesi; \"vade haftasından sonraki hafta düşer\" inancı): üç ayda bir 3. Cuma kapanışında sat, 1 hafta sonra geri al. 0. kare: V1 \"[N] WITCHING FRIDAYS / SINCE 2005\" · V0 \"QUAD WITCHING / SELL?\".
- [ ] **2026-12-04** — YENİ:""")
rep("- [x] 2026-11-30 → #63 (slot C) **Keltner Channel breakout**\n", """- [x] 2026-11-30 → #63 (slot C) **Keltner Channel breakout**
- [x] 2026-12-01 → #64 (slot A) **\"Oil just crashed 20%: sell stocks?\"** — TREND (FRED DCOILWTICO, kit/ep64/wti.csv)
- [x] 2026-12-01 → #65 (slot B) **Moon legend: buy new moon, sell full moon** (ephem)
- [x] 2026-12-01 → #66 (slot C) **\"Gaps always fill\"** (1% gap-down → hedef dünkü kapanış)
- [ ] YENİ (2026-12-01, #64'ten): **\"Oil spikes 20% in a month: sell stocks?\"** (petrolün tersi uç; #64 mekaniği → en erken 8 Ara). 0. kare: V1 \"OIL +20%: [N] TIMES\".
- [ ] YENİ (2026-12-01, #65'ten): **\"Full moon vs new moon WEEK\"** (sadece dolunay haftası / yeni ay haftası, akademik Dichev-Janes penceresi ±7 gün) — efsane formatı dinlensin (en erken 8 Ara).
- [ ] YENİ (2026-12-01, #66'dan): **\"Gap-UP: fade it or ride it?\"** (≥%1 yukarı açılışta aç-kapa; #40 ile ilişkili) · **\"Gaps fill eventually? Days until the fill\"** (dolana kadar tut: bekleme süresi dağılımı). 0. kare: V1 \"[N] GAPS / [M] NEVER FILLED IN A MONTH\".
- [ ] YENİ (trend, 2026-12-01): **\"3 red months in a row: buy the 4th?\"** (S&P Eyl–Kas 2026 üst üste 3 kayıp; takvim-ay dinlenmesi → en erken 3 Ara). 0. kare: V0 \"3 RED MONTHS / BUY NOW?\".
- [ ] YENİ (trend, 2026-12-01): **\"Strong dollar month (+2%): sell stocks?\"** (FRED DTWEXBGS, 2006+) — en erken 4 Ara.
""")
rep("- [x] Keltner Channel kırılması → #63 (2026-11-30 üretim, 1 Ara 04:30 planı, slot C, V1) — $15,911 vs $71,666; trap→lofi→trap; YÜKLENMEDİ (elle)",
"""- [x] Keltner Channel kırılması → #63 (2026-11-30 üretim, 1 Ara 04:30 planı, slot C, V1) — $15,911 vs $71,666; trap→lofi→trap; YÜKLENMEDİ (elle)
- [x] Petrol −%20 → hisse sat → #64 (2026-12-01, slot A, V1) — $98,255 vs $70,214 (kazandı); funk→lofi→trap→funk; YÜKLENMEDİ (elle)
- [x] Ay efsanesi → #65 (2026-12-01, slot B, V0) — $7,829 vs $70,214 (ikiz $54,328); marimba→trap→lofi→marimba; YÜKLENMEDİ (elle)
- [x] \"Gaps always fill\" → #66 (2026-12-01 üretim, 2 Ara 04:30 planı, slot C, V0) — $16,603 vs $70,214; synthwave→trap→lofi→synthwave; YÜKLENMEDİ (elle)""")
open('short-backlog.md','w').write(s); print(len(s))
