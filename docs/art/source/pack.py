# Trim the finished renders, save them as WebP and print the table the designs need.
#   python pack.py <renders folder> <cutouts folder>
import sys,os,json
from PIL import Image,ImageEnhance
S,D=sys.argv[1:3]; os.makedirs(D,exist_ok=True); T={}
NAME={'ruby':'amara-hold','ruby-leap':'amara-leap','amina':'safiya-hold','amina-leap':'safiya-leap','mei':'mei-hold','mei-leap':'mei-leap','juno-oops':'juno-oops','stella':'plates','rex':'rex'}
for f,n in NAME.items():
    p=f'{S}/{f}.png'
    if not os.path.exists(p): print('missing',p); continue
    a=Image.open(p).convert('RGBA'); bb=a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox(); a=a.crop(bb); h=min(820,a.height); a=a.resize((round(a.width*h/a.height),h),Image.LANCZOS); a.save(f'{D}/{n}.webp',quality=88,method=6); T[n]=a.size
if os.path.isdir(f'{S}/things'):
    for f in sorted(os.listdir(f'{S}/things')):
        a=Image.open(f'{S}/things/{f}').convert('RGBA'); a=a.crop(a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()); a.thumbnail((320,320),Image.LANCZOS); n=f[:-4]
        if n in ('star','cup','band-gold'): al=a.getchannel('A'); a=ImageEnhance.Color(a.convert('RGB')).enhance(1.9).convert('RGBA'); a.putalpha(al)
        a.save(f'{D}/{n}.webp',quality=86,method=6); T[n]=a.size
for f in ('court-side','court-front','map-night','map-day','map-night-tall','map-day-tall','locker'):
    p=f'{S}/{f}.png'
    if os.path.exists(p): a=Image.open(p).convert('RGB'); a=ImageEnhance.Contrast(ImageEnhance.Color(a).enhance(1.25)).enhance(1.12) if f.startswith('court') else a; a.save(f'{D}/{f}.webp',quality=82,method=6); T[f]=a.size
    else: print('missing',p)
    if os.path.exists(p.replace('.png','.json')): print(f,open(p.replace('.png','.json')).read())
print(json.dumps(T)); print(round(sum(os.path.getsize(f'{D}/{x}') for x in os.listdir(D))/1e6,2),'MB')
