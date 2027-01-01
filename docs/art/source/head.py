import bpy,sys,math,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from sdf import *
MODE=os.environ.get('MODE','title')
from mathutils import Vector
rng=np.random.default_rng(4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; OUT=args[0] if args else 'head.png'; RES=int(args[1]) if len(args)>1 else 640; SPP=int(args[2]) if len(args)>2 else 48
def lin(h): h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return [x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def M(name,col,rough=.5,sss=0,rad=(1,.35,.18),scale=.05,coat=0,spec=.5,sheen=0,bump=0,bs=60):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(col); I['Roughness'].default_value=rough; I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=rad; I['Subsurface Scale'].default_value=scale; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.05; I['Specular IOR Level'].default_value=spec; I['Sheen Weight'].default_value=sheen
    if bump:
        N=m.node_tree.nodes; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bs; n.inputs['Detail'].default_value=6; u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.01; c=N.new('ShaderNodeTexCoord')
        m.node_tree.links.new(c.outputs['Object'],n.inputs['Vector']); m.node_tree.links.new(n.outputs[0],u.inputs['Height']); m.node_tree.links.new(u.outputs[0],I['Normal'])
    return m
# ---------- face
g=G((-1.35,-1.35,-1.75),(1.35,1.35,1.4),.0125)
EX,EY,EZ,ER=.365,-.555,-.045,.325
d=g.ell((0,.10,.30),(.93,1.0,.92)); d=smin(d,g.ell((0,-.14,-.27),(.74,.72,.55)),.34)
for s in (-1,1):
    d=smin(d,g.ell((s*.44,-.46,-.36),(.33,.30,.27)),.24)                         # smiling cheeks, pushed up
d=smin(d,g.ell((0,-.60,-.72),(.15,.14,.10)),.20)
for s in (-1,1): d=smax(d,-g.ell((s*EX,-1.0,EZ-.01),(.28,.155,.235)),.15)           # sockets
d=smin(d,g.cap((0,-.84,.10),(0,-.93,-.20),.03,.05),.14)
d=smin(d,g.ell((0,-.985,-.235),(.088,.078,.068)),.07)
for s in (-1,1):
    d=smin(d,g.ell((s*.092,-.915,-.250),(.055,.062,.046)),.045); d=smax(d,-g.ell((s*.048,-.960,-.300),(.020,.035,.016),.3),.016)
for s in (-1,1):                                                                   # ears
    e=g.ell((s*.94,.02,-.06),(.075,.17,.23)); e=smax(e,-g.ell((s*1.02,-.03,-.05),(.06,.10,.15)),.05); e=smin(e,g.ell((s*.955,-.03,-.27),(.05,.065,.065)),.05); d=smin(d,e,.06)
d=smin(d,g.cap((0,.14,-.6),(0,.20,-1.9),.27,.33),.16)                             # neck
# mouth: open laughing grin
W,ZC=.365,-.455
def zmid(x): return ZC+.80*x*x
def up(x): return .022*np.sqrt(np.clip(1-(x/W)**2,0,1))
def dn(x): return .255*np.clip(1-(x/W)**2,0,1)**.62
skin0=np.array(np.broadcast_to(d,g.n))
t=np.linspace(-1,1,33); xs=W*np.sin(t*np.pi/2); zu=zmid(xs)+up(xs); zl=zmid(xs)-dn(xs)
yu=g.front(skin0,xs,zu); yl=g.front(skin0,xs,zl)
X=np.broadcast_to(g.x,g.n); Z=np.broadcast_to(g.z,g.n)
q=np.clip(1-(X/W)**2,0,None); hole=np.maximum(Z-(zmid(X)+up(X)),(zmid(X)-.255*q**.62)-Z); hole=np.where(np.abs(X)<W,hole,np.hypot(np.abs(X)-W,np.broadcast_to(g.z,g.n)-zmid(W))+.02); hole=np.maximum(hole*.8,np.broadcast_to(g.y,g.n)+.42)
d=smax(skin0,-hole,.035)
wu=np.cos(t*np.pi/2)
U=[(x,y+.018,z+.012) for x,y,z in zip(xs,yu,zu)]; Lw=[(x,y+.012,z-.012) for x,y,z in zip(xs,yl,zl)]
lips=smin(g.path(U,.011+.013*wu),g.path(Lw,.011+.021*wu),.03); 
d=smin(d,lips,.035)
d=smin(d,g.ell((0,-.66,-.80),(.13,.09,.07)),.14)
for s in (-1,1): d=smax(d,-g.ell((s*.43,-.88,-.385),(.022,.05,.06)),.06)          # dimple at the smile's corner
# lids: thick shells that follow the eye, opened along a lively almond
lid=None; opn=None
def rims(dx,s):
    q=1-np.clip(np.abs(dx/.305),0,1)**2.5; return EZ+(.205 if s>0 else .188)*q+.10*dx, EZ-.185*q+.10*dx
for s in (-1,1):
    r=g.sph((s*EX,EY,EZ),0); sh=np.abs(r-(ER+.026))-.026
    dx=(X-s*EX)*s; uz,lz=rims(dx,s); w_=np.maximum(np.maximum(Z-uz,lz-Z),np.maximum(np.abs(dx)-.31,np.broadcast_to(g.y,g.n)-(EY-.08))); opn=w_ if opn is None else np.minimum(opn,w_)
    o=smax(smax(sh,uz-Z,.03),Z-(uz+.105-.25*dx**2),.05); l=smax(smax(sh,Z-lz,.03),(lz-.10)-Z,.05); cut=np.broadcast_to(g.y,g.n)-(EY-.06); o=np.maximum(o,cut); l=np.maximum(l,cut); lid=o if lid is None else np.minimum(lid,o); low=l if s<0 else np.minimum(low,l)
d=smax(d,-np.minimum(g.sph((EX,EY,EZ),ER+.008),g.sph((-EX,EY,EZ),ER+.008)),.01); d=smin(d,low,.11); d=smax(d,-np.minimum(g.sph((EX,EY,EZ),ER+.006),g.sph((-EX,EY,EZ),ER+.006)),.01); d=smin(d,lid,.035); d=smax(d,-opn,.02)
skin=M('skin','#8a4f31',.56,.45,(1,.42,.26),.055,bump=.12,bs=70,spec=.38)
N=skin.node_tree.nodes; K=skin.node_tree.links; B=N['Principled BSDF']
# blush, lips and a little warmth, painted by place
def vcol(o,d):
    m=o.data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); v=v.reshape(-1,3)
    base=np.array(lin('#70422d')[:3]); c=np.tile(base,(len(v),1))
    def mix(w,h): nonlocal c; w=np.clip(w,0,1)[:,None]; c=c*(1-w)+np.array(lin(h)[:3])*w
    for s in (-1,1): mix(.42*np.exp(-(((v-[s*.50,-.80,-.27])/[.2,.3,.16])**2).sum(1)),'#a83f2b')
    mix(.45*np.exp(-(((v-[0,-1.05,-.2])/[.11,.12,.09])**2).sum(1)),'#a4472f')
    for s in (-1,1): mix(.5*np.exp(-(((v-[s*.98,0,-.05])/[.1,.2,.25])**2).sum(1)),'#9c4530'); mix(.35*np.exp(-(((v-[s*EX,-.93,EZ+.18])/[.24,.2,.09])**2).sum(1)),'#5e2f20')
    dl=g.at(np.ascontiguousarray(np.broadcast_to(lips,g.n)),v); mix(np.clip(1-dl/.022,0,1)*.65,'#8f3f38')
    a=m.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel())
face=g.mesh(d,'face',skin); vcol(face,d); a=N.new('ShaderNodeAttribute'); a.attribute_name='c'; K.new(a.outputs[0],B.inputs['Base Color'])
mo=face.modifiers.new('s','CORRECTIVE_SMOOTH'); mo.iterations=6; mo.use_only_smooth=True
# ---------- eyes
def eye(s):
    look=Vector((-.03 if s>0 else .0,-1,.03)).normalized()
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=ER,location=(s*EX,EY,EZ)); o=bpy.context.object; bpy.ops.object.shade_smooth()
    m=bpy.data.materials.new('eye'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.25; b.inputs['Coat Weight'].default_value=.25; b.inputs['Specular IOR Level'].default_value=.15; b.inputs['Coat Roughness'].default_value=.01; b.inputs['Subsurface Weight'].default_value=.1; b.inputs['Subsurface Scale'].default_value=.02
    tc=N.new('ShaderNodeTexCoord'); nm=N.new('ShaderNodeVectorMath'); nm.operation='NORMALIZE'; K.new(tc.outputs['Object'],nm.inputs[0]); dt=N.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=look; K.new(nm.outputs[0],dt.inputs[0]); ac=N.new('ShaderNodeMath'); ac.operation='ARCCOSINE'; K.new(dt.outputs['Value'],ac.inputs[0])
    r=N.new('ShaderNodeValToRGB'); K.new(ac.outputs[0],r.inputs[0]); e=r.color_ramp.elements
    st=[(0,'#050303'),(.33,'#050303'),(.36,'#2a1004'),(.47,'#6e3510'),(.57,'#3c1a08'),(.63,'#0e0503'),(.655,'#0e0503'),(.69,'#e6ddd8'),(1,'#efe8e3')]
    while len(e)<len(st): e.new(.5)
    for q,(p,c) in zip(e,st): q.position=p; q.color=lin(c)
    nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=14; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='OVERLAY'; mx.inputs[0].default_value=.35; K.new(nm.outputs[0],nz.inputs['Vector']); K.new(r.outputs[0],mx.inputs[6]); K.new(nz.outputs[0],mx.inputs[7]); K.new(mx.outputs[2],b.inputs['Base Color'])
    sp=N.new('ShaderNodeSeparateXYZ'); K.new(nm.outputs[0],sp.inputs[0]); lo=N.new('ShaderNodeMapRange'); lo.inputs[1].default_value=.25; lo.inputs[2].default_value=-.5; lo.inputs[3].default_value=.0; lo.inputs[4].default_value=.45; K.new(sp.outputs[2],lo.inputs[0])
    r2=N.new('ShaderNodeValToRGB'); K.new(ac.outputs[0],r2.inputs[0]); e2=r2.color_ramp.elements; e2[0].position=.31; e2[0].color=(0,0,0,1); e2[1].position=.44; e2[1].color=lin('#b8651c'); z=e2.new(.60); z.color=(0,0,0,1)
    sc_=N.new('ShaderNodeVectorMath'); sc_.operation='SCALE'; K.new(r2.outputs[0],sc_.inputs[0]); K.new(lo.outputs[0],sc_.inputs['Scale']); last=sc_.outputs[0]
    for dr_,a_,st_ in (((-.26,-1,.30),.155,7.),((.22,-1,-.22),.07,2.)):
        dn_=N.new('ShaderNodeVectorMath'); dn_.operation='DOT_PRODUCT'; dn_.inputs[1].default_value=Vector(dr_).normalized(); K.new(nm.outputs[0],dn_.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=math.cos(a_*1.12); mr.inputs[2].default_value=math.cos(a_*.9); mr.inputs[4].default_value=st_; K.new(dn_.outputs['Value'],mr.inputs[0]); ad=N.new('ShaderNodeVectorMath'); K.new(last,ad.inputs[0]); K.new(mr.outputs[0],ad.inputs[1]); last=ad.outputs[0]
    K.new(last,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; o.data.materials.append(m)
for s in (-1,1): eye(s)
# ---------- hair tools
def hairmat(name,mel=1.,red=.05,rough=.36):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); h=N.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='MELANIN'; h.inputs['Melanin'].default_value=mel; h.inputs['Melanin Redness'].default_value=red; h.inputs['Roughness'].default_value=rough; h.inputs['Random Color'].default_value=.25; o=N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(h.outputs[0],o.inputs[0]); return m
def strands(name,P,r,mat,tip=.35):
    """P: strands x points x 3"""
    n,k,_=P.shape; c=bpy.data.hair_curves.new(name); c.add_curves([k]*n); c.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel())
    ra=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(r*np.linspace(1,tip,k),n).astype(np.float32)); c.materials.append(mat); o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); return o
HM=hairmat('hair'); BM=hairmat('brow',.95,.3,.4)
D=np.ascontiguousarray(np.broadcast_to(d,g.n))
def push(p,off,it=3):
    for _ in range(it):
        e=.02; v=g.at(D,p); n=np.stack([g.at(D,p+np.eye(3)[i]*e)-g.at(D,p-np.eye(3)[i]*e) for i in range(3)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9; p=p+n*(off-v)[...,None]
    return p,n
# brows, one raised higher: mischief
for s in (-1,1):
    n=900; u=rng.random(n); lift=.06 if s>0 else 0; x=s*(.13+.50*u); z=.395+.120*np.sin(u*2.5+.15)-.03*u+lift+rng.normal(size=n)*.019*(1-.75*u); P=np.stack([x,np.full(n,-1.),z],-1); P[:,1]=g.front(D,x,z); P,nn=push(P,.0)
    dirv=np.stack([s*np.ones(n),np.full(n,.35)+.6*u,.75-1.15*u],-1); dirv/=np.linalg.norm(dirv,axis=1,keepdims=True); k=np.linspace(0,1,6)[None,:,None]; S=P[:,None]+dirv[:,None]*k*(.095*rng.uniform(.7,1.1,n))[:,None,None]
    S,_=push(S.reshape(-1,3),.0); S=S.reshape(n,6,3)+nn[:,None]*.014*np.sin(k*2.6); strands('brow',S,.0019,BM)
# lashes along the upper lid
for s in (-1,1):
    n=46; dx=np.linspace(-.20,.285,n); uz=rims(dx,s)[0]+.004; R=ER+.046; x=s*(EX+dx); y=EY-np.sqrt(np.clip(R*R-dx**2-(uz-EZ)**2,.0001,None)); P=np.stack([x,y,uz],-1)
    k=np.linspace(0,1,7)[None,:,None]; le=(.030+.085*np.clip((dx+.17)/.44,0,1)**1.3)*rng.uniform(.85,1.1,n); out=np.stack([s*(dx*2.2+rng.normal(size=n)*.08),np.full(n,-1.),np.full(n,-.05)],-1); out/=np.linalg.norm(out,axis=1,keepdims=True)
    strands('lash',P[:,None]+out[:,None]*k*le[:,None,None]+np.array([0,0,1])*k**2*(le*.95)[:,None,None],.0058,BM,.1)
# ---------- teeth, gum, tongue
mg=G((-.5,-1.1,-.95),(.5,-.3,-.2),.006); teeth=None
def arc(x,y0): return y0+.95*x**2
yt=float(g.front(skin0,np.array([0.]),np.array([ZC]))[0])+.075
xsT=[(.058,.050,.066),(.146,.037,.050),(.219,.035,.045),(.286,.031,.038)]
for s in (-1,1):
    for x,w,hh in xsT:
        x0=s*(x+(.012)); zc=zmid(x)+.026-hh; b=np.maximum.reduce([np.broadcast_to(np.abs(mg.x-x0)-w+.02,mg.n),np.broadcast_to(np.abs(mg.y-arc(x0,yt))-.012,mg.n),np.broadcast_to(np.abs(mg.z-zc)-hh+.02,mg.n)])
        qx=np.maximum(np.abs(mg.x-x0)-w+.022,0);qy=np.maximum(np.abs(mg.y-arc(x0,yt))-.010,0);qz=np.maximum(np.abs(mg.z-zc)-hh+.022,0); b=L(qx,qy,qz)-.022; teeth=b if teeth is None else np.minimum(teeth,b)
mg.mesh(teeth,'teeth',M('teeth','#f4ece0',.18,.3,(1,.8,.6),.02,coat=.6))
mg.mesh(mg.path([(x,arc(x,yt)+.025,zmid(x)+.045) for x in np.linspace(-.33,.33,12)],[.045]*12),'gum',M('gum','#a8453f',.3,.4,coat=.5))
tg=smin(mg.ell((0,yt+.16,ZC-.235),(.20,.20,.075),-.25),mg.ell((0,yt+.10,ZC-.205),(.13,.12,.055),-.2),.05); tg=smax(tg,-mg.cap((0,yt-.1,ZC-.135),(0,yt+.2,ZC-.115),.014,.014),.05); mg.mesh(tg,'tongue',M('tongue','#c2504c',.28,.5,coat=.5,bump=.2,bs=80))
bpy.ops.mesh.primitive_uv_sphere_add(radius=.40,location=(0,-.36,-.56),segments=48,ring_count=24); o=bpy.context.object; o.scale=(1,.75,.62); o.data.materials.append(M('throat','#3a0d0d',.6))
# ---------- hair: combed from a centre part into two braids
AN=[np.array([s*.90,.30,.02]) for s in (-1,1)]
def scalp(s,n,lay):
    v=rng.random(n)**.9; part=np.stack([s*(.012+.02*rng.random(n)),-.80+1.75*v,np.zeros(n)],-1)
    a=np.pi*(.245+.66*v); R=.97; roots=np.stack([s*(.010+.018*rng.random(n)),.10-np.cos(a)*1.02,.30+np.sin(a)*.95],-1)
    tt=rng.random(n); hl=rng.random(n)<.42                                           # some roots lie along the hairline
    b=tt*1.0; hx=s*(.03+.80*np.sin(b*1.45)); hz=.86-.70*b**1.7; hy=-.62+.62*b**1.5; roots[hl]=np.stack([hx,hy,hz],-1)[hl]
    an=AN[0 if s<0 else 1]+rng.normal(size=(n,3))*[.02,.07,.07]
    k=np.linspace(0,1,26)[None,:,None]; c=np.array([0,.10,.30]); r0=roots-c; r1=an-c; l0=np.linalg.norm(r0,axis=1); l1=np.linalg.norm(r1,axis=1); u0=r0/l0[:,None]; u1=r1/l1[:,None]; om=np.arccos(np.clip((u0*u1).sum(1),-1,1))[:,None,None]; om=np.maximum(om,.05)
    S=(np.sin((1-k)*om)*u0[:,None]+np.sin(k*om)*u1[:,None])/np.sin(om); P=c+S*1.0; P,nn=push(P.reshape(-1,3),.0,4); w=np.sin(np.linspace(0,1,26)*np.pi)[None,:]
    rw=np.where(hl,b*5,v*9)%1; rw=np.sqrt(np.clip(1-(2*rw-1)**2,0,1))
    off=(.008+lay*(.25+.75*rng.random(n)**.5)*rw)[:,None]*(.40+.60*w)+.012*np.sin(np.linspace(0,1,26)*40+rng.random(n)[:,None]*1.2)*w*.35
    return (P+nn*off.reshape(-1,1)).reshape(n,26,3)
for s in (-1,1): strands('scalp',scalp(s,26000,.105),.0030,HM,.8)
def wisps(n):
    a=rng.uniform(-1.25,1.25,n); x=np.sin(a)*.80; z=.95-.42*(np.abs(a)/1.25)**2.1; p=np.stack([x,np.full(n,-.5),z],-1); p[:,1]=g.front(D,x,z); p,nn=push(p,.0); l=rng.uniform(.06,.17,n); k=np.linspace(0,1,9)[None,:,None]; sd=np.sign(a)
    dr=np.stack([sd*.9,np.full(n,-.2),-.35-.4*rng.random(n)],-1); S=p[:,None]+dr[:,None]*k*l[:,None,None]+np.stack([sd*-.25,0*a,.35*np.ones(n)],-1)[:,None]*(k**2)*l[:,None,None]; S,_=push(S.reshape(-1,3),.012); strands('wisps',S.reshape(n,9,3),.0026,HM,.2)
    u=rng.normal(size=(n,3)); u[:,2]=np.abs(u[:,2]); u[:,1]=np.abs(u[:,1])*.7-.1; u/=np.linalg.norm(u,axis=1,keepdims=True); p,nn=push(np.array([0,.1,.3])+u,.05); t=rng.normal(size=(n,3)); S=p[:,None]+(nn[:,None]*.5+t[:,None]*.45)*k*l[:,None,None]*.9+t[:,None]*np.array([.3,-.3,-.5])*k**2*l[:,None,None]; strands('fly',S,.0020,HM,.2)
wisps(260)
def under(s):                                                                        # dark scalp under the strands
    pass
def braid(s,P0,ctrl,turns,rad,n=2600):
    C=np.array(ctrl,float); m=220; t=np.linspace(0,1,m); T=t*(len(C)-1); i=np.clip(T.astype(int),0,len(C)-2); f=(T-i)[:,None]; p=lambda j:C[np.clip(j,0,len(C)-1)]
    B=.5*((2*p(i))+(-p(i-1)+p(i+1))*f+(2*p(i-1)-5*p(i)+4*p(i+1)-p(i+2))*f**2+(-p(i-1)+3*p(i)-3*p(i+1)+p(i+2))*f**3)
    tg=np.gradient(B,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); u=np.cross(tg,[0,1,0]); u/=np.linalg.norm(u,axis=1,keepdims=True); w=np.cross(tg,u); R=rad*(1-.38*t)*np.clip(t*14+.55,0,1)
    for a in range(3):
        ph=2*np.pi*(turns*t+a/3); cx=np.sin(ph)*.80; cy=np.sin(2*ph)*.42; ctr=B+u*(cx*R)[:,None]+w*(cy*R)[:,None]
        ct=np.gradient(ctr,axis=0); ct/=np.linalg.norm(ct,axis=1,keepdims=True); a1=np.cross(ct,w); a1/=np.linalg.norm(a1,axis=1,keepdims=True); a2=np.cross(ct,a1)
        k=n//3; rr=np.sqrt(rng.random(k))[:,None]; th=rng.random(k)[:,None]*2*np.pi+t[None]*5; fr=1+.03*np.sin(t[None]*60+rng.random((k,1))*6)
        S=ctr[None]+(rr*np.cos(th)*fr*R*.56)[...,None]*a1[None]+(rr*np.sin(th)*fr*R*.50)[...,None]*a2[None]; strands('braid',S,.0045,HM,1.)
    return B,tg,R
PUR=M('bead','#6a1fd0',.12,.15,(.6,.3,1),.05,coat=1); GOLD=M('gold','#ffb52e',.22); GOLD.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
def torus(p,axis,R,r,mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,minor_segments=24,location=p); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(axis)); bpy.ops.object.shade_smooth(); o.data.materials.append(mat)
for s in (-1,1):
    c=[(s*.90,.30,.02),(s*1.14,.22,-.10),(s*1.26,.06,-.50),(s*1.20,-.10,-.98),(s*1.10,-.14,-1.42)] if s<0 else [(s*.90,.30,.02),(s*1.16,.22,-.04),(s*1.38,.10,-.34),(s*1.48,.0,-.80),(s*1.36,-.10,-1.28)]
    B,tg,R=braid(s,None,c,4.2,.155)
    for f,mt in ((.055,PUR),(.93,PUR),(.965,GOLD)):
        i=int(f*219); torus(B[i],tg[i],R[i]*.80,.055,mt)
HEADOBJ=list(sc.collection.objects)
exec(open('body.py').read())
exec(open('pose.py').read())
# ---------- light and camera
KEY=520
def area(loc,tgt,size,pw,col):
    l=bpy.data.lights.new('a','AREA'); l.energy=pw; l.size=size; l.color=lin(col)[:3]; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()

w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=lin('#2a1638'); w.node_tree.nodes['Background'].inputs[1].default_value=.55
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); cam.lens=75; co.location=(-1.5,-8.1,-.1); co.rotation_euler=(Vector((.0,0,-.28))-co.location).to_track_quat('-Z','Y').to_euler(); cam.dof.use_dof=False; sc.camera=co
sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences if 'cycles' in bpy.context.preferences.addons else None
if p and sys.platform=='darwin': p.compute_device_type='METAL'; p.get_devices(); [setattr(x,'use',x.type=='METAL') for x in p.devices]; sc.cycles.device='GPU'
sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=RES; sc.render.resolution_y=RES; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.25; sc.render.filepath=os.path.abspath(OUT); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('head.blend')) if 'save' in args else None
exec(open('shot_cut.py' if os.environ.get('WHAT') else 'shot_'+MODE+'.py').read())
if os.environ.get('CROP'):
    r=sc.render; r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,os.environ['CROP'].split(','))
bpy.ops.render.render(write_still=True)
