import pandas as pd, numpy as np
d=pd.read_csv('../spy.csv',parse_dates=['Date']).set_index('Date')
C=d['Adj Close'].values; idx=d.index; FEE=0.0005
r=np.r_[np.nan, C[1:]/C[:-1]-1]
P=idx.to_period('M'); n=len(C)
pos=np.zeros(n,int); 
# position in month from start and from end
for p in pd.unique(P):
    w=np.where(P==p)[0]
    for k,i in enumerate(w): pos[i]=k  # 0-based from start
fromend=np.zeros(n,int)
for p in pd.unique(P):
    w=np.where(P==p)[0]
    for k,i in enumerate(w[::-1]): fromend[i]=k
def run(lastN=1, firstN=3, fee=FEE):
    tom=(fromend<lastN)|(pos<firstN); tom[0]=False
    def eq(mask):
        e=10000.0; out=[]; inn=False
        for i in range(n):
            if i>0 and mask[i]:
                if not inn: e*=(1-fee); inn=True
                e*=(1+r[i])
            else:
                if inn: e*=(1-fee); inn=False
            out.append(e)
        return np.array(out)
    a=eq(tom); b=eq(~tom & (np.arange(n)>0))
    return a,b,tom
a,b,tom=run()
bh=10000*(1-FEE)*C/C[0]
print('A tom',a[-1],'B other',b[-1],'bh',bh[-1],'tom frac',tom[1:].mean())
for L,F in [(1,3),(1,2),(2,3),(1,4),(1,1),(0,3),(1,0)]:
    x,y,t=run(L,F); print(L,F,round(x[-1]),round(y[-1]),round(t[1:].mean(),3))
for fz in [0,0.001]:
    x,y,t=run(1,3,fz); print('fee',fz,round(x[-1]),round(y[-1]))
# zero-fee gross return contributions
g=np.nansum(np.log1p(r[tom])); h=np.nansum(np.log1p(r[~tom][1:]))
print('log A',g,'log B',h)
# yearly who wins
yrs=idx.year
ya={};
for y in range(2005,2025):
    w=np.where(yrs==y)[0]; ya[y]=(a[w[-1]]/a[w[0]-1] if w[0]>0 else a[w[-1]]/10000, b[w[-1]]/b[w[0]-1] if w[0]>0 else b[w[-1]]/10000)
print({y:(round(v[0]-1,3),round(v[1]-1,3)) for y,v in ya.items()})
lead=a>b; print('A ahead frac',lead.mean(), 'last flip', idx[np.where(np.diff(lead.astype(int))!=0)[0][-5:]])
print('2008 A',a[np.where(yrs==2008)[0][-1]], 'B', b[np.where(yrs==2008)[0][-1]])
