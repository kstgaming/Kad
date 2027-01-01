# vo_raw.wav -> voice.wav: pauses longer than CAP are shortened to CAP, speed unchanged
import numpy as np, subprocess as sp, wave
R=48000; CAP=.32; LEAD=.05
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i','vo_raw.wav','-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2')/32768
h=R//100; e=np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,1)); q=e<10**(-42/20)
parts=[]; i=0; n=len(q)
while i<n:
    j=i
    while j<n and q[j]==q[i]: j+=1
    s=x[i*h:j*h]
    if q[i]:
        keep=LEAD if i==0 else .25 if j==n else CAP
        k=int(keep*R)
        if len(s)>k:   # keep the natural edges, drop the middle
            a=k//2; f=min(a,R//100); l,r=s[:a].copy(),s[len(s)-(k-a):].copy()
            if i==0: l=l*0
            l[-f:]*=np.linspace(1,0,f); r[:f]*=np.linspace(0,1,f); s=np.concatenate([l,r])
    parts.append(s); i=j
o=np.concatenate(parts); o=o*.9/np.abs(o).max()
f=wave.open('voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(R); f.writeframes((o*32767).astype('<i2').tobytes()); f.close(); print(round(len(o)/R,2),'s')
