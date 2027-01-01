# Round 1: the hoop in layers, so a ball can drop through the net. Runs after plate-side or plate-side-home.
#   PART=clear  the place with its net taken away        PART=back | front  only the far or near half of the rim and net
import re as _re
_cam=co.location-Vector((0,Yb-2,Zr)); _a0=math.atan2(_cam.y,_cam.x)
_net=[o for o in sc.collection.objects if _re.match(r'n(\.\d+)?$',o.name) and o.type=='CURVE']
_rim=[o for o in sc.collection.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==red]
if PART=='clear':
    for o in _net: o.hide_render=True
else:
    near=lambda a:math.cos(a-_a0)>0
    for o in sc.collection.objects:
        if o.type in('MESH','CURVE') and o not in _net and o not in _rim: o.visible_camera=False
    for o in _net:
        for s_ in list(o.data.splines):                            # a strand is cut where it passes from near to far
            pts=[tuple(p.co) for p in s_.points]; o.data.splines.clear(); run=[]
            for p in pts+[None]:
                if p and near(math.atan2(p[1]-(Yb-2),p[0]))==(PART=='front'): run.append(p); continue
                if len(run)>1: q_=o.data.splines.new('POLY'); q_.points.add(len(run)-1); [setattr(a,'co',b) for a,b in zip(q_.points,run)]
                run=[]
            break
    import bmesh
    for o in _rim:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if near(math.atan2(v.co.y,v.co.x))!=(PART=='front')],context='VERTS'); bm.to_mesh(o.data); bm.free()
    sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'
