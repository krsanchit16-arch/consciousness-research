# Can a 1-10 mm..10 cm coherence-vs-distance fit tell BKT power law (eta<=0.25) from exponential?
import numpy as np
from scipy.optimize import curve_fit
rng=np.random.default_rng(0)
d=np.linspace(0.5,8,40)  # cm, ECoG-grid-like
def pw(x,a,eta): return a*x**-eta
def ex(x,a,l): return a*np.exp(-x/l)
def aic(y,f,p): n=len(y); r=np.sum((y-f)**2); return n*np.log(r/n)+2*len(p)
for truth in ['power eta=0.25','exp l=6cm','exp l=3cm']:
  for sd in [0.02,0.05]:
    win=0; N=300
    for _ in range(N):
      y=(pw(d,0.9,0.25) if truth[0]=='p' else ex(d,0.9,6 if 'l=6' in truth else 3))+rng.normal(0,sd,len(d))
      try:
        pp,_=curve_fit(pw,d,y,p0=[.9,.2],maxfev=5000); pe,_=curve_fit(ex,d,y,p0=[.9,5],maxfev=5000)
      except Exception: continue
      win+= aic(y,pw(d,*pp),pp)<aic(y,ex(d,*pe),pe)
    print(truth,'noise',sd,'P(power preferred)=%.2f'%(win/N))
