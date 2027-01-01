# Things she earns, wears and spells, one picture each.   blender -b -P things.py -- out_folder 420 48
exec(open(__file__.replace('things.py','kit.py')).read())
DIR=OUT; os.makedirs(DIR,exist_ok=True); ONLY=os.environ.get('ONLY'); studio(); sc.view_settings.exposure=.25
def pic(name,objs,loc,tgt,lens=70):
    if ONLY and not re.match(ONLY,name): return
    for o in sc.collection.objects:
        if o.type not in('LIGHT','CAMERA'): o.hide_render=o not in objs
    aim(loc,tgt,lens); shoot(DIR+'/'+name+'.png',RES,RES,SPP)
def gold(n,r):
    m=M(n,'#d6a300',r,0,coat=.6); b=m.node_tree.nodes['Principled BSDF'].inputs; b['Metallic'].default_value=.45; b['Emission Color'].default_value=lin('#ffb400'); b['Emission Strength'].default_value=.05; return m
def metal(n,c,r=.2): m=M(n,c,r); m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1; return m
GOLD=gold('gold',.2); SILV=metal('silv','#d8dae6',.2); PUR=M('pur','#5a1cc0',.25,0,coat=1)
# shoes, modelled once in body.py
seg=cut(_b,'# ---------- shoes','from mathutils import Matrix'); exec(seg); SHOE=list(parts)
for o in SHOE: o.matrix_world=Ro(math.radians(-58),4,'Z')
pair=[]
for o in SHOE: q=o.copy(); sc.collection.objects.link(q); q.matrix_world=T((.62,.62,0))@Ro(math.radians(-66),4,'Z'); pair.append(q)
for n,c,st in (('purple','#5416b8','#ffb02e'),('red','#a80d24','#f4f1f6'),('black','#16101c','#a80d24'),('silver','#c9ccda','#5416b8')):
    def uc2(v,c=c,st=st):
        k=np.tile(RGB(c),(len(v),1)); x,y,z=v.T; k[z>.70+.22*(y-.16)]=RGB('#f4f1f6'); g_=np.abs((z-.30)-.55*(y+.05))<.045; k[g_&(y>-.28)&(y<.42)&(np.abs(x)>.12)]=RGB(st); return k
    m=parts[0].data; a=m.color_attributes.get('c');
    if a: m.color_attributes.remove(a)
    paint(parts[0],uc2); pic('shoes-'+n,SHOE+pair,(0,-6.2,2.5),(.25,.25,.34),88)
# jersey, as it is cut for the heroes
b=G((-1.2,-.7,-4.1),(1.2,1.1,-1.2),.015); xb,yb,zb=b.x,b.y,b.z
exec(cut(_b,'fold=.5*','J=b.mesh(j')); J=b.mesh(j,'jersey',JM); smooth(J,2)
CLAW=lambda x,z:np.minimum.reduce([np.maximum(np.abs(x-.16*i-.12*(z+2.75)-.03)-.040*np.clip(1-((z+2.72)/.42)**2,0,1),np.abs(z+2.72)-.42) for i in (-1,0,1)])
for n,c,sd,tr in (('red','#9c0c22','#120d17','#e9e5ea'),('purple','#4a17a6','#e9e5ea','#e9e5ea'),('black','#16101c','#9c0c22','#e9e5ea'),('silver','#c3c6d4','#4a17a6','#4a17a6')):
    def jc2(v):
        x,y,z=v.T; k=np.tile(RGB(c),(len(v),1)); e=np.abs(x)-(.50+.10*np.clip(-(z+2.4),0,1)); up=z+2.3
        k=lay(k,np.maximum(-e,up),sd); k=lay(k,np.maximum(np.abs(e)-.020,up),tr); k=lay(k,np.maximum(np.sqrt(x**2+(y-.05)**2)-.465,-(z+1.66)),tr)
        for s in (-1,1): k=lay(k,(np.sqrt(((x-s*.99)/.37)**2+((y-.22)/.62)**2+((z+1.86)/.50)**2)-1.13)*.4,tr)
        return lay(k,np.where(y<.2,CLAW(x,z),1),tr)
    m=J.data; a=m.color_attributes.get('c')
    if a: m.color_attributes.remove(a)
    paint(J,jc2); pic('jersey-'+n,[J],(.9,-9,-2.2),(0,.2,-2.55),92)
# scrunchies for braids, puffs, ponytails or a hijab's edge
s_=G((-1.1,-1.1,-.5),(1.1,1.1,.5),.014); an=np.arctan2(s_.y,s_.x); rr=np.hypot(s_.x,s_.y); d=L(rr-.62-.035*np.sin(an*13),s_.z-.05*np.sin(an*9+1),0*rr)-(.25+.045*np.sin(an*26+s_.z*6)+.03*np.sin(an*11))
SB=s_.mesh(d,'scr',None); smooth(SB,2); SB.matrix_world=Ro(math.radians(38),4,'X')
for n,c in (('silver','#c9ccda'),('red','#b3122b'),('violet','#7a3ce0'),('gold','#f0a81e')):
    SB.data.materials.clear(); SB.data.materials.append(M('s'+n,c,.55,0,sheen=.8,bump=.3,bs=90)); pic('band-'+n,[SB],(0,-7,1.2),(0,0,0),100)
# the league cup, turned like a pot, with two handles and a claw cut in the front
c_=G((-1.25,-.9,-1.35),(1.25,.9,1.25),.014); r=np.hypot(c_.x,c_.y); z=c_.z
prof=np.interp(z,[-1.3,-1.02,-1.0,-.80,-.62,-.45,-.30,-.05,.30,.75,1.12],[.58,.58,.50,.34,.13,.12,.20,.48,.64,.70,.74]); cup=smax((r-prof)*.8,np.abs(z+.09)-1.20,.03); cup=smax(cup,-np.maximum((r-prof+.07)*.8,-(z+.02)),.02)
for s in (-1,1): cup=smin(cup,c_.path([(s*.68,0,.92),(s*1.02,0,.90),(s*1.10,0,.55),(s*.86,0,.20),(s*.54,0,.10)],[.065,.07,.07,.065,.055],.03),.04)
cl=np.minimum.reduce([c_.path([(x0+.10,-.75,.72),(x0+.02,-.75,.42),(x0-.10,-.62,.12)],[.015,.055,.012],.01) for x0 in (-.22,0,.22)]); cup=smax(cup,-cl,.02)
world('#fff0c0',.7); CUP=c_.mesh(cup,'cup',GOLD); smooth(CUP,2); pic('cup',[CUP],(.8,-8,1.3),(0,0,-.05),92)
# star: solid when earned, and a hollow ring of silver while it is still to come
g3=G((-1.15,-.4,-1.15),(1.15,.4,1.15),.013); a5=np.arctan2(g3.x,g3.z); rr=np.hypot(g3.x,g3.z); th=np.abs((a5+math.pi/5)%(2*math.pi/5)-math.pi/5); px=rr*np.cos(th); py=rr*np.sin(th)
R1,R2=1.0,.50; A=V3(R1,0,0); Bp=V3(R2*math.cos(math.pi/5),R2*math.sin(math.pi/5),0); n_=V3(Bp[1]-A[1],-(Bp[0]-A[0]),0); n_/=np.linalg.norm(n_); sd_=(px-A[0])*n_[0]+(py-A[1])*n_[1]; sd_=sd_*(1 if (0-A[0])*n_[0]<0 else -1)
st=smax(sd_+.10,np.abs(g3.y)-.10+.16*np.clip(rr,0,1)*0-.10*np.clip(-sd_*1.6,0,.6),.12)-.05; ST=g3.mesh(st,'star',gold('sg',.24)); smooth(ST,3); pic('star',[ST],(.9,-8,.6),(0,0,0),104)
ho=smax(st,-(sd_+.30),.05); SO=g3.mesh(ho,'starring',M('glassy','#8f86a8',.3,0,coat=.6)); smooth(SO,2); pic('star-open',[SO],(.9,-8,.6),(0,0,0),104)
# ball trails
world('#1a0c2a',.6)
BR=.66; exec(cut(_b,'# ---------- ball','ball.location=BC')); ball.location=(.95,0,.85); ball.rotation_euler=(.5,.35,.4); bpy.context.view_layer.update()
def emi(n,c,s): m=bpy.data.materials.new(n); m.use_nodes=True; b2=m.node_tree.nodes['Principled BSDF']; b2.inputs['Base Color'].default_value=lin(c); b2.inputs['Emission Color'].default_value=lin(c); b2.inputs['Emission Strength'].default_value=s; b2.inputs['Roughness'].default_value=.3; return m
def curve(P,r0,r1,m):
    c=bpy.data.curves.new('k','CURVE'); c.dimensions='3D'; s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u=True; s.order_u=4
    for i,p in enumerate(P): s.points[i].co=(*p,1); s.points[i].radius=r0+(r1-r0)*i/(len(P)-1)
    c.bevel_depth=1; c.bevel_resolution=6; c.materials.append(m); o=bpy.data.objects.new('k',c); sc.collection.objects.link(o); return o
arcp=lambda off,t:(-1.5+2.1*t+off*.5*(1-.3*t),0,-1.5+2.3*t**.62-off*.5*(1-.3*t))
sw=[curve([arcp(o_,t) for t in np.linspace(.0+abs(o_)*.3,.92,9)],.015,.13,emi('sw%d'%i,c,1.1)) for i,(o_,c) in enumerate(((-.55,'#ff2f4f'),(0,'#f4f0ff'),(.55,'#8a3cff')))]
pic('trail-swoosh',[ball]+sw,(0,-8,.2),(0,0,-.05),84)
def many(kind,mt,n=9):
    O=[]
    for i,t in enumerate(np.linspace(.0,.80,n)):
        x,y,z_=arcp(((i%3)-1)*.45,t); s=.10+.17*t
        if kind=='star': o=ST.copy(); o.matrix_world=T((x,y,z_))@Ro(i*.7,4,'Y')@mathutils.Matrix.Scale(s*1.1,4)
        else: bpy.ops.mesh.primitive_uv_sphere_add(radius=s,location=(x,y,z_),segments=40,ring_count=20); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(mt)
        if kind=='star': sc.collection.objects.link(o)
        O.append(o)
    return O
pic('trail-stars',[ball]+many('star',None),(0,-8,.2),(0,0,-.05),84)
bub=M('bub','#b9a2ff',.03,0,coat=1); bub.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.55; pic('trail-bubbles',[ball]+many('b',bub,11),(0,-8,.2),(0,0,-.05),84)
cw=[curve([arcp(o_,t) for t in np.linspace(.12+.1*abs(i-1),.86,7)],.0,.0,emi('cw%d'%i,'#ff2f4f',1.)) for i,o_ in enumerate((-.6,0,.6))]
for o in cw:
    for i,p in enumerate(o.data.splines[0].points): p.radius=.17*math.sin(math.pi*(i+.15)/6.6)
pic('trail-claw',[ball]+cw,(0,-8,.2),(0,0,-.05),84)
# clue pictures for short words: a mug for "cup" and a lake ship for "ship"
world('#ffe2b8',.45)
import types
def solid(f,n,mat): o=f; return o
gm=G((-1.2,-1.05,-1.1),(1.55,1.05,1.1),.014); r=np.hypot(gm.x,gm.y); wall=smax(smax(r-(.86+.05*gm.z),np.abs(gm.z)-.95,.10),-smax(r-(.74+.05*gm.z),-(gm.z+.78),.06),.05)
hd=gm.path([(.78,0,.55),(1.22,0,.50),(1.34,0,.02),(1.18,0,-.42),(.74,0,-.50)],[.12,.12,.12,.12,.12],.03); hd=smax(hd,-(r-.80),.03); mug=smin(wall,hd,.06)
MG=gm.mesh(mug,'mug',M('mugm','#a30a20',.18,0,coat=.9)); smooth(MG,3); pic('clue-cup',[MG],(1.2,-8,3.0),(.12,0,0),84)
def block(pts,z0,z1,mat,bev):
    n=len(pts); me=bpy.data.meshes.new('sh'); me.from_pydata([(x,y,z0) for x,y in pts]+[(x*1.06,y*1.14,z1) for x,y in pts],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); o=bpy.data.objects.new('sh',me); sc.collection.objects.link(o); me.materials.append(mat); m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=4; me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); m.harden_normals=True; return o
oval=lambda a,b,p:[(a*math.copysign(abs(math.cos(t))**p,math.cos(t))+(.34*a*max(0,math.cos(t))**3),b*math.copysign(abs(math.sin(t))**.8,math.sin(t))*(1-.45*max(0,math.cos(t))**2)) for t in np.linspace(0,2*math.pi,48,endpoint=False)]
hullr=M('hl','#c8203c',.25,0,coat=.7); whs=M('whs','#f6f2fb',.35,0,coat=.4); pu=M('pus','#5f2fc0',.3,0,coat=.6); gl_=M('gls','#2b2b66',.08,0,coat=1)
S=[block(oval(1.25,.52,.75),-1.0,-.42,hullr,.05),block(oval(1.30,.58,.75),-.42,-.26,whs,.04),block([(-1.0,-.40),(.72,-.40),(.72,.40),(-1.0,.40)],-.26,.16,whs,.07),block([(-.72,-.31),(.42,-.31),(.42,.31),(-.72,.31)],.16,.50,whs,.07)]
for x in (-.35,.05):
    bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=.62,location=(x,0,.78),vertices=48); o=bpy.context.object; bpy.ops.object.shade_auto_smooth(); o.data.materials.append(pu); S.append(o)
    bpy.ops.mesh.primitive_cylinder_add(radius=.158,depth=.14,location=(x,0,1.0),vertices=48); o=bpy.context.object; bpy.ops.object.shade_auto_smooth(); o.data.materials.append(whs); S.append(o)
for z,X in ((-.06,(-.78,-.42,-.06,.30,.62)),(.33,(-.50,-.14,.22))):
    for x in X:
        y=-.43 if z<0 else -.335
        bpy.ops.mesh.primitive_cylinder_add(radius=.10,depth=.05,location=(x,y,z),rotation=(math.pi/2,0,0),vertices=40); o=bpy.context.object; o.data.materials.append(gl_); S.append(o)
pic('clue-ship',S,(1.5,-8,1.5),(.1,0,0),74)
