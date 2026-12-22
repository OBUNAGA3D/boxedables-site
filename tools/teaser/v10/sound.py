import numpy as np, sys
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR=48000; N=int(30.0*SR); rng=np.random.default_rng(4)
mus=np.zeros((N+SR*3,2)); drm=np.zeros_like(mus); fx=np.zeros_like(mus); duck=np.ones(N+SR*3)
def put(bus,t,x,g=1,pan=0):
    i=int(round(t*SR)); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(bus)-i); a=(pan+1)*np.pi/4; bus[i:i+n,0]+=x[:n]*g*np.cos(a)*1.414; bus[i:i+n,1]+=x[:n]*g*np.sin(a)*1.414
tt=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def biq(x,kind,f,q):  # the browser's biquad, same formulas as Web Audio
    w=2*np.pi*f/SR; c,s=np.cos(w),np.sin(w); al=s/(2*(10**(q/20) if kind!='bandpass' else q))
    b={'lowpass':[(1-c)/2,1-c,(1-c)/2],'highpass':[(1+c)/2,-(1+c),(1+c)/2],'bandpass':[al,0,-al]}[kind]; a=[1+al,-2*c,1-al]
    return lfilter(np.array(b)/a[0],np.array(a)/a[0],x)
def expenv(d,at,v): 
    t=tt(d+.02); return np.where(t<at,1e-4*(v/1e-4)**(t/at),v*(1e-4/v)**(np.clip((t-at)/(d-at),0,1)))
def burst(d,kind,f,q,v): e=expenv(d,.0015,v); return biq(rng.uniform(-1,1,len(e)),kind,f,q)*e
def ping(f,d,v): e=expenv(d,.001,v); t=tt(d+.02); fr=f*.92**(t/d); return np.sin(2*np.pi*np.cumsum(fr)/SR)*e
def key(rel=.17,j=None):   # the site's own keySwitch(), note for note
    j=j or .94+rng.random()*.12; x=np.zeros(int(.32*SR))
    def ad(t0,b): i=int(t0*SR); x[i:i+len(b)]+=b
    ad(0,burst(.016,'highpass',2600*j,.7,.42)); ad(0,burst(.012,'bandpass',4300*j,5,.38)); ad(0,ping(5400*j,.028,.035)); ad(.05,burst(.055,'lowpass',650*j,1.1,.5)); ad(.05,burst(.022,'bandpass',1500*j,2,.2)); ad(rel,burst(.013,'highpass',3000*j,.7,.24)); ad(rel,burst(.035,'bandpass',1150*j,1.5,.18)); return x
def tone(f,d,v,k='sine'): 
    e=expenv(d,.012,v); t=tt(d+.02); p=np.sin(2*np.pi*f*t); return (2/np.pi*np.arcsin(p) if k=='tri' else p)*e
def lp(x,f,o=2): return sosfilt(butter(o,f,fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# ---------------- instruments
def kick(): t=tt(.3); return np.tanh(1.7*np.sin(2*np.pi*(47*t+ (150-47)/38*(1-np.exp(-38*t))))*np.exp(-9*t))*.9
def clap():
    x=np.zeros(int(.3*SR)); 
    for d in(0,.011,.022): n=rng.uniform(-1,1,int(.2*SR))*np.exp(-tt(.2)*(75 if d<.02 else 21)); i=int(d*SR); x[i:i+len(n)]+=n
    return bp(x,900,5200)*.8
def hat(o=0): d=.22 if o else .05; return hp(rng.uniform(-1,1,int(d*SR)),7500)*np.exp(-tt(d)*(16 if o else 75))
def bass(m,d): t=tt(d); f=hz(m); x=sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*k*1.6) for k in(1,2,3,4)); e=np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)*np.exp(-t*1.7); return np.tanh(x*1.2)*e
def mar(m,d=.7): t=tt(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-6.5*t)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-22*t)+.1*np.sin(2*np.pi*f*9.2*t)*np.exp(-50*t))*np.minimum(1,t/.0015)
def stab(ms,d=.32,cut=2600):
    t=tt(d); x=np.zeros(len(t))
    for m in ms:
        for c in(-.06,.06): p=(hz(m+c)*t+rng.random())%1; x+=2*p-1
    return lp(x,cut)*np.exp(-t*7)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)/len(ms)
def lead(m,d): t=tt(d); f=hz(m)*(1+.004*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*4)); p=np.cumsum(f)/SR; x=np.sign(np.sin(2*np.pi*p))*.5+np.sin(2*np.pi*p)*.6; return lp(x,3600)*np.minimum(1,t/.005)*np.minimum(1,(d-t)/.03)*np.exp(-2.4*t)
def riser(d,a=400,b=7000): 
    t=tt(d); n=rng.uniform(-1,1,len(t)); o=np.zeros(len(t)); k=16
    for i in range(k): f0=a*(b/a)**((i+.5)/k); w=np.exp(-((t/d*k-i-.5)/1.1)**2); o+=bp(n,f0*.75,f0*1.33)*w
    return o*(t/d)**1.6
def whoosh(d=.3): t=tt(d); return riser(d,350,2600)*0+bp(rng.uniform(-1,1,len(t)),500,2600)*np.sin(np.pi*t/d)**2
def thud(f=62,v=1): t=tt(.28); return (np.sin(2*np.pi*(f*t+2.2*(1-np.exp(-30*t))))*np.exp(-13*t)+lp(rng.uniform(-1,1,len(t)),900)*np.exp(-45*t)*.8)*v
def pop(m): t=tt(.16); f=hz(m)*(1+.9*np.minimum(1,t/.05)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-20*t)*np.minimum(1,t/.003)
# ---------------- song: C Am F G, 120 BPM
ROOT=[36,33,29,31]; CH=[[60,64,67,72],[57,64,69,72],[57,60,65,72],[59,62,67,71]]
bar=lambda t:(3 if 26<=t<27.5 else 0 if t>=27.5 else 2 if 24<=t<26 else int(t//2)%4)
full=[(5.5,9.75),(10.5,14.5),(21.5,23.5),(25,27.5)]; light=[(14.5,19),(19,21.5)]
inn=lambda t,S:any(a-1e-6<=t<b-1e-6 for a,b in S)
def K(t,g=.95): put(drm,t,kick(),g); i=int(t*SR); n=int(.22*SR); duck[i:i+n]=np.minimum(duck[i:i+n],.45+.55*(np.arange(n)/n)**1.2)
for s in range(int(30/.125)):
    t=s*.125; st=s%16; b=bar(t); F=inn(t,full); G=inn(t,light)
    if F or G:
        if st%4==0: K(t,.95 if F else .7)
        if st%8==4: put(drm,t,clap(),.42 if F else .28,.05)
        if st%4==2: put(drm,t,hat(F and st%8==6),.2 if F else .13,.2)
        elif F and st%2==1: put(drm,t,hat(),.07,-.25)
        if st in(0,3,6,8,11,14): put(mus,t,bass(ROOT[b]+(12 if st in(6,14) else 0),.24),.42 if F else .32)
        if F and st in(2,6,10,14): put(mus,t,stab(CH[b]),.3,-.25 if st%8==2 else .25)
        if G and st%2==0: put(mus,t,mar(CH[b][(st//2)%4]+12,.5),.13,.35 if st%4 else -.35)
    if 2<=t<4 and st%4==2: put(mus,t,bass(ROOT[b]+12,.16),.34); put(mus,t,stab(CH[b],.18),.16)     # answers between the clicks
    if 4<=t<5.25:
        if st%2==0: put(drm,t,hat(),.08+.08*(t-4)); put(mus,t,mar(CH[2][(st//2)%4]+12),.2,.2)
    if 23.5<=t<24.75: put(mus,t,mar([60,64,67,72,76,79,84,88,91,96][min(9,int((t-23.5)/.125))]-(0),.4),.22,(-1)**s*.35)
# little tune
for a,ns in((5.5,[(0,76),(.5,79),(.75,76),(1.0,74),(1.5,72),(2.25,74),(2.5,76),(3,79),(3.5,81),(3.75,79)]),(10.5,[(0,81),(.25,79),(.75,76),(1.25,79),(1.5,83),(2,79),(2.5,74),(2.75,76),(3,79),(3.5,84)]),(21.5,[(.5,79),(.75,81),(1,83),(1.5,79)]),(25,[(0,81),(.5,84),(.75,81),(1,79),(1.5,83),(1.75,86),(2,88)])):
    for t,m in ns: put(mus,a+t,lead(m,.3),.13,.08); put(mus,a+t,mar(m),.2,-.1)
for t,ms in((.5,[48,60,64,67,72]),(1,[60,64,67]),(1.5,[59,62,67]),(27.5,[48,60,64,67,72,76]),(28.5,[53,60,65,69]),(29,[48,60,64,67,72,79,84])): put(mus,t,stab(ms,1.0 if t in(.5,27.5,29) else .4,3400),.62 if t in(.5,27.5,29) else .4); put(mus,t,bass(ms[0]-(12 if ms[0]>50 else 12),.5),.5)
for t,m in((9.75,71),(9.875,74),(10,77),(10.125,80)): put(mus,t,mar(m),.3)                # the secret ones: an open, curious chord
for t in(.5,27.5,29): K(t,1.1); put(drm,t,clap(),.45); put(drm,t,hp(rng.uniform(-1,1,int(1.4*SR)),5000)*np.exp(-tt(1.4)*3.6),.2)
for t in(1.5,1.75,1.875,10.25,10.375,24.75,24.875): put(drm,t,clap(),.3)
for a,b,g in((0,.5,.45),(4.4,5.25,.3),(9.9,10.5,.4),(23.7,24.75,.32),(27,27.5,.35)): put(drm,b-(b-a),riser(b-a),g)
# ---------------- what you see is what you hear
TAP=lambda t,g=1,pan=0,rel=.17: put(fx,t-.004,key(rel),g,pan)
for t,p in((.10,0),(.16,-.3),(.22,.3),(.27,-.6),(.37,.6)): put(fx,t,thud(70,.55),.5,p)
put(fx,.5,thud(48,1.1),.9)
for d,p in((0,0),(.03,-.3),(.03,.3),(.07,-.6),(.07,.6)): TAP(.5+d,.7,p)
for t,p in((2.5,-.45),(3,0),(3.5,.45)): TAP(t,2.1,p); put(fx,t+.03,tone(hz(84+[0,2,4][int((t-2.5)*2)]),.16,.12),.8,p)
put(fx,4.26,whoosh(.36),.5); TAP(5.24,2.0)
for k,p in enumerate([.5,1,1.5,2,2.5,2.875,3.25,3.5,3.75]): TAP(5.5+p,.8,.35,.1); put(fx,5.5+p+.08,thud(80,.5),.42,-.35); put(fx,5.5+p,pop([72,74,76,79,81,84,86,88,91][k]),.13,.35)
put(fx,5.5,whoosh(.3),.35,.3)
for k in range(5): put(fx,9.75+k*.09,pop([67,70,74,77,82][k]),.24,-.1+.17*k)
for t in(11.8,12.7,12.95,13.25,13.56,13.88,14.2): TAP(t,.55,.4,.09)
for g in range(2):
    for k,c in enumerate((.375,.75,1.125)): t=14.5+g*1.5+c; TAP(t,1.0,.4,.1); put(fx,t+.02,mar([[72,76,79],[74,79,83]][g][k]+12),.3,-.3); put(fx,t+.01,whoosh(.22),.28,-.3)
for g in range(3): put(fx,14.5+g*1.5,whoosh(.24),.3,.4)
TAP(17.76,.7,.4,.08)
for k,c in enumerate((.375,.5,.625,.75,.875)): TAP(17.5+c,1.15,.2,.07); 
for k in range(4): put(fx,18+k*.125,mar([79,83,86,91][k]),.22,-.3)
for t,f in((19.16,60),(19.91,66),(20.66,52)): put(fx,t-.15,whoosh(.16),.35); put(fx,t,thud(f,1),.85); put(fx,t,burst(.05,'lowpass',900,1,.5),.6)
for k in range(5): put(fx,20.12+k*.075,burst(.03,'bandpass',1900+300*(k%2),2,.4),.7*(1-k*.12),(-1)**k*.3)
TAP(22.2,1.9,.4); put(fx,22.3,tone(784,.12,.12,'tri'),.8,.3); put(fx,22.38,tone(1047,.2,.12,'tri'),.8,.3); put(fx,22.6,whoosh(.3),.5)
t=tt(1.2); sv=np.sign(np.sin(2*np.pi*np.cumsum(np.array([180,240,200,300,220,320,260,360])[(t*13).astype(int)%8])/SR)); put(fx,23.5,lp(sv,1400)*np.minimum(1,t/.05)*np.minimum(1,(1.2-t)/.1),.045,.1)   # the printer's motors
for k,m in enumerate((84,88,91,96)): put(fx,24.75+k*.05,ping(hz(m)*2,.35,.09),1,.2)
for t,p in((25.625,.6),(26.375,.35),(27.125,.5)): put(fx,t,pop(76),.35,p); put(fx,t+.06,pop(83),.28,p)
for k in range(10): TAP(28+[0,1.5,1.6,3.4,3.6,5.2,5.4,7,7.2,8.6][k]*.0625,1.0,-.7+.155*k,.12); put(fx,28+[0,1.5,1.6,3.4,3.6,5.2,5.4,7,7.2,8.6][k]*.0625,mar([72,74,76,79,81,84,86,88,91,96][k]),.17,-.7+.155*k)
for k in range(5): TAP(29+k*.006,.8,-.6+.3*k)
for k,m in enumerate((2093,2637,3136,4186)): put(fx,29.05+k*.07,ping(m,.4,.05),1.2)
# ---------------- mix
ir=rng.normal(size=(int(.9*SR),2))*np.exp(-tt(.9)*7)[:,None]; ir=np.stack([hp(lp(ir[:,c],6000),350) for c in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
wet=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
env=np.abs(fx).max(1); env=lfilter([1],[1,-np.exp(-1/(.09*SR))],env*(1-np.exp(-1/(.09*SR)))*6); dk=1/(1+1.5*np.clip(env,0,.9))
M=wet(mus*duck[:,None],.16)*dk[:,None]*.95+wet(drm,.05)*(.35+.65*dk[:,None]); X=wet(fx,.1)
if 'nomusic' in sys.argv: M*=0
def fin(x,g): x=x[:N]*g; t=np.arange(N)/SR; x=x*np.clip((30-t)/.35,0,1)[:,None]; return x
import wave
def wr(p,x): w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
M*=.8; X*=1.12
wr('mix.wav',fin(M+X,.5)); wr('music.wav',fin(M,.5)); wr('fx.wav',fin(X,.5))
print('click vs music right around it (peak dB)')
pk=lambda x,t,d=.075:round(20*np.log10(np.abs(x[int((t-.01)*SR):int((t+d)*SR)]).max()+1e-9),1)
for t in(.5,2.5,3,3.5,5.24,6,7.5,9.25,14.875,15.625,17.875,22.2,28.1,29): print(t,pk(X,t),pk(M,t),round(pk(hp(X[:,0]+X[:,1],2000)[:,None],t)-pk(hp(M[:,0]+M[:,1],2000)[:,None],t),1))
rms=lambda x,a,b:round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
print('sec  music  fx'); [print(a,b,rms(M,a,b),rms(X,a,b)) for a,b in((0,.5),(.5,2),(2,4),(4,5.5),(5.5,9.75),(9.75,10.5),(10.5,14.5),(14.5,19),(19,21.5),(21.5,23.5),(23.5,25),(25,27.5),(27.5,30))]; print('peak',np.abs(M+X).max())
