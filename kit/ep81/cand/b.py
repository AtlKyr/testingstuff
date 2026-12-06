import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
RO=d['Open'].values; RC=d['Close'].values; RH=d['High'].values; RL=d['Low'].values
FEE=0.0005
r=np.r_[np.nan,C[1:]/C[:-1]-1]
wd=idx.weekday
# red Friday -> next session
for th in (-0.01,-0.014,-0.02):
    fr=[i for i in range(1,n-1) if wd[i]==4 and r[i]<=th]
    nx=np.array([r[i+1] for i in fr])
    print('fri',th,len(fr),'next avg',nx.mean().round(4),'red',(nx<0).mean().round(2),'all-days avg',np.nanmean(r).round(4))
    # sell at fri close, buy back next close  -> strategy
    eq=10000.; 
    for i in range(1,n):
        pass
# strategy: sell at Friday close (if Fri<=th) buy back Monday close
def strat(th):
    v=10000*(1-FEE); out=False
    for i in range(1,n):
        if not out: v*=C[i]/C[i-1]
        if out: out=False; v*=(1-FEE)  # bought back at close i
        elif wd[i]==4 and r[i]<=th and i<n-1: v*=(1-FEE); out=True
    return v
print('bh',10000*(1-FEE)*C[-1]/C[0])
for th in (-0.01,-0.014,-0.02): print(th,round(strat(th)))
# three white soldiers raw candles
def tws(i):
    ok=all(RC[j]>RO[j] for j in (i-2,i-1,i)) and RC[i]>RC[i-1]>RC[i-2]
    ok=ok and RO[i-1]>RO[i-2] and RO[i-1]<RC[i-2] and RO[i]>RO[i-1] and RO[i]<RC[i-1]
    body=[(RC[j]-RO[j])/(RH[j]-RL[j]+1e-9) for j in (i-2,i-1,i)]
    return ok and min(body)>0.6
def tbc(i):
    ok=all(RC[j]<RO[j] for j in (i-2,i-1,i)) and RC[i]<RC[i-1]<RC[i-2]
    ok=ok and RO[i-1]<RO[i-2] and RO[i-1]>RC[i-2] and RO[i]<RO[i-1] and RO[i]>RC[i-1]
    body=[(RO[j]-RC[j])/(RH[j]-RL[j]+1e-9) for j in (i-2,i-1,i)]
    return ok and min(body)>0.6
S=[i for i in range(3,n-1) if tws(i)]; B=[i for i in range(3,n-1) if tbc(i)]
print('soldiers',len(S),'crows',len(B))
for H in (5,10,21):
    rs=[O[min(i+1+H,n-1)]/O[i+1]-1 for i in S]; rb=[O[min(i+1+H,n-1)]/O[i+1]-1 for i in B]
    print(H,'sold avg',np.mean(rs).round(4),'win',np.mean(np.array(rs)>0).round(2),'crow avg',np.mean(rb).round(4),'win',np.mean(np.array(rb)>0).round(2))
# strategy: buy on soldiers, sell on crows
sh=0;cash=10000.;tr=[]
sig=np.zeros(n);sig[S]=1;sig[B]=-1
for i in range(1,n):
    if sig[i-1]==1 and sh==0: sh=cash*(1-FEE)/O[i];cash=0;b=i
    elif sig[i-1]==-1 and sh>0: cash=sh*O[i]*(1-FEE);sh=0;tr.append(O[i]/O[b]-1)
print('soldier/crow',round(cash+sh*C[-1]),len(tr),np.mean(np.array(tr)>0) if tr else None)
