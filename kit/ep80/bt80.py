# #80 "Scary Fridays": SPY Friday close <= -1% vs prior adj close -> sell at that close, buy back at the next session's open.
import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RO=d['Open'].values; RC=d['Close'].values; idx=d.index; n=len(C); wd=idx.weekday
FEE=0.0005; r=np.r_[np.nan,C[1:]/C[:-1]-1]
bh=10000*(1-FEE)*C/C[0]
def strat(th=-0.01,fee=FEE,skip=()):
    v=10000*(1-fee); eq=np.zeros(n); eq[0]=v; ev=[]; IN=np.ones(n,bool)
    i=1
    while i<n:
        v*=C[i]/C[i-1]
        if wd[i]==4 and r[i]<=th and i<n-1 and str(idx[i].date()) not in skip:
            v*=(1-fee); eq[i]=v; v*=(1-fee)*C[i+1]/O[i+1]; ev.append(i); IN[i]=False; eq[i+1]=v; i+=2; continue
        eq[i]=v; i+=1
    return eq,ev,IN
eq,ev,IN=strat(); rr=eq/bh
G=[dict(fri=str(idx[i].date()),mon=str(idx[i+1].date()),fri_r=float(r[i]),gap=float(O[i+1]/C[i]-1),gap_raw=float(RO[i+1]/RC[i]-1)) for i in ev]
R=dict(final=float(eq[-1]),bh=float(bh[-1]),sells=len(ev),lower=sum(g['gap']<0 for g in G),higher=sum(g['gap']>0 for g in G),
  no2020=round(strat(skip=('2020-03-06',))[0][-1]),no2024=round(strat(skip=('2024-08-02',))[0][-1]),fee0=round(strat(fee=0)[0][-1]),
  var={str(t):round(strat(t)[0][-1]) for t in (-0.0125,-0.015,-0.02,-0.025)},frac_lead=float((rr>1).mean()),
  last_behind=str(idx[np.where(rr<1)[0][-1]].date()),max_ratio=float(rr.max()),max_ratio_d=str(idx[rr.argmax()].date()),
  min_ratio=float(rr.min()),min_ratio_d=str(idx[rr.argmin()].date()))
y=(idx.year>=2010)&(idx.year<=2019); R['lead_2010s']=float((rr[y]>1).mean())
a=idx.get_loc(pd.Timestamp('2020-03-09')); b=idx.get_loc(pd.Timestamp('2024-08-02')); R['lead_20_24']=float((rr[a:b+1]>1).mean())
for k in ('2008-10-10','2020-03-06','2024-08-02','2015-08-21'):
    R['g'+k]=[g for g in G if g['fri']==k][0]
R['rows']=G
json.dump(R,open('results80.json','w'),indent=1)
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),ratio=rr),index=idx).to_csv('sim80.csv')
print({k:v for k,v in R.items() if k!='rows'})
