# All sound is synthesised here, so there is no licence to clear.
import numpy as np, json, wave
R=48000; D=10.0; n=int(R*D); g=np.random.default_rng(3); t=np.arange(n)/R
def band(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R)
    return np.fft.irfft(F/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**6)),len(x))
norm=lambda x:x/np.abs(x).max()
out=np.zeros((n,2))
def add(s,at,v,pan=0):
    i=int(at*R)
    if i<0 or i>=n: return
    s=s[:n-i]; out[i:i+len(s),0]+=s*v*np.sqrt((1-pan)/2); out[i:i+len(s),1]+=s*v*np.sqrt((1+pan)/2)
wind=norm(band(g.standard_normal(n),150,700))*(.5+.5*np.sin(t*1.7)**2); add(wind,0,.10,-.3); add(np.roll(wind,9000),0,.10,.3)
add(norm(band(g.standard_normal(n),28,90))*np.clip(t/7,0.15,1)*(t<7.2),0,.22)          # building rumble
def stone(p):
    m=int(.32*R); x=np.arange(m)/R
    return norm(band(g.standard_normal(m),250,2600*p))*np.exp(-x*55)*.6+np.sin(2*np.pi*(95*p*x+3*np.exp(-x*40)))*np.exp(-x*20)
S=[stone(p) for p in np.linspace(.7,1.4,14)]
for i in json.load(open('impacts.json')):
    for _ in range(3): add(S[g.integers(14)],i+g.uniform(-.25,.25),g.uniform(.05,.17),g.uniform(-.8,.8))
def drum(v=1):
    m=int(1.1*R); x=np.arange(m)/R
    return (np.sin(2*np.pi*(46*x+4.2*(1-np.exp(-x*22))))*np.exp(-x*4.2)+.25*norm(band(g.standard_normal(m),80,900))*np.exp(-x*32))*v
b=0.02; step=.9
while b<7.4: add(drum(),b,.36+.03*b); add(drum(),b+step*.5,.16+.02*b); step=max(.42,step*.93); b+=step
chord=lambda fs,x:sum(np.sin(2*np.pi*f*x*(1+d)+k) / (1+i*.5) for i,f in enumerate(fs) for k,d in enumerate((-.002,0,.0025)))
add(norm(band(chord([73.4,110,146.8,220,293.7],t)+chord([146.8,220],t)*np.sign(np.sin(2*np.pi*73.4*t))*.3,50,1800))*np.clip(t/7.3,0,1)**1.6*(1-np.clip((t-7.3)/.5,0,1)),0,.30) # riser, then a breath of silence
def thunder(crack):
    # distant-style thunder: a tearing crackle that darkens, then overlapping low rolls. No single sharp hit.
    m=int(3*R); x=np.arange(m)/R; y=np.zeros(m)
    for k in range(70):                                    # irregular tearing over ~0.5 s
        at=g.exponential(.16); L=int(g.uniform(.02,.09)*R); i=int(at*R)
        if i+L<m: y[i:i+L]+=g.standard_normal(L)*np.hanning(L)*np.exp(-at*3)*g.uniform(.3,1)
    tear=norm(band(y,120,2600)*np.exp(-x*3)+band(y,120,700))
    roll=np.zeros(m)
    for k in range(11):                                    # rolls arriving from along the bolt
        at=.03+k*.17+g.uniform(-.06,.06); u=np.clip(x-at,0,None)
        roll+=band(g.standard_normal(m),24,g.uniform(90,260))*(1-np.exp(-u*22))*np.exp(-u*3.2)*g.uniform(.5,1)*np.exp(-k*.1)
    return tear*crack+norm(roll)*1.25
add(thunder(.5),8.0,.62,-.25); add(thunder(.3),8.62,.5,.35)
x=t[:int(1.95*R)]; add(norm(chord([73.4,87.3,110,146.8,174.6],x))*np.exp(-x*.7)*np.clip(x/.02,0,1),8.05,.34)
e=np.random.default_rng(5).standard_normal((int(1.6*R),2))*np.exp(-np.arange(int(1.6*R))/R*4)[:,None]; L=n+len(e)
wet=np.stack([np.fft.irfft(np.fft.rfft(out[:,c],L)*np.fft.rfft(e[:,c],L),L)[:n] for c in (0,1)],1); out+=wet/np.abs(wet).max()*.3
out=np.tanh(out*1.25); out*=.89/np.abs(out).max(); out[-9600:]*=np.linspace(1,0,9600)[:,None]
w=wave.open('audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((out*32767).astype('<i2').tobytes())
