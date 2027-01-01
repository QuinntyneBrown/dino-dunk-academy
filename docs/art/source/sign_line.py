# Round 2: the name in one line, hung on two rods above the court, with its ball always in place.
#   python sign_letters.py sign.json signline.json; blender -b -P sign_line.py -- sign-line.png 1400 64
exec(open(__file__.replace('sign_line.py','kit.py')).read())
import json; D_=json.load(open('signline.json')); U=1/124; SIGN=[]
_s=open('sign.py').read(); exec(_s[_s.index('def glyph('):_s.index('SIGN=[]')])
white=M('front','#f7f2fa',.28,.12,(1,.8,.9),.04,coat=.7); deep=M('back','#4a17a6',.32,0,coat=.6); red=M('plinth','#a80f2a',.32,0,coat=.6); steel=M('rod','#c7c9d6',.3,0,coat=.6)
glyph([p for g in D_['top']+D_['low'] for p in g],-.34,.14,.10,white); glyph(D_['back'],.16,.34,.045,deep)
from math import cos,sin,pi
W_=D_['width']; aw=W_*.56; k=(aw-70)/D_['awidth']; x0=(W_-aw)/2; y0=44
def rr(x0,y0_,x1,y1,r,n=10): return [(cx+r*cos(a),cy+r*sin(a)) for cx,cy,a0 in ((x1-r,y0_+r,-pi/2),(x1-r,y1-r,0),(x0+r,y1-r,pi/2),(x0+r,y0_+r,pi)) for a in [a0+pi/2*i/n for i in range(n+1)]]
glyph([[rr(x0,y0-18,x0+aw,y0+150,30)]],.06,.40,.06,red)
glyph([p for g in D_['acad'] for p in g],-.44,.07,.045,white,dx=x0+35,dy=y0+98,k=k)
BR=.66; exec(cut(_b,'# ---------- ball','ball.location=BC')); bx,by,br=D_['ball']; ball.scale=[br*U/.66*1.02]*3; ball.location=(bx*U,-.28,-by*U); ball.rotation_euler=(.06,.04,-.1); SIGN.append(ball)
for rx in (W_*.10,W_*.90):
    bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=9,location=(rx*U,.30,1.0+4.5),vertices=32); o=bpy.context.object; o.data.materials.append(steel); bpy.ops.object.shade_smooth(); SIGN.append(o)
studio(); w.node_tree.nodes['Background'].inputs[1].default_value=.6
for o in sc.collection.objects:
    if o.type=='LIGHT': o.data.energy*=(1.5 if o.location.y<0 else 1.0); o.data.color=lin('#fff0e0')[:3] if o.location.y<0 else lin('#e6d8ff')[:3]
cx=W_*U/2; aim((cx+.2,-26,-1.6),(cx,0,.35),96); sc.view_settings.exposure=.1; shoot(OUT,RES,int(RES*.42),SPP)
