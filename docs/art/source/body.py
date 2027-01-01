V3=lambda *a:np.array(a,float)
def paint(o,fn):
    m=o.data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); c=fn(v.reshape(-1,3)); a=m.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel())
    mt=m.materials[0]; N=mt.node_tree.nodes
    if not N.get('vc'): q=N.new('ShaderNodeAttribute'); q.name='vc'; q.attribute_name='c'; mt.node_tree.links.new(q.outputs[0],N['Principled BSDF'].inputs['Base Color'])
RGB=lambda h:np.array(lin(h)[:3])
def smooth(o,n): o.modifiers.new('s','SMOOTH').iterations=n
SH={-1:V3(-.66,.22,-1.74),1:V3(.66,.24,-1.78)}; HP={-1:V3(-.36,.34,-3.62),1:V3(.36,.36,-3.62)}
EL={-1:V3(-1.52,.05,-1.02),1:V3(1.52,.55,-2.30)}; WR={-1:V3(-1.98,-.30,.05),1:V3(2.26,.10,-1.72)}
KN={-1:V3(-.72,-.88,-4.28),1:V3(.74,.42,-4.90)}; AN2={-1:V3(-.66,-.18,-5.42),1:V3(1.02,1.50,-5.42)}
BR=.66; BC=V3(-2.16,-.52,.90)
if MODE=='play':
    EL={-1:V3(-1.28,.34,-2.62),1:V3(1.30,.30,-2.62)}; WR={-1:V3(-1.46,-.66,-2.92),1:V3(1.25,-.78,-2.30)}
    KN={-1:V3(-.66,-.42,-4.62),1:V3(.74,-.62,-4.56)}; AN2={-1:V3(-.78,.34,-5.66),1:V3(.86,-.10,-5.66)}; BC=V3(-1.50,-1.12,-3.66)
b=G((-3.1,-1.95,-5.95),(3.1,2.1,1.6),.019) if MODE=='title' else G((-2.4,-2.0,-6.05),(2.3,1.3,-.8),.019)
arm={}
def fing(pts,r0,r1): return b.path(pts,np.linspace(r0,r1,len(pts)),.02)
skinb=None
def add(q,k=.06):
    global skinb; skinb=q if skinb is None else smin(skinb,q,k)
add(b.ell((0,.22,-2.05),(.66,.42,.62))); add(b.ell((0,.28,-2.9),(.55,.40,.75)),.2); add(b.cap((0,.18,-.9),(0,.22,-1.8),.28,.36),.15)
for s in (-1,1):
    add(b.sph(SH[s],.24),.18); add(b.cap(SH[s],EL[s],.205,.165),.1); d1=EL[s]+(WR[s]-EL[s])*.3; add(b.cap(EL[s],d1,.160,.180),.06); add(b.cap(d1,WR[s],.180,.118),.08)
    add(b.cap(HP[s],KN[s],.36,.235),.1); d1=KN[s]+(AN2[s]-KN[s])*.32+V3(0,.06,0); add(b.cap(KN[s],d1,.225,.235),.08); add(b.cap(d1,AN2[s],.235,.145),.08); add(b.sph(KN[s]+V3(0,-.05,.02),.20),.08)
# hand that grips the ball
n=WR[-1]-BC; n/=np.linalg.norm(n); a=np.cross(n,V3(0,-1,.2)); a/=np.linalg.norm(a); c=np.cross(n,a); H=BR+.075
on=lambda th,ph,h=H: BC+h*(np.cos(th)*n+np.sin(th)*(np.cos(ph)*a+np.sin(ph)*c))
add(b.cap(WR[-1],on(.12,0,H+.06),.125,.17),.1)
for ph in (1.05,1.45,1.85,2.25): add(b.cap(on(.1,ph,H+.05),on(.45,ph),.13,.095),.06); add(fing([on(.45,ph),on(.72,ph),on(.98,ph),on(1.18,ph)],.085,.062),.035)
add(fing([on(.1,.2,H+.05),on(.42,.15),on(.72,.2),on(.92,.28)],.11,.068),.05)
# open, happy hand
f=WR[1]-EL[1]; f/=np.linalg.norm(f); up=V3(0,-.55,.85); up-=f*(up@f); up/=np.linalg.norm(up); pn=np.cross(f,up); pc=WR[1]+f*.24
add(b.cap(WR[1],pc,.125,.15),.08); add(b.cap(pc+up*.07,pc-up*.07,.135,.135),.05)
for i,(sp,l) in enumerate([(.55,.44),(.18,.52),(-.17,.49),(-.52,.38)]):
    d0=f*np.cos(sp)+up*np.sin(sp); q0=pc+up*(.13-.087*i)+f*.06; add(fing([q0,q0+d0*l*.45,q0+d0*l*.78-pn*.02,q0+d0*l-pn*.06],.080,.058),.03)
d0=f*.45+up*.95; d0/=np.linalg.norm(d0); q0=pc+up*.05-f*.1; add(fing([q0,q0+d0*.22,q0+d0*.38+f*.05],.095,.066),.05)
SK=skin.copy(); SK.name='skinb'; sb=b.mesh(skinb,'bodyskin',SK); smooth(sb,3)
def sc_(v):
    c=np.tile(RGB('#70422d'),(len(v),1))
    for s in (-1,1):
        for p,rr,w in ((EL[s],.2,.3),(KN[s]+V3(0,-.2,0),.2,.3)): k=(w*np.exp(-((v-p)**2).sum(1)/rr**2))[:,None]; c=c*(1-k)+RGB('#9a4a35')*k
    return c
m=sb.data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); c_=sc_(v.reshape(-1,3)); at=m.color_attributes.new('c','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([c_,np.ones((len(c_),1))],1).astype(np.float32).ravel())
# ---------- kit
xb,yb,zb=b.x,b.y,b.z
fold=.5*(.014*np.sin(zb*13+xb*6+np.sin(xb*5)*1.5)*np.exp(-((zb+2.95)/.55)**2)+.012*np.sin(xb*15+zb*5+1.2*np.sin(zb*4))*np.exp(-((zb+3.3)/.5)**2)+.010*np.sin((xb+zb)*12)*np.exp(-((zb+2.2)/.45)**2))+.016*np.sin((zb*1.0-xb*.9)*11+np.sin(xb*6))*np.clip((-2.3-zb),0,1)*np.exp(-((xb-.2)/.5)**2)
j=smin(b.ell((0,.22,-2.08),(.74,.52,.72)),b.ell((0,.30,-3.05),(.68,.53,.95)),.25); j=smin(j,b.cap((-.36,.2,-1.60),(.36,.2,-1.60),.25,.25),.12); j=j+fold
j=smax(j,-b.cap((0,.02,-.9),(0,.06,-1.46),.40,.37),.03)
for s in (-1,1): j=smax(j,-b.ell((s*.99,.22,-1.86),(.37,.62,.50)),.03)
j=smax(j,-(zb+3.72+.03*np.sin(xb*7)),.03); j=smax(j,-b.ell((0,.3,-3.95),(.56,.42,.5)),.02)
JM=M('jerseyM','#a8122a',.62,0,sheen=.35,bump=.45,bs=170,spec=.3); J=b.mesh(j,'jersey',JM); smooth(J,2)
J0=j
def ss(d,w=.012): return np.clip(.5-d/(2*w),0,1)[:,None]
def lay(c,d,h,w=.012): k=ss(d,w); return c*(1-k)+RGB(h)*k
def jc(v):
    x,y,z=v.T; c=np.tile(RGB('#9c0c22'),(len(v),1)); e=np.abs(x)-(.50+.10*np.clip(-(z+2.4),0,1)); up=z+2.3
    c=lay(c,np.maximum(-e,up),'#120d17'); c=lay(c,np.maximum(np.abs(e)-.020,up),'#e9e5ea')
    c=lay(c,np.maximum(np.sqrt(x**2+(y-.05)**2)-.465,-(z+1.66)),'#e9e5ea')
    for s in (-1,1): c=lay(c,(np.sqrt(((x-s*.99)/.37)**2+((y-.22)/.62)**2+((z+1.86)/.50)**2)-1.13)*.4,'#e9e5ea')
    return lay(c,-3.66-z-0 if False else z+3.64,'#120d17')
paint(J,jc)
sh=None
for s in (-1,1):
    dv=KN[s]-HP[s]; E=HP[s]+dv*.80; u=dv/np.linalg.norm(dv); q=b.cap(HP[s]+V3(0,0,.05),E,.45,.50); t=(xb-E[0])*u[0]+(yb-E[1])*u[1]+(zb-E[2])*u[2]
    ang=np.arctan2(yb-E[1],xb-E[0]); q=q+.022*np.sin(ang*7+t*3)*np.clip(1.1+t,0,1); q=smax(q,t,.03); q=smax(q,-b.cap(E-u*.45,E+u*.5,.40,.45),.02); sh=q if sh is None else smin(sh,q,.10)
sh=smin(sh,b.ell((0,.32,-3.55),(.64,.50,.36)),.12)
SM=M('shortsM','#17121c',.6,0,sheen=.3,bump=.4,bs=170,spec=.3); S_=b.mesh(sh,'shorts',SM); smooth(S_,2)
def shc(v):
    c=np.tile(RGB('#120d17'),(len(v),1))
    for s in (-1,1):
        dv=KN[s]-HP[s]; u=dv/np.linalg.norm(dv); E=HP[s]+dv*.80; t=(v-E)@u; off=-v[:,0]*s; c=lay(c,np.maximum(np.abs(t+.11)-.042,off),'#b3122b'); ax=HP[s]+np.outer((v-HP[s])@u,u); o=v-ax; o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-9; c=lay(c,np.maximum((.93-o[:,0]*s)*.5,off),'#b3122b')
    return c
paint(S_,shc)
# wristband and socks
wb=M('band','#f2eff4',.85,0,sheen=.6,bump=.6,bs=120)
def tube(p0,p1,r0,r1,mat,rd=.03):
    q=b.cap(p0,p1,r0,r1); u=(p1-p0)/np.linalg.norm(p1-p0); t=(xb-p0[0])*u[0]+(yb-p0[1])*u[1]+(zb-p0[2])*u[2]; q=smax(q,np.maximum(-t,t-np.linalg.norm(p1-p0)),rd); return b.mesh(q,'tube',mat)
e=WR[1]-EL[1]; tube(EL[1]+e*.76,EL[1]+e*.95,.172,.160,wb); e=WR[-1]-EL[-1]; tube(EL[-1]+e*.74,EL[-1]+e*.93,.172,.160,M('band2','#6a1fd0',.85,0,sheen=.6,bump=.6,bs=120))
# ---------- shoes, modelled once and placed
g2=G((-.48,-1.05,-.12),(.48,.62,1.05),.0125)
foot=smin(g2.ell((0,.12,.22),(.235,.36,.26)),g2.ell((0,-.48,.17),(.285,.44,.20)),.16); foot=smin(foot,g2.cap((0,.02,.30),(0,-.42,.25),.22,.19),.12); foot=smin(foot,g2.cap((0,.16,.3),(0,.17,.80),.215,.235),.12)
foot=smax(foot,-(g2.z-.05),.02); foot=smax(foot,(g2.z-.80-.22*(g2.y-.16)),.04); foot=smax(foot,-g2.cap((0,.17,.62),(0,.17,1.2),.165,.185),.03)
out=smin(L(g2.x/1.0,(g2.y-.16)*.86,0*g2.z)-.285,L(g2.x/1.02,(g2.y+.50)*.74,0*g2.z)-.325,.30); sole=smax(out,np.abs(g2.z-.055)-.085,.05); sole=sole+.003*np.sin(g2.y*60)*np.exp(-((g2.z-.03)/.03)**2)
toe=smax(smax(out-.0,g2.z-.17-.06*(g2.y<-.5),.03),-(g2.z-.05),.02); toe=smax(toe,g2.y+.70,.03)
tong=g2.path([(0,-.40,.42),(0,-.22,.50),(0,-.08,.68),(0,-.055,.92)],[.085,.10,.105,.10],.05)
SHM=M('shoe','#5a1cc0',.38,.0,coat=.25,bump=.18,bs=110); WHM=M('sole','#f4f1f6',.42,.1,(1,1,1),.02); LCM=M('lace','#ffffff',.8,0,sheen=.5,bump=.4,bs=150); GDM=M('goldt','#ffb02e',.25); GDM.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
parts=[g2.mesh(foot,'upper',SHM),g2.mesh(sole,'sole',WHM),g2.mesh(toe,'toe',WHM),g2.mesh(tong,'tongue2',M('tng','#8b4cf0',.6,0,sheen=.4))]
def uc(v):
    c=np.tile(RGB('#5416b8'),(len(v),1)); x,y,z=v.T; c[z>.70+.22*(y-.16)]=RGB('#f4f1f6'); w=np.abs((z-.30)-.55*(y+.05))<.045; c[w&(y>-.28)&(y<.42)&(np.abs(x)>.12)]=RGB('#ffb02e'); return c
paint(parts[0],uc)
lc=None
for i,(y,z) in enumerate([(-.46,.40),(-.36,.455),(-.26,.515),(-.17,.60),(-.125,.70)]):
    for k in (-1,1):
        q=g2.path([(k*.165,y+.055,z-.10),(k*.09,y-.01,z+.01),(0,y-.03,z+.045),(-k*.09,y-.035,z+.045),(-k*.165,y-.01,z-.03)],[.024]*5,.01); lc=q if lc is None else np.minimum(lc,q)
for k in (-1,1): lc=np.minimum(lc,g2.path([(0,-.20,.76),(k*.10,-.26,.84),(k*.19,-.26,.77),(k*.10,-.24,.72),(0,-.20,.75)],[.022]*5,.01)); lc=np.minimum(lc,g2.path([(0,-.21,.75),(k*.08,-.30,.66),(k*.14,-.36,.56)],[.02]*3,.01))
parts.append(g2.mesh(lc,'laces',LCM))
from mathutils import Matrix
def place(src,A,toe_,leg):
    up_=-(V3(*leg)); up_/=np.linalg.norm(up_); y_=-V3(*toe_); y_-=up_*(y_@up_); y_/=np.linalg.norm(y_); x_=np.cross(y_,up_); R_=np.stack([x_,y_,up_],1); S0=.92; p=A-R_@V3(0,.17,.62)*S0; Mx=np.eye(4); Mx[:3,:3]=R_*S0; Mx[:3,3]=p
    for o in src: q=o.copy(); bpy.context.collection.objects.link(q); q.matrix_world=Matrix(Mx.tolist())
# ankles flexed: the foot is at its own angle, not straight down the shin
if MODE=='title': place(parts,AN2[-1],V3(-.12,-1,-.25),V3(0,-.10,-1)); place(parts,AN2[1],V3(.25,-.25,-1),V3(.12,.95,-.35))
else: place(parts,AN2[-1],V3(-.22,-1,0),V3(0,0,-1)); place(parts,AN2[1],V3(.28,-1,0),V3(0,0,-1))
for o in parts: bpy.data.objects.remove(o)
for s,lg in (((-1,V3(.03,.35,-.95)),(1,V3(.14,.75,-.6))) if MODE=='title' else ((-1,V3(0,0,-1)),(1,V3(0,0,-1)))): tube(AN2[s]-(AN2[s]-KN[s])*.30,AN2[s]+lg*.05,.205,.185,wb)
# ---------- ball
bg_=G((-.72,-.72,-.72),(.72,.72,.72),.0095); q=bg_.sph((0,0,0),BR); xg,yg,zg=bg_.x,bg_.y,bg_.z
seam=np.minimum(np.minimum(np.abs(xg),np.abs(zg)),np.minimum(np.abs(L(xg-.80,0*yg,zg)-.62+0*yg),np.abs(L(xg+.80,0*yg,zg)-.62+0*yg))); q=q+.022*np.exp(-(seam/.016)**2); BM_=M('ball','#e8651a',.48,.05,bump=.0)
N_=BM_.node_tree.nodes; K_=BM_.node_tree.links; vo=N_.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=26; tc_=N_.new('ShaderNodeTexCoord'); bu=N_.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.45; bu.inputs['Distance'].default_value=.02; bu.invert=True; K_.new(tc_.outputs['Object'],vo.inputs['Vector']); K_.new(vo.outputs[0],bu.inputs['Height']); K_.new(bu.outputs[0],N_['Principled BSDF'].inputs['Normal'])
ball=bg_.mesh(q,'ball',BM_)
def bc(v):
    x,y,z=v.T; sm=np.minimum.reduce([np.abs(x),np.abs(z),np.abs(np.hypot(x-.8,z)-.62),np.abs(np.hypot(x+.8,z)-.62)]); k=np.clip((.026-sm)/.008,0,1)[:,None]; return RGB('#e0560f')*(1-k)+RGB('#120a08')*k
paint(ball,bc); ball.location=BC; ball.rotation_euler=(.5,.35,.4)
