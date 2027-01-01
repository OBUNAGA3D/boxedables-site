"""Swap some pictures or the scenes video without drawing everything again: takes the positions from the current show.js.
Run in the work folder (k/, v/, site -> welcome/) after sc.py V2 V3 and tile.py. Keeps show.tpl.js and show.js the same apart from the positions."""
import re,json,os,sys
from PIL import Image
J='site/show.js'; js=open(J,encoding='utf-8').read(); m=re.search(r'var R = (\{.*?\}), IM',js); R=json.loads(m.group(1)); O='site/img/'
import vid
S=[]; at={}
for p in 'rldt': n=vid.names(p); at[p]=[len(S),len(n)]; S+=n
assert at=={'r':[0,72],'l':[72,36],'d':[108,56],'t':[164,56]},at
if '--novid' not in sys.argv: R['show']=vid.make('site/scenes',S)
R['at']=dict(at,h=R['at']['h'])
import subprocess,base64
def one(f):
    b=open(f'site/{f}.mp4','rb').read(); k=b.index(b'avcC'); n=int.from_bytes(b[k-4:k],'big')-8; d=b[k+4:k+4+n]
    q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','packet=pos,size,flags:stream=width,height','-of','json',f'site/{f}.mp4'])); P=q['packets']
    assert all((x['flags'][0]=='K')==(i%4==0) for i,x in enumerate(P)),'every 4th picture must be complete'
    return dict(c='avc1.'+d[1:4].hex(),d=base64.b64encode(d).decode(),w=q['streams'][0]['width'],h=q['streams'][0]['height'],s=[[int(x['pos']),int(x['size'])] for x in P])
R['ix']['scenes']=one('scenes')
# display box stills: seen from lower down, with their own board baked in
B=Image.open('k/boardlow.webp').convert('RGBA'); L={k:Image.alpha_composite(B,Image.open(f'k/{k}.webp').convert('RGBA')) for k in('d33','dv0','dv1','dv2')}; bb=None
for i in L.values(): b=i.getchannel('A').point(lambda v:255*(v>6)).getbbox(); bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
for k,i in L.items(): i.crop(bb).save(O+k+'.webp',quality=82,method=5)
R['d']=[bb[0],bb[1],bb[2]-bb[0],bb[3]-bb[1]]; R['tags']=[[790,640],[331,478],[795,888]]
c=R['c']
for k in('cDomino','pDomino','zDomino'): Image.open(f'k/{k}.webp').convert('RGBA').crop((c[0],c[1],c[0]+c[2],c[1]+c[3])).save(O+k+'.webp',quality=80,method=4)
if os.path.exists('r/Domino0.webp'): Image.open('r/Domino0.webp').convert('RGBA').save(O+'Domino0.webp',quality=82,method=5)
open(J,'w',encoding='utf-8').write(js[:m.start(1)]+json.dumps(R)+js[m.end(1):]); print({k:v for k,v in R.items() if k not in('ix','shop')},{k:os.path.getsize(O+k+'.webp') for k in('d33','cDomino')},os.path.getsize('site/scenes.mp4'))
