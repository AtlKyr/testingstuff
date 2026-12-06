import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; H=(d['High']*f).values; L=(d['Low']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
s=pd.Series
lo=s(L).rolling(14).min(); hi=s(H).rolling(14).max(); k=100*(s(C)-lo)/(hi-lo); dd=k.rolling(3).mean()
want=(k>dd).values
def run(fee,WU=60):
    sh=0;cash=10000.;eq=np.full(n,np.nan);tr=[]
    for i in range(WU,n):
        if i>WU:
            w=want[i-1]
            if w and sh==0: sh=cash*(1-fee)/O[i];cash=0;b=i
            elif (not w) and sh>0: cash=sh*O[i]*(1-fee);sh=0;tr.append((b,i,O[i]/O[b]-1))
        eq[i]=sh*C[i] if sh>0 else cash
    return eq,tr
for fee in (0,0.0001,0.0005,0.001):
    eq,tr=run(fee); print(fee,round(eq[-1]),len(tr),np.mean([t[2]>0 for t in tr]).round(3), np.mean([t[1]-t[0] for t in tr]).round(1))
eq,tr=run(0.0005)
WU=60;bh=10000*(1-0.0005)*C[WU+1:]/O[WU+1]
print('bh',bh[-1], 'peak',np.nanmax(eq),idx[np.nanargmax(eq)].date())
for y in (2008,2009,2013,2017,2020,2021,2022,2024):
    a=np.where(idx.year==y)[0]; print(y, round(eq[a[-1]]/eq[a[0]-1]-1,3), round(C[a[-1]]/C[a[0]-1]-1,3), sum(1 for t in tr if idx[t[0]].year==y))
# gross gain-on-days in vs days out
r=np.r_[np.nan,C[1:]/C[:-1]-1]
inm=np.zeros(n,bool)
for b,s_,_ in tr: inm[b:s_]=True
print('time in',inm[WU:].mean())
# overnight/intraday decomposition: fills at open, so in-market return = open->open
