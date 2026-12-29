"""Rebuild a cow's black patches: same outline, one even height (T) over the skin, DEP mm into it."""
from dist import *
import manifold3d as m3, time
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from fix import MF,arr,clean
T,DEP,RIM,G=.30,1.0,.45,.14
def solid(M):
    v,f=arr(M); return dict(v=v,f=f)
def host(P,h):
    M=MF(clean(P[h]))
    if h!=14: return solid(M),None
    z0=M.bounding_box()[2]; cs=M.slice(z0+.05);
    # close the switch hole and make the body longer at the bottom, so the skin runs on past the base
    M=M+cs.extrude(3.06).translate((0,0,z0-3)); M=M+m3.Manifold.cube((25.2,25.2,15.2)).translate((.33-12.6,.56-12.6,z0-3)); return solid(M),z0
def rebuild(P,i,H,z0,lo=-2.4,hi=1.7):
    p=clean(P[i]); a=p['v'].min(0)-1.4; b=p['v'].max(0)+1.4; ax=[np.arange(a[k],b[k],G) for k in range(3)]; X=np.stack(np.meshgrid(*ax,indexing='ij'),-1); sh=X.shape[:3]; X=X.reshape(-1,3)
    d,fi,c,_=igl.signed_distance(X,H['v'],H['f'].astype(np.int64))[:4]; vn_=igl.per_vertex_normals(H['v'],H['f'].astype(np.int64))
    near=np.where((d>-DEP-.5)&(d<T+.5))[0]; s=c[near]; F=H['f'][fi[near]]
    A,B,C=[H['v'][F[:,k]] for k in range(3)]; w=igl.barycentric_coordinates(s,A,B,C); n=sum(w[:,k:k+1]*vn_[F[:,k]] for k in range(3)); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
    m=np.full(len(near),-9.)
    for t in np.arange(lo,hi+.01,.12): m=np.maximum(m,-sd(s+t*n,p))
    # smooth only inside the band
    V=np.zeros(len(X)); W=np.zeros(len(X)); V[near]=np.clip(m,-1.2,1.2); W[near]=1; sg=.22/G; V=gaussian_filter(V.reshape(sh),sg); W=gaussian_filter(W.reshape(sh),sg); m=np.where(W>.02,V/np.maximum(W,.02),-1.2)
    d=d.reshape(sh); e=np.clip(m/RIM,0,1); te=T*np.sqrt(1-(1-e)**2)
    f=np.minimum(np.minimum(te-d,d+DEP),m); f[~((d>-DEP-.5)&(d<T+.5))]=-.5; f[0]=f[-1]=-1; f[:,0]=f[:,-1]=-1; f[:,:,0]=f[:,:,-1]=-1
    v,q,_,_=marching_cubes(f,0); v=v*G+a; M=MF(clean(dict(v=v,f=q[:,::-1])))
    if M.volume()<0: M=MF(clean(dict(v=v,f=q)))
    if z0 is not None: M=M.trim_by_plane((0,0,1),z0)
    ps=sorted(M.decompose(),key=lambda x:-x.volume()); M=ps[0].simplify(.006); print(i,M.status(),'pieces',[round(x.volume(),2) for x in ps[:4]],'tri',M.num_tri(),flush=True); return M
def build(P):
    HS={h:host(P,h) for h in(5,9,14)}; O={}
    for i in(6,10,15,16,17,18): O[i]=rebuild(P,i,*HS[HOST[i]])
    O[35]=O[10].mirror((1,0,0)); return O
if __name__=='__main__':
    import pickle; from fix import FILES as _; FILES['Cow']='b4eda306-Cow_Boxedables.3mf'; P=loadc('Cow'); t=time.time(); O=build(P); print(round(time.time()-t),'s')
    N={i:arr(M) for i,M in O.items()}; pickle.dump(N,open('patch.pkl','wb'))
    for i,(v,f) in N.items():
        H=host(P,HOST[i])[0]; d=igl.signed_distance(v,H['v'],H['f'].astype(np.int64))[0]; print(i,'height max',d.max().round(3),'deepest',d.min().round(2),'open',edges(f),v.min(0).round(2),v.max(0).round(2))
    from heat import heat; Q={i:dict(p,**(dict(v=N[i][0],f=N[i][1]) if i in N else {})) for i,p in P.items()}; from views import sheet; sheet(Q,'v2.png'); heat(Q,'h2.png')
