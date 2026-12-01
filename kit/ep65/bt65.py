import pandas as pd, numpy as np, json, ephem
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=(d['Adj Close']/d['Close']).values; O=d['Open'].values*f; C=d['Adj Close'].values; RO=d['Open'].values; RC=d['Close'].values; idx=d.index; n=len(C)
FEE=0.0005
nm=[];fm=[]; dt=ephem.Date('2004-12-01')
while dt<ephem.Date('2025-01-10'):
    a=ephem.next_new_moon(dt); b=ephem.next_full_moon(dt)
    if a<b: nm.append(a.datetime()); dt=ephem.Date(a+1)
    else: fm.append(b.datetime()); dt=ephem.Date(b+1)
# moon datetimes are UTC; signal = first trading day whose date >= moon date (UTC date); act at that day's close -> next open
def tday(x): return int(idx.searchsorted(pd.Timestamp(x.date())))
NMI=sorted(set(tday(x) for x in nm if tday(x)<n)); FMI=sorted(set(tday(x) for x in fm if tday(x)<n))
def moon(buy_on,sell_on,fee=FEE,start_in=None):
    bs=set(buy_on); ss=set(sell_on)
    # start: in the market if last event before day 0 was a buy-type
    sh=0.0; cash=10000.0; E=np.zeros(n); ev=[]
    # determine initial state from first event
    first_b=min(buy_on); first_s=min(sell_on)
    if first_s<first_b: sh=cash*(1-fee)/O[0]; cash=0
    for i in range(1,n):
        if sh>0 and (i-1) in ss: cash=sh*O[i]*(1-fee); sh=0; ev.append(('S',i))
        elif sh==0 and (i-1) in bs: sh=cash*(1-fee)/O[i]; cash=0; ev.append(('B',i))
        E[i]=sh*C[i] if sh>0 else cash
    E[0]=10000.0 if sh==0 else sh*C[0]
    IN=np.zeros(n,bool); st= first_s<first_b
    for i in range(n):
        for k,j in ev:
            pass
    return E,ev
A,evA=moon(NMI,FMI); Bt,evB=moon(FMI,NMI); bh=10000*(1-FEE)*C/O[0]
# windows: waxing returns (buy open after new moon -> sell open after full moon)
win=[]
for k,(t_,i) in enumerate(evA):
    if t_=='B':
        nxt=next((j for tt,j in evA[k+1:] if tt=='S'),None)
        if nxt: win.append((str(idx[i].date()),str(idx[nxt].date()),O[nxt]/O[i]-1))
wins=np.array([w[2] for w in win])
print('final A',round(A[-1]),'twin',round(Bt[-1]),'bh',round(bh[-1]),'trades',len(win),'win%',round((wins>0).mean(),3))
print('worst',sorted(win,key=lambda w:w[2])[:4]); print('best',sorted(win,key=lambda w:-w[2])[:3])
r=A/bh
yr={y:(round(float(A[np.where(idx.year==y)[0][-1]]/A[np.where(idx.year==y)[0][0]-1]-1),3) if y>2005 else 0) for y in range(2005,2025)}
print(yr)
print('peak A',round(A.max()),idx[A.argmax()].date(),'min',round(A.min()),idx[A.argmin()].date())
nofee=moon(NMI,FMI,0.0)[0][-1]; print('nofee',round(nofee))
# windows count full moons in range
print('full moons in data',len([x for x in FMI if 0<x<n]),'new',len(NMI))
json.dump(dict(final=float(A[-1]),twin=float(Bt[-1]),bh=float(bh[-1]),trades=len(win),winrate=float((wins>0).mean()),nofee=float(nofee),
  fulls=len(FMI),news=len(NMI),win=win,peak=float(A.max()),peak_d=str(idx[A.argmax()].date()),mdd=float((A/np.maximum.accumulate(A)-1).min())),
  open('results65.json','w'),indent=1,default=lambda o:o.item() if hasattr(o,'item') else str(o))
pd.DataFrame(dict(eq=A,twin=Bt,bh=bh),index=idx).to_csv('sim65.csv')
