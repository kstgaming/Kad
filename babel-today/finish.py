# python3 finish.py [audio] : frames/ -> babel_today.mp4 (captions, bloom, grade, synthesised sound)
import numpy as np, wave, os, sys, subprocess as sp
from PIL import Image, ImageDraw, ImageFont
src=open('../battery/finish.py').read(); exec("R=48000;"+src.split("R=48000;")[1].split("for at,ks,d in")[0])
CAP=[(0,.75,'Rebuild the'),(.75,1.75,'Tower of Babel'),(1.75,2.66,'with modern cranes'),(2.7,3.6,'An ancient tablet'),(3.6,4.85,'says 300 feet'),(4.95,5.6,"But don't stop"),(5.6,6.5,'keep stacking'),(6.6,7.38,'At 7,000 feet'),(7.45,8.15,'the bottom bricks'),(8.17,8.86,'get crushed'),(8.9,10,'by its own weight')]
t=np.arange(n)/R; bn=lambda a,b:band(nz(n),a,b); ev=lambda *p:np.interp(t,[x for x,_ in p],[y for _,y in p])
def lay(s,e,v,pan=0): add(norm(s)*e,0,v,pan)
def thud(k=1.): x=X(1.3); return norm(np.sin(2*np.pi*(42*x+6*(1-np.exp(-x*22))))*np.exp(-x*4.5)+.5*band(nz(len(x)),60,900)*np.exp(-x*9)+.25*band(nz(len(x)),900,4000)*np.exp(-x*16))*k
def rumble(d,lo,hi): x=X(d); return norm(band(nz(len(x)),lo,hi)*(.6+.4*np.abs(band(nz(len(x)),3,14))/.02).clip(0,3))
# site: engines, wind, crane motor, reversing beeps, hammering
lay(sum(np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.6*t))*a for f,a in ((38,1),(57,.8),(76,.6),(114,.3)))+.6*bn(60,380),ev((0,1),(4.8,.7),(5.3,0),(8.85,0),(8.95,.4),(9.5,.1),(10,0)),.10,-.3)
lay(bn(200,1300)*(.7+.3*np.sin(t*2)),ev((0,.35),(5,.4),(6,1),(7.35,.9),(7.45,.1),(8.9,.5),(10,.4)),.10,.2)
for i in range(5): x=X(.16); add(np.sin(2*np.pi*1180*x)*np.clip(x/.01,0,1)*np.clip((.16-x)/.02,0,1),2.8+i*.42,.018,.6)
for i in range(16): add(clink(g.uniform(1500,3000)),g.uniform(0,4.7),.022,g.uniform(-.8,.8))
for i,f in enumerate((4,13.5,23,32.5,42)): add(thud(),f/24,.42); add(whoosh(.4),max(0,f/24-.33),.16)      # tiers land
add(whoosh(.5),1.85,.2); add(thud(),55/24,.55); [add(clink(f),55/24+.03+i*.05,.05,(-1)**i*.4) for i,f in enumerate((1175,1760,2349))]
x=X(.7); add(np.sin(2*np.pi*(260*x+520*x*x))*np.hanning(len(x)),2.78,.07); add(clink(1320),3.35,.10); add(boom(),3.35,.35)  # 300 ft arrow and label
k=0; a=4.95                                             # bricks stacking faster and faster
while a<7.0: add(thud()[:int(.35*R)]*np.exp(-X(.35)*9),a,.20+.05*(a<6)); a+=max(.055,.30-.13*(a-4.95)); k+=1
x=X(2.25); add(np.sin(2*np.pi*(150*x+130*x*x))*np.clip(x/.4,0,1)*np.clip((2.25-x)/.1,0,1)*.6+norm(band(nz(len(x)),500,4200))*(x/2.25)**2*np.clip((2.25-x)/.1,0,1),4.85,.12); add(whoosh(.9),5.75,.30)
add(boom(),6.9,.55); [add(clink(f),6.9+i*.05,.06,(-1)**i*.4) for i,f in enumerate((988,1480,1976))]
def crack(d=.25): x=X(d); return norm(band(nz(len(x)),700,7000)*np.exp(-x*38)+.7*band(nz(len(x)),120,700)*np.exp(-x*22))
for f in (183,186,189,191,193,194.5,195.5): add(crack(),f/24,.10+.012*(f-183),g.uniform(-.5,.5))
x=X(.8); add(rumble(.8,30,160)*(x/.8)**2,7.4,.35); add(norm(np.sin(2*np.pi*(95*x-22*x*x)+4*np.sin(2*np.pi*9*x)))*np.hanning(len(x)),7.4,.10)                  # groan
add(thud(1.),196/24,.85); x=X(1.8); add(norm(band(nz(len(x)),50,2600))*np.exp(-x*2.6),196/24,.42)
for i in range(38): add(crack(.18),8.2+g.exponential(.28),g.uniform(.02,.07),g.uniform(-.8,.8))
x=X(1.25); add(rumble(1.25,25,240)*np.clip(x/.12,0,1),8.8,.55); add(boom(),8.86,.8); [add(thud(),8.95+i*.17,.32,(-1)**i*.4) for i in range(6)]
# music: low pulse, rising chords, stop before the break
for at,ks,d,c in ((0,(38,45,50,53),2.8,700),(2.66,(34,41,50,53),2.4,800),(4.9,(41,48,53,57),1.3,1000),(6.05,(43,50,55,58),1.45,1400),(8.85,(26,33,38),1.15,500)): add(pad(ks,d+.2,c),at,.14)
b=.3125; rt=lambda a:38 if a<2.66 else 34 if a<4.9 else 41 if a<6.05 else 43
for i in range(24):
    a=i*b
    if a<7.35: add(pluck(rt(a),.9),a,.17); add(pluck(rt(a)+(24,31,27,31)[i%4],1.),a+b/2,.07,.35*(-1)**i); i%2==0 and add(boom()[:int(.4*R)]*np.exp(-X(.4)*7),a,.30)
L=int(1.6*R); e=nz(L)*np.exp(-np.arange(L)/R*3.6); N=n+L
for c in (0,1): w=np.fft.irfft(np.fft.rfft(m[:,c],N)*np.fft.rfft(band(np.roll(e,c*331),150,4500),N),N)[:n]; m[:,c]+=w/np.abs(w).max()*np.abs(m[:,c]).max()*.22
m[-int(.12*R):]*=np.linspace(1,0,int(.12*R))[:,None]; m=np.tanh(m/np.percentile(np.abs(m),99.7)*.85)*.85
f=wave.open('mix.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((m*32767).astype('<i2').tobytes()); f.close()
if len(sys.argv)>1: sys.exit()
miss=[i for i in range(240) if not os.path.exists(f'frames/{i:04d}.jpg')]; assert not miss,(len(miss),miss[:5])
os.makedirs('titles',exist_ok=True); F_='/usr/share/fonts/truetype/'; font=next(p for p in (F_+'inter/Inter-ExtraBold.ttf',F_+'open-sans/OpenSans-ExtraBold.ttf',F_+'liberation/LiberationSans-Bold.ttf',F_+'dejavu/DejaVuSans-Bold.ttf') if os.path.exists(p)); I=[]
G=["[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.45,eq=contrast=1.10:saturation=1.28:gamma=.97,vignette=PI/7,format=gbrp,split[a1][a2];[a2]gblur=sigma=22[bl];[a1][bl]blend=all_mode=screen:all_opacity=.13[b]"]; l='[b]'
for i,(a,b_,s) in enumerate(CAP):
    im=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(im); d.text((540,1500),s,font=ImageFont.truetype(font,78),fill='white',anchor='mm',stroke_width=7,stroke_fill=(0,0,0,240)); im.save(f'titles/{i}.png'); I+=['-i',f'titles/{i}.png']; G.append(f"{l}[{i+1}:v]overlay=enable='between(t,{a},{b_-.001})'[o{i}]"); l=f'[o{i}]'
G.append(f'{l}format=yuv420p[v];[{len(CAP)+1}:a]loudnorm=I=-14:TP=-1.5[a]')
sp.run(['ffmpeg','-v','error','-y','-framerate','24','-i','frames/%04d.jpg',*I,'-i','mix.wav','-filter_complex',';'.join(G),'-map','[v]','-map','[a]','-t','10','-r','24','-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','babel_today.mp4'],check=True)
