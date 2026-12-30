# python3 finish40.py : frames/ (936) + vo2_raw.wav -> battery_full.mp4 (39 s)
import numpy as np, subprocess as sp, wave, os, sys
src=open('finish.py').read().split("for at,ks,d in")[0].replace('n=10*R','n=39*R').split("CAP=[")
exec(src[0]); D=39
VO=[(.40,3.18,.06),(3.71,4.46,2.60),(4.86,5.95,3.28),(6.13,7.28,4.30),(7.83,8.75,5.55),(9.32,10.72,7.03),(11.33,11.92,8.60),(12.15,13.08,9.02),(13.72,16.86,10.12),(17.52,20.44,13.52),(20.95,24.44,16.65),(24.87,26.87,20.32),(27.42,29.22,22.55),(29.87,31.36,24.58),(31.50,35.10,26.02),(35.36,37.44,29.70),(37.96,39.16,31.92),(39.77,42.55,33.35),(42.74,44.64,36.18)]
CAP=[(.06,1.1,'THIS JAR COULD BE'),(1.1,2.42,'2,000 YEARS OLD.'),(2.6,3.28,'INSIDE:'),(3.28,4.28,'A COPPER TUBE'),(4.3,5.17,'AND AN IRON ROD.'),(5.55,6.7,'ADD VINEGAR…'),(7.03,8.42,'AND IT MAKES ELECTRICITY.'),(8.6,9.0,'SO…'),(9.02,10,'WAS IT A BATTERY?'),
(10.12,11.75,'IT WAS FOUND NEAR BAGHDAD,'),(11.75,13.45,'IN 1936.'),(13.52,15.1,"THE HEAD OF THE MUSEUM'S LAB"),(15.1,16.54,'HAD A WILD THEORY:'),(16.65,18.3,'ANCIENT PEOPLE USED IT'),(18.3,20.2,'TO PLATE SILVER WITH GOLD.'),
(20.32,22.4,'BUT NO ONE EVER FOUND ANY WIRES.'),(22.55,24.45,'OR ANYTHING FOR IT TO POWER.'),(24.58,25.95,"THEN THERE'S THIS CLUE:"),(26.02,27.75,'SIMILAR JARS, FOUND NEARBY,'),(27.75,29.55,'HELD TRACES OF PAPYRUS.'),(29.7,31.75,'SO MAYBE IT JUST PROTECTED A SCROLL.'),(31.92,33.2,'WE MAY NEVER KNOW.'),
(33.35,34.3,'IN 2003,'),(34.3,36.1,'THE MUSEUM WAS LOOTED…'),(36.18,38.6,'AND THE JAR REPORTEDLY VANISHED.')]
body="W,H="+src[1].split("W,H=")[1]; body=body.replace("(300 if 'ELECTRICITY' in t else 1430)","(300 if 'ELECTRICITY' in t else 330 if a>=33.3 or 13.5<a<16.6 else 1500 if a>10 else 1430)").replace("titles/{i}.png","titles/f{i}.png"); exec(body)
# ---- voice ----
x0=np.frombuffer(sp.run(['ffmpeg','-v','error','-i','vo2_raw.wav','-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2')/32768; vo=np.zeros(n)
for a,b,t in VO: s=x0[int(a*R):int(b*R)].copy(); k=int(.015*R); s[:k]*=np.linspace(0,1,k); s[-2*k:]*=np.linspace(1,0,2*k); i=int(t*R); s=s[:n-i]; vo[i:i+len(s)]+=s
vo*=.9/np.abs(vo).max()
def wr(p,y,c): f=wave.open(p,'wb'); f.setnchannels(c); f.setsampwidth(2); f.setframerate(R); f.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); f.close()
wr('voice40.wav',vo,1)
# ---- music + effects ----
CUT=[0,58/24,124/24,7,206/24,10,323/24,397/24,485/24,587/24,709/24,797/24]
for at,ks,d in ((0,(38,45,50),2.9),(2.4,(39,46,51),3.1),(5.1,(38,45,50,54),2.2),(6.95,(36,43,48,51),2.1),(8.5,(38,45,50),1.9),(10,(43,50,55,58),3.7),(13.4,(38,45,50,54),3.5),(16.5,(41,48,53,57),4),(20.2,(36,43,48,51),4.5),(24.4,(38,45,50,57),5.4),(29.5,(43,50,55,58),4),(33.2,(33,40,45),3.1),(36.1,(38,45,50),2.9)): add(pad(ks,d,520),at,.13)
seq=(62,63,66,63,62,58,57,58,62,63,66,69,70,69,66,63)
for i in range(58):
    t=.05+i*.56
    if t<33: add(pluck(seq[i%16]+(0 if t<20 or t>24.4 else -5)),t,.09,.25*(-1)**i)
for i,k in enumerate((62,58,57,50)): add(pluck(k,2.6),36.2+i*.62,.10)
for at in CUT: add(boom(),at,.5)
for at in CUT[1:]: add(whoosh(),at-.42,.24)
def bed(t0,t1,lo,hi,v,w=2.2): x=X(t1-t0); add(norm(band(nz(len(x)),lo,hi))*(.65+.35*np.sin(x*w))*np.clip(x/.3,0,1)*np.clip((t1-t0-x)/.3,0,1),t0,v,-.15)
bed(0,2.6,180,900,.09); bed(10,13.5,180,900,.08)
add(clink(900),2.6,.05); add(clink(1050),3.3,.10,-.2); add(clink(620),4.3,.10,.2)
x=X(1.3); add(norm(band(nz(len(x)),500,2600))*(.5+.5*np.abs(np.sin(2*np.pi*(7*x+3*x*x))))*np.clip(x/.08,0,1)*np.clip((1.25-x)/.15,0,1),5.22,.16)
for i in range(26): f=g.uniform(380,1100); y=X(.07); add(np.sin(2*np.pi*(f*y+f*3*y*y))*np.hanning(len(y)),5.45+g.random()*1.4,.05,g.uniform(-.4,.4))
def zap(d): y=X(d); s=np.sign(np.sin(2*np.pi*100*y))*band(nz(len(y)),1200,7000)+.3*np.sign(np.sin(2*np.pi*100*y)); return norm(s*(band(nz(len(y)),2,18)>0))*np.clip((d-y)/.1,0,1)*np.clip(y/.03,0,1)
for t,d in ((6.35,.6),(7.25,1.3),(8.6,1.2),(17,2.6),(22.7,.7)): add(zap(d),t,.045)
y=X(.5); add(np.sin(2*np.pi*(190*y+260*(1-np.exp(-y*9))))*np.exp(-y*5),7.28,.10)
def swish(d,lo,hi): x=X(d); return norm(band(nz(len(x)),lo,hi))*np.sin(np.pi*x/d)**2
for i in range(9): add(swish(.27,900,5200),10.1+i*.2856,.10,.3*(-1)**i)                                   # excavation brush
for i in range(11): add(swish(g.uniform(.14,.3),2200,7500),13.6+i*.225,.055,g.uniform(-.2,.2))            # pencil on paper
x=X(2.4); add(sum(np.sin(2*np.pi*hz(k)*x)*np.clip(x/1.9,0,1)**2*np.exp(-np.clip(x-1.9,0,9)*7) for k in (74,78,81,86)),17.2,.022); [add(clink(f),19.45+i*.07,.05) for i,f in enumerate((1760,2217,2637))]   # gilding shimmer
add(clink(330),21.6,.10); add(swish(.6,300,1800),21.5,.12); add(clink(2600),21.75,.05)                    # wires pulled away, bulb dies
add(clink(700),26.1,.06); add(clink(1050),27.0,.07); add(swish(1.0,700,3800),27.3,.07)
for i in range(7): add(swish(.22,1200,6500),29.65+i*.21,.07,.2*(-1)**i)                                    # papyrus unrolling
for t in np.cumsum(g.exponential(.018,75))+31.8: L=int(g.uniform(.002,.010)*R); add(nz(L)*np.hanning(L),t,.10*g.random(),g.uniform(-.6,.6))   # crumbling
bed(33.2,38.9,50,240,.07,.8)
for t in (34.5,34.62,34.74,34.9): add(clink(140),t,.10)                                                   # lights cut out
add(boom(),34.96,.45)
for i in range(70): t=35.92+abs(g.normal(0,.16)) if i<45 else 36.1+g.random()*.9; add(clink(g.uniform(1900,6200))[:int(.35*R)]*np.exp(-X(.35)*9),t,g.uniform(.01,.05),g.uniform(-.7,.7))
x=X(.35); add(norm(band(nz(len(x)),1800,9000))*np.exp(-x*17),35.92,.22)                                    # glass
L=int(1.8*R); e=nz(L)*np.exp(-np.arange(L)/R*3.6); N=n+L
for c in (0,1): w=np.fft.irfft(np.fft.rfft(m[:,c],N)*np.fft.rfft(band(np.roll(e,c*331),150,4500),N),N)[:n]; m[:,c]+=w/np.abs(w).max()*np.abs(m[:,c]).max()*.3
m[-int(.4*R):]*=np.linspace(1,0,int(.4*R))[:,None]; m=np.tanh(m/np.percentile(np.abs(m),99.7)*.8)*.85; wr('mix40.wav',m,2)
MIX="aformat=channel_layouts=stereo,asplit[v1][v2];[{k}:a]volume=.6[q];[q][v1]sidechaincompress=threshold=.04:ratio=5:attack=15:release=260[d];[d][v2]amix=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]"
if len(sys.argv)>1: sp.run(['ffmpeg','-v','error','-y','-i','mix40.wav','-i','voice40.wav','-filter_complex','[1:a]'+MIX.format(k=0),'-map','[a]','preview/a40.wav'],check=True); sys.exit()
miss=[i for i in range(936) if not os.path.exists(f'frames/{i:04d}.jpg')]; assert not miss,(len(miss),miss[:5])
I=[];G=['[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.5[b]']; l='[b]'
for i,(a,b,t) in enumerate(CAP): I+=['-i',f'titles/f{i}.png']; G.append(f"{l}[{i+1}:v]overlay=enable='between(t,{a},{b-.001})'[o{i}]"); l=f'[o{i}]'
k=len(CAP)+1; G.append(f'{l}format=yuv420p[o]'); G.append(f'[{k+1}:a]'+MIX.format(k=k))
sp.run(['ffmpeg','-v','error','-y','-framerate','24','-i','frames/%04d.jpg',*I,'-i','mix40.wav','-i','voice40.wav','-filter_complex',';'.join(G),'-map','[o]','-map','[a]','-t',str(D),'-r','24','-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','battery_full.mp4'],check=True)
