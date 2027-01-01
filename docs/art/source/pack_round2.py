# Trim, scale and save the design round 2 pictures as WebP, and print the table the designs need.
#   python pack_round2.py <renders folder> <round 1 cutouts> <output folder>
import sys,os,json
import numpy as np
from PIL import Image,ImageFilter
S,C,D=sys.argv[1:4]; os.makedirs(D,exist_ok=True); T={}
def box_(a): return a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
def save(a,n,q=88): a.save(f'{D}/{n}.webp',quality=q,method=6)
# heroes keep one scale, so each girl has her own real height and no pose changes it
NAMES={**{f'{p}-{h}':f'{h}-{q}' for h in ('juno','amara','safiya','mei') for p,q in (('ready','ready'),('shot','shot'),('oops','oops'))},
 'juno-oops':'juno-oops','juno-leap':'juno-leap','juno-spin':'juno-hold','ruby-leap':'amara-leap','amina-leap':'safiya-leap','mei-leap':'mei-leap','ruby-spin':'amara-hold','amina-chest':'safiya-hold','mei-spin':'mei-hold'}
for f,n in NAMES.items():
    p=f'{S}/{f}.png'
    if not os.path.exists(p): continue
    a=Image.open(p).convert('RGBA'); k=640/a.width*1.03; a=a.crop(box_(a)); T[n]=(round(a.width*k),round(a.height*k))
    if k<1: a=a.resize(T[n],Image.LANCZOS)
    save(a,n)
# the daytime crowd is softened, so nothing behind the players is sharper than they are
def calm(a):
    w,h=a.size
    def area(top,bottom,edge):
        m=Image.new('L',a.size,0); m.paste(255,(-9,round(h*top),round(w*.965),round(h*bottom))); m.paste(0,(round(w*.72),0,round(w*.86),round(h*.325))); return m.filter(ImageFilter.GaussianBlur(w*edge))
    a=Image.composite(a.filter(ImageFilter.GaussianBlur(w*.0042)),a,area(.295,.634,.002))
    return Image.composite(Image.blend(a,Image.new('RGB',a.size,(150,112,150)),.25),a,area(.39,.634,.018))
for f,n in (('court-side','court-side'),('plate-side','plate-side')):
    if os.path.exists(f'{S}/{f}.png'): a=Image.open(f'{S}/{f}.png').convert('RGB'); save(calm(a) if f=='court-side' else a,n,84)
for m,plate in (('day','court-side'),('night','plate-side')):
    if not (os.path.exists(f'{S}/{m}-clear.png') and os.path.exists(f'{S}/{plate}.png')): continue
    a=Image.open(f'{S}/{m}-clear.png').convert('RGB'); ref=np.asarray(Image.open(f'{S}/{plate}.png').convert('RGB').crop((1344,84,1708,432)),float); x=np.asarray(a,float); e=np.zeros(x.shape[:2],bool); e[:30]=e[-30:]=1; e[:,:30]=e[:,-30:]=1
    print(m,'edge difference',round(abs(x-ref)[e].mean(),2)); w,h=a.size; k=Image.new('L',(w,h),0); k.paste(255,(14,14,w-14,h-14)); a=a.convert('RGBA'); a.putalpha(k.filter(ImageFilter.GaussianBlur(6))); save(a,f'hoop-{m}-clear',90)
p=f'{S}/sign.png'
if os.path.exists(p):
    a=Image.open(p).convert('RGBA'); x,y,r,_,_=json.load(open(p+'.pos')); b=box_(a); a=a.crop(b); w,h=a.size; k=900/w; a=a.resize((900,round(h*k)),Image.LANCZOS); save(a,'sign',90); T['sign']=(a.width,a.height); print('ball %% left %.2f top %.2f width %.2f'%(100*(x-b[0])/w,100*(y-b[1])/h,200*r/w))
print(json.dumps(T))
