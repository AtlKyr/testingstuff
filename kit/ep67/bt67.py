import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d.Open*f).values; C=d['Adj Close'].values; idx=d.index; N=len(d); FEE=0.0005
RC=d['Close'].values
# first trading day of each month
ym=idx.year*100+idx.month
firsts=[i for i in range(N) if i==0 or ym[i]!=ym[i-1]]
eq={m:np.zeros(N) for m in range(1,13)}
rets={m:[] for m in range(1,13)}; raw={m:[] for m in range(1,13)}
for m in range(1,13):
    v=10000.; sh=0; pos=False
    fi=set(firsts)
    for i in range(N):
        if i in fi:
            if pos:   # sell at this first open of the next month
                v=sh*O[i]*(1-FEE); sh=0; pos=False; rets[m].append(v/v0-1); raw[m].append(RC[i-1]/rc0-1)
            if idx[i].month==m:
                v0=v; sh=v*(1-FEE)/O[i]; v=0; pos=True; rc0=RC[i-1] if i>0 else O[i]/f.values[i]
        eq[m][i]=v+sh*C[i]
    if pos:
        rets[m].append(sh*C[-1]/v0-1); raw[m].append(RC[-1]/rc0-1)
fin={m:float(eq[m][-1]) for m in eq}
bh=10000*(1-FEE)/O[0]*C
names=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
rank=sorted(fin,key=lambda m:-fin[m])
for m in rank: print(names[m-1], round(fin[m]), 'up',sum(r>0 for r in rets[m]),'/',len(rets[m]), 'worst %.1f'%(min(rets[m])*100), 'best %.1f'%(max(rets[m])*100))
print('BH',round(bh[-1]))
# December details
dec=[(idx[firsts[k]].year, round(rets[12][j]*100,2)) for j,k in enumerate([k for k in range(len(firsts)) if idx[firsts[k]].month==12])]
print('DEC',dec)
jul=[(2005+j, round(r*100,2)) for j,r in enumerate(rets[7])]; print('JUL',jul)
# running rank of December over time (at each year end)
for y in range(2005,2025):
    i=np.searchsorted(idx,pd.Timestamp(f'{y}-12-31'),side='right')-1
    vals={m:eq[m][i] for m in eq}; r=sorted(vals,key=lambda m:-vals[m]).index(12)+1; rj=sorted(vals,key=lambda m:-vals[m]).index(7)+1
    lead=names[max(vals,key=vals.get)-1]
    print(y,'DEC rank',r,'JUL rank',rj,'leader',lead, round(vals[12]),round(vals[7]))
res=dict(fin={names[m-1]:fin[m] for m in fin}, bh=float(bh[-1]), rank=[names[m-1] for m in rank],
 up={names[m-1]:int(sum(r>0 for r in rets[m])) for m in rets}, n={names[m-1]:len(rets[m]) for m in rets},
 worst={names[m-1]:float(min(rets[m])) for m in rets}, dec=dec, jul=jul)
# fee stress
json.dump(res,open('results67.json','w'),indent=1)
pd.DataFrame({**{names[m-1]:eq[m] for m in eq},'bh':bh},index=idx).to_csv('sim67.csv')
