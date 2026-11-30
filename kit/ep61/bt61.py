import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
C=d['Adj Close'].values; RC=d['Close'].values; idx=d.index; FEE=0.0005; n=len(C)
r=np.r_[np.nan, C[1:]/C[:-1]-1]
P=idx.to_period('M'); per=list(pd.unique(P))
pos=np.zeros(n,int); fromend=np.zeros(n,int)
for p in per:
    w=np.where(P==p)[0]
    for k,i in enumerate(w): pos[i]=k
    for k,i in enumerate(w[::-1]): fromend[i]=k
def masks(L=1,F=3):
    tom=(fromend<L)|(pos<F); tom[0]=False
    oth=~tom; oth[0]=False
    return tom,oth
def eq(mask,fee=FEE):
    e=10000.0; out=np.zeros(n); inn=False; nt=0
    for i in range(n):
        if i>0 and mask[i]:
            if not inn: e*=(1-fee); inn=True; nt+=1
            e*=(1+r[i])
        else:
            if inn: e*=(1-fee); inn=False
        out[i]=e
    return out,nt
tom,oth=masks(); A,na=eq(tom); B,nb=eq(oth)
bh=10000*(1-FEE)*C/C[0]
yrs=idx.year
def yr_end(x,y): return float(x[np.where(yrs==y)[0][-1]])
lead=A>B
flips=np.where(np.diff(lead.astype(int))!=0)[0]+1
last_A_lead=str(idx[np.where(lead)[0][-1]].date())
first_A_lead=str(idx[np.where(lead)[0][0]].date())
yret={y:(yr_end(A,y)/(yr_end(A,y-1) if y>2005 else 10000)-1, yr_end(B,y)/(yr_end(B,y-1) if y>2005 else 10000)-1, C[np.where(yrs==y)[0][-1]]/C[np.where(yrs==y)[0][0]-1 if y>2005 else 0]-1) for y in range(2005,2025)}
scan={f"{L}+{F}":[round(eq(masks(L,F)[0])[0][-1]),round(eq(masks(L,F)[1])[0][-1])] for L,F in [(1,3),(1,2),(2,3),(1,4),(2,2)]}
fees={str(fz):[round(eq(tom,fz)[0][-1]),round(eq(oth,fz)[0][-1])] for fz in [0.0,0.001]}
lA=np.nansum(np.log1p(r[tom])); lB=np.nansum(np.log1p(r[oth]))
R=dict(A=float(A[-1]),B=float(B[-1]),bh=float(bh[-1]),tom_frac=float(tom[1:].mean()),days_month=float(n/len(per)),
 tom_days=int(tom.sum()),oth_days=int(oth.sum()),trips_A=na,trips_B=nb,A08=yr_end(A,2008),B08=yr_end(B,2008),A12=yr_end(A,2012),B12=yr_end(B,2012),
 A13=yr_end(A,2013),B13=yr_end(B,2013),last_A_lead=last_A_lead,first_A_lead=first_A_lead,n_flips=len(flips),
 yret={str(k):[round(v[0],4),round(v[1],4),round(v[2],4)] for k,v in yret.items()},scan=scan,fees=fees,
 maxlead=float((A/B).max()),maxlead_d=str(idx[np.argmax(A/B)].date()),avgA=float(np.nanmean(r[tom])),avgB=float(np.nanmean(r[oth])),
 upA=float((r[tom]>0).mean()),upB=float((r[oth][1:]>0).mean()),logshare=float(lA/(lA+lB)),
 mddA=float((A/np.maximum.accumulate(A)-1).min()),mddB=float((B/np.maximum.accumulate(B)-1).min()))
json.dump(R,open('results61.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=A,bh=B,bh_all=bh,IN=tom.astype(int)),index=idx).to_csv('sim61.csv')
for k,v in R.items():
    if k!='yret': print(k,v)
print({k:v for k,v in R['yret'].items() if k in ('2008','2009','2012','2013','2010','2020')})
print('flip dates',[str(idx[i].date()) for i in flips][:12], '...', [str(idx[i].date()) for i in flips][-6:])
