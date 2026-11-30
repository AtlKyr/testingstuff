import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; H=(d['High']*f).values; L=(d['Low']*f).values; V=(d['Volume'] if 'Volume' in d else d.iloc[:,-1]).values; idx=d.index; n=len(C)
FEE=0.0005
def run(sig, fee=FEE, start=60):
    sh=0; cash=10000.0; eq=np.zeros(n); tr=[]; IN=np.zeros(n,bool)
    for i in range(n):
        if i>start and sh==0 and sig[i-1]==1: sh=cash*(1-fee)/O[i]; cash=0; buy=O[i]; bi=i
        elif i>start and sh>0 and sig[i-1]==-1: cash=sh*O[i]*(1-fee); sh=0; tr.append((bi,i,O[i]/buy-1))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,tr,IN
def rep(name,sig,start=60):
    eq,tr,IN=run(sig,start=start); print(name,round(eq[-1]),len(tr),round(np.mean([t[2]>0 for t in tr]) if tr else 0,3),round(IN.mean(),3), 'mdd',round((eq/np.maximum.accumulate(eq)-1).min(),3))
s=pd.Series(C,index=idx)
# keltner 20 EMA +-2 ATR breakout (buy close>upper, sell close<ema)
ema=s.ewm(span=20,adjust=False).mean().values
tr_=np.maximum(H-L,np.maximum(abs(H-np.r_[C[0],C[:-1]]),abs(L-np.r_[C[0],C[:-1]])))
atr=pd.Series(tr_).ewm(span=10,adjust=False).mean().values
sig=np.zeros(n); sig[C>ema+2*atr]=1; sig[C<ema]=-1; rep('keltner breakout',sig)
sig=np.zeros(n); sig[C<ema-2*atr]=1; sig[C>ema]=-1; rep('keltner meanrev',sig)
# 12m momentum monthly
m=s.resample('ME').last(); mom=(m/m.shift(12)-1)
ms=pd.Series(np.where(mom>0,1,-1),index=m.index); ms[mom.isna()]=0
sm=np.zeros(n)
for dt,v in ms.items():
    i=np.searchsorted(idx,dt,side='right')-1; sm[i]=v
rep('12m mom',sm,start=252)
# volume capitulation: red day, vol>2x 50d avg -> buy, hold 21 days
va=pd.Series(V).rolling(50).mean().values
ev=np.where((C<np.r_[C[0],C[:-1]])&(V>2*va))[0]; print('capit events',len(ev))
sig=np.zeros(n); hold=0
for i in range(n):
    if i in set(ev): hold=21
    if hold>0: sig[i]=1; hold-=1
    else: sig[i]=-1
rep('capitulation 21d',sig)
# ADX 14 >25 and +DI>-DI
up=H-np.r_[H[0],H[:-1]]; dn=np.r_[L[0],L[:-1]]-L
pdm=np.where((up>dn)&(up>0),up,0); ndm=np.where((dn>up)&(dn>0),dn,0)
a14=pd.Series(tr_).ewm(alpha=1/14,adjust=False).mean()
pdi=100*pd.Series(pdm).ewm(alpha=1/14,adjust=False).mean()/a14; ndi=100*pd.Series(ndm).ewm(alpha=1/14,adjust=False).mean()/a14
dx=100*abs(pdi-ndi)/(pdi+ndi); adx=dx.ewm(alpha=1/14,adjust=False).mean().values
sig=np.where((adx>25)&(pdi.values>ndi.values),1,-1); rep('ADX>25 +DI',sig)
sig=np.where(pdi.values>ndi.values,1,-1); rep('DMI cross',sig)
# OBV above its 20d avg
obv=np.cumsum(np.sign(np.r_[0,np.diff(C)])*V); oa=pd.Series(obv).rolling(20).mean().values
sig=np.where(obv>oa,1,-1); rep('OBV>20d',sig)
# Rate of change 10 day >0
roc=s.pct_change(10).values; sig=np.where(roc>0,1,-1); rep('ROC10',sig)
# Aroon 25
