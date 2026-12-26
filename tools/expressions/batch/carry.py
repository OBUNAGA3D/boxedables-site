"""Carry the approved Duck faces to another character: find its eye parts, line them up with the Duck's, use the same new shapes."""
from chars import *
import copy
from parts import load as loadduck
DK=loadduck(); R={'ball':4,'low':5,'up':6,'iris':8,'pupil':7,'shine':2}; L={'ball':14,'low':15,'up':16,'iris':18,'pupil':17,'shine':3}
TRI={k:len(DK[i]['f']) for k,i in R.items()}
NAMES=['Sleepy','Angry','Surprised','Side-eye','Asleep']; FACE={n:loadduck(f'/home/claude/duck/out/Duck {n}.3mf') for n in NAMES}
def rigid(a,b):
    ca,cb=a.mean(0),b.mean(0); U,S,V=np.linalg.svd((a-ca).T@(b-cb)); D=np.diag([1,1,np.sign(np.linalg.det(V.T@U.T))]); M=V.T@D@U.T; return M,cb-M@ca,np.abs(a@M.T+cb-M@ca-b).max()
def eyes_of(P):
    out={}
    for side,K,s in(('R',R,1),('L',L,-1)):
        g={}; 
        for k,i in K.items():
            c=[j for j,p in P.items() if len(p['f'])==TRI[k] and len(p['v'])==len(DK[i]['v']) and np.sign(p['v'][:,0].mean())==s]; g[k]=c
        b=g['ball'][0]; d=DK[K['ball']]['v'].mean(0)-P[b]['v'].mean(0)
        for k in g:   # a leftover copy inside the head (Taro) loses to the one in the right place
            g[k]=min(g[k],key=lambda j:np.linalg.norm(P[j]['v'].mean(0)+d-DK[K[k]]['v'].mean(0)))
        out[side]=g
    return out
TWEAK={('Rocco','Surprised'):dict(up=-8,lo=-12,look=10),('Taro','Surprised'):dict(up=-22,lo=-4,look=10)}   # where the head's shape needs a little more or less lid
def carry(P,n,who=None,kw=None):
    from own import own
    kw=kw or TWEAK.get((who,n)); FC=own(DK,**kw) if kw else FACE[n]
    Q=copy.deepcopy(P); E=eyes_of(P); lidcol=None
    for side,K in(('R',R),('L',L)):
        g=E[side]; M,t,err=rigid(np.concatenate([DK[K[k]]['v'] for k in('ball','low','up')]),np.concatenate([P[g[k]]['v'] for k in('ball','low','up')]))
        for k,i in K.items():
            Q[g[k]]['v']=FC[i]['v']@M.T+t; Q[g[k]]['f']=FC[i]['f']
            if n=='Asleep': Q[g[k]]['e']=P[g['up']]['e']; Q[g[k]]['col']=P[g['up']]['col']
    return Q
if __name__=='__main__':
    for n in FILES:
        P=loadc(n); E=eyes_of(P); s=[]
        for side,K in(('R',R),('L',L)): M,t,err=rigid(np.concatenate([DK[K[k]]['v'] for k in K]),np.concatenate([P[E[side][k]]['v'] for k in K])); s.append((side,'turn',round(float(np.degrees(np.arccos(min(1,(np.trace(M)-1)/2)))),1),'move',t.round(2).tolist(),'off by mm',round(float(err),3)))
        print(n,s)
