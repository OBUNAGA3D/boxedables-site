from eyes import *
def cap(R,rin,th0,round_,axis_t,axis_s,n=96,m=56):
    """solid ball cap: axis tilted axis_t deg to the front, axis_s deg to the outside; rounded lower edge; closed underneath"""
    th=np.radians(np.concatenate([np.linspace(0,th0-round_,m)[1:],th0-round_+round_*np.sin(np.linspace(0,np.pi/2,14))[1:]]))
    u=np.clip((np.degrees(th)-(th0-round_))/round_,0,1); r=rin+(R-rin)*np.sqrt(np.maximum(0,1-u*u))
    ph=np.linspace(0,2*np.pi,n,endpoint=False); v=[[0,0,R]]
    for t,q in zip(th,r): v+=[[q*np.sin(t)*np.cos(p),q*np.sin(t)*np.sin(p),q*np.cos(t)] for p in ph]
    v.append([0,0,-.01]); v=np.array(v,float); f=[]; k=len(th); c=len(v)-1
    f+=[[0,1+i,1+(i+1)%n] for i in range(n)]
    for j in range(k-1):
        a,b=1+j*n,1+(j+1)*n
        for i in range(n): i2=(i+1)%n; f+=[[a+i,b+i,b+i2],[a+i,b+i2,a+i2]]
    a=1+(k-1)*n; f+=[[a+i,c,a+(i+1)%n] for i in range(n)]
    t,s=np.radians([axis_t,axis_s])
    X=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]]); Y=np.array([[np.cos(s),0,np.sin(s)],[0,1,0],[-np.sin(s),0,np.cos(s)]])
    return v@(Y@X).T,np.array(f)
def asleep(P,R=5.85,B=5.35,t=28,s=8,th0=90,sq=1.0):
    Q=copy.deepcopy(P)
    lv,lf=cap(R,B-.35,th0,7,t,s); bv,bf=cap(B,B-.01,179.2,.5,0,0,72,64)
    for i in EY:
        sg=1 if i in RI else -1
        if i in(6,16): v,f=lv,lf
        elif i in(4,14): v,f=bv,bf
        else:                                   # everything else rests hidden inside the closed eye
            v=Q[i]['v'].copy(); v[:,0]*=sg; Q[i]['v'][:]=E0+(v-E0)*.72; Q[i]['v'][:,0]*=sg; Q[i]['e']=4; continue
        v=v*[1,1,sq]+E0; v=v*[sg,1,1]; Q[i]['v']=v; Q[i]['f']=f if sg>0 else f[:,::-1]; Q[i]['e']=4
    return Q
def openedges(f): e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); return (np.unique(e,axis=0,return_counts=True)[1]!=2).sum()
if __name__=='__main__':
    P=load(); I=[]
    for k in (dict(),dict(t=36,s=12),dict(R=5.95,B=5.4,t=20,s=5,sq=.94)):
        Q=asleep(P,**k); print([(i,openedges(Q[i]['f']),round(vol(Q[i]),1)) for i in EY]); I+=[view(Q,-20,12),view(Q,0,8),view(Q,65,10),view(Q,0,45)]
    sheet(I,'as2.png')
FINAL=dict(R=6.0,B=5.4,t=22,s=6,th0=75,sq=.95)
