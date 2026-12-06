import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date'); C=d['Adj Close']; RC=d['Close'].values
tb=pd.read_csv('../ep56/dtb3.csv',parse_dates=['observation_date']).set_index('observation_date')['DTB3']
tb=pd.to_numeric(tb,errors='coerce').reindex(d.index.union(tb.index)).ffill().reindex(d.index).values/100
r=C.pct_change().fillna(0).values; n=len(r)
rec=np.maximum.accumulate(RC)
def run(L=3,th=0.20,er=0.0091):
    v=10000*(1-0.0005); mode=1; ev=[]; eq=np.zeros(n); eq[0]=v
    for i in range(1,n):
        if mode==1: v*=1+r[i]
        else: v*=1+L*r[i]-((L-1)*tb[i]+er)/252
        eq[i]=v
        if mode==1 and RC[i]<=rec[i]*(1-th): mode=L; v*=(1-0.0005); ev.append(('on',str(d.index[i].date())))
        elif mode==L and RC[i]>=rec[i]: mode=1; v*=(1-0.0005); ev.append(('off',str(d.index[i].date())))
    return eq,ev
one=10000*(1-0.0005)*C.values/C.values[0]
print('1x',one[-1])
for L in (2,3):
  for th in (0.1,0.15,0.2,0.3):
    eq,ev=run(L,th); i=np.argmin(eq/one); print(L,th,round(eq[-1]),'min ratio',round((eq/one).min(),2),d.index[i].date(),ev[:8])
