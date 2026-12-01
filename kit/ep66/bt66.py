import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=(d['Adj Close']/d['Close']).values; O=d['Open'].values*f; C=d['Adj Close'].values; RO=d['Open'].values; RC=d['Close'].values; RH=d['High'].values; idx=d.index; n=len(C)
FEE=0.0005
def run(g=0.01,fee=FEE):
    eq=10000.0; tr=[]; E=np.zeros(n); E[0]=eq; IN=np.zeros(n,bool)
    for i in range(1,n):
        if RO[i]<=RC[i-1]*(1-g):          # raw gap-down vs yesterday's raw close
            filled=RH[i]>=RC[i-1]
            px=RC[i-1]*f[i] if filled else C[i]   # target = yesterday's close (in today's adjusted units)
            r=px/O[i]*(1-fee)**2; eq*=r; tr.append(dict(d=str(idx[i].date()),i=i,filled=bool(filled),r=r-1,gap=RO[i]/RC[i-1]-1)); IN[i]=True
        E[i]=eq
    return E,tr,IN
E,tr,IN=run(); bh=10000*(1-FEE)*C/O[0]
fr=np.mean([t['filled'] for t in tr]); wr=np.mean([t['r']>0 for t in tr])
yrs={}
for t in tr: yrs.setdefault(t['d'][:4],[]).append(t['r'])
YR={y:(len(v),float(np.prod([1+x for x in v])-1)) for y,v in yrs.items()}
worst=sorted(tr,key=lambda t:t['r'])[:3]; best=sorted(tr,key=lambda t:-t['r'])[:3]
scan={str(g):round(run(g)[0][-1]) for g in (0.005,0.0075,0.01,0.015,0.02)}
fees={str(fz):round(run(0.01,fz)[0][-1]) for fz in (0.0,0.001)}
# if never targeted: hold every gap to the close
hc=10000.0
for t in tr: i=t['i']; hc*=C[i]/O[i]*(1-FEE)**2
R=dict(final=float(E[-1]),bh=float(bh[-1]),trades=len(tr),fill=float(fr),win=float(wr),days=int(IN.sum()),tim=float(IN.mean()),YR=YR,
 worst=worst,best=best,scan=scan,fees=fees,hold_close=float(hc),avg_fill=float(np.mean([t['r'] for t in tr if t['filled']])),
 avg_nofill=float(np.mean([t['r'] for t in tr if not t['filled']])),fills=int(sum(t['filled'] for t in tr)),
 mdd=float((E/np.maximum.accumulate(E)-1).min()),peak2008=float(E[np.where(idx.year==2008)[0]].max()))
json.dump(R,open('results66.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=E,bh=bh,IN=IN.astype(int)),index=idx).to_csv('sim66.csv')
for k,v in R.items():
    if k not in ('YR',): print(k,v)
print({y:(a,round(b,3)) for y,(a,b) in YR.items()})
