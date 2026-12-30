# places each narrated phrase (vo_raw.wav) on its shot -> voice.wav
import numpy as np, subprocess as sp, wave
R=48000; x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i','vo_raw.wav','-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2')/32768
o=np.zeros(10*R)
for a,b,t in ((.34,2.62,.06),(2.86,3.62,2.46),(3.80,4.74,3.20),(4.92,6.12,4.12),(6.72,7.54,5.48),(8.10,9.46,7.03),(10.04,10.62,8.48),(10.94,11.9,8.94)):
    s=x[int(a*R):int(b*R)].copy(); k=int(.015*R); s[:k]*=np.linspace(0,1,k); s[-k*2:]*=np.linspace(1,0,k*2); i=int(t*R); s=s[:len(o)-i]; o[i:i+len(s)]+=s
o*=.9/np.abs(o).max(); f=wave.open('voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(R); f.writeframes((o*32767).astype('<i2').tobytes())
