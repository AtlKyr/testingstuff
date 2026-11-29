import pandas as pd, numpy as np
d=pd.read_csv('spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=d['Open']*f; H=d['High']*f; L=d['Low']*f; C=d['Adj Close']
FEE=0.0005
def sim(sig_in, sig_out=None, hold=None, start=60):
    # sig_in/out boolean at close -> act next open
    n=len(d); sh=0; cash=10000; entry=None; trades=[]; days=0; t_in=None
    o=O.values; c=C.values
    for i in range(start, n-1):
        if sh==0 and sig_in[i]:
            sh=cash*(1-FEE)/o[i+1]; cash=0; entry=o[i+1]; t_in=i+1
        elif sh>0 and ((hold and i+1-t_in>=hold) or (sig_out is not None and sig_out[i])):
            cash=sh*o[i+1]*(1-FEE); trades.append(o[i+1]/entry-1); sh=0
    fin=sh*c[-1] if sh>0 else cash
    tr=np.array(trades); return round(fin), len(tr), round((tr>0).mean()*100,1) if len(tr) else 0
o,h,l,c=O.values,H.values,L.values,C.values
# bullish engulfing: prev red, today green, open<=prev close, close>=prev open
pr=np.r_[False, c[:-1]<o[:-1]] if False else None
prev_red=np.r_[False,(C.shift(1)<O.shift(1)).values[1:]]
eng=(prev_red)&(c>o)&(o<=C.shift(1).values)&(c>=O.shift(1).values)
eng=np.nan_to_num(eng).astype(bool)
print("engulfing count", eng[60:].sum())
for hd in [1,5,10,21]: print(" engulf hold",hd, sim(eng,hold=hd))
# hammer: small body top third, lower shadow >=2x body, after 3 down closes
body=np.abs(c-o); rng=h-l; lower=np.minimum(o,c)-l; upper=h-np.maximum(o,c)
ham=(lower>=2*body)&(upper<=0.3*body+1e-9+0.1*rng)&(rng>0)
down=(C<C.shift(5)).values
hamd=ham&down
print("hammer count", ham[60:].sum(), hamd[60:].sum())
for hd in [1,5,10,21]: print(" hammer hold",hd, sim(hamd,hold=hd))
# CCI 20
tp=(H+L+C)/3; ma=tp.rolling(20).mean(); md=tp.rolling(20).apply(lambda x: np.mean(np.abs(x-x.mean())),raw=True)
cci=((tp-ma)/(0.015*md)).values
print("CCI -100 in, +100 out", sim(np.r_[False,(cci[1:]>-100)&(cci[:-1]<=-100)], sig_out=np.nan_to_num(cci>100).astype(bool)))
print("CCI >100 momentum in, < -100 out", sim(np.nan_to_num(cci>100).astype(bool), sig_out=np.nan_to_num(cci<-100).astype(bool)))
# Supertrend 10,3
tr=np.maximum(h-l, np.maximum(abs(h-C.shift(1).values), abs(l-C.shift(1).values))); atr=pd.Series(tr).ewm(alpha=1/10,adjust=False).mean().values
hl2=(h+l)/2; ub=hl2+3*atr; lb=hl2-3*atr; fub=ub.copy(); flb=lb.copy(); dirn=np.ones(len(c))
for i in range(1,len(c)):
    fub[i]=ub[i] if (ub[i]<fub[i-1] or c[i-1]>fub[i-1]) else fub[i-1]
    flb[i]=lb[i] if (lb[i]>flb[i-1] or c[i-1]<flb[i-1]) else flb[i-1]
    if dirn[i-1]==-1 and c[i]>fub[i-1]: dirn[i]=1
    elif dirn[i-1]==1 and c[i]<flb[i-1]: dirn[i]=-1
    else: dirn[i]=dirn[i-1]
print("Supertrend 10/3", sim(dirn==1, sig_out=dirn==-1))
print("BH", round(10000*(1-FEE)/o[60]*c[-1]), round(10000*(1-FEE)/o[0]*c[-1]))
dirn=np.ones(len(c))
for i in range(1,len(c)):
    if dirn[i-1]==1: dirn[i]= -1 if c[i]<flb[i] else 1
    else: dirn[i]= 1 if c[i]>fub[i] else -1
print("Supertrend fixed", sim(dirn==1, sig_out=dirn==-1, start=60), (np.diff(dirn)!=0).sum())
v=pd.read_csv('ep24/vix.csv',parse_dates=[0]).set_index(pd.read_csv('ep24/vix.csv').columns[0] if False else pd.read_csv('ep24/vix.csv',parse_dates=[0]).columns[0])
v=v.iloc[:,0].reindex(d.index).ffill().values
for lo in [11,12,13]:
  for hi in [15,20,25]:
    print("VIX calm sell <",lo," back >=",hi, sim(np.nan_to_num(v>=hi)|(np.arange(len(v))<1), sig_out=v<lo, start=0))
