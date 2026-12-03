import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
d=d[d.index>='2015-02-02']
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
b=pd.read_csv('btc.csv',parse_dates=[0]); b.columns=['d','v']; b['v']=pd.to_numeric(b['v'],errors='coerce'); b=b.dropna().set_index('d')['v']
br=b.pct_change(fill_method=None)
FEE=0.0005
def sigs(th):
    # for each SPY day i: worst BTC daily return on calendar days in (date[i-1], date[i]-1] -> known before open i
    s=np.zeros(n,bool); worst=np.full(n,np.nan)
    for i in range(1,n):
        w=br[(br.index>idx[i-1]-pd.Timedelta(days=0))&(br.index<idx[i])]
        # days strictly after previous SPY date... include previous SPY date itself (BTC close after US close)
        w=br[(br.index>=idx[i-1])&(br.index<idx[i])]
        if len(w): worst[i]=w.min(); s[i]=w.min()<=th
    return s,worst
CACHE={}
def run(th=-0.10,hold=21,fee=FEE,skip=()):
    if th not in CACHE: CACHE[th]=sigs(th)
    s,worst=CACHE[th]
    sh=10000*(1-fee)/O[0]; cash=0; eq=np.zeros(n); out_until=-1; ev=[]; IN=np.zeros(n,bool)
    for i in range(n):
        if i>0:
            sig=s[i] and str(idx[i].year) not in skip
            if sig:
                if sh>0: cash=sh*O[i]*(1-fee); sh=0; ev.append(dict(k='S',i=i,d=str(idx[i].date()),px=O[i],raw=RO[i],btc=worst[i]))
                out_until=i+hold
            elif sh==0 and i>=out_until: sh=cash*(1-fee)/O[i]; cash=0; ev.append(dict(k='B',i=i,d=str(idx[i].date()),px=O[i],raw=RO[i]))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,ev,IN
eq,ev,IN=run(); bh=10000*(1-FEE)*C/O[0]
S=[e for e in ev if e['k']=='S']; B=[e for e in ev if e['k']=='B']
pairs=[]
for s in S:
    bb=next((x for x in B if x['i']>s['i']),None)
    pairs.append(dict(s=s['d'],b=bb['d'] if bb else None,btc=round(s['btc'],3),adj=round(bb['px']/s['px']-1,4),raw=round(bb['raw']/s['raw']-1,4),days=bb['i']-s['i']))
for p in pairs: print(p)
crash_days=int((br[(br.index>='2015-02-01')&(br.index<='2024-12-31')]<=-0.10).sum())
print('btc -10% days 2015-2024:',crash_days)
scan={f"{int(-th*100)}%/{h}":round(run(th,h)[0][-1]) for th in (-0.07,-0.10,-0.15) for h in (5,21,63)}
fees={str(fz):round(run(-0.10,21,fz)[0][-1]) for fz in (0.0,0.001,0.002)}
ratio=eq/bh
R=dict(final=float(eq[-1]),bh=float(bh[-1]),sells=len(S),tim=float(IN.mean()),scan=scan,fees=fees,crash_days=crash_days,
  mdd=float((eq/np.maximum.accumulate(eq)-1).min()),mdd_bh=float((bh/np.maximum.accumulate(bh)-1).min()),
  lead=float((eq>bh).mean()),ratio_max=float(ratio.max()),ratio_max_d=str(idx[ratio.argmax()].date()),
  cheaper=sum(p['adj']<0 for p in pairs),dearer=sum(p['adj']>0 for p in pairs),pairs=pairs)
for y in range(2015,2025):
    m=idx.year==y; a=np.where(m)[0]; i0=a[0]-1 if a[0]>0 else 0
    R[f'y{y}']=(round(eq[a[-1]]/eq[i0]-1,3),round(bh[a[-1]]/bh[i0]-1,3),int(sum(1 for p in pairs if p['s'][:4]==str(y))))
json.dump(R,open('results70.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int)),index=idx).to_csv('sim70.csv')
for k,x in R.items():
    if k!='pairs': print(k,x)
