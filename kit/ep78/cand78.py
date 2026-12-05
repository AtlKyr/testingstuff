import pandas as pd, numpy as np
s=pd.read_csv('spy.csv',parse_dates=['Date']).set_index('Date')
f=s['Adj Close']/s['Close']; O=s.Open*f; C=s['Adj Close']; idx=s.index; N=len(idx)
m=C.resample('ME').last()
roc=lambda k: m/m.shift(k)-1
raw=(roc(14)+roc(11))*100
w=np.arange(1,11)
cop=raw.rolling(10).apply(lambda x: np.dot(x,w)/w.sum(),raw=True)
cop=cop.dropna()
print('first valid',cop.index[0])
up=(cop>cop.shift(1)); 
buy=(cop.shift(1)<0)&up&(~up.shift(1).fillna(False).astype(bool))
print('buy signals (below zero, turns up):',list(cop[buy].index.date))
# turn up below zero (any)
def first_open_after(d):
    k=idx.searchsorted(d,side='right'); return k
def run(rule,fee=0.0005):
    st=False; ev={}
    prev=None
    for d,v in cop.items():
        if prev is None: prev=v; continue
        turn_up = v>prev; 
        if rule=='A':   # buy: below zero & rising ; sell: above zero & falling
            want = st
            if (not st) and prev<0 and turn_up: want=True
            elif st and v>0 and not turn_up: want=False
        elif rule=='B': # in while rising, out while falling
            want=turn_up
        elif rule=='C': # buy below zero turning up, hold 12 months
            want=st
        if want!=st:
            ev[first_open_after(d)]=want; st=want
        prev=v
    cash=10000.;sh=0.;eq=np.zeros(N);inm=False;tr=[]
    k0=first_open_after(cop.index[0])
    for k in range(N):
        if k in ev:
            if ev[k] and not inm: sh=cash*(1-fee)/O.iloc[k];cash=0;inm=True;tr.append(('B',idx[k].date()))
            elif (not ev[k]) and inm: cash=sh*O.iloc[k]*(1-fee);sh=0;inm=False;tr.append(('S',idx[k].date()))
        eq[k]=cash+sh*C.iloc[k]
    return pd.Series(eq,idx),tr,k0
for r in 'AB':
    e,tr,k0=run(r)
    bh=10000*(1-0.0005)/O.iloc[k0]*C/C.iloc[k0]*C.iloc[k0]
    bh=10000*(1-0.0005)*C/O.iloc[k0]
    print(r, round(e.iloc[-1]), 'bh same start',round(bh.iloc[-1]), len(tr), tr[:12])
k0=first_open_after(cop.index[0]); kb=idx.searchsorted(pd.Timestamp('2009-06-01'))
print('bh from k0',idx[k0].date(), round(10000*(1-0.0005)*C.iloc[-1]/O.iloc[k0]))
print('buy jun09 never sell', round(10000*(1-0.0005)*C.iloc[-1]/O.iloc[kb]))
e,tr,_=run('A'); bh=10000*(1-0.0005)*C/O.iloc[k0]
r=(e/bh)[k0:]; print('last lead', r[r>1].index[-1].date(), 'max lead', r.max(), r.idxmax().date())
for a,b in [('2009-06-01','2010-07-01'),('2023-04-03','2024-11-01'),('2010-07-01','2023-04-03')]:
    ia,ib=idx.searchsorted(pd.Timestamp(a)),idx.searchsorted(pd.Timestamp(b))
    print(a,b,'adj',round((O.iloc[ib]/O.iloc[ia]-1)*100,1),'raw',round((s.Open.iloc[ib]/s.Open.iloc[ia]-1)*100,1))
print(cop['2008-06-30':'2009-08-31'].round(1).to_dict())
print('min', cop.min(), cop.idxmin())
# months below zero 2010-2023 / near-misses: turned up below zero but within signal? count months below zero after 2010-07
print('below zero months 2010-07..2023-02', int((cop['2010-07-31':'2023-02-28']<0).sum()))
