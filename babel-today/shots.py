# python shots.py <width> <first> <last> [step]   (one shot per process; frames already done are skipped)
from kit import *
W_=int(sys.argv[1]); a0,a1=int(sys.argv[2]),int(sys.argv[3]); OUT=os.environ.get('OUT','frames'); os.makedirs(OUT,exist_ok=True)
CUT=[0,64,118,178,213,240]; sh=max(i for i in range(5) if a0>=CUT[i]); LIST=[f for f in range(a0,min(a1,CUT[sh+1]-1)+1,int(sys.argv[4]) if len(sys.argv)>4 else 1) if not os.path.exists(f'{OUT}/{f:04d}.jpg')]
if not LIST: sys.exit()
F=sorted({f+d for f in LIST for d in (-1,0,1)}); q=random.Random(sh+1); G9=9.81
def key(o,f,*ps): [o.keyframe_insert(p,frame=f) for p in ps]
def site(cranes=True):                                   # everything around the tower
    ground(); stairs(); [palm((x,y,gz(x,y)-.1),q.uniform(1.1,1.9),q.random()*6) for x,y in [(q.uniform(-420,420),q.uniform(128,146)) for _ in range(70)]+[(q.uniform(-420,420),q.uniform(338,420)) for _ in range(70)]+[(s*q.uniform(105,240),q.uniform(-20,120)) for s in (-1,1) for _ in range(14)]]
    b=B('yard')
    for i in range(16): x,y=q.choice((-1,1))*q.uniform(62,98),q.uniform(-95,30); [pallet(b,x+j*3.2,y+k*3.2,.0+l*2.3,(clay,clay2)[(i+j)%2],1.) for j in range(4) for k in range(2) for l in range(q.randint(1,2))]
    for i in range(9): x,y=q.choice((-1,1))*q.uniform(58,100),q.uniform(-110,-60); b.box((red,yel,wht,steel)[i%4],(x,y,1.35),(6.1,2.45,2.6),(0,0,q.choice((0,1.57,.2))))
    b.done(0)
TR=[]
def road(n,y,x0,sp,z=0.):
    for i in range(n): e,w=truck((x0+i*q.uniform(17,24)*(1 if sp<0 else -1),y+q.uniform(-.4,.4),z),0 if sp>0 else math.pi,(red,yel,wht)[i%3]); TR.append((e,w,e.location.x,sp))
def drive_(f):
    for e,w,x,sp in TR:
        e.location.x=x+sp*f/FPS; key(e,f,'location')
        for k in w: k.rotation_euler=(0,abs(sp)*f/FPS/.55,0); key(k,f,'rotation_euler')
def drop(o,f,t0,h=60,d=9):                               # piece slams down, tiny bounce; arrives at frame t0
    z=o['z']; u=(f-t0)/d; o.location.z=z+(h*(u*u) if u<0 else .35*math.exp(-(f-t0)*.5)*abs(math.sin((f-t0)*.9))); 
    if u<-1: o.location.z=z+h
    o.hide_render=u<-1; key(o,f,'location','hide_render'); [(setattr(c,'hide_render',u<-1),c.keyframe_insert('hide_render',frame=f)) for c in o.children]
dst=puffm('dst',(.70,.46,.25),.8); sand=puffm('sandp',(.74,.45,.20),.55)
if sh==0:                                                # tiers slam into place
    sky(cyoff=.7); site(); parts=[]
    for i in range(6):
        ch,fl=tier(i,(clay,clay2)[i%2]); t=-99 if i<1 else 2+(i-1)*9.5
        for j,o in enumerate(ch): o['z']=o.location.z; parts.append((o,t+(j%max(1,len(ch)//4))*.7+q.uniform(0,1.2)+(j//max(1,len(ch)//4))*.4))
        for o in fl: o['z']=o.location.z; parts.append((o,t+5))
        if i: h=TIER[i][0]/2; burst(dst,F,t+3,lambda q,h=h,z=Z0[i]:(q.uniform(-h,h),-h-1.5,z+.6) if q.random()<.6 else (h+1.5,q.uniform(-h,h),z+.6),26,lambda q:V((q.uniform(-7,7),q.uniform(-16,-3),q.uniform(1,5))),1.4,6.5,1.5,q,.85)
    e=empty('T',(0,0,Z0[6])); e['z']=e.location.z; temple(e); parts.append((e,55))
    burst(dst,F,55,lambda q:(q.uniform(-14,14),-17,Z0[6]+.5),16,lambda q:V((q.uniform(-10,10),q.uniform(-12,-3),q.uniform(1,4))),1.4,6,1.4,q,.8)
    cr=[(towercrane((-60,34,0),128,rz=0,mat=yel,drop=26,reach=40),.2,-1.1),(towercrane((62,44,0),142,rz=0,mat=red,drop=34,reach=44),3.4,.9),(towercrane((-66,-62,0),112,rz=0,mat=yel,drop=30,reach=46),.9,.9)]
    crawler((37,-100,0),2.1,46,1.12,17,1.6); crawler((70,-52,0),2.7,60,1.2,16,1.6); road(4,-116,2,11.); road(4,-111.5,8,-9.); [worker((x,y,0),q.random()*6,i%2) for i,(x,y) in enumerate([(13,-121.5),(15,-122.4),(24,-108),(26,-107),(20,-120.6),(-13,-108),(-15,-107),(30,-106)])]
    burst(sand,F,-20,lambda q:(q.uniform(-20,40),-115,.4),0,lambda q:V((0,0,1)),1,2,2,q)
    for f in F:
        [drop(o,f,t,70) for o,t in parts]; drive_(f)
        for c_,a,sp in cr: c_.rotation_euler=(0,0,a+sp*f/64); key(c_,f,'rotation_euler')
    shoot([(0,(21,-150,2.6),(3,-60,24),25),(34,(36,-160,16),(2,-40,34),25),(64,(56,-176,46),(1,-10,45),27)],F,lambda f:.05+.5*max([math.exp(-(f-t)*.5) if f>=t else 0 for t in (4,13.5,23,32.5,42,55)]))
if sh in (1,2,4):
    sky(cyoff=.7) if sh!=2 else sky(lo=(.36,.60,.92),hi=(.008,.045,.26),cloud=.80,haze=.00009,hc=(.45,.62,.86)); site()
if sh==1:                                                # 300 feet
    for i in range(6): tier(i,(clay,clay2)[i%2])
    temple(empty('T',(0,0,Z0[6]))); cr=[(towercrane((-60,34,0),128,mat=yel,drop=26,reach=40),1.3,.5),(towercrane((66,58,0),142,mat=red,drop=34,reach=44),2.6,.6),(towercrane((-66,-62,0),112,mat=yel,drop=30,reach=46),2.4,-.5)]
    crawler((37,-100,0),2.1,46,1.12,17,1.6); road(5,-116,20,11.); road(4,-111.5,-20,-9.)
    X,Y=57,-50; cy=glow('cy',(.0,.36,1.),1.5); b=B('ar',empty('ar',(X,Y,0))); b.box(cy,(0,0,.5),(1.7,1.7,1.)); bar=b.done(0); hd_=[]
    for s in (1,-1): e=empty('h',(X,Y,0)); b=B('h',e); b.cyl(cy,(0,0,-s*6.5),(0,0,0),3.6,.05,24); b.done(0); hd_.append(e)
    tx,_=label('300 FEET',12.); tx.location=(X-27,Y-32,58)
    for f in F:
        for c_,a,sp in cr: c_.rotation_euler=(0,0,a+sp*(f-64)/54); key(c_,f,'rotation_euler')
        drive_(f); u=smooth(66,84,f); H=max(14,91*u*(1+.05*math.sin(min(1,max(0,(f-80)/12))*3.14))); hd_[0].location=(X,Y,H); hd_[1].location=(X,Y,0); hd_[1].location.z=0; key(hd_[0],f,'location')
        for o in bar: o.scale=(1,1,H-12); o.location=(0,0,6); key(o,f,'scale','location')
    shoot([(64,(96,-200,40),(20,-10,42),25),(90,(76,-200,58),(21,-10,46),25.5),(117,(50,-196,74),(17,-8,49),26)],F)
    for f in F: S.frame_set(f); s=smooth(76,84,f)*(1+.18*math.sin(min(1,max(0,(f-79)/9))*3.14)); tx.scale=(max(s,.001),)*3; key(tx,f,'scale'); face(tx,f)
SW=51; SH_=30
def shaft_mesh():
    ms=chunk(SW/5,SH_-2.4,clay); mb=chunk(SW/5,SH_-2.4,clay2); return ms,mb
if sh in (2,4):
    for i in range(3): T_=tier(i,(clay,clay2)[i%2]); (globals().setdefault('TT',[])).append(T_)
    ms,mb=shaft_mesh(); b=B('co'); b.box(clay,(0,0,SH_/2),(SW-8,SW-8,SH_-.02)); core=meshes(b)
    def seg(k,parent=None):
        e=empty('sg',(0,0,Z0[3]+k*SH_),parent); e['z']=e.location.z; inst(core,(0,0,0),0,e)
        for s in range(4):
            a=s*math.pi/2
            for j in range(5): x=-SW/2+SW/5*(j+.5); inst(ms if (k//3)%2 else mb,(x*math.cos(a)+SW/2*math.sin(a),x*math.sin(a)-SW/2*math.cos(a),0),a,e)
        return e
def kids(o): 
    for c in o.children: yield c; yield from kids(c)
if sh==2:                                                # up through the clouds to 7,000 ft
    NS=69; top=lambda f:lerp(1.,NS,smooth(116,171,f)**1.15); SG=[seg(k) for k in range(NS)]; AL=[[e,*kids(e)] for e in SG]
    ring=empty('rg',(0,0,0)); 
    for s in (-1,1): c_=towercrane((0,0,0),24,jib=40,mat=(yel,red)[s>0],drop=8,reach=30,ld=1.6); p=[o for o in bpy.data.objects if o.name.startswith('tc') and o.type=='EMPTY'][-1]; p.parent=ring; p.location=(s*17,s*8,0); c_.parent=ring; c_.location=(s*17,s*8,24); c_.rotation_euler=(0,0,.5 if s>0 else 3.7)
    cl=puffm('cl',(.93,.94,.96),1.7,.10,.42,1.1)
    for i in range(330):
        a=q.random()*6.283; r=q.uniform(75,2600)**1.; r=85+2500*q.random()**1.5; o=puff(cl,q); s=lerp(45,190,min(1,r/1500))*q.uniform(.6,1.3); o.location=(r*math.cos(a),r*math.sin(a),1330+q.gauss(0,45)-r*.02); o.scale=(s*1.25,s*1.25,s*.62); o.rotation_euler=(0,0,q.random()*6); o.visible_shadow=False
    tx,_=label('7,000 FEET',30); 
    for f in F:
        n=top(f); [drop(e,f,0,0) for e in []]
        for k,e in enumerate(SG):
            u=n-k; h=0 if u>=1 else 46*(1-max(0,u)); e.location.z=e['z']+h
            if u>-1.5: key(e,f,'location')
            hid=u<=0
            for o in AL[k]: o.hide_render=hid; o.keyframe_insert('hide_render',frame=f)
        ring.location.z=Z0[3]+max(0,n-1)*SH_+SH_; key(ring,f,'location')
    zt=lambda f:Z0[3]+top(f)*SH_
    K=[(f,(lerp(44,205,smooth(118,160,f)),lerp(-186,-250,smooth(118,160,f)),lerp(76,zt(f)+75,smooth(118,132,f))),(lerp(9,-4,smooth(118,150,f)),0,lerp(52,zt(f)-70,smooth(118,132,f))),lerp(27,24,smooth(118,140,f))) for f in range(116,181,2)]
    shoot(K,F,lambda f:.5*smooth(124,140,f)*(1-smooth(158,168,f)))
    for f in F: S.frame_set(f); s=smooth(163,169,f)*(1+.16*math.sin(min(1,max(0,(f-165)/8))*3.14)); tx.location=cam.matrix_world@V((5,-62,-205)); tx.scale=(max(s*.93,.001),)*3; key(tx,f,'location','scale'); face(tx,f)
if sh==3:                                                # bottom bricks fail
    sky(haze=.0004); BW,BH=.62,.27; m=Mat('hot'); oi=m.n('ObjectInfo'); n=m.noise(m.obj,7,6,.7); n2=m.noise(m.pos,1.1,3); c=m.mix(oi.outputs['Random'],(.46,.19,.07),(.32,.11,.04)); c=m.mix(m.m('MULTIPLY',n,.6),c,(.17,.08,.04)); m.set('Base Color',c); m.set('Roughness',.88); m.bump(n,.6,.03); heat=m.n('Value').outputs[0]; s=m.n('SeparateXYZ'); m.put(s.inputs[0],m.pos); r2=m.m('ADD',m.m('MULTIPLY',m.m('POWER',m.m('ABSOLUTE',s.outputs[0]),2.),.10),m.m('MULTIPLY',m.m('POWER',m.m('SUBTRACT',s.outputs[2],1.9),2.),.075)); k=m.m('MULTIPLY',m.m('EXPONENT',m.m('MULTIPLY',r2,-1.)),m.m('MULTIPLY',heat,m.m('ADD',.35,m.m('MULTIPLY',n2,1.2)))); m.set('Emission Color',(1.,.010,.0)); m.set('Emission Strength',m.m('MULTIPLY',k,.24))
    b=B('br'); b.box(m.mat,(0,0,0),(BW-.035,.5,BH-.03)); bm=b.done(.018); BM=bm[0].data; md=bm[0]; dg=bpy.context.evaluated_depsgraph_get(); BM=bpy.data.meshes.new_from_object(md.evaluated_get(dg)); bpy.data.objects.remove(md)
    mo=paint('mort',(.27,.18,.12),.95,0,.5,snow=0,sc=3); core=Mat('core'); n=core.noise(core.pos,2.2,6,.7); core.set('Base Color',(.05,.02,.012)); core.set('Emission Color',(1.,.10,.015)); core.set('Emission Strength',core.m('MULTIPLY',core.ss(n,.48,.62),2.2)); b=B('bk'); b.box(core.mat,(0,.75,6),(16,.1,14)); b.done(0); BR=[]
    for r in range(-1,38):
        for j in range(-12,13):
            x=(j+(r%2)*.5)*BW; z=(r+.5)*BH; o=bpy.data.objects.new('b',BM); C.objects.link(o); d=math.hypot(x*1.0,(z-1.9)*.8); v=V((x*q.uniform(1.5,3.2)+q.gauss(0,1.),-q.uniform(5,13)*math.exp(-d*.25),q.uniform(.5,5.5)+(z-1.9)*.7)); fly=d<2.25+q.uniform(-.3,.35); t0=196+d*1.5+q.uniform(-.5,1.5) if fly else 999; BR.append((o,x,z,d,v,t0,V((q.gauss(0,5),q.gauss(0,5),q.gauss(0,5))),q.random()))
    mp=[]; b=B('mo'); b.box(mo,(0,.20,6),(16,.42,14)); mw=b.done(0)[0]
    for v_ in range(0): pass
    ground_=B('gd'); sm=paint('sm',(.62,.34,.14),.95,0,.5,(.40,.21,.09),snow=0,sc=.8); ground_.box(sm,(0,-20,-.3),(80,60,.6)); ground_.done(0)
    for i in range(70): r_=q.uniform(.03,.11); o=bpy.data.objects.new('b',BM); C.objects.link(o); o.location=(q.uniform(-4,4),q.uniform(-4,-.4),r_); o.scale=(r_*3,r_*3,r_*3); o.rotation_euler=(q.random()*6,q.random()*6,q.random()*6)
    b=B('steelp')
    for f in F:
        keyf(heat,f,lerp(.0,1.6,smooth(180,198,f))); sink=.45*smooth(193,212,f); mw.hide_render=f>=196; mw.keyframe_insert('hide_render',frame=f)
        for o,x,z,d,v,t0,w,r in BR:
            a=(f-t0)/FPS; st=smooth(184,198,f)*math.exp(-d*.55); jt=st*.045*noise.noise(V((f*.9,x*3,z*3)))
            if a>0: o.location=(x+v.x*a,-v.y*0+v.y*a,z+v.z*a-.5*G9*a*a); o.location.z=max(.12,o.location.z); o.rotation_euler=w*a
            else: bu=st*(.10+.22*r); o.location=(x+jt,-bu,z-sink*(1 if z>1.9 else .2)+jt); o.rotation_euler=(st*(r-.5)*.25,st*(((r*7)%1)-.5)*.25,0)
            key(o,f,'location','rotation_euler')
    burst(dst,F,196,lambda q:(q.gauss(0,1.1),-.2,1.9+q.gauss(0,1.1)),46,lambda q:V((q.gauss(0,3.4),q.uniform(-9,-2),q.gauss(.8,2.4))),.25,1.5,1.3,q,.6); [burst(dst,F,t,(x,-.2,z),5,lambda q:V((q.gauss(0,.6),-1.6,-.6)),.05,.4,.9,q,.6) for t,x,z in ((183,.6,2.6),(186,-.9,1.7),(189,.2,1.2),(191,1.1,2.2),(193,-.5,3.))]
    shoot([(178,(1.5,-8.8,1.1),(-.1,0,3.3),27),(195,(.6,-5.9,1.5),(0,0,2.35),27),(213,(-.5,-7.4,1.9),(0,0,2.5),26)],F,lambda f:.02+.10*smooth(184,196,f)+(.35*math.exp(-(f-196)*.12) if f>=196 else 0),.03)
if sh==4:                                                # the whole tower drops
    piv=empty('pv',(0,0,Z0[2])); SG=[seg(k,piv) for k in range(40)]
    for e in SG: e.location.z=e['z']-Z0[2]
    P=[]
    for i,(ch,fl) in enumerate(TT):
        for o in ch:
            d=V((o.location.x,o.location.y,0)).normalized(); P.append((o,o.location.copy(),d*q.uniform(14,40)+V((q.gauss(0,5),q.gauss(0,5),q.uniform(4,20))),(213,215,211)[i]+q.uniform(0,9)+(6 if i==0 else 0),V((q.gauss(0,1),q.gauss(0,1),q.gauss(0,.6))),o.rotation_euler.z))
    hub=lambda q,rr,z:(lambda a:(rr*math.cos(a),rr*math.sin(a),z))(q.random()*6.283); out=lambda q,p,k,u:V((p[0],p[1],0)).normalized()*k+V((0,0,u))
    def ringburst(f0,rr,z,n,k,u,r0,r1,life,al):
        for i in range(n): p=hub(q,rr*q.uniform(.85,1.1),z*q.uniform(.3,1.2)); burst(dst,F,f0+q.uniform(0,4),p,1,lambda q,p=p:out(q,p,k*q.uniform(.6,1.3),u*q.uniform(.4,1.4)),r0,r1,life,q,al)
    ringburst(210,36,48,60,46,16,5,22,2.4,1.); ringburst(214,46,24,70,62,14,5,26,2.6,1.); ringburst(219,52,6,80,78,9,6,30,2.8,1.)
    crawler((37,-100,0),2.1,46,1.12,17,1.6); crawler((-58,-96,0),1.0,52,1.15,17,1.6); road(4,-116,20,15.); road(4,-111.5,-6,17.); [worker((x,y,0),-1.4,i%2) for i,(x,y) in enumerate([(26,-140),(29,-143),(12,-138),(-6,-141),(33,-137)])]
    for f in F:
        a=(f-209)/FPS; piv.location=(0,0,Z0[2]-min(60,.5*34*a*a)); piv.rotation_euler=(-.035*a*a,.045*a*a,0); key(piv,f,'location','rotation_euler'); drive_(f)
        for o,p,v,t0,w,rz in P:
            a=max(0,(f-t0)/FPS); o.location=p+v*a-V((0,0,.5*16*a*a)); o.location.z=max(-6,o.location.z); o.rotation_euler=(w.x*a,w.y*a,rz+w.z*a); key(o,f,'location','rotation_euler')
    shoot([(213,(26,-178,5),(0,0,96),20),(228,(30,-206,8),(0,0,104),20),(240,(34,-236,12),(0,0,104),20)],F,lambda f:.9+1.1*math.exp(-(f-213)*.12))
render(W_,LIST,OUT)
