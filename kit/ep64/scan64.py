import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
w=pd.read_csv('wti.csv',parse_dates=[0]); w.columns=['d','v']; w['v']=pd.to_numeric(w['v'],errors='coerce'); w=w.dropna().set_index('d')['v']
ws=w.reindex(idx).ffill().values
FEE=0.0005
def run(th=-0.20,lb=21,hold=63,fee=FEE):
    ch=np.full(n,np.nan); ch[lb:]=ws[lb:]/ws[:-lb]-1
    ch[ws<=0]=-1
    sh=10000*(1-fee)/O[0]; cash=0; eq=np.zeros(n); out_until=-1; S=[];IN=np.zeros(n,bool)
    for i in range(n):
        if i>0:
            sig=ch[i-1]<=th
            if sig:
                if sh>0: cash=sh*O[i]*(1-fee); sh=0; S.append(i)
                out_until=i+hold
            elif sh==0 and i>=out_until: sh=cash*(1-fee)/O[i]; cash=0
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,S,IN
bh=10000*(1-FEE)*C/O[0]
for th in (-0.15,-0.20,-0.25,-0.30):
  for hold in (21,63,126,252):
    eq,S,IN=run(th,21,hold); print(th,hold,round(eq[-1]),len(S),round(IN.mean(),2),[str(idx[s].date()) for s in S][:12])
print('bh',round(bh[-1]))
