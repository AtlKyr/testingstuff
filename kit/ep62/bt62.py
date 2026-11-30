import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
v=pd.read_csv('vix.csv',parse_dates=[0]).set_index(pd.read_csv('vix.csv').columns[0])
v.index=pd.to_datetime(v.index); vs=pd.to_numeric(v.iloc[:,0],errors='coerce').reindex(idx).ffill().values
FEE=0.0005
def run(lo=12,hi=20,fee=FEE):
    sh=10000*(1-fee)/O[0]; cash=0; eq=np.zeros(n); ev=[]; IN=np.zeros(n,bool)
    for i in range(n):
        if i>0:
            if sh>0 and vs[i-1]<lo: cash=sh*O[i]*(1-fee); sh=0; ev.append(dict(k='S',i=i,d=str(idx[i].date()),px=O[i],raw=RO[i],v=vs[i-1]))
            elif sh==0 and vs[i-1]>=hi: sh=cash*(1-fee)/O[i]; cash=0; ev.append(dict(k='B',i=i,d=str(idx[i].date()),px=O[i],raw=RO[i],v=vs[i-1]))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,ev,IN
eq,ev,IN=run(); bh=10000*(1-FEE)*C/O[0]
S=[e for e in ev if e['k']=='S']; B=[e for e in ev if e['k']=='B']
pairs=[]
for s in S:
    b=next((x for x in B if x['i']>s['i']),None)
    pairs.append(dict(s=s['d'],b=b['d'] if b else None,adj=(b['px']/s['px']-1) if b else C[-1]/s['px']-1,raw=(b['raw']/s['raw']-1) if b else RC[-1]/s['raw']-1,days=(b['i']-s['i']) if b else n-1-s['i']))
for p in pairs: print(p)
scan={f"{lo}/{hi}":round(run(lo,hi)[0][-1]) for lo in (11,12,13) for hi in (15,20,25)}
fees={str(fz):round(run(12,20,fz)[0][-1]) for fz in (0.0,0.001)}
lowdays=int((vs<12).sum())
yrs=idx.year
y17=np.where(yrs==2017)[0]
R=dict(final=float(eq[-1]),bh=float(bh[-1]),sells=len(S),buys=len(B),tim=float(IN.mean()),scan=scan,fees=fees,pairs=pairs,lowdays=lowdays,
  mdd=float((eq/np.maximum.accumulate(eq)-1).min()),mdd_bh=float((bh/np.maximum.accumulate(bh)-1).min()),
  in17=float(IN[y17].mean()),spy17=float(C[y17[-1]]/C[y17[0]-1]-1),vix17_min=float(np.nanmin(vs[y17])),vix17_under12=int((vs[y17]<12).sum()),
  lead=float((eq>bh).mean()),last_lead=str(idx[np.where(eq>bh)[0][-1]].date()) if (eq>bh).any() else None)
json.dump(R,open('results62.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),vix=vs),index=idx).to_csv('sim62.csv')
for k,x in R.items():
    if k!='pairs': print(k,x)
