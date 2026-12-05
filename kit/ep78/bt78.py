# Autopsy #78 - Coppock Curve (monthly): WMA10 of (ROC14 + ROC11) of month-end adjusted closes. Buy when the curve is below zero
# and turns up (month-end), sell when it turns down above zero; act at the first open of the next month. 0.05%/side, cash 0%,
# $10,000 from the first possible month (2007-01-03, 24-month warm-up). Buy & hold same dates.
import pandas as pd, numpy as np, json
s=pd.read_csv('spy.csv',parse_dates=['Date']).set_index('Date')
f=s['Adj Close']/s['Close']; O=s.Open*f; C=s['Adj Close']; idx=s.index; N=len(idx); RO=s.Open; RC=s.Close
m=C.resample('ME').last(); roc=lambda k: m/m.shift(k)-1
w=np.arange(1,11); cop=((roc(14)+roc(11))*100).rolling(10).apply(lambda x: np.dot(x,w)/w.sum(),raw=True).dropna()
FEE=0.0005
def nxt(d): return idx.searchsorted(d,side='right')
def run(fee=FEE, never_sell=False):
    st=False; ev={}; prev=None
    for d,v in cop.items():
        if prev is not None:
            want=st
            if (not st) and prev<0 and v>prev: want=True
            elif st and v>0 and v<prev and not never_sell: want=False
            if want!=st: ev[nxt(d)]=want; st=want
        prev=v
    cash=10000.;sh=0.;eq=np.full(N,np.nan);inm=False;tr=[]
    k0=nxt(cop.index[0])
    for k in range(k0,N):
        if k in ev:
            if ev[k] and not inm: sh=cash*(1-fee)/O.iloc[k];cash=0;inm=True;tr.append(('B',k))
            elif (not ev[k]) and inm: cash=sh*O.iloc[k]*(1-fee);sh=0;inm=False;tr.append(('S',k))
        eq[k]=cash+sh*C.iloc[k]
    return pd.Series(eq,idx),tr,k0
E,tr,k0=run()
BH=pd.Series(np.nan,idx); BH.iloc[k0:]=10000*(1-FEE)*C.iloc[k0:]/O.iloc[k0]
R={'final':round(float(E.iloc[-1]),2),'bh':round(float(BH.iloc[-1]),2),'start':idx[k0].date().isoformat()}
R['trades']=[(t,idx[k].date().isoformat(),round(float(O.iloc[k]),2),round(float(RO.iloc[k]),2)) for t,k in tr]
R['signals']=[d.date().isoformat() for d,v,p in zip(cop.index[1:],cop.values[1:],cop.values[:-1]) if p<0 and v>p and True][:0]
R['never']=round(float(run(never_sell=True)[0].iloc[-1]),2); R['nofee']=round(float(run(fee=0)[0].iloc[-1]),2)
r=(E/BH)[k0:]; R['max_lead']=round(float(r.max()),3); R['max_lead_day']=r.idxmax().date().isoformat(); R['last_lead']=r[r>1].index[-1].date().isoformat()
iS,iB=tr[1][1],tr[2][1]
R['gap_years']=round((idx[iB]-idx[iS]).days/365.25,2); R['gap_raw']=round(float(RO.iloc[iB]/RO.iloc[iS]),3); R['gap_adj']=round(float(O.iloc[iB]/O.iloc[iS]),3)
R['buy1_after_bottom_days']=int((idx[tr[0][1]]-pd.Timestamp('2009-03-09')).days)
R['years']=round((idx[-1]-idx[k0]).days/365.25,1)
R['cop_min']=round(float(cop.min()),1)
own=np.zeros(N,bool); st=False; tk={k:t for t,k in tr}
for k in range(N):
    if k in tk: st=(tk[k]=='B')
    own[k]=st
R['time_in']=round(float(own[k0:].mean()),3)
json.dump(R,open('results78.json','w'),indent=1,default=lambda o:o.item())
CM=pd.Series(np.nan,idx)
for d,v in cop.items():
    k=nxt(d)
    if k<N: CM.iloc[k]=v
CM=CM.ffill()
pd.DataFrame({'eq':E.fillna(10000),'bh':BH.fillna(10000),'IN':own.astype(int),'nofee':E.fillna(10000),'cop':CM.fillna(0)}).to_csv('sim78.csv')
print(json.dumps(R,indent=0))
