# python full.py <width> <shot> [step | f1,f2,... | a-b]   one shot of the 65 s film; output frames are numbered over the whole film
from kit2 import *
SH=[('build',0),('city',3.24),('map',5.9),('tablet',8.45),('anc300',10.45),('bricks',12.25),('tar',15.62),('road',18.5),('cranes',20.75),('heaven',24.55),('burj',28.5),('clouds',34.35),('press',36.45),('top7k',41.05),('hot',43.3),('fall',46.72),('ruin',48.7),('taper',50.4),('oxygen',54.0),('anc2',58.3),('ago',61.3),('loop',64.1),('end',65.67)]
if __name__!='__main__': raise SystemExit
NAME=sys.argv[2]; ix=[n for n,_ in SH].index(NAME); BASE=round(SH[ix][1]*24); N=round(SH[ix+1][1]*24)-BASE; W_=int(sys.argv[1]); OUT=os.environ.get('OUT','frames_full'); os.makedirs(OUT,exist_ok=True)
A_=sys.argv[3] if len(sys.argv)>3 else '1'; LIST=[int(x) for x in A_.split(',') if x] if ',' in A_ else list(range(int(A_.split('-')[0]),min(N-1,int(A_.split('-')[1]))+1)) if '-' in A_ else list(range(0,N,int(A_)))
LIST=[f for f in LIST if f<N and not os.path.exists(f'{OUT}/{f+BASE:04d}.jpg')]
if not LIST: sys.exit()
OFF=0
if NAME in ('build','loop'): OFF=60 if NAME=='build' else 60-N; LIST=[f+OFF for f in LIST]; BASE-=OFF     # both share one timeline: tiers start to fall at 60
F=sorted({f+d for f in LIST for d in (-1,0,1)}); q=random.Random(ix+3); G9=9.81; t_=lambda s:s*24-BASE  # spoken second -> local frame
dst=puffm('dst',(.70,.46,.25),.8); sandp=puffm('sandp',(.74,.45,.20),.55); cy=glow('cy',(.0,.36,1.),1.5); rd=glow('rd',(1.,.03,.0),1.3)
def site():
    global q; k=q; q=random.Random(5); ground(); stairs(); [palm((x,y,gz(x,y)-.1),q.uniform(1.1,1.9),q.random()*6) for x,y in [(q.uniform(-420,420),q.uniform(128,146)) for _ in range(70)]+[(q.uniform(-420,420),q.uniform(338,420)) for _ in range(70)]+[(s*q.uniform(105,240),q.uniform(-20,120)) for s in (-1,1) for _ in range(14)]]
    b=B('yard')
    for i in range(16): x,y=q.choice((-1,1))*q.uniform(62,98),q.uniform(-95,30); [pallet(b,x+j*3.2,y+k_*3.2,.0+l*2.3,(clay,clay2)[(i+j)%2],1.) for j in range(4) for k_ in range(2) for l in range(q.randint(1,2))]
    for i in range(9): x,y=q.choice((-1,1))*q.uniform(58,100),q.uniform(-110,-60); b.box((red,yel,wht,steel)[i%4],(x,y,1.35),(6.1,2.45,2.6),(0,0,q.choice((0,1.57,.2))))
    b.done(0); q=k
TR=[]
def road(n,y,x0,sp,z=0.):
    for i in range(n): e,w=truck((x0+i*q.uniform(17,24)*(1 if sp<0 else -1),y+q.uniform(-.4,.4),z),0 if sp>0 else math.pi,(red,yel,wht)[i%3]); TR.append((e,w,e.location.x,sp))
def drive_(f):
    for e,w,x,sp in TR:
        e.location.x=x+sp*f/FPS; key(e,f,'location')
        for k in w: k.rotation_euler=(0,abs(sp)*f/FPS/.55,0); key(k,f,'rotation_euler')
def drop(o,f,t0,h=60,d=9):
    z=o['z']; u=(f-t0)/d; o.location.z=z+(h*(u*u) if u<0 else .35*math.exp(-(f-t0)*.5)*abs(math.sin((f-t0)*.9)))
    if u<-1: o.location.z=z+h
    o.hide_render=u<-1; key(o,f,'location','hide_render'); [(setattr(c,'hide_render',u<-1),c.keyframe_insert('hide_render',frame=f)) for c in o.children]
def full_tower(n=6,top=True):
    T=[tier(i,(clay,clay2)[i%2]) for i in range(n)]
    if top: e=empty('T',(0,0,Z0[6])); e['z']=Z0[6]; temple(e); return T,e
    return T,None
def cranes3(): return [(towercrane((-60,34,0),128,rz=0,mat=yel,drop=26,reach=40),.2,-1.1),(towercrane((62,44,0),142,rz=0,mat=red,drop=34,reach=44),3.4,.9),(towercrane((-66,-62,0),112,rz=0,mat=yel,drop=30,reach=46),.9,.9)]
def slew(cr,f,d=64.):
    for c_,a,sp in cr: c_.rotation_euler=(0,0,a+sp*f/d); key(c_,f,'rotation_euler')
def measure(x,y,t,d=18,H=91,txt='300 FEET',tt=None,size=12.,off=(-27,-32,58),big=1.):      # blue height arrow + label; call after shoot()
    A=arrow('ar',cy,1.7*big,3.6*big,6.5*big); A[0].location=(x,y,0); tx,_=label(txt,size); tx.location=(x+off[0],y+off[1],off[2]); tt=t+d*.6 if tt is None else tt
    for f in F:
        u=smooth(t,t+d,f); arrow_len(A,f,H*u*(1+.05*math.sin(min(1,max(0,(f-t-d*.78)/12))*3.14))); hd=f<t
        for o in [*A[1],*[c for h in A[2] for c in h.children]]: o.hide_render=hd; o.keyframe_insert('hide_render',frame=f)
        S.frame_set(f); s=pop(f,tt); tx.scale=(s,)*3; key(tx,f,'scale'); face(tx,f)
SW=51; SH_=30
def shaft(n,parent=None):
    ms=chunk(SW/5,SH_-2.4,clay); mb=chunk(SW/5,SH_-2.4,clay2); b=B('co'); b.box(clay,(0,0,SH_/2),(SW-8,SW-8,SH_-.02)); core=meshes(b); R_=[]
    for k in range(n):
        e=empty('sg',(0,0,Z0[3]+k*SH_),parent); e['z']=e.location.z; inst(core,(0,0,0),0,e)
        for s in range(4):
            a=s*math.pi/2
            for j in range(5): x=-SW/2+SW/5*(j+.5); inst(ms if (k//3)%2 else mb,(x*math.cos(a)+SW/2*math.sin(a),x*math.sin(a)-SW/2*math.cos(a),0),a,e)
        R_.append(e)
    return R_
def kids(o):
    for c in o.children: yield c; yield from kids(c)
def stack(SG,AL,f,n,h0=46):                              # n = how many segments have landed (fractional)
    for k,e in enumerate(SG):
        u=n-k; e.location.z=e['z']+(0 if u>=1 else h0*(1-max(0,u)))
        if u>-1.5: key(e,f,'location')
        for o in AL[k]: o.hide_render=u<=0; o.keyframe_insert('hide_render',frame=f)
def topcranes():
    ring=empty('rg',(0,0,0))
    for s in (-1,1):
        c_=towercrane((0,0,0),24,jib=40,mat=(yel,red)[s>0],drop=8,reach=30,ld=1.6); p=[o for o in bpy.data.objects if o.name.startswith('tc') and o.type=='EMPTY'][-1]; p.parent=ring; p.location=(s*17,s*8,0); c_.parent=ring; c_.location=(s*17,s*8,24); c_.rotation_euler=(0,0,.5 if s>0 else 3.7)
    return ring
def clouds(z=1330,n=330,rmin=85,far=2500,skip=None,big=1.):
    cl=puffm('cl',(.93,.94,.96),1.7,.10,.42,1.1); g=random.Random(9)
    for i in range(n):
        a=g.random()*6.283; r=rmin+far*g.random()**1.5
        if skip and skip(r*math.cos(a),r*math.sin(a)): continue
        o=puff(cl,g); s=lerp(45,190,min(1,r/1500))*g.uniform(.6,1.3)*big; o.location=(r*math.cos(a),r*math.sin(a),z+g.gauss(0,45)-r*.02); o.scale=(s*1.25,s*1.25,s*.62); o.rotation_euler=(0,0,g.random()*6); o.visible_shadow=False
SKYHI=dict(lo=(.36,.60,.92),hi=(.008,.045,.26),cloud=.80,haze=.00009,hc=(.45,.62,.86))
OLD=dict(lo=(.86,.78,.62),hi=(.015,.19,.62),cloud=.56,sun=(-.80,-.42,.40),haze=.00020,hc=(.95,.66,.42),cyoff=.3)
# ---------------------------------------------------------------- shots
if NAME in ('build','loop'):
    sky(cyoff=.7); site(); parts=[]; Z=OFF if NAME=='build' else 60; LAND=[]; T0=[0,6,17,28,39,50]; qq=q; q=random.Random(1)
    for i in range(6):
        ch,fl=tier(i,(clay,clay2)[i%2]); t=-999 if i<1 else 60+T0[i]
        for j,o in enumerate(ch): o['z']=o.location.z; parts.append((o,t+(j%max(1,len(ch)//4))*.7+q.uniform(0,1.2)+(j//max(1,len(ch)//4))*.4))
        for o in fl: o['z']=o.location.z; parts.append((o,t+5))
        if i: h=TIER[i][0]/2; burst(dst,F,t+3,lambda q,h=h,z=Z0[i]:(q.uniform(-h,h),-h-1.5,z+.6) if q.random()<.6 else (h+1.5,q.uniform(-h,h),z+.6),26,lambda q:V((q.uniform(-7,7),q.uniform(-16,-3),q.uniform(1,5))),1.4,6.5,1.5,q,.85)
    e=empty('T',(0,0,Z0[6])); e['z']=e.location.z; temple(e); parts.append((e,60+62)); burst(dst,F,60+62,lambda q:(q.uniform(-14,14),-17,Z0[6]+.5),16,lambda q:V((q.uniform(-10,10),q.uniform(-12,-3),q.uniform(1,4))),1.4,6,1.4,q,.8)
    cr=cranes3(); crawler((37,-100,0),2.1,46,1.12,17,1.6); crawler((70,-52,0),2.7,60,1.2,16,1.6); road(6,-116,-25,11.); road(6,-111.5,31,-9.); [worker((x,y,0),q.random()*6,i%2) for i,(x,y) in enumerate([(13,-121.5),(15,-122.4),(24,-108),(26,-107),(20,-120.6),(-13,-108),(-15,-107),(30,-106)])]
    for f in F: [drop(o,f,t,70) for o,t in parts]; drive_(f); slew(cr,f-60)
    shoot([(20,(-34,-158,7),(-4,-60,16),25),(60,(21,-150,2.6),(3,-60,24),25),(98,(36,-160,16),(2,-40,34),25),(139,(58,-180,48),(1,-10,45),27)],F,lambda f:.05+.5*max([math.exp(-(f-t)*.5) if f>=t else 0 for t in [60+x+2 for x in T0[1:]]+[122]]))
if NAME in ('city','anc300','anc2','ago'):
    sky(**(OLD if NAME!='ago' else dict(OLD,lo=(1.,.50,.20),hi=(.10,.17,.42),hc=(1.,.55,.28),sun=(-.72,-.52,.25),haze=.0004))); ground(); stairs(); city(random.Random(2)) if NAME!='ago' else None; gq=random.Random(8)
    if NAME!='ago': full_tower(); [citizen((x,y,.24),a,k) for x,y,a,k in [(gq.uniform(-10,10),gq.uniform(-420,-140),gq.choice((1.57,-1.57)),gq.randint(0,3)) for _ in range(70)]]; [citizen((gq.uniform(-4,4),lerp(-104,-46,t),33*t+.3),1.57,gq.randint(0,3)) for t in [gq.random() for _ in range(22)]]
if NAME=='city':
    shoot([(0,(58,-500,52),(4,-60,36),34),(34,(34,-390,34),(2,-50,40),33),(N,(16,-300,22),(0,-40,46),31)],F,hand=.15)
if NAME=='anc300':
    shoot([(0,(120,-262,66),(20,-6,40),27),(N,(84,-262,84),(17,-4,45),27)],F); measure(57,-50,2,20,tt=t_(10.56))
if NAME=='anc2':                                         # the outline of the shape
    shoot([(0,(16,-262,56),(0,0,42),30),(N,(-20,-236,46),(0,0,44),30)],F); P=[]; x0=53
    pr=[(91.5,0),(91.5,33),(78,33),(78,51),(60,51),(60,57),(51,57),(51,63),(42,63),(42,69),(33,69),(33,75),(24,75),(24,91)]; L=[(s*(w/2+1.2),-w/2-1.8,z) for s,P_ in ((-1,pr),(1,pr[::-1])) for w,z in P_]; seg_=[(L[i],L[i+1]) for i in range(len(L)-1)]; D=[math.dist(a,b) for a,b in seg_]; tot=sum(D); a0=0
    for (a,b_),d in zip(seg_,D):
        e=empty('ln',a); v=V(b_)-V(a); e.rotation_mode='QUATERNION'; e.rotation_quaternion=v.to_track_quat('Z','Y'); b=B('ln',e); b.cyl(cy,(0,0,0),(0,0,1),1.15,seg=10); b.dome(cy,(0,0,0),1.15,(1,1,.02),10,4)
        for o in b.done(0): P.append((o,a0/tot,d/tot,d))
        a0+=d
    for f in F:
        u=smooth(t_(59.6),t_(61.0),f)
        for o,s,w,d in P: k=max(0,min(1,(u-s)/w)); o.scale=(1,1,max(.001,k*d)); o.hide_render=k<=0; key(o,f,'scale','hide_render')
if NAME=='ago':                                          # being built, at sunset
    full_tower(3,False); gq=random.Random(5); ms=chunk(7.5,6,clay)
    for s in range(4):
        a=s*math.pi/2
        for j in range(8):
            if (s==0 and j>3) or (s==1 and j<5): continue
            x=-30+7.5*(j+.5); inst(ms,(x*math.cos(a)+25.5*math.sin(a),x*math.sin(a)-25.5*math.cos(a),Z0[3]),a)
    b=B('sc')
    for x in range(-36,37,6): [b.cyl(bark,(x,y,33),(x,y,62),.22,seg=6) for y in (-41,-44)]; b.cyl(bark,(x,-41,40),(x+6,-41,52),.14,seg=5)
    for z in (40,46,52,58): b.box(bark,(0,-42.5,z),(76,3.2,.25)); [b.cyl(bark,(-38,y,z+.3),(38,y,z+.3),.13,seg=5) for y in (-41,-44)]
    for i in range(26): x,y=gq.uniform(-28,28),gq.uniform(-36,-28); b.box((clay,clay2)[i%2],(x,y,51.6),(gq.uniform(1.5,3.5),2,1.2))
    b.done(0); W=[]
    for i in range(70): W.append((citizen((0,0,0),0,1 if i%3 else 3,1.9),i/70*1.35-.2))
    top_=[citizen((gq.uniform(-26,26),gq.uniform(-37,-30),51),gq.random()*6,gq.randint(0,3),1.9) for _ in range(16)]; [citizen((gq.uniform(-35,35),-42.6,z+.13),gq.choice((0,3.14)),gq.randint(0,3),1.9) for z in (40,46,52,58) for _ in range(6)]
    for f in F:
        for e,u in W: t=u+f/FPS*.022; e.location=(1.2*math.sin(u*90),lerp(-112,-46,t),max(.1,33*min(1,(lerp(-112,-46,t)+104)/58.2))+.25+.12*abs(math.sin(f*.5+u*99))); e.rotation_euler=(0,0,1.57); key(e,f,'location','rotation_euler')
    shoot([(0,(26,-128,13),(0,-44,33),26),(N,(13,-121,17),(0,-44,36),26)],F,hand=.08); hud(F,'2,600 YEARS AGO',.62,(0,1.75,-7),t_(61.5),col=(1.,.42,.03),k=1.5)
if NAME=='map':
    sky(haze=0.,cloud=.9,sun=(-.55,-.35,.62)); D=json.load(open(HERE+'/assets/iraq_map.json')); O=(44.0,33.0); k=(.8387,1.); lx=lambda x,y,z=0:((x-O[0])*k[0],(y-O[1])*k[1],z)
    sea=Mat('sea'); w=sea.noise(sea.pos,5,5); sea.set('Base Color',(.012,.075,.15)); sea.set('Roughness',.22); sea.bump(w,.25,.03); b=B('se'); b.box(sea.mat,(0,0,-.3),(300,300,.2)); b.done(0)
    m1=relief('ld',(.42,.27,.14),(.52,.36,.20),(.24,.17,.10)); m2=relief('iq',(.80,.30,.05),(.90,.42,.10),(.40,.15,.04),1.5); edge=glow('ed',(1.,.40,.03),2.2)
    for r in D['land']: slab('l',r,-.2,0,m1,k,O)
    iq=[slab('q',r,-.2,.02,m2,k,O) for r in D['iraq']]; ed=[]
    for r in D['iraq']:
        cu=bpy.data.curves.new('e','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.022; s=cu.splines.new('POLY'); s.points.add(len(r)-1); s.use_cyclic_u=True; [setattr(p,'co',(*lx(x,y,0),1)) for p,(x,y) in zip(s.points,r)]; cu.materials.append(edge); o=bpy.data.objects.new('e',cu); C.objects.link(o); ed.append(o)
    wat=paint('wat',(.02,.20,.42),.15,0,0,snow=0); rv=[]
    from mathutils.geometry import intersect_point_tri_2d
    def inside(x,y):
        c=False; r=D['iraq'][0]
        for i in range(len(r)): (a,b_),(c_,d)=r[i],r[i-1]; c^=((b_>y)!=(d>y)) and x<(c_-a)*(y-b_)/(d-b_)+a
        return c
    for n_,r in D['rivers']:
        p_=[p for p in r if inside(*p)]
        if len(p_)<2: continue
        cu=bpy.data.curves.new('r','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.028; s=cu.splines.new('POLY'); s.points.add(len(p_)-1); [setattr(p,'co',(*lx(x,y,0),1)) for p,(x,y) in zip(s.points,p_)]; cu.materials.append(wat); o=bpy.data.objects.new('r',cu); C.objects.link(o); rv.append(o)
    bx,by,_=lx(44.42,32.54); pin=empty('pin'); b=B('pin',pin); b.cyl(steel,(0,0,0),(0,0,.5),.006,.022,12); b.dome(red,(0,0,.56),.13,(1,1,1),30,18,-1.57); b.done(0); rg=empty('rg',(bx,by,.27)); b=B('rg',rg); b.ring(glow('wr',(1.,.9,.7),1.6),(0,0,0),(0,0,1),1.,.05,48,8); b.done(0)
    for f in F:
        u=smooth(2,16,f)+.10*math.sin(min(1,max(0,(f-11)/10))*3.14); z=.24*u
        for o in iq: o.location.z=-.09+z; key(o,f,'location')
        for o in ed+rv: o.location.z=.035+z; key(o,f,'location')
        v=(f-10)/7; pin.location=(bx,by,.26+(3*(1-v)**2 if 0<v<1 else 3 if v<=0 else 0)); pin.hide_render=False; key(pin,f,'location'); r=.06+.7*max(0,min(1,(f-17)/16)); rg.scale=(r,r,max(.02,(1-max(0,min(1,(f-17)/16))))*.6); key(rg,f,'scale')
    shoot([(0,(1.3,-10.,14.),(.1,.3,0),29),(22,(.45,-7.6,11.6),(-.05,.1,.1),29),(N,(.1,-7.2,11.1),(-.05,.1,.15),29)],F,hand=.01)
    hud(F,'BABYLON',.60,(.15,1.05,-7),t_(6.1)); hud(F,'IRAQ',.85,(-.55,-.72,-7),t_(7.75),col=(1.,1.,1.),k=.9)
if NAME=='tablet':
    from PIL import Image
    sky(lo=(.10,.07,.05),hi=(.02,.02,.03),cloud=.95,haze=0.,sun=(-.80,.15,.34)); im=Image.open(HERE+'/assets/tablet.png').convert('L').resize((450,600)); px=im.load(); nx,ny=450,600; v=[]; fc=[]
    for j in range(ny):
        for i in range(nx):
            a,c=i/(nx-1)*2-1,1-j/(ny-1)*2; e=(abs(a)**5+abs(c)**7); h=.36*max(0,1-e)**.42+.07*(1-a*a)*(1-c*c); x,y=a*1.5*(1-.03*c*c),c*2.*(1-.03*a*a); n=.035*noise.noise(V((x*2,y*2,1)))+.012*noise.noise(V((x*9,y*9,1))); brk=smooth(.0,.35,(a*.8+c*1.1)-1.36+.16*noise.noise(V((x*3,y*3,5)))); v.append((x,y,h+n-.30*brk-(150-px[i,j])/125*.062*(1-brk)))
    fc=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ny-1) for i in range(nx-1)]; me=bpy.data.meshes.new('tb'); me.from_pydata(v,[],fc); me.polygons.foreach_set('use_smooth',[True]*len(fc)); m=Mat('tabl'); n=m.noise(m.obj,2.4,8,.65); n2=m.noise(m.obj,30,4); m.set('Base Color',m.mix(m.m('MULTIPLY',n2,.35),m.mix(m.ss(n,.35,.68),(.56,.33,.16),(.36,.19,.09)),(.20,.10,.05))); m.set('Roughness',.82); m.bump(n2,.25,.01); me.materials.append(m.mat); o=bpy.data.objects.new('tb',me); C.objects.link(o); o.rotation_euler=(.16,0,.12); o.location=(0,0,.12)
    b=B('tbk'); wd=Mat('wd'); mp=wd.n('Mapping'); mp.inputs['Scale'].default_value=(.35,6,1); wd.put(mp.inputs[0],wd.obj); n=wd.noise(mp.outputs[0],1.6,8,.6); wd.set('Base Color',wd.mix(wd.ss(n,.3,.7),(.11,.055,.025),(.24,.13,.06))); wd.set('Roughness',.55); wd.bump(n,.35,.03); b.box(wd.mat,(0,0,-.1),(30,30,.2)); b.done(0)
    lt=bpy.data.lights.new('l','AREA'); lt.energy=420; lt.size=1.6; lt.color=(1,.66,.34); lo=bpy.data.objects.new('l',lt); C.objects.link(lo); lo.location=(-4.5,1.2,2.); lo.rotation_euler=(V((0,0,0))-lo.location).to_track_quat('-Z','Y').to_euler(); S.objects['sun'].data.energy=.8
    l2=bpy.data.lights.new('l2','AREA'); l2.energy=60; l2.size=4; l2.color=(.5,.7,1); o2=bpy.data.objects.new('l2',l2); C.objects.link(o2); o2.location=(4,-3,4); o2.rotation_euler=(V((0,0,0))-o2.location).to_track_quat('-Z','Y').to_euler()
    shoot([(0,(1.5,-4.6,3.4),(.1,-.05,.2),30),(N,(-.5,-3.3,2.7),(-.05,.05,.25),30)],F,hand=.01,fstop=4.)
if NAME=='bricks':
    sky(cyoff=1.6,cloud=.60); ground(); b=B('bk1'); b.box(clay,(0,0,0),(.9,.45,.30)); b1=meshes(b,.02); b=B('bk2'); b.box(clay2,(0,0,0),(.9,.45,.30)); b2=meshes(b,.02); gq=random.Random(3); RAD,HH=17,13
    me=bpy.data.meshes.new('hp'); me.from_pydata([(0,0,1)]+[(math.cos(i/40*6.283),math.sin(i/40*6.283),0) for i in range(40)],[],[(0,1+i,1+(i+1)%40) for i in range(40)]); me.materials.append(paint('hpc',(.34,.13,.045),.95,0,.5,(.16,.06,.02),snow=0,sc=1.)); hp=bpy.data.objects.new('hp',me); C.objects.link(hp); BR=[]
    for i in range(6800):
        u=gq.random()**.40; g=.30+.70*u if i>900 else .3*gq.random()**.5; a=gq.random()*6.283; r=RAD*g*gq.random()**.5; z=HH*(g-r/RAD)*.94; t=(g-.3)/.7*64+gq.uniform(-2,5) if g>.3 else -99; o=bpy.data.objects.new('b',(b1,b2)[i%2][0]); C.objects.link(o); R_=(gq.gauss(0,.35),gq.gauss(0,.35),gq.random()*6); BR.append(o); p=V((r*math.cos(a),r*math.sin(a),z+.12)); K=[x for x in F if t-13<=x<=t+1.5]
        o.location=p; o.rotation_euler=R_
        if t>-50:
            o.hide_render=True; o.keyframe_insert('hide_render',frame=-50); o.hide_render=False; o.keyframe_insert('hide_render',frame=max(-49,math.floor(t-12)))
            for x in sorted({*K,math.ceil(t)}): d=max(0,t-x)/FPS; o.location=p+V((0,0,55*d+20*d*d)); o.rotation_euler=(R_[0]+d*6,R_[1]+d*4,R_[2]); key(o,x,'location','rotation_euler')
    for f in F: g=.3+.7*smooth(-4,68,f)*1.; g=.3+.7*max(0,min(1,f/66)); hp.scale=(RAD*g*.95,RAD*g*.95,HH*g*.90); key(hp,f,'scale')
    b=B('pl5'); [pallet(b,i*3.3,j*3.3,l*2.3,(clay,clay2)[(i+j+l)%2],1.) for i in range(4) for j in range(4) for l in range(3 if (i*j)%5 else 2)]; PB=meshes(b)
    for i in range(-16,17):
        for j in range(0,26):
            x,y=i*19-5,40+j*19
            if abs(x)<8 or 146<y<346: continue
            inst(PB,(x,y,gz(x,y)),0)
    for i in range(-16,17):
        for j in range(3):
            if abs(i)*19>30: inst(PB,(i*19-5,-20+j*19,gz(i*19,0)),0)
    burst(dst,F,0,lambda q:(q.gauss(0,8),-q.uniform(4,14),q.uniform(.5,5)),1,lambda q:V((0,-1,1)),1,3,2,q,.5)
    for t in range(0,70,5): burst(dst,F,t,lambda q:(lambda a:(13*math.cos(a),13*math.sin(a),2.5))(q.uniform(3.3,6.1)),3,lambda q:V((q.gauss(0,2),q.uniform(-5,-1),1)),.5,2.4,1.1,q,.32)
    [worker((x,y,0),a,i%2) for i,(x,y,a) in enumerate([(5,-27,1.9),(6.4,-26.4,2.2),(-6,-25,1.2),(-9,-22,.8),(13,-24,2.4)])]; road(5,-20.5,24,-9.); road(3,-32,-34,9.)
    for f in F: drive_(f)
    shoot([(0,(8,-37,2.3),(0,0,8.),28),(40,(7.5,-38,5),(0,0,7.5),27),(N,(6,-42,23),(0,12,6),25)],F,lambda f:.06,hand=.05); hud(F,'MILLIONS',.95,(0,1.75,-7),t_(14.42))
if NAME=='tar':                                          # bitumen mortar, close up (1 unit = 10 cm)
    sky(lo=(.80,.66,.48),hi=(.20,.36,.58),haze=0.,cloud=.9,sun=(-.60,-.35,.60)); hot_=paint('rb',(.50,.20,.075),.9,0,.5,(.24,.10,.04),snow=0,sc=1.2); rb2=paint('rb2',(.60,.30,.13),.9,0,.5,(.3,.14,.06),snow=0,sc=1.2); tar=Mat('tar'); n=tar.noise(tar.obj,2.,3); tar.set('Base Color',(.006,.0045,.004)); tar.set('Roughness',.07); tar.set('Coat Weight',.6); tar.set('Specular IOR Level',.7); tar.bump(n,.08,.05); b=B('rw')
    for r in range(6):
        for j in range(-5,6): x=(j+(r%2)*.5)*3.5; [b.box((hot_,rb2)[(j+r+k)%3==0],(x+.04*math.sin(j*7+r),k*3.1,-.46-r*1.02),(3.36,2.95,.86)) for k in (0,1,2)]
    b.box(tar.mat,(0,3.2,-3.9),(40,9.0,7.6)); b.done(.07); me=bpy.data.metaballs.new('mb'); me.resolution=.10; me.render_resolution=.065; me.threshold=.35; mo=bpy.data.objects.new('mb',me); C.objects.link(mo); me.materials.append(tar.mat); E_=[]; gq=random.Random(2); tp=t_(17.55)
    def el(co,r,ty='BALL'): e=me.elements.new(type=ty); e.co=co; e.radius=r; return e
    pool=[(el((0,0,0),.5),gq.uniform(-1.15,1.15),gq.uniform(-.85,.85),gq.uniform(.75,1.05),gq.uniform(0,24)) for _ in range(30)]; st=[(el((0,0,0),.3),i) for i in range(20)]; dr_=[(el((0,0,0),.3),gq.uniform(-1.5,1.5),gq.uniform(.7,2.0),gq.uniform(.20,.30)) for _ in range(8)]
    bead=[(el((0,0,0),.3),-1.72+i*.172,gq.uniform(.30,.44),gq.uniform(0,4)) for i in range(21)]
    ld=empty('ld'); cb=paint('cb',(.30,.13,.05),.35,.9,.4,(.05,.10,.08),snow=0,sc=2); b=B('ld',ld); b.dome(cb,(0,0,0),1.15,(1,1,-1),36,12); b.ring(cb,(0,0,0),(0,0,1),1.13,.07,40,8); b.cyl(tar.mat,(0,0,-.12),(0,0,-.10),1.06,seg=36); b.cyl(bark,(1.1,0,.05),(6,0,2.2),.14,.17,14); b.done(0)
    tb=empty('tb'); b=B('tbk',tb); b.box(hot_,(0,0,.43),(3.36,2.95,.86)); b.done(.07)
    for f in F:
        pr=smooth(tp-7,tp,f); sq=smooth(tp-1,tp+7,f); on=1-smooth(tp-16,tp-9,f)
        for e,x,y,r,t in pool: g=smooth(t,t+14,f); rr=r*g; e.co=(x*(.3+.7*g)*(1+.38*sq),y*(.3+.7*g)*(1+.36*sq),-.10-.12*sq+.10*g); e.radius=max(.02,rr*(1-.12*sq)); [e.keyframe_insert(k,frame=f) for k in ('co','radius')]
        for e,i in st: u=((i/20)+f*.055)%1; z=lerp(3.5,.1,u**1.3); e.co=(.06*math.sin(z*2+f*.3),.05*math.cos(z*1.7+f*.2),z); e.radius=max(.02,(.34-.11*u)*on*smooth(-6,0,f)); [e.keyframe_insert(k,frame=f) for k in ('co','radius')]
        for e,x,r,t in bead: g=smooth(tp-1+t*.5,tp+6+t,f); e.co=(x,-1.25-.30*g,-.02-.10*g); e.radius=max(.02,r*1.25*g); [e.keyframe_insert(k,frame=f) for k in ('co','radius')]
        for e,x,t,r in dr_: g=max(0,(f-tp-t*2)/20); e.co=(x,-1.60,-.10-min(.42,.5*g*t)); e.radius=max(.02,r*min(1,g*5)*1.25); [e.keyframe_insert(k,frame=f) for k in ('co','radius')]
        a=smooth(tp-20,tp-8,f); ld.location=(.95+a*6,0,3.9+a*2.5); ld.rotation_euler=(0,-.55+.55*a,0); key(ld,f,'location','rotation_euler'); v=(f-tp)/9; tb.location=(0,0,.12+(7*v*v if v<0 else 0)+(0 if v<0 else -.05*smooth(0,6,f-tp))); tb.location.z=min(tb.location.z,9); tb.rotation_euler=(.25*max(0,min(1,-v)),.18*max(0,min(1,-v)),0); key(tb,f,'location','rotation_euler')
    shoot([(0,(3.2,-9.6,4.6),(0,0,1.0),32),(40,(1.6,-8.4,3.6),(0,0,.7),32),(N,(-1.6,-7.6,2.5),(0,-.3,.15),32)],F,lambda f:.12*math.exp(-(f-tp)*.3) if f>=tp else 0,hand=.02)
if NAME=='road':
    sky(cyoff=1.2); m=Mat('asp'); n=m.noise(m.pos,38,3,.7); n2=m.noise(m.pos,.5,5); m.set('Base Color',m.mix(m.ss(n,.45,.75),(.010,.010,.011),(.05,.05,.05))); m.set('Roughness',m.m('ADD',.32,m.m('MULTIPLY',n2,.3))); m.bump(n,.7,.02); sm=paint('sm',(.66,.35,.13),.95,0,.5,(.44,.23,.09),snow=0,sc=.6); b=B('rd'); b.box(sm,(0,0,-.35),(1400,1400,.5)); b.box(m.mat,(0,240,-.05),(8.4,600,.16)); b.box(conc,(-4.5,240,-.02),(.5,600,.2)); b.box(conc,(4.5,240,-.02),(.5,600,.2)); ye=paint('ye',(.95,.55,.02),.5,0,.2,snow=0); [b.box(ye,(0,-20+i*6,.035),(.18,3,.012)) for i in range(60)]; [b.box(wht,(s*3.8,240,.035),(.14,600,.012)) for s in (-1,1)]; b.done(0)
    ro=empty('ro'); b=B('ro',ro)                         # tandem roller, drives to -y
    b.box(yel,(0,0,1.25),(1.9,3.,.9)); b.box(yel,(0,-.1,1.85),(1.7,1.6,.5)); b.box(steel,(0,0,.75),(1.3,2.4,.5)); [b.box(yel,(s*1.12,y,.95),(.12,.5,1.1)) for s in (-1,1) for y in (-1.95,1.95)]; [b.box(yel,(0,y,1.5),(2.36,.5,.16)) for y in (-1.95,1.95)]; [b.cyl(steel,(x,y,2.),(x,y,3.3),.05,seg=10) for x in (-.8,.8) for y in (-.8,.9)]; b.box(yel,(0,.05,3.34),(2.,2.2,.1)); [b.cyl(wht,(s*.6,-1.5,1.45),(s*.6,-1.56,1.45),.12,seg=16) for s in (-1,1)]; b.box(rub,(0,.5,2.2),(.6,.6,.12)); b.cyl(rub,(0,-.35,2.1),(0,-.2,2.5),.03); b.ring(rub,(0,-.2,2.5),(0,.5,1),.2,.025,24,6); b.done(.03); w_=worker((0,.45,1.45),-1.57); w_.parent=ro; DR=[]
    for y in (-1.95,1.95): e=empty('dr',(0,y,.62),ro); b=B('dr',e); drm=paint('drm',(.34,.34,.34),.25,.95,.5,(.02,.02,.02),snow=0,sc=3); b.cyl(drm,(-1.02,0,0),(1.02,0,0),.60,seg=64); [b.cyl(yel,(s*1.03,0,0),(s*1.045,0,0),.45,seg=6) for s in (-1,1)]; b.done(0); DR.append(e)
    [palm((s*gg.uniform(9,60),gg.uniform(20,160),-.1),gg.uniform(.9,1.5),gg.random()*6) for gg in [random.Random(4)] for s in (-1,1) for _ in range(16)]; [worker((x,y,0),a,i%2) for i,(x,y,a) in enumerate([(-5.4,6,0),(-5.6,9,.3),(5.5,12,3.1)])]; e,ws=truck((2.2,34,.03),-1.57,wht)
    for f in F:
        d=f/FPS*3.4; ro.location=(-1.7,9.5-d,.03); key(ro,f,'location')
        for e in DR: e.rotation_euler=(d/.6,0,0); key(e,f,'rotation_euler')
    for i in range(40): burst(puffm('stm',(.9,.9,.92),.5) if i==0 else PM['stm'],F,i*1.5-10,lambda q,i=i:(-1.7+q.uniform(-1,1),12-(i*1.5-10)/FPS*3.4,.2),1,lambda q:V((q.gauss(0,.3),.3,.9)),.25,1.1,1.3,q,.5)
    shoot([(0,(1.9,-3.4,.55),(-.9,9,1.2),26),(N,(.9,-4.6,1.1),(-1.0,6,1.2),26)],F,lambda f:.035,hand=.02)
if NAME=='cranes':                                       # the temple goes on: 300 feet
    sky(cyoff=.7); site(); T_,tp=full_tower(); cr=cranes3(); hit=t_(22.5); cb=empty('cb',(0,0,0)); b=B('cb',cb); [b.cyl(steel,(x*11,y*9.5,16),(0,0,42),.16,seg=6) for x in (-1,1) for y in (-1,1)]; b.box(red,(0,0,43),(3,2.4,3)); b.cyl(steel,(0,0,44),(0,0,160),.14,seg=6); cbo=b.done(0); road(5,-116,10,11.); road(4,-111.5,-10,-9.); crawler((37,-100,0),2.1,46,1.12,17,1.6); gq=random.Random(6); WW=[worker((x,y,z),gq.random()*6,1,1.7) for x,y,z in [(gq.uniform(-38,38),-36.5,51.3) for _ in range(9)]+[(37,gq.uniform(-30,30),51.3) for _ in range(6)]+[(gq.uniform(-22,22),-28,57.3) for _ in range(5)]]
    burst(dst,F,hit,lambda q:(q.uniform(-14,14),-13,Z0[6]+.5) if q.random()<.6 else (13,q.uniform(-12,12),Z0[6]+.5),34,lambda q:V((q.uniform(-10,14),q.uniform(-14,-2),q.uniform(1,4))),1.4,6,1.5,q,.9)
    for f in F:
        u=max(0,(hit-f)/hit); tp.location.z=Z0[6]+(36*u**1.3+(2 if f<hit else 0)*min(1,u*8) if f<hit else .3*math.exp(-(f-hit)*.5)*abs(math.sin((f-hit)*.9))); key(tp,f,'location'); cb.location=(0,0,tp.location.z+max(0,f-hit-8)*1.2); key(cb,f,'location'); slew(cr,f,150.); drive_(f)
        for i,w in enumerate(WW): w.location.z=(51.3 if i<15 else 57.3)+(.9*abs(math.sin(f*.33+i)) if f>hit else 0); key(w,f,'location')
    shoot([(0,(92,-132,150),(4,0,74),30),(hit,(84,-150,126),(8,0,64),29),(N,(100,-196,112),(17,-6,48),27)],F,lambda f:.05+(.9*math.exp(-(f-hit)*.35) if f>=hit else 0)); measure(57,-50,t_(22.75),14,tt=t_(22.95))
if NAME in ('heaven','burj','clouds','press','top7k'): NS=78
if NAME=='heaven':                                       # look up; the shaft starts to grow
    sky(cyoff=.7,cloud=.50); site(); T_=[tier(i,(clay,clay2)[i%2]) for i in range(6)]; e=empty('T',(0,0,Z0[6])); temple(e); SG=shaft(12); AL=[[x,*kids(x)] for x in SG]; cr=cranes3(); road(5,-116,10,11.); gq=random.Random(6); [worker((x,y,0),1.57+gq.uniform(-.4,.4),i%2) for i,(x,y) in enumerate([(7,-124),(5.5,-123),(-3,-121),(27,-122),(29,-121)])]
    t0=t_(27.12); up=[c for i in (3,4,5) for c in (T_[i][0]+T_[i][1])]+[e]; z0=[o.location.z for o in up]; n_=lambda f:max(0,(f-t0-5)/FPS*5.2)**1.25
    sun_=glow('sn',(1.,.72,.36),5.); ray=Mat('ray'); ray.set('Alpha',.0); gl=bpy.data.materials.new('gr'); gl.use_nodes=True; g=NT(gl.node_tree); gl.node_tree.nodes.remove(gl.node_tree.nodes['Principled BSDF']); tc=g.n('TexCoord').outputs['Object']; sx_=g.n('SeparateXYZ'); g.put(sx_.inputs[0],tc); em=g.n('Emission'); em.inputs[0].default_value=(1,.80,.50,1); tr=g.n('BsdfTransparent'); ms_=g.n('MixShader'); lw=g.n('LayerWeight'); lw.inputs[0].default_value=.5; ht=g.n('Value').outputs[0]; g.put(ms_.inputs[0],g.m('MULTIPLY',g.m('MULTIPLY',g.m('POWER',g.m('SUBTRACT',1.,lw.outputs['Facing']),2.),.6),g.m('MULTIPLY',g.ss(sx_.outputs[2],0.,.12),ht))); g.t.links.new(tr.outputs[0],ms_.inputs[1]); g.t.links.new(em.outputs[0],ms_.inputs[2]); g.t.links.new(ms_.outputs[0],g.t.nodes['Material Output'].inputs[0]); b=B('ry'); b.cyl(gl,(0,0,0),(0,0,1),1.,.72,40); ry=b.done(0)[0]; ry.location=(0,0,92); ry.scale=(30,30,4000); ry.visible_shadow=False
    for f in F:
        keyf(ht,f,smooth(t_(25.9),t_(26.6),f)*(1-smooth(t0-2,t0+6,f))); k=max(0,(f-t0)/FPS)
        for o,z in zip(up,z0):
            o.location.z=z+260*k*k+30*k; h=k>1.0; key(o,f,'location')
            for c in (o,*kids(o)): c.hide_render=h; c.keyframe_insert('hide_render',frame=f)
        stack(SG,AL,f,min(12,n_(f)),60); slew(cr,f); drive_(f)
    shoot([(0,(20,-140,2.4),(3,-50,40),24),(t_(26.3),(18,-136,2.6),(1,-20,98),21),(t0,(18,-138,4),(1,-20,104),21),(N,(40,-178,60),(0,0,150),21)],F,lambda f:.03+(.7 if f>t0 else 0)*min(1,(f-t0)/10))
if NAME=='burj':
    sky(**dict(SKYHI,lo=(.42,.66,.92),hi=(.012,.075,.38),cloud=.9,haze=.00007)); site(); [tier(i,(clay,clay2)[i%2]) for i in range(3)]; SG=shaft(44); AL=[[x,*kids(x)] for x in SG]; ring=topcranes(); burj((215,70,0)); clouds(1420,150,200,2300)
    zt=lambda f:lerp(430,828,smooth(0,t_(31.0),f)) if f<t_(31.0) else 828+430*((f-t_(31.0))/(N-t_(31.0)))**1.3
    for f in F: n=(zt(f)-Z0[3])/SH_; stack(SG,AL,f,n); ring.location.z=Z0[3]+max(0,n-1)*SH_+SH_; key(ring,f,'location')
    shoot([(0,(70,-640,120),(105,0,400),23),(t_(30.6),(20,-760,560),(112,0,560),23),(t_(32.4),(10,-780,760),(112,0,610),23),(N,(-10,-700,1010),(100,0,860),23)],F,lambda f:.3)
    A=arrow('ar',cy,5,13,26); A[0].location=(215,-60,0); tx,_=label('2,717 FEET',62)
    for f in F:
        u=smooth(t_(28.75),t_(29.9),f); arrow_len(A,f,828*u); S.frame_set(f); s=pop(f,t_(29.55)); tx.scale=(s,)*3; tx.location=(150,-180,700); key(tx,f,'scale','location'); face(tx,f)
    tk,_=label('BURJ KHALIFA',46,(1.,1.,1.),.9)
    for f in F: S.frame_set(f); s=pop(f,t_(31.35)); tk.scale=(s,)*3; tk.location=(165,-180,632); key(tk,f,'scale','location'); face(tk,f)
if NAME in ('clouds','top7k'):
    sky(**SKYHI); site(); [tier(i,(clay,clay2)[i%2]) for i in range(3)]; SG=shaft(69); AL=[[x,*kids(x)] for x in SG]; ring=topcranes(); clouds()
    top=(lambda f:lerp(31,52,f/N)) if NAME=='clouds' else (lambda f:lerp(62,69,smooth(0,t_(41.95),f)))
    for f in F: n=top(f); stack(SG,AL,f,n); ring.location.z=Z0[3]+max(0,n-1)*SH_+SH_; key(ring,f,'location')
    zt=lambda f:Z0[3]+top(f)*SH_
    if NAME=='clouds': shoot([(f,(205-f*.6,-250,zt(f)+75),(-4,0,zt(f)-60),24) for f in range(-3,N+4,3)],F,lambda f:.5*smooth(2,14,f)*(1-smooth(34,N,f)))
    else:
        shoot([(0,(215,-235,zt(0)+60),(-4,0,zt(0)-50),25),(t_(42.),(150,-330,zt(99)+70),(-4,0,zt(99)-75),25),(N,(110,-350,zt(99)+60),(-4,0,zt(99)-80),25)],F,hand=.4); hud(F,'7,000 FEET',.82,(0,-.95,-7),t_(41.95))
if NAME in ('press','hot'):                              # the lowest bricks (close-up wall)
    sky(haze=.0004 if NAME=='hot' else .0009); BW,BH=.62,.27; m=Mat('hot'); oi=m.n('ObjectInfo'); n=m.noise(m.obj,7,6,.7); n2=m.noise(m.pos,1.1,3); c=m.mix(oi.outputs['Random'],(.46,.19,.07),(.32,.11,.04)); c=m.mix(m.m('MULTIPLY',n,.6),c,(.17,.08,.04)); m.set('Base Color',c); m.set('Roughness',.88); m.bump(n,.6,.03); heat=m.n('Value').outputs[0]; s=m.n('SeparateXYZ'); m.put(s.inputs[0],m.pos); r2=m.m('ADD',m.m('MULTIPLY',m.m('POWER',m.m('ABSOLUTE',s.outputs[0]),2.),.10),m.m('MULTIPLY',m.m('POWER',m.m('SUBTRACT',s.outputs[2],1.9),2.),.075)); k=m.m('MULTIPLY',m.m('EXPONENT',m.m('MULTIPLY',r2,-1.)),m.m('MULTIPLY',heat,m.m('ADD',.35,m.m('MULTIPLY',n2,1.2)))); m.set('Emission Color',(1.,.010,.0)); m.set('Emission Strength',m.m('MULTIPLY',k,.24))
    b=B('br'); b.box(m.mat,(0,0,0),(BW-.035,.5,BH-.03)); bm=b.done(.018); md=bm[0]; dg=bpy.context.evaluated_depsgraph_get(); BM=bpy.data.meshes.new_from_object(md.evaluated_get(dg)); bpy.data.objects.remove(md)
    mo=paint('mort',(.27,.18,.12),.95,0,.5,snow=0,sc=3); core=Mat('core'); n=core.noise(core.pos,2.2,6,.7); core.set('Base Color',(.05,.02,.012)); core.set('Emission Color',(1.,.10,.015)); core.set('Emission Strength',core.m('MULTIPLY',core.ss(n,.48,.62),2.2)); b=B('bk'); b.box(core.mat,(0,.75,6),(16,.1,14)); b.done(0); BR=[]; TB_=t_(45.3)
    for r in range(-1,38):
        for j in range(-12,13):
            x=(j+(r%2)*.5)*BW; z=(r+.5)*BH; o=bpy.data.objects.new('b',BM); C.objects.link(o); d=math.hypot(x*1.0,(z-1.9)*.8); v=V((x*q.uniform(1.5,3.2)+q.gauss(0,1.),-q.uniform(5,13)*math.exp(-d*.25),q.uniform(.5,5.5)+(z-1.9)*.7)); fly=d<2.25+q.uniform(-.3,.35); late=not fly and d<4.6+q.uniform(-.6,.6); t0=TB_+d*1.5+q.uniform(-.5,1.5) if fly else TB_+12+(d-2)*5+q.uniform(0,9)+z*1.0 if late else 999
            if late: v=V((q.gauss(0,.8),-q.uniform(.8,3.5),q.uniform(-1,.6)))
            BR.append((o,x,z,d,v,t0,V((q.gauss(0,5),q.gauss(0,5),q.gauss(0,5))),q.random())); o.location=(x,0,z)
    b=B('mo'); b.box(mo,(0,.20,6),(16,.42,14)); mw=b.done(0)[0]; gd=B('gd'); sm=paint('sm',(.62,.34,.14),.95,0,.5,(.40,.21,.09),snow=0,sc=.8); gd.box(sm,(0,-20,-.3),(80,60,.6)); gd.done(0)
    for i in range(70): r_=q.uniform(.03,.11); o=bpy.data.objects.new('b',BM); C.objects.link(o); o.location=(q.uniform(-4,4),q.uniform(-4,-.4),r_); o.scale=(r_*3,r_*3,r_*3); o.rotation_euler=(q.random()*6,q.random()*6,q.random()*6)
if NAME=='hot':
    for f in F:
        keyf(heat,f,lerp(.0,1.6,smooth(4,TB_+2,f))); sink=.45*smooth(TB_-3,TB_+16,f); mw.hide_render=f>=TB_; mw.keyframe_insert('hide_render',frame=f)
        for o,x,z,d,v,t0,w,r in BR:
            a=(f-t0)/FPS; st=smooth(8,TB_+2,f)*math.exp(-d*.55); jt=st*.045*noise.noise(V((f*.9,x*3,z*3)))
            if a>0: o.location=(x+v.x*a,v.y*a,z+v.z*a-.5*G9*a*a); o.location.z=max(.12,o.location.z); o.rotation_euler=w*min(a,1.1)
            else: bu=st*(.10+.22*r); o.location=(x+jt,-bu,z-sink*(1 if z>1.9 else .2)+jt); o.rotation_euler=(st*(r-.5)*.25,st*(((r*7)%1)-.5)*.25,0)
            key(o,f,'location','rotation_euler')
    burst(dst,F,TB_,lambda q:(q.gauss(0,1.1),-.2,1.9+q.gauss(0,1.1)),46,lambda q:V((q.gauss(0,3.4),q.uniform(-9,-2),q.gauss(.8,2.4))),.25,1.5,1.3,q,.6); [burst(dst,F,TB_-d_,(x,-.2,z),5,lambda q:V((q.gauss(0,.6),-1.6,-.6)),.05,.4,.9,q,.6) for d_,x,z in ((30,.6,2.6),(24,-.9,1.7),(17,.2,1.2),(11,1.1,2.2),(6,-.5,3.))]; burst(dst,F,TB_+14,lambda q:(q.uniform(-3.5,3.5),-.5,q.uniform(.3,4)),30,lambda q:V((q.gauss(0,1.5),q.uniform(-4,-1),q.gauss(.3,1.))),.4,1.7,1.6,q,.45)
    shoot([(0,(1.5,-8.8,1.1),(-.1,0,3.3),27),(TB_-1,(.6,-5.9,1.5),(0,0,2.35),27),(N,(-.9,-7.9,1.9),(0,0,2.4),26)],F,lambda f:.02+.10*smooth(8,TB_,f)+(.35*math.exp(-(f-TB_)*.10) if f>=TB_ else 0),.03)
if NAME=='press':                                        # one brick carries everything above it
    keyf(heat,0,0.); cl2=puffm('cl',(.93,.94,.96),1.7,.10,.42,1.1); b=B('up'); WT=clay; b.box(WT,(0,3.2,1010),(40,6,2000)); [b.box(clay2 if (k//4)%2 else clay,(0,-.02,9.5+k*9),(40,.3,.5)) for k in range(160)]; [b.box(clay,(-18+i*4.,-.3,1010),(1.7,.9,2000)) for i in range(10)]; b.done(0); gq=random.Random(7)
    for i in range(0): o=puff(cl2,gq); s=gq.uniform(45,95); o.location=(gq.choice((-1,1))*gq.uniform(20,300),gq.uniform(-330,40),gq.uniform(700,900)); o.scale=(s,s,s*.6); o.visible_shadow=False
    HB=[x for x in BR if abs(x[1])<.35 and 1.2<x[2]<1.5][0][0]; hm=glow('hb',(1.,.30,.02),.9); hb=bpy.data.objects.new('hb',HB.data.copy()); hb.data.materials[0]=hm; C.objects.link(hb); bx_,bz_=HB.location.x,HB.location.z; AR=[]
    for i in range(7):
        for j in (-1,0,1):
            if i<1 and j: continue
            e=empty('dn',(0,0,0)); b=B('dn',e); k=.5+.28*i; b.cyl(rd,(0,0,.5*k),(0,0,1.25*k),.11*k,seg=18); b.cyl(rd,(0,0,0),(0,0,.52*k),.01,.28*k,24); b.done(0); AR.append((e,i,j,k))
    for f in F:
        pulse=.5+.5*math.sin(f*.45); hb.location=(bx_,-.10*smooth(0,8,f),bz_-.02*pulse); hb.scale=(1.01+.03*pulse,1.02,1.0-.06*pulse); key(hb,f,'location','scale'); HB.hide_render=True; HB.keyframe_insert('hide_render',frame=f)
        for e,i,j,k in AR: ph=((f/FPS*1.25+i*.37)%1); g=smooth(10+i*3,16+i*3,f); e.location=(bx_+j*(.9+.42*i),-.55-.10*i,bz_+.30+i*(1.15+.35*i)+.5*(1-ph)*(1+.4*i)); s=max(.001,g*(.65+.35*math.sin(ph*3.14))); e.scale=(s,s,s); key(e,f,'location','scale')
    shoot([(0,(1.6,-9.,30.),(0,0,16.),24),(16,(.9,-3.3,1.5),(bx_,0,bz_+.15),27),(34,(.8,-3.3,1.2),(bx_,0,bz_+.35),27),(74,(.9,-5.4,.8),(.1,.4,9.),21),(N,(1.,-6.,.9),(.1,1.6,15.),19)],F,lambda f:.05*smooth(20,60,f),hand=.02,mono=True)
if NAME=='fall':
    sky(cyoff=.7); site(); TT=[tier(i,(clay,clay2)[i%2]) for i in range(3)]; piv=empty('pv',(0,0,Z0[2])); SG=shaft(40,piv); J=0
    for e in SG: e.location.z=e['z']-Z0[2]
    P=[]
    for i,(ch,fl) in enumerate(TT):
        for o in ch:
            d=V((o.location.x,o.location.y,0)).normalized(); P.append((o,o.location.copy(),d*q.uniform(14,40)+V((q.gauss(0,5),q.gauss(0,5),q.uniform(4,20))),(0,2,-2)[i]+q.uniform(0,9)+(6 if i==0 else 0),V((q.gauss(0,1),q.gauss(0,1),q.gauss(0,.6))),o.rotation_euler.z))
    def ringburst(f0,rr,z,n,k,u,r0,r1,life,al):
        for i in range(n): a=q.random()*6.283; w=rr*q.uniform(.85,1.1); p=(w*math.cos(a),w*math.sin(a),z*q.uniform(.3,1.2)); burst(dst,F,f0+q.uniform(0,4),p,1,lambda q,p=p:V((p[0],p[1],0)).normalized()*k*q.uniform(.6,1.3)+V((0,0,u*q.uniform(.4,1.4))),r0,r1,life,q,al)
    ringburst(-3,36,48,60,46,16,5,22,2.6,1.); ringburst(1,46,24,70,62,14,5,26,2.8,1.); ringburst(6,52,6,80,78,9,6,30,3.,1.); ringburst(18,50,30,50,70,22,8,34,2.6,1.)
    crawler((37,-100,0),2.1,46,1.12,17,1.6); crawler((-58,-96,0),1.0,52,1.15,17,1.6); road(4,-116,20,15.); road(4,-111.5,-6,17.); RW=[(worker((x,y,0),-1.4,i%2),x,y) for i,(x,y) in enumerate([(26,-140),(29,-143),(12,-138),(-6,-141),(33,-137)])]
    for f in F:
        a=max(0,(f+4)/FPS); piv.location=(0,0,Z0[2]-.5*40*a*a); piv.rotation_euler=(-.035*a*a,.05*a*a,0); key(piv,f,'location','rotation_euler'); drive_(f)
        for w,x,y in RW: w.location=(x+1.2*a,y-6.5*a,.12*abs(math.sin(f*.7+x))); key(w,f,'location')
        for o,p,v,t0,w,rz in P: a=max(0,(f-t0)/FPS); o.location=p+v*a-V((0,0,.5*16*a*a)); o.location.z=max(-6,o.location.z); o.rotation_euler=(w.x*a,w.y*a,rz+w.z*a); key(o,f,'location','rotation_euler')
    shoot([(0,(26,-178,5),(0,0,96),20),(22,(30,-210,8),(0,0,104),20),(N,(38,-262,16),(0,0,92),20)],F,lambda f:.9+1.1*math.exp(-f*.12))
if NAME=='ruin':
    sky(cyoff=.7,haze=.0007,hc=(.80,.62,.42)); ground(); gq=random.Random(12); ms=[chunk(9,h,m_) for h,m_ in ((18,clay),(10,clay2),(6,clay),(27,clay2))]; b=B('bb'); b.box(clay,(0,0,0),(2.4,1.2,.8)); bb=meshes(b)
    HGT=lambda r:38*max(0,1-r/92)**1.25
    me=bpy.data.meshes.new('hp'); nr,na=26,90; v=[((rr:=92*j/(nr-1))*math.cos(a:=i/na*6.283),rr*math.sin(a),HGT(rr)*.92+3*noise.noise(V((rr*.07*math.cos(a),rr*.07*math.sin(a),3)))-(1 if j==nr-1 else 0)) for j in range(nr) for i in range(na)]; me.from_pydata(v,[],[(j*na+i,(j+1)*na+i,(j+1)*na+(i+1)%na,j*na+(i+1)%na) for j in range(nr-1) for i in range(na)]); me.materials.append(paint('rbl',(.46,.24,.11),.95,0,.6,(.22,.11,.05),snow=0,sc=.25)); C.objects.link(bpy.data.objects.new('hp',me))
    for i in range(170): r=90*gq.random()**.6; a=gq.random()*6.283; o=inst(ms[gq.randint(0,3)],(r*math.cos(a),r*math.sin(a),HGT(r)-3),0); o.rotation_euler=(gq.gauss(0,1.1),gq.gauss(0,.8),gq.random()*6)
    for i in range(1500): r=112*gq.random()**.55; a=gq.random()*6.283; o=inst(bb,(r*math.cos(a),r*math.sin(a),HGT(r)+.4),0); o.rotation_euler=(gq.gauss(0,.6),gq.gauss(0,.6),gq.random()*6); s=gq.uniform(.5,1.5); o.scale=(s,s,s)
    o=crawler((52,-72,1),2.1,46,.35,8,1.2); o.rotation_euler=(.5,.25,2.1); e,_=truck((-34,-96,.6),.5,red); e.rotation_euler=(1.45,0,.5)
    for i in range(44): burst(dst,F,-gq.uniform(20,60),(gq.uniform(-90,90),gq.uniform(-105,-20),gq.uniform(4,45)),1,lambda q:V((q.gauss(0,3),-3,2)),16,30,6,q,.15,0,.1)
    W=[worker((1.1,-158.5,0),1.57,0),worker((-.35,-159.3,0),1.45,1),worker((3.,-150,0),1.7,0),worker((-4,-146,0),1.5,0)]; shoot([(0,(.9,-164.6,1.85),(.6,-100,9.5),30),(N,(.5,-163.6,1.95),(.5,-100,10.5),30)],F,hand=.03)
    hud(F,'?',1.5,(0,1.55,-7),t_(49.15),col=(1.,.42,.03),k=1.5)
if NAME=='taper':                                        # a wide-bottomed tower; 1 unit = 1 m, 3.4 km tall
    sky(**dict(SKYHI,lo=(.46,.68,.93),hi=(.010,.06,.33),haze=.00004,cloud=.9)); ground(); NT_=30; H_=[lerp(150,80,i/NT_) for i in range(NT_)]; zz=[sum(H_[:i]) for i in range(NT_+1)]; hw=lambda z:640*math.exp(-z/1350)+8-20*z/zz[-1]; TT=[]; pc=random.Random(3)
    bq=[brick(f'bq{i}',c1,c2,(.30,.19,.11),30,11,bumpk=.3) for i,(c1,c2) in enumerate((((.52,.225,.082),(.40,.15,.05)),((.62,.33,.145),(.50,.24,.095))))]
    for i in range(NT_):
        w=hw(zz[i]); h=H_[i]; e=empty('mt',(0,0,zz[i])); b=B('mt',e); m_=bq[i%2]; b.box(m_,(0,0,h/2),(2*w,2*w,h)); n=max(5,int(w/11)); s_=2*w/n
        for s in range(4):
            a=s*math.pi/2; c_,sn=math.cos(a),math.sin(a)
            for j in range(n): x=-w+s_*(j+.5); b.box(m_,(x*c_+(w+2)*sn,x*sn-(w+2)*c_,h/2-4),(s_*.45,8,h-8),(0,0,a))
            b.box(trim,((w+2)*sn,-(w+2)*c_,h-3),(2*w+12,12,6),(0,0,a))
        b.done(0); TT.append(e)
    b=B('stp'); [b.box(trim,(0,-hw(0)-420+(i+.5)*8.4,i*1.5),(46,8.4,3*i+1)) for i in range(50)]; b.done(0); clouds(1500,420,330,5200,lambda x,y:y<(-60 if abs(x)<1500 else -900),1.3)
    for i in range(300): x,y=pc.uniform(-2400,2400),pc.uniform(-1500,-700); palm((x,y,gz(x,y)),pc.uniform(1.5,3),pc.random()*6)
    for f in F:
        for i,e in enumerate(TT):
            t0=i*1.75; u=smooth(t0,t0+9,f); e.location.z=zz[i]-(H_[i]+30)*(1-u) if i else -H_[0]*(1-u); e.hide_render=u<=0; key(e,f,'location'); [(setattr(c,'hide_render',u<=0),c.keyframe_insert('hide_render',frame=f)) for c in e.children]
    ringn=[burst(dst,F,i*1.75,lambda q,w=hw(zz[i]),z=zz[i]:(q.uniform(-w,w),-w-12,z+8),9,lambda q:V((q.gauss(0,20),-50,16)),18,60,1.2,q,.7) for i in range(18)]
    shoot([(0,(900,-2600,90),(60,0,420),24),(t_(51.9),(700,-3300,520),(40,0,820),24),(N,(260,-4200,1750),(0,0,1600),24)],F,hand=1.2)
    for t,w,z,y,txt,pos in ((t_(51.),hw(0),60,-hw(0)-460,'WIDE',None),(t_(52.55),hw(zz[-2])+60,zz[-1]-60,-120,'NARROW',None)):
        big=w*.07+6; A=arrow('wa',cy,big*.5,big*1.25,big*2.2); e=A[0]; e.rotation_euler=(0,1.5708,0); tx,_=label(txt,300)
        for f in F:
            u=smooth(t,t+10,f); L=max(2.05*big*2.2,2*w*u); e.location=(-L/2,y,z); key(e,f,'location'); arrow_len(A,f,L)
            for o in [*A[1],*[c for h in A[2] for c in h.children]]: o.hide_render=f<t; o.keyframe_insert('hide_render',frame=f)
            S.frame_set(f); s=pop(f,t+4); tx.location=(0,y-200,z+360) if txt=='WIDE' else (770,y-200,z-330); tx.scale=(s,)*3; key(tx,f,'scale','location'); face(tx,f)
if NAME=='oxygen':
    sky(lo=(.30,.55,.95),hi=(.0015,.006,.05),cloud=.97,sun=(-.45,-.62,.42),haze=.00003,hc=(.50,.68,.95)); b=B('sm'); cl3=puffm('cl',(.93,.94,.96),1.7,.10,.42,1.1); g=random.Random(3); fr=relief('frost',(.52,.24,.10),(.72,.52,.38),(.85,.88,.92),1.2)
    b.box(clay,(0,-1.,-20),(9,7.2,39.6)); [b.box((clay,clay2)[(i+j)%2],(-4.05+i*.9+(j%2)*.0,-4.28+j*.45,-.12),(.86,.41,.24)) for i in range(10) for j in range(15)]; [b.box((clay,clay2)[(i+k)%2],(-4.05+i*.9+(k%2)*.45,s*2.25,.14+k*.27),(.86,.42,.25)) for s in (1,) for k in range(2) for i in range(9)]; [b.box((clay,clay2)[(i+k)%2],(4.25,-3.6+i*.9+(k%2)*.45,.14+k*.27),(.42,.86,.25)) for k in range(2) for i in range(6)]; pallet(b,-2.3,1.2,0,clay,.5); b.done(.02)
    b=B('gr'); cu=relief('far',(.55,.33,.16),(.66,.44,.25),(.35,.22,.13),.0006); b.cyl(cu,(0,0,-3600),(0,0,-3590),60000,seg=90); b.done(0)
    for i in range(330): a=g.uniform(.1,3.05); r=260+9000*g.random()**1.5; o=puff(cl3,g); s=lerp(90,620,min(1,r/7000))*g.uniform(.6,1.3); o.location=(r*math.cos(a),r*math.sin(a),-330+g.gauss(0,40)-r*.075); o.scale=(s*1.3,s*1.3,s*.5); o.rotation_euler=(0,0,g.random()*6); o.visible_shadow=False
    c1,A1=climber(); c2,A2=climber(); c1.location=(-.15,-1.5,0); c2.location=(1.5,1.1,0); bk=empty('bk'); b=B('bkk',bk); b.box(clay2,(0,0,0),(.30,.62,.2)); b.done(.02); gs=puffm('gs',(.95,.97,1.),.55,.2,.6,1.6); tf=t_(57.7)
    gg=empty('gg'); b=B('gg',gg); b.cyl(wht,(0,0,0),(0,0,.06),.5,seg=48); b.ring(steel,(0,0,.03),(0,0,1),.5,.05,48,10); gr=glow('ggr',(.05,.8,.1),.8); [b.box(rd if i<4 else yel if i<7 else gr,(.38*math.cos(a),.38*math.sin(a),.07),(.05,.11,.02),(0,0,a)) for i in range(13) for a in [3.14+.5-(i+.5)/13*(3.14+1.)+3.14*0+1.0*0]]; b.done(0); nd=empty('nd',(0,0,.09),gg); b=B('nd',nd); b.box(red,(.15,0,0),(.36,.035,.02)); b.cyl(rub,(0,0,-.01),(0,0,.03),.05,seg=18); b.done(0); ot,_=label('O2',.20,(.0,.012,.05),.3); ot.parent=gg; ot.location=(0,-.2,.08)
    for f in F:
        br=math.sin(f*.28); wb=smooth(t_(55.6),t_(56.8),f); fl=smooth(tf,tf+10,f); sway=.05*br+.13*wb*math.sin(f*.17)
        c1.rotation_euler=(sway,.10*wb+.06*br*wb+.20*fl,-1.45); key(c1,f,'rotation_euler'); c2.rotation_euler=(.04*math.sin(f*.2+1),.22+.05*math.sin(f*.28+1),-2.2); key(c2,f,'rotation_euler')
        h=1-fl; (p0,e0),(p1,e1)=A1; p0.rotation_euler=(.06,lerp(-.15,-1.05,h)+.05*br,0); e0.rotation_euler=(0,lerp(-.3,-.75,h),0); p1.rotation_euler=(-.06,lerp(-.15,-1.05,h)+.05*br,0); e1.rotation_euler=(0,lerp(-.3,-.75,h),0); [key(x,f,'rotation_euler') for x in (p0,e0,p1,e1)]
        (p0,e0),(p1,e1)=A2; p0.rotation_euler=(0,-.55,0); e0.rotation_euler=(0,-.5,0); p1.rotation_euler=(0,-.55,0); e1.rotation_euler=(0,-.5,0); [key(x,f,'rotation_euler') for x in (p0,e0,p1,e1)]
    shoot([(0,(1.9,-5.7,2.5),(.45,0,1.0),30),(t_(56.3),(.6,-4.3,2.15),(.12,0,1.30),31),(N,(-.9,-4.7,2.3),(.12,0,1.12),30)],F,hand=.03)
    for f in F:
        S.frame_set(f); a=max(0,(f-tf)/FPS); pos=(A1[0][1].matrix_world@V((0,0,-.38))+A1[1][1].matrix_world@V((0,0,-.38)))/2+V((0,-.06,.0)); 
        if a>0: S.frame_set(int(tf)); p0=(A1[0][1].matrix_world@V((0,0,-.38))+A1[1][1].matrix_world@V((0,0,-.38)))/2; S.frame_set(f); pos=p0+V((0,-.9*a,-.5*G9*a*a)); pos.z=max(.1,pos.z)
        bk.location=pos; bk.rotation_euler=(2.2*min(a,.5),0,1.45+1.5708*0+.3*min(a,.5)); key(bk,f,'location','rotation_euler')
        s=pop(f,t_(55.7)); gg.location=cam.matrix_world@V((1.02,1.45,-4.6)); gg.scale=(s*.72,)*3; key(gg,f,'location','scale'); face(gg,f); nd.rotation_euler=(0,0,lerp(.35,3.3,smooth(t_(55.8),t_(57.9),f))+.05*math.sin(f*1.3)); key(nd,f,'rotation_euler')
    for i in range(5): t=i*22-4; S.frame_set(max(F[0],0)); p=c1.matrix_world@V((.27,0,1.58)); burst(gs,F,t,p,5,lambda q:V((.9+q.gauss(0,.12),-.9,-.35)),.02,.13,.55,q,.22,0,.8)
print('SHOT',NAME,N,'objects',len(bpy.data.objects),flush=True)
render(W_,LIST,OUT,BASE)
