import json,struct,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
def glb(p):
    d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[28+n:]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5121:np.uint8,5123:np.uint16,5126:np.float32,5125:np.uint32}[a['componentType']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]
        return np.frombuffer(b,t,a['count']*c,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,c)
    return j,acc
j,acc=glb('x/package/dist/profiles/generic-hand/left.glb'); pr=j['meshes'][0]['primitives'][0]; at=pr['attributes']
V=acc(at['POSITION']).astype(float); J=acc(at['JOINTS_0']).astype(int); W=acc(at['WEIGHTS_0']).astype(float); F=acc(pr['indices']).reshape(-1,3).astype(int); W/=W.sum(1,keepdims=True)
sk=j['skins'][0]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float); JN=[j['nodes'][k]['name'] for k in sk['joints']]; B=np.linalg.inv(IB)   # joint -> model, bind pose
P0=B[:,:3,3]; par=[-1]*len(JN)
for k,n in enumerate(JN):
    f=n.rsplit('-',2)[0] if 'phalanx' in n else n
chain={'thumb':['thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip']}
for f in('index','middle','ring','pinky'): chain[f]=[f'{f}-finger-{x}' for x in('metacarpal','phalanx-proximal','phalanx-intermediate','phalanx-distal','tip')]
ix={n:i for i,n in enumerate(JN)}
for c in chain.values():
    p=ix['wrist']
    for n in c: par[ix[n]]=p; p=ix[n]
if __name__=='__main__':
    print(JN); print(np.c_[P0.round(4)]); print(V.min(0),V.max(0)); print(j['nodes'][-1],j['nodes'][-2])

S=0.92; N=len(JN)
D={}   # local rotations about joint axes, applied in model space bind frames
def fk(q):
    """q: dict joint -> rotation matrix (in bind model axes, about the joint). returns 4x4 per joint: bind->posed (model space, metres)"""
    M=[None]*N
    def go(k):
        if M[k] is not None: return M[k]
        L=np.eye(4); R=q.get(JN[k],np.eye(3)); L[:3,:3]=R; L[:3,3]=P0[k]-R@P0[k]
        M[k]=L if par[k]<0 else go(par[k])@L; return M[k]
    for k in range(N): go(k)
    return M
rz=lambda a:Ro.from_euler('z',a).as_matrix(); rx=lambda a:Ro.from_euler('x',a).as_matrix()
FI=['index','middle','ring','pinky']
def pose(p):
    # p: 0-2 wrist pos mm, 3-5 wrist rot; per finger mcp flex, spread, pip ; thumb cmc rotvec(3), mcp, ip
    q={}
    for i,f in enumerate(FI):
        a,s,b=p[6+3*i:9+3*i]; q[f'{f}-finger-phalanx-proximal']=rx(s)@rz(a); q[f'{f}-finger-phalanx-intermediate']=rz(b); q[f'{f}-finger-phalanx-distal']=rz(b*.62)
    t=p[18:23]; q['thumb-metacarpal']=Ro.from_rotvec(t[:3]).as_matrix()
    d=P0[ix['thumb-tip']]-P0[ix['thumb-phalanx-proximal']]; d/=np.linalg.norm(d); ax=np.cross(d,[1,0,0]); ax/=np.linalg.norm(ax)   # bends the thumb toward the palm side
    q['thumb-phalanx-proximal']=Ro.from_rotvec(ax*t[3]).as_matrix(); q['thumb-phalanx-distal']=Ro.from_rotvec(ax*t[4]).as_matrix(); return q
FLIP=np.diag([-1.,1,-1])
def world(p,X,M=None): return (Ro.from_rotvec(p[3:6]).as_matrix()@FLIP@(X-P0[ix['wrist']]).T).T*1000*S+p[:3]
def joints(p): M=fk(pose(p)); return world(p,np.array([M[k][:3,:3]@P0[k]+M[k][:3,3] for k in range(N)]))
def skin(p):
    M=np.array(fk(pose(p))); A=np.einsum('vk,vkij->vij',W,M[J]); return world(p,np.einsum('vij,vj->vi',A[:,:3,:3],V)+A[:,:3,3])
SEG=[(a,b) for c in chain.values() for a,b in zip(c[1:-1],c[2:])]+[('thumb-metacarpal','thumb-phalanx-proximal')]
def solve(BW=21.6,y0=0.):
    T={'index-finger-tip':(BW+8.2,y0+10,-1),'middle-finger-tip':(BW+8.4,y0+8,-13),'ring-finger-tip':(BW+9.5,y0+13,-24),'thumb-tip':(-BW-8.8,y0+11,-3)}
    T2={'index-finger-phalanx-distal':BW+9.5,'middle-finger-phalanx-distal':BW+9.7,'ring-finger-phalanx-distal':BW+9.5,'thumb-phalanx-distal':-BW-10.5}
    x0=np.array([5,125,-65,-.6,0,0]+[.25,0,.35]*3+[.5,0,.8]+[0,0,.3,.2,.2],float)
    lo=np.array([-20,80,-110,-1.2,-.7,-.8]+[-.35,-.22,.02]*4+[-1.3]*3+[-.5,-.4]); hi=np.array([70,190,-40,.1,.7,.8]+[1.4,.22,1.5]*4+[1.3]*3+[.9,1.0])
    def cost(p):
        X=joints(p); r=[]
        for n,t in T.items(): r+=list((X[ix[n]]-t)*3)
        for n,x in T2.items(): r.append((X[ix[n]][0]-x)*1.5)
        for a,b in SEG:   # stay out of the duck and the box
            for u in(.25,.5,.75):
                c=X[ix[a]]*(1-u)+X[ix[b]]*u; h=c-np.array([0,y0+34,7]); d=np.sqrt((h[0]/1.0)**2+(h[1]/1.2)**2+(h[2])**2); r.append(max(0,34-d)*1.2)
        r+=list((p[:3]-np.array([14,y0+118,-72]))*.08)
        k=p[15:18]-np.array([.35,.05,.75]); r+=list(k*14)
        r.append(0*(X[ix['pinky-finger-tip']]-np.array([BW+13,y0+16,-31]))@np.array([.3,.3,.3]))
        return np.r_[r,(p[3:6]-np.array([-.6,0,0]))*1.5,p[6:18]*1.2,(p[18:]-x0[18:])*3]
    s=least_squares(cost,x0,bounds=(lo,hi),max_nfev=300); return s.x,T
def merged():
    k=np.round(V,5); u,i,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); f=inv.ravel()[F]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; return i,f
def loop(v,f):
    """one round of Loop subdivision"""
    n=len(v); E=np.sort(np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]],1); u,inv=np.unique(E,axis=0,return_inverse=True); inv=inv.ravel(); m=len(f); op=np.r_[f[:,2],f[:,0],f[:,1]]
    cnt=np.bincount(inv,minlength=len(u)); so=np.zeros((len(u),3)); np.add.at(so,inv,v[op]); mid=(v[u[:,0]]+v[u[:,1]])/2; e=np.where((cnt==2)[:,None],(v[u[:,0]]+v[u[:,1]])*3/8+so/8,mid)
    deg=np.zeros(n); s=np.zeros((n,3)); np.add.at(deg,u[:,0],1); np.add.at(deg,u[:,1],1); np.add.at(s,u[:,0],v[u[:,1]]); np.add.at(s,u[:,1],v[u[:,0]])
    be=u[cnt==1]; bd=np.zeros(n,bool); bd[be.ravel()]=True; b=np.where(deg==3,3/16,3/(8*np.maximum(deg,1)))[:,None]; w=(1-deg[:,None]*b)*v+b*s
    bs=np.zeros((n,3)); np.add.at(bs,be[:,0],v[be[:,1]]); np.add.at(bs,be[:,1],v[be[:,0]]); w=np.where(bd[:,None],v*.75+bs*.125,w)
    a,bb,c=[n+inv[k*m:(k+1)*m] for k in range(3)]; return np.r_[w,e],np.r_[np.c_[f[:,0],a,c],np.c_[f[:,1],bb,a],np.c_[f[:,2],c,bb],np.c_[a,bb,c]]
I0,F0=merged()
def mesh(p): v,f=skin(p)[I0],F0; v,f=loop(v,f); return loop(v,f)
