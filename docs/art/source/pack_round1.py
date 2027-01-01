# Trim, scale and save the design round 1 pictures as WebP, and print the table the designs need.
#   python pack_round1.py <renders folder> <cutouts folder>
# Every character keeps one scale, so a hero does not grow or shrink between poses.
import sys,os,json
import numpy as np
from PIL import Image,ImageEnhance,ImageFilter
S,D=sys.argv[1:3]; os.makedirs(D,exist_ok=True); T={}
# How much larger each character stands beside the older pictures. The picture itself is never enlarged.
SCALE={'juno':1.07,'amara':1.0,'safiya':1.0,'mei':1.0,'trike':1.47,'plates':1.38}
def trim(a): return a.crop(a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox())
NAMES={**{f'{p}-{h}':f'{h}-{p}' for h in ('juno','amara','safiya','mei') for p in ('shot','call')},**{f'oops-{h}':f'{h}-oops2' for h in ('amara','safiya','mei')},'trike-wait':'trike-wait','plates-wait':'plates-wait','trike-oops':'trike-oops2','plates-oops':'plates-oops2'}
for f,n in NAMES.items():
    p=f'{S}/{f}.png'
    if not os.path.exists(p): print('missing',p); continue
    a=Image.open(p).convert('RGBA'); k=640/a.width*SCALE[n.split('-')[0]]; a=trim(a); T[n]=(round(a.width*k),round(a.height*k))
    if k<1: a=a.resize(T[n],Image.LANCZOS)
    a.save(f'{D}/{n}.webp',quality=88,method=6)
def feather(w,h,r=14):
    m=Image.new('L',(w,h),0); m.paste(255,(r,r,w-r,h-r)); return m.filter(ImageFilter.GaussianBlur(r/2.4))
for m,plate in (('day','court-side'),('night','plate-side')):
    L={}
    for q in ('clear','back','front'):
        p=f'{S}/{m}-{q}.png'
        if not os.path.exists(p): print('missing',p); continue
        a=Image.open(p).convert('RGBA')
        if m=='day': al=a.getchannel('A'); a=ImageEnhance.Contrast(ImageEnhance.Color(a.convert('RGB')).enhance(1.25)).enhance(1.12).convert('RGBA') if q=='clear' else ImageEnhance.Color(a.convert('RGB')).enhance(1.25).convert('RGBA'); a.putalpha(al)
        L[q]=a
    if 'clear' in L: # match the place's own colours along the edge, then fade into it
        a=L['clear'].convert('RGB'); ref=np.asarray(Image.open(f'{D}/{plate}.webp').convert('RGB').crop((1344,84,1708,432)),float); x=np.asarray(a,float)
        e=np.zeros(x.shape[:2],bool); e[:30]=e[-30:]=1; e[:,:30]=e[:,-30:]=1
        x=np.clip(x+(ref[e].mean(0)-x[e].mean(0)),0,255); print(m,'edge difference',round(abs(x-ref)[e].mean(),2))
        a=Image.fromarray(x.astype('uint8')).convert('RGBA'); a.putalpha(feather(*a.size)); a.save(f'{D}/hoop-{m}-clear.webp',quality=90,method=6)
    if 'back' in L: L['back'].save(f'{D}/hoop-{m}-far.webp',quality=90,method=6)
    if 'front' in L: # red pixels are the rim; the rest is net
        a=np.asarray(L['front']).copy(); r,g,b=[a[...,i].astype(int) for i in range(3)]; red=(r-np.maximum(g,b))>45
        for q,keep in (('rim',red),('near',~red)):
            c=a.copy(); c[...,3]=np.where(keep,c[...,3],0); Image.fromarray(c).save(f'{D}/hoop-{m}-{q}.webp',quality=92,method=6)
print(json.dumps(T))
