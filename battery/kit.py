# Modelling / material helpers for Blender (bpy) + Cycles. 1 unit = 10 cm.
import bpy, math, random
from mathutils import Vector, noise
R=random.Random(7); import os; DET=float(os.environ.get('DET',5))
def smooth(a,b,t): x=max(0,min(1,(t-a)/(b-a))); return x*x*(3-2*x)
def lerp(a,b,x): return a+(b-a)*x
def out(a,b,t): x=max(0,min(1,(t-a)/(b-a))); return 1-(1-x)**3
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.world=bpy.data.worlds.new('W'); return s
def obj(name,v,f,mat=None,sm=True):
    m=bpy.data.meshes.new(name); m.from_pydata(v,[],f); m.validate(); m.update()
    if sm: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o)
    if mat: m.materials.append(mat)
    return o
def curve(pts,n):                                   # Catmull-Rom through (r,z) points
    P=[pts[0]]+pts+[pts[-1]]; o=[]
    for i in range(1,len(P)-2):
        for k in range(n):
            t=k/n; o.append(tuple(.5*(2*P[i][c]+(P[i+1][c]-P[i-1][c])*t+(2*P[i-1][c]-5*P[i][c]+4*P[i+1][c]-P[i+2][c])*t*t+(3*P[i][c]-P[i-1][c]-3*P[i+1][c]+P[i+2][c])*t**3) for c in (0,1)))
    return o+[pts[-1]]
def lathe(name,prof,mat,seg=128,a0=0,a1=2*math.pi,closed=False,warp=None,capmat=None):
    full=a1-a0>6.28; n=seg if full else seg+1; m=len(prof); v=[]; f=[]
    for i in range(n):
        a=a0+(a1-a0)*i/seg
        for r,z in prof:
            p=Vector((r*math.cos(a),r*math.sin(a),z)); v.append(warp(p) if warp else p)
    for i in range(seg):
        j=(i+1)%n
        for k in range(m if closed else m-1): l=(k+1)%m; f.append((i*m+k,j*m+k,j*m+l,i*m+l))
    nf=len(f)
    if not full and closed: f+= [tuple(range(m-1,-1,-1)),tuple(seg*m+k for k in range(m))]
    o=obj(name,v,f,mat); me=o.data
    if not full and closed:
        if capmat: me.materials.append(capmat)
        for p in me.polygons[-2:]: p.use_smooth=False; p.material_index=1 if capmat else 0
    return o
def cyl(name,r,z0,z1,mat,seg=48,bev=.01,warp=None,rows=1):
    side=[(r,z0+bev+(z1-z0-2*bev)*i/rows) for i in range(rows+1)]
    return lathe(name,[(0,z0),(r-bev,z0)]+side+[(r-bev,z1),(0,z1)],mat,seg,warp=warp)
def tube(name,pts,r,mat,res=6):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.resolution_u=16
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); c.materials.append(mat); return o
# ---------- materials ----------
class M:
    def __init__(s,name,rough=.6,metal=0):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.b.inputs['Roughness'].default_value=rough; s.b.inputs['Metallic'].default_value=metal; s.co=s.t.nodes.new('ShaderNodeTexCoord').outputs['Object']; s.last=None
    def link(s,a,b): s.t.links.new(a,b)
    def noise(s,scale,detail=8,rough=.6,stretch=None,dist=0):
        n=s.t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=min(detail,DET); n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; c=s.co
        if stretch: mp=s.t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; s.link(c,mp.inputs[0]); c=mp.outputs[0]
        s.link(c,n.inputs['Vector']); return n.outputs[0]
    def ramp(s,fac,stops):
        r=s.t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for i,(p,c) in enumerate(stops): e[i].position=p; e[i].color=(*c,1) if isinstance(c,tuple) else (c,c,c,1)
        s.link(fac,r.inputs[0]); return r.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s.t.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode
        for sock,x in ((n.inputs[0],f),(n.inputs[6],a),(n.inputs[7],b)):
            if isinstance(x,(int,float)): sock.default_value=x
            elif isinstance(x,tuple): sock.default_value=(*x,1)
            else: s.link(x,sock)
        return n.outputs[2]
    def bump(s,h,strength,dist=.02):
        b=s.t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; s.link(h,b.inputs['Height'])
        if s.last: s.link(s.last,b.inputs['Normal'])
        s.last=b.outputs[0]; s.link(s.last,s.b.inputs['Normal']); return s
    def set(s,k,x):
        i=s.b.inputs[k]
        if isinstance(x,(int,float)): i.default_value=x
        elif isinstance(x,tuple): i.default_value=(*x,1)
        else: s.link(x,i)
        return s
def clay():
    m=M('clay',.88); c=m.ramp(m.noise(2.6,10,.65,dist=.6),[(.3,(.15,.07,.035)),(.5,(.32,.17,.085)),(.72,(.50,.31,.17))])
    c=m.mix(m.ramp(m.noise(7,12,.7),[(.54,0.),(.70,.6)]),c,(.66,.55,.40)); c=m.mix(m.ramp(m.noise(4,8,.75,dist=1.5),[(.6,0.),(.72,.7)]),c,(.10,.06,.04))   # lime crust, soot
    c=m.mix(m.ramp(m.noise(70,3,.5),[(.62,0.),(.7,.6)]),c,(.12,.07,.04)); m.set('Base Color',c)
    m.bump(m.noise(5,10,.7),.5,.05); m.bump(m.noise(8,2,.5,(.6,.6,9)),.35,.02); m.bump(m.noise(60,6,.7),.5,.012); return m.m
def clay_cut():
    m=M('cut',.95); m.set('Base Color',m.ramp(m.noise(30,8,.7),[(.35,(.36,.16,.08)),(.65,(.62,.33,.18))])); m.bump(m.noise(50,6,.7),.6,.015); return m.m
def copper():
    m=M('copper',.32,1); g=m.ramp(m.noise(4.5,12,.7,dist=.8),[(.52,0.),(.66,1.)]); base=m.ramp(m.noise(6,8,.6,(1,1,.3)),[(.3,(.42,.13,.05)),(.65,(.95,.42,.20))])
    m.set('Base Color',m.mix(g,base,m.ramp(m.noise(22,8),[(.3,(.05,.22,.17)),(.7,(.22,.52,.42))]))); m.set('Metallic',m.mix(g,(1.,1.,1.),(0.,0.,0.))); m.set('Roughness',m.mix(g,(.3,.3,.3),(.9,.9,.9)))
    m.bump(g,.25,.01); m.bump(m.noise(26,8,.6),.25,.012); return m.m
def iron():
    m=M('iron',.8,.2); m.set('Base Color',m.ramp(m.noise(9,12,.75,(1,1,.5)),[(.3,(.05,.03,.025)),(.5,(.22,.08,.03)),(.7,(.48,.20,.07))])); m.bump(m.noise(16,12,.75),.9,.03); return m.m
def bitumen():
    m=M('bitumen',.38); m.set('Base Color',(.012,.010,.009)); m.bump(m.noise(9,8,.6),.7,.04); return m.m
def sand():
    m=M('sand',.95); c=m.ramp(m.noise(1.6,8,.6),[(.3,(.42,.26,.14)),(.7,(.68,.47,.28))]); c=m.mix(m.ramp(m.noise(95,3,.6),[(.4,.55),(.6,0.)]),c,(.20,.12,.07)); m.set('Base Color',c); m.bump(m.noise(14,8,.65),.4,.04); m.bump(m.noise(110,4,.7),.8,.012); return m.m
def wood():
    m=M('wood',.42); g=m.noise(3.2,10,.62,(.35,5,5),1.2); c=m.ramp(g,[(.28,(.035,.014,.007)),(.5,(.13,.055,.024)),(.72,(.26,.12,.055))]); m.set('Base Color',c); m.set('Roughness',m.ramp(m.noise(5,8,.6),[(.3,.3),(.7,.6)])); m.bump(g,.35,.02); m.bump(m.noise(20,8,.6,(.3,8,8)),.3,.008); return m.m
def plain(name,c,rough=.5,metal=0,noisy=0):
    m=M(name,rough,metal); m.set('Base Color',c)
    if noisy: m.bump(m.noise(noisy,6,.6),.3,.01); m.set('Roughness',m.ramp(m.noise(noisy/3,8,.6),[(.3,max(.05,rough-.12)),(.7,min(1,rough+.15))]))
    return m.m
def glass(name,c,ior=1.45,rough=0.):
    m=M(name,rough); m.set('Base Color',c); m.set('Transmission Weight',1.); m.b.inputs['IOR'].default_value=ior; return m.m
def emit(name,c,k):
    m=M(name); m.set('Base Color',(0.,0.,0.)); m.set('Emission Color',c); m.set('Emission Strength',k); return m.m
def outline(o,th=.012,c=(1.,.42,.02),k=3.2):          # glowing contour: inverted hull, only its back faces light up
    m=bpy.data.materials.new('outline'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; g=N('ShaderNodeNewGeometry'); a=N('ShaderNodeValue'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; e=N('ShaderNodeEmission'); tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); ou=N('ShaderNodeOutputMaterial')
    e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=k; L=t.links.new; L(g.outputs['Backfacing'],mu.inputs[0]); L(a.outputs[0],mu.inputs[1]); L(mu.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],ou.inputs[0])
    h=bpy.data.objects.new(o.name+'_hull',o.data.copy()); bpy.context.collection.objects.link(h); h.data.materials.clear(); h.data.materials.append(m); h.parent=o; me=h.data; nn=[v.normal.copy() for v in me.vertices]
    for v,q in zip(me.vertices,nn): v.co+=q*th
    h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False; a.outputs[0].default_value=0; return a.outputs[0]
# ---------- the artefact ----------
def jwarp(p,cut=False):
    n=noise.noise(p*3)*.02+noise.noise(p*9)*.006+math.sin(p.z*52+noise.noise(p*4)*2)*.0022; d=Vector((p.x,p.y,0)); r=d.length
    q=p+(d/r*n if r>.01 else Vector())
    if p.z>1.27: a=math.atan2(p.y,p.x); q.z-=max(0,noise.noise(Vector((math.cos(a)*2.2,math.sin(a)*2.2,3)))*.16)*(p.z-1.27)/.09+abs(noise.noise(Vector((math.cos(a)*9,math.sin(a)*9,1))))*.018*(p.z-1.27)/.09
    return q
OUT=[(0,0),(.24,0),(.31,.03),(.39,.2),(.435,.45),(.425,.7),(.36,.92),(.26,1.06),(.22,1.14),(.215,1.24),(.235,1.32),(.24,1.36)]
INN=[(.19,1.36),(.17,1.3),(.165,1.2),(.17,1.13),(.22,1.03),(.31,.9),(.375,.7),(.385,.45),(.34,.22),(.24,.08),(0,.07)]
def jar(cut=None):
    prof=curve(OUT,8)+curve(INN,8)
    if not cut: return lathe('jar',prof,clay(),192,warp=jwarp)
    return lathe('jar',prof,clay(),150,*cut,closed=True,warp=jwarp,capmat=clay_cut())
def tubew(p): d=Vector((p.x,p.y,0)); r=d.length; return p+(d/r*(noise.noise(p*5)*.006) if r>.01 else Vector())
def ctube(cut=None):
    prof=[(0,0),(.12,0),(.13,.01)]+[(.13,.01+.95*i/40) for i in range(1,41)]+[(.13,.97),(.118,.97)]+[(.118,.96-.93*i/40) for i in range(41)]+[(0,.03)]
    return lathe('tube',prof,copper(),96,warp=tubew) if not cut else lathe('tube',prof,copper(),75,*cut,closed=True,warp=tubew)
def rod(): return lathe('rod',[(0,0)]+[(.036*(.75+.25*math.sin(min(1,i/6)*1.57)),.01+1.18*i/60) for i in range(61)]+[(.03,1.203),(.018,1.21),(0,1.212)],iron(),40,warp=lambda p:p+Vector((noise.noise(p*7),noise.noise(p*7+Vector((9,0,0))),0))*.014)
def plug(): return lathe('plug',[(0,-.07),(.10,-.07),(.115,0),(.16,.02),(.17,.07),(.12,.11),(.05,.125),(0,.12)],bitumen(),64,warp=lambda p:p+Vector((p.x,p.y,.3)).normalized()*noise.noise(p*9)*.02)
# ---------- camera / light ----------
def area(loc,to,size,power,c=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=c; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def point(loc,power,c,r=.03):
    l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=loc; return o
class Cam:
    def __init__(s,fstop=.6):
        c=bpy.data.cameras.new('c'); s.o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(s.o); bpy.context.scene.camera=s.o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.clip_start=.01; s.o.rotation_mode='QUATERNION'; s.q=None
    def key(s,f,p,l,lens,focus=None,shake=.004):
        t=f/24; n=lambda k:noise.noise(Vector((t*1.3,k,0)))*shake
        p=Vector(p)+Vector((n(1),n(2),n(3))); l=Vector(l)+Vector((n(4),n(5),n(6))); q=(l-p).to_track_quat('-Z','Y')
        if s.q and s.q.dot(q)<0: q.negate()
        s.q=q; o=s.o; o.location=p; o.rotation_quaternion=q; o.data.lens=lens; o.data.dof.focus_distance=(Vector(focus or l)-p).length
        o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); o.data.keyframe_insert('lens',frame=f); o.data.dof.keyframe_insert('focus_distance',frame=f)
