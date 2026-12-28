from hand import *
import base64
p,T=solve(); out=[]
from scipy.optimize import minimize
t0=joints(p)[ix['thumb-tip']]
def f_(x):
    q=p.copy(); q[18:21]=x; q[21]-=.1; q[22]-=.15; t=joints(q)[ix['thumb-tip']]; return ((t-(t0+np.array([-20,5,4])))**2).sum()+40*((x-p[18:21])**2).sum()
OP=[minimize(f_,p[18:21]).x]; print('thumb',t0.round(1),p[18:21].round(2),OP[0].round(2))
for o in np.linspace(0,1,5):
    q=p.copy()
    for i in range(4): q[6+3*i]-=.42*o; q[8+3*i]-=.45*o
    q[18:21]=OP[0]*o+p[18:21]*(1-o); q[21]-=.1*o; q[22]-=.15*o
    v,f=mesh(q); out.append(v)
for o in(1,):
    q=p.copy(); q[18:21]=OP[0]; q[21]-=.1; q[22]-=.15; print('open tip',joints(q)[ix['thumb-tip']].round(1))
X=joints(p); w=X[ix['wrist']]; m=X[ix['middle-finger-phalanx-proximal']]; d=(w-m)/np.linalg.norm(w-m)
A=np.array(out,np.float32); json.dump({'n':len(out[0]),'v':base64.b64encode(A.tobytes()).decode(),'f':base64.b64encode(f.astype(np.uint32).tobytes()).decode(),'wrist':w.tolist(),'dir':d.tolist()},open('hand.json','w')); print(A.shape,f.shape,w,d,[ (a.min(0).round(),a.max(0).round()) for a in A[[0,4]]])
