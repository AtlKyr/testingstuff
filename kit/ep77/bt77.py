# Autopsy #77 - "Don't fight the Fed": own SPY only while the Fed's LAST rate move was a CUT; cash while it was a HIKE.
# FRED DFEDTAR (to 2008-12-15) + DFEDTARU (from 2008-12-16); a change on FRED date d -> act at the NEXT trading day's open.
# 0.05%/side, cash 0%, $10,000, SPY 2005-01-03 .. 2024-12-31. Buy & hold = first open -> last adj close.
import pandas as pd, numpy as np, json
a=pd.read_csv('DFEDTAR.csv',index_col=0,parse_dates=True).iloc[:,0]
b=pd.read_csv('DFEDTARU.csv',index_col=0,parse_dates=True).iloc[:,0]
r=pd.concat([a[a.index<'2008-12-16'],b[b.index>='2008-12-16']]).astype(float)
ch=r.diff(); ev=ch[ch!=0].dropna(); ev=ev[ev.index>='2004-01-01']
s=pd.read_csv('spy.csv',parse_dates=['Date']).set_index('Date')
f=s['Adj Close']/s['Close']; O=s.Open*f; C=s['Adj Close']; idx=s.index; N=len(idx); RO=s.Open; RC=s.Close
FEE=0.0005
def run(evs, fee=FEE, invert=False):
    # state at start: last move before 2005
    pre=evs[evs.index<idx[0]]; last=np.sign(pre.iloc[-1]) if len(pre) else 0
    want0 = (last<0) != invert
    sig={}
    for d,v in evs[evs.index>=idx[0]].items():
        k=idx.searchsorted(d,side='right')   # next trading day after FRED date
        if k<N: sig[k]=((v<0)!=invert)
    cash=10000.; sh=0.; inm=False; eq=np.zeros(N); tr=[]
    if want0: sh=cash*(1-fee)/O.iloc[0]; cash=0; inm=True; tr.append(('B',0))
    for k in range(N):
        if k in sig and k>0:
            w=sig[k]
            if w and not inm: sh=cash*(1-fee)/O.iloc[k]; cash=0; inm=True; tr.append(('B',k))
            elif (not w) and inm: cash=sh*O.iloc[k]*(1-fee); sh=0; inm=False; tr.append(('S',k))
        eq[k]=cash+sh*C.iloc[k]
    return pd.Series(eq,idx), tr
E,tr=run(ev)
BH=10000*(1-FEE)/O.iloc[0]*C
R={'final':round(float(E.iloc[-1]),2),'bh':round(float(BH.iloc[-1]),2)}
R['trades']=[(t,idx[k].date().isoformat(),round(float(O.iloc[k]),2),round(float(RO.iloc[k]),2)) for t,k in tr]
inn=(E.diff()!=0)
R['time_in']=None
own=np.zeros(N,bool); st=False; tk={k:t for t,k in tr}
for k in range(N):
    if k in tk: st=(tk[k]=='B')
    own[k]=st
R['time_in']=round(float(own.mean()),3)
R['dd']=round(float((E/E.cummax()-1).min())*100,1); R['dd_bh']=round(float((BH/BH.cummax()-1).min())*100,1)
ratio=E/BH
R['last_lead']=ratio[ratio>1].index[-1].date().isoformat() if (ratio>1).any() else None
R['ye']={str(y):[round(float(E[E.index.year==y].iloc[-1])),round(float(BH[BH.index.year==y].iloc[-1]))] for y in range(2005,2025)}
# what he held in the 2008 crash
i07=idx.searchsorted(pd.Timestamp('2007-09-19')); ilow=idx.get_loc(pd.Timestamp('2009-03-09'))
R['buy07']=dict(day=idx[i07].date().isoformat(),open=round(float(O.iloc[i07]),2),raw=round(float(RO.iloc[i07]),2),
                low_adj=round(float(C.iloc[ilow]/O.iloc[i07]-1)*100,1),low_raw=round(float(RC.iloc[ilow]/RO.iloc[i07]-1)*100,1))
itop=idx.get_loc(pd.Timestamp('2007-10-09')); R['days_before_top']=int(itop-i07); R['top_vs_buy']=round(float(C.iloc[itop]/O.iloc[i07]-1)*100,1)
# opposite twin and variants
R['invert']=round(float(run(ev,invert=True)[0].iloc[-1]),2)
R['nofee']=round(float(run(ev,fee=0)[0].iloc[-1]),2)
R['n_hikes']=int((ev[ev.index>=idx[0]]>0).sum()); R['n_cuts']=int((ev[ev.index>=idx[0]]<0).sum())
# missed rallies while in cash
for a_,b_ in [('2005-01-03','2007-09-18'),('2015-12-17','2019-08-01'),('2022-03-17','2024-09-19')]:
    ia,ib=idx.searchsorted(pd.Timestamp(a_)),idx.searchsorted(pd.Timestamp(b_))
    R['cash_'+a_[:4]]=round(float(C.iloc[ib]/C.iloc[ia]-1)*100,1)
R['crash_08']=round(float(E[ '2007-09-19':'2009-03-09'].min()/E['2007-09-19':'2007-09-20'].iloc[0]-1)*100,1)
json.dump(R,open('results77.json','w'),indent=1,default=lambda o:o.item())
pd.DataFrame({'eq':E,'bh':BH,'IN':own.astype(int),'nofee':E}).to_csv('sim77.csv')
print(json.dumps({k:v for k,v in R.items() if k!='ye'},indent=0)); print(R['ye'])
