from world import *
blk=paint('blk',(.022,.024,.026),.38,.6,.35); grn=paint('grn',(.012,.075,.042),.28,.2,.3); red=paint('red',(.42,.028,.018),.4,.1,.45); brs=paint('brs',(.83,.52,.18),.22,1.,.3,snow=.5); stl=paint('stl',(.50,.50,.52),.28,1.,.35,snow=0); coal=paint('coal',(.012,.012,.014),.5,0,0); crm=paint('crm',(.55,.44,.26),.4,0,.35); mar=paint('mar',(.20,.022,.022),.3,.1,.35); roof=paint('roof',(.10,.10,.11),.7,.1,.5)
olv=paint('olv',(.085,.095,.040),.62,.15,.75,(.20,.145,.085)); olv2=paint('olv2',(.055,.062,.030),.7,.15,.8,(.16,.115,.07)); trk=paint('trk',(.055,.048,.042),.55,.7,.8,(.17,.12,.075),snow=.4); rub=paint('rub',(.018,.018,.018),.8,0,.7,(.14,.10,.065),snow=.3); cnv=paint('cnv',(.20,.16,.09),.9,0,.4); wht=paint('wht',(.75,.75,.72),.6,0,.4)
nav=paint('nav',(.20,.235,.27),.85,0,.4,(.13,.09,.07),sc=.35); nav2=paint('nav2',(.115,.14,.17),.85,0,.4,(.10,.07,.05),sc=.35); dek=paint('dek',(.27,.19,.115),.75,0,.4,sc=.5); hulr=paint('hulr',(.22,.03,.022),.6,0,.4,sc=.4)
win=glow('win',(1.,.60,.24),1.); lampm=glow('lampm',(1.,.80,.50),1.)
def wheel(name,p,loc,r,sp_=12,col=red,w=.13):
    e=empty(name,loc,p); b=B(name,e); b.ring(stl,(0,0,0),(0,1,0),r-.045,.06,48); b.ring(col,(0,0,0),(0,1,0),r-.13,.055,48); b.cyl(col,(0,-w,0),(0,w,0),r*.2)
    for i in range(sp_): a=i/sp_*6.28319; b.cyl(col,(0,0,0),((r-.12)*math.cos(a),0,(r-.12)*math.sin(a)),.032,seg=8)
    b.box(col,(0,0,-r*.62),(r*.9,.1,r*.32)); b.done(.008); spin(e,r); return e
def loco(p):                                              # front buffer at x=0, body towards -x, rail top z=0
    b=B('loco',p); z=2.45
    b.cyl(blk,(-.75,0,z),(-2.6,0,z),.86,seg=48); b.cyl(grn,(-2.6,0,z),(-8.3,0,z),.84,.93,48); b.cyl(blk,(-.55,0,z),(-.75,0,z),.80,seg=48); b.dome(blk,(0,0,0),.01)
    for i in range(20): a=i/20*6.283; b.cyl(stl,(-.50,.72*math.cos(a),z+.72*math.sin(a)),(-.58,.72*math.cos(a),z+.72*math.sin(a)),.028,seg=6)
    b.cyl(blk,(-.40,0,z),(-.56,0,z),.6,seg=40); b.cyl(brs,(-.36,0,z),(-.42,0,z),.13); b.box(stl,(-.36,0,z),(.03,.05,.7)); b.ring(brs,(-.56,0,z),(1,0,0),.79,.02)
    for x in (-2.62,-4.0,-5.4,-6.8,-8.25): b.ring(brs,(x,0,z),(1,0,0),lerp(.845,.935,(-2.6-x)/5.7) ,.022)
    b.cyl(blk,(-1.6,0,z+.75),(-1.6,0,z+1.62),.25,.29,28); b.ring(brs,(-1.6,0,z+1.62),(0,0,1),.29,.05); b.cyl(brs,(-4.2,0,z+.8),(-4.2,0,z+1.05),.36,seg=32); b.dome(brs,(-4.2,0,z+1.05),.36,(1,1,.95)); b.cyl(grn,(-6.0,0,z+.8),(-6.0,0,z+1.1),.32,seg=32); b.dome(grn,(-6.0,0,z+1.1),.32,(1,1,.7)); b.cyl(brs,(-7.5,.18,z+.85),(-7.5,.18,z+1.35),.06); b.cyl(brs,(-7.5,-.18,z+.85),(-7.5,-.18,z+1.35),.06); b.cyl(brs,(-7.9,.3,z+.8),(-7.9,.3,z+1.4),.05); b.dome(brs,(-7.9,.3,z+1.4),.09)
    b.box(blk,(-4.6,0,1.05),(8.4,1.1,.5)); b.box(red,(-.12,0,1.08),(.16,2.7,.46))                      # frame + buffer beam
    for s in (-1,1):
        b.cyl(stl,(0,s*.88,1.1),(.42,s*.88,1.1),.10); b.cyl(stl,(.42,s*.88,1.1),(.50,s*.88,1.1),.24,seg=28); b.box(blk,(-4.6,s*1.12,1.62),(8.0,.52,.06)); b.box(red,(-4.6,s*1.38,1.56),(8.0,.03,.14)); b.cyl(brs,(-1.0,s*.98,z+.32),(-8.2,s*1.03,z+.36),.022,seg=8)
        for x in (-2.2,-4.0,-5.8,-7.6): b.cyl(brs,(x,s*.80,z+.28),(x,s*1.0,z+.33),.02,seg=6)
        b.cyl(grn,(-1.0,s*1.17,1.0),(-2.35,s*1.17,1.0),.36,seg=32); b.cyl(brs,(-.93,s*1.17,1.0),(-1.0,s*1.17,1.0),.30,seg=28); b.box(blk,(-1.68,s*1.15,1.46),(1.2,.4,.3)); b.cyl(blk,(-1.68,s*1.05,1.6),(-1.55,s*.7,2.2),.13)
        b.box(blk,(-2.4,s*1.42,.75),(.05,.05,1.6)) if 0 else None; b.cyl(blk,(-5.6,s*1.0,1.95),(-7.4,s*1.0,1.95),.2,seg=20)
        for i in range(3): b.box(stl,(-8.65,s*1.36,.55+i*.35),(.4,.22,.04))
    b.box(blk,(.06,0,.95),(.2,.12,.12)); b.ring(stl,(.18,0,.86),(0,1,0),.09,.028); b.cyl(blk,(0,.35,1.05),(.2,.35,.6),.04)
    c=-9.35                                                # cab
    for s in (-1,1): b.box(grn,(c,s*1.32,1.95),(1.9,.06,1.3)); b.box(grn,(c-.82,s*1.32,2.98),(.26,.06,.8)); b.box(grn,(c+.82,s*1.32,2.98),(.26,.06,.8)); b.box(brs,(c,s*1.36,2.62),(1.5,.04,.05)); b.box(brs,(c,s*1.36,1.95),(1.4,.012,.5)); b.box(grn,(c,s*1.365,1.95),(1.34,.012,.44))
    b.box(grn,(c+.94,0,1.95),(.06,2.6,1.3)); b.box(grn,(c+.94,0,3.32),(.06,2.6,.18))
    for y in (-1.2,0,1.2): b.box(grn,(c+.94,y,2.9),(.06,.24,.8)) if y else None
    for s in (-1,1): b.box(win,(c+.9,s*.95,2.95),(.02,.45,.55))
    v=[];K=14
    for x in (c+1.15,c-1.3): v+=[(x,1.5*math.sin(lerp(-1,1,i/K)*1.0)/math.sin(1.0),3.38+.42*(math.cos(lerp(-1,1,i/K)*1.0)-math.cos(1.0))/(1-math.cos(1.0))) for i in range(K+1)]
    b.raw(roof,v+[(x,y,z_+.05) for x,y,z_ in v],[(i,i+1,K+2+i,K+1+i) for i in range(K)]+[(2*K+2+i,3*K+3+i,3*K+4+i,2*K+3+i) for i in range(K)]+[(0,2*K+2,2*K+3,1)][:0]+[(i,2*K+2+i,2*K+3+i,i+1) for i in range(K)]+[(K+1+i,K+2+i,3*K+4+i,3*K+3+i) for i in range(K)])
    b.cyl(blk,(-.50,0,z+1.02),(-1.0,0,z+1.02),.21,seg=28); b.cyl(brs,(-.44,0,z+1.02),(-.52,0,z+1.02),.235,seg=28); b.cyl(lampm,(-.42,0,z+1.02),(-.46,0,z+1.02),.19,seg=28)
    for s in (-1,1): b.cyl(blk,(-.05,s*.95,1.32),(-.05,s*.95,1.62),.10); b.cyl(lampm,(.06,s*.95,1.5),(.03,s*.95,1.5),.075,seg=16)
    b.box(red,(-.46,0,z-.62),(.03,.75,.2)); b.box(brs,(-.45,0,z-.62),(.02,.79,.24)); b.done(.012)
    for s in (-1,1):
        for x in (-3.3,-5.25,-7.2): wheel('dw',p,(x,s*.78,.86),.86)
        for x in (-.95,-1.95): wheel('lw',p,(x,s*.74,.42),.42,8)
    rods=[]
    for s in (-1,1):
        e=empty('rod',(0,0,0),p); q=B('rod',e); q.box(stl,(-5.25,s*.98,0),(4.1,.05,.15)); [q.cyl(stl,(x,s*.93,0),(x,s*1.06,0),.13) for x in (-3.3,-5.25,-7.2)]; q.done(.01); e2=empty('main',(0,0,0),p); q=B('main',e2); q.box(stl,(1.0,0,0),(2.0,.05,.13)); q.cyl(stl,(0,-.06,0),(0,.06,0),.15); q.cyl(stl,(2.0,-.06,0),(2.0,.06,0),.11); q.done(.01); e3=empty('pist',(0,0,0),p); q=B('pist',e3); q.cyl(stl,(0,0,0),(1.3,0,0),.045); q.box(stl,(0,0,0),(.3,.12,.24)); q.done(.01); rods.append((s,e,e2,e3))
    def tick(f):
        for s,e,e2,e3 in rods:
            a=-T(f)/.86+(0 if s<0 else 1.5708); dx,dz=.36*math.cos(a),.36*math.sin(a); e.location=(dx,0,.86+dz); cx,cz=-5.25+dx,.86+dz; px=cx+math.sqrt(4-(1.0-cz)**2) ; e2.location=(cx,s*1.07,cz); e2.rotation_euler=(0,-math.atan2(1.0-cz,px-cx),0); e3.location=(px,s*1.14,1.0)
            for o,ps in ((e,('location',)),(e2,('location','rotation_euler')),(e3,('location',))): [o.keyframe_insert(k,frame=f) for k in ps]
    b=B('tender',p); x=-13.4; b.box(blk,(x,0,1.05),(5.4,2.3,.35)); [b.box(grn,(x,s*1.28,1.95),(5.4,.07,1.5)) for s in (-1,1)]; [b.box(brs,(x,s*1.325,1.95),(5.0,.012,1.1)) for s in (-1,1)]; [b.box(grn,(x,s*1.332,1.95),(4.92,.012,1.02)) for s in (-1,1)]; [b.box(grn,(x+q,0,1.95),(.07,2.6,1.5)) for q in (-2.68,2.68)]; [b.cyl(brs,(x-2.7,s*1.28,2.72),(x+2.7,s*1.28,2.72),.035,seg=8) for s in (-1,1)]; b.done()
    b=B('coal',p); q=random.Random(2)
    for i in range(420): u_,w_=q.uniform(-2.5,2.5),q.uniform(-1.1,1.1); r=q.uniform(.08,.2); b.box(coal,(x+u_,w_,2.45+.55*(1-(u_/2.8)**2)*(1-(w_/1.4)**2)+q.uniform(-.1,.08)),(r,r*1.2,r),(q.random()*3,q.random()*3,q.random()*3))
    b.done(.02); [wheel('tw',p,(x+q_,s*.76,.5),.5,8) for q_ in (-1.9,-.6,.7,1.9) for s in (-1,1)]
    return tick
def coach(p,x,col):
    L=11.; b=B('coach',p); c=x-L/2; b.box(blk,(c,0,.95),(L,2.3,.3)); b.box(blk,(c,0,.65),(4,.9,.4))
    for s in (-1,1):
        b.box(col,(c,s*1.36,1.65),(L,.07,1.15)); b.box(crm,(c,s*1.36,3.12),(L,.07,.26)); b.box(brs,(c,s*1.40,2.22),(L,.03,.05)); b.box(brs,(c,s*1.40,1.25),(L,.02,.04)); b.box(win,(c,s*1.30,2.6),(L-.3,.02,.8))
        for i in range(9): b.box(crm,(c-L/2+.12+i*(L-.24)/8,s*1.36,2.6),(.24,.07,.8))
        for i in (0,8): b.cyl(brs,(c-L/2+.4+i*(L-.8)/8,s*1.43,1.5),(c-L/2+.4+i*(L-.8)/8,s*1.43,2.1),.02,seg=8)
        for i in range(7): b.box(blk,(c-3.9+i*1.3,s*1.05,3.55),(.3,.2,.16)) if s>0 else None
    [b.box(col,(c+q,0,2.1),(.07,2.7,2.2)) for q in (-L/2+.03,L/2-.03)]; [b.box(blk,(c+q,0,2.0),(.5,1.2,2.0)) for q in (-L/2-.2,L/2+.2)]
    K=16; v=[]
    for xx_ in (x+.15,x-L-.15): v+=[(xx_,1.5*math.cos(i/K*3.14159),3.24+.55*math.sin(i/K*3.14159)**.8) for i in range(K+1)]
    b.raw(roof,v,[(i,i+1,K+2+i,K+1+i) for i in range(K)]+[tuple(range(K,-1,-1)),tuple(range(K+1,2*K+2))]); b.done()
    [wheel('cw',p,(c+q,s*.76,.45),.45,0,blk) for q in (-4.3,-3.0,3.0,4.3) for s in (-1,1)]
def tank(p,seed=0,sp=SP):                                 # generic medium tank, centre at origin
    b=B('tank',p); W=1.02
    b.hexa(olv,[(-2.9,-W,.55),(2.5,-W,.5),(2.5,W,.5),(-2.9,W,.55),(-3.05,-W,1.15),(3.1,-W,1.0),(3.1,W,1.0),(-3.05,W,1.15)]); b.hexa(olv,[(-3.05,-1.5,1.17),(3.1,-1.5,1.02),(3.1,1.5,1.02),(-3.05,1.5,1.17),(-2.5,-1.2,1.78),(1.55,-1.2,1.78),(1.55,1.2,1.78),(-2.5,1.2,1.78)])
    for s in (-1,1):
        b.box(olv2,(0,s*1.32,1.18),(6.3,.62,.05)); b.box(olv,(3.2,s*1.32,1.08),(.4,.62,.04),(0,.6,0)); b.box(cnv,(-1.9,s*1.42,1.42),(1.3,.4,.34)); b.cyl(olv2,(-.6,s*1.45,1.42),(.5,s*1.45,1.42),.16); b.box(stl,(1.0,s*1.5,1.27),(.9,.05,.05)); b.cyl(olv2,(2.55,s*.95,1.45),(2.72,s*.95,1.42),.13); b.cyl(lampm,(2.72,s*.95,1.42),(2.74,s*.95,1.415),.10)
        for x in (-2.0,-1.2,-.4): b.box(olv2,(x,s*.55,1.81),(.6,.8,.05)); [b.box(blk,(x-.2+i*.1,s*.55,1.84),(.04,.7,.03)) for i in range(5)]
        b.cyl(blk,(-2.6,s*.8,1.5),(-3.3,s*.8,1.55),.10)
    for i in range(6): b.box(trk,(2.32-.13*i*.0,-.75+i*.3,1.42),(.10,.27,.36),(0,-.95,0))
    b.box(olv2,(2.0,.45,1.62),(.35,.45,.05),(0,.46,0)); b.cyl(olv2,(2.1,-.5,1.58),(2.45,-.5,1.5),.11); b.cyl(blk,(2.45,-.5,1.5),(2.9,-.5,1.5),.03)
    b.cyl(cnv,(-2.75,-.9,1.72),(-2.75,.9,1.72),.2); b.done(.02)
    t=empty('tur',(.15,0,1.78),p); b=B('tur',t); n_=28; q=[]
    for zz,k in ((0,.96),(.06,1.04),(.42,.98),(.66,.80),(.74,.62)):
        for i in range(n_): a=i/n_*6.283; r=1.18*(1+.10*math.cos(a)**2-.05*math.sin(2*a)**2); q.append((r*k*math.cos(a)*1.12-.1,r*k*math.sin(a)*.98,zz))
    b.raw(olv,q,[(j*n_+i,j*n_+(i+1)%n_,(j+1)*n_+(i+1)%n_,(j+1)*n_+i) for j in range(4) for i in range(n_)]+[tuple(4*n_+i for i in range(n_))])
    b.box(olv,(1.15,0,.36),(.5,.75,.5)); b.cyl(olv,(1.3,0,.36),(1.95,0,.36),.17,.13); b.cyl(olv,(1.9,0,.36),(4.6,0,.36),.085,.07); b.cyl(olv2,(4.55,0,.36),(4.95,0,.36),.125,.115); b.cyl(blk,(4.94,0,.36),(4.96,0,.36),.06)
    b.cyl(olv2,(-.35,.42,.7),(-.35,.42,.95),.34,seg=28); b.cyl(olv,(-.35,.42,.95),(-.35,.42,.99),.36,seg=28); b.cyl(olv2,(-.1,-.45,.72),(-.1,-.45,.78),.3,seg=24); b.cyl(blk,(-.35,.42,1.15),(.55,.42,1.2),.03); b.box(blk,(-.35,.42,1.14),(.4,.09,.12)); b.box(cnv,(-1.4,0,.35),(.5,1.5,.35)); b.cyl(blk,(-.9,-.7,.6),(-1.15,-.75,2.9),.012,.006,6); b.cyl(wht,(-.1,-1.17,.34),(-.1,-1.19,.34),.001)
    for s in (-1,1):                                       # painted chevron
        for k in (-1,1): b.box(wht,(-.2+k*.0,s*1.165,.30+k*.085),(.34,.03,.07),(0,k*.6,0))
    b.done(.02); t.rotation_euler[2]=(.0,.10,-.12)[seed%3]
    for s in (-1,1):
        for i in range(5):
            e=empty('rw',(-1.95+i*.98,s*1.3,.52),p); q=B('rw',e); q.cyl(rub,(0,-.17,0),(0,.17,0),.42,seg=36); q.cyl(olv,(0,-.19,0),(0,.19,0),.30,seg=30); q.cyl(olv2,(0,-.23,0),(0,.23,0),.10); [q.cyl(olv2,(.2*math.cos(a),-.205,.2*math.sin(a)),(.2*math.cos(a),.205,.2*math.sin(a)),.035,seg=8) for a in (0,1.047,2.094,3.14,4.19,5.236)]; q.done(.012); spin(e,.48,sp)
        for x,r in ((2.75,.34),(-2.75,.32)): e=empty('sp',(x,s*1.3,.80),p); q=B('sp',e); q.cyl(olv2,(0,-.16,0),(0,.16,0),r,seg=14); q.cyl(olv,(0,-.2,0),(0,.2,0),r*.5); q.done(.012); spin(e,r+.06,sp)
    path=[]                                                # track loop, counter-clockwise from ground front
    A=[(-1.95,.06),(1.97,.06)]
    path+=[V((lerp(-1.95,1.97,i/40),.06)) for i in range(41)]
    path+=[V((2.75+.41*math.sin(a),.80-.41*math.cos(a))) for a in [lerp(.55,3.1416,i/20) for i in range(21)]]
    path+=[V((lerp(2.7,-2.7,i/40),1.20-.09*math.sin(i/40*3.14159)-.03*abs(math.sin(i/40*12.5)))) for i in range(1,40)]
    path+=[V((-2.75-.39*math.sin(a),.80+.39*math.cos(a))) for a in [lerp(0,2.6,i/20) for i in range(21)]]
    D=[0]; [D.append(D[-1]+(path[(i+1)%len(path)]-path[i]).length) for i in range(len(path))]; Lp=D[-1]; nl=round(Lp/.165); import bisect
    def at(d): d%=Lp; i=min(len(path)-1,bisect.bisect_right(D,d)-1); a,b_=path[i],path[(i+1)%len(path)]; t_=(d-D[i])/max(1e-6,D[i+1]-D[i]); dd=b_-a; return a.lerp(b_,t_),math.atan2(dd.y,dd.x)
    q=B('link'); q.box(trk,(0,0,0),(.145,.46,.045)); q.box(trk,(0,0,-.035),(.05,.46,.04)); q.box(trk,(0,.0,.05),(.05,.05,.09)); q.cyl(trk,(.08,-.24,0),(.08,.24,0),.022,seg=8); lk=q.done(.006)[0]; me=lk.data; ls=[]; bpy.data.objects.remove(lk)
    for s in (-1,1):
        for i in range(nl): o=bpy.data.objects.new('link',me); C.objects.link(o); o.parent=p; ls.append((o,s,i))
    def tick(f):
        for o,s,i in ls:
            P,a=at(i/nl*Lp-sp*f/FPS+seed*.05); o.location=(P.x,s*1.3,P.y); o.rotation_euler=(0,-a,0); o.keyframe_insert('location',frame=f); 
            for e in ((0,-a,0),): 
                pa=o.get('pa',-a); y=-a; y+=round((pa-y)/6.28319)*6.28319; o['pa']=y; o.rotation_euler=(0,y,0); o.keyframe_insert('rotation_euler',index=1,frame=f)
    return tick
def warship(p,L=62.,big=True):                            # bow at +x, waterline z=0
    b=B('ship',p); W=L*(.075 if big else .058); n_=44; Hs=[(-1.6,.55),(0,.86),(1.6,.95),(3.2,1.0)]; v=[]
    def half(t,k): bow=max(0,(t-.62)/.38); st=max(0,(.16-t)/.16); return W*max(.012,(1-bow**1.9)*(1-.45*st**2))*(k if bow<.05 else lerp(k,.35+.65*k,1-bow)*(1-.0*bow))
    for i in range(n_+1):
        t=i/n_; sh=1.7*max(0,(t-.55)/.45)**2+.35*max(0,(.2-t)/.2)**2; rk=[-.045*L*max(0,(t-.8)/.2)*(1-j/3) for j in range(4)]
        for s in (-1,1):
            for j,(z,k) in enumerate(Hs): v.append(((t-.5)*L+rk[j],s*half(t,k),z+(sh if j==3 else sh*.45 if j==2 else 0)))
    f=[];q=lambda i,s,j:i*8+(0 if s<0 else 4)+j
    b.raw(hulr,v,[(q(i,-1,0),q(i+1,-1,0),q(i+1,-1,1),q(i,-1,1)) for i in range(n_)]+[(q(i,1,0),q(i,1,1),q(i+1,1,1),q(i+1,1,0)) for i in range(n_)])
    b.raw(nav,v,[(q(i,-1,j),q(i+1,-1,j),q(i+1,-1,j+1),q(i,-1,j+1)) for i in range(n_) for j in (1,2)]+[(q(i,1,j),q(i,1,j+1),q(i+1,1,j+1),q(i+1,1,j)) for i in range(n_) for j in (1,2)]+[(q(0,-1,1),q(0,-1,2),q(0,1,2),q(0,1,1)),(q(0,-1,2),q(0,-1,3),q(0,1,3),q(0,1,2))]); b.raw(dek,v,[(q(i,-1,3),q(i+1,-1,3),q(i+1,1,3),q(i,1,3)) for i in range(n_)])
    D=3.2; sc=1. if big else .62
    def tur(x,z,dirx=1,k=1.):
        k*=sc; b.cyl(nav2,(x,0,z-1.2*k),(x,0,z),2.0*k,seg=28); d=dirx; b.hexa(nav,[(x-2.4*k,-2*k,z),(x+2.4*k,-2*k,z),(x+2.4*k,2*k,z),(x-2.4*k,2*k,z),(x-(2.3 if d>0 else 1.3)*k,-1.7*k,z+1.5*k),(x+(1.3 if d>0 else 2.3)*k,-1.7*k,z+1.5*k),(x+(1.3 if d>0 else 2.3)*k,1.7*k,z+1.5*k),(x-(2.3 if d>0 else 1.3)*k,1.7*k,z+1.5*k)])
        for y in (-.95,0,.95): b.cyl(nav2,(x+d*1.8*k,y*k,z+.75*k),(x+d*3.2*k,y*k,z+.9*k),.28*k); b.cyl(nav2,(x+d*3*k,y*k,z+.88*k),(x+d*7*k,y*k,z+1.35*k),.17*k,.13*k)
    if big: tur(L*.27,D+1.4); tur(L*.17,D+3.2); tur(-L*.31,D+.9,-1)
    else: tur(L*.27,D+1.2,1,.9); tur(-L*.32,D+.7,-1,.9)
    X=L*.02
    for x0,x1,w,z0,h_ in ((L*.115,-L*.21,.72,D,1.9),(L*.10,-L*.17,.58,D+1.9,1.7),(L*.095,L*.0,.50,D+3.6,1.8),(L*.085,L*.02,.40,D+5.4,1.7),(L*.075,L*.03,.30,D+7.1,1.5)):
        h_*=sc**.5; b.box(nav,((x0+x1)/2,0,z0+h_/2),(x0-x1,2*W*w,h_)); b.box(nav2,((x0+x1)/2,0,z0+h_),(x0-x1+.5,2*W*w+.5,.16)); m_=int((x0-x1)/1.5)
        for i in range(m_):
            for s in (-1,1): b.box(win if i%3 else blk,(x1+.8+i*1.5,s*(W*w+.012),z0+h_*.62),(.42,.02,.34))
    b.box(blk,(L*.0855,0,D+6.5),(.1,1.5*W*.5,.5)); tz=D+8.6
    b.cyl(nav,(L*.05,0,tz),(L*.05,0,tz+3.2),.8,.55); b.box(nav2,(L*.05,0,tz+3.3),(1.6,2.6,.9)); b.cyl(nav2,(L*.05,-2.6,tz+3.4),(L*.05,2.6,tz+3.4),.35); b.cyl(blk,(L*.05,0,tz+3.6),(L*.05,0,tz+9),.13,.05); [b.cyl(blk,(L*.05,-w_,tz+z_),(L*.05,w_,tz+z_),.05,seg=6) for w_,z_ in ((2.2,5.4),(1.5,7))]; b.box(nav2,(L*.05,0,tz+6.2),(.25,2.4,1.1))
    fun=[]
    for x in ((-L*.055,-L*.125) if big else (-L*.06,)):
        b.cyl(nav,(x,0,D+3),(x-.7,0,D+9.2*sc**.4),1.45*sc**.5,1.25*sc**.5,28); b.cyl(blk,(x-.7,0,D+9.2*sc**.4),(x-.78,0,D+10*sc**.4),1.3*sc**.5,1.3*sc**.5,28); fun.append((x-.8,0,D+10.2*sc**.4))
    b.cyl(blk,(-L*.19,0,D+3),(-L*.19,0,D+11),.14,.06); b.cyl(blk,(-L*.19,-1.6,D+8.5),(-L*.19,1.6,D+8.5),.05,seg=6)
    for s in (-1,1):
        for x in (L*.06,-L*.0,-L*.09,-L*.16): b.box(nav,(x,s*W*.82,D+.75),(1.5,1.1,1.1)); b.cyl(nav2,(x,s*W*.9,D+.95),(x+.9,s*(W*.9+1.3),D+1.3),.08)
        b.dome(cnv,(-L*.04,s*W*.70,D+2.3),1.,(2.0,.55,.5))
        for i in range(40): t=.03+i/40*.94; sh=1.7*max(0,(t-.55)/.45)**2+.35*max(0,(.2-t)/.2)**2; b.cyl(nav2,((t-.5)*L,s*half(t,1)*.97,D+sh),((t-.5)*L,s*half(t,1)*.97,D+sh+.85),.03,seg=5)
        for i in range(39):
            for h_ in (.45,.85): a=[.03+(i+k)/40*.94 for k in (0,1)]; pt=[((t-.5)*L,s*half(t,1)*.97,D+1.7*max(0,(t-.55)/.45)**2+.35*max(0,(.2-t)/.2)**2+h_) for t in a]; b.cyl(nav2,pt[0],pt[1],.02,seg=4)
    b.done(.03); return fun
