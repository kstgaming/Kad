# builders + season-aware materials. 1 unit = 1 m, travel = +x, 24 fps
import bpy, math, random, os
from mathutils import Vector as V, noise, Matrix
R=random.Random(7); FPS=24; N=384; SP=14.0
T=lambda f:SP*f/FPS
def smooth(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context.collection
CH=(92,188,284)                                          # middle frame of each season change
def season(f): return sum(smooth(c-14,c+14,f) for c in CH)
def s4(f,a):
    s=season(f); i=min(2,int(s)); t=s-i
    return tuple(lerp(x,y,t) for x,y in zip(a[i],a[i+1])) if isinstance(a[0],tuple) else lerp(a[i],a[i+1],t)
class NT:
    def __init__(s,t): s.t=t
    def n(s,k,**p):
        o=s.t.nodes.new('ShaderNode'+k)
        for a,b in p.items(): setattr(o,a,b)
        return o
    def put(s,sock,v):
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,sock)
        elif isinstance(v,(tuple,list)): sock.default_value=(*v,1) if len(v)==3 and len(sock.default_value)==4 else v
        else: sock.default_value=v
    def m(s,op,*a):
        o=s.n('Math',operation=op)
        for i,x in enumerate(a): s.put(o.inputs[i],x)
        return o.outputs[0]
    def mix(s,f,a,b):
        o=s.n('MixRGB'); s.put(o.inputs[0],f); s.put(o.inputs[1],a); s.put(o.inputs[2],b); return o.outputs[0]
    def ss(s,x,a,b):
        o=s.n('MapRange',interpolation_type='SMOOTHSTEP'); s.put(o.inputs[0],x); s.put(o.inputs[1],a); s.put(o.inputs[2],b); return o.outputs[0]
    def noise(s,co,sc,d=4,r=.55):
        o=s.n('TexNoise'); s.put(o.inputs['Vector'],co); o.inputs['Scale'].default_value=sc; o.inputs['Detail'].default_value=min(d,int(os.environ.get('DET',9))); o.inputs['Roughness'].default_value=r; return o.outputs[0]
# group: three masks, each sweeping along the train from front to back
G=bpy.data.node_groups.new('SEASON','ShaderNodeTree'); g=NT(G)
for k in ('Su','Au','Wi'): G.interface.new_socket(k,in_out='OUTPUT',socket_type='NodeSocketFloat')
go=G.nodes.new('NodeGroupOutput'); pos=g.n('NewGeometry').outputs['Position']; sx=g.n('SeparateXYZ'); g.put(sx.inputs[0],pos)
xx=g.m('ADD',sx.outputs[0],g.m('MULTIPLY',g.noise(pos,.16,3),16)); FR=[]
for i in range(3): v=g.n('Value'); FR.append(v.outputs[0]); g.put(go.inputs[i],g.ss(g.m('SUBTRACT',xx,v.outputs[0]),0.,7.))
def keyf(sock,f,v,path='default_value'): setattr(sock,path,v); sock.keyframe_insert(path,frame=f)
def key_fronts(F):
    for f in F:
        for c,s in zip(CH,FR): x=(f-(c-15))/30; keyf(s,f,5000 if x<0 else T(f)+190-420*min(x,1) if x<=1 else -5000)
# group: distance haze
H=bpy.data.node_groups.new('HAZE','ShaderNodeTree'); h=NT(H)
H.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader'); H.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader')
hi=H.nodes.new('NodeGroupInput'); ho=H.nodes.new('NodeGroupOutput'); hd=h.n('Value').outputs[0]; he=h.n('Emission'); hm=h.n('MixShader')
fac=h.m('SUBTRACT',1.,h.m('EXPONENT',h.m('MULTIPLY',h.n('CameraData').outputs['View Distance'],h.m('MULTIPLY',hd,-1.)))); h.put(hm.inputs[0],fac); H.links.new(hi.outputs[0],hm.inputs[1]); H.links.new(he.outputs[0],hm.inputs[2]); H.links.new(hm.outputs[0],ho.inputs[0])
SNOW=(.80,.86,.95)
class Mat(NT):
    def __init__(s,name):
        s.mat=bpy.data.materials.new(name); s.mat.use_nodes=True; s.t=s.mat.node_tree; s.b=s.t.nodes['Principled BSDF']; o=s.t.nodes['Material Output']
        s.hz=s.n('Group'); s.hz.node_tree=H; s.t.links.new(s.b.outputs[0],s.hz.inputs[0]); s.t.links.new(s.hz.outputs[0],o.inputs[0])
        q=s.n('Group'); q.node_tree=G; s.su,s.au,s.wi=q.outputs[:3]; s.geo=s.n('NewGeometry'); s.pos=s.geo.outputs['Position']; s.obj=s.n('TexCoord').outputs['Object']
    def set(s,k,v): s.put(s.b.inputs[k],v)
    def four(s,a,b,c,d): return s.mix(s.wi,s.mix(s.au,s.mix(s.su,a,b),c),d)
    def snow(s,col,co,lo=.45,hi=.7,amt=1.):
        z=s.n('SeparateXYZ'); s.put(z.inputs[0],s.geo.outputs['Normal']); a=s.m('ADD',z.outputs[2],s.m('MULTIPLY',s.m('SUBTRACT',s.noise(co,2.2,5),.5),.7))
        k=s.m('MULTIPLY',s.m('MULTIPLY',s.ss(a,lo,hi),s.wi),amt); return s.mix(k,col,SNOW),k
    def bump(s,hh,k=.3,d=.02): o=s.n('Bump'); o.inputs['Strength'].default_value=k; o.inputs['Distance'].default_value=d; s.put(o.inputs['Height'],hh); s.set('Normal',o.outputs[0])
def paint(name,c,rough=.45,metal=0.,dirt=.5,dc=(.10,.075,.05),snow=1.,sc=1.6):
    m=Mat(name); n=m.noise(m.obj,sc,8,.68); n2=m.noise(m.obj,14,4); col=m.mix(m.m('MULTIPLY',m.ss(n,.45,.75),dirt),c,dc); col=m.mix(m.m('MULTIPLY',n2,.25),col,tuple(x*.45 for x in c))
    k=0.
    if snow: col,k=m.snow(col,m.obj,amt=snow)
    m.set('Base Color',col); r=m.m('ADD',rough,m.m('MULTIPLY',m.m('SUBTRACT',n,.5),.5)); m.set('Roughness',m.m('MAXIMUM',m.m('SUBTRACT',r,m.m('MULTIPLY',m.m('SUBTRACT',m.au,m.wi),.18)),m.m('MULTIPLY',k,.8)) if snow else r); m.set('Metallic',m.m('MULTIPLY',metal,m.m('SUBTRACT',1.,k)) if snow else metal); m.bump(n2,.12,.01); return m.mat
def glow(name,c,k):
    m=Mat(name); m.set('Base Color',tuple(x*.2 for x in c)); m.set('Emission Color',c); m.set('Emission Strength',k); m.set('Roughness',.2); return m.mat
class B:                                                 # accumulates primitives, one object per material
    def __init__(s,name,parent=None): s.name=name; s.p=parent; s.d={}
    def raw(s,mat,v,f): a=s.d.setdefault(mat.name,([],[])); k=len(a[0]); a[0].extend(tuple(x) for x in v); a[1].extend(tuple(k+i for i in q) for q in f)
    def hexa(s,mat,v): s.raw(mat,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    def box(s,mat,c,d,rot=(0,0,0)):
        x,y,z=(q/2 for q in d); M=Matrix.Translation(c)@(Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')); s.hexa(mat,[M@V(p) for p in ((-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z))])
    def cyl(s,mat,a,b,r,r2=None,seg=20):
        a,b=V(a),V(b); r2=r if r2 is None else r2; d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); v=[p+u*(q*math.cos(i/seg*6.28319))+w*(q*math.sin(i/seg*6.28319)) for p,q in ((a,r),(b,r2)) for i in range(seg)]
        s.raw(mat,v,[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]+[tuple(range(seg-1,-1,-1)),tuple(range(seg,2*seg))])
    def ring(s,mat,c,ax,R_,r,seg=36,k=8):
        d=V(ax).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); v=[]
        for i in range(seg):
            e=u*math.cos(i/seg*6.28319)+w*math.sin(i/seg*6.28319); v+=[V(c)+e*(R_+r*math.cos(j/k*6.28319))+d*(r*math.sin(j/k*6.28319)) for j in range(k)]
        s.raw(mat,v,[(i*k+j,i*k+(j+1)%k,((i+1)%seg)*k+(j+1)%k,((i+1)%seg)*k+j) for i in range(seg) for j in range(k)])
    def dome(s,mat,c,r,sz=(1,1,1),seg=24,k=10,lo=0.):
        v=[]
        for j in range(k): a=lerp(lo,1.5708,j/k); v+=[(c[0]+r*sz[0]*math.cos(a)*math.cos(i/seg*6.28319),c[1]+r*sz[1]*math.cos(a)*math.sin(i/seg*6.28319),c[2]+r*sz[2]*math.sin(a)) for i in range(seg)]
        v.append((c[0],c[1],c[2]+r*sz[2])); s.raw(mat,v,[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(k-1) for i in range(seg)]+[((k-1)*seg+i,(k-1)*seg+(i+1)%seg,k*seg) for i in range(seg)]+[tuple(range(seg-1,-1,-1))])
    def done(s,bev=.015):
        out=[]
        for k,(v,f) in s.d.items():
            me=bpy.data.meshes.new(s.name+k); me.from_pydata(v,[],f); me.materials.append(bpy.data.materials[k]); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.set_sharp_from_angle(angle=.7); o=bpy.data.objects.new(s.name+k,me); C.objects.link(o); o.parent=s.p
            if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.7; b.harden_normals=False
            out.append(o)
        return out
def empty(name,loc=(0,0,0),parent=None): o=bpy.data.objects.new(name,None); C.objects.link(o); o.location=loc; o.parent=parent; return o
def linear(o,path,idx,fr,vals):
    for f,v in zip(fr,vals): getattr(o,path)[idx]=v; o.keyframe_insert(path,index=idx,frame=f)
    for l in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
        l.extrapolation='LINEAR'
        for k in l.keyframe_points: k.interpolation='LINEAR'
def drive(o,x0,y,z,sp=SP): o.location=(x0,y,z); linear(o,'location',0,(0,N),(x0,x0+sp*N/FPS))
def spin(o,r,sp=SP): o.rotation_mode='XYZ'; linear(o,'rotation_euler',1,(0,N),(0,sp*N/FPS/r))
