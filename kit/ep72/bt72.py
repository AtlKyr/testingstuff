import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; H=(d['High']*f).values; L=(d['Low']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
RO=d['Open'].values
FEE=0.0005
def supertrend(per=10,mult=3.0):
    tr=np.maximum(H-L,np.maximum(abs(H-np.r_[C[0],C[:-1]]),abs(L-np.r_[C[0],C[:-1]])))
    atr=pd.Series(tr).ewm(alpha=1/per,adjust=False).mean().values  # Wilder RMA
    hl2=(H+L)/2; ub=hl2+mult*atr; lb=hl2-mult*atr
    fu=ub.copy(); fl=lb.copy(); dirn=np.ones(n,int); st=np.zeros(n)
    for i in range(1,n):
        fu[i]=ub[i] if (ub[i]<fu[i-1] or C[i-1]>fu[i-1]) else fu[i-1]
        fl[i]=lb[i] if (lb[i]>fl[i-1] or C[i-1]<fl[i-1]) else fl[i-1]
        if dirn[i-1]==-1 and C[i]>fu[i]: dirn[i]=1
        elif dirn[i-1]==1 and C[i]<fl[i]: dirn[i]=-1
        else: dirn[i]=dirn[i-1]
        st[i]=fl[i] if dirn[i]==1 else fu[i]
    return dirn,st,fu,fl
WU=60
def run(per=10,mult=3.0,fee=FEE):
    dirn,st,fu,fl=supertrend(per,mult)
    sh=0; cash=10000.0; eq=np.full(n,np.nan); trades=[]; IN=np.zeros(n,bool); ent=None
    for i in range(WU,n):
        if i>WU:
            want=dirn[i-1]==1
            if want and sh==0: sh=cash*(1-fee)/O[i]; cash=0; ent=(i,O[i])
            elif (not want) and sh>0: cash=sh*O[i]*(1-fee); sh=0; trades.append(dict(b=str(idx[ent[0]].date()),s=str(idx[i].date()),r=O[i]/ent[1]-1,days=i-ent[0])); ent=None
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    if ent: trades.append(dict(b=str(idx[ent[0]].date()),s=None,r=C[-1]/ent[1]-1,days=n-1-ent[0]))
    return eq,trades,IN,dirn,st
eq,tr,IN,dirn,st=run()
bh=np.full(n,np.nan); bh[WU+1:]=10000*(1-FEE)*C[WU+1:]/O[WU+1]
print('start',idx[WU+1].date(),'final',eq[-1],'bh',bh[-1],'trades',len(tr),'win',np.mean([t['r']>0 for t in tr]),'tim',IN[WU+1:].mean())
e=eq[WU:]; print('mdd',(e/np.maximum.accumulate(e)-1).min())
for p,m in [(10,2),(10,3),(10,4),(7,3),(14,3),(20,3)]:
    print(p,m,round(run(p,m)[0][-1]))
for fz in (0,0.001): print('fee',fz,round(run(fee=fz)[0][-1]))
r=eq/bh
print('lead frac',np.nanmean(r[WU+1:]>1),'max ratio',np.nanmax(r),idx[np.nanargmax(r)].date())
last=np.where(r>1)[0]; print('last lead',idx[last[-1]].date() if len(last) else None)
for y in range(2005,2025):
    a=np.where(idx.year==y)[0]; a=a[a>WU]; i0=a[0]-1
    print(y, round(eq[a[-1]]/eq[i0]-1,3), round(C[a[-1]]/C[i0]-1,3), sum(1 for t in tr if t['b'][:4]==str(y)))
R=sorted(tr,key=lambda t:t['r']); print('worst',R[:3]); print('best',R[-3:])
print('longest',max(tr,key=lambda t:t['days']))
hi=0;tot=0
for a,b in zip(tr[:-1],tr[1:]):
    i=idx.get_loc(pd.Timestamp(a['s'])); j=idx.get_loc(pd.Timestamp(b['b'])); tot+=1; hi+=int(O[j]>O[i])
hir=0
for a,b in zip(tr[:-1],tr[1:]):
    i=idx.get_loc(pd.Timestamp(a['s'])); j=idx.get_loc(pd.Timestamp(b['b'])); hir+=int(RO[j]>RO[i])
y08=[np.where(idx.year==2008)[0]]; a=y08[0]; i0=a[0]-1
J=dict(start=str(idx[WU+1].date()),final=float(eq[-1]),bh=float(bh[-1]),trades=len(tr),win=float(np.mean([t['r']>0 for t in tr])),tim=float(IN[WU+1:].mean()),
  mdd=float((e/np.maximum.accumulate(e)-1).min()),mdd_bh=float(np.nanmin(bh[WU+1:]/np.maximum.accumulate(bh[WU+1:])-1)),
  rebuy_higher=hi,rebuy_higher_raw=hir,rebuys=tot,y2008=float(eq[a[-1]]/eq[i0]-1),y2008_bh=float(C[a[-1]]/C[i0]-1),
  max_ratio=float(np.nanmax(r)),max_ratio_d=str(idx[np.nanargmax(r)].date()),last_lead=str(idx[last[-1]].date()),
  variants={f'{p}/{m}':round(run(p,m)[0][-1]) for p,m in [(10,2),(10,4),(7,3),(14,3),(20,3)]},fee0=round(run(fee=0)[0][-1]),fee10=round(run(fee=0.001)[0][-1]),trades_list=tr)
json.dump(J,open('results72.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),st=st,dirn=dirn),index=idx).to_csv('sim72.csv')
print({k:v for k,v in J.items() if k!='trades_list'})
