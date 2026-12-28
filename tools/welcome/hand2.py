"""Poses the skinned hand (whorl-hand + whorl-three, MIT) so it holds the box, and writes hand2.json: 5 poses, closed to open."""
import json,struct,base64,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
d=open('/home/claude/wh/hand.glb','rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[28+n:]
def acc(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5121:np.uint8,5123:np.uint16,5126:np.float32,5125:np.uint32}[a['componentType']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]
    x=np.frombuffer(b,t,a['count']*c,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,c); return x/np.iinfo(t).max if a.get('normalized') else x
pr=j['meshes'][0]['primitives'][0]; at=pr['attributes']; V=acc(at['POSITION']).astype(float); NO=acc(at['NORMAL']).astype(float); J=acc(at['JOINTS_0']).astype(int); W=acc(at['WEIGHTS_0']).astype(float); W/=W.sum(1,keepdims=True); UV=acc(at['TEXCOORD_0']); F=acc(pr['indices']).reshape(-1,3).astype(int)
IB=acc(j['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float); JN=[j['nodes'][k]['name'] for k in j['skins'][0]['joints']]; ix={x:i for i,x in enumerate(JN)}; NB=len(JN)
par=[-1]*NB; L0=[]
for i,k in enumerate(j['skins'][0]['joints']):
    q=j['nodes'][k]; M=np.eye(4); M[:3,:3]=Ro.from_quat(q['rotation']).as_matrix(); M[:3,3]=q['translation']; L0.append(M)
    for c in q.get('children',[]): par[j['skins'][0]['joints'].index(c)]=i
FI=['index','middle','ring','little']; S=.92; AX=np.array([[1.,0,0],[0,0,-1],[0,1,0]])
B0=np.linalg.inv(IB); LEN={'index':.0245,'middle':.0255,'ring':.0255,'little':.0225,'thumb':.029}   # last joint to the fingertip pad
def loc(p):
    q={}; r=lambda s,a:Ro.from_euler(s,a).as_matrix()
    for i,f in enumerate(FI): a,s,c=p[6+3*i:9+3*i]; q[f+'_proximal']=r('z',s)@r('x',a); q[f+'_middle']=r('x',c); q[f+'_distal']=r('x',c*.62)
    t=p[18:23]; q['thumb_metacarpal']=Ro.from_rotvec(t[:3]).as_matrix(); q['thumb_proximal']=r('x',t[3]); q['thumb_distal']=r('x',t[4]); return q
def fk(p):
    q=loc(p); M=[None]*NB
    for i in range(NB):
        L=L0[i].copy()
        if JN[i] in q: L[:3,:3]=L[:3,:3]@q[JN[i]]
        M[i]=L if par[i]<0 else M[par[i]]@L
    return M
WR=B0[ix['hand']][:3,3]
def world(p,X): return (Ro.from_rotvec(p[3:6]).as_matrix()@AX@(X-WR).T).T*1000*S+p[:3]
def joints(p):
    M=fk(p); o={x:M[i][:3,3] for x,i in ix.items()}
    for f in LEN: o[f+'_tip']=(M[ix[f+'_distal']]@np.array([0,LEN[f]*.72,.0055 if f!='thumb' else .007,1]))[:3]
    k=list(o); return dict(zip(k,world(p,np.array([o[x] for x in k]))))
def skin(p):
    M=np.array([m@i for m,i in zip(fk(p),IB)]); A=np.einsum('vk,vkij->vij',W,M[J]); N=np.einsum('vij,vj->vi',A[:,:3,:3],NO); N=(Ro.from_rotvec(p[3:6]).as_matrix()@AX@N.T).T
    return world(p,np.einsum('vij,vj->vi',A[:,:3,:3],V)+A[:,:3,3]),N/np.linalg.norm(N,axis=1,keepdims=True)
SEG=[(f+'_proximal',f+'_middle') for f in FI]+[(f+'_middle',f+'_distal') for f in FI]+[('thumb_metacarpal','thumb_proximal'),('thumb_proximal','thumb_distal'),('hand','middle_proximal'),('hand','index_proximal')]
def solve(BW=21.6):
    T={'index_tip':(BW+1.2,10,-1),'middle_tip':(BW+1.2,8,-14),'ring_tip':(BW+2.2,13,-26),'thumb_tip':(-BW-1.4,11,-3)}
    T2={'index_distal':BW+9,'middle_distal':BW+9.3,'ring_distal':BW+9.3,'thumb_distal':-BW-11}
    x0=np.array([5,125,-65,.6,0,0]+[.35,0,.45]*3+[.5,0,.8]+[0,0,0,.2,.2],float); lo=np.array([-25,80,-115,-.2,-.7,-.8]+[-.35,-.25,.02]*4+[-1.3]*3+[-.4,-.3]); hi=np.array([70,195,-40,1.3,.7,.8]+[1.4,.25,1.5]*4+[1.3]*3+[.9,1.])
    def cost(p):
        X=joints(p); r=[]
        for k,t in T.items(): r+=list((X[k]-t)*3)
        for k,x in T2.items(): r.append((X[k][0]-x)*1.5)
        for a,c in SEG:
            for u in(.25,.5,.75): h=X[a]*(1-u)+X[c]*u-np.array([0,34,7]); r.append(max(0,35-np.sqrt(h[0]**2+(h[1]/1.2)**2+h[2]**2))*1.2)
        r+=list((p[:3]-np.array([14,120,-74]))*.08); r+=list((p[15:18]-np.array([.4,.05,.8]))*14)
        return np.r_[r,(p[3:6]-np.array([.6,0,0]))*1.5,p[6:18]*1.2,(p[18:]-x0[18:])*3]
    return min((least_squares(cost,np.clip(x0+dx,lo+1e-3,hi-1e-3),bounds=(lo,hi),max_nfev=300) for dx in(0,np.r_[np.zeros(3),.3,np.zeros(19)],np.r_[np.zeros(18),0,.4,.4,0,0])),key=lambda s:s.cost)
F=F[(V[F][:,:,1]>-.082).all(1)]   # the sleeve covers the rest of the arm
if __name__=='__main__':
    from scipy.optimize import minimize
    s=solve(); p=s.x; print('cost',round(s.cost,1),p.round(2)); X=joints(p); print({k:X[k].round(1).tolist() for k in X if 'tip' in k or k=='hand'})
    t0=X['thumb_tip']
    def f_(x): q=p.copy(); q[18:21]=x; q[21]-=.1; q[22]-=.15; return ((joints(q)['thumb_tip']-(t0+np.array([-22,5,4])))**2).sum()+40*((x-p[18:21])**2).sum()
    op=minimize(f_,p[18:21]).x; PV=[];PN=[]
    for o in np.linspace(0,1,5):
        q=p.copy()
        for i in range(4): q[6+3*i]-=.40*o; q[8+3*i]-=.42*o
        q[18:21]=op*o+p[18:21]*(1-o); q[21]-=.1*o; q[22]-=.15*o; v,nn=skin(q); PV.append(v); PN.append(nn)
    R=Ro.from_rotvec(p[3:6]).as_matrix()@AX; e=lambda a,t:base64.b64encode(np.asarray(a,t).tobytes()).decode()
    json.dump(dict(n=len(V),v=e(PV,np.float32),nn=e(PN,np.float32),uv=e(UV,np.float32),f=e(F,np.uint32),wrist=p[:3].tolist(),dir=(R@np.array([0,-1.,0])).tolist(),tex=['data:image/jpeg;base64,'+base64.b64encode(open(f'/home/claude/wh/tex{k}.jpg','rb').read()).decode() for k in range(3)]),open('hand2.json','w'))
