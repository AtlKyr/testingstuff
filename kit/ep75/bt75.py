# #75 Floor-trader pivot points: S1 = 2*P - H with P = (H+L+C)/3 of yesterday (adjusted OHLC). If today's low touches S1, buy at S1
# (limit; at the open if it opens below S1), sell at today's close. 0.05% per side, cash 0%, SPY 2005-2024.
import pandas as pd, numpy as np, json
d = pd.read_csv('../spy.csv', parse_dates=['Date']).set_index('Date')
f = (d['Adj Close'] / d['Close']).values
O = d.Open.values * f; H = d.High.values * f; L = d.Low.values * f; C = d['Adj Close'].values; idx = d.index; N = len(d)
P = (H + L + C) / 3; S1 = 2 * P - H
def run(cost):
    v = 10000.; eq = np.full(N, 10000.); n = 0; w = 0; yr = {}; tr = []
    for i in range(1, N):
        if L[i] <= S1[i - 1]:
            e = min(O[i], S1[i - 1]); rr = (C[i] / e) * (1 - cost) ** 2 - 1; v *= 1 + rr; n += 1; w += rr > 0
            yr.setdefault(int(idx[i].year), []).append(rr); tr.append(i)
        eq[i] = v
    return v, eq, n, w, yr, tr
v, eq, n, w, yr, tr = run(0.0005)
v0, eq0, n0, w0, _, _ = run(0.0)
v1 = run(0.0001)[0]; v2 = run(0.001)[0]
bh = 10000 * (1 - 0.0005) / O[1] * C; bh[0] = 10000
R = dict(final=float(v), nofee=float(v0), bh=float(bh[-1]), trades=n, wins=int(w), winrate=round(w / n, 4), days=N - 1,
         fire_share=round(n / (N - 1), 4), payments=2 * n, fee1bp=float(v1), fee10=float(v2),
         yr={y: round(float(np.prod(1 + np.array(r)) - 1), 4) for y, r in yr.items()})
R['red_years'] = sum(1 for y, r in R['yr'].items() if r < 0)
R['mdd'] = float((eq / np.maximum.accumulate(eq) - 1).min())
R['nofee_winrate'] = round(w0 / n0, 4)
json.dump(R, open('results75.json', 'w'), indent=1)
pd.DataFrame(dict(eq=eq, bh=bh, nofee=eq0, IN=np.zeros(N, int)), index=idx).to_csv('sim75.csv')
print(json.dumps({k: v for k, v in R.items() if k != 'yr'}, indent=0)); print(R['yr'])
