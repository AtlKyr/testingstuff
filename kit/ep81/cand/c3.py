import pandas as pd, numpy as np
exec(open('c.py').read().split("s=pd.Series")[0])
s=pd.Series
RO=d['Open'].values; RC=d['Close'].values; RH=d['High'].values; RL=d['Low'].values
# relaxed soldiers / crows
g=(RC>RO); rng=RH-RL+1e-9; body=abs(RC-RO)/rng
sold=np.zeros(n,bool); crow=np.zeros(n,bool)
for i in range(3,n):
    if all(g[i-k] and body[i-k]>0.5 for k in range(3)) and RC[i]>RC[i-1]>RC[i-2]: sold[i]=True
    if all((not g[i-k]) and body[i-k]>0.5 for k in range(3)) and RC[i]<RC[i-1]<RC[i-2]: crow[i]=True
print('soldiers',sold.sum(),'crows',crow.sum())
st=np.zeros(n,bool); cur=False
for i in range(n):
    if sold[i]: cur=True
    if crow[i]: cur=False
    st[i]=cur
print('soldier/crow',run(st))
# 10-day hold after soldiers
# envelope: buy when close < SMA20*0.95, sell when close > SMA20
sma20=s(C).rolling(20).mean().values; env=np.zeros(n,bool);cur=False
for i in range(n):
    if not np.isnan(sma20[i]):
        if C[i]<sma20[i]*0.95: cur=True
        elif C[i]>sma20[i]: cur=False
    env[i]=cur
print('envelope 5%',run(env))
# squeeze: BB width 20,2 at 120-day low -> next close above upper band buy, below middle sell
m=s(C).rolling(20).mean(); sd=s(C).rolling(20).std(); up=m+2*sd; lo_=m-2*sd; bw=(up-lo_)/m
sq=(bw<=bw.rolling(120).min()*1.05).values
q=np.zeros(n,bool);cur=False;armed=0
for i in range(n):
    if sq[i]: armed=10
    if armed>0 and C[i]>up.values[i]: cur=True
    if C[i]<m.values[i]: cur=False
    armed-=1; q[i]=cur
print('squeeze',run(q))
WU=60
sh=0;cash=10000.;eq=np.full(n,np.nan);tr=[]
for i in range(WU,n):
    if i>WU:
        w=st[i-1]
        if w and sh==0: sh=cash*(1-FEE)/O[i];cash=0;b=i
        elif (not w) and sh>0: cash=sh*O[i]*(1-FEE);sh=0;tr.append((idx[b].date(),idx[i].date(),round(O[i]/O[b]-1,3),round(RO[i]/RO[b]-1,3)))
    eq[i]=sh*C[i] if sh>0 else cash
for t in tr: print(t)
print('open?',sh>0, idx[b].date() if sh>0 else None)
bh=np.full(n,np.nan); bh[WU+1:]=10000*(1-FEE)*C[WU+1:]/O[WU+1]
r=eq/bh
for dd_ in ('2008-12-31','2009-03-09','2012-12-31','2016-12-30','2020-03-23','2021-12-31','2022-09-08','2022-12-30','2023-12-29','2024-12-31'):
    i=idx.get_loc(pd.Timestamp(dd_)); print(dd_, round(eq[i]), round(bh[i]), round(r[i],2))
print('crows dates',[str(idx[i].date()) for i in np.where(crow)[0]])
