"""Clean eyelids: smooth round caps made from scratch around each eye, instead of turning the original lids."""
from asleep2 import *
from scipy.optimize import brentq
def solve(ef,es):
    """cap whose edge sits ef deg above the horizon in front and es deg at the sides"""
    g=lambda t: np.cos(np.radians(90-t-ef))-np.sin(np.radians(es))*np.cos(np.radians(t))
    ts=np.linspace(-85,85,341); v=[g(t) for t in ts]
    for a,b,x,y in zip(ts,ts[1:],v,v[1:]):
        if x*y<=0 and 5<90-a-ef<175: t=brentq(g,a,b); return t,90-t-ef
    raise ValueError((ef,es))
def lid(ef,es,skew=0,R=6.0,low=False,rin=4.4,sq=.95,rnd=9):
    if low: ef,es=-ef,-es
    t,th=solve(ef,es); v,f=cap(R,rin,th,rnd,t,0)
    if low: v=v*[1,1,-1]; f=f[:,::-1]
    v=v*[1,1,sq]; a=np.radians(skew); v=v@np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]).T   # skew + = inner end down
    return v,f
def face(P,up,lo,look=0,side=0,skew=0,lskew=0,Ru=6.0,Rl=5.75):
    Q=copy.deepcopy(P); uv,uf=lid(*up,skew=skew,R=Ru); lv,lf=lid(*lo,skew=lskew,R=Rl,low=True)
    for i in EY:
        s=1 if i in RI else -1
        if i in(6,16,5,15): v,f=(uv,uf) if i in(6,16) else (lv,lf); Q[i]['v']=(v+E0)*[s,1,1]; Q[i]['f']=f if s>0 else f[:,::-1]
        elif i not in(4,14): v=Q[i]['v']; v[:,0]*=s; v[:]=rot(v,E0,rx=look,rz=side*s); v[:,0]*=s
    return Q
CLEAN={'Sleepy':dict(up=(24,8),lo=(-3,0),look=16),'Angry':dict(up=(40,20),lo=(0,0),look=10,skew=-25,lskew=-4),'Surprised':dict(up=(74,42),lo=(-14,-8),look=17),'Side-eye':dict(up=(28,12),lo=(-1,0),look=14,side=24)}
def show(path,S=CLEAN):
    P=load(); I=[]
    for n,k in S.items():
        Q=face(P,**k); assert not sum(openedges(Q[i]['f']) for i in(5,6,15,16)); assert min(vol(Q[i]) for i in(5,6,15,16))>0,[vol(Q[i]) for i in(5,6,15,16)]
        I+=[view(Q,-20,12),view(Q,0,8),view(Q,65,10),view(Q,0,45)]
    sheet(I,path)
if __name__=='__main__': show('c1.png')
