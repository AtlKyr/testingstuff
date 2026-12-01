import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
w=pd.read_csv('wti.csv',parse_dates=[0]); w.columns=['d','v']; w['v']=pd.to_numeric(w['v'],errors='coerce'); w=w.dropna().set_index('d')['v']
ws=w.reindex(idx).ffill().values
FEE=0.0005; LB=21
ch=np.full(n,np.nan); ch[LB:]=ws[LB:]/ws[:-LB]-1; ch[ws<=0]=-1.0
def run(th=-0.20,hold=63,fee=FEE,skip=()):
    sh=10000*(1-fee)/O[0]; cash=0; eq=np.zeros(n); out_until=-1; ev=[];IN=np.zeros(n,bool)
    for i in range(n):
        if i>0:
            sig=ch[i-1]<=th and str(idx[i].year) not in skip
            if sig:
                if sh>0: cash=sh*O[i]*(1-fee); sh=0; ev.append(dict(k='S',i=i,d=str(idx[i].date()),px=O[i],raw=RO[i],oil=ch[i-1]))
                out_until=i+hold
            elif sh==0 and i>=out_until: sh=cash*(1-fee)/O[i]; cash=0; ev.append(dict(k='B',i=i,d=str(idx[i].date()),px=O[i],raw=RO[i]))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,ev,IN
eq,ev,IN=run(); bh=10000*(1-FEE)*C/O[0]
S=[e for e in ev if e['k']=='S']; B=[e for e in ev if e['k']=='B']
pairs=[]
for s in S:
    b=next((x for x in B if x['i']>s['i']),None)
    pairs.append(dict(s=s['d'],b=b['d'] if b else None,oil=round(s['oil'],3),adj=(b['px']/s['px']-1),raw=(b['raw']/s['raw']-1),days=b['i']-s['i']))
for p in pairs: print(p)
# signal days count (oil crash days, distinct episodes)
crash_days=int(np.nansum(ch<=-0.20))
scan={f"{int(-th*100)}%/{h}":round(run(th,h)[0][-1]) for th in (-0.15,-0.20,-0.25) for h in (21,63,126)}
fees={str(fz):round(run(-0.2,63,fz)[0][-1]) for fz in (0.0,0.001,0.002)}
no2020=round(run(skip=('2020',))[0][-1]); no2008=round(run(skip=('2008',))[0][-1])
ratio=eq/bh
i_neg=np.where(idx==pd.Timestamp('2020-04-20'))[0][0]
R=dict(final=float(eq[-1]),bh=float(bh[-1]),sells=len(S),tim=float(IN.mean()),scan=scan,fees=fees,pairs=pairs,crash_days=crash_days,
  no2020=no2020,no2008=no2008,mdd=float((eq/np.maximum.accumulate(eq)-1).min()),mdd_bh=float((bh/np.maximum.accumulate(bh)-1).min()),
  cagr=float((eq[-1]/10000)**(1/20)-1),lead=float((eq>bh).mean()),first_lead=str(idx[np.where(eq>bh*1.0001)[0][0]].date()),
  in_on_neg=bool(IN[i_neg]),ratio_max=float(ratio.max()),ratio_max_d=str(idx[ratio.argmax()].date()),
  ratio_2019=float(ratio[np.where(idx.year==2019)[0][-1]]),ratio_2020=float(ratio[np.where(idx.year==2020)[0][-1]]))
json.dump(R,open('results64.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),oil=ws,ch=ch),index=idx).to_csv('sim64.csv')
for k,x in R.items():
    if k!='pairs': print(k,x)
