import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C); wd=idx.weekday
FEE=0.0005; r=np.r_[np.nan,C[1:]/C[:-1]-1]
def strat(th,fee=FEE):
    v=10000*(1-fee); ev=[]
    i=1
    while i<n:
        v*=C[i]/C[i-1] if i>0 else 1
        if wd[i]==4 and r[i]<=th and i<n-1:
            # sold at fri close, buy back next session open
            v*=(1-fee); g=O[i+1]/C[i]; v*= (1-fee); v*=C[i+1]/O[i+1]; ev.append((i,g-1)); i+=2; continue
        i+=1
    return v,ev
print('bh',10000*(1-FEE)*C[-1]/C[0])
for th in (-0.01,-0.0125,-0.015,-0.0175,-0.02,-0.025,-0.03):
    v,ev=strat(th); g=np.array([e[1] for e in ev]); print(th,round(v),len(ev),'gap up share',(g>0).mean().round(2),'avg gap',g.mean().round(4),'fee0',round(strat(th,0)[0]))
v,ev=strat(-0.015)
gs=sorted([(g,str(idx[i].date()),str(idx[i+1].date()),round(r[i],4)) for i,g in ev])
print('worst gaps avoided',gs[:6]); print('best gaps missed',gs[-6:])
print('fridays',len(ev),'monday open lower',sum(1 for g in gs if g[0]<0))
# contribution: product of (1/(1+g)) roughly
prod=np.prod([1/(1+g[0]) for g in gs]); print('gap edge x',prod)
