import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; d['O']=d['Open']*f; d['C']=d['Adj Close']
m=d['C'].resample('ME').last(); mr=m.pct_change()
P=d.index.to_period('M'); first=d.groupby(P).head(1); fo=pd.Series(first['O'].values,index=first.index.to_period('M'))
mrp=pd.Series(mr.values,index=mr.index.to_period('M'))
def run(th, mode, fee=0.0005):
    per=list(fo.index); sh=10000*(1-fee)/fo.iloc[0]; cash=0; sells=[]
    for i,p in enumerate(per[1:],1):
        r=mrp[per[i-1]]
        if sh>0 and r<=th: cash=sh*fo[p]*(1-fee); sh=0; sells.append(str(p))
        elif sh==0:
            back = (r>th) if mode=='one' else (r>0)
            if back: sh=cash*(1-fee)/fo[p]; cash=0
    return round(sh*d['C'].iloc[-1] if sh>0 else cash), len(sells)
for th in [-0.02,-0.03,-0.037,-0.05]:
    print(th, run(th,'one'), run(th,'green'))
