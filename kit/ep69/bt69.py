import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d.Open*f).values; C=d['Adj Close'].values; idx=d.index; N=len(d); V=d.Volume.values
RC=d.Close.values
sgn=np.sign(np.diff(C,prepend=C[0])); OBV=np.cumsum(sgn*V)
def run(L=20, fee=0.0005, start=59):
    ma=pd.Series(OBV).rolling(L).mean().values
    want=OBV>ma
    cash=10000.; sh=0; pos=False; tr=[]; eq=np.full(N,np.nan); inn=np.zeros(N,bool)
    for i in range(start,N):
        if i>start:
            w=want[i-1]
            if w and not pos: sh=cash*(1-fee)/O[i]; cash=0; pos=True; ent=O[i]; ei=i
            elif (not w) and pos: cash=sh*O[i]*(1-fee); sh=0; pos=False; tr.append(dict(b=str(idx[ei].date()),s=str(idx[i].date()),r=float(O[i]/ent-1),days=int(i-ei)))
        eq[i]=cash+sh*C[i]; inn[i]=pos
    if pos: tr.append(dict(b=str(idx[ei].date()),s='open',r=float(C[-1]/ent-1),days=int(N-1-ei)))
    return eq,tr,inn,ma
eq,tr,inn,ma=run()
start=59
bh=np.full(N,np.nan); bh[start]=10000; bh[start+1:]=10000*(1-0.0005)/O[start+1]*C[start+1:]
r=np.array([t['r'] for t in tr]); dd=np.array([t['days'] for t in tr])
s=pd.Series(eq[start:],index=idx[start:]); b=pd.Series(bh[start:],index=idx[start:])
print('start',idx[start].date(),'final',round(eq[-1]),'bh',round(bh[-1]),'trades',len(tr),'win %.3f'%(r>0).mean(),'in %.3f'%inn[start:].mean())
print('maxdd',round((s/s.cummax()-1).min(),3),round((b/b.cummax()-1).min(),3))
print('days: 1d',(dd<=1).sum(),'<=2',(dd<=2).sum(),'<=5',(dd<=5).sum(),'median',np.median(dd),'max',dd.max())
print('avg win %.2f avg loss %.2f'%(r[r>0].mean()*100,r[r<=0].mean()*100))
for fee in (0.0,0.001):
    e,_,_,_=run(fee=fee); print('fee',fee,round(e[-1]))
for L in (10,20,30,50):
    e,t2,_,_=run(L); print('L',L,round(e[-1]),len(t2))
lead=s.values/b.values; print('max lead %.2f'%lead.max(), idx[start+lead.argmax()].date(), 'last ahead', idx[start+np.where(lead>1)[0][-1]].date() if (lead>1).any() else None)
for y in range(2005,2025):
    i0=np.searchsorted(idx,pd.Timestamp(f'{y}-01-01')); i1=np.searchsorted(idx,pd.Timestamp(f'{y}-12-31'),side='right')-1
    a0=eq[max(i0-1,start)]; print(y,'strat %.1f'%((eq[i1]/a0-1)*100),'bh %.1f'%((C[i1]/C[max(i0-1,start)]-1)*100),'trades',sum(1 for t in tr if t['b'].startswith(str(y))), 'in %.2f'%inn[i0:i1+1].mean())
# best days missed
dr=np.r_[np.nan,C[1:]/C[:-1]-1]
best=np.argsort(np.nan_to_num(dr[start+1:],nan=-9))[::-1][:10]+start+1
print('best10 in market', [ (str(idx[i].date()), bool(inn[i] and inn[i-1])) for i in best])
worst=np.argsort(np.nan_to_num(dr[start+1:],nan=9))[:10]+start+1
print('worst10 in market', [ (str(idx[i].date()), bool(inn[i] and inn[i-1])) for i in worst])
json.dump(dict(final=float(eq[-1]),bh=float(bh[-1]),trades=tr,n=len(tr)),open('results69.json','w'),indent=0)
pd.DataFrame({'eq':eq,'bh':bh,'IN':inn,'OBV':OBV,'MA':ma},index=idx).iloc[start:].to_csv('sim69.csv')
