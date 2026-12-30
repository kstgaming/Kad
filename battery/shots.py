# bv/bin/python shots.py <shot 1-5> <w> [frames a:b | list] ; 24 fps, film = 240 frames
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
SH={1:(0,58),2:(58,124),3:(124,168),4:(168,206),5:(206,240),6:(240,323),7:(323,397),8:(397,485),9:(485,587),10:(587,709),11:(709,797),12:(797,936)}
n=int(sys.argv[1]); W=int(sys.argv[2]); a,b=SH[n]
S=reset(); D=S.world; D.use_nodes=True; bg=D.node_tree.nodes['Background'] if 'Background' in D.node_tree.nodes else D.node_tree.nodes.new('ShaderNodeBackground')
V=Vector
def desert(night):
    N=260; v=[];f=[]
    def h(x,y):
        d=math.hypot(x,y); pit=-.35*(1-smooth(2.2,3.4,d))+.35
        return pit*1.0+noise.noise(V((x*.7,y*.7,0)))*.16+noise.noise(V((x*3,y*3,5)))*.03+math.sin((x*.4+y)*9+noise.noise(V((x,y,2)))*4)*.012+.13*math.exp(-((d-.42)/.22)**2)*(.6+.5*noise.noise(V((x*4,y*4,9))))
    for i in range(N+1):
        for j in range(N+1): sx=(i/N*2-1); sy=(j/N*2-1); x=14*sx*abs(sx)**1.2; y=14*sy*abs(sy)**1.2; v.append((x,y,h(x,y)))
    for i in range(N):
        for j in range(N): k=i*(N+1)+j; f.append((k,k+N+1,k+N+2,k+1))
    obj('ground',v,f,sand())
    st=[plain('st%d'%i,c,.9,0,18) for i,c in enumerate([(.42,.29,.18),(.30,.21,.14),(.55,.42,.29)])]; ms=[]
    for i in range(6):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=bpy.context.object; o.data.materials.append(st[i%3]); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        for q in o.data.vertices: q.co*=1+noise.noise(q.co*1.4+V((i*7,0,0)))*.55; q.co.z*=.7
        ms.append(o.data); bpy.data.objects.remove(o)
    for i in range(2600):
        r=.34+R.random()**1.6*5; t=R.random()*6.283; x,y=r*math.cos(t),r*math.sin(t); s=.006+R.random()**7*.085
        o=bpy.data.objects.new('p',R.choice(ms)); bpy.context.collection.objects.link(o); o.location=(x,y,h(x,y)+s*.2); o.scale=(s,)*3; o.rotation_euler=(R.random()*6,R.random()*6,R.random()*6)
    br=clay()                                       # excavated mud-brick wall and a few sherds
    for r_ in range(4):
        for i in range(12):
            if R.random()<.12+r_*.13: continue
            bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(.62,.34,.2); o.location=(-3.8+i*.68+(r_%2)*.32,3.1+R.uniform(-.04,.04),.12+r_*.23); o.rotation_euler=(R.uniform(-.03,.03),R.uniform(-.03,.03),R.uniform(-.05,.05)); bv=o.modifiers.new('b','BEVEL'); bv.width=.035; bv.segments=3; o.data.materials.append(br)
    for x,y,sc,rz in ((-.78,.35,.9,1.2),(.95,.75,.75,3.9),(-.5,-.62,.45,.4)):
        o=lathe('sherd',curve(OUT,6)[8:60]+curve(INN,6)[-52:-10],br,26,0,1.1+sc*.3,closed=True,warp=jwarp); o.location=(x,y,h(x,y)+.02); o.rotation_euler=(1.45,.25,rz); o.scale=(sc,)*3
    j=jar(); j.location=(0,0,-.10); j.rotation_euler=(.16,-.13,.5); rd=rod(); rd.parent=j; rd.location=(0,0,.28); pl=plug(); pl.parent=j; pl.location=(0,0,1.27)
    # excavation brush
    hd=lathe('brush',curve([(0,0),(.05,.02),(.06,.3),(.038,.7),(.055,1.0),(.05,1.15)],6),wood(),32); fe=cyl('fer',.062,1.13,1.32,plain('brass',(.75,.5,.2),.3,1,20)); fe.parent=hd
    bm=plain('bristle',(.42,.29,.15),.6)
    for i in range(150): aa=R.random()*6.28; rr=.052*math.sqrt(R.random()); x,y=rr*math.cos(aa),rr*math.sin(aa); t_=tube('b',[(x,y,1.3),(x*1.5,y*1.5,1.5),(x*2+R.uniform(-.01,.01),y*2,1.68+R.uniform(-.03,.03))],.0028,bm,1); t_.parent=hd
    hd.location=(1.05,-.35,.13); hd.rotation_euler=(1.45,0,.95)
    return j
def table():
    wd=wood()
    for i in range(-5,8): bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(12,.62,.2); o.location=(i*.37,i*.64,-.1+R.uniform(-.006,.006)); bv=o.modifiers.new('b','BEVEL'); bv.width=.02; bv.segments=2; o.data.materials.append(wd)
    bk=plain('back',(.018,.045,.05),.9); obj('wall',[(-12,7,-2),(12,7,-2),(12,7,12),(-12,7,12)],[(0,1,2,3)],bk)
    for i in range(16): bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(.03,.07),location=(R.uniform(-2.6,2.6),6.4,R.uniform(-.2,5))); bpy.context.object.data.materials.append(emit('bk%d'%i,R.choice([(1.,.5,.15),(1.,.7,.3),(.2,.7,.8)]),R.uniform(6,18)))
    shelf=clay()
    for x,s in ((-1.7,1.5),(1.9,1.2),(-3,1.0)): o=lathe('pot',curve(OUT,6),shelf,64,warp=jwarp); o.location=(x,4.8,0); o.scale=(s,)*3
    area((-3,-2.6,4.2),(0,0,.8),1.6,210,(1,.76,.5)); area((2.8,2.4,2.8),(0,0,.9),1.2,190,(.32,.75,1)); area((2.4,-3.4,1.2),(0,0,.7),2.2,26,(1,.85,.7)); area((0,5.2,.2),(0,7,2),2.5,60,(.2,.6,.65)); bg.inputs[0].default_value=(.02,.03,.035,1); bg.inputs[1].default_value=1
def move(o,f,loc=None,rot=None,sc=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=rot; o.keyframe_insert('rotation_euler',frame=f)
    if sc is not None: o.scale=sc; o.keyframe_insert('scale',frame=f)
def val(s,f,x,k='default_value'): setattr(s,k,x); s.keyframe_insert(k,frame=f)
def bolt(p0,p1,seed,m,r=.006,j=.04):
    q=random.Random(seed); P=[V(p0).lerp(V(p1),i/9)+(V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1)))*j if 0<i<9 else V()) for i in range(10)]
    c=tube('bolt',P,r,m,1); [setattr(h,'handle_left_type','VECTOR') or setattr(h,'handle_right_type','VECTOR') for h in c.data.splines[0].bezier_points]; return c
def show(o,f0,f1):
    for f,h in ((a-2,True),(f0,False),(f1,True)): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
    ad=o.animation_data.action
TICK=[]; F=range(a-1,b+1); u=lambda f:(f-a)/24
if n in (1,5):
    j=desert(n==5); cam=Cam(.35 if n==1 else .3); k=bg.inputs
    if n==1:
        sk=D.node_tree.nodes.new('ShaderNodeTexSky')
        for ty in ('MULTIPLE_SCATTERING','NISHITA','HOSEK_WILKIE'):
            try: sk.sky_type=ty; break
            except TypeError: pass
        sk.sun_disc=False; sk.sun_elevation=.2; sk.sun_rotation=2.3; D.node_tree.links.new(sk.outputs[0],k[0]); k[1].default_value=.09
        l=bpy.data.lights.new('sun','SUN'); l.energy=3.4; l.angle=.012; l.color=(1,.66,.36); o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o); o.rotation_euler=V((.86,.42,-.42)).to_track_quat('-Z','Y').to_euler()
        dm=emit('dust',(1.,.7,.4),1.6)
        for i in range(70):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=R.uniform(.0015,.004)); o=bpy.context.object; o.data.materials.append(dm); p=V((R.uniform(-.9,.9),R.uniform(-2,.8),R.uniform(.1,1.7))); [move(o,f,p+V((u(f)*.10,0,u(f)*.03+math.sin(u(f)*2+i)*.02))) for f in (a-1,(a+b)//2,b)]
        for f in F: e=smooth(0,2.4,u(f)); e2=out(0,.7,u(f)); ang=lerp(-.55,-.12,e); r=lerp(5.2,3.5,.45*e2+.55*e); cam.key(f,(r*math.sin(ang),-r*math.cos(ang),lerp(.75,1.15,e)),(0,0,lerp(.60,.62,e)),62,(0,-.3,.7))
    else:
        k[0].default_value=(.008,.02,.05,1); k[1].default_value=1.1; area((-3,3.5,4),(0,0,.5),1.2,420,(.35,.55,1)); area((-3.5,-3,2.5),(0,0,.6),1.5,70,(.3,.5,1)); lan=point((1.5,.5,.9),110,(1,.5,.17),.06)
        gl=emit('glow',(.05,.35,1.),7); jm=bpy.data.objects['jar']; L=point((0,-.02,1.55),6,(.12,.45,1),.05)
        bs=[]
        for i in range(14):
            q=random.Random(i); aa=q.random()*6.28; o=bolt((.02,-.17,1.42),(.02+.26*math.cos(aa),-.17+.26*math.sin(aa),1.20+q.random()*.05),i,gl,.004); f0=a+int(i*2.6); show(o,f0,f0+2); bs.append(f0)
        for f in F: val(L.data,f,(9+7*noise.noise(V((f*.9,0,0)))+(14 if f in bs else 0)),'energy'); e=smooth(0,1.5,u(f)); cam.key(f,(lerp(-.5,-.15,e),lerp(-3.4,-4.5,e),lerp(1.5,1.35,e)),(0,0,lerp(.86,.72,e)),58,(0,-.3,.9))
elif n==2:
    table(); cam=Cam(.55); j=jar(); t=ctube(); r=rod(); p=plug(); p.parent=r; p.location=(0,0,1.0)
    ot=outline(cyl('th',.133,-.003,.973,None,64)); th=bpy.data.objects['th']; th.parent=t; th.hide_render=True; bpy.data.objects['th_hull'].hide_render=False
    orr=outline(r)
    for f in F:
        x=u(f); er=out(.15,1.0,x); et=out(.45,1.35,x); bob=math.sin(x*2.4)*.012
        move(j,f,(0,0,0),(0,0,.5+x*.1)); move(t,f,(0,0,lerp(.12,1.50,et)+bob),(0,0,x*.9)); move(r,f,(0,0,lerp(.28,2.62,er)+bob*.6),(0,0,x*1.2)); val(ot,f,smooth(.95,1.1,x)*(1-smooth(1.7,1.9,x))); val(orr,f,smooth(1.75,1.9,x)*(1-smooth(2.6,2.75,x)))
        e=smooth(.1,1.1,x); e2=smooth(.9,2.75,x); an=lerp(.35,-.25,smooth(0,2.75,x)); rr=lerp(4.2,6.9,e)-1.3*e2; cam.key(f,(rr*math.sin(an),-rr*math.cos(an),lerp(1.2,1.9,e)),(0,0,lerp(.75,1.85,e)+.35*e2),66 if 0 else 62,(0,0,lerp(.75,2.1,e)))
elif n==3:
    table(); cam=Cam(.7); lo,hi=-math.pi/2+.62,3*math.pi/2-.62; j=jar((lo,hi)); t=ctube((lo,hi)); t.location=(0,0,.10); r=rod(); r.location=(0,0,.2)
    m=M('vin',.03); m.set('Base Color',(.60,.13,.015)); m.b.inputs['Transmission Weight'].default_value=.55; m.b.inputs['IOR'].default_value=1.33; m.set('Emission Color',(1.,.36,.05)); m.set('Emission Strength',.015)
    lq=lathe('liq',[(0,0),(.116,0),(.116,.84),(0,.84)],m.m,75,lo+.02,hi-.02,closed=True); lq.location=(0,0,.132)
    st=cyl('stream',.017,0,1,m.m,20,0,warp=lambda p:p+V((noise.noise(p*6),noise.noise(p*6+V((5,0,0))),0))*.008,rows=30); ot=outline(st,.006,k=2)
    bb=glass('bub',(1.,.8,.5),1.0); bb=emit('bub',(1.,.75,.4),1.4); sp=emit('sp',(.05,.35,1.),7); L=point((0,-.25,.6),0,(.12,.45,1),.05)
    for f in F:
        x=u(f); h=smooth(.1,1.15,x); move(lq,f,sc=(1,1,max(.01,h))); top=.132+.84*h; z0=lerp(2.6,top,out(0,.14,x)); z1=lerp(2.6,top,smooth(1.0,1.12,x)); move(st,f,(-.075,-.03,z0),(0,0,x*7),(1,1,max(.001,2.6-z0) if x<1 else max(.001,.6*(1-smooth(1.0,1.1,x))))); val(L.data,f,16*smooth(1.15,1.4,x)*(1+.6*noise.noise(V((f*1.1,3,0)))),'energy')
        e=smooth(0,1.83,x); an=lerp(-.32,.16,e); rr=lerp(3.6,2.7,e); cam.key(f,(rr*math.sin(an),-rr*math.cos(an),lerp(1.15,.95,e)),(0,0,lerp(.80,.70,e)),62,(0,-.12,.65))
    for i in range(46):
        q=random.Random(i); aa=q.uniform(-2.3,-.85); rr=q.uniform(.06,.112); f0=a+q.randint(10,40); T=q.uniform(9,16); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q.uniform(.004,.010)); o=bpy.context.object; o.data.materials.append(bb)
        for k_ in range(6): z=.18+.75*k_/5; move(o,f0+T*k_/5,(rr*math.cos(aa)+.006*math.sin(k_*2),-.006-abs(rr*math.sin(aa))*.2,min(z,.95)))
        show(o,f0,int(f0+T))
    for i in range(30): q=random.Random(50+i); z=q.uniform(.25,.95); s_=q.choice((-1,1)); o=bolt((s_*.03,-.05,z),(s_*.118,-.05,z+q.uniform(-.05,.05)),i,sp,.0028,.016); f0=a+27+i//2; show(o,f0,f0+2)
elif n>5: exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'more.py')).read(),'more.py','exec'))
else:
    from PIL import Image, ImageDraw, ImageFont
    im=Image.new('RGB',(1024,1024),(226,208,168)); d=ImageDraw.Draw(im); q=random.Random(3)
    for i in range(1500): x,y=q.random()*1024,q.random()*1024; s=q.random()*3; c=q.randint(-14,8); d.ellipse((x,y,x+s,y+s),fill=(214+c,194+c,150+c))
    fnt='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; ft=lambda s:ImageFont.truetype(fnt,s) if os.path.exists(fnt) else ImageFont.load_default(s); ink=(28,20,14); A=lambda v:math.radians(200-v*220)
    for i in range(51):
        an=A(i/50); r0=392; r1=332 if i%10==0 else (352 if i%5==0 else 370); d.line([(512+r1*math.cos(an),560-r1*math.sin(an)),(512+r0*math.cos(an),560-r0*math.sin(an))],fill=ink,width=9 if i%10==0 else 5)
        if i%10==0: d.text((512+278*math.cos(an),560-278*math.sin(an)),('%.1f'%(i/50)).replace('0.0','0').replace('1.0','1'),font=ft(58),fill=ink,anchor='mm')
    d.arc((120,168,904,952),160,380,fill=ink,width=7); d.text((512,760),'VOLTS',font=ft(74),fill=ink,anchor='mm'); fp=os.path.join(os.path.dirname(os.path.abspath(__file__)),'face.png'); im.save(fp)
    table(); cam=Cam(.5); e0=bpy.data.objects.new('meter',None); bpy.context.collection.objects.link(e0); e0.location=(.0,-.75,.50); e0.rotation_euler=(1.34,0,0)
    bk=plain('bakelite',(.012,.009,.008),.22,0,14); br=plain('brass',(.80,.52,.20),.25,1,18)
    parts=[lathe('body',curve([(0,-.34),(.42,-.34),(.47,-.3),(.48,-.05),(.48,.0)],6),bk,96),lathe('bezel',curve([(.42,.0),(.425,.05),(.45,.075),(.48,.06),(.495,.0),(.49,-.05)],8),br,128)]
    fm=M('face',.7); ti=fm.t.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(fp); mp=fm.t.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.5,.5,0); mp.inputs['Scale'].default_value=(1.18,1.18,1); fm.link(fm.co,mp.inputs[0]); fm.link(mp.outputs[0],ti.inputs[0]); fm.set('Base Color',ti.outputs[0]); parts.append(lathe('face',[(0,.0),(.43,.0)],fm.m,96))
    nd=obj('needle',[(-.009,-.07,0),(.009,-.07,0),(.0015,.30,0),(-.0015,.30,0),(-.009,-.07,.008),(.009,-.07,.008),(.0015,.30,.008),(-.0015,.30,.008)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],plain('red',(.55,.02,.01),.35),False); nd.location=(0,-.04,.02); hub=cyl('hub',.03,.0,.045,br); hub.location=(0,-.04,0); parts+=[nd,hub]
    gm=glass('gl',(1.,1.,1.),1.45); gd=lathe('glass',curve([(0,.075),(.25,.068),(.43,.045)],8),gm,64); gd.visible_shadow=False; gd.hide_render=True; parts.append(gd)
    for o in parts: o.parent=e0
    for x in (-.24,.24): bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=.16,location=(x,-.62,.965)); bpy.context.object.data.materials.append(br)
    j=jar(); j.location=(.42,1.05,0); r=rod(); r.location=(.42,1.05,.3); p=plug(); p.location=(.42,1.05,1.29); red=plain('wr',(.42,.02,.012),.4); blk=plain('wb',(.015,.015,.017),.4)
    tube('w1',[(.24,-.62,1.03),(.55,-.35,1.35),(.75,.4,1.55),(.42,1.05,1.48)],.02,red); tube('w2',[(-.24,-.62,1.03),(-.7,-.1,1.35),(-.35,.7,1.6),(.27,.98,1.36)],.02,blk)
    sp=emit('sp',(.05,.35,1.),7); L=point((.42,.85,1.6),0,(.12,.45,1),.05)
    for i in range(14): q=random.Random(i); aa=q.random()*6.28; o=bolt((.42,1.03,1.46),(.42+.2*math.cos(aa),1.05+.2*math.sin(aa),1.33),i,sp,.006); f0=a+7+int(i*2.2); show(o,f0,f0+2)
    for f in F:
        x=u(f); k=1-math.exp(-max(0,x-.28)*7)*math.cos(max(0,x-.28)*17); v=.5*k+.008*noise.noise(V((f*.8,0,0))); move(nd,f,rot=(0,0,A(v)-math.pi/2)); val(L.data,f,22*smooth(.25,.4,x)*(1+.7*noise.noise(V((f*1.1,3,0)))),'energy')
        e=out(.1,.75,x); e2=smooth(0,1.6,x); cam.key(f,(lerp(-.75,-.28,e2),lerp(-5.6,-4.2,.7*e+.3*e2),lerp(1.5,1.15,e2)),(lerp(.12,.1,e),0,lerp(.86,.80,e)),60,(0,-.82,.5))
S.render.engine='CYCLES'; c=S.cycles; c.samples=int(os.environ.get('SPP',40)); c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=5; c.transparent_max_bounces=10; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.denoiser="OPENIMAGEDENOISE"; c.denoising_prefilter="FAST"; c.denoising_quality="BALANCED"
r=S.render; r.resolution_x=W; r.resolution_y=W*16//9; r.fps=24; r.use_motion_blur=not os.environ.get('NOMB'); r.motion_blur_shutter=.45; r.use_persistent_data=True; r.image_settings.file_format='JPEG'; r.image_settings.quality=96
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.25
sel=sys.argv[3] if len(sys.argv)>3 else ''; fr=range(a,b) if not sel else [int(x) for x in sel.split(',')]; o=os.environ.get('OUT','frames'); os.makedirs(o,exist_ok=True)
import time
for f in fr:
    p=os.path.abspath(f'{o}/{f:04d}.jpg')
    if os.path.exists(p) and not sel: continue
    t=time.time(); S.frame_set(f); [k_(f) for k_ in TICK]; r.filepath=p[:-4]+'_tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(r.filepath,p); print('FRAME',f,round(time.time()-t,1),flush=True)
