# extra models for the full film: ancient Babylon, Burj Khalifa, map, tablet, bitumen, roller, summit worker
from kit import *
import json
HERE=os.path.dirname(os.path.abspath(__file__))
def key(o,f,*ps): [o.keyframe_insert(p,frame=f) for p in ps]
def pop(f,t,d=9,k=.18): return max(.001,smooth(t,t+d*.8,f)*(1+k*math.sin(min(1,max(0,(f-t-d*.3)/d))*3.1416)))
def hud(F,txt,size,pos,t,t1=1e9,col=(.0,.42,1.),k=1.7):  # label glued to the camera; pos in camera space; call after shoot()
    c_=.34; size*=c_; pos=tuple(x*c_ for x in pos); o,_=label(txt,size,col,k)          # kept close so nothing in the scene hides it
    for x in (o,*o.children): x.visible_shadow=False; x.visible_glossy=False; x.visible_diffuse=False
    for f in F: S.frame_set(f); s=pop(f,t)*(1-smooth(t1-5,t1,f)); s=max(s,.001); o.location=cam.matrix_world@V(pos); o.scale=(s,)*3; key(o,f,'location','scale'); face(o,f)
    return o
def arrow(name,mat,r=1.7,hr=3.6,hl=6.5,parent=None,two=True):       # unit arrow along +z from its empty; stretch with arrow_len
    e=empty(name,(0,0,0),parent); b=B('ab',e); b.cyl(mat,(0,0,0),(0,0,1),r,seg=20); bar=b.done(0); H=[]
    for s in ((1,-1) if two else (1,)): h=empty('ah',(0,0,0),e); b=B('ac',h); b.cyl(mat,(0,0,-s*hl),(0,0,0),hr,.02,24); b.done(0); H.append(h)
    e['hl']=hl; e['two']=two; return e,bar,H
def arrow_len(A,f,L):
    e,bar,H=A; hl=e['hl']; L=max(L,2.05*hl); a=hl*.9 if e['two'] else 0
    for o in bar: o.location=(0,0,a); o.scale=(1,1,L-hl*.9-a); key(o,f,'location','scale')
    H[0].location=(0,0,L); key(H[0],f,'location')
mud=paint('mud',(.50,.33,.19),.95,0,.45,(.26,.16,.09),snow=0,sc=.35); mud2=paint('mud2',(.60,.42,.26),.95,0,.45,(.30,.19,.11),snow=0,sc=.35); dark=paint('dark',(.035,.022,.015),.9,0,.1,snow=0); linen=paint('linen',(.72,.64,.50),.9,0,.3,(.4,.3,.2),snow=0,sc=3); rust=paint('rust',(.42,.12,.05),.9,0,.2,snow=0,sc=3); hair=paint('hair',(.02,.014,.01),.7,0,0,snow=0); cloth=paint('cloth',(.10,.17,.32),.9,0,.2,snow=0)
# ---------- ancient Babylon ----------
def house(b,x,y,w,d,h,q):
    m=(mud,mud2)[q.random()<.5]; b.box(m,(x,y,h/2),(w,d,h))
    for sx,sy,lx,ly in ((0,-1,w,.5),(0,1,w,.5),(-1,0,.5,d),(1,0,.5,d)): b.box(m,(x+sx*(w/2-.25),y+sy*(d/2-.25),h+.45),(lx,ly,.9))
    b.box(dark,(x+q.uniform(-.25,.25)*w,y-d/2-.02,1.2),(1.3,.1,2.4))
    for i in range(q.randint(1,3)): b.box(dark,(x+q.uniform(-.38,.38)*w,y-d/2-.02,h*.68),(.6,.1,.8))
    for i in range(int(w/1.1)): b.cyl(bark,(x-w/2+.6+i*1.1,y-d/2-.5,h-.5),(x-w/2+.6+i*1.1,y-d/2,h-.5),.1,seg=6)
    r=q.random()
    if r<.35: b.box(m,(x+w*.2,y+d*.15,h+1.5),(w*.5,d*.55,3.))
    elif r<.6:
        c=(linen,rust,cloth)[q.randint(0,2)]; b.box(c,(x,y,h+2.3),(w*.6,d*.5,.06),(.08,.05,0)); [b.cyl(bark,(x+a*w*.28,y+c_*d*.23,h),(x+a*w*.28,y+c_*d*.23,h+2.3),.07,seg=5) for a in (-1,1) for c_ in (-1,1)]
def city(q,far=760):
    BK=[]
    for k in range(7):
        b=B('hs')
        for i in range(4):
            for j in range(4):
                if q.random()<.9: house(b,(i-1.5)*13+q.uniform(-1.5,1.5),(j-1.5)*13+q.uniform(-1.5,1.5),q.uniform(9,13.5),q.uniform(9,13.5),q.choice((3.6,4.4,5.2,7.2,8.)),q)
        BK.append(meshes(b))
    for i in range(-11,12):
        for j in range(-13,15):
            x,y=i*56+(28 if i>=0 else -28)-0,j*56
            if abs(x)<150 and -170<y<150 or 120<y<360 or math.hypot(x,y)>far: continue
            inst(BK[q.randint(0,6)],(x+q.uniform(-3,3)+(9 if x>0 else -9),y,gz(x,y)-.3),q.choice((0,0,3.1416)))
    b=B('wall')                                          # sanctuary wall, processional way with glazed walls, gate
    for x in (-118,118): b.box(mud2,(x,-10,5),(6,230,10)); [b.box(mud2,(x,-120+i*23,6.5),(9,8,13)) for i in range(11)]
    for s in (-1,1): b.box(mud2,(s*68,-126,5),(100,6,10)); [b.box(mud2,(s*(26+i*21),-127,6.5),(8,9,13)) for i in range(5)]
    for s in (-1,1):
        b.box(blue,(s*15,-300,4.5),(4,250,9)); [b.box(blue,(s*14,-190-i*26,6),(6,7,12)) for i in range(9)]
        for i in range(9): b.box(gold,(s*12.9,-203-i*26,4.2),(.25,7,2.2)); b.box(gold,(s*14,-190-i*26,12.3),(6.6,7.6,.6))
        b.box(blue,(s*13.5,-126,11),(12,14,22)); b.box(gold,(s*13.5,-126,22.3),(12.8,14.8,.7)); b.box(gold,(s*13.5,-133.2,15),(9,.3,1.2)); b.box(gold,(s*13.5,-133.2,8),(9,.3,1.2)); [b.box(blue,(s*13.5+(j-2)*2.6,-126,23.4),(1.3,13,1.6)) for j in range(5)]
    b.box(blue,(0,-126,16.5),(16,11,9)); b.box(gold,(0,-131.7,13),(15,.3,1.)); b.box(linen,(0,-270,.12),(24,300,.24)); b.done(0)
    for i in range(46): x,y=q.choice((-1,1))*q.uniform(20,420),q.uniform(-560,-150); palm((x,y,gz(x,y)),q.uniform(.9,1.5),q.random()*6)
    for i in range(50): x=q.uniform(-420,420); y=q.choice((132,350))+q.uniform(-6,14); palm((x,y,gz(x,y)),q.uniform(1.1,1.8),q.random()*6)
AK=None
def citizen(loc,rz=0,k=0,s=1.):                          # k: 0 standing, 1 carrying a brick on the shoulder
    global AK
    if AK is None:
        AK=[]
        for j in range(4):
            b=B('ak'); c=(linen,rust,linen,cloth)[j]; b.cyl(c,(0,0,.12),(0,0,.95),.30,.19,16); b.cyl(c,(0,0,.95),(0,0,1.42),.19,.22,16); b.cyl(gold if j%2 else rust,(0,0,.93),(0,0,1.0),.20,.20,16); [b.cyl(skin,(.02,y*.1,0),(0,y*.1,.2),.055,.06,8) for y in (-1,1)]; [b.box(bark,(.06,y*.1,.03),(.27,.11,.05)) for y in (-1,1)]
            b.cyl(skin,(0,0,1.4),(0,0,1.55),.07); b.dome(skin,(0,0,1.62),.12,(1,1,1.15),16,7,-1.2); b.dome(hair,(-.025,0,1.65),.135,(1,1,1.05),16,6,-.1); b.cyl(hair,(.06,0,1.50),(.10,0,1.60),.05,.085,10)
            if j%2: b.cyl(skin,(0,.22,1.36),(.10,.36,1.55),.06,.05,10); b.cyl(skin,(.10,.36,1.55),(.08,.24,1.80),.05,.045,10); b.box(clay,(.0,.16,1.90),(.62,.34,.2)); b.cyl(skin,(0,-.22,1.36),(.06,-.3,.92),.06,.045,10)
            else: [(b.cyl(skin,(0,y*.22,1.36),(.05,y*.31,1.1),.06,.05,10),b.cyl(skin,(.05,y*.31,1.1),(.2,y*.27,.95),.05,.042,10)) for y in (-1,1)]
            AK.append(meshes(b))
    o=inst(AK[k],loc,rz); o.scale=(s,s,s); return o
# ---------- Burj Khalifa (simplified from its public shape: three stepped wings, 828 m) ----------
def burj(loc,rz=.5):
    gl=Mat('bgl'); s=gl.n('SeparateXYZ'); gl.put(s.inputs[0],gl.obj); fl=gl.m('FRACT',gl.m('MULTIPLY',s.outputs[2],1/8.)); band_=gl.m('GREATER_THAN',fl,.72); gl.set('Base Color',gl.mix(band_,(.20,.31,.42),(.62,.66,.70))); gl.set('Metallic',.75); gl.set('Roughness',gl.mix(band_,(.14,.14,.14),(.35,.35,.35)))
    e=empty('bk',loc); e.rotation_euler=(0,0,rz); b=B('bk',e); b.box(conc,(0,0,2),(190,190,4)); n=27
    b.cyl(gl.mat,(0,0,0),(0,0,600),14,12,12)
    for w in range(3):
        a=w*2.0944; c,s_=math.cos(a),math.sin(a)
        for k in range(9):
            i=k*3+w; top_=95+i*19.; L=62-k*5.6; r=10.5-.35*k; x=L-7
            b.cyl(gl.mat,(x*c,x*s_,0),(x*c,x*s_,top_),r*.82,seg=16); b.box(gl.mat,(x*.5*c,x*.5*s_,top_/2),(x,r*1.5,top_),(0,0,a)); b.cyl(wht,(x*c,x*s_,top_),(x*c,x*s_,top_+2),r*.84,r*.7,16)
    for z0,z1,r0,r1 in ((600,640,9.5,8),(640,690,7,5.5),(690,740,4.5,3.2),(740,828,2.4,.5)): b.cyl(steel if z0>700 else gl.mat,(0,0,z0),(0,0,z1),r0,r1,14)
    b.done(0); return e
# ---------- map ----------
def slab(name,ring,z0,z1,mat,k,o):                       # extruded polygon from lon/lat
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=(z1-z0)/2; cu.bevel_depth=.012; cu.bevel_resolution=2; sp=cu.splines.new('POLY'); sp.points.add(len(ring)-1); sp.use_cyclic_u=True
    for p,(x,y) in zip(sp.points,ring): p.co=((x-o[0])*k[0],(y-o[1])*k[1],0,1)
    ob=bpy.data.objects.new(name,cu); C.objects.link(ob); ob.location=(0,0,(z0+z1)/2); cu.materials.append(mat); return ob
def relief(name,c1,c2,c3,sc=1.):
    m=Mat(name); n=m.noise(m.pos,.8*sc,9,.62); n2=m.noise(m.pos,7*sc,6,.6); m.set('Base Color',m.mix(m.m('MULTIPLY',n2,.45),m.mix(m.ss(n,.38,.64),c1,c2),c3)); m.set('Roughness',.9); m.bump(m.m('ADD',n,m.m('MULTIPLY',n2,.3)),.8,.16); return m.mat
# ---------- summit worker: big, masked, with an oxygen bottle (faces +x) ----------
def climber():
    e=empty('cl'); b=B('cl',e); puffy=paint('puffy',(.90,.22,.02),.55,0,.1,snow=0,sc=3); mask=paint('mask',(.05,.055,.06),.45,0,.1,snow=0); lens=paint('lens',(.02,.03,.05),.04,.6,0,snow=0); o2=paint('o2',(.02,.20,.55),.3,.3,.3,snow=0,sc=3); glv=paint('glv',(.06,.06,.07),.7,0,.1,snow=0); ref=paint('ref',(.80,.82,.70),.3,.2,0,snow=0)
    for y in (-1,1): b.cyl(glv,(.03,y*.15,.0),(.03,y*.15,.16),.13,.12,18); b.dome(glv,(.13,y*.15,.02),.13,(1.3,.95,.9),18,6); b.cyl(jean,(.0,y*.14,.14),(.0,y*.13,.52),.125,.135,18); b.cyl(jean,(.0,y*.13,.50),(.0,y*.10,.92),.135,.16,18)
    for i in range(5): z=.90+i*.125; b.ring(puffy,(0,0,z),(0,0,1),.17+.012*i-.02*(i==4),.085,32,10); b.cyl(puffy,(0,0,z-.06),(0,0,z+.06),.2,seg=24)
    b.ring(ref,(0,0,1.08),(0,0,1),.262,.022,32,8); b.ring(ref,(0,0,1.27),(0,0,1),.272,.022,32,8); b.dome(puffy,(0,0,1.42),.24,(1,1.12,.55),28,8)
    b.ring(puffy,(0,0,1.52),(0,0,1),.12,.06,28,10); b.dome(skin,(0,0,1.73),.155,(1,.95,1.15),30,16,-1.5); b.dome(hat,(-.01,0,1.79),.20,(1.1,1,.92),30,12); b.cyl(hat,(.05,0,1.785),(.05,0,1.805),.235,.235,30); b.box(hat,(-.01,0,1.97),(.34,.05,.05)); b.cyl(rub,(.15,0,1.90),(.20,0,1.90),.045,.05,16)
    b.box(mask,(.13,0,1.735),(.09,.27,.10)); b.box(lens,(.172,0,1.735),(.03,.235,.075)); b.cyl(mask,(.10,0,1.63),(.215,0,1.60),.085,.055,20); b.cyl(steel,(.21,0,1.60),(.235,0,1.595),.04,seg=16); [b.cyl(mask,(.17,s*.05,1.59),(.19,s*.095,1.575),.03,seg=12) for s in (-1,1)]
    P=[V((.18,.09,1.57)),V((.24,.20,1.42)),V((.15,.33,1.30)),V((-.08,.34,1.34)),V((-.24,.16,1.48))]
    for i in range(4):
        for j in range(5): u=lambda t:P[i].lerp(P[i+1],t); b.cyl(mask,u(j/5),u((j+.8)/5),.028,seg=10); b.cyl(rub,u(j/5),u((j+1)/5),.021,seg=8)
    for s in (-1,1): b.cyl(o2,(-.33,s*.11,.88),(-.33,s*.11,1.42),.095,seg=22); b.dome(o2,(-.33,s*.11,1.42),.095,(1,1,.8),22,6); b.cyl(steel,(-.33,s*.11,1.48),(-.33,s*.11,1.56),.03,seg=10); b.ring(ref,(-.33,s*.11,1.25),(0,0,1),.095,.012,24,6)
    b.box(glv,(-.24,0,1.12),(.08,.34,.5)); [b.box(glv,(.16,s*.14,1.25),(.24,.045,.44)) for s in (-1,1)]; b.done(.008)
    A=[]
    for s in (-1,1):
        p=empty('arm',(0,s*.25,1.38),e); b=B('am',p); [b.ring(puffy,(0,0,-.05-i*.085),(0,0,1),.055,.052,20,8) for i in range(4)]; b.cyl(puffy,(0,0,0),(0,0,-.34),.085,seg=16); b.dome(puffy,(0,0,0),.11,(1,1,1),18,8,-1.2)
        el=empty('elb',(0,0,-.34),p); b2=B('fa',el); [b2.ring(puffy,(0,0,-.02-i*.08),(0,0,1),.05,.048,20,8) for i in range(4)]; b2.cyl(puffy,(0,0,0),(0,0,-.28),.08,seg=16); b2.dome(glv,(0,0,-.34),.075,(1,.8,1.25),18,10,-1.5); b2.cyl(glv,(0,0,-.26),(0,0,-.32),.07,.06,14); b.done(.004); b2.done(.004); A.append((p,el))
    return e,A
