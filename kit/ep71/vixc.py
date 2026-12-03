import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; idx=d.index; n=len(C)
v=pd.read_csv('../ep24/vix.csv',parse_dates=[0]); v.columns=['d','v']; v['v']=pd.to_numeric(v['v'],errors='coerce'); v=v.dropna().set_index('d')['v'].reindex(idx).ffill().values
for HI in (40,35,30):
  for LO in (20,):
    armed=True; ev=[]
    i=0
    while i<n-1:
        if armed and v[i]>=HI:
            a=i+1; j=a
            while j<n and v[j-1]>=LO: j+=1
            # b = next open after first close < LO (after a)
            k=a
            while k<n and v[k]>=LO: k+=1
            b=k+1 if k+1<n else None
            ev.append((str(idx[i].date()),str(idx[a].date()),str(idx[b].date()) if b else None, v[i], O[b]/O[a]-1 if b else None, (b-a) if b else None))
            armed=False; i=k if k<n else n
        if not armed and i<n and v[i]<LO: armed=True
        i+=1
    print(HI,LO)
    tA=tB=0
    for e in ev:
        a=idx.get_loc(pd.Timestamp(e[1])); valA=10000*(1-0.0005)*C[-1]/O[a]
        valB=10000*(1-0.0005)*C[-1]/O[idx.get_loc(pd.Timestamp(e[2]))] if e[2] else 10000
        tA+=valA; tB+=valB
        print('  ',e[0],'A',e[1],'B',e[2],'vix',round(e[3],1),'B paid',round(e[4],3) if e[4] is not None else None,'days',e[5],'A',round(valA),'B',round(valB))
    print('  total A',round(tA),'B',round(tB))
