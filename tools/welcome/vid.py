"""Frames in v/ -> two small videos. Left half: the picture (black where empty). Right half: how solid each pixel is. show.js joins them again."""
import glob,os,json,subprocess,sys
from PIL import Image
import numpy as np
B=Image.open('k/board.webp').convert('RGBA'); L=lambda n:Image.open(f'v/{n}.webp').convert('RGBA')
def names(p): return sorted(x[2:-5] for x in glob.glob(f'v/{p}[0-9][0-9][0-9].webp'))
def comp(n):
    if n[0]=='h': c=Image.new('RGBA',(1400,1900)); c.alpha_composite(B,(150,750)); c.alpha_composite(L(n)); return c
    c=(L('b'+n[1:]) if n[0]=='l' else L('b'+n) if os.path.exists(f'v/b{n}.webp') else B).copy(); c.alpha_composite(L(n)); return c
def make(out,ns):
    bb=None
    for n in ns: b=comp(n).getchannel('A').point(lambda v:255*(v>6)).getbbox(); bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    if ns[0][0]=='h': bb=(bb[0],300,bb[2],bb[3])   # above this it is always off the screen
    P=2; x0,y0=max(0,bb[0]-P),max(0,bb[1]-P); w=(bb[2]+P-x0+7)//8*8; h=(bb[3]+P-y0+7)//8*8; W,H=w*2,h
    k=.72 if ns[0][0]=='h' else 1; vw,vh=int(W*k)//16*16,int(H*k)//8*8
    vf=f'scale={vw}:{vh}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p'; tag='-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv'.split()
    cmds=[['-c:v','libx264','-preset','slow','-crf','25','-g','4','-keyint_min','4','-sc_threshold','0','-bf','0','-refs','1','-tune','fastdecode','-profile:v','high','-movflags','+faststart',out+'.mp4'],['-c:v','libvpx-vp9','-b:v','0','-crf','40','-g','4','-row-mt','1','-cpu-used','5','-deadline','good',out+'.webm']]
    ps=[subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf',vf]+tag+c,stdin=subprocess.PIPE) for c in cmds]
    for n in ns:
        a=np.zeros((h,w,4),np.uint8); c=np.asarray(comp(n).crop((x0,y0,min(x0+w,comp(n).width),min(y0+h,comp(n).height)))); a[:c.shape[0],:c.shape[1]]=c
        al=a[:,:,3:]; rgb=(a[:,:,:3].astype(np.uint16)*al//255).astype(np.uint8); f=np.concatenate([rgb,np.repeat(al,3,2)],1).tobytes()
        for p in ps: p.stdin.write(f)
    for p in ps: p.stdin.close(); assert p.wait()==0
    ox,oy=(-150,-750) if ns[0][0]=='h' else (0,0); return [x0+ox,y0+oy,w,h]
if __name__=='__main__':
    R={'hand':make('site/hand',names('h'))}; S=[]; at={}
    for p in 'rldt': n=names(p); at[p]=[len(S),len(n)]; S+=n
    R['show']=make('site/scenes',S); R['at']=dict(at,h=[0,len(names('h'))]); json.dump(R,open('vid.json','w')); print(R)
