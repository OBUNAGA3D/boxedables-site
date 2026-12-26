"""Expressions from the character's OWN eyelids: the corners stay where they are, only the edge slides open or closed over the eye."""
from asleep2 import *
def slide(v,edge,d,up=True,k=0.,m=0.,flat=(38,16),far=95):
    """v relative to the eye center; edge = angle of the lid edge in front (deg above the horizon); d = degrees to slide down (upper) / up (lower); k = extra degrees per mm toward the inner corner"""
    al=np.degrees(np.arctan2(v[:,2],-v[:,1])); q=(al-edge+180)%360-180       # q=0 on the edge
    if not up: q=-q                                                             # q>0 = into the lid's dome
    a,b=flat; w=np.where(q>=0,1-ss(b,far,q),1-ss(a,175,-q))
    D=np.radians(w*(d-k*v[:,0]+m*v[:,0]**2))*(-1 if up else 1); c,s=np.cos(D),np.sin(D)
    y,z=-v[:,1],v[:,2]; o=v.copy(); o[:,1]=-(y*c-z*s); o[:,2]=y*s+z*c; return o
UE,LE=57,0
def own(P,up=0,lo=0,look=0,side=0,k=0,tilt=0,lk=0,ltilt=0,closed=False,ball=5.5,m=0):
    Q=copy.deepcopy(P)
    for i in EY:
        s=1 if i in RI else -1; v=Q[i]['v'].copy(); v[:,0]*=s; v-=E0
        if i in(6,16): v=rot(slide(v,UE,up,True,k,m),0*E0,ry=tilt)
        elif i in(5,15): v=rot(slide(v,LE,lo,False,lk),0*E0,ry=ltilt)
        elif i not in(4,14): v=rot(v,0*E0,rx=look,rz=side*s)
        if closed:
            Q[i]['e']=4
            if i in(4,14): v,f=cap(ball,ball-.01,179.2,.5,0,0,72,64); Q[i]['f']=f if s>0 else f[:,::-1]
            elif i not in(6,16): v=v*.72
        v=v+E0; v[:,0]*=s; Q[i]['v']=v
    return Q
OWN={'Sleepy':dict(up=24,lo=6,look=10),'Angry':dict(up=17,lo=8,look=8,k=6.5,tilt=14),'Surprised':dict(up=-22,lo=-12,look=10),'Side-eye':dict(up=20,lo=6,look=10,side=24),'Asleep':dict(up=48,closed=True)}
def show(path,S):
    P=load(); I=[]; C=[]
    for n,kw in S.items():
        Q=own(P,**kw); I+=[view(Q,-20,12),view(Q,0,8),view(Q,65,10),view(Q,0,45)]; C+=[n,'','','']
    sheet(I,path,cap=C)
if __name__=='__main__': show('o1.png',dict(Original={},**OWN))
from scipy.optimize import minimize
def lid_axis(v):
    """the direction the lid's dome points to: its edge is then the same angle away all around"""
    r=np.linalg.norm(v,axis=1); o=v[r>5.55]/r[r>5.55][:,None]
    def edge(p):
        a=np.array([np.sin(p[0]),-np.sin(p[1])*np.cos(p[0]),np.cos(p[1])*np.cos(p[0])]); e1=np.cross(a,[1,0,0]); e1/=np.linalg.norm(e1); e2=np.cross(a,e1)
        th=np.degrees(np.arccos(np.clip(o@a,-1,1))); ph=(np.degrees(np.arctan2(o@e2,o@e1))//15).astype(int); m=np.array([th[ph==k].max() for k in np.unique(ph)]); return a,m
    b=min((minimize(lambda p:edge(p)[1].std(),x0,method='Nelder-Mead') for x0 in((0,-.3),(0,-.9),(.2,-.6))),key=lambda q:q.fun); a,m=edge(b.x); return a,m.mean(),m.std()
def grow(v,a,th0,d,flat=22,start=25):
    r=np.linalg.norm(v,axis=1)+1e-12; u=v/r[:,None]; th=np.degrees(np.arccos(np.clip(u@a,-1,1))); side=u-(u@a)[:,None]*a; n=np.linalg.norm(side,axis=1); side/=np.maximum(n,1e-9)[:,None]
    w=np.where(th<th0-flat,ss(start,th0-flat,th),np.where(th>th0+15,1-ss(th0+15,180,th),1)); t=np.radians(th+d*w)
    return (np.cos(t)[:,None]*a+np.sin(t)[:,None]*side)*r[:,None]
def sleep(P,d=30,ball=5.5,down=0,skew=0,start=0):
    Q=own(P,closed=True,ball=ball); a,th0,sd=lid_axis(P[6]['v']-E0)
    for i,g in((6,1),(16,-1)): Q[i]['v']=(rot(grow(P[i]['v']*[g,1,1]-E0,a,th0,d,start=start),0*E0,rx=down,ry=skew)+E0)*[g,1,1]
    return Q
def finer(v,f):
    """twice the detail, with the new points on the round surface"""
    e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); u,inv=np.unique(e,axis=0,return_inverse=True); inv=inv.ravel(); n=len(f); A,B=v[u[:,0]],v[u[:,1]]; m=(A+B)/2; ra,rb=np.linalg.norm(A,axis=1),np.linalg.norm(B,axis=1)
    N=vn(v,f); same=(N[u[:,0]]*N[u[:,1]]).sum(1)>.9; out=(np.minimum(ra,rb)>4.9)&same&((N[u[:,0]]*A).sum(1)/ra>.8); L=np.linalg.norm(m,axis=1); m[out]*=((ra+rb)/2/L)[out][:,None]
    a,b,c=len(v)+inv[:n],len(v)+inv[n:2*n],len(v)+inv[2*n:]; return np.concatenate([v,m]),np.concatenate([np.stack([f[:,0],a,c],1),np.stack([a,f[:,1],b],1),np.stack([c,b,f[:,2]],1),np.stack([a,b,c],1)])
def sleep2(P,**k):
    R=copy.deepcopy(P)
    for i,g in((6,1),(16,-1)): c=E0*[g,1,1]; v,f=finer(P[i]['v']-c,P[i]['f']); R[i]['v']=v+c; R[i]['f']=f
    return sleep(R,**k)
def build(P,n): return sleep2(P,d=36) if n=='Asleep' else own(P,**OWN[n])
def even(P,d=14,down=0,skew=0,lo=0,ld=0,look=0,side=0,heavy=0):
    """like sleep(), but with the eye still open: the whole edge moves the same way, so it stays one clean line to the corner; heavy = extra degrees on the lid of part 16 only"""
    Q=own(P,look=look,side=side); a,th0,_=lid_axis(P[6]['v']-E0)
    for i,g in((6,1),(16,-1)): Q[i]['v']=(rot(grow(P[i]['v']*[g,1,1]-E0,a,th0,d+(heavy if i==16 else 0),start=0),0*E0,rx=down,ry=skew)+E0)*[g,1,1]
    for i,g in((5,1),(15,-1)): Q[i]['v']=(rot(slide(P[i]['v']*[g,1,1]-E0,LE,lo,False),0*E0,rx=-ld)+E0)*[g,1,1]
    return Q
EVEN={'Sleepy':dict(d=24,down=11,skew=-5,lo=7,look=18),'Side-eye':dict(d=8,down=6,lo=4,look=12,side=27)}
def fine_lids(P):
    R=copy.deepcopy(P)
    for i,g in((6,1),(16,-1)): c=E0*[g,1,1]; v,f=finer(P[i]['v']-c,P[i]['f']); R[i]['v']=v+c; R[i]['f']=f
    return R
def build(P,n): return sleep2(P,d=36) if n=='Asleep' else even(fine_lids(P),**EVEN[n]) if n in EVEN else own(P,**OWN[n])
EVEN['Sleepy']=dict(d=20,down=10,skew=8,lo=-4,look=2)                 # both lids heavy, drooping on the outside, pupil half hidden, lower lid relaxed
EVEN['Sleepy B']=dict(d=18,down=8,skew=10,lo=-3,look=5,heavy=14)     # one lid heavier than the other
EVEN['Sleepy']=dict(d=15,down=9,lo=2,look=6)      # owner: like the Side-eye lids but not exactly, eyes straight ahead
EVEN.pop('Sleepy B')
