import pandas as pd, numpy as np
d=pd.read_csv('spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f); C=d['Adj Close']
SB={2005:('2005-02-06','AFC'),2006:('2006-02-05','AFC'),2007:('2007-02-04','AFC'),2008:('2008-02-03','NFC'),2009:('2009-02-01','AFC'),2010:('2010-02-07','NFC'),2011:('2011-02-06','NFC'),2012:('2012-02-05','NFC'),2013:('2013-02-03','AFC'),2014:('2014-02-02','NFC'),2015:('2015-02-01','AFC'),2016:('2016-02-07','AFC'),2017:('2017-02-05','AFC'),2018:('2018-02-04','NFC'),2019:('2019-02-03','AFC'),2020:('2020-02-02','AFC'),2021:('2021-02-07','NFC'),2022:('2022-02-13','NFC'),2023:('2023-02-12','AFC'),2024:('2024-02-11','AFC')}
FEE=0.0005
mon={y:d.index[d.index>pd.Timestamp(v[0])][0] for y,v in SB.items()}
start=mon[2005]
# B&H from first SB monday
bh=10000*(1-FEE)/O[start]*C.iloc[-1]
def run(want):
    cash=10000; sh=0; rows=[]
    ys=sorted(SB)
    for k,y in enumerate(ys):
        t=mon[y]; w=SB[y][1]
        if sh==0 and w==want: sh=cash*(1-FEE)/O[t]; cash=0
        elif sh>0 and w!=want: cash=sh*O[t]*(1-FEE); sh=0
        t2=mon[ys[k+1]] if k+1<len(ys) else d.index[-1]
        px2 = O[t2] if k+1<len(ys) else C.iloc[-1]
        rows.append((y,w,round((px2/O[t]-1)*100,1)))
    fin=sh*C.iloc[-1] if sh>0 else cash
    return round(fin), rows
fin,rows=run('NFC'); print('NFC-hold',fin,'BH',round(bh)); print(rows)
print('AFC-hold',run('AFC')[0])
r=pd.DataFrame(rows,columns=['y','w','ret'])
print(r.groupby('w').ret.agg(['count','mean',lambda s:(s>0).sum()]))
