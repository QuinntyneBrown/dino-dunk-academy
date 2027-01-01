# Shared start for dinos.py, things.py and places.py: the tools from head.py without Juno.
import os,sys,re,math
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0,HERE)
import sdf; Q=float(os.environ.get('Q','1')); _i=sdf.G.__init__; sdf.G.__init__=lambda s,lo,hi,h:_i(s,lo,hi,h/Q)
import cute; CUTE=os.environ.get('CUTE'); _h=open('head.py').read(); _h=cute.eyes(_h) if CUTE else _h; cut=lambda s,a,b:s[s.index(a):s.index(b)]
exec(_h[:_h.index('# ---------- face')])
EX,EY,EZ,ER=.365,-.555,-.045,.325
exec(cut(_h,'# ---------- eyes','for s in (-1,1): eye(s)'))
exec(cut(_h,'KEY=520','\nw=bpy.data.worlds.new'))
M('teeth','#f4ece0',.18,.3,(1,.8,.6),.02,coat=.6); M('throat','#3a0d0d',.6)
_b=open('body.py').read(); exec(_b[:_b.index('SH={-1')])
exec(cut(_b,'def ss(d','def jc(v)'))
import mathutils; T=mathutils.Matrix.Translation; Ro=mathutils.Matrix.Rotation
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.use_denoising=True; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.1
if sys.platform=='darwin': p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(x,'use',x.type=='METAL') for x in p.devices]; sc.cycles.device='GPU'
def world(c,s): n=w.node_tree.nodes['Background'].inputs; n[0].default_value=lin(c); n[1].default_value=s
def aim(loc,tgt,lens): cam.lens=lens; co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def studio():
    sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; world('#1a0c2a',.45)
    area((-5,-11,3.5),(.5,0,-1.2),3.0,2700,'#fff0e0'); area((8,7,4),(1.5,0,-1.5),2.6,2400,'#ff4a64'); area((-7,7,3),(0,0,-1.5),2.6,2400,'#9a5cff'); area((1,5,9),(1,0,-1),2.5,900,'#ffe0b0'); area((6,-9,-6),(1.5,0,-2),5,420,'#e6d8ff')
def shoot(out,x,y,spp): sc.cycles.samples=spp; sc.render.resolution_x=x; sc.render.resolution_y=y; sc.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
