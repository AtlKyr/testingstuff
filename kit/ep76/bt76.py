# Autopsy #76 - "Bad jobs news vs great jobs news": real-time FIRST-PRINT payroll change from ALFRED PAYEMS vintages
# (vintage date = Employment Situation release date, 8:30 ET before the open). Twin BAD owns SPY from the open of every
# release with a NEGATIVE first print to the open of the next release (one "month"); twin BEST does the same after the 36
# strongest first prints (same count). Otherwise cash 0%. 0.05%/side. $10,000 each. Buy & hold = first open -> last adj close.
import pandas as pd, numpy as np, json
fp=pd.read_csv('firstprints.csv'); fp=fp[fp.rel!='2020-05-11'].reset_index(drop=True)   # 05-11 = correction vintage
s=pd.read_csv('spy.csv',parse_dates=['Date']).set_index('Date')
f=s['Adj Close']/s['Close']; O=s.Open*f; C=s['Adj Close']; idx=s.index; N=len(idx); RO=s.Open; RC=s.Close
fp['rel']=pd.to_datetime(fp.rel); fp['i']=[idx.searchsorted(d) for d in fp.rel]
fp=fp[fp.i<N].reset_index(drop=True)
fp['j']=fp.i.shift(-1).fillna(N-1).astype(int)
assert len(fp)==240, len(fp)
FEE=0.0005
def twin(sel):
    own=np.zeros(N,bool); legs=[]
    for i,j in zip(fp.i[sel],fp.j[sel]): legs.append((i,j))
    cash=10000.; sh=0.; eq=np.zeros(N); legd={i:j for i,j in legs}; exit_at=None
    for k in range(N):
        if exit_at is not None and k==exit_at:
            if k in legd:   # next release is also a pick -> stay in
                exit_at=legd[k]
            else:
                cash=sh*O.iloc[k]*(1-FEE); sh=0; exit_at=None
        elif exit_at is None and k in legd:
            sh=cash*(1-FEE)/O.iloc[k]; cash=0; exit_at=legd[k]
        eq[k]=cash+sh*C.iloc[k]
        own[k]= sh>0
    return pd.Series(eq,idx), own
neg=fp['first']<0
pos=fp[fp['first']>0]
best=(fp['first']>=300).values
best_idx=fp.index[best]
EB,OB=twin(neg.values); EG,OG=twin(best)
BH=10000*(1-FEE)/O.iloc[0]*C
R={}
R['n_bad']=int(neg.sum()); R['n_best']=int(best.sum())
R['bad']=round(float(EB.iloc[-1]),2); R['best']=round(float(EG.iloc[-1]),2); R['bh']=round(float(BH.iloc[-1]),2)
R['bad_min']=round(float(fp[neg]['first'].max()))  # smallest loss (-4)
R['best_min']=int(fp.loc[best_idx,'first'].min())
R['days_bad']=int(OB.sum()); R['days_best']=int(OG.sum())
# leader timeline
lead=np.sign(EB.values-EG.values)
ch=[(idx[k].date().isoformat(), 'BAD' if lead[k]>0 else 'BEST') for k in range(1,N) if lead[k]!=lead[k-1] and lead[k]!=0]
R['lead_changes']=ch
R['bad_low']=round(float(EB.min()),2); R['bad_low_day']=EB.idxmin().date().isoformat()
# year-end values
R['ye']={str(y):[round(float(EB[EB.index.year==y].iloc[-1])),round(float(EG[EG.index.year==y].iloc[-1]))] for y in range(2005,2025)}
# 2020 legs (hidden thing: May 8 2020 = -20.5 million first print)
for d in ['2020-04-03','2020-05-08']:
    r=fp[fp.rel==d].iloc[0]; i,j=int(r.i),int(r.j)
    R['leg_'+d]=dict(first=int(r['first']),buy=idx[i].date().isoformat(),sell=idx[j].date().isoformat(),
        adj=round(float(O.iloc[j]/O.iloc[i]-1)*100,2),raw=round(float(RO.iloc[j]/RO.iloc[i]-1)*100,2),day=round(float(C.iloc[i]/C.iloc[i-1]-1)*100,2))
# without 2020
nm=neg.values & ~(fp.rel.dt.year==2020).values
R['bad_no2020']=round(float(twin(nm)[0].iloc[-1]),2)
nm2=neg.values & ~(fp.rel==pd.Timestamp('2020-05-08')).values
R['bad_noMay2020']=round(float(twin(nm2)[0].iloc[-1]),2)
# sensitivity: best N
R['bestN']={n:round(float(twin(fp.index.isin(pos.nlargest(n,'first').index))[0].iloc[-1])) for n in [20,30,36,40,50,60]}
R['bad_thr']={t:round(float(twin((fp['first']<t).values)[0].iloc[-1])) for t in [0,-50,-100,-200]}
FEE=0.0; R['bad_nofee']=round(float(twin(neg.values)[0].iloc[-1])); R['best_nofee']=round(float(twin(best)[0].iloc[-1])); FEE=0.0005
# months up
mret=[(O.iloc[j] if j<N-1 else C.iloc[-1])/O.iloc[i]-1 for i,j in zip(fp.i,fp.j)]
fp['mret']=mret
R['bad_up']=int((fp[neg].mret>0).sum()); R['best_up']=int((fp.loc[best_idx].mret>0).sum())
R['day_up_bad']=int(sum(C.iloc[i]/C.iloc[i-1]>1 for i in fp[neg].i))
# 2009-03-06 report and bottom
r=fp[fp.rel=='2009-03-06'].iloc[0]; R['mar09']=dict(first=int(r['first']),bottom=C.iloc[int(r.i):int(r.i)+5].idxmin().date().isoformat())
R['dd_bad']=round(float((EB/EB.cummax()-1).min())*100,1); R['dd_best']=round(float((EG/EG.cummax()-1).min())*100,1)
R['final']=R['bad']
json.dump(R,open('results76.json','w'),indent=1,default=lambda o:o.item())
pd.DataFrame({'BAD':EB,'BEST':EG,'BH':BH,'OB':OB.astype(int),'OG':OG.astype(int)}).to_csv('sim76.csv')
print(json.dumps(R,indent=1,default=lambda o:o.item()))
R2={t:[int((fp['first']>=t).sum()),round(float(twin((fp['first']>=t).values)[0].iloc[-1]))] for t in [200,250,300,350,400]}
R['boom_thr']=R2
R['first_boom']=fp[best].rel.min().date().isoformat()
R['final']=R['bad']
json.dump(R,open('results76.json','w'),indent=1,default=lambda o:o.item())
print('THRESH')
for t in [200,250,300,350,400,500]:
    sel=(fp['first']>=t).values
    e,_=twin(sel); print(t,int(sel.sum()),round(float(e.iloc[-1])), 'first yr', fp[sel].rel.dt.year.min())
