import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; d['O']=d['Open']*f; d['C']=d['Adj Close']
m=d['C'].resample('ME').last(); mr=m.pct_change()
nxt=mr.shift(-1)
print("Novembers:"); nov=mr[mr.index.month==11]; print((nov*100).round(2).to_string())
print("Dec after Nov:", (mr[mr.index.month==12]*100).round(2).values)
for th in [-0.02,-0.03,-0.037,-0.05]:
    sel=mr<=th
    print(th, sel.sum(), "next mean %.2f"%(nxt[sel].mean()*100), "up %d/%d"%((nxt[sel]>0).sum(), nxt[sel].notna().sum()), "all mean %.2f"%(nxt.mean()*100))
# strategy: after month <= th, cash for next month (sell first open of next month, buy back first open of month after)
def run(th, fee=0.0005):
    first=d.groupby(d.index.to_period('M')).head(1)
    cash=10000; sh=0; inm=False
    months=list(mr.index)
    eq=[]
    # month-level simulation using opens of first days
    fo=first['O']; fo.index=fo.index.to_period('M')
    per=list(fo.index)
    sh=10000*(1-fee)/fo.iloc[0]; cash=0; trades=0
    out_months=[]
    for i,p in enumerate(per[1:],1):
        prev=per[i-1]
        r=mr.get(prev.to_timestamp('M'),np.nan) if False else mr[mr.index.to_period('M')==prev]
        r=r.iloc[0] if len(r) else np.nan
        if sh>0 and r<=th:
            cash=sh*fo[p]*(1-fee); sh=0; trades+=1; out_months.append(str(p))
        elif sh==0 and not (r<=th):
            sh=cash*(1-fee)/fo[p]; cash=0
    final = sh*d['C'].iloc[-1] if sh>0 else cash
    return final,trades,out_months
for th in [-0.02,-0.03,-0.037,-0.04,-0.05]:
    fin,t,om=run(th); print(th, round(fin), t, om if t<25 else '')
print("BH", 10000*(1-0.0005)/d['O'].iloc[0]*d['C'].iloc[-1])
