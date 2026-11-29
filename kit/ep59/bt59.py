import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; H=(d['High']*f).values; L=(d['Low']*f).values; C=d['Adj Close'].values
RO=d['Open'].values; RC=d['Close'].values; idx=d.index; n=len(C)
FEE=0.0005; HOLD=5; START=1
def engulf(i, down=False):
    if i<1: return False
    ok = RC[i-1]<RO[i-1] and RC[i]>RO[i] and RO[i]<=RC[i-1] and RC[i]>=RO[i-1]
    if down: ok = ok and i>=5 and RC[i-1]<RC[i-5]
    return ok
def run(hold=HOLD, fee=FEE, down=False, dates=None):
    sh=0; cash=10000.0; tin=None; eq=np.zeros(n); IN=np.zeros(n,bool); tr=[]; sig=[]
    for i in range(n):
        if sh>0 and i==tin+hold:
            cash=sh*O[i]*(1-fee); tr[-1].update(x=str(idx[i].date()),xi=i,r=O[i]/tr[-1]['px']-1); sh=0
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
        if engulf(i,down): sig.append(i)
        if sh==0 and i+1<n and engulf(i,down):
            sh=cash*(1-fee)/O[i+1]; cash=0; tin=i+1; tr.append(dict(s=str(idx[i].date()),si=i,b=str(idx[i+1].date()),bi=i+1,px=O[i+1]))
    eq[-1]=sh*C[-1] if sh>0 else cash
    return eq,IN,tr,sig
eq,IN,tr,sig=run()
bh=10000*(1-FEE)/O[0]*C
done=[t for t in tr if 'r' in t]; r=np.array([t['r'] for t in done])
def mdd(x): return float((x/np.maximum.accumulate(x)-1).min())
scan={str(h):round(run(h)[0][-1]) for h in [1,3,5,10,21]}
fees={str(fz):round(run(HOLD,fz)[0][-1]) for fz in [0.0,0.001]}
down=round(run(HOLD,down=True)[0][-1])
best=sorted(done,key=lambda t:-t['r'])[:3]; worst=sorted(done,key=lambda t:t['r'])[:5]
# money peak and when below $10K
R=dict(final=float(eq[-1]),bh=float(bh[-1]),signals=len(sig),trades=len(done),win=float((r>0).mean()),avg=float(r.mean()),tim=float(IN.mean()),
  mdd=mdd(eq),mdd_bh=mdd(bh),scan=scan,fees=fees,down=down,peak=float(eq.max()),peak_d=str(idx[eq.argmax()].date()),
  best=best,worst=worst,trade_list=done)
# year by year
y=pd.Series(eq,index=idx).resample('YE').last(); R['years']={str(k.year):round(v) for k,v in y.items()}
json.dump(R,open('results59.json','w'),default=lambda o:o.item() if hasattr(o,'item') else str(o),indent=1)
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int)),index=idx).to_csv('sim59.csv')
for k in ['final','bh','signals','trades','win','avg','tim','mdd','mdd_bh','scan','fees','down','peak','peak_d','years']: print(k,R[k])
print('best',[(t['s'],round(t['r']*100,1)) for t in best]); print('worst',[(t['s'],round(t['r']*100,1)) for t in worst])
