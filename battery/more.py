# shots 6-12 (runs inside shots.py)
def text(s,loc,size,mat,rot=(0,0,0),ex=.002,al='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ex; c.align_x=al; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(mat); o.location=loc; o.rotation_euler=rot; return o
def box(x,y,z,sx,sy,sz,m,bev=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); o.data.materials.append(m)
    if bev: v=o.modifiers.new('b','BEVEL'); v.width=bev; v.segments=3
    return o
def grow(c,f,x): c.data.bevel_factor_end=max(0.,min(1.,x)); c.data.keyframe_insert('bevel_factor_end',frame=f)
def setup_jar(loc,sc=1,rz=.5,top=True):
    j=jar(); j.location=loc; j.scale=(sc,)*3; j.rotation_euler=(0,0,rz)
    if top: r_=rod(); r_.parent=j; r_.location=(0,0,.28); p_=plug(); p_.parent=j; p_.location=(0,0,1.27)
    return j
if n==6:                                             # 1936: the jar comes out of the ground
    j=desert(False); cam=Cam(.45); k=bg.inputs; k[0].default_value=(.36,.52,.80,1); k[1].default_value=.35
    l=bpy.data.lights.new('sun','SUN'); l.angle=.012; l.color=(1,.74,.48); sn=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(sn); l.energy=3.6; sn.rotation_mode='QUATERNION'
    v=[];f_=[]; N=90
    for i in range(N+1):
        for q in range(N+1): x=(i/N*2-1)*1.5; y=(q/N*2-1)*1.5; d=math.hypot(x,y); v.append((x,y,1.18*math.exp(-(d/.78)**4)+(noise.noise(V((x*2,y*2,1)))*.14+noise.noise(V((x*7,y*7,4)))*.035)*math.exp(-(d/1.1)**4)-.22*smooth(1.0,1.45,d)))
    for i in range(N):
        for q in range(N): z=i*(N+1)+q; f_.append((z,z+N+1,z+N+2,z+1))
    dirt=obj('dirt',v,f_,bpy.data.materials['sand']); br=bpy.data.objects['brush']; br.rotation_mode='XYZ'
    wh=plain('polew',(.75,.72,.66),.6,0,20); rd_=plain('poler',(.5,.03,.02),.6,0,20); st=plain('string',(.7,.62,.45),.9); pg=wood()
    for i in range(6): c=cyl('pole',.035,0,.36,rd_ if i%2 else wh,24); c.location=(-1.15,.55,i*.36-.05)
    P=[(-1.7,-1.35),(1.7,-1.35),(1.7,1.6),(-1.7,1.6)]
    for i,(x,y) in enumerate(P): c=cyl('peg',.04,-.2,.5,pg,16); c.location=(x,y,0); x2,y2=P[(i+1)%4]; tube('s',[(x,y,.42),((x+x2)/2,(y+y2)/2,.39),(x2,y2,.42)],.008,st,2)
    pf=bpy.data.materials['sand']; cl=[]
    for i in range(90): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=R.uniform(.006,.022)); o=bpy.context.object; o.data.materials.append(pf); cl.append((o,R.uniform(.1,2.3),R.uniform(0,6.28),R.uniform(.5,1.3)))
    for f in F:
        x=u(f); e=smooth(.15,2.5,x); move(dirt,f,(0,0,lerp(.0,-1.25,e))); az=lerp(-1.0,1.1,smooth(0,3.4,x)); sn.rotation_quaternion=V((math.sin(az),.55,-.62)).to_track_quat('-Z','Y'); sn.keyframe_insert('rotation_quaternion',frame=f)
        sw=math.sin(x*11); top=lerp(1.12,.25,e); away=smooth(2.45,2.95,x); hd=V((.16*sw,-.42-.22*e,top)).lerp(V((1.6,-.9,1.7)),away); br.scale=(.8,)*3; move(br,f,hd+V((.55,-.62,1.12)),(2.45+.10*sw,.12*sw,.72+.12*sw))
        for o,t0,aa,sp_ in cl: tt=x-t0; vis=0<=tt<.5; z=lerp(1.1,.2,smooth(.15,2.5,t0)); move(o,f,(math.cos(aa)*(.2+sp_*max(0,tt)),-.3+math.sin(aa)*.3-sp_*.7*max(0,tt),z+1.4*max(0,tt)*sp_*.7-4*max(0,tt)**2),sc=(1,1,1) if vis else (.001,)*3)
        an=lerp(.55,.12,smooth(0,3.4,x)); rr=lerp(5.4,3.9,smooth(0,3.4,x)); cam.key(f,(rr*math.sin(an),-rr*math.cos(an),lerp(3.1,1.75,smooth(.2,3.4,x))),(0,0,lerp(.62,.55,e)),55,(0,-.3,.7))
elif n==7:                                           # the laboratory desk: a sketch draws itself
    table(); cam=Cam(.55); setup_jar((.62,.85,0)); pp=M('paper',.85); pp.set('Base Color',pp.ramp(pp.noise(3,6,.6),[(.3,(.55,.43,.27)),(.7,(.78,.66,.46))])); pp.bump(pp.noise(6,5,.6),.25,.01)
    e0=bpy.data.objects.new('pg',None); bpy.context.collection.objects.link(e0); e0.location=(-.12,-.75,.03); e0.rotation_euler=(0,0,.10); ink=plain('ink',(.012,.012,.03),.5); red=plain('inkr',(.42,.02,.01),.5)
    for i in range(5): b_=box(-.0,0,-.02+i*.006,1.75,2.15,.005,pp.m,0); b_.rotation_euler=(0,0,R.uniform(-.02,.02) if i<4 else 0); b_.parent=e0
    H=.011; sc=1.12; O=lambda x,z:(x*sc-.18,(z-.68)*sc,H); C=[]
    pr=curve(OUT,2); C+=[(tube('k',[O(-r_,z) for r_,z in pr[1:]],.0065,ink,1),.0,.9),(tube('k',[O(r_,z) for r_,z in pr[1:]],.0065,ink,1),.25,1.1),(tube('k',[O(-.24,0),O(.24,0)],.0065,ink,1),.2,.4)]
    C+=[(tube('k',[O(-.12,1.05),O(-.12,.6),O(-.12,.12),O(0,.10),O(.12,.12),O(.12,.6),O(.12,1.05)],.0065,red,1),.9,1.6),(tube('k',[O(0,1.5),O(0,.9),O(0,.25)],.012,ink,1),1.4,1.8)]
    for (x,z),(x2,z2),t0 in (((.13,.45),(.62,.35),1.6),((.02,1.2),(.62,1.05),1.8)): C.append((tube('k',[O(x,z),O((x+x2)/2,(z+z2)/2+.02),O(x2,z2)],.0045,ink,1),t0,t0+.25))
    T_=[(text('COPPER',(.52,-.38,H),.085,ink,al='LEFT'),1.8),(text('IRON',(.52,.40,H),.085,ink,al='LEFT'),2.0),(text('BATTERY ?',(-.06,-.96,H),.17,red),2.2)]
    [setattr(h_,k_,'VECTOR') for h_ in C[3][0].data.splines[0].bezier_points for k_ in ('handle_left_type','handle_right_type')]
    for c,_,_ in C: c.parent=e0
    for t_,t0 in T_: t_.parent=e0; show(t_,a+int(t0*24),b+5)
    pc=cyl('pencil',.035,0,1.15,plain('pcl',(.62,.36,.03),.35,0,10),6,.002); tp=lathe('tip',[(0,-.14),(.012,-.10),(.035,0)],plain('tw',(.6,.4,.22),.7),24); tp.parent=pc
    la=point((-1.5,.6,1.7),46,(1,.66,.32),.12); box(1.55,-.2,.05,.7,.95,.10,plain('book',(.20,.03,.02),.6,0,12),.02); box(1.52,-.22,.14,.62,.85,.08,plain('book2',(.03,.09,.08),.6,0,12),.02)
    for f in F:
        x=u(f)
        for c,t0,t1 in C: grow(c,f,smooth(t0,t1,x))
        q=min(1,max(0,x/2.4)); p_=e0.matrix_world@V((0,0,0)) if 0 else V((-.12,-.75,.03)); tx=-.18+.42*math.sin(x*5.2)*(1-q*.4); ty=lerp(-.7,.75,abs(math.sin(x*2.6))); off=smooth(2.45,2.8,x); move(pc,f,V((p_.x+tx+.05+.9*off,p_.y+ty-.5*off,.17+.25*off)),(.75,.42,-.4))
        e=smooth(0,3.05,x); cam.key(f,(lerp(-.25,.35,e),lerp(-3.3,-4.7,e),lerp(4.6,2.95,e)),(lerp(.0,.16,e),lerp(-.72,-.25,e),lerp(.0,.38,e)),52,(-.1,-.7,.05) if x<2.2 else V((-.1,-.7,.05)).lerp(V((.62,.5,.7)),smooth(2.2,2.8,x)))
elif n==8:                                           # silver turns to gold
    table(); cam=Cam(.6); setup_jar((-.62,1.0,0)); g_=M('plate',.2,1); sx=g_.t.nodes.new('ShaderNodeSeparateXYZ'); g_.link(g_.co,sx.inputs[0]); nn=g_.noise(5,4,.6); lv=g_.t.nodes.new('ShaderNodeValue')
    def mth(op,x,y):
        m_=g_.t.nodes.new('ShaderNodeMath'); m_.operation=op
        for i,q in enumerate((x,y)):
            if isinstance(q,(int,float)): m_.inputs[i].default_value=q
            else: g_.link(q,m_.inputs[i])
        return m_.outputs[0]
    hh=mth('ADD',sx.outputs[2],mth('MULTIPLY',nn,.22)); d_=mth('SUBTRACT',lv.outputs[0],hh); mk=g_.ramp(mth('ADD',d_,.5),[(.49,0.),(.52,1.)]); ed=g_.ramp(mth('ADD',d_,.5),[(.46,0.),(.505,1.),(.55,0.)])
    g_.set('Base Color',g_.mix(mk,(.62,.64,.67),(1.,.55,.13))); g_.set('Emission Color',(1.,.45,.08)); el=mth('MULTIPLY',ed,2.2); g_.set('Emission Strength',el); g_.bump(g_.noise(14,4,.5),.12,.01); g_.set('Roughness',g_.ramp(g_.noise(8,6,.6),[(.3,.12),(.7,.3)]))
    pr=curve([(0,0),(.36,0),(.38,.03),(.30,.07),(.10,.16),(.065,.30),(.10,.36),(.065,.42),(.10,.52),(.34,.66),(.45,.88),(.47,1.15),(.50,1.24)],8)+curve([(.485,1.24),(.45,1.12),(.43,.9),(.32,.70),(.10,.58),(0,.56)],6)
    cup=lathe('cup',pr,g_.m,160); cup.location=(.22,-.35,0)
    for i in range(28): aa=i/28*6.283; bpy.ops.mesh.primitive_uv_sphere_add(radius=.022,segments=16,ring_count=10,location=(.22+.468*math.cos(aa),-.35+.468*math.sin(aa),1.08)); o=bpy.context.object; o.data.materials.append(g_.m); o.data.transform(__import__('mathutils').Matrix.Translation((0,0,1.08))); o.location.z=0; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    red=plain('wr',(.42,.02,.012),.4); blk=plain('wb',(.015,.015,.017),.4); tube('w1',[(-.62,1.0,1.48),(-.25,.7,1.75),(.05,.2,1.55),(.16,.13,1.18)],.02,red); tube('w2',[(-.75,.95,1.36),(-1.2,.3,1.1),(-.7,-.35,.12),(-.16,-.38,.05)],.02,blk)
    sp=emit('sp',(.05,.35,1.),7); L=point((.1,.05,1.5),0,(.12,.45,1),.05); W_=point((-.4,-1.2,1.0),0,(1,.6,.2),.2)
    for i in range(20): q=random.Random(i); aa=q.uniform(1.2,2.2); o=bolt((.16,.13,1.2),(.22+.45*math.cos(aa+q.uniform(-.6,.6)),-.35+.48*math.sin(aa),1.05+q.random()*.15),i,sp,.005); f0=a+10+int(i*3.1); show(o,f0,f0+2)
    for f in F: x=u(f); val(lv.outputs[0],f,lerp(-.2,1.6,smooth(.7,3.0,x))); val(L.data,f,10*smooth(.3,.5,x)*(1+.7*noise.noise(V((f*1.1,3,0))))*(1-smooth(3.0,3.3,x)),'energy'); val(W_.data,f,14*smooth(1.6,3.0,x),'energy'); e=smooth(0,3.6,x); an=lerp(-.35,.3,e); rr=lerp(4.6,3.5,e); cam.key(f,(.1+rr*math.sin(an),-.3-rr*math.cos(an),lerp(1.35,1.2,e)),(.08,-.2,lerp(.78,.70,e)),58,(.22,-.75,.9))
elif n==9:                                           # no wires, nothing to power
    table(); cam=Cam(.6); setup_jar((-.42,.25,0)); red=plain('wr',(.42,.02,.012),.4); blk=plain('wb',(.015,.015,.017),.4)
    w=[tube('w1',[(-.42,.25,1.48),(-.1,-.1,1.8),(.45,-.1,1.35),(.62,-.25,.42)],.022,red),tube('w2',[(-.25,.2,1.36),(.05,.5,1.0),(.5,.4,.5),(.78,-.1,.30)],.022,blk)]
    br=plain('brass',(.80,.52,.20),.25,1,18); bz=.55; cyl('base',.30,0,.14,wood(),64,.03).location=(.70,-.25,0); cyl('sock',.12,.12,.42,br,48,.02).location=(.70,-.25,0)
    gl=glass('bulb',(1.,.98,.94),1.12); bu=lathe('bulb',curve([(.095,.40),(.10,.48),(.17,.62),(.29,.82),(.31,1.0),(.24,1.18),(.10,1.28),(0,1.30)],10),gl,96); bu.location=(.70,-.25,0); bu.visible_shadow=False
    fm=emit('fil',(1.,.42,.10),0); es=fm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; pts=[(.70-.10,-.25,.62)]+[(.70+.13*math.cos(3.1416-i/8*3.1416),-.25+.025*(-1)**i,.88+.07*(i%2)) for i in range(9)]+[(.80,-.25,.62)]; tube('fil',pts,.006,fm,3)
    for x_ in (.64,.76): tube('st',[(.70,-.25,.45),(x_,-.25,.62)],.006,br,2)
    L=point((.70,-.25,.92),0,(1,.58,.24),.09); L.visible_camera=False; L.visible_transmission=False; L.visible_glossy=False; LS=[o for o in bpy.data.objects if o.type=='LIGHT' and o.name.startswith('a')]; E0=[o.data.energy for o in LS]; key=area((-.42,-.2,4.2),(-.42,.25,0),.5,0,(1,.82,.6))
    rm=emit('cross',(1.,.05,.02),3.2); X_=[]
    for c in w: h=c.copy(); h.data=c.data.copy(); h.data.bevel_depth=.034; bpy.context.collection.objects.link(h); h.data.materials.clear(); h.data.materials.append(rm); X_.append(h); show(h,a+30,a+41)
    for i,c in enumerate(X_): pass
    for f in F:
        x=u(f); g1=1-smooth(1.35+.0,1.95,x); [grow(c,f,g1 if x>1.2 else 1) for c in w+X_]
        fl=(1 if x<1.35 else max(0,1-smooth(1.35,1.6,x))); q=noise.noise(V((f*.9,1,0))); v_=fl*(1+.1*q)
        if 2.55<x<3.3: v_=max(v_,.35*max(0,noise.noise(V((f*.7,7,0)))+.15)*(1-smooth(3.0,3.3,x)))
        val(es,f,26*v_); val(L.data,f,34*v_,'energy'); dm=1-.82*smooth(2.9,3.6,x); [val(o.data,f,e_*dm,'energy') for o,e_ in zip(LS,E0)]; val(key.data,f,130*smooth(2.9,3.6,x),'energy')
        e=smooth(0,2.2,x); e2=smooth(2.5,4.2,x); an=lerp(.35,-.12,e); rr=lerp(5.0,5.3,e)+.4*e2; cam.key(f,(.12+rr*math.sin(an),-rr*math.cos(an),lerp(1.35,1.5,e)),(lerp(.24,.16,e)-.62*e2,0,lerp(.82,.74,e)),58,(.70,-.3,.8) if x<2.6 else V((.70,-.3,.8)).lerp(V((-.42,-.1,.8)),smooth(3.0,3.8,x)))
elif n in (10,11):
    table(); cam=Cam(.5); from PIL import Image, ImageDraw
    im=Image.new('RGB',(768,2048),(196,152,92)); d=ImageDraw.Draw(im); q=random.Random(8)
    for i in range(0,768,5): c=q.randint(-16,14); d.line([(i,0),(i+q.randint(-4,4),2048)],fill=(192+c,148+c,88+c),width=4)
    for i in range(0,2048,5): c=q.randint(-20,16); im.paste(Image.blend(im.crop((0,i,768,i+4)),Image.new('RGB',(768,4),(196+c,152+c,92+c)),.45),(0,i))
    d=ImageDraw.Draw(im)
    for r_ in range(17):                               # decorative strokes, not a real script
        x=660; y=170+r_*108
        while x>110:
            w_=q.randint(18,62)
            if q.random()<.16: x-=q.randint(18,30); continue
            P=[(x,y+q.randint(-8,8)),(x-w_*.4,y+q.randint(-26,20)),(x-w_*.8,y+q.randint(-10,24)),(x-w_,y+q.randint(-6,8))]; d.line(P,fill=(38,20,10),width=7,joint='curve'); 
            if q.random()<.3: d.ellipse((x-w_*.5,y-36,x-w_*.5+8,y-28),fill=(38,20,10))
            x-=w_+q.randint(4,12)
    fp=os.path.join(os.path.dirname(os.path.abspath(__file__)),'papyrus%d.png'%n); im.save(fp); m=M('papy',.8); ti=m.t.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(fp); tc=m.t.nodes.new('ShaderNodeTexCoord'); m.link(tc.outputs['UV'],ti.inputs[0]); m.set('Base Color',m.mix(m.ramp(m.noise(4,8,.7),[(.45,0.),(.75,.55)]),ti.outputs[0],(.16,.08,.035))); m.bump(m.noise(40,4,.6),.25,.008)
    if n==10:
        js=[setup_jar((x_,y_,0),s_,rz,False) for x_,y_,s_,rz in ((-.98,.45,.92,1.2),(0,0,1,.5),(.98,.5,.86,2.6))]; t=ctube(); ot0=cyl('th',.133,-.003,.973,None,64); th=bpy.data.objects['th']; ot=outline(th); th.parent=t; th.hide_render=True; bpy.data.objects['th_hull'].hide_render=False
        v=[];f_=[];uv=[]; T2=4.5; K=160
        for i in range(K+1): aa=i/K*T2*6.283; r_=.022+.072*i/K; v+=[(r_*math.cos(aa),r_*math.sin(aa),0),(r_*math.cos(aa),r_*math.sin(aa),.92+.012*noise.noise(V((i*.2,0,0)))+.03*noise.noise(V((i*.05,3,0))))]
        for i in range(K): f_.append((2*i,2*i+2,2*i+3,2*i+1)); uv+=[(i/K,0),((i+1)/K,0),((i+1)/K,1),(i/K,1)]
        ro=obj('roll',v,f_,m.m); ul=ro.data.uv_layers.new(); [setattr(ul.data[i],'uv',c) for i,c in enumerate(uv)]; tb=tube('tie',[(.097*math.cos(i/12*6.283),.097*math.sin(i/12*6.283),.46+.01*(i%2)) for i in range(13)],.007,plain('cord',(.30,.05,.03),.9),2); tb.parent=ro; oo=outline(cyl('rh',.10,-.004,.94,None,48),.012); rh=bpy.data.objects['rh']; rh.parent=ro; rh.hide_render=True
        pt=emit('mote',(1.,.6,.25),1.8)
        for i in range(40): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=R.uniform(.002,.006)); o=bpy.context.object; o.data.materials.append(pt); p_=V((R.uniform(-.7,.7),R.uniform(-.8,.3),R.uniform(.6,2.9))); [move(o,f,p_+V((math.sin(u(f)*1.1+i)*.05,0,u(f)*.05))) for f in range(a-1,b+2,12)]
        for f in F:
            x=u(f); et=out(1.7,2.7,x); es_=out(2.7,3.9,x); bob=math.sin(x*2.2)*.012; move(t,f,(0,0,lerp(.12,1.48,et)+bob),(0,0,x*.6)); move(ro,f,(0,0,lerp(.16,1.52,et)+1.0*es_+bob),(0,0,x*.6)); val(ot,f,0); val(oo,f,smooth(3.8,4.0,x)*(1-smooth(4.8,5.05,x)))
            e=smooth(0,1.7,x); e2=smooth(1.7,3.4,x); e3=smooth(3.5,5.1,x); cam.key(f,(lerp(lerp(-1.7,.3,e),0-.4,e3),lerp(lerp(-4.9,-4.9,e),-6.3,e2)+.7*e3,lerp(lerp(1.1,1.3,e),1.9,e2)),(lerp(-.75,0,e),.2*(1-e),lerp(.72,1.62,e2)+.62*e3),58,(lerp(-1.25,0,e),lerp(.3,0,e),.8+1.2*e3))
    else:
        mt=m.t; ds=mt.nodes.new('ShaderNodeValue'); nz_=m.noise(3.4,8,.65); mm=mt.nodes.new('ShaderNodeMath'); mm.operation='SUBTRACT'; m.link(nz_,mm.inputs[0]); m.link(ds.outputs[0],mm.inputs[1]); ad=mt.nodes.new('ShaderNodeMath'); ad.operation='ADD'; ad.inputs[1].default_value=.5; m.link(mm.outputs[0],ad.inputs[0]); m.set('Alpha',m.ramp(ad.outputs[0],[(.499,0.),(.501,1.)])); m.set('Emission Color',(1.,.28,.04)); ee=mt.nodes.new('ShaderNodeMath'); ee.operation='MULTIPLY'; ee.inputs[1].default_value=2.4; m.link(m.ramp(ad.outputs[0],[(.50,1.),(.516,0.)]),ee.inputs[0]); gate=mt.nodes.new('ShaderNodeMath'); gate.operation='MULTIPLY'; m.link(ee.outputs[0],gate.inputs[0]); m.set('Emission Strength',gate.outputs[0])
        NL,NW=260,14; LEN=2.75; WID=1.02; TOP=2.35; f_=[];uv=[]
        for i in range(NL):
            for q_ in range(NW): z=i*(NW+1)+q_; f_.append((z,z+1,z+NW+2,z+NW+1)); uv+=[(q_/NW,1-i/NL),((q_+1)/NW,1-i/NL),((q_+1)/NW,1-(i+1)/NL),(q_/NW,1-(i+1)/NL)]
        def sheet(x):
            un=lerp(.35,LEN,smooth(.05,1.7,x)); v=[]; rem=LEN-un; r1=math.sqrt(.045**2+rem*.0065/3.1416*2)
            for i in range(NL+1):
                s_=i/NL*LEN
                if s_<=un: y,z=.05*math.sin(s_*2.1+x*1.3)+.012*math.sin(s_*7+x*2),TOP-s_
                else: k_=s_-un; aa=0; rr_=r1; aa=k_/max(.05,(r1+.045)/2); rr_=lerp(r1,.04,k_/max(rem,.001)); yb=.05*math.sin(un*2.1+x*1.3)+.012*math.sin(un*7+x*2); y=yb-r1+rr_*math.cos(aa); z=TOP-un-rr_*math.sin(aa)
                for q_ in range(NW+1): xx=(q_/NW-.5)*WID; ed_=noise.noise(V((s_*5,(q_>7)*9.,1)))*.03 if q_ in (0,NW) else 0; v.append((xx+ed_,y+.03*math.cos(xx*3+s_)*(1 if s_<=un else 0),z+(noise.noise(V((xx*6,2,2)))*.05 if i in (0,NL) else 0)))
            return v
        ro=obj('sheet',sheet(0),f_,m.m); ul=ro.data.uv_layers.new(); [setattr(ul.data[i],'uv',c) for i,c in enumerate(uv)]
        def tick(f): ro.data.vertices.foreach_set('co',[c for p_ in sheet(u(f)) for c in p_]); ro.data.update()
        TICK.append(tick); setup_jar((-.95,1.5,0)); L=area((0,1.2,2.4),(0,-1,1.2),1.2,45,(1,.62,.3)); em=emit('ember',(1.,.3,.05),5)
        for i in range(110):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=R.uniform(.004,.013)); o=bpy.context.object; o.data.materials.append(em if i%3 else plain('ash%d'%i,(.05,.03,.02),.9)); p0=V((R.uniform(-.5,.5),0,R.uniform(-.1,2.3))); t0=R.uniform(2.35,3.3); vv=V((R.uniform(.1,.7),R.uniform(-.7,.1),R.uniform(.1,.8)))
            for f in F: tt=u(f)-t0; move(o,f,p0+vv*max(0,tt)+V((math.sin(tt*6+i)*.03,0,0)),sc=(1,.4,1) if tt>0 else (.001,)*3)
        for f in F: x=u(f); val(ds.outputs[0],f,lerp(.12,.78,smooth(2.25,3.6,x))); val(gate.inputs[1],f,smooth(2.2,2.4,x)); e=smooth(0,3.6,x); an=lerp(.38,-.18,e); rr=lerp(4.6,5.0,e); cam.key(f,(rr*math.sin(an),-rr*math.cos(an),lerp(1.9,1.35,e)),(0,0,lerp(1.55,1.12,smooth(0,1.9,x))),56,(0,-.05,1.5))
else:                                                # the museum, 2003
    cam=Cam(.7); bg.inputs[0].default_value=(.012,.016,.028,1); bg.inputs[1].default_value=1; ma=M('marble',.12); ma.set('Base Color',ma.ramp(ma.noise(1.1,10,.7,dist=2.2),[(.35,(.05,.045,.04)),(.5,(.16,.14,.12)),(.62,(.30,.27,.23))])); ma.set('Roughness',ma.ramp(ma.noise(7,6),[(.3,.08),(.7,.28)]))
    obj('floor',[(-9,-7,0),(9,-7,0),(9,12,0),(-9,12,0)],[(0,1,2,3)],ma.m); wl=plain('plaster',(.20,.16,.12),.9,0,3); box(0,8.2,4,20,.3,9,wl,0); st=clay()
    for x in (-3.3,3.3):
        for y in (2.6,6.2): c=cyl('col',.42,.3,7,wl,64,.02); c.location=(x,y,0); box(x,y,.15,1.2,1.2,.3,wl,.04)
    box(0,8.0,2.3,2.6,.2,3.9,plain('niche',(.02,.018,.016),.9),.02)
    for x,sc in ((-1.9,1.5),(1.9,1.3)): box(x,5.4,.5,.9,.9,1.0,wl,.03); o=lathe('v',curve(OUT,6),st,64,warp=jwarp); o.location=(x,5.4,1.0); o.scale=(sc,)*3
    ped=plain('ped',(.045,.03,.022),.35,0,6); box(0,0,.72,1.25,1.25,1.44,ped,.03); box(0,0,1.47,1.12,1.12,.05,plain('velvet',(.16,.012,.018),.95,0,60),.01); br=plain('brass',(.80,.52,.20),.25,1,18); pb=plain('plate',(.72,.50,.22),.55,.3,12); Z=1.5; Hc=1.95
    for x in (-.56,.56):
        for y in (-.56,.56): box(x,y,Z+Hc/2,.03,.03,Hc,br,.004)
    for z in (Z,Z+Hc):
        for s_ in (-.56,.56): box(0,s_,z,1.15,.03,.03,br,.004); box(s_,0,z,.03,1.15,.03,br,.004)
    gm=glass('pane',(1.,1.,1.),1.05); P=[box(x,y,Z+Hc/2,sx,sy,Hc-.04,gm,0) for x,y,sx,sy in ((0,-.555,1.09,.008),(-.555,0,.008,1.09),(.555,0,.008,1.09))]; [setattr(o,'visible_shadow',False) for o in P]
    pl_=box(0,-.655,1.12,1.02,.02,.32,pb,.008); bk=plain('eng',(.02,.012,.006),.5); text('CLAY JAR',(0,-.668,1.14),.13,bk,(1.5708,0,0)); text('KHUJUT RABU, NEAR BAGHDAD',(0,-.668,1.04),.055,bk,(1.5708,0,0))
    j=setup_jar((0,0,Z)); grp=[o for o in bpy.data.objects if o.name.startswith(('jar','rod','plug'))]; cut_=a+int(2.72*24)   # the jar is gone after the black-out
    for o in grp: show(o,a-1,cut_)
    for k_ in (a-1,cut_): P[0].hide_render=k_>=cut_; P[0].keyframe_insert('hide_render',frame=k_)
    sg=glass('shard',(.85,.95,.92),1.4); q=random.Random(4)
    for i in range(130):                               # broken front pane
        on=i<34; x=q.uniform(-.52,.52) if on else q.gauss(0,.75); y=q.uniform(-.53,-.2) if on else q.uniform(-2.3,-.72); s_=q.uniform(.03,.13)*(1 if on else 1.2); A_=sorted(q.uniform(0,6.283) for _ in range(q.randint(3,4))); v=[(s_*math.cos(w_),s_*math.sin(w_),0) for w_ in A_]; v+=[(p_[0],p_[1],.008) for p_ in v]; k=len(A_)
        o=obj('sh',v,[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]+[(m_,(m_+1)%k,k+(m_+1)%k,k+m_) for m_ in range(k)],sg,False); o.location=(x,y,(Z+.01) if on else .006); o.rotation_euler=(q.uniform(-.12,.12),q.uniform(-.12,.12),0); show(o,cut_,b+5)
    for i in range(15):                                # jagged teeth left in the frame
        x=-.54+i*.077; h_=q.uniform(.05,.34) if i not in (6,7,8) else .04
        for z,s_ in ((Z+.015,1),(Z+Hc-.015,-1)): h2=h_*q.uniform(.5,1.3); o=obj('tooth',[(x,-.555,z),(x+.08,-.555,z),(x+q.uniform(0,.08),-.555,z+s_*h2),(x,-.548,z),(x+.08,-.548,z),(x+.04,-.548,z+s_*h2)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],sg,False); show(o,cut_,b+5)
    top=area((0,-.5,6.2),(0,0,1.8),.55,330,(1,.82,.6)); fr=area((-2.6,-3.8,3.2),(0,0,1.7),1.2,170,(1,.8,.6)); rim=area((2.8,2.2,3.6),(0,0,2.1),1,120,(.4,.62,1)); wl_=area((0,6.4,6.5),(0,8,2),2,110,(1,.7,.42))
    tl=bpy.data.lights.new('torch','SPOT'); tl.spot_size=.42; tl.spot_blend=.5; tl.color=(.86,.93,1); tl.shadow_soft_size=.03; to=bpy.data.objects.new('torch',tl); bpy.context.collection.objects.link(to); to.rotation_mode='QUATERNION'; to.location=(2.4,-4.4,1.9)
    lamp=[(top,330),(fr,70),(rim,120),(wl_,110)]
    for f in F:
        x=u(f); on=1.0
        if 1.25<x<1.75: on=1. if noise.noise(V((f*1.7,2,0)))>-.05 else .08
        if x>=1.75: on=.02
        back=smooth(3.0,3.5,x); hall=on if x<2.7 else .02
        val(top.data,f,330*max(hall,1.0*back),'energy'); val(fr.data,f,170*max(hall,1.3*back),'energy'); val(rim.data,f,120*max(hall,.25,.6*back),'energy'); val(wl_.data,f,110*max(hall,.12,.6*back),'energy')
        val(tl,f,900*smooth(1.7,1.85,x)*(1-.75*smooth(3.4,4.2,x)),'energy'); tg=V((lerp(-3.2,.3,smooth(1.7,2.5,x))+.25*math.sin(x*4),1,lerp(2.9,2.2,smooth(1.7,2.5,x)))); to.rotation_quaternion=(tg-to.location).to_track_quat('-Z','Y'); to.keyframe_insert('rotation_quaternion',frame=f)
        e=smooth(0,2.7,x); e2=smooth(2.72,5.8,x); sh=.004+.02*smooth(1.7,1.9,x)*(1-smooth(2.9,3.4,x)); an=lerp(-.42,-.12,e)+.24*e2; rr=lerp(6.6,5.4,e)-.1*e2; cam.key(f,(rr*math.sin(an),-rr*math.cos(an),lerp(2.5,2.3,e)+.35*e2),(0,0,lerp(2.05,2.1,e)-.08*e2),58,(0,-.3,2.1),sh)
