import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; H=(d['High']*f).values; L=(d['Low']*f).values
RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C); FEE=0.0005; WARM=60
s=pd.Series(C,index=idx)
def kel(span=20,mult=2.0,atrn=10):
    ema=s.ewm(span=span,adjust=False).mean().values
    pc=np.r_[C[0],C[:-1]]
    tr=np.maximum(H-L,np.maximum(abs(H-pc),abs(L-pc)))
    atr=pd.Series(tr).ewm(span=atrn,adjust=False).mean().values
    return ema,ema+mult*atr,ema-mult*atr
def run(mult=2.0,span=20,fee=FEE):
    ema,up,lo=kel(span,mult)
    sh=0; cash=10000.0; eq=np.zeros(n); tr=[]; IN=np.zeros(n,bool); bi=None
    for i in range(n):
        if i>WARM:
            if sh==0 and C[i-1]>up[i-1]: sh=cash*(1-fee)/O[i]; cash=0; bi=i
            elif sh>0 and C[i-1]<ema[i-1]: cash=sh*O[i]*(1-fee); sh=0; tr.append(dict(b=str(idx[bi].date()),s=str(idx[i].date()),bi=bi,si=i,r=O[i]/O[bi]-1,days=i-bi))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    if sh>0: tr.append(dict(b=str(idx[bi].date()),s=None,bi=bi,si=n-1,r=C[-1]/O[bi]-1,days=n-1-bi))
    return eq,tr,IN,ema,up,lo
eq,tr,IN,ema,up,lo=run()
bh=np.where(np.arange(n)>WARM, 10000*(1-FEE)*C/O[WARM+1], 10000.0)
def mdd(x): return float((x/np.maximum.accumulate(x)-1).min())
yrs=idx.year
def yr(x,y):
    w=np.where(yrs==y)[0]; a=x[w[0]-1] if w[0]>WARM+1 else 10000; return x[w[-1]]/a-1
yt={y:(round(yr(eq,y),4),round(yr(bh,y),4),round(float(IN[yrs==y].mean()),3),sum(1 for t in tr if idx[t['bi']].year==y)) for y in range(2005,2025)}
wins=[t for t in tr if t['r']>0]
avgw=np.mean([t['r'] for t in wins]); avgl=np.mean([t['r'] for t in tr if t['r']<=0])
scan={f"{m}":round(run(m)[0][-1]) for m in (1.0,1.5,2.0,2.5,3.0)}
scan2={f"ema{sp}":round(run(2.0,sp)[0][-1]) for sp in (10,20,50)}
fees={str(fz):round(run(2.0,20,fz)[0][-1]) for fz in (0.0,0.001)}
R=dict(final=float(eq[-1]),bh=float(bh[-1]),start=str(idx[WARM+1].date()),trades=len(tr),win=len(wins)/len(tr),tim=float(IN.mean()),mdd=mdd(eq),mdd_bh=mdd(bh),
  avgw=avgw,avgl=avgl,longest=max(tr,key=lambda t:t['days']),best=max(tr,key=lambda t:t['r']),worst=min(tr,key=lambda t:t['r']),scan=scan,scan2=scan2,fees=fees,yt=yt,
  lead=float((eq>bh)[WARM+1:].mean()),last_lead=str(idx[np.where(eq>bh)[0][-1]].date()) if (eq>bh).any() else None)
json.dump(R,open('results63.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),ema=ema,up=up,lo=lo),index=idx).to_csv('sim63.csv')
for k,v in R.items():
    if k!='yt': print(k,v)
for y,v in yt.items(): print(y,v)
