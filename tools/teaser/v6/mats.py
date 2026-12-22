import sys,os,time; sys.path.insert(0,'/home/claude/vid4'); import wt,functools,base64; from ws import S,K; import cams
from playwright.sync_api import sync_playwright
J={k:(n,cam,dict(w=420 if k=='E3' else 180,z=-85 if k=='E3' else 0,x=25 if k=='E3' else 0,text=o.get('text'))) for k,(n,cam,o) in S.items() if k[0] in 'PQEC' and k not in('CLAW','END')}
for k in('LOGO','END'): J[k]=(cams.N[k],(lambda f:lambda u,t:f(t))(getattr(cams,k)),dict(w=240,h=150))
J['WIN']=(1,lambda u,t:K(az=-12,el=13,d=330,y=52,fov=30),dict(w=330,h=240)); J['WIN2']=(1,lambda u,t:K(az=12,el=13,d=330,y=52,fov=30),dict(w=330,h=240))
def newcam(u,t):
    x0=1300+(-2000-1300)*(1-(1-min(1,t/1.9))**2.3)-22*t
    return dict(az=0,el=33,d=1140,x=(960-x0)/6.77,y=62,z=0,fov=8,sx=0,sy=0)
J['NEW']=(72,newcam,dict(w=1500,h=120,x=350))
src=open('/home/claude/vid4/wt.py').read().split("if __name__")[0].replace("/vid4'))","/vid6'))").replace('world.html','mat.html'); exec(src)
if __name__=='__main__':
    with sync_playwright() as p:
        b,g,er=page(p)
        for n in(sys.argv[1:] or J):
            f,cam,o=J[n]; os.makedirs(f'g/{n}',exist_ok=True); g.evaluate('o=>build(o)',o); t0=time.time()
            for i in range(f): open(f'g/{n}/{i:04d}.webp','wb').write(base64.b64decode(g.evaluate('c=>snap(c)',cam(i/max(1,f-1),i/30))))
            print(n,f,round((time.time()-t0)/f,2),er[:2],flush=True)
