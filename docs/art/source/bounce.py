# The logo come to life: a small dinosaur whose whole body is the ball. POSE=wait | cheer
#   POSE=wait blender -b -P bounce.py -- bounce.png 800 64
exec(open(__file__.replace('bounce.py','kit.py')).read())
POSE=os.environ.get('POSE','wait'); UP=POSE=='cheer'
if CUTE and not globals().get('_CUT'): _CUT=1; exec(compile(cute.bounce(open(__file__).read().split("_CUT=1",1)[1].split('\n',1)[1],UP),'bounce.py','exec')); os._exit(0)   # the cute Bounce is this same script, edited
def skin_(name,col):
    m=M(name,col,.46,.3,(.7,.35,1),.07,spec=.42); N=m.node_tree.nodes; K=m.node_tree.links; vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9; vo.feature='SMOOTH_F1'; tc=N.new('ShaderNodeTexCoord'); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.22; bu.inputs['Distance'].default_value=.04; bu.invert=True; K.new(tc.outputs['Object'],vo.inputs['Vector']); K.new(vo.outputs[0],bu.inputs['Height']); K.new(bu.outputs[0],N['Principled BSDF'].inputs['Normal']); return m
SK_=skin_('bounce','#6a2cc4')
# the ball, turned so its cross shows
BR=1.0; _bb=cut(_b,'# ---------- ball','ball.location=BC')
BR=.66; exec(_bb); BR=1.0; ball.scale=[BR/.66]*3; ball.rotation_euler=(math.radians(4),math.radians(3),math.radians(-16)); ball.location=(0,0,0)
g1=G((-2.9,-1.6,-2.35),(2.5,1.6,2.5),.0175); x_,y_,z_=g1.x,g1.y,g1.z
# a cradle under the ball, from the tail round to the neck, as in the logo
cr=smax(g1.sph((0,0,0),BR+.10),-g1.sph((0,0,0),BR-.03),.02); edge=z_+.52-.42*np.clip(x_,-1,1.1)-.10*np.abs(y_); cr=smax(cr,edge*.85,.06)
H_=V3(1.52,-.34,1.12) if not UP else V3(1.40,-.34,1.34)
d=smin(cr,g1.path([(.86,0,-.50),(1.20,-.06,.05),(1.34,-.20,.55),H_+V3(-.05,.10,-.25)],[.42,.38,.33,.34],.1),.16)
tip=[(-.84,.05,-.52),(-1.45,.12,-.34),(-1.98,.16,.12),(-2.30,.14,.66)] if not UP else [(-.84,.05,-.52),(-1.50,.12,-.55),(-2.10,.16,-.25),(-2.45,.14,.35)]
d=smin(d,g1.path(tip,[.40,.27,.17,.085],.1),.18)
LEG={'wait':[((.52,-.45,-.78),(.58,-.56,-1.62)),((-.52,-.45,-.78),(-.54,-.56,-1.62)),((.66,.5,-.7),(.74,.56,-1.60)),((-.40,.5,-.8),(-.36,.56,-1.60))],
     'cheer':[((.66,-.5,-.62),(1.28,-.95,-.92)),((-.52,-.45,-.78),(-1.00,-.80,-1.48)),((.72,.45,-.6),(1.36,.50,-1.02)),((-.36,.5,-.8),(-.62,.72,-1.66))]}[POSE]
for a,b in LEG: a,b=V3(*a),V3(*b); d=smin(d,g1.cap(a,b,.34,.30),.12); d=smin(d,g1.ell(b+V3(.05,-.06,-.06),(.34,.36,.22)),.08)
d=np.maximum(d,-g1.sph((0,0,0),BR-.02))
if not UP: d=smax(d,-(z_+1.80),.05)
body=g1.mesh(d,'bounce',SK_); smooth(body,3)
def paint_(o,f): paint(o,f)
def bc(v):
    x,y,z=v.T; c=np.tile(RGB('#6a2cc4'),(len(v),1))
    def mix(w,h_): nonlocal c; w=np.clip(w,0,1)[:,None]; c=c*(1-w)+RGB(h_)*w
    for a,b in LEG:
        for k_ in (-.16,.0,.16): mix(np.clip((.075-np.sqrt((x-b[0]-.05-k_)**2+((z-b[2]+.13)*.8)**2+np.maximum(0,y-b[1]+.22)**2*4))/.02,0,1),'#f3e6ff')
    mix(np.clip((-1.55-x)/.6,0,1)*.55,'#3c1292'); return c
paint(body,bc)
# three spikes, the same horn curve as the letters
def horn(an,ln,w,lean):
    c=V3(math.cos(an),0,math.sin(an)); t=V3(-math.sin(an),0,math.cos(an)); p=c*.90; return g1.path([p,p+c*ln*.38+t*lean*.10,p+c*ln*.72+t*lean*.05,p+c*ln*1.0-t*lean*.13],[w,w*.80,w*.46,w*.14],.06)
hs=None
for an,ln,w_ in ((math.radians(160),.95,.32),(math.radians(116),1.30,.40),(math.radians(74),.98,.32)):
    q=horn(an,ln,w_,1.0); hs=q if hs is None else np.minimum(hs,q)
hs=smax(hs,-g1.sph((0,0,0),BR-.02),.02); sp=g1.mesh(hs,'spikes',M('spike','#7b3fe0',.55,.3,(.7,.35,1),.07)); smooth(sp,3)
def sc_(v):
    r=np.sqrt((v**2).sum(1)); w=np.clip((r-1.15)/.95,0,1)[:,None]; return RGB('#5a22b4')*(1-w)+RGB('#ff8fc4')*w
paint(sp,sc_)
# ---------- head, built looking at us and then turned
PRE=set(sc.collection.objects); EX,EY,EZ,ER=.44,-.50,.14,.345
k=G((-1.5,-1.9,-1.4),(1.5,1.4,1.4),.0165); x_,y_,z_=k.x,k.y,k.z
h=k.ell((0,0,.05),(.98,.94,.88)); h=smin(h,k.ell((0,-.72,-.30),(.70,.56,.44)),.34)
for s in (-1,1): h=smin(h,k.ell((s*.56,-.44,-.36),(.34,.34,.28)),.2)
for s in (-1,1): h=smax(h,-k.ell((s*EX,-.95,EZ),(.29,.18,.28)),.14)
W,ZC=(.50,-.40) if UP else (.44,-.44); DP=.40 if UP else .15
zmid=lambda x: ZC+.55*x*x
h0=np.array(np.broadcast_to(h,k.n)); XX=np.broadcast_to(x_,k.n); ZZ=np.broadcast_to(z_,k.n); YY=np.broadcast_to(y_,k.n)
q=np.clip(1-(XX/W)**2,0,None); hole=np.maximum(ZZ-(zmid(XX)+.025*np.sqrt(q)),(zmid(XX)-DP*q**.62)-ZZ); hole=np.where(np.abs(XX)<W,hole,np.hypot(np.abs(XX)-W,ZZ-zmid(W))+.02); hole=np.maximum(hole*.8,YY+.45); h=smax(h0,-hole,.06)
for s in (-1,1): h=smax(h,-k.ell((s*.15,-1.24,-.14),(.045,.07,.032)),.03)
low=lid=None
for s in (-1,1):
    r_=k.sph((s*EX,EY,EZ),0); sh_=np.abs(r_-(ER+.028))-.028; dx=(XX-s*EX)*s; uz=EZ+.235-.95*(dx-.02)**2+.06*dx; lz=EZ-.225+.85*dx**2+.06*dx; ct=YY-(EY-.05)
    o_=np.maximum(smax(smax(sh_,uz-ZZ,.03),ZZ-(uz+.13),.05),ct); l_=np.maximum(smax(smax(sh_,ZZ-lz,.03),(lz-.11)-ZZ,.05),ct); lid=o_ if lid is None else np.minimum(lid,o_); low=l_ if low is None else np.minimum(low,l_)
h=smin(h,low,.12); h=smax(h,-np.minimum(k.sph((EX,EY,EZ),ER+.008),k.sph((-EX,EY,EZ),ER+.008)),.01); h=smin(h,lid,.04)
hd=k.mesh(h,'bhead',SK_); smooth(hd,3)
def hc(v):
    x,y,z=v.T; c=np.tile(RGB('#6a2cc4'),(len(v),1))
    def mix(w,h_): nonlocal c; w=np.clip(w,0,1)[:,None]; c=c*(1-w)+RGB(h_)*w
    mix(np.clip(1-((x/.66)**2+((z+.50)/.36)**2),0,.35)/.35*(y<-.45),'#c6a0f2')
    for s in (-1,1): mix(.6*np.exp(-(((v-[s*.72,-.62,-.24])/[.18,.3,.15])**2).sum(1)),'#ff5fa8')
    for (a,b_) in ((-.34,.72),(0,.84),(.34,.72)): mix(np.clip((.095-np.sqrt((x-a)**2+(z-b_)**2))/.03,0,1)*(y<.1),'#ffb347')
    return c
paint(hd,hc); eye(-1); eye(1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.5,location=(0,-.48,-.50),segments=40,ring_count=20); o=bpy.context.object; o.scale=(1,.8,.62); o.data.materials.append(bpy.data.materials['throat'])
m2=G((-.6,-1.6,-1.1),(.6,-.3,-.2),.012); yf=float(k.front(h0,np.array([0.]),np.array([ZC]),-1.8,0)[0])+.08
if UP: smooth(m2.mesh(m2.ell((0,yf+.14,-.70),(.27,.34,.09),-.25),'tg',M('ttg','#e8607a',.28,.5,coat=.5)),2)
t_=None
for s in (-1,1): q=m2.ell((s*.085,yf,ZC-.045),(.078,.05,.095)); t_=q if t_ is None else np.minimum(t_,q)
m2.mesh(t_,'tt',bpy.data.materials['teeth'])
bpy.context.view_layer.update(); KH=.80
for o in set(sc.collection.objects)-PRE: o.matrix_world=T(H_)@Ro(math.radians(26 if not UP else 20),4,'Z')@Ro(math.radians(-6 if not UP else -14),4,'X')@Ro(math.radians(4 if not UP else 10),4,'Y')@mathutils.Matrix.Scale(KH,4)@o.matrix_world
ALL=[o for o in sc.collection.objects if o.type!='CAMERA']
studio(); sc.view_settings.exposure=-.15
if UP:
    for o in ALL: o.matrix_world=Ro(math.radians(-12),4,'Y')@o.matrix_world
aim((.3,-15,1.3),(-.22,0,.20),92 if not UP else 84); shoot(OUT,RES,RES,SPP)
