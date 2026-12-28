import glob,os,re,json
from PIL import Image
K='k/'; O='site/img/'
def grp(k):
    if k=='board': return 'board'
    if re.fullmatch(r'[bhrld]\d\d',k): return k[0]
    if k.startswith('dv'): return 'd'
    if re.match(r't[ev\d]',k): return 't'
    if re.match(r'[cpz][A-Z]',k): return 'c'
    return 'q'
G={}
for f in sorted(glob.glob(K+'*.webp')):
    k=os.path.basename(f)[:-5]
    if re.fullmatch(r't\d',k): continue
    G.setdefault(grp(k),[]).append(k)
R={}; tot=0
for gk,ks in G.items():
    bb=None
    for k in ks:
        b=Image.open(K+k+'.webp').convert('RGBA').getchannel('A').point(lambda v:255*(v>6)).getbbox()
        if b: bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    x0,y0,x1,y1=bb; ox,oy=(-150,-750) if gk=='h' else (0,0); R[gk]=[x0+ox,y0+oy,x1-x0,y1-y0]
    for k in ks:
        i=Image.open(K+k+'.webp').convert('RGBA').crop(bb)
        if gk=='h': i=i.resize((round(i.width*.8),round(i.height*.8)),3)
        i.save(O+k+'.webp',quality=80,method=4); tot+=os.path.getsize(O+k+'.webp')
R['sw']=[598,752]; R['tags']=[[782,745],[338,476],[776,955]]
q=Image.open('q/up.webp').convert('RGBA'); q.crop(q.getchannel('A').getbbox()).save(O+'pquack.webp',quality=86)
s=open('site/show.tpl.js',encoding='utf-8').read(); a='/*RECTS*/{}/*END*/'; assert a in s
open('site/show.js','w',encoding='utf-8').write(s.replace(a,json.dumps(R))); print(R,{k:len(v) for k,v in G.items()},round(tot/1e6,2),'MB',Image.open(O+'pquack.webp').size)
