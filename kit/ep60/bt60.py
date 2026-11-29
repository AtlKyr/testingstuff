import pandas as pd, numpy as np, json
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
f=d['Adj Close']/d['Close']; O=(d['Open']*f).values; C=d['Adj Close'].values; RO=d['Open'].values; idx=d.index; n=len(C)
SB={2005:('2005-02-06','AFC'),2006:('2006-02-05','AFC'),2007:('2007-02-04','AFC'),2008:('2008-02-03','NFC'),2009:('2009-02-01','AFC'),2010:('2010-02-07','NFC'),2011:('2011-02-06','NFC'),2012:('2012-02-05','NFC'),2013:('2013-02-03','AFC'),2014:('2014-02-02','NFC'),2015:('2015-02-01','AFC'),2016:('2016-02-07','AFC'),2017:('2017-02-05','AFC'),2018:('2018-02-04','NFC'),2019:('2019-02-03','AFC'),2020:('2020-02-02','AFC'),2021:('2021-02-07','NFC'),2022:('2022-02-13','NFC'),2023:('2023-02-12','AFC'),2024:('2024-02-11','AFC')}
FEE=0.0005
MI={y:int(np.searchsorted(idx, pd.Timestamp(v[0])+pd.Timedelta(days=1))) for y,v in SB.items()}
for y,i in MI.items(): assert idx[i].weekday()==0 or idx[i]>pd.Timestamp(SB[y][0]), (y,idx[i])
S0=MI[2005]
def run(want='NFC', fee=FEE):
    cash=10000.0; sh=0; eq=np.full(n,np.nan); IN=np.zeros(n,bool); ys=sorted(SB); ev=[]
    for i in range(S0,n):
        for y in ys:
            if MI[y]==i:
                w=SB[y][1]
                if sh==0 and w==want: sh=cash*(1-fee)/O[i]; cash=0; ev.append(('B',str(idx[i].date())))
                elif sh>0 and w!=want: cash=sh*O[i]*(1-fee); sh=0; ev.append(('S',str(idx[i].date())))
        eq[i]=sh*C[i] if sh>0 else cash; IN[i]=sh>0
    return eq,IN,ev
eq,IN,ev=run()
bh=np.full(n,np.nan); bh[S0:]=10000*(1-FEE)/O[S0]*C[S0:]
ys=sorted(SB); rows=[]
for k,y in enumerate(ys):
    a=MI[y]; b=MI[ys[k+1]] if k+1<len(ys) else n-1
    r=(O[b] if k+1<len(ys) else C[-1])/O[a]-1
    rows.append(dict(y=y,w=SB[y][1],r=r))
afc=[x for x in rows if x['w']=='AFC']; nfc=[x for x in rows if x['w']=='NFC']
right=sum(1 for x in rows if (x['w']=='NFC')==(x['r']>0))
r08=[x for x in rows if x['y']==2008][0]['r']; raw08=RO[MI[2009]]/RO[MI[2008]]-1
def mdd(x): x=x[~np.isnan(x)]; return float((x/np.maximum.accumulate(x)-1).min())
R=dict(final=float(eq[-1]),bh=float(bh[-1]),start=str(idx[S0].date()),afc_n=len(afc),afc_up=sum(x['r']>0 for x in afc),nfc_n=len(nfc),nfc_up=sum(x['r']>0 for x in nfc),
 right=right,r08=r08,raw08=raw08,tim=float(IN[S0:].mean()),mdd=mdd(eq),mdd_bh=mdd(bh),flip=round(run('AFC')[0][-1]),fees={'0.0':round(run('NFC',0)[0][-1]),'0.002':round(run('NFC',0.002)[0][-1])},
 rows=rows,ev=ev,first3=sum(1 for x in rows[:3])*0, r0507=float(np.prod([1+x['r'] for x in rows[:3]])-1), mi={str(y):int(i) for y,i in MI.items()})
json.dump(R,open('results60.json','w'),default=lambda o:o.item() if hasattr(o,'item') else str(o),indent=1)
pd.DataFrame(dict(eq=eq,bh=bh,IN=IN.astype(int)),index=idx).iloc[S0:].to_csv('sim60.csv')
for k in ['final','bh','start','afc_n','afc_up','nfc_n','nfc_up','right','r08','raw08','tim','mdd','mdd_bh','flip','fees','r0507','ev']: print(k,R[k])
