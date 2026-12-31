# python3 finish.py [audio] : frames/ -> seasons.mp4 (synthesised sound, light grade)
import numpy as np, wave, os, sys, subprocess as sp
src=open('../battery/finish.py').read(); exec("R=48000;"+src.split("R=48000;")[1].split("for at,ks,d in")[0].replace('n=10*R','n=16*R'))
D=16; t=np.arange(n)/R; C=[92/24,188/24,284/24]; ss=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
s1,s2,s3=[ss(c-.6,c+.6) for c in C]; spr,summ,aut,win=1-s1,s1-s2,s2-s3,s3
def lay(sig,env,v,pan=0): add(norm(sig)*env,0,v,pan)
# train: chuffs locked to the drive wheels, 2 per turn
rate=14/(2*np.pi*.86)*2; ph=(t*rate)%1; acc=np.array([1,.55,.8,.55])[(t*rate).astype(int)%4]; near=np.interp(t,[0,4,7.5,9.7,11.5,13.7,16],[1,.8,.6,.42,.45,.8,1])
ch=np.exp(-ph*7)*np.clip(ph/.03,0,1)*acc; lay(band(nz(n),120,2600)*ch,near,.26,-.1); lay(band(nz(n),35,110)*ch,near,.30)
for i in range(int(D/ (12.1/14))+1):                       # rail joints under each carriage
    for k,d in enumerate((0,.09,.20,.29)): x=X(.12); add(norm(band(nz(len(x)),180,1500))*np.exp(-x*45),i*12.1/14+d,.07,-.35)
lay(band(nz(n),30,140),near,.10)
# tanks: diesel + track clatter
eng=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*.7*t+f))*a for f,a in ((43,1),(64.5,.7),(86,.6),(129,.35),(172,.2))); tk=np.interp(t,[0,3,6,9,12,16],[.35,.6,1,.9,.6,.6]); lay(eng+.8*band(nz(n),60,400)*(1+.6*np.sin(2*np.pi*21*t)),tk,.12,.4)
q=(t*42.4)%1; lay(band(nz(n),1500,5200)*np.exp(-q*5),tk,.028,.45)
# nature per season
lay(band(nz(n),250,1500)*(.7+.3*np.sin(t*.9)),.55*spr+.7*summ+.8*aut+.3*win,.05,.5)                                     # sea
for i in range(22):                                                                                                     # birds
    a=g.uniform(.1,3.4); f=g.uniform(2300,4200)
    for j in range(g.integers(2,5)): x=X(.09); add(np.sin(2*np.pi*(f*x+f*2.2*np.sin(x*35)/35))*np.hanning(len(x)),a+j*.12,.022,g.uniform(-.8,.8))
lay(band(nz(n),4300,6200)*(.5+.5*np.sign(np.sin(2*np.pi*19*t)))*(.6+.4*np.sin(t*4)),summ,.018,-.4)                      # cicadas
for a in (4.9,6.2,6.6): x=X(.45); add(np.sin(2*np.pi*(1150*x-450*x*x+18*np.sin(x*50)))*np.hanning(len(x)),a,.035,.6)    # gulls
lay(band(nz(n),900,9000),aut,.085); lay(band(nz(n),150,700)*(.5+.5*np.sin(t*1.7)),aut,.06,-.3)                         # rain, wind
x=X(3.2); th=norm(band(nz(len(x)),28,170)*(np.exp(-x*1.1)+.5*np.exp(-((x-.9)/.25)**2))); add(th,8.35,.38)               # thunder
w=nz(n); lay(band(w,260,620)*(.5+.5*np.sin(t*1.3+1)),win,.11,.3); lay(band(w,700,1100)*(.5+.5*np.sin(t*2.1)),win,.05,-.5)  # blizzard
def whistle(d,v,a):
    x=X(d); e=np.clip(x/.12,0,1)*np.clip((d-x)/.25,0,1); y=sum(np.sin(2*np.pi*f*(x-.012*np.exp(-x*9)))*(1+.1*np.sin(2*np.pi*6*x)) for f in (587,740,880,1174)); add(norm(y+.9*band(nz(len(x)),900,4000))*e,a,v,-.15)
whistle(1.0,.10,.45); whistle(.35,.12,12.55); whistle(1.5,.13,13.0)
def horn(d,a,v): x=X(d); y=sum(np.sin(2*np.pi*f*h_*x)/h_ for f in (73.4,110) for h_ in range(1,7)); add(norm(y)*np.clip(x/.25,0,1)*np.clip((d-x)/.5,0,1),a,v,.35)
horn(1.7,9.5,.13); horn(1.0,11.0,.07)
# season sweeps
for c in C: add(whoosh(1.2),c-.85,.30); add(boom(),c-.02,.55); [add(clink(f),c+i*.06,.03,(-1)**i*.5) for i,f in enumerate((1175,1480,1760,2349))]
add(boom(),0,.45); add(boom(),15.25,.6)
# music: one chord per season, strings growing, ostinato on the wheels
b=2/rate; ch4=((50,57,62,66),(55,59,62,67),(47,54,59,62),(43,50,58,62))
seg=[0,*C,16]
for i,ks in enumerate(ch4): d=seg[i+1]-seg[i]; add(pad(ks,d+.5,(700,1100,800,1500)[i]),max(0,seg[i]-.15),(.13,.15,.16,.20)[i])
pat=(0,2,3,2,1,2,3,2)
for i in range(int(D/b)):
    a=i*b; j=max(k for k in range(4) if a>=seg[k]-.05); ks=ch4[j]
    if a<15.2: add(pluck(ks[pat[i%8]]+12,1.3),a,.085,.3*(-1)**i); (i%4==0) and add(pluck(ks[0]-12,1.8),a,.12)
    if i%4==0 and a>3.6 and a<15.2: add(boom()[:int(.5*R)]*np.exp(-X(.5)*6),a,.34)
for a,k,d in ((.1,69,1.5),(1.6,74,1.1),(2.7,73,.9),(3.85,71,1.6),(5.4,74,1.2),(6.6,79,1.2),(7.85,78,1.6),(9.4,74,1.2),(10.6,71,1.2),(11.85,74,1.2),(13.0,79,1.1),(14.1,82,1.8)):  # lead line
    x=X(d+.5); y=sum(np.sin(2*np.pi*hz(k)*h_*x+.12*h_*np.sin(2*np.pi*5.3*x)*np.clip(x-.2,0,1))/h_**1.7 for h_ in range(1,7)); add(norm(y)*np.clip(x/.12,0,1)*np.clip((d+.5-x)/.5,0,1),a,.07+.004*a,.1)
L=int(1.8*R); e=nz(L)*np.exp(-np.arange(L)/R*3.2); N=n+L
for c in (0,1): w=np.fft.irfft(np.fft.rfft(m[:,c],N)*np.fft.rfft(band(np.roll(e,c*331),150,4500),N),N)[:n]; m[:,c]+=w/np.abs(w).max()*np.abs(m[:,c]).max()*.25
m[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None]; m=np.tanh(m/np.percentile(np.abs(m),99.7)*.8)*.85
f=wave.open('mix.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((m*32767).astype('<i2').tobytes()); f.close()
if len(sys.argv)>1: sys.exit()
miss=[i for i in range(384) if not os.path.exists(f'frames/{i:04d}.jpg')]; assert not miss,(len(miss),miss[:5])
sp.run(['ffmpeg','-v','error','-y','-framerate','24','-i','frames/%04d.jpg','-i','mix.wav','-filter_complex',"[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.5,eq=contrast=1.10:saturation=1.14:gamma=1.02,vignette=PI/6,format=yuv420p[o];[1:a]loudnorm=I=-14:TP=-1.5[a]",'-map','[o]','-map','[a]','-t','16','-r','24','-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','seasons.mp4'],check=True)
