import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index
yr=idx.year; prevclose={}
ye=d['Adj Close'].groupby(yr).last()
FEE=0.0005
def run(th):
    sh=10000*(1-FEE)/O[0]; cash=0; ev=[]
    for i in range(len(C)-1):
        y=yr[i]; base=ye.get(y-1, None)
        if base is None: base=O[0]
        ytd=C[i]/base-1
        if sh>0 and ytd<=th:
            cash=sh*O[i+1]*(1-FEE); sh=0; ev.append(('sell',str(idx[i+1].date()), round(ytd*100,1)))
        elif sh==0 and yr[i+1]!=y:
            sh=cash*(1-FEE)/O[i+1]; cash=0; ev.append(('buy',str(idx[i+1].date())))
    return round(sh*C[-1] if sh>0 else cash), ev
for th in [-0.05,-0.08,-0.1,-0.15,-0.2]:
    fin,ev=run(th); print(th,fin,[e for e in ev if e[0]=='sell'])
