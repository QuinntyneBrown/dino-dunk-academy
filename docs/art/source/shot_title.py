exec(open('trike.py').read()); setT((4.5,1.4,-3.1),math.radians(-16),math.radians(8),math.radians(8),.98)
exec(open('arena.py').read())
W0=sc.world.node_tree.nodes['Background'].inputs; W0[0].default_value=lin('#1a0c2a'); W0[1].default_value=.35
cam.lens=42; co.location=(2.0,-16.4,-5.2); co.rotation_euler=(Vector((1.25,0,-3.0))-co.location).to_track_quat('-Z','Y').to_euler(); cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((.3,-.8,-.6))-co.location).length; cam.dof.aperture_fstop=.28
sc.render.resolution_y=int(RES*.75)
area((-5,-11,3.5),(.5,0,-1.2),3.0,2700,'#fff0e0'); area((8,7,4),(1.5,0,-1.5),2.6,2400,'#ff4a64'); area((-7,7,3),(0,0,-1.5),2.6,2400,'#9a5cff'); area((1,5,9),(1,0,-1),2.5,900,'#ffe0b0'); area((6,-9,-6),(1.5,0,-2),5,420,'#e6d8ff')
sc.view_settings.exposure=.1; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6
