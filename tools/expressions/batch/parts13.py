import sys; sys.path.insert(0,'/home/claude/duck')
import trimesh,numpy as np,manifold3d as m3
from trimesh.graph import connected_components
def load():
    m=trimesh.load('/mnt/user-data/uploads/4016441e-13_Sheep_-_Boxedables_2026.stl'); L=sorted(connected_components(m.face_adjacency,min_len=1,nodes=np.arange(len(m.faces))),key=len,reverse=True); P={}
    for i,f in enumerate(L):
        u,inv=np.unique(m.faces[f].ravel(),return_inverse=True); P[i]=dict(v=np.array(m.vertices[u]),f=inv.reshape(-1,3))
    return P
MF=lambda p:m3.Manifold(m3.Mesh64(vert_properties=np.asarray(p['v'],float),tri_verts=np.asarray(p['f'],np.uint64)))
def arr(M): q=M.to_mesh64(); return np.asarray(q.vert_properties)[:,:3],np.asarray(q.tri_verts).astype(int)
