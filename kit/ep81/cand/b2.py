import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
C=d['Adj Close'].values; RC=d['Close'].values; idx=d.index; n=len(C); wd=idx.weekday
FEE=0.0005; r=np.r_[np.nan,C[1:]/C[:-1]-1]
def strat(th,fee=FEE):
    v=10000*(1-fee); out=False; ev=[]; eq=np.zeros(n); eq[0]=v
    for i in range(1,n):
        if not out: v*=C[i]/C[i-1]
        if out: out=False; v*=(1-fee); ev[-1].append(i)
        elif wd[i]==4 and r[i]<=th and i<n-1: v*=(1-fee); out=True; ev.append([i])
        eq[i]=v
    return v,ev,eq
for th in (-0.01,-0.0125,-0.0147,-0.015,-0.0175,-0.02,-0.025,-0.03):
    v,ev,eq=strat(th); m=[r[b] for a,b in ev]
    print(th,round(v),len(ev),'mon green',np.mean(np.array(m)>0).round(2),'fee0',round(strat(th,0)[0]))
v,ev,eq=strat(-0.0147)
m=sorted([(r[b],idx[a].date(),idx[b].date(),r[a]) for a,b in ev])
print('best mondays',m[-6:]); print('worst',m[:5])
bh=10000*(1-FEE)*C/C[0]; rr=eq/bh; print('final ratio',rr[-1])
