import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
FEE=0.0005
def run(W=252,mode='low'):
    lo=pd.Series(RC).rolling(W).min().values; hi=pd.Series(RC).rolling(W).max().values
    sh=0;cash=10000.;tr=[];eq=np.full(n,np.nan)
    for i in range(W,n):
        if i>W:
            j=i-1
            if sh==0 and RC[j]<=lo[j]: sh=cash*(1-FEE)/O[i];cash=0;b=i
            elif sh>0 and RC[j]>=hi[j]: cash=sh*O[i]*(1-FEE);sh=0;tr.append((idx[b].date(),idx[i].date(),round(O[i]/O[b]-1,3),i-b))
        eq[i]=sh*C[i] if sh>0 else cash
    return eq,tr
WU=252
bh=10000*(1-FEE)*C[WU+1:]/O[WU+1]; print('bh',idx[WU+1].date(),bh[-1])
for W in (126,252,504):
    eq,tr=run(W); print(W,round(eq[-1]),len(tr)); 
    for t in tr: print('  ',t)
