import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f); C=d['Adj Close']; idx=d.index; n=len(C)
FEE=0.0005
# monthly: first open of each month
mo=d.groupby(d.index.to_period('M'))
first=mo.apply(lambda x:x.index[0]); last=mo.apply(lambda x:x.index[-1])
mret=C.groupby(C.index.to_period('M')).last().pct_change()
mret.iloc[0]=C.groupby(C.index.to_period('M')).last().iloc[0]/O.iloc[0]-1
red=mret<0
# streaks of 3 red months
months=list(mret.index)
ev=[]
for k in range(2,len(months)):
    if red.iloc[k] and red.iloc[k-1] and red.iloc[k-2] and not (k>=3 and red.iloc[k-3]):
        ev.append(months[k])
print('3-red streak starts (3rd month):',[str(m) for m in ev])
# streak counts including longer
streak=0; s3=[]
for k,m in enumerate(months):
    streak=streak+1 if red.iloc[k] else 0
    if streak==3: s3.append(str(m))
print('exactly hits 3:',s3, len(s3))
# next 12 months return after the 3rd red month (from next month's first open)
for m in s3:
    p=pd.Period(m); nxt=p+1
    if nxt in first.index:
        i0=first[nxt]; 
        j=min(idx.get_loc(i0)+252,n-1)
        print(m,'next1m',round(float(mret.get(nxt,np.nan)),3),'next12m',round(float(C.iloc[j]/O[i0]-1),3))
