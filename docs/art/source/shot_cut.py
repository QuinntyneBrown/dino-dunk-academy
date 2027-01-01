# transparent cutouts and empty arena plates; WHAT = juno-dunk | juno-dribble | trike | plate-front | plate-side
WHAT=os.environ['WHAT']
if WHAT=='ball':
    for o in HEADOBJ+BODY:
        o.hide_render=o is not ball
    ball.matrix_world=Ro(.35,4,'X')@Ro(.5,4,'Z')
if WHAT.startswith('plate') or WHAT=='trike':
    for o in HEADOBJ+BODY: o.hide_render=True
exec(open('trike.py').read())
if WHAT!='trike':
    for o in TRIKE: o.hide_render=True
W0=sc.world.node_tree.nodes['Background'].inputs; W0[0].default_value=lin('#1a0c2a'); W0[1].default_value=.45
sc.view_settings.exposure=.1; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6
def aim(loc,tgt,lens): cam.lens=lens; co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
if WHAT=='plate-front':
    exec(open('arena.py').read()); aim((2.0,-16.4,-5.2),(1.25,0,-3.0),42); cam.dof.use_dof=True; cam.dof.focus_distance=17; cam.dof.aperture_fstop=.28; sc.render.resolution_y=int(RES*.625)
elif WHAT=='plate-side':
    _a=open('arena.py').read(); exec(_a if os.environ.get('PART','clear')=='clear' else _a[:_a.index('# crowd')]+_a[_a.index('# far basket'):]); aim((23.5,27.0,-.6),(0,32.6,.35),34); cam.dof.use_dof=True; cam.dof.focus_distance=16; cam.dof.aperture_fstop=.2; sc.render.resolution_y=int(RES*.625)
    area((14,38,9),(3,38,0),3,2200,'#fff0e0'); area((3,33,18),(3,33,0),5,2600,'#ffe0b0')
    PART=os.environ.get('PART')
    if PART: exec(open('hoop_parts.py').read())
else:
    sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; sc.render.resolution_y=int(RES*1.25)
    area((-5,-11,3.5),(.5,0,-1.2),3.0,2700,'#fff0e0'); area((8,7,4),(1.5,0,-1.5),2.6,2400,'#ff4a64'); area((-7,7,3),(0,0,-1.5),2.6,2400,'#9a5cff'); area((1,5,9),(1,0,-1),2.5,900,'#ffe0b0'); area((6,-9,-6),(1.5,0,-2),5,420,'#e6d8ff')
    aim((1.2,-16.4,-3.6),(0,0,-2.0) if WHAT!='trike' else (0,0,-1.1),52 if WHAT!='trike' else 62)
    if WHAT=='ball': aim((0,-16.4,0),(0,0,0),300); sc.render.resolution_y=RES
    if WHAT=='juno-dribble':
        R_=T((0,0,0))@Ro(math.radians(-128+8),4,'Z')@T((-7.9,-27.1,0))
        bpy.context.view_layer.update()
        for o in HEADOBJ+BODY: o.matrix_world=R_@o.matrix_world
