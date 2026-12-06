import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RC=d['Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
FEE=0.0005; WU=200
sma=pd.Series(RC).rolling(200).mean().values
def run(X=0.10,fee=FEE):
    sh=0;cash=10000.;eq=np.full(n,np.nan);ev=[];IN=np.zeros(n,bool)
    for i in range(WU+1,n):
        if i==WU+1: sh=cash*(1-fee)/O[i];cash=0
        else:
            j=i-1; ext=RC[j]/sma[j]-1
            if sh>0 and ext>=X: cash=sh*O[i]*(1-fee);sh=0;ev.append([i,None])
            elif sh==0 and RC[j]<=sma[j]: sh=cash*(1-fee)/O[i];cash=0;ev[-1][1]=i
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,ev,IN
eq,ev,IN=run()
S=WU+1
bh=np.full(n,np.nan); bh[S:]=10000*(1-FEE)*C[S:]/O[S]
R=dict(start=str(idx[S].date()),final=float(eq[-1]),bh=float(bh[-1]),sells=len(ev))
rows=[]
for a,b in ev:
    r=dict(s=str(idx[a].date()),b=str(idx[b].date()) if b else None,adj=float(O[b]/O[a]-1) if b else float(C[-1]/O[a]-1),raw=float(RO[b]/RO[a]-1) if b else float(RC[-1]/RO[a]-1),
           months=float((idx[b if b else n-1]-idx[a]).days/30.44), ext=float(RC[a-1]/sma[a-1]-1))
    rows.append(r)
R['rows']=rows
R['cheaper_adj']=sum(1 for r in rows if r['b'] and r['adj']<0); R['cheaper_raw']=sum(1 for r in rows if r['b'] and r['raw']<0); R['rebuys']=sum(1 for r in rows if r['b'])
la=ev[-1][0]; R['last_sell']=str(idx[la].date()); R['last_min_ext']=float(np.min(RC[la:]/sma[la:]-1)); R['last_min_ext_d']=str(idx[la+int(np.argmin(RC[la:]/sma[la:]-1))].date())
R['after_last_raw']=float(RC[-1]/RO[la]-1); R['after_last_adj']=float(C[-1]/O[la]-1)
y24=np.where(idx.year==2024)[0]; R['spy2024_raw']=float(RC[y24[-1]]/RC[y24[0]-1]-1); R['spy2024_adj']=float(C[y24[-1]]/C[y24[0]-1]-1)
R['min_ext_2024']=float(np.min(RC[y24]/sma[y24]-1))
R['tim']=float(IN[S:].mean())
e=eq[S:]; R['mdd']=float((e/np.maximum.accumulate(e)-1).min()); hb=bh[S:]; R['mdd_bh']=float((hb/np.maximum.accumulate(hb)-1).min())
r=eq/bh; R['max_ratio']=float(np.nanmax(r)); R['max_ratio_d']=str(idx[np.nanargmax(r)].date())
lead=np.where(r[S+1:]>1.0005)[0]; R['ever_lead']=bool(len(lead)); R['last_lead']=str(idx[S+1+lead[-1]].date()) if len(lead) else None
R['var']={str(x):round(run(x)[0][-1]) for x in (0.08,0.12,0.15,0.20)}
R['fee0']=round(run(fee=0)[0][-1])
R['ratio_before_last']=float(r[la-1])
print(json.dumps({k:v for k,v in R.items() if k!='rows'},indent=0))
for x in rows: print(x)
json.dump(R,open('results79.json','w'),indent=1)
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int),sma=sma,ext=RC/sma-1),index=idx).iloc[S:].to_csv('sim79.csv')
