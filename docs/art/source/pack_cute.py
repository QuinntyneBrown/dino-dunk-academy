# Trim the cute pictures (cute.sh) to WebP, and print the table the designs need: size, face square and ball.
#   python pack_cute.py <renders folder> <output folder>
import sys,os,json
import numpy as np
from PIL import Image
S,D=sys.argv[1:3]; os.makedirs(D,exist_ok=True)
DINO={'trike-happy':'trike','trike-wait':'trike-wait','trike-oops':'trike-oops2','stella-happy':'plates','stella-wait':'plates-wait','stella-oops':'plates-oops2','rex-happy':'rex','bounce-wait':'bounce-wait','bounce-cheer':'bounce-cheer'}
GIRL={'juno':'juno','ruby':'amara','amina':'safiya','mei':'mei'}
for f in sorted(os.listdir(S)):
    who,_,pose=f[:-4].partition('-')
    if not f.endswith('.png'): continue
    if f[:-4] in DINO:
        a=Image.open(f'{S}/{f}').convert('RGBA'); b=a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox(); a=a.crop(b); a.save(f'{D}/{DINO[f[:-4]]}.webp',quality=88,method=6); print(DINO[f[:-4]],json.dumps(dict(size=a.size,at=b))); continue
    if who not in GIRL: continue
    n=GIRL[who]; p={'leap':'leap','spin':'hold','chest':'hold','call-juno':'cheer'}.get(pose,pose.split('-')[0]); a=Image.open(f'{S}/{f}').convert('RGBA'); al=a.getchannel('A').point(lambda v:255 if v>8 else 0); b=al.getbbox()
    edge=[e for e,t in zip('left top right bottom'.split(),(b[0]<2,b[1]<2,b[2]>a.width-2,b[3]>a.height-2)) if t]
    c=a.crop(b); c.save(f'{D}/{n}-{p}.webp',quality=88,method=6); r=dict(size=c.size)
    if edge: r['CUT OFF AT']=edge
    if p in ('hold','leap'):                       # the ball: the largest orange disc
        x=np.asarray(c).astype(int); m=(x[...,0]>150)&(x[...,0]-x[...,2]>110)&(x[...,1]>40)&(x[...,1]<x[...,0]*.62)&(x[...,3]>200)&(x[...,1]-x[...,2]>20); m=m[:int(c.height*.45)]; ys,xs=np.nonzero(m)
        if len(ys): r['ball']=[round(float(np.median(xs))/c.width,3),round(float(np.median(ys))/c.height,3)]
    print(f'{n}-{p}',json.dumps(r))
