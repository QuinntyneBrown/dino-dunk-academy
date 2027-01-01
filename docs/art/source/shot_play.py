exec(open('trike.py').read()); setT((6.0,36.4,-1.05),math.radians(66),math.radians(-6),math.radians(4),.98)
exec(open('arena.py').read())
W0=sc.world.node_tree.nodes['Background'].inputs; W0[0].default_value=lin('#1a0c2a'); W0[1].default_value=.45
cam.lens=34; co.location=(23.5,27.0,-.6); co.rotation_euler=(Vector((0,32.6,.35))-co.location).to_track_quat('-Z','Y').to_euler(); cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((8.5,29.0,-.5))-co.location).length; cam.dof.aperture_fstop=.2
sc.render.resolution_y=int(RES*.75)
area((18,20,5),(7.9,27.1,-.6),3.4,2900,'#fff0e0'); area((17,34,3),(7.9,27.1,-.6),3.,1100,'#ffe6d8'); area((-4,20,6),(8.6,27.4,-1),2.6,2600,'#ff4a64'); area((-5,33,7),(4,30,-1),3,3200,'#9a5cff'); area((14,38,9),(3,38,0),3,2200,'#fff0e0'); area((3,33,18),(3,33,0),5,2600,'#ffe0b0')
sc.view_settings.exposure=.1; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6

# ---------- the question, and three balls to choose from, placed in the camera's view
bpy.context.view_layer.update(); CM=co.matrix_world.copy(); FNT=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf')
def txt(s,size,ext,bev):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=FNT; c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=4; c.align_x='CENTER'; c.align_y='CENTER'; c.resolution_u=12; o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); return o
NUM=M('num','#fff6ea',.25,.1,(1,.9,.7),.03,coat=.8); nb_=NUM.node_tree.nodes['Principled BSDF']; nb_.inputs['Emission Color'].default_value=lin('#fff0d8'); nb_.inputs['Emission Strength'].default_value=.55
def at(x,y,d,sx=1.): return CM@T((x*d,y*d,-d))
q=txt('7 + 5',2.9,.22,.07); q.data.materials.append(NUM); q.matrix_world=at(.020,.225,15.5)@Ro(math.radians(6),4,'Y')@Ro(math.radians(-5),4,'X')
def nball(label,x,y,d,tilt):
    b_=ball.copy(); b_.data=ball.data; sc.collection.objects.link(b_); Mx=at(x,y,d)@Ro(math.radians(tilt),4,'Z'); S=1.08; b_.matrix_world=Mx@mathutils.Matrix.Scale(S,4)@Ro(.5,4,'X')@Ro(.6,4,'Y')
    t=txt(label,.89,.0,.0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(t.evaluated_get(dg)); bpy.data.objects.remove(t); o=bpy.data.objects.new('n',me); sc.collection.objects.link(o)
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces)
    for _ in range(4): bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.09],cuts=1); bmesh.ops.triangulate(bm,faces=bm.faces)
    R=BR*S+.02
    for v in bm.verts: v.co.z=math.sqrt(max(R*R-v.co.x**2-v.co.y**2,.01))
    bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(NUM); o.matrix_world=Mx; m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.05; m.offset=1
for l_,x,y,tl in (('11',-.115,-.0,8),('12',.035,.045,-4),('13',.02,-.175,6)): pass
for l_,x,y,tl in (('11',-.070,.004,8),('12',.020,.040,-4),('13',.110,.004,-10)): nball(l_,x,y,14.0,tl)
