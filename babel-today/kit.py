# models and materials for "Rebuild the Tower of Babel today" (1 unit = 1 m, front = -y)
import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../seasons'))
from world import *
def brick(name,c1,c2,mortar,w=1.5,h=.55,glow_=None,bumpk=.5):
    m=Mat(name); s=m.n('SeparateXYZ'); m.put(s.inputs[0],m.obj); nn=m.n('SeparateXYZ'); m.put(nn.inputs[0],m.geo.outputs['Normal']); side=m.m('GREATER_THAN',m.m('ABSOLUTE',nn.outputs[0]),.7); top=m.m('GREATER_THAN',m.m('ABSOLUTE',nn.outputs[2]),.7)
    u=m.m('ADD',m.m('MULTIPLY',s.outputs[0],m.m('SUBTRACT',1.,side)),m.m('MULTIPLY',s.outputs[1],side)); c=m.n('CombineXYZ'); m.put(c.inputs[0],u); m.put(c.inputs[1],s.outputs[2])
    b=m.n('TexBrick'); m.put(b.inputs['Vector'],c.outputs[0]); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=w; b.inputs['Row Height'].default_value=h; b.inputs['Mortar Size'].default_value=.05; b.inputs['Mortar Smooth'].default_value=.3
    for k,v in (('Color1',c1),('Color2',c2),('Mortar',mortar)): b.inputs[k].default_value=(*v,1)
    n=m.noise(m.obj,.12,5,.65); n2=m.noise(m.obj,2.5,4); col=m.mix(m.m('MULTIPLY',m.ss(n,.42,.72),.45),b.outputs[0],tuple(x*.42 for x in c1)); col=m.mix(top,col,m.mix(n2,(.50,.33,.18),(.36,.22,.12))); col=m.mix(m.m('MULTIPLY',n2,.25),col,(.08,.05,.03))
    m.set('Base Color',col); m.set('Roughness',.85); m.bump(m.m('ADD',m.m('MULTIPLY',m.m('SUBTRACT',1.,b.outputs[1]),m.m('SUBTRACT',1.,top)),m.m('MULTIPLY',n2,.35)),bumpk,.12); return m.mat
clay=brick('clay',(.52,.225,.082),(.40,.15,.05),(.26,.165,.10)); clay2=brick('clay2',(.62,.33,.145),(.50,.24,.095),(.33,.24,.16)); blue=brick('blue',(.02,.10,.36),(.03,.16,.46),(.05,.07,.12)); 
trim=paint('trim',(.66,.47,.29),.8,0,.4,(.25,.15,.08),snow=0,sc=.4); gold=paint('gold',(.85,.55,.14),.28,.9,.25,snow=0); yel=paint('yel',(.85,.47,.02),.42,.1,.4,snow=0,sc=.5); red=paint('red',(.62,.05,.025),.42,.1,.35,snow=0,sc=.5); wht=paint('wht',(.72,.71,.68),.5,0,.4,snow=0); steel=paint('steel',(.20,.21,.23),.45,.7,.4,snow=0); rub=paint('rub',(.022,.022,.024),.85,0,.4,(.3,.2,.11),snow=0); conc=paint('conc',(.44,.42,.38),.85,0,.5,snow=0,sc=.5); vest=paint('vest',(.95,.24,.02),.6,0,.1,snow=0); hat=paint('hat',(.95,.72,.05),.4,0,0,snow=0); jean=paint('jean',(.035,.06,.13),.85,0,.1,snow=0); skin=paint('skin',(.36,.19,.11),.6,0,0,snow=0); leaf=paint('leaf',(.075,.15,.035),.7,0,.4,snow=0); bark=paint('bark',(.20,.13,.08),.9,0,.5,snow=0); glass=paint('glass',(.02,.03,.04),.08,.3,.1,snow=0)
TIER=[(91.5,33),(78,18),(60,6),(51,6),(42,6),(33,6),(24,15)]; Z0=[sum(h for _,h in TIER[:i]) for i in range(8)]
def meshes(b,bev=0): return [(o.data,bpy.data.objects.remove(o))[0] for o in b.done(bev)]
def inst(ms,loc,rz=0,parent=None):
    e=empty('i',loc,parent); e.rotation_euler=(0,0,rz)
    for me in ms: o=bpy.data.objects.new('i',me); C.objects.link(o); o.parent=e
    return e
def chunk(w,h,mat,d=5):                                  # wall piece, outer face at y=0, base z=0, centred on x
    b=B('ch'); b.box(mat,(0,d/2,h/2),(w-.12,d,h)); n=max(1,round(w/5)); s=w/n
    for i in range(n): x=-w/2+s*(i+.5); b.box(mat,(x,-.45,h/2-.4),(s*.46,.9,h-.8)); b.box(trim,(x,-.45,h-1.6),(s*.52,1.2,.5))
    b.box(trim,(0,d/2-.55,h-.35),(w-.05,d+1.4,.7)); b.box(mat,(0,-.2,h+.5),(w-.12,.9,1.)); k=max(2,round(w/1.9))
    for i in range(k): b.box(mat,(-w/2+w/k*(i+.5),-.2,h+1.4),(w/k*.55,.9,.9))
    return meshes(b)
def tier(i,mat,parent=None,seg=10.):                     # returns (chunk empties, centre fill)
    W_,h=TIER[i]; n=max(2,round(W_/seg)); w=W_/n; ms=chunk(w,h,mat); out=[]
    for s in range(4):
        a=s*math.pi/2; 
        for j in range(n): x=-W_/2+w*(j+.5); out.append(inst(ms,(x*math.cos(a)+W_/2*math.sin(a),x*math.sin(a)-W_/2*math.cos(a),Z0[i]),a,parent))
    b=B('fill'); b.box(mat,(0,0,Z0[i]+h/2),(W_-7,W_-7,h-.1)); f=b.done(0)
    for o in f: o.parent=parent
    return out,f
def stairs():
    b=B('st'); y0,y1=-45.8,-104; n=60
    for i in range(n): t=(i+.5)/n; b.box(trim,(0,lerp(y1,y0,t),33*t/2),(10,(y0-y1)/n+.02,33*t))
    for s in (-1,1):
        v=[(s*6.6-1.5,y1-1,0),(s*6.6+1.5,y1-1,0),(s*6.6+1.5,y0,0),(s*6.6-1.5,y0,0),(s*6.6-1.5,y1-1,1.8),(s*6.6+1.5,y1-1,1.8),(s*6.6+1.5,y0,35),(s*6.6-1.5,y0,35)]; b.hexa(clay2,v)
        for k in range(24): t=(k+.5)/24; b.box(trim,(s*45.7-s*37*t*.0-s*lerp(0,37,t),-49.2,33*t/2),(37/24+.02,6,33*t))
        v=[(s*46,-52.8,0),(s*8,-52.8,0),(s*8,-51.9,0),(s*46,-51.9,0),(s*46,-52.8,1.5),(s*8,-52.8,34.5),(s*8,-51.9,34.5),(s*46,-51.9,1.5)]; b.hexa(clay2,v if s<0 else [v[i] for i in (1,0,3,2,5,4,7,6)])
    return b.done(0)
def temple(parent=None):
    b=B('tp'); W_,h=TIER[6]; b.box(blue,(0,0,h/2),(W_,W_-3,h))
    for s in range(4):
        a=s*math.pi/2; c_,s_=math.cos(a),math.sin(a); d=(W_-3)/2 if s%2==0 else W_/2
        for j in range(5): x=(j-2)*4.6; b.box(blue,(x*c_+d*s_,x*s_-d*c_,h/2),(2.,2.,h-.6) ,(0,0,a)); b.box(gold,(x*c_+d*s_,x*s_-d*c_,h-1.3),(2.3,2.3,.5),(0,0,a))
    b.box(gold,(0,0,h+.2),(W_+1.4,W_-1.6,.9)); b.box(rub,(0,-(W_-3)/2-.1,4),(3.4,.6,8)); b.box(gold,(0,-(W_-3)/2-.02,4.3),(4.2,.5,8.8))
    for i in range(9):
        for y in (-1,1): b.box(gold,(-W_/2+W_/9*(i+.5),y*(W_-2.4)/2,h+1.2),(1.3,.8,1.4))
    o=b.done(.0); [setattr(x,'parent',parent) for x in o]; return o
def lattice(b,mat,p,q,w,r=.09,step=None,up=(0,0,1)):     # square truss from p to q
    p,q=V(p),V(q); d=(q-p); L=d.length; d.normalize(); u=d.cross(V(up) if abs(d.dot(V(up)))<.9 else V((1,0,0))).normalized(); v=d.cross(u); n=max(2,round(L/(step or w*1.15))); K=[(1,1),(-1,1),(-1,-1),(1,-1)]
    P=lambda i,k:p+d*(L*i/n)+(u*K[k%4][0]+v*K[k%4][1])*w/2
    for k in range(4):
        b.cyl(mat,P(0,k),P(n,k),r,seg=5)
        for i in range(n): b.cyl(mat,P(i,k+(i%2)),P(i+1,k+1-(i%2)),r*.55,seg=4); b.cyl(mat,P(i,k),P(i,k+1),r*.5,seg=4)
def pallet(b,x,y,z,mat=None,s=1.):
    b.box(bark,(x,y,z+.1*s),(2.4*s,2.4*s,.2*s)); b.box(mat or clay,(x,y,z+1.2*s),(2.2*s,2.2*s,2.*s))
def towercrane(loc,h,jib=62,mat=None,rz=0,drop=30,reach=44,ld=2.2):    # returns the slewing empty
    mat=mat or yel; b=B('tc',empty('tc',loc)); b.box(conc,(0,0,.6),(7,7,1.2)); lattice(b,mat,(0,0,1),(0,0,h),2.2,.14,2.6); b.done(0)
    e=empty('sl',(loc[0],loc[1],loc[2]+h)); e.rotation_euler=(0,0,rz); b=B('tj',e); b.cyl(steel,(0,0,-.2),(0,0,.9),1.7,seg=18); b.box(mat,(0,0,1.8),(2.6,2.6,1.8)); lattice(b,mat,(1,0,2.6),(jib,0,2.6),1.7,.10,2.2); lattice(b,mat,(-1,0,2.4),(-18,0,2.4),1.6,.10,2.); lattice(b,mat,(0,0,2.6),(0,0,11),1.5,.10,1.7)
    for x in (jib*.42,jib*.86,-17): b.cyl(steel,(0,0,11),(x,0,3.4),.06,seg=4)
    b.box(conc,(-16.5,0,.6),(3.4,2.4,3.4)); b.box(wht,(2.4,-1.9,1.1),(2.2,1.6,2.3)); b.box(glass,(2.9,-1.95,1.4),(1.5,1.66,1.2))
    b.box(red,(reach,0,1.5),(1.8,1.6,.5))
    for s in (-.4,.4): b.cyl(steel,(reach,s,1.4),(reach,s,-drop+3),.045,seg=4)
    b.box(red,(reach,0,-drop+2.6),(1.,1.,1.1)); [b.cyl(steel,(reach,0,-drop+2.2),(reach+x*ld,y*ld*.9,-drop-1),.04,seg=4) for x in (-1,1) for y in (-1,1)]; pallet(b,reach,0,-drop-1-2.2*ld,None,ld); b.done(0); return e
def crawler(loc,rz,boom=52,ang=1.15,drop=20,load=2.):
    e=empty('cr',loc); e.rotation_euler=(0,0,rz); b=B('cr',e)
    for s in (-1,1):
        b.box(rub,(0,s*2.7,.75),(8.2,1.15,1.1)); b.cyl(rub,(-4.1,s*2.7-.57,.75),(-4.1,s*2.7+.57,.75),.55); b.cyl(rub,(4.1,s*2.7-.57,.75),(4.1,s*2.7+.57,.75),.55); b.box(steel,(0,s*3.3,.75),(7.,.08,.5)); [b.box(rub,(-3.9+i*.52,s*2.7,1.33),(.3,1.2,.12)) for i in range(16)]; [b.cyl(steel,(-3+i*1.5,s*3.3-.02,.5),(-3+i*1.5,s*3.3+.12,.5),.34,seg=12) for i in range(5)]
    b.box(steel,(0,0,1.2),(4,4.4,.9)); b.cyl(steel,(0,0,1.5),(0,0,2.1),1.6); b.box(yel,(-2.2,0,3.3),(6.8,3.7,2.3)); b.box(conc,(-6.1,0,3.),(1.9,4.4,2.6)); [b.box(steel,(-3.2+i*.8,-1.87,3.4),(.5,.06,1.3)) for i in range(4)]
    b.box(yel,(2.5,-2.5,3.4),(2.3,1.6,2.6)); b.box(glass,(2.62,-2.53,3.75),(2.2,1.64,1.5)); tip=(2.+boom*math.cos(ang),0,2.6+boom*math.sin(ang)); lattice(b,yel,(2.,0,2.6),tip,1.7,.13,2.); b.cyl(steel,(-4.5,.6,4.4),(-3.6,.6,8.4),.12); b.cyl(steel,(-3.6,.6,8.4),tip,.05,seg=4); b.cyl(steel,(-3.6,-.6,8.4),tip,.05,seg=4); b.cyl(steel,(-4.5,-.6,4.4),(-3.6,-.6,8.4),.12)
    b.cyl(steel,tip,(tip[0],0,tip[2]-drop),.05,seg=4); b.box(red,(tip[0],0,tip[2]-drop),(.9,.6,1.3)); [b.cyl(steel,(tip[0],0,tip[2]-drop),(tip[0]+x*load,y*load,tip[2]-drop-3),.04,seg=4) for x in (-1,1) for y in (-1,1)]; pallet(b,tip[0],0,tip[2]-drop-3-2.2*load,None,load); b.done(.03); return e
def truck(loc,rz,col=None):                              # brick lorry; drives along local +x
    col=col or red; e=empty('tr',loc); e.rotation_euler=(0,0,rz); b=B('tr',e); b.box(steel,(-1.4,0,1.05),(9.6,1.2,.4)); b.box(col,(3.9,0,2.1),(2.2,2.5,2.4)); b.box(glass,(4.72,0,2.65),(.62,2.2,.95)); b.box(glass,(4.15,0,2.65),(1.1,2.54,.8)); b.box(steel,(5.05,0,1.),(.25,2.55,.6)); b.box(steel,(5.02,0,1.65),(.1,1.5,.6)); [b.cyl(wht,(5.12,s*.95,1.05),(5.2,s*.95,1.05),.17,seg=12) for s in (-1,1)]
    b.box(steel,(-2.,0,1.45),(7.8,2.6,.22)); [pallet(b,-4.7+i*2.5,0,1.5,(clay,clay2)[i%2],.98) for i in range(3)]; b.cyl(steel,(2.65,1.1,1.5),(2.65,1.1,3.9),.09)
    ws=[]
    for x in (3.7,-3.2,-4.6):
        for s in (-1,1): w=empty('w',(x,s*1.08,.55),e); q=B('w',w); q.cyl(rub,(0,-.17,0),(0,.17,0),.55,seg=22); q.cyl(wht,(0,-.19,0),(0,.19,0),.27,seg=8); q.done(.03); ws.append(w)
    b.done(.04); return e,ws
WK=None
def worker(loc,rz=0,arm=0,s=1.):
    global WK
    if WK is None:
        WK=[]
        for a in (0,1):
            b=B('wk'); [b.cyl(jean,(0,y*.12,0),(0,y*.10,.85),.085,.11,10) for y in (-1,1)]; [b.box(bark,(.05,y*.12,.05),(.3,.13,.12)) for y in (-1,1)]; b.cyl(vest,(0,0,.82),(0,0,1.45),.2,.23,14); b.ring(hat,(0,0,1.1),(0,0,1),.215,.03,14,6); b.cyl(skin,(0,0,1.42),(0,0,1.56),.075); b.dome(skin,(0,0,1.62),.12,(1,1,1.15),14,6,-1.2); b.dome(hat,(0,0,1.68),.155,(1.05,1,.95),16,6); b.cyl(hat,(.03,0,1.68),(.03,0,1.70),.2,seg=16)
            for y in (-1,1): e=((.05,y*.33,1.1),(.12,y*.3,.85)) if not a or y>0 else ((.12,y*.42,1.62),(.18,y*.38,1.95)); b.cyl(vest,(0,y*.25,1.38),e[0],.075,.065,10); b.cyl(skin,e[0],e[1],.055,.05,10)
            WK.append(meshes(b))
    o=inst(WK[arm],loc,rz); o.scale=(s,s,s); return o
PL=None
def palm(loc,s=1.,rz=0):
    global PL
    if PL is None:
        b=B('pl'); p=V((0,0,0)); q=random.Random(3)
        for i in range(12): n_=V((.35*math.sin(i*.2),0,(i+1)*.75)); b.cyl(bark,p,n_,.27-.008*i,.21-.006*i,9); p=n_
        for i in range(22):
            a=i*2.399; el=lerp(1.1,-.35,i/22); P=p.copy(); d=V((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)))
            for k in range(9):
                Q=P+d*.42; w=V((-math.sin(a),math.cos(a),0)); L=.62*math.sin((k+1.2)/10*3.14)**.6
                b.raw(leaf,[P-w*L-V((0,0,L*.4)),P,Q,Q-w*L*.95-V((0,0,L*.4))],[(0,1,2,3)]); b.raw(leaf,[P,P+w*L-V((0,0,L*.4)),Q+w*L*.95-V((0,0,L*.4)),Q],[(0,1,2,3)]); P=Q; d=(d+V((0,0,-.17))).normalized()
        PL=meshes(b)
    e=inst(PL,loc,rz); e.scale=(s,s,s); return e
# ---------- ground ----------
def gz(x,y):
    r=math.hypot(x,y); n=noise.noise(V((x*.006,y*.006,2))); k=smooth(105,330,r); z=k*(7*n+2.5*noise.noise(V((x*.02,y*.02,5))))+.25*noise.noise(V((x*.09,y*.09,1)))*smooth(60,120,r)
    z+=smooth(1500,4500,r)*(60*max(0,noise.noise(V((x*.0009,y*.0009,8)))+.12)); return z-1.*smooth(140,170,y)*(1-smooth(300,340,y))*6
def ground():
    na,nr=300,230; rr=[0.]+[4*(9000/4)**(j/nr) for j in range(nr+1)]; v=[(0,0,0)]+[(r*math.cos(i/na*6.28319),r*math.sin(i/na*6.28319),0) for r in rr[1:] for i in range(na)]; v=[(x,y,gz(x,y)) for x,y,_ in v]
    f=[(0,1+i,1+(i+1)%na) for i in range(na)]+[(1+j*na+i,1+(j+1)*na+i,1+(j+1)*na+(i+1)%na,1+j*na+(i+1)%na) for j in range(nr) for i in range(na)]; me=bpy.data.meshes.new('g'); me.from_pydata(v,[],f); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('g',me); C.objects.link(o)
    m=Mat('sand'); n1=m.noise(m.pos,.02,6,.6); n2=m.noise(m.pos,.6,6,.65); n3=m.noise(m.pos,9,3); wv=m.n('TexWave'); wv.inputs['Scale'].default_value=.55; wv.inputs['Distortion'].default_value=7; wv.inputs['Detail'].default_value=2; m.put(wv.inputs[0],m.pos); s=m.n('SeparateXYZ'); m.put(s.inputs[0],m.pos)
    c=m.mix(m.ss(n1,.3,.7),(.66,.27,.062),(.78,.37,.10)); c=m.mix(m.m('MULTIPLY',m.ss(n2,.5,.75),.5),c,(.42,.18,.05)); c=m.mix(m.m('MULTIPLY',n3,.22),c,(.20,.11,.05)); near=m.m('SUBTRACT',1.,m.ss(m.n('CameraData').outputs['View Distance'],30.,160.))
    gr=m.m('MULTIPLY',m.m('SUBTRACT',1.,m.ss(m.m('ABSOLUTE',m.m('SUBTRACT',m.m('ADD',s.outputs[1],m.m('MULTIPLY',n1,90)),285)),95.,170.)),m.ss(n2,.36,.52)); c=m.mix(gr,c,(.10,.16,.045)); m.set('Base Color',c); m.set('Roughness',.95); m.set('Specular IOR Level',.2); m.bump(m.m('ADD',m.m('MULTIPLY',wv.outputs[1],m.m('MULTIPLY',near,.5)),m.m('ADD',n2,m.m('MULTIPLY',n3,.2))),.55,.25); me.materials.append(m.mat)
    m=Mat('river'); w=m.noise(m.pos,.25,4); m.set('Base Color',(.02,.12,.13)); m.set('Roughness',.08); m.bump(w,.25,.4); me=bpy.data.meshes.new('rv'); me.from_pydata([(-9000,150,-3),(9000,150,-3),(9000,330,-3),(-9000,330,-3)],[],[(0,1,2,3)]); me.materials.append(m.mat); C.objects.link(bpy.data.objects.new('rv',me))
# ---------- puffs ----------
PM={}
def puffm(name,c,k,lo=.28,hi=.68,pw=2.2):
    m=Mat(name); lw=m.n('LayerWeight'); lw.inputs[0].default_value=.5; fc=m.m('SUBTRACT',1.,lw.outputs['Facing']); oi=m.n('ObjectInfo'); q=m.n('VectorMath',operation='ADD'); cx=m.n('CombineXYZ'); m.put(cx.inputs[0],m.m('MULTIPLY',oi.outputs['Random'],50)); m.put(q.inputs[0],m.obj); m.put(q.inputs[1],cx.outputs[0]); nn=m.noise(q.outputs[0],1.7,5,.62)
    m.set('Base Color',c); m.set('Roughness',1.); m.set('Specular IOR Level',0.); m.set('Alpha',m.m('MULTIPLY',m.m('MULTIPLY',m.m('POWER',fc,pw),m.ss(nn,lo,hi)),m.m('MULTIPLY',oi.outputs['Alpha'],k)))
    if not PM: 
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1); po=bpy.context.object; me=po.data
        for vv in me.vertices: vv.co*=1+.38*noise.fractal(vv.co*1.3,1.,2.,4)
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); bpy.data.objects.remove(po); PM['_']=me
    a=PM['_'].copy(); a.materials.append(m.mat); PM[name]=a; return a
def puff(me,q): o=bpy.data.objects.new('pf',me); C.objects.link(o); o.rotation_euler=(q.random()*6,q.random()*6,q.random()*6); return o
def burst(me,F,f0,src,n,vel,r0,r1,life,q,al=1.,g=0.,jit=1.):   # puffs thrown from src at frame f0; vel(q)->V
    for i in range(n):
        o=puff(me,q); v=vel(q); p0=V(src(q) if callable(src) else src); d=q.uniform(0,2.5*jit); lf=life*q.uniform(.7,1.2); s=q.uniform(.7,1.3)
        for f in F:
            a=(f-f0-d)/FPS; u=a/lf; o.location=p0+v*(1-math.exp(-max(a,0)*2.2))/2.2+V((0,0,g*max(a,0))); r=s*lerp(r0,r1,max(0,min(1,u))**.5); o.scale=(r,r,r); o.color=(1,1,1,al*(0 if a<0 or u>1 else smooth(0,.06,u)*(1-smooth(.45,1,u)))); [o.keyframe_insert(z,frame=f) for z in ('location','scale','color')]; o.hide_render=(a<-.1 or u>1.05); o.keyframe_insert('hide_render',frame=f)
def label(txt,size,col=(.0,.42,1.),k=1.7):
    m=glow('lb'+txt,col,k); cu=bpy.data.curves.new('t','FONT'); cu.body=txt; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=size*.05; cu.font=bpy.data.fonts.load('/usr/share/fonts/truetype/'+next(p for p in ('open-sans/OpenSans-ExtraBold.ttf','liberation/LiberationSans-Bold.ttf','dejavu/DejaVuSans-Bold.ttf') if os.path.exists('/usr/share/fonts/truetype/'+p))); cu.materials.append(m); o=bpy.data.objects.new('t',cu); C.objects.link(o); c2=cu.copy(); c2.offset=size*.045; c2.extrude=size*.01; c2.materials.clear(); c2.materials.append(glow('lbk'+txt,(.0,.012,.05),.4)); o2=bpy.data.objects.new('tb',c2); C.objects.link(o2); o2.parent=o; o2.location=(0,0,-size*.12); o.visible_shadow=o2.visible_shadow=False; return o,m
# ---------- light, sky, camera, render ----------
def sky(lo=(.42,.66,.92),hi=(.018,.115,.50),cloud=.55,sun=(-.60,-.62,.52),haze=.00013,hc=(.66,.72,.80),cs=1.,cyoff=0.):
    W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; w=NT(W.node_tree); bg=W.node_tree.nodes['Background']; dr=w.n('TexCoord').outputs['Generated']; sz=w.n('SeparateXYZ'); w.put(sz.inputs[0],dr); zz=w.m('MAXIMUM',sz.outputs[2],0.); g=w.mix(w.m('POWER',zz,.6),lo,hi)
    cv=w.n('CombineXYZ'); d=w.m('ADD',zz,.22); w.put(cv.inputs[0],w.m('DIVIDE',sz.outputs[0],d)); w.put(cv.inputs[1],w.m('ADD',w.m('DIVIDE',sz.outputs[1],d),cyoff)); cn=w.noise(cv.outputs[0],1.25*cs,9,.52); o2=w.n('VectorMath',operation='ADD'); w.put(o2.inputs[0],cv.outputs[0]); o2.inputs[1].default_value=(.07,.08,0); cn2=w.noise(o2.outputs[0],1.25*cs,9,.52); shade=w.ss(w.m('SUBTRACT',cn2,cn),-.05,.06)
    cc=w.mix(shade,(1.15,1.13,1.10),(.52,.60,.72)); w.put(bg.inputs[0],w.mix(w.m('MULTIPLY',w.ss(cn,cloud,cloud+.075),w.ss(zz,.02,.10)),g,cc)); bg.inputs[1].default_value=.8
    sl=bpy.data.lights.new('sun','SUN'); so=bpy.data.objects.new('sun',sl); C.objects.link(so); sl.angle=.012; sl.energy=5.6; sl.color=(1.,.90,.74); so.rotation_mode='QUATERNION'; so.rotation_quaternion=V(sun).to_track_quat('Z','Y'); he.inputs[0].default_value=(*hc,1); he.inputs[1].default_value=.85; hd.node.outputs[0].default_value=haze
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); C.objects.link(cam); S.camera=cam; cam.rotation_mode='QUATERNION'; cd.clip_end=60000; cd.clip_start=.05; cd.sensor_fit='VERTICAL'; cd.sensor_height=36
def path(K,f,mono=False):                                           # K=(frame, position, look, lens)
    i=max(0,min(len(K)-2,sum(f>=k[0] for k in K)-1)); a,b=K[i],K[i+1]; p,n=K[max(0,i-1)],K[min(len(K)-1,i+2)]; d=b[0]-a[0]; u=(f-a[0])/d; fl=lambda k:[*k[1],*k[2],k[3]]; o=[]
    for q0,q1,q2,q3 in zip(fl(p),fl(a),fl(b),fl(n)): m1=(q2-q0)/(b[0]-p[0])*d; m2=(q3-q1)/(n[0]-a[0])*d; c=q2-q1; m1,m2=[0. if m*c<=0 else math.copysign(min(abs(m),3*abs(c)),c) for m in (m1,m2)] if mono else (m1,m2); o.append((2*u**3-3*u**2+1)*q1+(u**3-2*u**2+u)*m1+(-2*u**3+3*u**2)*q2+(u**3-u**2)*m2)
    return o
def shoot(K,F,shake=lambda f:0.,hand=.05,fstop=None,focus=None,mono=False):      # mono: the path never overshoots a key
    if os.environ.get('CAMLOG'): zs=[(round(path(K,f,mono)[2],2),f) for f in F]; print('CAMZ',min(zs),max(zs),'of',len(F),flush=True); os._exit(0)
    for f in F:
        a=path(K,f,mono); n=lambda k,s=1.:noise.noise(V((f*.06*s,k,0))); s=shake(f); P=V(a[:3])+V((n(1),n(2),n(3)))*hand+V((n(7,14),n(8,14),n(9,14)))*s; L=V(a[3:6])+V((n(4,14),0,n(5,14)))*s*1.4; cam.location=P; cam.rotation_quaternion=(L-P).to_track_quat('-Z','Y'); [cam.keyframe_insert(k,frame=f) for k in ('location','rotation_quaternion')]; keyf(cd,f,a[6],'lens')
        if fstop: cd.dof.use_dof=True; cd.dof.aperture_fstop=fstop; keyf(cd.dof,f,focus(f) if focus else (L-P).length,'focus_distance')
def face(o,f):
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=cam.rotation_quaternion; o.keyframe_insert('rotation_quaternion',frame=f)
def render(W_,LIST,OUT,base=0):
    r=S.render; r.engine='CYCLES'; r.resolution_x=W_; r.resolution_y=W_*16//9; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; r.use_motion_blur=True; r.motion_blur_shutter=.4; r.use_persistent_data=True; r.fps=24
    c=S.cycles; c.samples=int(os.environ.get('SPP',10)); c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=int(os.environ.get('TB',16)); c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=.12
    for m_ in bpy.data.materials: m_.cycles.emission_sampling='NONE'
    import time; print('objects',len(bpy.data.objects),flush=True)
    for f in LIST: t=time.time(); S.frame_set(f); g_=f+base; r.filepath=os.path.abspath(f'{OUT}/_tmp{g_:04d}.jpg'); bpy.ops.render.render(write_still=True); os.replace(r.filepath,f'{OUT}/{g_:04d}.jpg'); print('FRAME',g_,round(time.time()-t,1),flush=True)
