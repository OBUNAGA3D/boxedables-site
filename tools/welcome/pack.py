import glob,os,re,json
from PIL import Image
K='k/'; O='site/img/'
def ix():
    import subprocess,base64
    r={}
    for f in('hand','scenes'):
        b=open(f'site/{f}.mp4','rb').read(); k=b.index(b'avcC'); n=int.from_bytes(b[k-4:k],'big')-8; d=b[k+4:k+4+n]
        q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','packet=pos,size,flags:stream=width,height','-of','json',f'site/{f}.mp4'])); P=q['packets']
        assert all((x['flags'][0]=='K')==(i%4==0) for i,x in enumerate(P)),'every 4th picture must be complete'
        r[f]=dict(c='avc1.'+d[1:4].hex(),d=base64.b64encode(d).decode(),w=q['streams'][0]['width'],h=q['streams'][0]['height'],s=[[int(x['pos']),int(x['size'])] for x in P])
    return r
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
    if re.fullmatch(r't\d|te|zz.*|[bhrl]\d\d|d(?!33)\d\d|t(?!35)\d\d',k): continue
    G.setdefault(grp(k),[]).append(k)
R={}; tot=0
for gk,ks in G.items():
    bb=None
    for k in ks:
        b=Image.open(K+k+'.webp').convert('RGBA').getchannel('A').point(lambda v:255*(v>6)).getbbox()
        if b: bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    x0,y0,x1,y1=bb; ox=oy=0; R[gk]=[x0+ox,y0+oy,x1-x0,y1-y0]
    for k in ks:
        i=Image.open(K+k+'.webp').convert('RGBA').crop(bb)
        i.save(O+k+'.webp',quality=80,method=4); tot+=os.path.getsize(O+k+'.webp')
import vid; VR=json.load(open('vid.json')); R.update(VR); R['ix']=ix(); h=VR['hand']; c=vid.comp('h000'); c.crop((h[0]+150,h[1]+750,h[0]+150+h[2],h[1]+750+h[3])).save(O+'hand.webp',quality=86,method=5)
R['shop']=[]
if os.path.exists('st/c_3.webp'):
    order=['a_Peanut','a_Rocco','a_Pebble','a_Churro','a_Finn','a_Bluebell','a_Nugget','a_Taro','a_Mochi','b_Rocco','b_Taro','b_Bluebell','b_Finn','b_Mochi','c_3','c_1','c_2']
    Image.open('st/stall.webp').convert('RGBA').save(O+'stall.webp',quality=84,method=5)
    for n in order:
        i=Image.open(f'st/{n}.webp').convert('RGBA'); b=i.getchannel('A').point(lambda v:255*(v>6)).getbbox(); f='shop_'[:0]+n; i.crop(b).save(O+f+'.webp',quality=82,method=5); R['shop'].append([f,round(b[0]/14.8,3),round(b[1]/11.5,3),round((b[2]-b[0])/14.8,3)])
R['sw']=[598,752]; R['tags']=[[782,745],[338,476],[776,955]]
q=Image.open('q/up.webp').convert('RGBA'); q.crop(q.getchannel('A').getbbox()).save(O+'pquack.webp',quality=86)
s=open('site/show.tpl.js',encoding='utf-8').read(); a='/*RECTS*/{}/*END*/'; assert a in s
open('site/show.js','w',encoding='utf-8').write(s.replace(a,json.dumps(R))); print(R,{k:len(v) for k,v in G.items()},round(tot/1e6,2),'MB',Image.open(O+'pquack.webp').size)
keep={k for ks in G.values() for k in ks}
for f in os.listdir(O):
    if re.fullmatch(r'[bhrldt]\d\d\.webp|te\.webp|zz.*',f) and f[:-5] not in keep: os.remove(O+f)
