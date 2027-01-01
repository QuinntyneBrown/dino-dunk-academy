FZ=-9.6 if MODE=='title' else -5.57
RIM=17 if MODE=='title' else 12.2
def emis(name,col,st):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(col); e.inputs[1].default_value=st; o=N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
def quad(name,P,mat): m=bpy.data.meshes.new(name); m.from_pydata([tuple(p) for p in P],[],[(0,1,2,3)]); m.materials.append(mat); o=bpy.data.objects.new(name,m); sc.collection.objects.link(o); return o
# hardwood
fl=quad('floor',[(-60,-30,FZ),(60,-30,FZ),(60,75,FZ),(-60,75,FZ)],M('wood','#b06a34',.16,0,coat=.8)); m=fl.data.materials[0]; N=m.node_tree.nodes; K=m.node_tree.links; B_=N['Principled BSDF']
tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.pi/2); K.new(tc.outputs['Object'],mp.inputs[0]); br=N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=7; br.inputs['Row Height'].default_value=.62; br.inputs['Mortar Size'].default_value=.012; br.inputs['Color1'].default_value=lin('#c07a3e'); br.inputs['Color2'].default_value=lin('#9a5a2a'); br.inputs['Mortar'].default_value=lin('#3a1c0c'); K.new(mp.outputs[0],br.inputs[0])
nz=N.new('ShaderNodeTexNoise'); mp2=N.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(9,.5,1); K.new(tc.outputs['Object'],mp2.inputs[0]); K.new(mp2.outputs[0],nz.inputs[0]); nz.inputs['Detail'].default_value=8; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='OVERLAY'; mx.inputs[0].default_value=.5; K.new(br.outputs[0],mx.inputs[6]); K.new(nz.outputs[0],mx.inputs[7]); K.new(mx.outputs[2],B_.inputs['Base Color'])
pt=M('paint','#8f1026',.2,0,coat=.8); ln=M('line','#f4f0f2',.25,0,coat=.6)
quad('key',[(-8,24,FZ+.02),(8,24,FZ+.02),(8,46,FZ+.02),(-8,46,FZ+.02)],pt)
def strip(pts,w):
    for a,b2 in zip(pts,pts[1:]):
        a=np.array(a,float);b2=np.array(b2,float); d=b2-a; n=np.array([-d[1],d[0]])/np.linalg.norm(d)*w/2; quad('l',[(*(a-n),FZ+.03),(*(b2-n),FZ+.03),(*(b2+n),FZ+.03),(*(a+n),FZ+.03)],ln)
strip([(-8,46),(-8,24),(8,24),(8,46)],.35); strip([(-40,46),(40,46)],.4); strip([(-40,3),(40,3)],.35)
strip([(9*math.cos(t),3+9*math.sin(t)) for t in np.linspace(0,2*math.pi,72)],.35); strip([(23*math.cos(t),44-25*math.sin(t)) for t in np.linspace(0,math.pi,60)],.35)
# crowd: thousands of small people on raked stands
ph=(1+5**.5)/2; iv=np.array([(-1,ph,0),(1,ph,0),(-1,-ph,0),(1,-ph,0),(0,-1,ph),(0,1,ph),(0,-1,-ph),(0,1,-ph),(ph,0,-1),(ph,0,1),(-ph,0,-1),(-ph,0,1)])/math.sqrt(1+ph*ph); ifc=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
_e={};_v=[tuple(p) for p in iv];_f=[]
def _mid(a,b):
    k_=(min(a,b),max(a,b))
    if k_ not in _e: q=(np.array(_v[a])+np.array(_v[b])); _e[k_]=len(_v); _v.append(tuple(q/np.linalg.norm(q)))
    return _e[k_]
for a,b,c in ifc: ab,bc_,ca=_mid(a,b),_mid(b,c),_mid(c,a); _f+=[(a,ab,ca),(b,bc_,ab),(c,ca,bc_),(ab,bc_,ca)]
iv0,ifc0=iv,ifc; iv=np.array(_v); ifc=np.array(_f); NV=len(iv)
VV=[];FF=[];CC=[];nb=0; kits=[RGB(h) for h in ('#a8102a','#a8102a','#1a1420','#6a2fc8','#9a8fa6','#c9203a','#40206e')]; sk=[RGB(h) for h in ('#70422d','#c98f6b','#e0b090','#4a2a1c','#a87050')]; hr=[RGB(h) for h in ('#120a08','#3a2014','#8a5a30','#1a1010')]
LP=[]
def person(x,y,z,s):
    global nb
    up_=rng.random()<.35; kt=kits[rng.integers(len(kits))]
    for c,rr,co_ in [((0,0,-.1),(.56,.42,.85),kt),((0,0,.55),(.72,.38,.38),kt),((0,-.05,1.35),(.38,.40,.45),sk[rng.integers(5)]),((0,.05,1.5),(.42,.42,.40),hr[rng.integers(4)])]+([((.7,-.1,1.3),(.14,.14,.75),sk[rng.integers(5)]),((-.7,-.1,1.3),(.14,.14,.75),sk[rng.integers(5)])] if up_ else []):
        VV.append((iv*rr+c)*s+np.array([x,y,z])); FF.append(ifc+nb); CC.append(np.tile(co_,(NV,1))); nb+=NV
    if rng.random()<(.022 if os.environ.get('R2') else .10): LP.append((x+.5*s,y-.6*s,z+1.5*s))
stepm=M('step','#1a1022',.7)
for row in range(34):
    y=54+row*2.3; z=FZ+2.0+row*1.45; w=45+row*2.3
    for x in np.arange(-w,w,1.75): person(x+rng.normal()*.25,y+rng.normal()*.2,z+rng.normal()*.15,1.)
    quad('st',[(-95,y-1,z-1.2),(95,y-1,z-1.2),(95,y+1.3,z-1.2),(-95,y+1.3,z-1.2)],stepm); quad('st',[(-95,y-1,z-2.7),(95,y-1,z-2.7),(95,y-1,z-1.2),(-95,y-1,z-1.2)],stepm)
    for sd in (-1,1):
        for yy in np.arange(-20,54+row*2.3,2.1): person(sd*(46+row*2.3),yy,FZ+2+row*1.45,1.)
cm=bpy.data.meshes.new('crowd'); cm.from_pydata(np.concatenate(VV),[],np.concatenate(FF).tolist()); cm.polygons.foreach_set('use_smooth',np.ones(len(cm.polygons),bool)); a=cm.color_attributes.new('c','FLOAT_COLOR','POINT'); cc=np.concatenate(CC); a.data.foreach_set('color',np.concatenate([cc,np.ones((len(cc),1))],1).astype(np.float32).ravel())
cmt=M('crowdm','#ffffff',.8); N=cmt.node_tree.nodes; q=N.new('ShaderNodeAttribute'); q.attribute_name='c'; cmt.node_tree.links.new(q.outputs[0],N['Principled BSDF'].inputs['Base Color']); cm.materials.append(cmt); sc.collection.objects.link(bpy.data.objects.new('crowd',cm))
P=np.array(LP); pv=(iv0[None]*.16+P[:,None]).reshape(-1,3); pf=(ifc0[None]+np.arange(len(P))[:,None,None]*12).reshape(-1,3); pm=bpy.data.meshes.new('phones'); pm.from_pydata(pv,[],pf.tolist()); pm.materials.append(emis('ph','#fff0dc',26)); sc.collection.objects.link(bpy.data.objects.new('phones',pm))
# glowing ribbon boards, dimmer in round 2 so that the question leads
DIM=.45 if os.environ.get('R2') else 1
for z,c,st in ((FZ+.9,'#a80d24',1.6),(FZ+20,'#6a22e0',2.6),(FZ+36,'#c00e28',2.6),(FZ+51,'#6a22e0',2.6)):
    y=51.5 if z<FZ+2 else 54+(z-FZ-2)/1.45*2.3-1.6; X=y-8; quad('rb',[(-X,y,z-.7),(X,y,z-.7),(X,y,z+.7),(-X,y,z+.7)],emis('rb',c,st*DIM))
    for sd in (-1,1): x=sd*X; quad('rb',[(x,-20,z-.7),(x,y,z-.7),(x,y,z+.7),(x,-20,z+.7)],emis('rb',c,st*DIM))
# far basket
gl=M('glass','#cfd6ff',.05); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.25; Yb=43; Zr=FZ+RIM
quad('board',[(-4.6,Yb,Zr-.8),(4.6,Yb,Zr-.8),(4.6,Yb,Zr+5.0),(-4.6,Yb,Zr+5.0)],gl); wht=M('wh','#ffffff',.4); red=M('rim','#e0301a',.3)
for a1,b1 in (((-4.6,-.8),(4.6,-.8)),((4.6,-.8),(4.6,5)),((4.6,5),(-4.6,5)),((-4.6,5),(-4.6,-.8)),((-1.5,.4),(1.5,.4)),((1.5,.4),(1.5,2.8)),((1.5,2.8),(-1.5,2.8)),((-1.5,2.8),(-1.5,.4))):
    c=bpy.data.curves.new('e','CURVE'); c.dimensions='3D'; sp=c.splines.new('POLY'); sp.points.add(1); sp.points[0].co=(a1[0],Yb-.05,Zr+a1[1],1); sp.points[1].co=(b1[0],Yb-.05,Zr+b1[1],1); c.bevel_depth=.13; c.materials.append(wht); sc.collection.objects.link(bpy.data.objects.new('e',c))
bpy.ops.mesh.primitive_torus_add(major_radius=1.5,minor_radius=.12,location=(0,Yb-2,Zr)); bpy.context.object.data.materials.append(red)
for sg in (1,-1):
    for i in range(12):
        c=bpy.data.curves.new('n','CURVE'); c.dimensions='3D'; sp=c.splines.new('POLY'); sp.points.add(8)
        for k in range(9): t=k/8; aa=2*math.pi*(i/12+sg*t*.17); rr=1.5*(1-.42*t**.7); sp.points[k].co=(rr*math.cos(aa),Yb-2+rr*math.sin(aa),Zr-2.6*t,1)
        c.bevel_depth=.045; c.materials.append(wht); sc.collection.objects.link(bpy.data.objects.new('n',c))
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,Yb+4.5,FZ+8)); o=bpy.context.object; o.scale=(1.2,1.2,17); o.data.materials.append(M('post','#15101c',.4)); bpy.ops.mesh.primitive_cube_add(size=1,location=(0,Yb+2.2,Zr+1.6)); o=bpy.context.object; o.scale=(.9,5,.9); o.data.materials.append(bpy.data.materials['post'])
# lamps with visible beams
def beam(p,t,r,col,st):
    p=Vector(p);t=Vector(t); d=t-p; me=bpy.data.meshes.new('bm'); n=40; vs=[];fs=[]
    for k in range(13):
        f=k/12
        for i in range(n): an=2*math.pi*i/n; vs.append((math.cos(an)*(.35+r*f),math.sin(an)*(.35+r*f),d.length*f))
    for k in range(12):
        for i in range(n): fs.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',np.ones(len(fs),bool)); m=bpy.data.materials.new('bm'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(col); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); o=N.new('ShaderNodeOutputMaterial'); g_=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); K.new(g_.outputs['Object'],sp.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[2].default_value=d.length; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; K.new(sp.outputs[2],mr.inputs[0]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv_=N.new('ShaderNodeMath'); iv_.operation='SUBTRACT'; iv_.inputs[0].default_value=1; K.new(lw.outputs['Facing'],iv_.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; K.new(iv_.outputs[0],pw.inputs[0]); p2=N.new('ShaderNodeMath'); p2.operation='POWER'; p2.inputs[1].default_value=1.6; K.new(mr.outputs[0],p2.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; K.new(pw.outputs[0],mu.inputs[0]); K.new(p2.outputs[0],mu.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=st; K.new(mu.outputs[0],m2.inputs[0]); K.new(m2.outputs[0],e.inputs[1]); K.new(e.outputs[0],ad.inputs[0]); K.new(tr.outputs[0],ad.inputs[1]); K.new(ad.outputs[0],o.inputs[0]); me.materials.append(m)
    ob=bpy.data.objects.new('bm',me); sc.collection.objects.link(ob); ob.location=p; ob.rotation_euler=d.to_track_quat('Z','Y').to_euler(); ob.visible_shadow=False; ob.visible_diffuse=False
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.45,location=p); bpy.context.object.data.materials.append(emis('lp',col,45))
for x,tx,c in ((-34,-6,'#ff2a4a'),(-22,8,'#9a4cff'),(-10,-16,'#ffd9a0'),(10,16,'#ffd9a0'),(22,-8,'#9a4cff'),(34,6,'#ff2a4a')): beam((x,40,34),(tx,22,FZ),8,c,.33)
def spot(loc,tgt,pw,col,ang=40,bl=.5,size=1.):
    l=bpy.data.lights.new('s','SPOT'); l.energy=pw; l.color=lin(col)[:3]; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=size; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
for x,tx,c in ((-34,-30,'#ff3a55'),(34,30,'#ff3a55'),(-14,0,'#9a5cff'),(14,0,'#9a5cff')): spot((x,10,38),(tx,66,6),85000,c,75,1.,3)
spot((0,30,40),(0,30,FZ),120000,'#ffe6c8',80,1,2)
# confetti
cf=[] if MODE=='play' else [('#e01838',1),('#7a2cf0',1),('#ffb92e',1),('#f6f0ff',1)]
for ci,(c,_) in enumerate(cf):
    n=170; p=np.stack([rng.uniform(-17,17,n),rng.uniform(-9,26,n),rng.uniform(-9,11,n)],1); p=p[(np.hypot(p[:,0],p[:,2]+2)>4.6)|(p[:,1]>4)]; n=len(p); t=rng.normal(size=(n,2,3)); t/=np.linalg.norm(t,axis=2,keepdims=True); w_=t[:,0]*.13;h_=np.cross(t[:,0],t[:,1]); h_/=np.linalg.norm(h_,axis=1,keepdims=True); n3=np.cross(t[:,0],h_); h_=h_*.22; vs=[];fs=[]
    for k,(u,bn) in enumerate(((-1,0),(0,.07),(1,0))): vs.append(np.stack([p-w_+h_*u+n3*bn,p+w_+h_*u+n3*bn],1))
    vs=np.stack(vs,1).reshape(-1,3); fs=[tuple(i*6+np.array(f)) for i in range(n) for f in ((0,1,3,2),(2,3,5,4))]; m=bpy.data.meshes.new('cf'); m.from_pydata(vs,[],[tuple(int(a) for a in f) for f in fs]); mt=M('cf',c,.35,0,coat=.4); mt.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=lin(c); mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25; m.materials.append(mt); sc.collection.objects.link(bpy.data.objects.new('cf',m))
