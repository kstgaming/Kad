# python3 finish_full.py [audio] : frames_full/ (1576) + voice.wav -> babel_full.mp4 (captions from words.json, bloom, grade, music, effects, voice)
import numpy as np, wave, os, sys, json, re, subprocess as sp
src=open('../battery/finish.py').read(); exec("R=48000;"+src.split("R=48000;")[1].split("for at,ks,d in")[0].replace('n=10*R','n=int(NF/24*R)').join(['NF=1576;','']))
D=NF/24; SH=eval(re.search(r'^SH=(\[.*\])$',open('full.py').read(),re.M).group(1)); T=dict(SH)
# ---- captions: display text | spoken form when it differs
P="""What if we rebuilt|the Tower of Babel|today?~TO DAY|The tower that likely|inspired it|stood in Babylon,|in modern-day Iraq.~IN MODERN DAY IRAK|One ancient tablet|says it was|300 feet tall.~THREE HUNDRED FEET TALL|First, you'd need bricks.|Millions of them.|The Babylonians|glued theirs|with bitumen,|the black stuff|in our roads.|With modern cranes,|you'd hit 300 feet fast.~YOU'D HIT THREE HUNDRED FEET FAST|But Babel was meant|to reach heaven,|so keep stacking.|At 2,700 feet,~AT TWO THOUSAND SEVEN HUNDRED FEET|you pass|the Burj Khalifa,~THE BURG CALIFA|the tallest building|on Earth.|Then you punch|through the clouds.|But at the bottom,|every brick is carrying|the whole tower|above it.|And at around~AND AT AROUND|7,000 feet,~SEVEN THOUSAND FEET|they can't take it|anymore.~ANY MORE|They crack,|crumble,|and the whole thing|comes down.|So how do you|go higher?|Make it wide|at the bottom|and narrow|at the top.|In theory,|your workers would|run short of oxygen|before the bricks|gave out.|And the Babylonians|already used that shape|2,600 years ago.~TWO THOUSAND SIX HUNDRED YEARS AGO|So, seriously..."""
W=json.load(open('words.json')); k=0; CAP=[]
for p in P.split('|'):
    d,_,s=p.partition('~'); s=(s or re.sub(r"[^A-Za-z' -]",'',d)).upper().replace('-',' ').split(); got=[w['w'] for w in W[k:k+len(s)]]; assert got==s,(s,got); CAP.append([W[k]['start'],W[k+len(s)-1]['end'],d]); k+=len(s)
assert k==len(W)
for a,b in zip(CAP,CAP[1:]): a[1]=b[0] if b[0]-a[1]<.45 else a[1]+.2
CAP[-1][1]=D
ts=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'
open('caps.ass','w').write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: c,Liberation Sans,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,7,3,5,40,40,0,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"+''.join(f"Dialogue: 0,{ts(a)},{ts(b)},c,,0,0,0,,{{\\pos(540,{1090 if 52.2<a<54 else 1500})\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{t}\n" for a,b,t in CAP))
# ---- effects
t=np.arange(n)/R; rg=lambda lo,hi,d:band(nz(int(d*R)),lo,hi)
def env(d,a,b): x=X(d); return np.clip(x/max(a,.001),0,1)*np.clip((d-x)/max(b,.001),0,1)
def bed(t0,t1,lo,hi,v,pan=0,w=0.): d=t1-t0; y=norm(rg(lo,hi,d))*env(d,.15,.2); add(y*(1-w+w*np.sin(X(d)*2.4)) if w else y,t0,v,pan)
def thud(): x=X(1.3); return norm(np.sin(2*np.pi*(42*x+6*(1-np.exp(-x*22))))*np.exp(-x*4.5)+.5*band(nz(len(x)),60,900)*np.exp(-x*9)+.25*band(nz(len(x)),900,4000)*np.exp(-x*16))
def crack(d=.25): x=X(d); return norm(band(nz(len(x)),700,7000)*np.exp(-x*38)+.7*band(nz(len(x)),120,700)*np.exp(-x*22))
def ping(at,ks=(1175,1760,2349),v=.05): [add(clink(f),at+i*.05,v,(-1)**i*.4) for i,f in enumerate(ks)]
def rise(at,d,f0=260,f1=900,v=.06): x=X(d); add(np.sin(2*np.pi*(f0*x+(f1-f0)*x*x/(2*d)))*np.hanning(len(x)),at,v)
def engine(t0,t1,v,f0=38): d=t1-t0; x=X(d); add(norm(sum(np.sin(2*np.pi*f0*h*x+2*np.sin(2*np.pi*.6*x))*a for h,a in ((1,1),(1.5,.8),(2,.6),(3,.3)))+.6*norm(band(nz(len(x)),60,380))*2)*env(d,.1,.2),t0,v,-.2)
for a,b in (('build','city'),('bricks','tar'),('road','cranes'),('cranes','heaven'),('loop','end')): engine(T[a],T[b],.07)
for nme,_ in SH[1:-1]:                                    # cuts
    if nme not in ('hot','fall','tablet'): add(whoosh(.45),max(0,T[nme]-.30),.16)
for i,f in enumerate((2,8,19,30,41,52)): i and add(thud(),f/24+.08,.42)
add(thud(),62/24,.5); ping(62/24); bed(T['city'],T['map'],200,1300,.05,.2,.4); [add(pluck(k,1.4),T['city']+.1+i*.32,.06,.3*(-1)**i) for i,k in enumerate((62,63,66,69,67,66,63,62))]
add(thud(),T['map']+.5,.35); add(crack(.2),T['map']+17/24,.10); ping(6.15); add(thud(),7.8,.3); ping(7.8,(988,1480,1976))
bed(T['tablet'],T['anc300'],60,300,.05); [add(rg(1800,6000,.12)*np.hanning(int(.12*R))*6,T['tablet']+.2+i*.27,.05,.2) for i in range(6)]
rise(T['anc300']+.1,.75); ping(10.95)
for i in range(150): a=T['bricks']+.15+g.random()*2.75; add(crack(.16),a,g.uniform(.015,.05),g.uniform(-.8,.8))
bed(T['bricks'],T['tar']-.5,40,420,.20); add(boom(),14.42,.4); ping(14.45)
x=X(1.3); add(norm(band(nz(len(x)),90,700))*(.5+.5*np.abs(np.sin(2*np.pi*(4*x+1.5*x*x))))*env(1.3,.1,.2),T['tar']+.05,.14)       # thick pour, then the squelch
for i in range(18): f=g.uniform(120,380); y=X(.10); add(np.sin(2*np.pi*(f*y+f*2*y*y))*np.hanning(len(y)),T['tar']+.1+g.random()*1.2,.05,g.uniform(-.4,.4))
add(thud(),17.55,.5); x=X(.5); add(norm(band(nz(len(x)),200,1600)*np.abs(np.sin(2*np.pi*(22*x-14*x*x))))*env(.5,.03,.25),17.56,.13)
bed(T['road'],T['cranes'],40,260,.12); [add(np.sin(2*np.pi*1180*X(.15))*env(.15,.01,.02),T['road']+.3+i*.42,.015,.6) for i in range(4)]
add(thud(),22.5,.65); ping(22.5); rise(22.75,.55); ping(23.1,(988,1480,1976))
x=X(1.9); add(sum(np.sin(2*np.pi*hz(k_)*x+g.random()*6)*(1+.3*np.sin(x*5+k_)) for k_ in (62,66,69,74,78))*env(1.9,.7,.5),25.5,.030)   # heaven choir
add(boom(),27.12,.55); add(whoosh(.7),26.85,.28); a=27.4
while a<34.2: add(thud()[:int(.3*R)]*np.exp(-X(.3)*10)[:int(.3*R)],a,.17 if a<28.5 else .09); a+=max(.085,.22-.09*(a-27.4))
rise(28.7,1.2,200,1000); ping(29.6); ping(31.4,(784,1175,1568)); bed(28.5,34.35,250,1800,.06,.2,.3)
x=X(2.1); add(norm(band(nz(len(x)),300,4200))*np.exp(-((x-1.1)/.45)**2),34.35,.26); add(boom(),35.45,.3)
add(whoosh(.9),36.4,.34); add(thud(),37.15,.5)
for i in range(7): add(thud()[:int(.5*R)]*np.exp(-X(.5)*5),37.8+i*.45,.16+.03*i)
x=X(3.4); add(norm(np.sin(2*np.pi*(60*x-4*x*x)+3*np.sin(2*np.pi*7*x))+.5*norm(band(nz(len(x)),30,160)))*(x/3.4)**1.2*env(3.4,.1,.1),37.7,.20)
bed(T['top7k'],T['hot'],300,1600,.10,0,.4); add(boom(),42.,.55); ping(42.,(988,1480,1976),.06)
HIT=45.3; x=X(2.); add(norm(band(nz(len(x)),30,160)+.3*band(nz(len(x)),160,500))*(x/2)**2,43.3,.40); add(norm(np.sin(2*np.pi*(95*x-14*x*x)+4*np.sin(2*np.pi*9*x)))*np.hanning(len(x)),43.3,.10)
for d_ in (1.25,1.0,.7,.45,.25,.12): add(crack(),HIT-d_,.10+.12*(1.3-d_)*.8,g.uniform(-.5,.5))
add(thud(),HIT,.9); x=X(1.8); add(norm(band(nz(len(x)),50,2600))*np.exp(-x*2.4),HIT,.42); [add(crack(.18),HIT+.1+g.exponential(.5),g.uniform(.02,.07),g.uniform(-.8,.8)) for _ in range(60)]
x=X(3.); add(norm(band(nz(len(x)),25,240))*np.clip(x/.12,0,1)*np.exp(-np.clip(x-1.2,0,9)*1.4),46.65,.60); add(boom(),46.72,.8); [add(thud(),46.85+i*.19,.34,(-1)**i*.4) for i in range(9)]
bed(T['ruin'],T['taper'],200,1100,.06,0,.5); y=X(.35); add(np.sin(2*np.pi*(330*y+500*y*y))*np.hanning(len(y)),49.15,.07)
for i in range(30): add(thud()[:int(.3*R)]*np.exp(-X(.3)*10),50.5+i*.073,.13)
rise(51.,.5,200,700); ping(51.15,(784,1175,1568)); rise(52.5,.5,500,1300); ping(52.7)
bed(T['oxygen'],T['anc2'],400,2400,.07,.3,.5)                # thin wind, mask breathing, falling gauge
for i in range(5):
    for d_,lo,hi,v in ((0,500,2600,.10),(.42,250,1400,.08)): add(norm(rg(lo,hi,.36))*np.hanning(int(.36*R)),54.15+i*.84+d_,v)
[add(np.sin(2*np.pi*880*X(.09))*env(.09,.005,.02),56.1+i*.24,.03,.4) for i in range(8)]; add(thud(),58.1,.4)
x=X(1.4); add(sum(np.sin(2*np.pi*hz(k_)*x)*np.exp(-((x-i*.22)/.5)**2) for i,k_ in enumerate((74,78,81,86)))*env(1.4,.1,.2),59.6,.035); ping(61.0)
[add(clink(g.uniform(900,1700))[:int(.15*R)],61.4+i*.31+g.random()*.08,.03,g.uniform(-.6,.6)) for i in range(8)]; add(boom(),61.55,.4); rise(64.2,1.4,120,520,.05)
# ---- music: pulse with a chord per section; stops for the break, returns for the answer
for at,d,ks,c in ((0,3.3,(38,45,50,53),700),(3.24,5.3,(38,45,50,54),600),(8.45,3.9,(34,41,50,53),600),(12.25,3.5,(41,48,53,57),800),(15.6,5.3,(36,43,51,55),700),(20.75,3.9,(38,45,53,57),900),(24.55,2.7,(34,46,50,53),900),(27.1,7.3,(41,48,57,60),1200),(34.35,2.2,(43,50,58,62),1500),(36.45,4.7,(38,44,50,53),500),(41.05,2.3,(34,41,49,53),900),(48.9,1.6,(33,40,45),400),(50.4,3.7,(41,48,57,60),1200),(54.,4.4,(34,41,50,57),700),(58.3,3.1,(38,45,50,54),800),(61.3,3.,(43,50,55,58),900),(64.1,1.6,(33,45,49,52),900)): add(pad(ks,d,c),at,.13)
rt=lambda a:[r for s,r in ((0,38),(8.45,34),(12.25,41),(15.6,36),(20.75,38),(24.55,34),(27.1,41),(34.35,43),(36.45,38),(41.05,34),(50.4,41),(54.,34),(58.3,38),(61.3,43),(64.1,33)) if s<=a+.01][-1]
b=.3125; i=0
while i*b<D-.2:
    a=i*b
    if not 43.2<a<50.35:
        add(pluck(rt(a),.9),a,.14); add(pluck(rt(a)+(24,31,27,31)[i%4],1.),a+b/2,.055,.35*(-1)**i); i%2==0 and add(boom()[:int(.4*R)]*np.exp(-X(.4)*7),a,.24)
    i+=1
L=int(1.6*R); e=nz(L)*np.exp(-np.arange(L)/R*3.6); N=n+L
for c in (0,1): w=np.fft.irfft(np.fft.rfft(m[:,c],N)*np.fft.rfft(band(np.roll(e,c*331),150,4500),N),N)[:n]; m[:,c]+=w/np.abs(w).max()*np.abs(m[:,c]).max()*.2
m[-int(.06*R):]*=np.linspace(1,0,int(.06*R))[:,None]; m=np.tanh(m/np.percentile(np.abs(m),99.7)*.85)*.85
f=wave.open('mix_full.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((m*32767).astype('<i2').tobytes()); f.close()
A='[{v}:a]aformat=channel_layouts=stereo,apad,atrim=0:%.4f,asplit[v1][v2];[{k}:a]volume=.62[q];[q][v1]sidechaincompress=threshold=.04:ratio=4:attack=15:release=240[d];[d][v2]amix=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]'%D
if len(sys.argv)>1: sp.run(['ffmpeg','-v','error','-y','-i','mix_full.wav','-i','voice.wav','-filter_complex',A.format(k=0,v=1),'-map','[a]','-ar','48000','audio_full.wav'],check=True); print(len(CAP),'captions'); sys.exit()
miss=[i for i in range(NF) if not os.path.exists(f'frames_full/{i:04d}.jpg')]; assert not miss,(len(miss),miss[:5])
V='[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.45,eq=contrast=1.10:saturation=1.28:gamma=.97,vignette=PI/7,format=gbrp,split[a1][a2];[a2]gblur=sigma=22[bl];[a1][bl]blend=all_mode=screen:all_opacity=.13,format=yuv420p,ass=caps.ass[v];'
sp.run(['ffmpeg','-v','error','-y','-framerate','24','-i','frames_full/%04d.jpg','-i','mix_full.wav','-i','voice.wav','-filter_complex',V+A.format(k=1,v=2),'-map','[v]','-map','[a]','-t',f'{D:.4f}','-r','24','-c:v','libx264','-crf','20','-preset','slow','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','babel_full.mp4'],check=True)
