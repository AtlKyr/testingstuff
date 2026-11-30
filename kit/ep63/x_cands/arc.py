exec(open('cands.py').read().split("s=pd.Series(C,index=idx)")[0])
s=pd.Series(C,index=idx)
yrs=idx.year
def arc(name,sig,start=60):
    eq,tr,IN=run(sig,start=start); bh=np.where(np.arange(n)>start,10000*(1-FEE)*C/O[start+1],10000.0)
    def yr(x,y):
        w=np.where(yrs==y)[0]; a=x[w[0]-1] if w[0]>start+1 else 10000; return x[w[-1]]/a-1
    lead=(eq>bh)[start+1:]
    print(name,round(eq[-1]),len(tr),'win',round(np.mean([t[2]>0 for t in tr]),2),'tim',round(IN.mean(),2),'mdd',round((eq/np.maximum.accumulate(eq)-1).min(),2),'lead',round(lead.mean(),2),
      'last lead',idx[np.where(eq>bh)[0][-1]].date() if (eq>bh).any() else None,'2008',round(yr(eq,2008),3),'2020',round(yr(eq,2020),3),'2022',round(yr(eq,2022),3))
up=H-np.r_[H[0],H[:-1]]; dn=np.r_[L[0],L[:-1]]-L
tr_=np.maximum(H-L,np.maximum(abs(H-np.r_[C[0],C[:-1]]),abs(L-np.r_[C[0],C[:-1]])))
pdm=np.where((up>dn)&(up>0),up,0); ndm=np.where((dn>up)&(dn>0),dn,0)
a14=pd.Series(tr_).ewm(alpha=1/14,adjust=False).mean()
pdi=(100*pd.Series(pdm).ewm(alpha=1/14,adjust=False).mean()/a14).values; ndi=(100*pd.Series(ndm).ewm(alpha=1/14,adjust=False).mean()/a14).values
arc('DMI',np.where(pdi>ndi,1,-1))
# Aroon 25 up>down
hh=pd.Series(H).rolling(26).apply(lambda x:np.argmax(x),raw=True).values; ll=pd.Series(L).rolling(26).apply(lambda x:np.argmin(x),raw=True).values
au=100*hh/25; ad=100*ll/25; arc('Aroon',np.where(au>ad,1,-1))
# MA envelope: buy when close < SMA20*0.95? mean rev; sell > SMA20
sm=s.rolling(20).mean().values
sig=np.zeros(n); sig[C<sm*0.97]=1; sig[C>sm]=-1; arc('env3%',sig)
# Williams/ Stoch already; Momentum 12-1 monthly done; Chande? TRIX 15
e1=s.ewm(span=15,adjust=False).mean(); e3=e1.ewm(span=15,adjust=False).mean().ewm(span=15,adjust=False).mean(); trix=e3.pct_change().values
sig_t=pd.Series(trix).ewm(span=9,adjust=False).mean().values; arc('TRIX',np.where(trix>sig_t,1,-1))
# Heikin weekly done; Donchian 20/10 = turtle; Hull MA 
# Gap fill: buy gap down >1% at open?? skip
# Elder: price>13EMA & MACD hist rising
e13=s.ewm(span=13,adjust=False).mean().values; m=(s.ewm(span=12,adjust=False).mean()-s.ewm(span=26,adjust=False).mean()); h=(m-m.ewm(span=9,adjust=False).mean()).values
dh=np.r_[0,np.diff(h)]; sig=np.zeros(n); sig[(C>e13)&(dh>0)]=1; sig[(C<e13)&(dh<0)]=-1; arc('Elder impulse',sig)
# Fibonacci-ish: buy when price retraces 61.8% of the last 60-day range? skip
# 52-week low buy (contrarian), sell at 52w high? 
lo52=s.rolling(252).min().values; hi52=s.rolling(252).max().values
sig=np.zeros(n); sig[C<=lo52*1.0]=1; sig[C>=hi52*0.98]=-1; arc('52w low buy',sig,start=252)
# CCI 20 mean reversion done; MFI no vol; Ultimate osc
# SMA 5/20 cross
s5=s.rolling(5).mean().values; s20=s.rolling(20).mean().values; arc('SMA5/20',np.where(s5>s20,1,-1))
# EMA 9/21
arc('EMA9/21',np.where(s.ewm(span=9).mean().values>s.ewm(span=21).mean().values,1,-1))
print('---')
s200=s.rolling(200).mean().values
for k in (0.95,0.92,0.90,0.85):
    sig=np.zeros(n); sig[C<s200*k]=1; sig[C>s200]=-1; arc(f'below200 {k}',sig,start=200)
for k in (0.95,0.90):
    sig=np.zeros(n); sig[C<s200*k]=1; sig[C>s200*1.10]=-1; arc(f'below200 {k} sell+10',sig,start=200)
# overbought: sell when 10% above 200d, buy back at 200d (stay in otherwise)
for k in (1.10,1.12,1.15):
    sig=np.ones(n); st=0; out=[]
    sig=np.zeros(n); sig[C>s200*k]=-1; sig[C<=s200]=1; 
    eq,tr,IN=run(np.where(np.arange(n)<201,1,sig) if False else sig,start=200)
    arc(f'sell stretched {k}',sig,start=200)
