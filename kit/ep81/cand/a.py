import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
FEE=0.0005
sma=pd.Series(RC).rolling(200).mean().values
def run(X,back='sma',WU=200):
    sh=0;cash=10000.;eq=np.full(n,np.nan);sells=[];IN=np.zeros(n,bool)
    first=True
    for i in range(WU,n):
        if i>WU:
            if first: sh=cash*(1-FEE)/O[i];cash=0;first=False
            else:
                ext=RC[i-1]/sma[i-1]-1
                if sh>0 and ext>=X: cash=sh*O[i]*(1-FEE);sh=0;sells.append([i,None])
                elif sh==0 and ((back=='sma' and RC[i-1]<=sma[i-1]) or (back!='sma' and ext<=back)):
                    sh=cash*(1-FEE)/O[i];cash=0;sells[-1][1]=i
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,sells,IN
WU=200
bh=np.full(n,np.nan); bh[WU+1:]=10000*(1-FEE)*C[WU+1:]/O[WU+1]
print('bh',idx[WU+1].date(),bh[-1])
for X in (0.08,0.10,0.12,0.15,0.20):
  for back in ('sma',0.0,0.03,0.05):
    eq,s,IN=run(X,back)
    print(X,back,round(eq[-1]),len(s),round(IN[WU+1:].mean(),2))
eq,s,IN=run(0.10)
for a,b in s: print(idx[a].date(), idx[b].date() if b else None, round(O[b]/O[a]-1,3) if b else None, round(RO[b]/RO[a]-1,3) if b else None)
ext=RC/sma-1; print('max ext',np.nanmax(ext),idx[np.nanargmax(ext)].date())
