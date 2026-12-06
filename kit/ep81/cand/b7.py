import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C); wd=idx.weekday
FEE=0.0005; r=np.r_[np.nan,C[1:]/C[:-1]-1]
bh=10000*(1-FEE)*C/C[0]
def strat(th,fee=FEE,skip=()):
    v=10000*(1-fee); eq=np.zeros(n); eq[0]=v; ev=[]; out=np.zeros(n,bool)
    i=1
    while i<n:
        v*=C[i]/C[i-1]
        if wd[i]==4 and r[i]<=th and i<n-1 and str(idx[i].date()) not in skip:
            v*=(1-fee); eq[i]=v; g=O[i+1]/C[i]; v*=(1-fee)*C[i+1]/O[i+1]; ev.append(i); out[i]=True; eq[i+1]=v; i+=2; continue
        eq[i]=v; i+=1
    return eq,ev
for th in (-0.014,-0.0147,-0.015):
    eq,ev=strat(th); print(th,round(eq[-1]),len(ev))
eq,ev=strat(-0.015); rr=eq/bh
print('no2020',round(strat(-0.015,skip=('2020-03-06',))[0][-1]),'no2020/2015',round(strat(-0.015,skip=('2020-03-06','2015-08-21'))[0][-1]))
print('no 2008-10-10', round(strat(-0.015,skip=('2008-10-10',))[0][-1]))
for dd in ('2008-10-10','2008-10-13','2008-12-31','2015-08-24','2019-12-31','2020-03-06','2020-03-09','2020-12-31','2024-08-05','2024-12-31'):
    i=idx.get_loc(pd.Timestamp(dd)); print(dd,round(eq[i]),round(bh[i]),round(rr[i],4))
print('min ratio',rr.min(),idx[rr.argmin()].date(),'max',rr.max(),idx[rr.argmax()].date())
lead=rr>1; print('frac lead',lead.mean())
print('ALL fridays')
for fee in (0,0.0001,0.0005):
    eq,ev=strat(9.0,fee); print(fee,round(eq[-1]),len(ev))
# gross weekend gap stats: Fri close -> Mon open
gaps=[]
for i in range(1,n-1):
    if wd[i]==4: gaps.append(O[i+1]/C[i]-1)
g=np.array(gaps); print('weekends',len(g),'avg',g.mean(),'up share',(g>0).mean(),'prod',np.prod(1+g))
print('==== -1%')
eq,ev=strat(-0.01); rr=eq/bh; print(round(eq[-1]),len(ev))
gl=[O[i+1]/C[i]-1 for i in ev]; print('mon open lower',sum(1 for x in gl if x<0),'higher',sum(1 for x in gl if x>0))
print('no2020',round(strat(-0.01,skip=('2020-03-06',))[0][-1]))
print('min ratio',rr.min(),idx[rr.argmin()].date(),'max',rr.max(),idx[rr.argmax()].date(),'frac lead',(rr>1).mean())
for dd in ('2008-10-13','2008-12-31','2012-12-31','2015-08-24','2019-12-31','2020-03-06','2020-03-09','2024-08-05','2024-12-31'):
    i=idx.get_loc(pd.Timestamp(dd)); print(dd,round(eq[i]),round(bh[i]),round(rr[i],4))
le=np.where(rr>1)[0]; 
# first lead after 2020-03-09
i0=idx.get_loc(pd.Timestamp('2020-03-09')); print('lead from 2020-03-09 always?',(rr[i0:]>1).mean())
print('last behind', idx[np.where(rr<1)[0][-1]].date())
