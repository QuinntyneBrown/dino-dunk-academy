# Trim, scale and save the design round 2 pictures as WebP, and print the table the designs need.
#   python pack_round2.py <renders folder> <round 1 cutouts> <output folder>
import sys,os,json
import numpy as np
from PIL import Image,ImageChops,ImageEnhance,ImageFilter
S,C,D=sys.argv[1:4]; os.makedirs(D,exist_ok=True); T={}
def box_(a): return a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
def save(a,n,q=88): a.save(f'{D}/{n}.webp',quality=q,method=6)
# heroes keep one scale, so each girl has her own real height and no pose changes it
NAMES={**{f'{p}-{h}':f'{h}-{q}' for h in ('juno','amara','safiya','mei') for p,q in (('ready','ready'),('shot','shot'),('oops','oops'),('cheer','cheer'))},
 'juno-oops':'juno-oops','juno-leap':'juno-leap','juno-spin':'juno-hold','ruby-leap':'amara-leap','amina-leap':'safiya-leap','mei-leap':'mei-leap','ruby-spin':'amara-hold','amina-chest':'safiya-hold','mei-spin':'mei-hold'}
for f,n in NAMES.items():
    p=f'{S}/{f}.png'
    if not os.path.exists(p): continue
    a=Image.open(p).convert('RGBA'); k=640/a.width*1.03; a=a.crop(box_(a)); T[n]=(round(a.width*k),round(a.height*k))
    if k<1: a=a.resize(T[n],Image.LANCZOS)
    save(a,n)
# the daytime pictures are lifted to full sun, and the crowd is softened and paled, so nothing behind the players is as strong as they are
def sun(a):
    a=a.point([round(255*min(1,(v/255*1.1))**.74) for v in range(256)]*3); return ImageEnhance.Color(a).enhance(1.22)
def calm(a):
    w,h=a.size
    def area(top,bottom,edge):
        m=Image.new('L',a.size,0); m.paste(255,(-9,round(h*top),round(w*.965),round(h*bottom))); m.paste(0,(round(w*.72),0,round(w*.86),round(h*.325))); return m.filter(ImageFilter.GaussianBlur(w*edge))
    a=Image.composite(a.filter(ImageFilter.GaussianBlur(w*.0048)),a,area(.295,.634,.002))
    return Image.composite(Image.blend(a,Image.new('RGB',a.size,(205,182,226)),.5),a,ImageChops.multiply(area(.36,.99,.022),area(-.1,.634,.0012)))
for f,n in (('court-side','court-side'),('plate-side','plate-side')):
    if os.path.exists(f'{S}/{f}.png'): a=Image.open(f'{S}/{f}.png').convert('RGB'); save(calm(sun(a)) if f=='court-side' else a,n,84)
for m,plate in (('day','court-side'),('night','plate-side')):
    if not (os.path.exists(f'{S}/{m}-clear.png') and os.path.exists(f'{S}/{plate}.png')): continue
    a=Image.open(f'{S}/{m}-clear.png').convert('RGB'); ref=np.asarray(Image.open(f'{S}/{plate}.png').convert('RGB').crop((1344,84,1708,432)),float); x=np.asarray(a,float); e=np.zeros(x.shape[:2],bool); e[:30]=e[-30:]=1; e[:,:30]=e[:,-30:]=1
    print(m,'edge difference',round(abs(x-ref)[e].mean(),2)); w,h=a.size
    if m=='day': big=Image.open(f'{S}/{plate}.png').convert('RGB'); big.paste(a,(1344,84)); a=calm(sun(big)).crop((1344,84,1344+w,84+h))
    k=Image.new('L',(w,h),0); k.paste(255,(14,14,w-14,h-14)); a=a.convert('RGBA'); a.putalpha(k.filter(ImageFilter.GaussianBlur(6))); save(a,f'hoop-{m}-clear',90)
p=f'{S}/sign.png'
if os.path.exists(p):
    a=Image.open(p).convert('RGBA'); x,y,r,_,_=json.load(open(p+'.pos')); b=box_(a); a=a.crop(b); w,h=a.size; k=900/w; a=a.resize((900,round(h*k)),Image.LANCZOS); save(a,'sign',90); T['sign']=(a.width,a.height); print('ball %% left %.2f top %.2f width %.2f'%(100*(x-b[0])/w,100*(y-b[1])/h,200*r/w))
# Bounce: the ball is a sphere of radius 1 at the origin, so the camera says where it is in the picture
BALL={}
for n,lens in (('wait',92),('cheer',84)):
    p=f'{S}/bounce-{n}.png'
    if not os.path.exists(p): continue
    a=Image.open(p).convert('RGBA'); W=a.width; u=W*lens/36/15.05; b=box_(a); w,h=b[2]-b[0],b[3]-b[1]; save(a.crop(b),f'bounce-{n}',90); T[f'bounce-{n}']=(w,h)
    BALL[n]=[w,h,round(100*(W/2+.22*u-b[0])/w,2),round(100*(W/2+.2*u-b[1])/h,2),round(200*u/w,2)]
print('ball in Bounce',json.dumps(BALL))
# the hanging sign keeps its rods up to the top edge
p=f'{S}/sign-line.png'
if os.path.exists(p):
    a=Image.open(p).convert('RGBA'); b=box_(a); a=a.crop((b[0],0,b[2],b[3])); save(a,'sign-line',90); T['sign-line']=a.size
print(json.dumps(T))
