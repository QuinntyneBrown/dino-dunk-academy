BEFORE=set(sc.collection.objects)
k=G((-2.6,-2.5,-4.6),(2.6,3.3,2.4),.024); x_,y_,z_=k.x,k.y,k.z
EX,EY,EZ,ER=.66,-.62,.22,.40
h=k.ell((0,0,0),(1.28,1.12,1.02)); h=smin(h,k.ell((0,-.92,-.34),(.80,.62,.50)),.38)
for s in (-1,1): h=smin(h,k.ell((s*.78,-.52,-.42),(.42,.42,.36)),.25)
for s in (-1,1): h=smax(h,-k.ell((s*EX,-1.12,EZ+.02),(.34,.20,.32)),.16)
W,ZC=.60,-.52
def zmid(x): return ZC+.42*x*x
def up(x): return .03*np.sqrt(np.clip(1-(x/W)**2,0,1))
def dn(x): return .40*np.clip(1-(x/W)**2,0,1)**.62
h0=np.array(np.broadcast_to(h,k.n)); XX=np.broadcast_to(x_,k.n); ZZ=np.broadcast_to(z_,k.n); YY=np.broadcast_to(y_,k.n)
q=np.clip(1-(XX/W)**2,0,None); hole=np.maximum(ZZ-(zmid(XX)+up(XX)),(zmid(XX)-.40*q**.62)-ZZ); hole=np.where(np.abs(XX)<W,hole,np.hypot(np.abs(XX)-W,ZZ-zmid(W))+.02); hole=np.maximum(hole*.8,YY+.55); h=smax(h0,-hole,.07)
for s in (-1,1): h=smax(h,-k.ell((s*.20,-1.50,-.16),(.05,.07,.035)),.03)
# lids
low=None;lid=None
for s in (-1,1):
    r_=k.sph((s*EX,EY,EZ),0); sh_=np.abs(r_-(ER+.03))-.03; dx=(XX-s*EX)*s; uz=EZ+.25-.85*(dx-.02)**2+.08*dx; lz=EZ-.25+.75*dx**2+.08*dx; cut=YY-(EY-.05)
    o_=np.maximum(smax(smax(sh_,uz-ZZ,.03),ZZ-(uz+.15),.05),cut); l_=np.maximum(smax(smax(sh_,ZZ-lz,.03),(lz-.12)-ZZ,.05),cut); lid=o_ if lid is None else np.minimum(lid,o_); low=l_ if low is None else np.minimum(low,l_)
h=smin(h,low,.13); h=smax(h,-np.minimum(k.sph((EX,EY,EZ),ER+.008),k.sph((-EX,EY,EZ),ER+.008)),.01); h=smin(h,lid,.045)
# frill with soft scallops, dished like a shell
an=np.arctan2(z_-.30,x_); rr=np.hypot(x_,z_-.30); yd=y_-(.48+.10*rr**2)
fr=smax(rr-(1.86+.10*np.cos(an*11)),np.abs(yd)-.13,.12); fr=smax(fr,-(z_+.95+.35*np.abs(x_)*0),.2); fr=fr+.02*np.cos(an*11)*np.clip(rr-.9,0,1); h=smin(h,fr,.28)
body_=smin(k.ell((0,.25,-2.25),(1.12,1.0,1.10)),k.ell((0,.2,-1.35),(.72,.68,.62)),.35)
hh=smin(h,body_,.18)
aw={}
for s in (-1,1):
    a0=V3(s*.82,.10,-1.55); a1=V3(s*1.55,-.20,-1.05); a2=V3(s*2.02,-.55,-.35); hh=smin(hh,k.path([a0,a1,a2],[.34,.27,.24],.1),.16)
    dd=(a2-a1)/np.linalg.norm(a2-a1)
    for t_ in (-.55,0,.55): vv=dd*math.cos(t_)+V3(s*.9,-.2,-.55)*math.sin(t_); vv/=np.linalg.norm(vv); hh=smin(hh,k.cap(a2,a2+vv*.34,.15,.105),.07)
    l0=V3(s*.58,.10,-3.0); l1=V3(s*.92,-.55 if s<0 else .15,-3.35); l2=V3(s*1.02,-.75 if s<0 else .55,-3.95); hh=smin(hh,k.path([l0,l1,l2],[.52,.42,.37],.1),.2); hh=smin(hh,k.ell(l2+V3(0,-.20,-.02),(.38,.46,.27)),.14)
hh=smin(hh,k.path([(0,1.0,-2.7),(.35,1.8,-2.75),(.85,2.4,-2.35),(1.1,2.7,-1.85)],[.55,.36,.22,.10],.15),.3)
TM=M('trike','#7436cf',.5,.3,(.7,.35,1),.07,spec=.4); N=TM.node_tree.nodes; K=TM.node_tree.links; vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=8.5; vo.feature='SMOOTH_F1'; tc=N.new('ShaderNodeTexCoord'); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.32; bu.inputs['Distance'].default_value=.05; bu.invert=True; K.new(tc.outputs['Object'],vo.inputs['Vector']); K.new(vo.outputs[0],bu.inputs['Height']); K.new(bu.outputs[0],N['Principled BSDF'].inputs['Normal'])
TB=k.mesh(hh,'trike',TM); smooth(TB,3)
def tcx(v):
    x,y,z=v.T; c=np.tile(RGB('#6a2cc4'),(len(v),1)); r=np.hypot(x,z-.3); a=np.arctan2(z-.3,x)
    def mix(w,h_): nonlocal c; w=np.clip(w,0,1)[:,None]; c=c*(1-w)+RGB(h_)*w
    f=(y>.28+.10*r**2)&(r>1.05)&(z>-.9); mix(f*np.clip((r-1.05)/.7,0,1)*.9,'#3c1292'); mix(f*np.clip((r-1.62)/.12,0,1),'#ff5fa8')
    for i in range(6): t_=math.pi*(.10+.16*i); mix(f*np.clip((.17-np.hypot(x-1.38*math.cos(t_),z-.3-1.38*math.sin(t_)))/.05,0,1),'#ffb347')
    mix(np.clip(1-(((x)/.86)**2+((z+.60)/.52)**2),0,.35)/.35*(y<-.55)*(z<.0),'#c6a0f2'); mix(np.clip(1-((x/.78)**2+((z+2.35)/1.15)**2),0,.3)/.3*(y<.1),'#c6a0f2')
    for s in (-1,1): mix(.55*np.exp(-(((v-[s*.98,-.80,-.30])/[.24,.35,.2])**2).sum(1)),'#ff5fa8')
    return c
paint(TB,tcx); eye(-1); eye(1)
HN=M('horn','#f0e2c6',.35,.3,(1,.8,.5),.05,coat=.3); hg=G((-1.3,-2.1,-.1),(1.3,0,2.2),.016); ho=None
for s in (-1,1):
    q=hg.path([(s*.56,-.52,.72),(s*.66,-.72,1.10),(s*.70,-1.02,1.42),(s*.66,-1.34,1.60)],[.23,.18,.12,.045],.05); ho=q if ho is None else np.minimum(ho,q)
ho=np.minimum(ho,hg.path([(0,-1.42,.02),(0,-1.60,.26),(0,-1.70,.46)],[.17,.12,.045],.04)); ho=ho+.008*np.sin(hg.z*42); smooth(hg.mesh(ho,'horns',HN),2)
mg2=G((-.8,-2.1,-1.6),(.8,-.3,-.3),.014); tq=smin(mg2.ell((0,-1.05,-.82),(.34,.42,.11),-.2),mg2.path([(0,-1.25,-.78),(.06,-1.52,-.84),(.14,-1.66,-1.02)],[.20,.20,.16],.1),.12); tq=smax(tq,-mg2.cap((0,-1.0,-.66),(.1,-1.66,-.80),.02,.02),.08); smooth(mg2.mesh(tq,'tongue',M('ttg','#e8607a',.28,.5,coat=.5)),3)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.62,location=(0,-.62,-.62),segments=40,ring_count=20); o=bpy.context.object; o.scale=(1,.8,.62); o.data.materials.append(bpy.data.materials['throat'])
yf=float(k.front(h0,np.array([0.]),np.array([ZC]),-1.9,0)[0])+.10; tt_=None
for s in (-1,1):
    for xx in (.13,): 
        q=mg2.ell((s*xx,yf,ZC-.06),(.115,.07,.14)); tt_=q if tt_ is None else np.minimum(tt_,q)
mg2.mesh(tt_,'tt',bpy.data.materials['teeth'])
TJ=body_-.055+.012*np.sin(z_*9+x_*4); TJ=smax(TJ,-k.cap((0,-.1,-.4),(0,.0,-1.25),.72,.62),.04)
for s in (-1,1): TJ=smax(TJ,-k.ell((s*1.15,.1,-1.62),(.50,.8,.52)),.04)
TJ=smax(TJ,-(z_+2.72),.04); tj=k.mesh(TJ,'tjersey',M('tjm','#120d17',.6,0,sheen=.35,bump=.45,bs=120,spec=.3)); smooth(tj,2)
def tjc(v):
    x,y,z=v.T; c=np.tile(RGB('#140e1a'),(len(v),1)); c=lay(c,np.abs(z+2.60)-.035,'#c4152f'); c=lay(c,np.sqrt(x**2+(y-.0)**2)-.74+np.maximum(0,-(z+1.45))*3,'#c4152f')
    for s in (-1,1): c=lay(c,(np.sqrt(((x-s*1.15)/.5)**2+((y-.1)/.8)**2+((z+1.62)/.52)**2)-1.12)*.5,'#c4152f')
    return c
paint(tj,tjc)
TRIKE=[o for o in sc.collection.objects if o not in BEFORE]
bpy.context.view_layer.update()
def setT(loc,rz,ry,rx,sc_):
    Mx=T(loc)@Ro(rz,4,'Z')@Ro(ry,4,'Y')@Ro(rx,4,'X')@mathutils.Matrix.Scale(sc_,4)
    for o in TRIKE: o.matrix_world=Mx@o.matrix_world
