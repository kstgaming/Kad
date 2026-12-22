# Original score and sound design for the film, synthesised from scratch (numpy only): nothing to license.
import numpy as np, json, wave, os, re
R=48000; g=np.random.default_rng(12)
S=[('intro',8),('sumer',20),('ur',20),('hammurabi',18),('assyria',18),('ishtar',22),('ctesiphon',14),('baghdad',24),('fall',12),('finale',16)]
T0={}; a=0
for n_,d in S: T0[n_]=a; a+=d
D=a; n=int(D*R); mus=np.zeros((n,2)); fx=np.zeros((n,2))
norm=lambda x:x/(np.abs(x).max()+1e-9)
def band(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(F/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**6)),len(x))
def add(b,s,at,v,pan=0):
    i=int(at*R)
    if i<0 or i>=n: return
    s=s[:n-i]; b[i:i+len(s),0]+=s*v*np.sqrt((1-pan)/2); b[i:i+len(s),1]+=s*v*np.sqrt((1+pan)/2)
hz=lambda m:440*2**((m-69)/12)
# ---- instruments ----
_pl={}
def oud(m,d=1.6):                                   # Karplus-Strong plucked string, doubled course
    if (m,d) in _pl: return _pl[m,d]
    out=np.zeros(int(d*R))
    for det in (0,.06):
        p=R/hz(m+det); N=int(round(p-.5)); b=band(g.standard_normal(4096),80,3800)[:N]; b=b-b.mean(); L=len(out); y=np.zeros(L+N); y[:N]=b
        k=.996 if m<55 else .993; i=N
        while i<L: # block update: y[i]=k*avg(y[i-N],y[i-N-1])
            j=min(i+N-1,L); y[i:j]=k*.5*(y[i-N:j-N]+np.concatenate(([y[i-N-1] if i-N-1>=0 else 0],y[i-N:j-N-1]))); i=j
        out+=y[:L]
    x=np.arange(len(out))/R; out=norm(out+.5*band(out,120,420))*np.exp(-x*1.3); out[-900:]*=np.linspace(1,0,900); _pl[m,d]=out; return out
def ney(m,d):
    x=np.arange(int(d*R))/R; f=hz(m)*(1+.006*np.sin(2*np.pi*5.1*x)*np.clip(x/.5-.3,0,1)-.02*np.exp(-x*16)); ph=2*np.pi*np.cumsum(f)/R
    e=np.clip(x/.09,0,1)*np.clip((d-x)/.16,0,1); return (np.sin(ph)+.32*np.sin(2*ph)+.12*np.sin(3*ph)+.12*norm(band(g.standard_normal(len(x)),hz(m)*.9,hz(m)*2.6)))*e*.6
def pad(ms,d,cut=900):
    x=np.arange(int(d*R))/R; y=np.zeros((len(x),2))
    for m in ms:
        for c in (0,1):
            for det in (-.07,.05): f=hz(m+det*(1 if c else -1)); y[:,c]+=2*((f*x+g.random())%1)-1
    e=np.clip(x/1.6,0,1)*np.clip((d-x)/1.6,0,1); return np.stack([norm(band(y[:,c],50,cut))*e for c in (0,1)],1)
def choir(ms,d):
    x=np.arange(int(d*R))/R; y=np.zeros(len(x))
    for m in ms:
        for k in range(3): f=hz(m)*(1+.004*np.sin(2*np.pi*(4.6+.3*k)*x+g.random()*6)+g.normal(0,.002)); y+=2*((np.cumsum(f)/R+g.random())%1)-1
    y=band(y,500,900)*1.3+band(y,900,1300)*.7+band(y,90,320)*.6; return norm(y)*np.clip(x/1.2,0,1)*np.clip((d-x)/1.4,0,1)
def dum(v=1): x=np.arange(int(.8*R))/R; return (np.sin(2*np.pi*(68*x+3.4*(1-np.exp(-x*30))))*np.exp(-x*7)+.12*norm(band(g.standard_normal(len(x)),200,1500))*np.exp(-x*60))*v
def tek(v=1): x=np.arange(int(.18*R))/R; return (norm(band(g.standard_normal(len(x)),1500,6500))*np.exp(-x*46)*.7+np.sin(2*np.pi*430*x)*np.exp(-x*55)*.5)*v
def boom(v=1): x=np.arange(int(2.2*R))/R; return (np.sin(2*np.pi*(38*x+5*(1-np.exp(-x*16))))*np.exp(-x*2.4)+.3*norm(band(g.standard_normal(len(x)),60,500))*np.exp(-x*13))*v
def whoosh(d=1.1): x=np.arange(int(d*R))/R; return norm(band(g.standard_normal(len(x)),250,2600)*np.exp(-((x-d*.7)/.2)**2))
def stone(p): x=np.arange(int(.3*R))/R; return norm(band(g.standard_normal(len(x)),220,2200*p))*np.exp(-x*50)*.6+np.sin(2*np.pi*(90*p*x+2.5*np.exp(-x*40)))*np.exp(-x*20)
ST=[stone(p) for p in np.linspace(.7,1.4,14)]
# ---- music: maqam Hijaz on D ----
BPM=88; q=60/BPM
def rhythm(t0,t1,v,kind=0):
    pats=[[(0,'D'),(.5,'T'),(1.5,'T'),(2,'D'),(3,'T')],[(0,'D'),(.5,'D'),(1.5,'T'),(2,'D'),(3,'T'),(3.5,'t')],[(0,'D'),(1,'D'),(2,'D'),(3,'D'),(3.5,'T')]]; b=t0
    while b<t1-.2:
        for o,k in pats[kind]:
            if b+o*q<t1-.1: add(mus,dum() if k=='D' else tek(1 if k=='T' else .5),b+o*q+g.uniform(0,.006),v*(1 if k=='D' else .5),-.1 if k=='D' else .25)
        if kind: 
            for i in range(8):
                if b+i*q/2<t1-.1: add(mus,tek(.22+.12*(i%2)),b+i*q/2,v*.5,-.35)
        b+=4*q
A=[(0,62,1),(1,63,.5),(1.5,66,.5),(2,67,1.5),(3.5,66,.5),(4,63,1),(5,66,.5),(5.5,63,.5),(6,62,2)]
Bm=[(0,69,1),(1,70,.5),(1.5,69,.5),(2,67,1),(3,66,1),(4,67,.5),(4.5,66,.5),(5,63,1),(6,62,2)]
Cc=[(0,74,1.5),(1.5,72,.5),(2,70,1),(3,69,1),(4,70,.5),(4.5,69,.5),(5,67,.5),(5.5,66,.5),(6,69,2)]
def tune(ph,t0,t1,v,ins='oud',tr=0):
    b=t0; k=0
    while b<t1-1:
        for o,m,d in ph[k%len(ph)]:
            at=b+o*q
            if at<t1-.4:
                if ins=='oud': add(mus,oud(m+tr),at+g.uniform(0,.01),v*g.uniform(.85,1),-.2); (d>=1.5) and [add(mus,oud(m+tr,.8),at+q*(.5+i*.25),v*.45*(.8**i),-.2) for i in range(4)]
                else: add(mus,ney(m+tr,d*q*1.05),at,v,.2)
        b+=8*q; k+=1
def pads(t0,seq,v,cut=900):
    for i,(d,ms) in enumerate(seq): p=pad(ms,d+1.4,cut); i0=int(t0*R); m=min(len(p),n-i0); mus[i0:i0+m]+=p[:m]*v; t0+=d
s=T0
add(mus,boom(),0,.55); pads(0,[(8,[38,50,57,62])],.11,1400); rhythm(.05,7,.42,1); tune([Cc],.05,7.4,.3)
pads(s['sumer'],[(10,[38,45,50]),(10,[38,50,54,57])],.10); tune([A,Bm],s['sumer']+1,s['sumer']+20,.40); tune([Bm],s['sumer']+9,s['sumer']+20,.13,'ney',0); rhythm(s['sumer']+11.6,s['sumer']+19.6,.32)
pads(s['ur'],[(10,[43,50,55]),(10,[38,50,57,62])],.10); rhythm(s['ur'],s['ur']+10.6,.36); tune([Bm,A],s['ur'],s['ur']+11,.34); tune([Cc,Bm],s['ur']+10.5,s['ur']+20,.17,'ney'); add(mus,choir([50,57,62],9),s['ur']+11,.10)
pads(s['hammurabi'],[(9,[38,45,50]),(9,[39,46,51,55])],.11,700); add(mus,choir([38,45,50],17),s['hammurabi']+.6,.12); tune([A],s['hammurabi']+4,s['hammurabi']+17,.28)
for i in range(6): add(mus,boom(.6),s['hammurabi']+i*3,.35)
pads(s['assyria'],[(9,[38,45,50,53]),(9,[36,43,48,51])],.12,1200); rhythm(s['assyria'],s['assyria']+17.8,.52,2); tune([[(0,50,1),(1,50,.5),(1.5,51,.5),(2,54,2),(4,51,1),(5,50,1),(6,45,2)]],s['assyria'],s['assyria']+17.6,.42); add(mus,choir([50,53,57],11),s['assyria']+6.5,.11)
pads(s['ishtar'],[(11,[38,50,57,62]),(11,[43,50,55,58,62])],.12,1500); rhythm(s['ishtar']+.02,s['ishtar']+21.6,.42,1); tune([Bm,Cc,A],s['ishtar'],s['ishtar']+22,.38); tune([Cc],s['ishtar']+10.8,s['ishtar']+22,.15,'ney')
pads(s['ctesiphon'],[(7,[41,48,53,57]),(7,[43,50,55,58])],.12,1300); rhythm(s['ctesiphon'],s['ctesiphon']+13.4,.40); tune([Cc,Bm],s['ctesiphon'],s['ctesiphon']+14,.34)
pads(s['baghdad'],[(3,[38,45]),(10,[38,50,57,62,66]),(11,[43,50,55,62])],.12,1500); rhythm(s['baghdad']+2.6,s['baghdad']+13.2,.44,1); tune([Cc,A],s['baghdad']+2.6,s['baghdad']+13.5,.36); tune([Bm,A],s['baghdad']+13.6,s['baghdad']+24,.17,'ney'); tune([A],s['baghdad']+15,s['baghdad']+23.6,.24); add(mus,choir([50,57,62,66],10),s['baghdad']+13.6,.09)
pads(s['fall'],[(12,[26,38,39,45])],.17,500); add(mus,choir([50,51,57],11.4),s['fall'],.12); tune([[(0,74,2),(2,72,1),(3,70,3),(6,69,2)],[(0,67,2),(2,66,2),(4,63,2),(6,62,3)]],s['fall']+.8,s['fall']+12,.20,'ney'); [add(mus,boom(),s['fall']+x,.5) for x in (0,3,6,9)]
pads(s['finale'],[(5,[38,50,57]),(5,[43,50,55,59]),(6.0,[38,50,57,62,66])],.13,1700); tune([A,[(0,69,1),(1,70,.5),(1.5,69,.5),(2,67,1),(3,66,1),(4,66,3)]],s['finale']+.8,s['finale']+11,.36); tune([Cc],s['finale']+4.4,s['finale']+15,.13,'ney'); add(mus,choir([50,57,62,66,69],7.4),s['finale']+8.6,.13); add(mus,boom(),s['finale']+9.5,.5); [add(mus,oud(m,3),s['finale']+9.6+i*.09,.34) for i,m in enumerate((50,57,62,66,69,74))]
# ---- effects ----
for nm,d in S[1:]:
    p=f'scenes/{nm}.json'
    for t in (json.load(open(p))['impacts'] if os.path.exists(p) else []):
        if 0<t<d-.3: add(fx,ST[g.integers(14)],T0[nm]+t,g.uniform(.03,.10)*(.45 if nm=='hammurabi' and t>4 else 1),g.uniform(-.7,.7))
    add(fx,whoosh(),T0[nm]-.75,.20)
def bed(nm,lo,hi,v,mod=0): d=dict(S)[nm]; x=np.arange(int(d*R))/R; e=np.clip(x/.6,0,1)*np.clip((d-x)/.6,0,1)*(1 if not mod else (.6+.4*np.sin(x*mod))); add(fx,norm(band(g.standard_normal(len(x)),lo,hi))*e,T0[nm],v,-.3); add(fx,norm(band(g.standard_normal(len(x)),lo,hi))*e,T0[nm],v,.3)
bed('sumer',200,1400,.025,.9); bed('ur',120,800,.03,.7); bed('ishtar',300,1300,.03,2.1); bed('assyria',40,260,.07,3.0); bed('ctesiphon',300,1300,.03,2.3); bed('fall',40,420,.13,1.3); bed('finale',250,1500,.022,.8)
def crackle(t0,t1,rate,v):
    for t in np.cumsum(g.exponential(1/rate,int((t1-t0)*rate))): 
        if t<t1-t0: L=int(g.uniform(.002,.012)*R); add(fx,g.standard_normal(L)*np.hanning(L),t0+t,v*g.uniform(.2,1),g.uniform(-.8,.8))
crackle(s['fall'],s['fall']+11.6,42,.16); crackle(s['baghdad'],s['baghdad']+5,36,.15); crackle(s['hammurabi'],s['hammurabi']+18,8,.07); crackle(s['ur']+8,s['ur']+20,9,.06)
t=s['assyria']+.1
while t<s['assyria']+17.6: [add(fx,ST[g.integers(5)],t+g.uniform(0,.05),.10,g.uniform(-.6,.6)) for _ in range(5)]; t+=q      # marching feet
for w in np.arange(0,5.6,.16): x=np.arange(int(.05*R))/R; add(fx,norm(band(g.standard_normal(len(x)),700,3200))*np.exp(-x*110),s['sumer']+w+g.uniform(0,.05),.07,.1)  # reed in clay
for w in np.arange(4,11.5,.27): x=np.arange(int(1.2*R))/R; add(fx,sum(np.sin(2*np.pi*f*x) for f in (1174.7,1760,2349))*np.exp(-x*6),s['hammurabi']+w,.012,g.uniform(-.6,.6))  # lines of law lighting up
# ---- hall reverb, mix ----
L=int(2.6*R); e=g.standard_normal((L,2))*np.exp(-np.arange(L)/R*2.6)[:,None]; e[:int(.012*R)]=0
def rev(b,k):
    N=n+L; w=np.stack([np.fft.irfft(np.fft.rfft(b[:,c],N)*np.fft.rfft(band(e[:,c],120,5200),N),N)[:n] for c in (0,1)],1); return b+w/np.abs(w).max()*np.abs(b).max()*k
mix=rev(mus,.34)+rev(fx,.22)*1.1; end=np.ones(n); m=int(1.6*R); end[-m:]=np.linspace(1,0,m)**1.3; i=int((s['fall']+11.2)*R); w=int(.8*R); dip=np.ones(n); dip[i:i+w]=np.linspace(1,.12,w); dip[i+w:i+2*w]=np.linspace(.12,1,w)
mix*=(end*dip)[:,None]; mix=np.tanh(mix/np.percentile(np.abs(mix),99.7)*.8); mix*=.9/np.abs(mix).max()
f=wave.open('score.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((mix*32767).astype('<i2').tobytes()); print('score',D,'s')
