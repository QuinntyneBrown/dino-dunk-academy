# Dinosaurs from Trike's sculpt. WHO=rex (the friendly rival) | stella (a second teammate) | trike, and POSE=wait | oops
#   WHO=rex blender -b -P dinos.py -- rex.png 800 64
exec(open(__file__.replace('dinos.py','kit.py')).read())
WHO=os.environ['WHO']; t=open('trike.py').read()
def sub(a,b):
    global t; assert a in t,a[:70]; t=t.replace(a,b,1)
if WHO=='rex':
    sub("h=k.ell((0,0,0),(1.28,1.12,1.02)); h=smin(h,k.ell((0,-.92,-.34),(.80,.62,.50)),.38)","h=k.ell((0,.05,.10),(1.10,1.10,1.06)); h=smin(h,k.ell((0,-.95,-.38),(.98,.72,.52)),.34); h=smin(h,k.cap((-.62,-.86,.62),(-.95,-.60,.66),.16,.14),.16); h=smin(h,k.cap((.62,-.86,.62),(.95,-.60,.66),.16,.14),.16)")
    sub("EX,EY,EZ,ER=.66,-.62,.22,.40","EX,EY,EZ,ER=.56,-.66,.24,.34"); sub("h=smin(h,fr,.28)","pass")
    sub("a1=V3(s*1.55,-.20,-1.05); a2=V3(s*2.02,-.55,-.35)","a1=V3(s*1.32,-.42,-1.72 if s<0 else -1.30); a2=V3(s*1.50,-.98,-1.42 if s<0 else -.72)"); sub("[.34,.27,.24]","[.29,.21,.17]"); sub("vv*.34,.15,.105","vv*.27,.115,.080"); sub("V3(s*.9,-.2,-.55)","V3(s*.9,-.2,.55)")
    sub("body_=smin(k.ell((0,.25,-2.25),(1.12,1.0,1.10))","body_=smin(k.ell((0,.25,-2.30),(1.20,1.06,1.10))")
    # crest spikes run back over the head, and small teeth show in the grin
    i=t.index("for s in (-1,1):\n    q=hg.path([(s*.56"); j=t.index("ho=ho+.008"); t=t[:i]+"for a_ in (-.55,-.15,.28,.72,1.15):\n    c_=V3(0,.05+math.sin(a_)*1.02,.10+math.cos(a_)*1.00); d_=V3(0,math.sin(a_)*1.0,math.cos(a_)*1.0); q=hg.path([c_,c_+d_*.30,c_+d_*.56+V3(0,.12,0)],[.24,.15,.04],.05); ho=q if ho is None else np.minimum(ho,q)\n"+t[j:]
    sub("hg=G((-1.3,-2.1,-.1),(1.3,0,2.2),.016)","hg=G((-.4,-1.2,-.3),(.4,1.9,1.9),.016)"); sub("M('horn','#f0e2c6',.35,.3,(1,.8,.5),.05,coat=.3)","M('horn','#e8e4f0',.35,.2,(1,.8,.9),.05,coat=.3)")
    sub("for xx in (.13,): \n        q=mg2.ell((s*xx,yf,ZC-.06),(.115,.07,.14))","for xx in (.09,.25,.40): \n        zt=ZC+.42*xx*xx; q=mg2.cap((s*xx,yf+.35*xx**2,zt+.02),(s*xx,yf+.35*xx**2-.02,zt-.15),.075,.018)")
    i=t.index("    f=(y>.28"); j=t.index("    mix(np.clip(1-(((x)/.86)"); t=t[:i]+"    for s in (-1,1):\n        for yy,zz in ((.35,.75),(.55,.25),(.5,-.2)): mix(np.clip((.22-np.sqrt(((x-s*1.0)*.6)**2+(y-yy)**2+(z-zz)**2))/.06,0,1)*.8,'#0f6a5c')\n"+t[j:]
    sub('tq=smin(mg2.ell((0,-1.05,-.82),(.34,.42,.11),-.2),mg2.path([(0,-1.25,-.78),(.06,-1.52,-.84),(.14,-1.66,-1.02)],[.20,.20,.16],.1),.12)','tq=mg2.ell((0,-1.02,-.84),(.36,.40,.10),-.1)')
    C={'#6a2cc4':'#1fa287','#c6a0f2':'#c9f2d8','#7436cf':'#1fa287','#140e1a':'#c9c6d2','#120d17':'#c9c6d2'}; J='#4a17a6'
elif WHO=='stella':
    sub("h=smin(h,fr,.28)","fr=None\nfor a_,ln in ((-.18,.62),(.42,.80),(1.03,.98),(1.57,1.10),(2.11,.98),(2.72,.80),(3.32,.62)):\n    c_=np.array([math.cos(a_),math.sin(a_)]); u_=x_*c_[0]+(z_-.15)*c_[1]; v_=-x_*c_[1]+(z_-.15)*c_[0]; q=smax(np.abs(v_)-.40*np.clip((1.02+ln-u_)/(ln*.72),0,1)**.8*np.clip((u_-.3)*2,0,1),np.maximum(np.abs(y_-(.50+.05*np.cos(a_*6)))-.11,.5-u_),.10); fr=q if fr is None else np.minimum(fr,q)\nh=smin(h,fr,.10)")
    sub("k.ell((0,-.92,-.34),(.80,.62,.50))","k.ell((0,-.90,-.38),(.88,.58,.46))")
    i=t.index("for s in (-1,1):\n    q=hg.path([(s*.56"); j=t.index("ho=ho+.008"); t=t[:i]+"ho=hg.sph((0,0,-50),1)\n"+t[j:]
    sub("a1=V3(s*1.55,-.20,-1.05); a2=V3(s*2.02,-.55,-.35)","a1=V3(s*1.50,-.10,-1.70) if s<0 else V3(s*1.52,-.25,-1.00); a2=V3(-1.18,-.72,-2.30) if s<0 else V3(s*1.72,-.60,-.22)")
    i=t.index("    f=(y>.28"); j=t.index("    mix(np.clip(1-(((x)/.86)"); t=t[:i]+"    f=(y>.30)&(r>1.12)&(z>-.75); mix(f*np.clip((r-1.10)/.25,0,1),'#f2c21a'); mix(f*np.clip((r-1.62)/.30,0,1),'#ff6fb0')\n    for i in range(9): mix(np.clip((.13-np.sqrt((x-1.0*math.cos(i*2.1))**2+(y-.35)**2+(z-.25-.8*math.sin(i*1.7))**2))/.05,0,1)*.7,'#1d4fa8')\n"+t[j:]
    C={'#6a2cc4':'#2f7fe0','#c6a0f2':'#cfe6ff','#7436cf':'#2f7fe0'}; J=None
else: C={}; J=None
POSE=os.environ.get('POSE')
if POSE:                                                            # round 1: a dino who listens, and one who cannot believe it
    i=t.index('a1=V3('); j=t.index('; hh=smin(hh,k.path([a0,a1,a2]')
    t=t[:i]+{'wait':'a1=V3(s*1.42,-.25,-2.02); a2=V3(s*1.52,-.78,-2.62) if s>0 else V3(s*1.05,-1.22,-1.72)','oops':'a1=V3(s*1.62,-.62,-1.62); a2=V3(s*1.50,-1.22,-.72)'}[POSE]+t[j:]
    if POSE=='wait':                                                # a small closed-lip smile's width, no tongue out
        t=t.replace('.40*np.clip','.20*np.clip').replace('.40*q**.62','.20*q**.62')
        if WHO!='rex': i=t.index('tq=smin(mg2'); j=t.index('; smooth(mg2.mesh(tq'); t=t[:i]+'tq=mg2.ell((0,-.98,-.80),(.34,.34,.07),-.1)'+t[j:]
for a,b in C.items(): t=t.replace("'%s'"%a,"'%s'"%b)
if J: t=t.replace("'#c4152f'","'%s'"%J)
if CUTE: t=cute.dino(t,WHO)
exec(t); studio()
if CUTE: cute.small(TRIKE)
for o in TRIKE: o.matrix_world=Ro(math.radians(10 if WHO=='rex' else 18 if POSE=='wait' else -8),4,'Z')@Ro(math.radians(-5 if WHO=='rex' else 6),4,'Y')@o.matrix_world
aim((1.2,-16.4,-3.6),(0,0,-1.1),60); shoot(OUT,RES,int(RES*1.2),SPP)
