# #74 "Stocks double every 7 years" (10%/yr promise, rule of 72) vs $10,000 in SPY (dividends reinvested), 2005-2024
import pandas as pd, numpy as np, json
d = pd.read_csv('../spy.csv', parse_dates=['Date']).set_index('Date')
f = d['Adj Close'] / d['Close']; O = (d.Open * f).values; C = d['Adj Close'].values; idx = d.index; N = len(d)
v = 10000 * (1 - 0.0005) / O[0] * C
yrs = np.asarray((idx - idx[0]).days / 365.25)
prom = 10000 * 1.10 ** yrs
ahead = v >= prom
R = dict(final=float(v[-1]), prom=float(prom[-1]))
# last day ahead before the long drought, first day back
behind_start = None
for i in range(1, N):
    if ahead[i - 1] and not ahead[i] and idx[i].year == 2007 and idx[i].month == 11: behind_start = i
i = behind_start
while not ahead[i]: i += 1
R['behind_from'] = str(idx[behind_start].date()); R['caught'] = str(idx[i].date())
R['behind_years'] = round(float((idx[i] - idx[behind_start]).days / 365.25), 2)
i2 = int(np.argmax(v >= 20000)); R['double_date'] = str(idx[i2].date()); R['double_years'] = round(float(yrs[i2]), 2)
i4 = int(np.argmax(v >= 40000)); R['quad_date'] = str(idx[i4].date()); R['quad_years'] = round(float(yrs[i4]), 2)
im = int(np.argmin(v / prom)); R['worst_ratio'] = round(float(v[im] / prom[im]), 4); R['worst_date'] = str(idx[im].date())
# behind again in 2022?
j = int(np.argmax((idx.year == 2022) & (~ahead))); R['behind22'] = str(idx[j].date())
k = j
while not ahead[k]: k += 1
R['ahead24'] = str(idx[k].date())
R['last_flip'] = str(idx[np.where(np.diff(ahead.astype(int)) != 0)[0][-1] + 1].date())
# rolling 7.2-year windows that doubled
cnt = tot = 0
for a in range(N):
    b = np.searchsorted(idx, idx[a] + pd.Timedelta(days=int(7.2 * 365.25)))
    if b >= N: break
    tot += 1; cnt += C[b] / O[a] >= 2
R['win72'] = int(cnt); R['win72_tot'] = int(tot); R['win72_pct'] = round(cnt / tot, 4)
R['cagr'] = round(float((v[-1] / 10000) ** (1 / yrs[-1]) - 1), 4)
json.dump(R, open('results74.json', 'w'), indent=1)
pd.DataFrame(dict(eq=v, bh=prom, IN=np.ones(N, int)), index=idx).to_csv('sim74.csv')
print(json.dumps(R, indent=0))
