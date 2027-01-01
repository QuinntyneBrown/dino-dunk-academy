# Places. WHAT = map | map-tall | locker | plate-side-home | plate-front-home
#   WHAT=map blender -b -P places.py -- map.png 1920 64
exec(open(__file__.replace('places.py','kit.py')).read())
import json
WHAT=os.environ['WHAT']; Ro_=lambda a,ax:Ro(math.radians(a),4,ax)
def emis(name,col,st): m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(col); e.inputs[1].default_value=st; o=N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
_CV=[(a,b,c) for a in(-.5,.5) for b in(-.5,.5) for c in(-.5,.5)]; _CF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; _SPH={}
def box(x,y,z,sx,sy,sz,mat,bev=.06,rz=0):
    me=bpy.data.meshes.new('b'); me.from_pydata([(a*sx,b*sy,c*sz) for a,b,c in _CV],[],_CF); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=(x,y,z+sz/2); o.rotation_euler[2]=rz
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=3; me.polygons.foreach_set('use_smooth',np.ones(6,bool)); m.harden_normals=True
    me.materials.append(mat); return o
def cyl(x,y,z,r,h_,mat,r2=None,seg=48,bev=0):
    bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=h_,location=(x,y,z+h_/2)); o=bpy.context.object; bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else bpy.ops.object.shade_smooth(); o.data.materials.append(mat)
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=3
    return o
def ball_(x,y,z,r,mat,s=(1,1,1)):
    if mat.name not in _SPH: bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=28,ring_count=14); q=bpy.context.object; bpy.ops.object.shade_smooth(); q.data.materials.append(mat); _SPH[mat.name]=q.data; bpy.data.objects.remove(q)
    o=bpy.data.objects.new('s',_SPH[mat.name]); sc.collection.objects.link(o); o.location=(x,y,z); o.scale=(s[0]*r,s[1]*r,s[2]*r); return o
def sp(loc,tgt,pw,col,ang,bl=.6,size=.6):
    l=bpy.data.lights.new('s','SPOT'); l.energy=pw; l.color=lin(col)[:3]; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=size; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()

DAY=os.environ.get('DAY')
def tower_mat(k):
    c,w1,w2=[('#3c2a78','#ffcf7a','#241a50'),('#5a2a6e','#ffe2a8','#331848'),('#28306e','#a9c4ff','#181d48'),('#6a2440','#ffbf70','#40152a')][k%4]; c=(('#a58be0','#e7b9d8','#8fb0ee','#e09098')[k%4] if DAY else c)
    m=M('tw%d'%k,c,.45,0,coat=.2); N=m.node_tree.nodes; K=m.node_tree.links; tc=N.new('ShaderNodeTexCoord'); ge=N.new('ShaderNodeNewGeometry'); sx=N.new('ShaderNodeSeparateXYZ'); K.new(tc.outputs['Object'],sx.inputs[0]); ad=N.new('ShaderNodeMath'); K.new(sx.outputs[0],ad.inputs[0]); K.new(sx.outputs[1],ad.inputs[1]); cb=N.new('ShaderNodeCombineXYZ'); K.new(ad.outputs[0],cb.inputs[0]); K.new(sx.outputs[2],cb.inputs[1]); br=N.new('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.34; br.inputs['Row Height'].default_value=.40; br.inputs['Mortar Size'].default_value=.085; br.inputs['Color1'].default_value=lin(w1); br.inputs['Color2'].default_value=(.01,.008,.03,1); br.inputs['Mortar'].default_value=(0,0,0,1); br.inputs['Bias'].default_value=-.05; K.new(cb.outputs[0],br.inputs[0]); ns=N.new('ShaderNodeSeparateXYZ'); K.new(tc.outputs['Normal'],ns.inputs[0]); ab=N.new('ShaderNodeMath'); ab.operation='LESS_THAN'; ab.inputs[1].default_value=.5; K.new(ns.outputs[2],ab.inputs[0]); b2=N['Principled BSDF']; K.new(br.outputs[0],b2.inputs['Emission Color']); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.25 if DAY else 1.5; K.new(ab.outputs[0],mu.inputs[0]); K.new(mu.outputs[0],b2.inputs['Emission Strength']); return m

if WHAT.startswith('map'):
    TALL=WHAT=='map-tall'
    world('#a9c6ff' if DAY else '#2a1250',.9 if DAY else .55); rng=np.random.default_rng(11)
    # twelve courts on one path that climbs from the lake to the arena
    P=[(-9.6,-4.6),(-4.9,-5.6),(.3,-5.0),(5.4,-5.6),(9.9,-3.4),(6.6,-.4),(1.6,-.2),(-3.4,-.7),(-8.6,.9),(-5.2,4.8),(.6,5.4),(6.6,5.0)] if not TALL else [(-3.0,-11.2),(1.5,-12.0),(3.5,-8.7),(-.6,-7.6),(-3.8,-5.0),(.4,-3.6),(3.8,-1.4),(-.4,.2),(-3.9,2.4),(.5,4.3),(4.0,6.8),(-.9,9.8)]
    P=[V3(x,y,0) for x,y in P]; BIG=1.25
    grass=M('ground','#8fc98a' if DAY else '#2b1a55',.75,0); g0=box(0,10.5 if not TALL else 9,-1.0,90,37 if not TALL else 47,1.0,grass,.2)
    lake=M('lake','#2f7fd0' if DAY else '#16246b',.06,0,coat=1); N=lake.node_tree.nodes; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=4; u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.35; u.inputs['Distance'].default_value=.12; lake.node_tree.links.new(n.outputs[0],u.inputs['Height']); lake.node_tree.links.new(u.outputs[0],N['Principled BSDF'].inputs['Normal']); box(0,-30,-1.4,120,60,1.0,lake,0)
    # the path, lit with small lamps
    C=np.array(P); m_=260; t=np.linspace(0,len(C)-1,m_); i=np.clip(t.astype(int),0,len(C)-2); f=(t-i)[:,None]; q=lambda j:C[np.clip(j,0,len(C)-1)]
    B=.5*((2*q(i))+(-q(i-1)+q(i+1))*f+(2*q(i-1)-5*q(i)+4*q(i+1)-q(i+2))*f**2+(-q(i-1)+3*q(i)-3*q(i+1)+q(i+2))*f**3)
    tg=np.gradient(B,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); sd=np.stack([-tg[:,1],tg[:,0],0*tg[:,0]],1)
    me=bpy.data.meshes.new('path'); V=np.concatenate([B+sd*.34,B-sd*.34]); V[:,2]=.05; me.from_pydata(V.tolist(),[],[(k,k+1,m_+k+1,m_+k) for k in range(m_-1)][::1]); me.materials.append(M('pathm','#e9dcf4',.5,0)); sc.collection.objects.link(bpy.data.objects.new('path',me))
    lamp=emis('lamp','#ffc46a',16)
    for k in range(4,m_,7):
        for s in (-1,1): ball_(*(B[k]+sd[k]*.46*s+V3(0,0,.13)),.065,lamp)
    wood=M('wd','#d08a48',.25,0,coat=.7); red=M('key','#b0142e',.3,0,coat=.6); wh=M('wl','#ffffff',.4); base=M('base','#3a1f7a',.5); hoopR=M('hr','#ff4a24',.3); gls=M('gl2','#e8ecff',.15); dark=M('dk','#1b1026',.5)
    def court(c,k):
        x,y,_=c; s=BIG if k<11 else BIG*1.25
        box(x,y,0,2.5*s,1.85*s,.18,base,.09); box(x,y,.16,2.28*s,1.64*s,.08,wood,.04); box(x+.72*s,y,.235,.74*s,.66*s,.015,red,0)
        for a,b_,w_,h_ in ((0,.79,2.24,.03),(0,-.79,2.24,.03),(-1.11,0,.03,1.6),(1.11,0,.03,1.6),(.35,0,.03,.68),(.72,.33,.76,.03),(.72,-.33,.76,.03)): box(x+a*s,y+b_*s,.24,w_*s,h_*s,.014,wh,0)
        bpy.ops.mesh.primitive_torus_add(major_radius=.30*s,minor_radius=.014*s,location=(x-.42*s,y,.25)); bpy.context.object.data.materials.append(wh)
        cyl(x+1.12*s,y,.2,.05*s,1.15*s,dark); box(x+1.06*s,y,.98*s+.2,.05*s,.72*s,.48*s,gls,.02); bpy.ops.mesh.primitive_torus_add(major_radius=.15*s,minor_radius=.026*s,location=(x+.86*s,y,1.02*s+.2)); bpy.context.object.data.materials.append(hoopR)
        cyl(x+.86*s,y,.76*s+.2,.09*s,.25*s,wh,.145*s,24)
        sp((x-.6,y-2.6,5.6),(x,y,0),900,'#ffe3b8',40)
    for k,c in enumerate(P): court(c,k)
    # towers with lit windows
    TW=[tower_mat(k) for k in range(4)]; roof=M('roof','#1d1236',.6)
    def clear(x,y,r): return min(np.hypot(B[:,0]-x,B[:,1]-y).min()-.9, min(np.hypot((c[0]-x)*.85,c[1]-y) for c in P)-1.75)>r
    yt=8.6 if not TALL else 12.6; n_b=0
    for row in range(5):
        for x in np.arange(-30,30,2.25):
            x_=x+rng.uniform(-.4,.4); y=yt+row*2.3+rng.uniform(-.3,.3); hh=(rng.uniform(1.8,4.2)+row*.75+2.2*math.exp(-((x_+1)/8)**2))*(1 if TALL else .62)
            if not clear(x_,y,.7) or abs(x_+ (7.5 if not TALL else -4.5))<1.9 and row<3: continue
            w_=rng.uniform(1.3,1.9); box(x_,y,0,w_,w_,hh,TW[rng.integers(4)],.07); box(x_,y,hh,w_*.55,w_*.55,.35,roof,.05)
            if rng.random()<.3: cyl(x_,y,hh+.3,.03,1.3,roof); ball_(x_,y,hh+1.65,.07,emis('bc','#ff3048',18))
    # low houses and trees between the courts
    HC=[M('h%d'%k,c,.6,0) for k,c in enumerate(('#c9a2e8','#e8b6a0','#9fb2f0','#d77a92'))]; RF=[M('r%d'%k,c,.6,0) for k,c in enumerate(('#6a1f4a','#4a2490','#8a2338'))]; win=emis('wn','#ffd28a',5); GR=[M('t%d'%k,c,.8,0,sheen=.4) for k,c in enumerate(('#2f8f6a','#3aa57a','#c04a5a','#7a4fd0'))]; tr=M('trunk','#4a2a22',.8)
    X=(-15,15) if not TALL else (-7.5,7.5); Y=(-6.4,8) if not TALL else (-12.8,12)
    used=[]
    for _ in range(1100):
        x,y=rng.uniform(*X),rng.uniform(*Y)
        if not clear(x,y,.15) or any(math.hypot(x-a,y-b_)<1.0 for a,b_ in used): continue
        used.append((x,y))
        if rng.random()<.40 and clear(x,y,.55):
            s=rng.uniform(.75,1.0); hm=HC[rng.integers(4)]; box(x,y,0,s,s*.9,.75,hm,.05); bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=s*.86,radius2=.02,depth=.55,location=(x,y,1.0),rotation=(0,0,math.pi/4)); bpy.context.object.data.materials.append(RF[rng.integers(3)])
            for a in (-.22,.22): box(x+a*s,y-s*.455,.3,.17,.02,.24,win,0)
        else:
            s=rng.uniform(.28,.46); box(x,y,0,.11,.11,.5,tr,0); g_=GR[rng.choice([0,1,1,0,2,3])]
            for a,b_,c_,r_ in ((0,0,.75,1),(.24,.08,.62,.72),(-.22,-.08,.66,.75),(.02,.05,1.05,.66)): ball_(x+a,y+b_,c_,s*r_,g_)
    # a slim observation tower and a domed arena
    tx,ty=(-7.5,11.5) if not TALL else (4.5,13.5); con=M('con','#d9d2ec',.5,0); cyl(tx,ty,0,.62,9.5,con,.22); cyl(tx,ty,8.9,.45,.45,con,1.15); cyl(tx,ty,9.35,1.15,.55,emis('pod','#ff4060',2.6)); cyl(tx,ty,9.9,1.12,.4,con,.35); cyl(tx,ty,10.3,.20,1.6,con,.12); cyl(tx,ty,11.9,.06,2.4,con,.01); ball_(tx,ty,14.3,.12,emis('tip','#ff2040',30))
    if not TALL:
        bpy.context.view_layer.update()
        for o in sc.collection.objects:
            if o.type=='MESH' and abs(o.location.x-tx)<.01 and abs(o.location.y-ty)<.01: o.location.z*=.62; o.scale=(o.scale[0]*.8,o.scale[1]*.8,o.scale[2]*.62)
    sp((tx-3,ty-6,1),(tx,ty,8),2600,'#c48cff',40)
    # a red streetcar on its way
    k=int(m_*.30);
    world_l=[((-18,-16,20),(0,0,0),12,9000,'#b9a0ff'),((16,-12,12),(2,0,0),8,4200,'#ff7a90'),((0,14,24),(0,2,0),14,5000,'#8a6cff')]
    if DAY:
        l=bpy.data.lights.new('sun','SUN'); l.energy=4.2; l.angle=.06; l.color=lin('#fff0d8')[:3]; o=bpy.data.objects.new('sun',l); sc.collection.objects.link(o); o.rotation_euler=(math.radians(48),math.radians(-28),0)
        for o in sc.collection.objects:
            if o.type=='LIGHT' and o.data.type=='SPOT': o.data.energy*=.15
    else:
        for a in world_l: area(*a)
    for o in sc.collection.objects:
        if o.type=='LIGHT': o.visible_glossy=False
    if TALL: aim((0,-31,20.5),(0,.9,.8),46); rx,ry=int(RES*.5),RES
    else: aim((0,-26,13.5),(0,2.9,1.55),36); rx,ry=RES,int(RES*.625)
    cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((0,0,0))-co.location).length; cam.dof.aperture_fstop=.35
    sc.view_settings.exposure=-.1 if DAY else .35; sc.render.resolution_x=rx; sc.render.resolution_y=ry
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update(); json.dump([[round(100*wc(sc,co,Vector((c[0],c[1],.3)))[0],2),round(100-100*wc(sc,co,Vector((c[0],c[1],.3)))[1],2)] for c in P],open(OUT.replace('.png','.json'),'w')); shoot(OUT,rx,ry,SPP)
elif WHAT=='locker':
    world('#3a1d55',.5); pan=M('pan','#5a25b8',.35,0,coat=.5); pan2=M('pan2','#a8152f',.35,0,coat=.5); wood=M('w','#c98548',.3,0,coat=.6,bump=.1,bs=14); dk=M('dk','#24122f',.6); fl=M('fl','#3a1a4e',.18,0,coat=.9); wht=M('wht','#efeaf6',.5)
    box(0,0,-.3,40,24,.3,fl,0); box(0,6.3,0,40,.5,12,M('wall','#4a2470',.7),0)
    for k in range(-7,8):
        x=k*2.05; m=pan2 if k%4==0 else pan
        for z,h_ in ((.5,4.5),(5.15,1.5)): box(x,5.2,z,1.92,1.5,h_,m,.10);
        for j in range(4): box(x,4.44,4.0+j*.17,1.0,.05,.07,dk,.02)
        box(x+.62,4.42,2.7,.13,.12,.55,M('hd','#dfe2ee',.25,0,coat=.8),.05)
        cyl(x,4.44,5.9,.22,.06,wht).rotation_euler=(math.pi/2,0,0)
    strip=emis('st','#ffe0b0',7); box(0,4.5,6.9,40,.18,.12,strip,.03); box(0,4.5,.28,40,.12,.08,emis('st2','#b06cff',5),.02)
    for x in (-9.0,9.0):
        box(x,2.2,1.05,7.2,1.25,.28,wood,.10)
        for a in (-2.9,2.9): box(x+a,2.2,0,.35,1.0,1.1,dk,.08)
    BR=.66; exec(cut(_b,'# ---------- ball','ball.location=BC'))
    for x,y,z,s in ((7.4,2.1,1.33,1.0),(-10.8,1.9,1.33,1.0),(10.6,.2,0,1.15)): o=ball.copy(); sc.collection.objects.link(o); o.scale=(s,)*3; o.location=(x,y,z+.66*s); o.rotation_euler=(x,y,.4)
    ball.hide_render=True
    seg=cut(_b,'# ---------- shoes','from mathutils import Matrix'); exec(seg)
    for dx,dy,r in ((8.9,2.0,-20),(9.9,2.1,8)):
        for o in parts: q=o.copy(); sc.collection.objects.link(q); q.matrix_world=T((dx,dy,1.34))@Ro_(r,'Z')
    for o in parts: o.hide_render=True
    tw=M('tow','#f2eef8',.95,0,sheen=.8,bump=.6,bs=60); box(-7.6,2.1,1.33,1.5,.95,.28,tw,.12); box(-7.6,2.1,1.60,1.45,.9,.26,M('tow2','#b3122b',.95,0,sheen=.8,bump=.6,bs=60),.12)
    sp((0,-5,13),(0,1,0),5200,'#ffe6c4',46,.8,1.2); area((0,-3,11),(0,4,2),9,1500,'#ffdcb8'); area((-12,-4,7),(-4,4,2),5,900,'#a06cff'); area((12,-4,7),(4,4,2),5,900,'#ff6a80')
    aim((0,-13.5,4.1),(0,3,3.0),33); cam.dof.use_dof=True; cam.dof.focus_distance=13.5; cam.dof.aperture_fstop=.35; sc.view_settings.exposure=.35; shoot(OUT,RES,int(RES*.625),SPP)
else:
    # Home Court: a sunny neighbourhood court with the same hoop, seen from the same place as the arena
    DAY='1'; W_=w; MODE='title' if 'front' in WHAT else 'play'; HEADOBJ=[]; a=open('arena.py').read(); a=a[:a.index('# crowd')]+a[a.index('# far basket'):a.index('# lamps with')]; exec(a); w=W_
    R2=os.environ.get('R2'); world('#86b4ff' if R2 else '#a8d4ff',.85 if R2 else 1.25); sc.view_settings.exposure=-.12 if R2 else .12
    for o in [o for o in sc.collection.objects if o.name.startswith('floor')]: bpy.data.objects.remove(o)
    R=30.; edge=49.
    quad('court',[(-R,-40,FZ),(R,-40,FZ),(R,edge,FZ),(-R,edge,FZ)],M('court','#6a2fc0' if R2 else '#8a55cc',.35 if R2 else .6,0,coat=.5 if R2 else .15,bump=.04,bs=6)); quad('grass',[(-900,-300,FZ-.25),(900,-300,FZ-.25),(900,1200,FZ-.25),(-900,1200,FZ-.25)],M('grass','#7fc47c',.9,0))
    bpy.data.materials['paint'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#b8142e' if R2 else '#d5304a'); bpy.data.materials['post'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#3b2a78')
    bpy.data.materials['paint'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6; bpy.data.materials['paint'].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.1
    strip([(-R+.6,-40),(-R+.6,edge-.6),(R-.6,edge-.6),(R-.6,-40)],.4)
    GR=[M('t%d'%k,c,.85,0,sheen=.4) for k,c in enumerate(('#3f9d68','#57b374','#8dc35a','#e2767e','#a884e0'))]; tr=M('trunk','#7a4f3a',.8); TW=[tower_mat(k) for k in range(4)]; roof=M('roof','#6a5a9c',.6); HC=[M('h%d'%k,c,.7,0) for k,c in enumerate(('#f0d3c0','#e7c3e0','#c7d6f5','#f3b9a8'))]; RF=[M('r%d'%k,c,.7,0) for k,c in enumerate(('#a2405c','#6b4bb0','#c4584e'))]; win=M('wn','#5f79b8',.2,0); dr=M('door','#8a3350',.6); rng=np.random.default_rng(5)
    def tree(x,y,s):
        box(x,y,FZ-.3,1.1*s,1.1*s,5*s,tr,0); g=GR[rng.choice([0,0,1,1,2,3,4])]
        for a,b_,c_,r_ in ((0,0,8,4.2),(2.4,.8,6.6,3),(-2.2,-.8,7,3.1),(.2,.5,11,2.8)): ball_(x+a*s,y+b_*s,FZ+c_*s,s*r_,g)
    def house(x,y,ang,s):
        e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); L=[]; n0=set(sc.collection.objects)
        h=HC[rng.integers(4)]; box(0,0,0,13,11,11,h,.3)
        bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=11,radius2=.2,depth=7,location=(0,0,14.3),rotation=(0,0,math.pi/4)); bpy.context.object.data.materials.append(RF[rng.integers(3)])
        for a_ in (-3.6,3.6): box(a_,-5.5,6.4,2.6,.3,3,win,.1)
        box(3.6,-5.5,1.6,3,.3,3,win,.1); box(-3.4,-5.5,0,2.6,.35,5,dr,.1)
        for o in set(sc.collection.objects)-n0: o.parent=e
        e.location=(x,y,FZ-.3); e.rotation_euler[2]=ang; e.scale=(s,)*3
    def far(x,y,s):
        h=rng.uniform(3.5,8); ww=rng.uniform(1.5,2.1); o=box(0,0,0,ww,ww,h,TW[rng.integers(4)],.05); o.scale=(s,)*3; o.location=(x,y,FZ+h*s/2); r=box(0,0,0,ww*.6,ww*.6,.5,roof,.03); r.scale=(s,)*3; r.location=(x,y,FZ+h*s+.2*s)
    if 'front' in WHAT:
        for x in np.arange(-66,70,10.5): tree(x+rng.uniform(-2,2),66+rng.uniform(-4,8),rng.uniform(.8,1.25))
        for x in np.arange(-80,90,19): house(x,92+rng.uniform(-3,3),rng.uniform(-.1,.1),1.1)
        for row in range(3):
            for x in np.arange(-230,240,27): far(x+rng.uniform(-5,5),215+row*50,13)
    elif R2:
        # round 2: a game in the neighbourhood. Two rows of friends at the boards, then trees, houses and the skyline in late sun
        rng=np.random.default_rng(7); A_=open('arena.py').read(); A_=A_[A_.index('# crowd'):]; exec(A_[:A_.index('stepm=M(')],globals())
        kits[:]=[RGB(h) for h in ('#c4122e','#c4122e','#e8e4ee','#5a22b8','#1c1626','#f2b23a','#8b4cf0')]
        wood=M('bench','#e9dff2',.6,0); leg=M('leg','#4a2490',.6)
        for row in range(2):
            x_=-35-row*2.9; z=FZ+1.2+row*1.75; box(x_-.9,33,z-1.5,2.0,190,.35,wood,.05); box(x_-1.7,33,z-3.2,.3,190,1.8,leg,0)
            for y in np.arange(-55,126,2.5):
                if rng.random()<.72: person(x_+rng.normal()*.2,y+rng.normal()*.3,z+.3+rng.normal()*.12,1.18)
            y_=72+row*2.9; box(0,y_+.9,z-1.5,150,2.0,.35,wood,.05); box(0,y_+1.7,z-3.2,150,.3,1.8,leg,0)
            for x in np.arange(-32,70,2.5):
                if rng.random()<.72: person(x+rng.normal()*.3,y_+rng.normal()*.2,z+.3+rng.normal()*.12,1.18)
        cm=bpy.data.meshes.new('crowd'); cm.from_pydata(np.concatenate(VV),[],np.concatenate(FF).tolist()); cm.polygons.foreach_set('use_smooth',np.ones(len(cm.polygons),bool)); a_=cm.color_attributes.new('c','FLOAT_COLOR','POINT'); cc=np.concatenate(CC); a_.data.foreach_set('color',np.concatenate([cc,np.ones((len(cc),1))],1).astype(np.float32).ravel())
        cmt=M('crowdm','#ffffff',.75,sheen=.2); N=cmt.node_tree.nodes; q=N.new('ShaderNodeAttribute'); q.attribute_name='c'; cmt.node_tree.links.new(q.outputs[0],N['Principled BSDF'].inputs['Base Color']); cm.materials.append(cmt); sc.collection.objects.link(bpy.data.objects.new('crowd',cm))
        box(-33,33,FZ,.5,190,2.0,M('board','#8f1026',.4,0,coat=.4),.05); box(0,70.5,FZ,150,.5,2.0,bpy.data.materials['board'],.05)
        # nothing stands where her head goes, and the skyline is low behind the question
        for k_,t in enumerate(np.linspace(0,1,17)):
            a_,b_=rng.uniform(-3,3),rng.uniform(.85,1.2)
            if k_!=7: tree(-50+a_,-50+t*150,b_)
        for x in np.arange(-40,60,10): tree(x,88+rng.uniform(-3,4),rng.uniform(.85,1.15))
        for y in np.arange(-40,130,19):
            if y!=17: house(-76,y,math.pi/2,1.2)
        for x in np.arange(-60,70,19): house(x,112,0,1.2)
        for row in range(3):
            for y in np.arange(-190,330,25): far(-215-row*50,y+rng.uniform(-5,5),7 if 30-row*3<y<112+row*10 else 10.5)
        con=M('con','#efe6f4',.5,0); tx,ty=-190,12; cyl(tx,ty,FZ,6,84,con,1.9); cyl(tx,ty,FZ+62,3,6,con,9); cyl(tx,ty,FZ+68,9.5,5,M('pod','#d42a44',.4)); cyl(tx,ty,FZ+73,9,4,con,3); cyl(tx,ty,FZ+82,1.2,26,con,.2)
    else:
        for t in np.linspace(0,1,15): tree(-46+rng.uniform(-5,4),-45+t*125,rng.uniform(.75,1.15))
        for x in np.arange(-34,40,11): tree(x,70+rng.uniform(-4,5),rng.uniform(.8,1.1))
        for y in np.arange(-30,110,20): house(-76,y,math.pi/2,1.1)
        for row in range(3):
            for y in np.arange(-190,330,27): far(-215-row*50,y+rng.uniform(-5,5),12)
    l=bpy.data.lights.new('sun','SUN'); l.energy=5.6 if R2 else 4.4; l.angle=.03; l.color=lin('#ffd9a0' if R2 else '#fff0d4')[:3]; o=bpy.data.objects.new('sun',l); sc.collection.objects.link(o); o.rotation_euler=Vector((-.45,.5,-.75) if 'front' in WHAT else (-.80,.42,-.42) if R2 else (-.75,.35,-.7)).to_track_quat('-Z','Y').to_euler()
    if 'front' in WHAT: aim((2.0,-16.4,-5.2),(1.25,0,-3.0),42); cam.dof.focus_distance=55; f_=.25
    else: aim((23.5,27.0,-.6),(0,32.6,.35),34); cam.dof.focus_distance=20; f_=.13 if R2 else .2
    cam.dof.use_dof=True; cam.dof.aperture_fstop=f_
    PART=os.environ.get('PART')
    if PART: exec(open('hoop_parts.py').read())
    if os.environ.get('CROP'): r=sc.render; r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,os.environ['CROP'].split(','))
    shoot(OUT,RES,int(RES*.625),SPP)
