import mathutils
BODY=[o for o in sc.collection.objects if o not in HEADOBJ]
bpy.context.view_layer.update()
T=mathutils.Matrix.Translation; Ro=mathutils.Matrix.Rotation
piv=Vector((0,.16,-.85))
hy,hx,hz=(9,17,-6) if MODE=='title' else (-5,9,-34)
for o in HEADOBJ: o.matrix_world=T(piv)@Ro(math.radians(hz),4,'Z')@Ro(math.radians(hy),4,'Y')@Ro(math.radians(hx),4,'X')@T(-piv)@o.matrix_world
for o in BODY: o.matrix_world=T((0,0,.66))@o.matrix_world
ALL=HEADOBJ+BODY; cp=Vector((0,.3,-2.6))
LEAN=T(cp)@Ro(math.radians(-9),4,'Y')@Ro(math.radians(-10),4,'X')@T(-cp) if MODE=='title' else T((7.9,27.1,0))@Ro(math.radians(128),4,'Z')
for o in ALL: o.matrix_world=LEAN@o.matrix_world
