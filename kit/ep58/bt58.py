import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index
FEE=0.0005; TH=-0.037
P=idx.to_period('M'); per=list(dict.fromkeys(P))
first_i={p:np.where(P==p)[0][0] for p in per}; last_i={p:np.where(P==p)[0][-1] for p in per}
mret={}
for k,p in enumerate(per):
    if k==0: continue
    mret[p]=C[last_i[p]]/C[last_i[per[k-1]]]-1
def run(th, fee=FEE):
    sh=10000*(1-fee)/O[0]; cash=0; IN=np.ones(len(C),bool); eq=np.zeros(len(C)); ev=[]
    out_from=None
    for k,p in enumerate(per):
        i0=first_i[p]
        if k>=2:
            r=mret[per[k-1]]
            if sh>0 and r<=th:
                cash=sh*O[i0]*(1-fee); sh=0; ev.append(dict(k='S',d=str(idx[i0].date()),i=int(i0),m=str(per[k-1]),r=r))
            elif sh==0 and r>th:
                sh=cash*(1-fee)/O[i0]; cash=0; ev.append(dict(k='B',d=str(idx[i0].date()),i=int(i0)))
        for i in range(i0,last_i[p]+1):
            IN[i]=sh>0; eq[i]=sh*C[i] if sh>0 else cash
    return eq, IN, ev
eq,IN,ev=run(TH)
bh=10000*(1-FEE)/O[0]*C
# events with prior month <= TH (incl. the ones while already out)
bad=[p for p in per[1:] if mret[p]<=TH]
nxt=[(str(p), round(mret[p]*100,2), (round(mret[per[per.index(p)+1]]*100,2) if per.index(p)+1<len(per) else None)) for p in bad]
up_next=sum(1 for x in nxt if x[2] is not None and x[2]>0); n_next=sum(1 for x in nxt if x[2] is not None)
# skipped months = months fully out of market
skipped=[]
for k,p in enumerate(per):
    if k>=2 and mret[per[k-1]]<=TH:
        skipped.append((str(p), round(mret[p]*100,2) if p in mret else None))
sk=sorted(skipped,key=lambda x:-(x[1] or -99))
scan={str(t):round(run(t)[0][-1]) for t in [-0.02,-0.03,-0.04,-0.05,-0.06]}
fees={str(fz):round(run(TH,fz)[0][-1]) for fz in [0.0,0.001,0.002]}
def mdd(x): return float((x/np.maximum.accumulate(x)-1).min())
R=dict(final=float(eq[-1]),bh=float(bh[-1]),n_bad=len(bad),up_next=up_next,n_next=n_next,sells=sum(1 for e in ev if e['k']=='S'),
  skipped_n=len(skipped),skipped_up=sum(1 for s in skipped if s[1] and s[1]>0),tim=float(IN.mean()),mdd=mdd(eq),mdd_bh=mdd(bh),
  cagr=(eq[-1]/10000)**(1/20)-1,scan=scan,fees=fees,trades=ev,nxt=nxt,top_skips=sk[:8],worst_skips=sk[-6:])
json.dump(R,open('results58.json','w'),default=lambda o: o.item() if hasattr(o,'item') else str(o),indent=1)
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int)),index=idx).to_csv('sim58.csv')
for k in ['final','bh','n_bad','up_next','n_next','sells','skipped_n','skipped_up','tim','mdd','mdd_bh','scan','fees','top_skips','worst_skips']: print(k,R[k])
print(nxt)
