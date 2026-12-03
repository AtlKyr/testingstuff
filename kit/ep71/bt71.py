import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RO=d['Open'].values; RC=d['Close'].values; idx=d.index; n=len(C)
v=pd.read_csv('vix.csv',parse_dates=[0]); v.columns=['d','v']; v['v']=pd.to_numeric(v['v'],errors='coerce'); v=v.dropna().set_index('d')['v'].reindex(idx).ffill().values
FEE=0.0005
def rounds(HI=35,LO=20):
    armed=True; ev=[]; i=0
    while i<n-1:
        if armed and v[i]>=HI:
            a=i+1; k=a
            while k<n and v[k]>=LO: k+=1
            b=k+1 if k+1<n else None
            ev.append(dict(sig=i,a=a,b=b)); armed=False; i=k
            continue
        if not armed and v[i]<LO: armed=True
        i+=1
    return ev
def score(ev,fee=FEE):
    out=[]
    for e in ev:
        a,b=e['a'],e['b']
        A=10000*(1-fee)*C[-1]/O[a]; B=10000*(1-fee)*C[-1]/O[b]
        # A's worst point between a and b
        dd=(C[a:b+1].min()/O[a]-1)
        out.append(dict(sig=str(idx[e['sig']].date()),vix=round(float(v[e['sig']]),2),a=str(idx[a].date()),b=str(idx[b].date()),wait=int(b-a),
          paid_adj=float(O[b]/O[a]-1),paid_raw=float(RO[b]/RO[a]-1),A=float(A),B=float(B),A_dd=float(dd),cal_months=round((idx[b]-idx[a]).days/30.44,1)))
    return out
ev=rounds(); R=score(ev)
for r in R: print(r)
TA=sum(r['A'] for r in R); TB=sum(r['B'] for r in R)
print('A',TA,'B',TB,'A wins',sum(r['A']>r['B'] for r in R),'of',len(R))
scan={}
for hi in (30,35,40,45):
    for lo in (15,20,25):
        S=score(rounds(hi,lo)); scan[f'{hi}/{lo}']=(round(sum(r['A'] for r in S)),round(sum(r['B'] for r in S)),len(S),sum(r['A']>r['B'] for r in S))
print(scan)
# race lines: cumulative value over time of each twin (sum of open positions, cash = 10k waiting)
eqA=np.zeros(n); eqB=np.zeros(n); putA=np.zeros(n); 
for e in ev:
    a,b=e['a'],e['b']
    eqA[a:]+=10000*(1-FEE)*C[a:]/O[a]
    eqB[a:b]+=10000; eqB[b:]+=10000*(1-FEE)*C[b:]/O[b]
pd.DataFrame(dict(A=eqA,B=eqB,vix=v),index=idx).to_csv('sim71.csv')
J=dict(rounds=R,TA=TA,TB=TB,scan=scan,awins=int(sum(r['A']>r['B'] for r in R)),n=len(R),put=10000*len(R))
json.dump(J,open('results71.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
# lead changes in race
lead=np.sign(eqA-eqB); ch=np.where(np.diff(lead)!=0)[0]
print('lead changes',[(str(idx[i+1].date()),int(lead[i+1])) for i in ch][:30])
