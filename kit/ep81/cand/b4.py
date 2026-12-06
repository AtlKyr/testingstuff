import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
FEE=0.0005
bh=10000*(1-FEE)*C/O[0]
def run(mult=2.0,frac=0.5):
    sh=10000*(1-FEE)/O[0]; cash=0.; ref=10000.; ev=[]
    for i in range(1,n):
        v=sh*C[i-1]
        if v>=ref*mult:   # signal at close i-1 -> sell frac at open i
            q=sh*frac; cash+=q*O[i]*(1-FEE); sh-=q; ev.append((str(idx[i].date()),round(q*O[i]),round(sh*O[i]))); ref=sh*O[i]
    return sh*C[-1]+cash, cash, ev
print('bh',bh[-1])
for m,fr in ((2,0.5),(2,1/3),(1.5,0.5),(3,0.5),(2,0.25)):
    v,c,ev=run(m,fr); print(m,fr,round(v),round(c),ev)
