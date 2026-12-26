from carry import *
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype(glob.glob('/usr/share/fonts/**/*Sans-Bold.ttf',recursive=True)[0],30); g=ImageFont.truetype(glob.glob('/usr/share/fonts/**/*Sans-Bold.ttf',recursive=True)[0],26)
SK={'Peanut':(29,30,31)}; BG=(90,185,245)
def cell(P,n,B,W=330,az=-14,el=10,half=16.5):
    P={i:p for i,p in P.items() if i not in SK.get(n,())}; E=eyes_of(B); c=(B[E['R']['ball']]['v'].mean(0)+B[E['L']['ball']]['v'].mean(0))/2; return Image.fromarray(view(P,az,el,c=(0,c[1],c[2]-3.6),half=half,W=W,bg=BG))
def make(ch,path,**k):
    W=330; o=Image.new('RGB',(150+W*6,50+W*len(ch)),BG); d=ImageDraw.Draw(o)
    for j,t in enumerate(['Original']+NAMES): d.text((150+W*j+W//2,26),t,font=g,fill='white',anchor='mm')
    for r,n in enumerate(ch):
        P=loadc(n); d.text((75,50+W*r+W//2),n,font=f,fill='white',anchor='mm')
        for j,x in enumerate([None]+NAMES): o.paste(cell(carry(P,x,n) if x else P,n,P,**k),(150+W*j,50+W*r))
    o.save(path)
if __name__=='__main__':
    L=list(FILES); make(L[:5],'faces 1.png'); make(L[5:],'faces 2.png')
