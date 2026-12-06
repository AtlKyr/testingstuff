# #81 Three white soldiers / three black crows (RAW candles): 3 strong green candles in a row (body > 50% of the day's range,
# each close above the previous) -> buy next open; 3 strong red candles in a row (each close lower) -> sell next open.
import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
RO=d['Open'].values; RC=d['Close'].values; RH=d['High'].values; RL=d['Low'].values
FEE=0.0005; S=3
def signals(bmin=0.5):
    g=RC>RO; rng=RH-RL+1e-9; body=abs(RC-RO)/rng
    so=np.zeros(n,bool); cr=np.zeros(n,bool)
    for i in range(2,n):
        if all(g[i-k] and body[i-k]>bmin for k in range(3)) and RC[i]>RC[i-1]>RC[i-2]: so[i]=True
        if all((not g[i-k]) and body[i-k]>bmin for k in range(3)) and RC[i]<RC[i-1]<RC[i-2]: cr[i]=True
    return so,cr
def run(bmin=0.5,fee=FEE):
    so,cr=signals(bmin); sh=0;cash=10000.;eq=np.full(n,np.nan);tr=[];IN=np.zeros(n,bool);b=None
    for i in range(S,n):
        if so[i-1] and sh==0: sh=cash*(1-fee)/O[i];cash=0;b=i
        elif cr[i-1] and sh>0: cash=sh*O[i]*(1-fee);sh=0;tr.append(dict(b=str(idx[b].date()),s=str(idx[i].date()),adj=float(O[i]/O[b]-1),raw=float(RO[i]/RO[b]-1)))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    if sh>0: tr.append(dict(b=str(idx[b].date()),s=None,adj=float(C[-1]/O[b]-1),raw=float(RC[-1]/RO[b]-1)))
    return eq,tr,IN,so,cr
eq,tr,IN,so,cr=run()
bh=np.full(n,np.nan); bh[S:]=10000*(1-FEE)*C[S:]/O[S]
rr=eq/bh
R=dict(start=str(idx[S].date()),final=float(eq[-1]),bh=float(bh[-1]),soldiers=int(so.sum()),crows=int(cr.sum()),trades=len(tr),
  win=float(np.mean([t['adj']>0 for t in tr])),tim=float(IN[S:].mean()),mdd=float(np.nanmin(eq[S:]/np.maximum.accumulate(eq[S:])-1)),
  mdd_bh=float(np.nanmin(bh[S:]/np.maximum.accumulate(bh[S:])-1)),first_buy=tr[0]['b'],
  last_lead=str(idx[np.where(rr>1.0)[0][-1]].date()),max_ratio=float(np.nanmax(rr)),max_ratio_d=str(idx[np.nanargmax(rr)].date()),
  fee0=round(run(fee=0)[0][-1]),var={str(b):round(run(b)[0][-1]) for b in (0.4,0.6,0.7)})
lead=rr>1; R['lead_frac']=float(np.nanmean(lead[S:]))
a=idx.get_loc(pd.Timestamp('2008-01-02')); R['lead_since_2008']=float(np.mean(lead[a:idx.get_loc(pd.Timestamp('2022-09-08'))+1]))
for y in range(2005,2025):
    ii=np.where(idx.year==y)[0]; i0=max(ii[0]-1,S)
    R[f'y{y}']=[round(float(eq[ii[-1]]/eq[i0]-1),3),round(float(C[ii[-1]]/C[i0]-1),3)]
R['crow_dates']=[str(idx[i].date()) for i in np.where(cr)[0]]
R['sold_dates']=[str(idx[i].date()) for i in np.where(so)[0]]
R['trades_list']=tr
for k in ('2008-12-31','2009-03-09','2022-09-08','2022-12-30','2023-12-29'):
    i=idx.get_loc(pd.Timestamp(k)); R['r'+k]=float(rr[i])
json.dump(R,open('results81.json','w'),indent=1)
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),so=so.astype(int),cr=cr.astype(int)),index=idx).iloc[S:].to_csv('sim81.csv')
print({k:v for k,v in R.items() if k not in ('trades_list','sold_dates')})
for t in tr: print(t)
