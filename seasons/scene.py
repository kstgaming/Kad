# python scene.py <width> <first> <last> [step]   env SPP OUT ONLY=models -> frames/NNNN.jpg (resumable)
import sys; sys.path.insert(0,'.')
from models import *
W_=int(sys.argv[1]); LIST=[f for f in range(int(sys.argv[2]),int(sys.argv[3])+1,int(sys.argv[4]) if len(sys.argv)>4 else 1)]; OUT=os.environ.get('OUT','frames'); os.makedirs(OUT,exist_ok=True)
LIST=[f for f in LIST if not os.path.exists(f'{OUT}/{f:04d}.jpg')]
if not LIST: sys.exit()
F=sorted({f+d for f in LIST for d in (-1,0,1)}); TICK=[]; X0,X1=-230,430
# ---------- ground ----------
def gz(x,y):
    n=noise.noise(V((x*.06,y*.06,3)))
    z=.10*n+.03*noise.noise(V((x*.6,y*.6,1)))
    if y<-7: k=smooth(-7,-40,y); z+=k*(4.5+5*noise.noise(V((x*.018,y*.03,9)))+1.2*n)
    if abs(y)<3: z=lerp(.10,z,smooth(2.0,3.0,abs(y)))
    if y>13: z-=3.6*smooth(13,20,y)+.5*n*smooth(12,14,y)
    return z-.22*(smooth(5.4,6.0,y)*(1-smooth(9.4,10,y)))
nx,ys=1100,[-90+i*1.6 for i in range(45)]+[-18+i*.42 for i in range(98)]; v=[(lerp(X0,X1,i/nx),y,gz(lerp(X0,X1,i/nx),y)) for i in range(nx+1) for y in ys]; m_=len(ys)
me=bpy.data.meshes.new('ground'); me.from_pydata(v,[],[(i*m_+j,(i+1)*m_+j,(i+1)*m_+j+1,i*m_+j+1) for i in range(nx) for j in range(m_-1)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); gr=bpy.data.objects.new('ground',me); C.objects.link(gr)
m=Mat('ground'); n1=m.noise(m.pos,.35,8,.65); n2=m.noise(m.pos,3.5,8,.7); n3=m.noise(m.pos,28,4); sy=m.n('SeparateXYZ'); m.put(sy.inputs[0],m.pos); Y=m.m('ADD',sy.outputs[1],m.m('MULTIPLY',m.m('SUBTRACT',n2,.5),1.3))
grass=m.four(m.mix(n1,(.055,.13,.022),(.12,.20,.04)),m.mix(n1,(.13,.16,.035),(.30,.24,.075)),m.mix(n2,(.16,.085,.03),(.27,.13,.035)),m.mix(m.ss(n2,.3,.55),(.45,.47,.50),SNOW))
dirt=m.four((.17,.115,.07),(.30,.22,.135),(.085,.055,.036),m.mix(m.ss(n2,.42,.6),(.16,.13,.12),(.72,.78,.88))); road=m.m('MULTIPLY',m.ss(Y,5.3,6.0),m.m('SUBTRACT',1.,m.ss(Y,9.4,10.1))); beach=m.ss(Y,13.2,15.); bal=m.m('SUBTRACT',1.,m.ss(m.m('ABSOLUTE',Y),1.9,2.6))
c=m.mix(road,grass,dirt); c=m.mix(beach,c,m.four((.40,.32,.21),(.55,.44,.28),(.27,.21,.145),m.mix(m.ss(n1,.4,.55),(.38,.34,.30),SNOW))); c=m.mix(bal,c,m.four((.12,.105,.09),(.16,.14,.12),(.08,.07,.06),(.5,.53,.58))); c=m.mix(m.m('MULTIPLY',n3,.35),c,(.03,.025,.02)); m.set('Base Color',c)
rain=m.m('SUBTRACT',m.au,m.wi); pud=m.m('MULTIPLY',m.m('MULTIPLY',rain,road),m.ss(n1,.50,.58)); m.set('Roughness',m.m('SUBTRACT',.92,m.m('MULTIPLY',pud,.86))); m.set('Specular IOR Level',.4); m.bump(m.m('ADD',m.m('MULTIPLY',n2,m.m('SUBTRACT',1.,pud)),m.m('MULTIPLY',n3,.25)),.55,.10); gr.data.materials.append(m.mat)
# ---------- track ----------
stone=paint('stone',(.24,.215,.19),.85,0,.5,(.10,.08,.06),snow=.75,sc=3); slp=paint('slp',(.075,.048,.030),.8,0,.4,snow=.8); rust=paint('rust',(.18,.085,.045),.6,.4,.5,snow=0); wd=paint('wd',(.13,.085,.05),.8,0,.4)
railm=paint('railm',(.36,.33,.31),.5,.75,.4,snow=0); RZ=.52; b=B('rail')
for s in (-1,1): b.box(rust,((X0+X1)/2,s*.76,RZ-.10),(X1-X0,.13,.13)); b.box(railm,((X0+X1)/2,s*.76,RZ-.022),(X1-X0,.075,.045))
b.done(0); b=B('bal'); q=random.Random(5)
for i in range(1500):
    y=q.uniform(-2.3,2.3); r=q.uniform(.035,.085); z=.28*(1-smooth(1.3,2.3,abs(y)))+.08; b.box(stone,(q.uniform(0,6),y,z+q.uniform(-.03,.03)),(r*2,r*1.6,r*1.5),(q.random()*3,q.random()*3,q.random()*3))
for i in range(9): b.box(slp,(.3+i*.667,0,RZ-.22),(.25,2.5,.16),(0,0,q.uniform(-.01,.01)))
ti=b.done(0)
for o in ti:
    for k in range(1,(X1-X0)//6): c_=bpy.data.objects.new('bal',o.data); C.objects.link(c_); c_.location=(X0+k*6,0,0)
    o.location=(X0,0,0)
# ---------- grass + flowers ----------
def attr(me,name,vals): a=me.attributes.new(name,'FLOAT','FACE'); a.data.foreach_set('value',vals)
m=Mat('blade'); a_=m.n('Attribute',attribute_name='rnd').outputs['Fac']; m.set('Base Color',m.four(m.mix(a_,(.05,.15,.02),(.17,.30,.05)),m.mix(a_,(.22,.24,.05),(.50,.40,.13)),m.mix(a_,(.22,.12,.035),(.36,.20,.06)),m.mix(a_,(.35,.30,.22),SNOW))); m.set('Roughness',.6); m.set('Alpha',m.m('SUBTRACT',1.,m.m('MULTIPLY',m.wi,m.m('GREATER_THAN',a_,.42)))); blade=m.mat
m=Mat('flower'); a_=m.n('Attribute',attribute_name='rnd').outputs['Fac']; cr=m.n('ValToRGB'); cr.color_ramp.interpolation='CONSTANT'; el=cr.color_ramp.elements; el[0].color=(.75,.03,.03,1); el[1].position=.4; el[1].color=(.85,.62,.04,1)
for p_,cc in ((.6,(.85,.82,.80,1)),(.8,(.36,.10,.62,1))): e=el.new(p_); e.color=cc
m.put(cr.inputs[0],a_); m.set('Base Color',cr.outputs[0]); m.set('Alpha',m.m('SUBTRACT',1.,m.m('MAXIMUM',m.au,m.m('MULTIPLY',m.su,m.m('GREATER_THAN',a_,.55))))); flower=m.mat
def patch(seed,w,d,cnt,hh,fl):
    q=random.Random(seed); v=[];f=[];r=[];mi=[]
    for i in range(cnt):
        x,y,a,h_=q.uniform(0,w),q.uniform(0,d),q.random()*6.28,q.uniform(.5,1)*hh; h_*=.25+.75*smooth(0,.7,min(y,d-y)); dx,dy=math.cos(a)*.016,math.sin(a)*.016; lx,ly=q.uniform(-.4,.4)*h_,q.uniform(-.4,.4)*h_; k=len(v); v+=[(x-dx,y-dy,-.05),(x+dx,y+dy,-.05),(x+lx*.4+dx*.7,y+ly*.4+dy*.7,h_*.6),(x+lx*.4-dx*.7,y+ly*.4-dy*.7,h_*.6),(x+lx,y+ly,h_)]; f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]; t=q.random(); r+=[t,t]; mi+=[0,0]
    for i in range(fl):
        x,y,h_=q.uniform(0,w),q.uniform(0,d),q.uniform(.7,1.15)*hh*(.3+.7*smooth(0,.7,min(y,d-y))); s=q.uniform(.035,.06); t=q.random()
        for a in range(5): a=a*1.2566; k=len(v); v+=[(x,y,h_),(x+s*math.cos(a-.5),y+s*math.sin(a-.5),h_+s*.4),(x+s*1.3*math.cos(a),y+s*1.3*math.sin(a),h_+s*.45),(x+s*math.cos(a+.5),y+s*math.sin(a+.5),h_+s*.4)]; f.append((k,k+1,k+2,k+3)); r.append(t); mi.append(1)
    me=bpy.data.meshes.new('patch'); me.from_pydata(v,[],f); attr(me,'rnd',r); me.materials.append(blade); me.materials.append(flower); me.polygons.foreach_set('material_index',mi); return me
A=[patch(i,5,2.6,2600,.34,60) for i in range(3)]
for k in range(int((X1-X0)/5)):
    for y in (-13.2,-10.6,-8,-5.4,2.75,9.9,12.0): x=X0+k*5; o=bpy.data.objects.new('gp',A[R.randrange(3)]); C.objects.link(o); o.location=(x,y,gz(x+2.5,y+1.3)); o.scale=(1,.95 if y!=9.9 else .8,R.uniform(.8,1.2)*(1 if y not in(2.75,) else .7))
# ---------- trees ----------
bark=paint('bark',(.085,.058,.040),.9,0,.5,(.045,.035,.028),snow=.8,sc=3)
m=Mat('leaf'); a_=m.n('Attribute',attribute_name='rnd').outputs['Fac']; oi=m.n('ObjectInfo').outputs['Random']; bl=m.m('GREATER_THAN',oi,.42)
spring=m.mix(bl,m.mix(a_,(.10,.24,.035),(.24,.40,.08)),m.mix(a_,(.86,.36,.48),(.95,.74,.79))); aut=m.n('ValToRGB'); el=aut.color_ramp.elements; el[0].color=(.50,.05,.012,1); el[1].color=(.85,.46,.05,1); e=el.new(.5); e.color=(.80,.20,.018,1); m.put(aut.inputs[0],m.m('FRACT',m.m('ADD',m.m('MULTIPLY',oi,3.7),m.m('MULTIPLY',a_,.28))))
m.set('Base Color',m.four(spring,m.mix(a_,(.030,.10,.014),(.10,.21,.03)),aut.outputs[0],SNOW)); m.set('Roughness',.55); m.set('Alpha',m.m('GREATER_THAN',a_,m.m('ADD',m.m('MULTIPLY',m.au,.30),m.m('MULTIPLY',m.wi,.62)))); m.set('Transmission Weight',0.); m.set('Subsurface Weight',0.); leaf=m.mat
tr=m.n('BsdfTranslucent'); mx=m.n('MixShader'); m.put(tr.inputs[0],m.b.inputs['Base Color'].links[0].from_socket); mx.inputs[0].default_value=.3; tp=m.n('BsdfTransparent'); mx2=m.n('MixShader'); m.put(mx2.inputs[0],m.b.inputs['Alpha'].links[0].from_socket); m.t.links.new(tp.outputs[0],mx2.inputs[1]); m.t.links.new(tr.outputs[0],mx2.inputs[2]); m.t.links.new(m.b.outputs[0],mx.inputs[1]); m.t.links.new(mx2.outputs[0],mx.inputs[2]); m.t.links.new(mx.outputs[0],m.hz.inputs[0])
def tree(seed):
    q=random.Random(seed); b=B('tree'); tips=[]
    def br(p,d,l,r,k):
        e=p+d*l; b.cyl(bark,p,e,r,r*.68,10 if k<2 else 6)
        if k>=2: tips.append((p+d*l*.6,k)); tips.append((e,k))
        if k==4: return
        for i in range(3 if k else 4):
            nd=(d+V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-.15,.65)))*(.85 if k else .8)).normalized(); br(e if i else e,nd,l*q.uniform(.62,.82),r*.62,k+1)
    br(V((0,0,-.3)),V((q.uniform(-.06,.06),q.uniform(-.06,.06),1)).normalized(),2.3,.21,0); w=b.done(0)[0]; v=[];f=[];r=[]
    for p,k in tips:
        for _ in range(13):
            c=p+V((q.gauss(0,.34),q.gauss(0,.34),q.gauss(0,.28))); u=V((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); w_=u.orthogonal().normalized(); s=q.uniform(.075,.13); i=len(v); v+=[c-u*s*1.4,c+w_*s*.8,c+u*s*1.4,c-w_*s*.8]; f.append((i,i+1,i+2,i+3)); r.append(q.random())
    me=bpy.data.meshes.new('leaves'); me.from_pydata([tuple(x) for x in v],[],f); attr(me,'rnd',r); me.materials.append(leaf); me2=w.data; bpy.data.objects.remove(w); return me2,me
TR=[tree(i) for i in range(5)]
def plant(x,y,s):
    a,b_=TR[R.randrange(5)]; r=R.random()*6.28
    for me in (a,b_): o=bpy.data.objects.new('tr',me); C.objects.link(o); o.location=(x,y,gz(x,y)); o.rotation_euler=(0,0,r); o.scale=(s,s,s*1.05)
x=X0
while x<X1: plant(x,R.uniform(11.6,12.8),R.uniform(.72,.95)); x+=R.uniform(13,21)
for i in range(190): plant(R.uniform(X0,X1),-17-abs(R.gauss(0,20)),R.uniform(.9,1.4))
b=B('pole'); wire=paint('wire',(.02,.02,.02),.6)                 # telegraph line
for i in range(-9,18):
    x=i*25; b.cyl(wd,(x,3.75,-.3),(x,3.75,6.6),.11,.085,12); [b.box(wd,(x,3.75,z),(.09,1.5,.10)) for z in (6.2,5.75)]; [b.cyl(wht,(x,3.75+y,6.28),(x,3.75+y,6.42),.045,seg=8) for y in (-.62,-.3,.3,.62)]
    for y in (-.62,.62): [b.cyl(wire,(x+25*k/8,3.75+y,6.42-1.0*(1-(2*k/8-1)**2)),(x+25*(k+1)/8,3.75+y,6.42-1.0*(1-(2*(k+1)/8-1)**2)),.012,seg=5) for k in range(8)]
b.done(0)
# ---------- sea + mountains ----------
bpy.ops.mesh.primitive_plane_add(size=1,location=(250,1017,-1.25)); sea=bpy.context.object; sea.scale=(6000,2010,1); m=Mat('sea'); tv=m.n('Value').outputs[0]
for f in (0,N): keyf(tv,f,f/FPS*.9)
for l in m.t.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
    for k in l.keyframe_points: k.interpolation='LINEAR'
def wn(sc,sp,st=(1,1,1),d=5):
    q=m.n('TexNoise',noise_dimensions='4D'); mp=m.n('Mapping'); mp.inputs['Scale'].default_value=st; mp.inputs['Rotation'].default_value=(0,0,.4); m.put(mp.inputs[0],m.pos); m.put(q.inputs['Vector'],mp.outputs[0]); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=d; m.put(q.inputs['W'],m.m('MULTIPLY',tv,sp)); return q.outputs[0]
w1=wn(.13,.35,(1,.45,1),6); w2=wn(1.1,.8,(1,.6,1),4); hh=m.m('ADD',w1,m.m('MULTIPLY',w2,.16)); m.bump(hh,1.,1.5); foam=m.m('MULTIPLY',m.ss(hh,.70,.80),.75); sy=m.n('SeparateXYZ'); m.put(sy.inputs[0],m.pos); sh_=m.m('SUBTRACT',1.,m.ss(m.m('ADD',sy.outputs[1],m.m('MULTIPLY',w2,2.6)),17.4,18.6)); foam=m.m('MAXIMUM',foam,sh_)
ice=m.m('MULTIPLY',m.ss(m.noise(m.pos,.10,7,.6),.50,.52),m.m('MULTIPLY',m.wi,m.m('SUBTRACT',1.,m.ss(sy.outputs[1],34.,46.)))); col=m.four((.012,.075,.10),(.008,.13,.16),(.020,.038,.050),(.018,.038,.060)); m.set('Base Color',m.mix(ice,m.mix(foam,col,(.75,.82,.85)),SNOW)); m.set('Roughness',m.m('MAXIMUM',.10,m.m('MULTIPLY',m.m('MAXIMUM',foam,ice),.75))); m.set('IOR',1.33); sea.data.materials.append(m.mat)
def ridge(y,h_,seed,x0,x1,n_=260,k=26):
    v=[]
    for i in range(n_+1):
        for j in range(k+1): x=lerp(x0,x1,i/n_); t=j/k; e=smooth(0,.12,i/n_)*(1-smooth(.88,1,i/n_)); p=V((x*.0042,y*.01+t*1.1,seed)); z=h_*e*math.sin(t*3.14159)**1.1*(.35+.9*abs(noise.fractal(p,1.,2.1,6))+.35*noise.noise(p*.6)); v.append((x,y+t*h_*2.4,z-3))
    me=bpy.data.meshes.new('ridge'); me.from_pydata(v,[],[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(n_) for j in range(k)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('ridge',me); C.objects.link(o); me.materials.append(rock)
m=Mat('rock'); n1=m.noise(m.pos,.03,8,.65); sz=m.n('SeparateXYZ'); m.put(sz.inputs[0],m.pos); top=m.ss(m.m('ADD',sz.outputs[2],m.m('MULTIPLY',n1,60)),85.,105.); c=m.mix(n1,m.four((.08,.13,.05),(.13,.14,.06),(.20,.10,.04),(.5,.55,.62)),(.16,.145,.13)); c=m.mix(m.m('MAXIMUM',m.m('MULTIPLY',top,m.m('SUBTRACT',1.,m.m('MULTIPLY',m.su,m.m('SUBTRACT',1.,m.au)))),m.m('MULTIPLY',m.wi,m.ss(n1,.40,.5))),c,SNOW); m.set('Base Color',c); m.set('Roughness',.95); rock=m.mat
ridge(560,95,1,-1500,1300); ridge(900,170,5,-2200,2300)
# ---------- vehicles ----------
tr_=empty('train'); drive(tr_,0,0,RZ); TICK.append(loco(tr_))
for i,cl in enumerate((mar,mar,mar,mar)): coach(tr_,-16.9-i*12.1,cl)
TX=[(-3.5,0),(-13.5,1),(-24,2),(7.5,1)]; tk=[]
for x,s in TX: e=empty('tk'); drive(e,x,7.7,-.17); TICK.append(tank(e,s)); tk.append(e)
SH=[(16,74,62.,True,12.6),(-62,60,40.,False,14.6),(-85,118,40.,False,15.2),(80,135,40.,False,13.2)]; fn=[]; foamm=Mat('wake'); m=foamm; uv=m.n('TexCoord').outputs['UV']; q=m.n('SeparateXYZ'); m.put(q.inputs[0],uv); nn=m.noise(m.pos,.9,7,.7); m.set('Base Color',(.85,.9,.93)); m.set('Roughness',.8); m.set('Alpha',m.ss(m.m('SUBTRACT',nn,m.m('MULTIPLY',m.m('POWER',q.outputs[0],.8),.42)),.34,.50))
for x,y,L,big,sp in SH:
    e=empty('sh'); drive(e,x,y,-1.35,sp); [fn.append((x,y,sp,p_)) for p_ in warship(e,L,big)]
    for f in F: a=f/FPS; e.rotation_euler=(.012*math.sin(a*.9+x),.010*math.sin(a*1.1+x),0); e.keyframe_insert('rotation_euler',frame=f)
    w=empty('wk'); drive(w,x,y,-1.18,sp); hw=L*(.075 if big else .058)
    for s in (-1,1):
        v=[];u_=[];K=40
        for i in range(K+1): t=i/K; xx_=lerp(L*.47,-L*1.5,t); d0=hw*(.95 if xx_>-L*.5 else .7)*smooth(L*.5,L*.12,xx_); v+=[(xx_,s*d0,0),(xx_,s*(d0+lerp(.6,hw*2.4,t)),0)]; u_+=[(.25+.6*t,0),(1.0,0)]
        me=bpy.data.meshes.new('wk'); me.from_pydata(v,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(K)]); ul=me.uv_layers.new(); [ul.data.__getitem__(l.index).__setattr__('uv',u_[l.vertex_index]) for l in me.loops]; me.materials.append(foamm.mat); o=bpy.data.objects.new('wk',me); C.objects.link(o); o.parent=w
# ---------- smoke, dust, spray ----------
def puffm(name,cols,k):
    m=Mat(name); lw=m.n('LayerWeight'); lw.inputs[0].default_value=.5; fc=m.m('SUBTRACT',1.,lw.outputs['Facing']); oi=m.n('ObjectInfo'); q=m.n('VectorMath',operation='ADD'); m.put(q.inputs[0],m.obj); m.put(q.inputs[1],m.n('CombineXYZ').outputs[0]); cx=m.n('CombineXYZ'); m.put(cx.inputs[0],m.m('MULTIPLY',oi.outputs['Random'],50)); m.put(q.inputs[1],cx.outputs[0]); nn=m.noise(q.outputs[0],1.7,6,.62)
    m.set('Base Color',m.four(*cols)); m.set('Roughness',1.); m.set('Specular IOR Level',0.); m.set('Alpha',m.m('MULTIPLY',m.m('MULTIPLY',m.m('POWER',fc,2.2),m.ss(nn,.28,.68)),m.m('MULTIPLY',oi.outputs['Alpha'],k))); return m.mat
steam=puffm('steam',((.62,.62,.62),(.45,.44,.43),(.42,.40,.39),(.86,.88,.92)),1.15); dust=puffm('dust',((.42,.33,.22),(.58,.45,.29),(.36,.27,.20),(.88,.92,.98)),.55); soot=puffm('soot',((.16,.16,.17),(.15,.14,.14),(.10,.10,.11),(.26,.28,.31)),.8)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); po=bpy.context.object; me=po.data; PM={}
for vv in me.vertices: vv.co*=1+.38*noise.fractal(vv.co*1.3,1.,2.,4)
me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); bpy.data.objects.remove(po)
for mt in (steam,dust,soot): a=me.copy(); a.materials.clear(); a.materials.append(mt); PM[mt.name]=a
def emitter(mt,src,sp,life,n_,vel,r0,r1,wind,seed,al=1.):       # src: world position at f=0, moving at sp
    q=random.Random(seed)
    for i in range(n_):
        o=bpy.data.objects.new('pf',PM[mt.name]); C.objects.link(o); o.rotation_euler=(q.random()*6,q.random()*6,q.random()*6); j=V((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))); ph=i/n_; o.visible_shadow=mt is not dust
        for f in F:
            t=f/FPS/life+ph; age=(t-math.floor(t)); a=age*life; tb=f/FPS-a; k=1-math.exp(-a*1.6); p=V(src)+V((sp*tb+sp*.35*k/1.6,0,0))+V(vel)*(1-math.exp(-a*1.1))/1.1+V(wind)*a+j*(.10+.42*r1*age)*.6
            r=lerp(r0,r1,age**.6); o.location=p; o.scale=(r,r,r); o.color=(1,1,1,al*smooth(0,.05,age)*(1-smooth(.35,1,age))); [o.keyframe_insert(z,frame=f) for z in ('location','scale','color')]
emitter(steam,(-1.6,0,RZ+4.1),SP,3.4,40,(0,0,4.8),.28,2.5,(0,.55,.3),1); [emitter(steam,(-1.2,s*1.5,RZ+.8),SP,.9,7,(1,s*2.4,.3),.08,.6,(0,0,.4),9+s,.6) for s in (-1,1)]
for i,(x,_) in enumerate(TX): emitter(dust,(x-2.9,7.7,.1),SP,1.5,12,(0,0,.8),.3,1.35,(0,.4,.25),30+i)
for i,(x,y,sp,p) in enumerate(fn): emitter(soot,(x+p[0],y,p[2]-1.3),sp,5.,14,(0,0,3.5),.9,4.6,(0,1.2,.6),50+i,.8)
# ---------- petals, leaves, rain, snow ----------
def fall(name,cnt,size,shape,cols,vel,on,tile=(26,26,16),em=0.):
    q=random.Random(len(name)); v=[];f=[];r=[]
    for i in range(cnt):
        c=V((q.uniform(0,tile[0]),q.uniform(0,tile[1]),q.uniform(0,tile[2]*2))); s=size*q.uniform(.6,1.3); k=len(v)
        if shape=='rain': d=V(vel).normalized()*.5; w=V((.004,.004,0)); v+=[c-w,c+w,c+w+d,c-w+d]; f.append((k,k+1,k+2,k+3)); r.append(.5); continue
        if shape=='flake': v+=[c+V(e)*s for e in ((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))]; f+=[tuple(k+j for j in t) for t in ((0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5))]; r+=[.5]*8; continue
        u=V((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); w=u.orthogonal().normalized(); v+=[c-u*s,c+w*s*.6,c+u*s,c-w*s*.6]; f.append((k,k+1,k+2,k+3)); r.append(q.random())
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],f); attr(me,'rnd',r); m=Mat(name); a_=m.n('Attribute',attribute_name='rnd').outputs['Fac']; m.set('Base Color',m.mix(a_,*cols)); m.set('Roughness',.6); m.set('Alpha',on(m)); m.set('Emission Color',cols[1]); m.set('Emission Strength',em); me.materials.append(m.mat); e=empty(name)
    for f_ in F:
        t=f_/FPS; e.location=(vel[0]*t,-tile[1]-4+vel[1]*t,(vel[2]*t)); e.keyframe_insert('location',frame=f_)
    fr0,fr1=T(LIST[0])-40-vel[0]*16,T(LIST[-1])+60+abs(vel[0])*16; zt=int(abs(vel[2])*N/FPS/tile[2]/2)+1
    lo,hi=min(vel[2]*f_/FPS for f_ in F),max(vel[2]*f_/FPS for f_ in F)
    for i in range(int(fr0//tile[0]),int(fr1//tile[0])+1):
        for j in range(3):
            for k in range(zt+1):
                z=k*tile[2]*2
                if z+hi+tile[2]*2<0 or z+lo>24: continue
                o=bpy.data.objects.new(name,me); C.objects.link(o); o.parent=e; o.location=(i*tile[0],j*tile[1],z)
if LIST[0]<112: fall('petal',420,.045,'p',((.95,.50,.62),(1.,.82,.87)),(-2.,.9,-1.1),lambda m:m.m('SUBTRACT',1.,m.su))
if LIST[-1]>170 and LIST[0]<304: fall('aleaf',420,.085,'p',((.62,.09,.012),(.90,.50,.06)),(-4.,1.6,-1.9),lambda m:m.m('SUBTRACT',m.au,m.wi)); fall('rain',2600,.02,'rain',((.6,.66,.72),(.7,.75,.8)),(-3.,.6,-9.),lambda m:m.m('MULTIPLY',m.m('SUBTRACT',m.au,m.wi),.30),em=.25)
if LIST[-1]>262: fall('snowf',4200,.022,'flake',((.95,.97,1.),(.9,.95,1.)),(-3.4,.9,-2.0),lambda m:m.wi,em=.35)
# ---------- light, sky, haze ----------
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; w=NT(W.node_tree); bg=W.node_tree.nodes['Background']; dr=w.n('TexCoord').outputs['Generated']; sz=w.n('SeparateXYZ'); w.put(sz.inputs[0],dr); zz=w.m('MAXIMUM',sz.outputs[2],0.); grad=w.n('MixRGB'); w.put(grad.inputs[0],w.m('POWER',zz,.55)); cv=w.n('CombineXYZ'); d_=w.m('ADD',zz,.10); w.put(cv.inputs[0],w.m('DIVIDE',sz.outputs[0],d_)); w.put(cv.inputs[1],w.m('DIVIDE',sz.outputs[1],d_)); cn=w.noise(cv.outputs[0],.85,9,.6); cl=w.n('MixRGB'); cth=w.n('Value').outputs[0]; w.put(cl.inputs[0],w.m('MULTIPLY',w.ss(cn,cth,w.m('ADD',cth,.22)),w.ss(zz,.0,.12))); w.put(cl.inputs[1],grad.outputs[0]); w.put(bg.inputs[0],cl.outputs[0])
sl=bpy.data.lights.new('sun','SUN'); so=bpy.data.objects.new('sun',sl); C.objects.link(so); so.rotation_mode='QUATERNION'; sl.angle=.012; cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); C.objects.link(cam); S.camera=cam; cam.rotation_mode='QUATERNION'; cd.clip_end=5000; cd.dof.use_dof=True; cd.sensor_fit='VERTICAL'; cd.sensor_height=36
hl=bpy.data.lights.new('hl','SPOT'); hl.spot_size=.6; hl.spot_blend=.6; hl.color=(1.,.80,.52); hl.shadow_soft_size=.12; hb=bpy.data.objects.new('hl',hl); C.objects.link(hb); hb.parent=tr_; hb.location=(.1,0,3.45); hb.rotation_euler=(0,-1.45,0)
AZ=[(-.50,-.80,.62),(.10,-.75,1.0),(-.30,-.80,.46),(-.40,-.75,.45)]                    # direction towards the sun
CAMK=[(0,(6.2,-5.0,1.5),(-2.8,.2,2.2),27,8),(62,(9.5,-6.4,2.6),(-3.5,.8,2.5),27,11),(118,(13.5,-6.2,5.6),(-3.0,5.0,1.6),29,15),(180,(12.5,-3.6,7.0),(-6.5,8.2,.8),31,18),(232,(5.5,-12.6,6.4),(1.0,14,3.9),27,22),(276,(3.6,-13.0,5.4),(1.2,20,4.9),27,24),(330,(13.0,-5.6,3.2),(-2.5,1.6,2.7),29,14),(383,(10.6,-3.9,2.0),(-2.0,1.2,2.95),29,11.5)]
def cat(f):
    i=max(0,min(len(CAMK)-2,sum(f>=k[0] for k in CAMK)-1)); a,b_=CAMK[i],CAMK[i+1]; p,n=CAMK[max(0,i-1)],CAMK[min(len(CAMK)-1,i+2)]; u=(f-a[0])/(b_[0]-a[0]); out=[]
    fl=lambda k:list(k[1])+list(k[2])+[k[3],k[4]]
    for q0,q1,q2,q3 in zip(fl(p),fl(a),fl(b_),fl(n)):
        d=b_[0]-a[0]; m1=(q2-q0)/max(1,b_[0]-p[0])*d if i else 0; m2=(q3-q1)/max(1,n[0]-a[0])*d if i<len(CAMK)-2 else (q2-q1)*.6; out.append((2*u**3-3*u**2+1)*q1+(u**3-2*u**2+u)*m1+(-2*u**3+3*u**2)*q2+(u**3-u**2)*m2)
    return out
key_fronts(F); emi=lambda n:bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
for f in F:
    [t(f) for t in TICK]
    keyf(grad.inputs[1],f,(*s4(f,[(.62,.74,.86),(.72,.80,.84),(.95,.50,.22),(.24,.32,.48)]),1)); keyf(grad.inputs[2],f,(*s4(f,[(.10,.27,.62),(.045,.20,.60),(.16,.19,.32),(.035,.06,.14)]),1)); keyf(cl.inputs[2],f,(*s4(f,[(.92,.90,.90),(1.,.98,.95),(.62,.33,.22),(.17,.22,.33)]),1)); keyf(cth,f,s4(f,[.50,.58,.44,.36])); keyf(bg.inputs[1],f,s4(f,[.95,1.0,.85,.62]))
    keyf(he.inputs[0],f,(*s4(f,[(.60,.70,.80),(.68,.76,.80),(.80,.46,.24),(.24,.32,.47)]),1)); keyf(he.inputs[1],f,s4(f,[.85,.9,.75,.60])); keyf(hd,f,s4(f,[.0010,.0007,.0014,.0048]))
    keyf(sl,f,s4(f,[4.2,5.6,5.2,.9]),'energy'); keyf(sl,f,s4(f,[(1.,.88,.74),(1.,.94,.82),(1.,.60,.30),(.72,.82,1.)]),'color'); so.rotation_quaternion=V(s4(f,AZ)).to_track_quat('Z','Y'); so.keyframe_insert('rotation_quaternion',frame=f)
    keyf(emi('win'),f,s4(f,[.10,.05,1.1,2.2])); keyf(emi('lampm'),f,s4(f,[.6,.4,5.,14.])); keyf(hl,f,s4(f,[0.,0.,900.,2600.]),'energy')
    a=cat(f); sh_=.012+.010*(season(f)>.0); n=lambda k,s=1:noise.noise(V((f*.055*s,k,0))); P=V((T(f)+a[0],a[1],a[2]))+V((n(1),n(2),n(3)))*.07; Lk=V((T(f)+a[3],a[4],a[5]))+V((0,n(4,3),n(5,3)))*.05; cam.location=P; cam.rotation_quaternion=(Lk-P).to_track_quat('-Z','Y'); [cam.keyframe_insert(k,frame=f) for k in ('location','rotation_quaternion')]; keyf(cd,f,a[6],'lens'); keyf(cd.dof,f,a[7],'focus_distance'); keyf(cd.dof,f,2.2,'aperture_fstop')
r=S.render; r.engine='CYCLES'; r.resolution_x=W_; r.resolution_y=W_*16//9; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; r.use_motion_blur=True; r.motion_blur_shutter=.42; r.use_persistent_data=True; r.fps=24
c=S.cycles; c.samples=int(os.environ.get('SPP',14)); c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=int(os.environ.get('MB',5)); c.diffuse_bounces=int(os.environ.get('DB',2)); c.glossy_bounces=2; c.transparent_max_bounces=int(os.environ.get('TB',20)); c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.25
for m_ in bpy.data.materials: m_.cycles.emission_sampling='NONE'          # haze is emission: never sample it as a lamp
import time
print('objects',len(bpy.data.objects),flush=True)
for f in LIST:
    t=time.time(); S.frame_set(f); r.filepath=os.path.abspath(f'{OUT}/_tmp{f:04d}.jpg'); bpy.ops.render.render(write_still=True); os.replace(r.filepath,f'{OUT}/{f:04d}.jpg'); print('FRAME',f,round(time.time()-t,1),flush=True)
