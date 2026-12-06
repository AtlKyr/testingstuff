import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; H=(d['High']*f).values; L=(d['Low']*f).values; C=d['Adj Close'].values; V=d['Volume'].values.astype(float); idx=d.index; n=len(C)
FEE=0.0005
def run(want,WU=60):
    sh=0;cash=10000.;eq=np.full(n,np.nan);tr=[];b=None
    for i in range(WU,n):
        if i>WU:
            w=want[i-1]
            if w and sh==0: sh=cash*(1-FEE)/O[i];cash=0;b=i
            elif (not w) and sh>0: cash=sh*O[i]*(1-FEE);sh=0;tr.append((b,i,O[i]/O[b]-1))
        eq[i]=sh*C[i] if sh>0 else cash
    bh=np.full(n,np.nan); bh[WU+1:]=10000*(1-FEE)*C[WU+1:]/O[WU+1]
    r=eq/bh; last=np.where(r>1)[0]
    y8=np.where(idx.year==2008)[0]
    return dict(fin=round(eq[-1]),bh=round(bh[-1]),n=len(tr),win=round(np.mean([t[2]>0 for t in tr]),2),
      tim=round(np.mean([1 if want[i] else 0 for i in range(WU,n)]),2),lastlead=str(idx[last[-1]].date()) if len(last) else None,
      y08=round(eq[y8[-1]]/eq[y8[0]-1]-1,2), maxr=round(np.nanmax(r),2), mdd=round(np.nanmin(eq[WU:]/np.maximum.accumulate(eq[WU:])-1),2))
s=pd.Series
med=(H+L)/2
ao=s(med).rolling(5).mean()-s(med).rolling(34).mean()
print('AO>0',run((ao>0).values))
mfm=((C-L)-(H-C))/(H-L+1e-9); cmf=s(mfm*V).rolling(20).sum()/s(V).rolling(20).sum()
print('CMF>0',run((cmf>0).values))
lo=s(L).rolling(14).min(); hi=s(H).rolling(14).max(); k=100*(s(C)-lo)/(hi-lo); dd=k.rolling(3).mean()
print('stoch k>d',run((k>dd).values))
# ROC 12m
roc=s(C)/s(C).shift(252)-1
print('12m mom',run((roc>0).values,WU=253))
# elder: ema13 slope & macd hist
ema13=s(C).ewm(span=13,adjust=False).mean()
print('ema13 up',run((ema13.diff()>0).values))
# Williams alligator: jaw smma13 shift8, teeth 8 sh5, lips 5 sh3 -> lips>teeth>jaw
sm=lambda x,p: s(x).ewm(alpha=1/p,adjust=False).mean()
jaw=sm(med,13).shift(8); teeth=sm(med,8).shift(5); lips=sm(med,5).shift(3)
print('alligator',run(((lips>teeth)&(teeth>jaw)).values))
# Vortex 14
tr=np.maximum(H-L,np.maximum(abs(H-np.r_[C[0],C[:-1]]),abs(L-np.r_[C[0],C[:-1]])))
vmp=abs(H-np.r_[L[0],L[:-1]]); vmm=abs(L-np.r_[H[0],H[:-1]])
vp=s(vmp).rolling(14).sum()/s(tr).rolling(14).sum(); vm=s(vmm).rolling(14).sum()/s(tr).rolling(14).sum()
print('vortex',run((vp>vm).values))
