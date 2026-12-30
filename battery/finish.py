# python3 finish.py : frames/ -> battery.mp4 (captions + synthesised sound; mixes voice.wav if present)
import numpy as np, wave, os, subprocess as sp
from PIL import Image, ImageDraw, ImageFont
CAP=[(.06,1.05,'THIS JAR IS ABOUT'),(1.05,2.42,'2,000 YEARS OLD.'),(2.46,3.2,'INSIDE:'),(3.2,4.12,'A COPPER TUBE'),(4.12,5.17,'AND AN IRON ROD.'),(5.46,6.6,'ADD VINEGAR…'),(7.03,8.42,'AND IT MAKES ELECTRICITY.'),(8.584,8.94,'SO…'),(8.94,10,'WAS IT A BATTERY?')]
W,H=1080,1920; os.makedirs('titles',exist_ok=True); F='/usr/share/fonts/truetype/'; font=next(p for p in (F+'inter/Inter-ExtraBold.ttf',F+'open-sans/OpenSans-ExtraBold.ttf',F+'liberation/LiberationSans-Bold.ttf',F+'dejavu/DejaVuSans-Bold.ttf') if os.path.exists(p)); print(font)
for i,(a,b,t) in enumerate(CAP):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(font,74); w=t.split(); L=[t]
    if d.textlength(t,font=f)>900: k=min(range(1,len(w)),key=lambda k:abs(len(' '.join(w[:k]))-len(' '.join(w[k:])))); L=[' '.join(w[:k]),' '.join(w[k:])]
    for j,l in enumerate(L): d.text((W/2,(300 if 'ELECTRICITY' in t else 1430)+j*92),l,font=f,fill='white',anchor='mm',stroke_width=8,stroke_fill=(0,0,0,235))
    im.save(f'titles/{i}.png')
R=48000; n=10*R; g=np.random.default_rng(4); m=np.zeros((n,2)); nz=lambda k:g.standard_normal(k); norm=lambda x:x/(np.abs(x).max()+1e-9)
def band(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(X/(1+(f/hi)**6)*(1-1/(1+(f/lo)**6)),len(x))
def add(s,at,v,pan=0):
    i=int(at*R); s=s[:n-i]; m[i:i+len(s),0]+=s*v*np.sqrt((1-pan)/2); m[i:i+len(s),1]+=s*v*np.sqrt((1+pan)/2)
X=lambda d:np.arange(int(d*R))/R; hz=lambda k:440*2**((k-69)/12)
def pad(ks,d,cut): x=X(d); y=sum(2*((hz(k+e)*x+g.random())%1)-1 for k in ks for e in (-.06,.05)); return norm(band(y,40,cut))*np.clip(x/.5,0,1)*np.clip((d-x)/.6,0,1)
def pluck(k,d=1.8): x=X(d); return sum(np.sin(2*np.pi*hz(k)*h*x*(1+.0004*h*h))*np.exp(-x*(2.2+h*1.3))/h**1.1 for h in range(1,9))*np.clip(x/.002,0,1)
def boom(): x=X(1.8); return np.sin(2*np.pi*(40*x+5*(1-np.exp(-x*16))))*np.exp(-x*2.6)
def whoosh(d=.55): x=X(d); return norm(band(nz(len(x)),300,3500)*np.exp(-((x-d*.65)/(d*.17))**2))
def clink(f): x=X(.9); return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for r,k in ((1,7),(2.76,11),(5.4,18)))
for at,ks,d in ((0,(38,45,50),2.9),(2.4,(39,46,51),3.1),(5.1,(38,45,50,54),2.2),(6.95,(36,43,48,51),2.1),(8.5,(38,45,50),1.5)): add(pad(ks,d,520),at,.13)
for i,k in enumerate((62,63,66,63, 62,58,57,58, 62,63,66,69, 70,69,66,63, 62,62)): add(pluck(k),.05+i*.56,.10,.25*(-1)**i)
for at in (0,2.42,5.17,7.0,8.58): add(boom(),at,.5)
for at in (1.95,4.75,6.55,8.15): add(whoosh(),at,.28)
x=X(2.6); add(norm(band(nz(len(x)),180,900))*(.6+.4*np.sin(x*2.2))*np.clip((2.6-x)/.4,0,1),0,.09,-.2)                       # desert wind
add(clink(900),2.6,.05); add(clink(1500),2.85,.09,.2); add(clink(1050),3.4,.10,-.2); add(clink(620),4.25,.10,.2)
x=X(1.3); p=norm(band(nz(len(x)),500,2600))*(.5+.5*np.abs(np.sin(2*np.pi*(7*x+3*x*x))))*np.clip(x/.08,0,1)*np.clip((1.25-x)/.15,0,1); add(p,5.22,.16)   # pouring
for i in range(26): f=g.uniform(380,1100); y=X(.07); add(np.sin(2*np.pi*(f*y+f*3*y*y))*np.hanning(len(y)),5.45+g.random()*1.4,.05,g.uniform(-.4,.4))
def zap(d): y=X(d); s=np.sign(np.sin(2*np.pi*100*y))*band(nz(len(y)),1200,7000)+.3*np.sign(np.sin(2*np.pi*100*y)); return norm(s*(band(nz(len(y)),2,18)>0))*np.clip((d-y)/.1,0,1)*np.clip(y/.03,0,1)
add(zap(.6),6.35,.055); add(zap(1.35),7.25,.05,.2); add(zap(1.2),8.6,.05)
y=X(.5); add(np.sin(2*np.pi*(190*y+260*(1-np.exp(-y*9))))*np.exp(-y*5),7.28,.10); add(clink(2100),7.42,.05)                    # needle
L=int(1.8*R); e=nz(L)*np.exp(-np.arange(L)/R*3.6); N=n+L
for c in (0,1): w=np.fft.irfft(np.fft.rfft(m[:,c],N)*np.fft.rfft(band(np.roll(e,c*331),150,4500),N),N)[:n]; m[:,c]+=w/np.abs(w).max()*np.abs(m[:,c]).max()*.3
m[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None]; m=np.tanh(m/np.percentile(np.abs(m),99.7)*.8)*.85
f=wave.open('mix.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((m*32767).astype('<i2').tobytes()); f.close()
if __name__=='__main__' and os.path.exists('frames/0239.jpg'):
    I=[];G=['[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.5[b]']; l='[b]'
    for i,(a,b,t) in enumerate(CAP): I+=['-i',f'titles/{i}.png']; G.append(f"{l}[{i+1}:v]overlay=enable='between(t,{a},{b-.001})'[o{i}]"); l=f'[o{i}]'
    k=len(CAP)+1; v=os.path.exists('voice.wav'); A=f'[{k+1}:a]aformat=channel_layouts=stereo,asplit[v1][v2];[{k}:a]volume=.6[q];[q][v1]sidechaincompress=threshold=.04:ratio=5:attack=15:release=260[d];[d][v2]amix=2:normalize=0:duration=first,' if v else f'[{k}:a]'
    G.append(A+'loudnorm=I=-14:TP=-1.5[a]')
    sp.run(['ffmpeg','-v','error','-y','-framerate','24','-i','frames/%04d.jpg',*I,'-i','mix.wav',*(['-i','voice.wav'] if v else []),'-filter_complex',';'.join(G),'-map',l,'-map','[a]','-t','10','-r','24','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','battery.mp4'],check=True)
