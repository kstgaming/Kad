# python3 assemble.py : clips/ + titles/ + score.wav -> iraq.mp4
import json, subprocess as sp
def ff(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
X=['-r',30,'-c:v','libx264','-preset','veryfast','-crf',12,'-pix_fmt','yuv420p','-color_range','tv','-an']
# cold open: the best moment of each age, cut on the beat (88 bpm)
q=60/88; cuts=[('assyria',.3),('ishtar',5.2),('ur',9.2),('baghdad',4.4),('hammurabi',5.4),('ctesiphon',3.2),('fall',1.0)]
f=round(q*30); parts=[]
for i,(c,t) in enumerate(cuts): ff('-ss',t,'-i',f'clips/{c}.mp4','-frames:v',f,*X,f'clips/_i{i}.mp4'); parts.append(f'_i{i}')
ff('-ss',12.6,'-i','clips/ishtar.mp4','-vf',"eq=brightness=-0.10:saturation=.85",'-frames:v',240-f*len(cuts),*X,'clips/_i9.mp4'); parts.append('_i9')
order=parts+['sumer','ur','hammurabi','assyria','ishtar','ctesiphon','baghdad','fall','finale']
open('clips/list.txt','w').write(''.join(f"file '{p}.mp4'\n" for p in order))
cues=json.load(open('titles/cues.json')); D=172; F=.45; inp=['-f','concat','-i','clips/list.txt']; g=[]; last='[0:v]'
for i,(id,a,b) in enumerate(cues):
    d=b-a; inp+=['-loop',1,'-framerate',30,'-t',f'{d:.3f}','-i',f'titles/{id}.png']
    g.append(f"[{i+1}:v]format=rgba,fade=in:st=0:d={F}:alpha=1,fade=out:st={d-F:.3f}:d={F}:alpha=1,setpts=PTS-STARTPTS+{a}/TB[t{i}]"); g.append(f"{last}[t{i}]overlay=eof_action=pass:enable='between(t,{a},{b})'[v{i}]"); last=f'[v{i}]'
g.append(f"{last}fade=in:st=162:d=0.01:enable=0,fade=out:st={D-.7}:d=0.7,format=yuv420p[out]".replace("fade=in:st=162:d=0.01:enable=0,",""))
n=len(cues)+1
ff(*inp,'-i','score.wav','-filter_complex',';'.join(g),'-map','[out]','-map',f'{n}:a','-t',D,'-r',30,'-c:v','libx264','-preset','medium','-b:v','4100k','-maxrate','9M','-bufsize','18M','-c:a','aac','-b:a','192k','-movflags','+faststart','iraq.mp4')
