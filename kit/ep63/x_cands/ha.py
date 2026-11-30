import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; H=(d['High']*f).values; L=(d['Low']*f).values; idx=d.index; n=len(C)
FEE=0.0005
def ha(O,H,L,C):
    hc=(O+H+L+C)/4; ho=np.zeros(n); ho[0]=(O[0]+C[0])/2
    for i in range(1,n): ho[i]=(ho[i-1]+hc[i-1])/2
    return ho,hc
def run(sig, fee=FEE, start=30):
    sh=0; cash=10000.0; eq=np.zeros(n); tr=[]; IN=np.zeros(n,bool)
    for i in range(n):
        if i>start and sh==0 and sig[i-1]==1: sh=cash*(1-fee)/O[i]; cash=0; buy=O[i]; bi=i
        elif i>start and sh>0 and sig[i-1]==-1: cash=sh*O[i]*(1-fee); sh=0; tr.append((bi,i,O[i]/buy-1))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,tr,IN
ho,hc=ha(O,H,L,C)
sig=np.where(hc>ho,1,-1)
eq,tr,IN=run(sig); bh=10000*(1-FEE)*C/O[31]
print('daily HA',eq[-1],len(tr),np.mean([t[2]>0 for t in tr]),IN.mean(),'bh from 31',bh[-1])
# weekly HA
w=d.copy(); w['O']=O; w['H']=H; w['L']=L; w['C']=C
W=w.resample('W-FRI').agg({'O':'first','H':'max','L':'min','C':'last'}).dropna()
hcw=(W.O+W.H+W.L+W.C)/4; how=np.zeros(len(W)); how[0]=(W.O.iloc[0]+W.C.iloc[0])/2
for i in range(1,len(W)): how[i]=(how[i-1]+hcw.iloc[i-1])/2
ws=pd.Series(np.where(hcw.values>how,1,-1),index=W.index)
s=ws.reindex(idx,method='ffill').fillna(0).values
# only use weekly signal on last day of week (ffill gives it after the friday; we need at friday close) - reindex ffill places at friday itself
eq2,tr2,IN2=run(s,start=30); print('weekly HA',eq2[-1],len(tr2),np.mean([t[2]>0 for t in tr2]),IN2.mean())
for fz in [0,0.001]: print('fee',fz,run(sig,fz)[0][-1])
