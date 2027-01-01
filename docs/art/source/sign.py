# Round 2: the wordmark as a sign standing on the court. The o of dino is left open: the real ball goes there.
#   blender -b -P sign.py -- sign.png 1400 64      also writes sign.json.pos with the ball's place in the picture
exec(open(__file__.replace('sign.py','kit.py')).read())
import json; D_=json.load(open('sign.json')); U=1/124
def glyph(ringsets,z0,ext,bev,mat,dx=0,dy=0,k=1):
    for poly in ringsets:
        c=bpy.data.curves.new('g','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=7; c.materials.append(mat)
        for r in poly:
            s=c.splines.new('POLY'); s.points.add(len(r)-1); s.use_cyclic_u=True
            for p,(x,y) in zip(s.points,r): p.co=((x*k+dx)*U,-(y*k+dy)*U,0,1)
        o=bpy.data.objects.new('g',c); sc.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,z0,0); SIGN.append(o)
SIGN=[]
white=M('front','#f7f2fa',.28,.12,(1,.8,.9),.04,coat=.7); deep=M('back','#4a17a6',.32,0,coat=.6); red=M('plinth','#a80f2a',.32,0,coat=.6)
glyph([p for g in D_['top']+D_['low'] for p in g],-.34,.14,.10,white)
glyph(D_['back'],.16,.34,.045,deep)
W_=D_['width']; k=(W_-34)/D_['awidth']; y0=252+34
pl=[[(-18,y0-14),(W_+18,y0-14),(W_+18,y0+150),(-18,y0+150)]]
from math import cos,sin,pi
def rr(x0,y0_,x1,y1,r,n=10): return [(cx+r*cos(a),cy+r*sin(a)) for cx,cy,a0 in ((x1-r,y0_+r,-pi/2),(x1-r,y1-r,0),(x0+r,y1-r,pi/2),(x0+r,y0_+r,pi)) for a in [a0+pi/2*i/n for i in range(n+1)]]
glyph([[rr(-20,y0-10,W_+20,y0+172,30)]],.06,.40,.06,red)
glyph([p for g in D_['acad'] for p in g],-.44,.07,.045,white,dx=17,dy=y0+118,k=k*.985)
bpy.context.view_layer.update()
Rz=T((W_*U/2,0,0))@Ro(math.radians(float(os.environ.get('YAW','-7'))),4,'Z')@T((-W_*U/2,0,0))
for o in SIGN: o.matrix_world=Rz@o.matrix_world
studio(); w.node_tree.nodes['Background'].inputs[1].default_value=.6
for o in sc.collection.objects:
    if o.type=='LIGHT': o.data.energy*=(1.05 if o.location.y<0 else .7); o.data.color=lin({0:'#fff0e0'}.get(0))[:3] if o.location.y<0 else lin('#e6d8ff')[:3]
cx,cz=W_*U/2,-(y0-20)*U/2+.1; aim((cx+.3,-17,cz-.6),(cx,0,cz),80); sc.view_settings.exposure=.05
from bpy_extras.object_utils import world_to_camera_view as wc
bx,by,br=D_['ball']; c=Rz@Vector((bx*U,-.35,-by*U)); e=Rz@Vector(((bx+br)*U,-.35,-by*U)); bpy.context.view_layer.update(); H=int(RES*1.25); sc.render.resolution_x=RES; sc.render.resolution_y=H
p=wc(sc,co,c); q=wc(sc,co,e); json.dump([p.x*RES,(1-p.y)*H,abs(q.x-p.x)*RES,RES,H],open(OUT+'.pos','w')); shoot(OUT,RES,H,SPP)
