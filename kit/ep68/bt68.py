import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d.Open*f).values; C=d['Adj Close'].values; idx=d.index; N=len(d)
RO=d.Open.values; RC=d.Close.values
hi=pd.Series(C).rolling(252).max().values
def run(tp=0.20, sl=0.08, fee=0.0005, start=251):
    cash=10000.; sh=0; pos=False; ent=None; tr=[]; eq=np.full(N,np.nan); inn=np.zeros(N,bool); pend=None
    for i in range(start,N):
        if pend=='buy': sh=cash*(1-fee)/O[i]; cash=0; pos=True; ent=O[i]; ei=i
        elif pend=='sell': cash=sh*O[i]*(1-fee); sh=0; pos=False; tr.append(dict(b=str(idx[ei].date()),s=str(idx[i].date()),bi=ei,si=i,r=O[i]/ent-1,rr=RO[i]/RO[ei]-1,sig=sig))
        pend=None
        if not pos and C[i]>=hi[i]-1e-9: pend='buy'
        elif pos and C[i]>=ent*(1+tp): pend='sell'; sig='TP'
        elif pos and C[i]<=ent*(1-sl): pend='sell'; sig='SL'
        eq[i]=cash+sh*C[i]; inn[i]=pos
    return eq,tr,inn
eq,tr,inn=run()
start=251
bh=np.full(N,np.nan); bh[start:]=10000*(1-0.0005)/O[start+1]*C[start:]  # buys at first possible open
# fair B&H: buy at open of day start+1? strategy can first buy at start+1 open. use start+1 open, value before = 10000
bh[start]=10000
print('start',idx[start].date(),'final',round(eq[-1]),'bh',round(bh[-1]),'trades',len(tr),'wins',sum(t['r']>0 for t in tr))
for t in tr: print(t['b'],t['s'],t['sig'],round(t['r']*100,1),round(t['rr']*100,1))
dd=lambda x:(x/np.fmax.accumulate(x)-1)
s=pd.Series(eq[start:]); b=pd.Series(bh[start:])
print('maxdd',round((s/s.cummax()-1).min(),3),round((b/b.cummax()-1).min(),3),'time in',inn[start:].mean().round(3))
lead=s.values/b.values
print('max lead',lead.max().round(3),idx[start+lead.argmax()].date(),'last day ahead',idx[start+np.where(lead>1)[0][-1]].date())
for y in range(2006,2025):
    i=np.searchsorted(idx,pd.Timestamp(f'{y}-12-31'),side='right')-1
    print(y,round(eq[i]),round(bh[i]),round(eq[i]/bh[i],2))
# rebuy prices after each sell
for t in tr:
    nb=[u for u in tr if u['bi']>t['si']]
    if nb: print('sold',t['s'],'rebuy',nb[0]['b'],'raw price chg %.1f'%((RO[nb[0]['bi']]/RO[t['si']]-1)*100),'adj %.1f'%((O[nb[0]['bi']]/O[t['si']]-1)*100))
res=dict(final=float(eq[-1]),bh=float(bh[-1]),trades=[{k:(float(v) if isinstance(v,(float,np.floating)) else (int(v) if isinstance(v,(np.integer,)) else v)) for k,v in t.items()} for t in tr])
for tp,sl in ((0.25,0.08),(0.20,0.07),(0.15,0.08),(0.20,0.10),(0.30,0.08),(0.20,0.05)):
    e,t2,_=run(tp,sl); res[f'v_{tp}_{sl}']=float(e[-1]); print('var',tp,sl,round(e[-1]),len(t2))
for fee in (0.0,0.001,0.002):
    e,_,_=run(fee=fee); res[f'fee_{fee}']=float(e[-1]); print('fee',fee,round(e[-1]))
json.dump(res,open('results68.json','w'),indent=1)
pd.DataFrame({'eq':eq,'bh':bh,'IN':inn},index=idx).iloc[start:].to_csv('sim68.csv')
