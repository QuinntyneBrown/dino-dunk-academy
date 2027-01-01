# More of the cast, from the same sculpt as Juno and Trike. WHO picks the character, Q<1 is a quick preview.
#   WHO=amina blender -b -P cast.py -- amina.png 1000 64
import os,sys,re
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0,HERE)
WHO=os.environ['WHO']; Q=float(os.environ.get('Q','1')); os.environ['MODE']='title'
import sdf,cute; _i=sdf.G.__init__; sdf.G.__init__=lambda s,lo,hi,h:_i(s,lo,hi,h/Q)
H=dict(  # skin, warm tint, lids, jersey, side panel, shorts, trim, shoe, hair, pose, iris
 juno =dict(skin='#70422d',jersey='#9c0c22',side='#120d17',shorts='#120d17',trim='#b3122b',shoe='#5416b8',hair='braids',pose='oops'),
 amina=dict(skin='#b5764f',jersey='#4a17a6',side='#e9e5ea',shorts='#2b0d66',trim='#e9e5ea',shoe='#b3122b',hair='hijab',pose='chest'),
 ruby =dict(skin='#8d5636',jersey='#1a1420',side='#9c0c22',shorts='#9c0c22',trim='#e9e5ea',shoe='#e9e5ea',hair='puffs',pose='spin'),
 mei  =dict(skin='#d39a74',jersey='#d9d6df',side='#4a17a6',shorts='#120d17',trim='#7a3ce0',shoe='#16101c',hair='pony',pose='leap'))
POSE=dict(
 oops =('EL={-1:V3(-1.42,-.12,-2.0),1:V3(1.42,-.12,-2.0)}; WR={-1:V3(-1.18,-.95,-1.25),1:V3(1.18,-.95,-1.25)}; KN={-1:V3(-.52,-.30,-4.62),1:V3(.56,-.38,-4.58)}; AN2={-1:V3(-.62,.30,-5.66),1:V3(.66,.14,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(6,4,0),0),
 chest=('EL={-1:V3(-1.18,.25,-2.72),1:V3(1.18,.25,-2.72)}; WR={-1:V3(-.72,-.78,-2.62),1:V3(.80,-.78,-2.66)}; KN={-1:V3(-.52,.02,-4.66),1:V3(.66,-.10,-4.62)}; AN2={-1:V3(-.62,.42,-5.72),1:V3(.90,.30,-5.72)}; BC=V3(-.02,-1.16,-2.62)',(-8,4,14),0),
 spin =('EL={-1:V3(-1.50,-.05,-2.25),1:V3(1.46,.40,-2.50)}; WR={-1:V3(-1.86,-.55,-1.10),1:V3(.98,-.02,-3.02)}; KN={-1:V3(-.46,.05,-4.66),1:V3(.80,-.18,-4.60)}; AN2={-1:V3(-.44,.40,-5.72),1:V3(1.12,.25,-5.70)}; BC=V3(-1.98,-.68,-.18)',(10,2,-12),0),
 # round 1: both hands open, no ball. shot-* just let it go toward the hoop on the right, call-* ask for the ball
 **{'shot-juno' :('EL={-1:V3(-1.50,-.30,-1.95),1:V3(1.42,-.42,-1.00)}; WR={-1:V3(-2.02,-.72,-1.02),1:V3(1.98,-.70,.02)}; KN={-1:V3(-.62,-.72,-4.30),1:V3(.74,.34,-4.86)}; AN2={-1:V3(-.60,.22,-5.28),1:V3(1.00,1.40,-5.46)}; BC=V3(-3.9,-.2,-5.0)',(-4,-16,26),0),
 'shot-amara':('EL={-1:V3(-1.44,-.40,-1.10),1:V3(1.46,-.40,-1.10)}; WR={-1:V3(-2.02,-.72,-.16),1:V3(2.02,-.72,-.10)}; KN={-1:V3(-.70,-.50,-4.50),1:V3(.66,-.60,-4.42)}; AN2={-1:V3(-.86,.55,-5.24),1:V3(.84,.52,-5.20)}; BC=V3(-3.9,-.2,-5.0)',(-6,-14,24),0),
 'shot-safiya':('EL={-1:V3(-1.38,-.45,-1.70),1:V3(1.44,-.40,-1.02)}; WR={-1:V3(-1.20,-1.18,-.95),1:V3(1.86,-.78,.04)}; KN={-1:V3(-.52,-.10,-4.66),1:V3(.62,-.16,-4.64)}; AN2={-1:V3(-.60,.34,-5.66),1:V3(.84,.28,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(-3,-16,28),0),
 'shot-mei'  :('EL={-1:V3(-1.52,.10,-2.10),1:V3(1.40,-.45,-.98)}; WR={-1:V3(-2.20,-.20,-1.40),1:V3(1.82,-.80,.08)}; KN={-1:V3(-.60,.30,-4.84),1:V3(.72,-.80,-4.24)}; AN2={-1:V3(-.86,1.30,-5.46),1:V3(.74,.10,-5.26)}; BC=V3(-3.9,-.2,-5.0)',(4,-14,22),0),
 'call-juno' :('EL={-1:V3(-1.50,-.20,-1.15),1:V3(1.50,-.20,-1.15)}; WR={-1:V3(-2.10,-.55,-.18),1:V3(2.10,-.55,-.18)}; KN={-1:V3(-.66,-.20,-4.64),1:V3(.70,-.22,-4.62)}; AN2={-1:V3(-.92,.34,-5.66),1:V3(1.00,.30,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(10,2,0),0),
 'call-amara':('EL={-1:V3(-1.48,-.20,-1.15),1:V3(1.46,.40,-2.50)}; WR={-1:V3(-1.98,-.55,-.12),1:V3(.98,-.02,-3.02)}; KN={-1:V3(-.46,.05,-4.66),1:V3(.80,-.18,-4.60)}; AN2={-1:V3(-.44,.40,-5.72),1:V3(1.12,.25,-5.70)}; BC=V3(-3.9,-.2,-5.0)',(10,2,-8),0),
 'call-safiya':('EL={-1:V3(-1.34,-.20,-2.50),1:V3(1.34,-.20,-2.50)}; WR={-1:V3(-1.14,-1.22,-2.22),1:V3(1.14,-1.22,-2.22)}; KN={-1:V3(-.64,-.24,-4.62),1:V3(.70,-.26,-4.60)}; AN2={-1:V3(-.88,.34,-5.66),1:V3(.98,.30,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(-6,6,8),0),
 'call-mei'  :('EL={-1:V3(-1.44,.38,-2.50),1:V3(1.46,-.30,-1.10)}; WR={-1:V3(-.98,-.04,-3.02),1:V3(1.86,-.62,-.02)}; KN={-1:V3(-.70,-.16,-4.62),1:V3(.56,.02,-4.66)}; AN2={-1:V3(-1.02,.28,-5.66),1:V3(.56,.40,-5.70)}; BC=V3(-3.9,-.2,-5.0)',(-10,2,10),0)},
 # round 1: a near miss. A hand to her cheek and a small smile, never a cheer
 **{'oops-amara' :('EL={-1:V3(-1.48,.40,-2.50),1:V3(1.42,-.12,-2.0)}; WR={-1:V3(-.98,-.02,-3.02),1:V3(1.18,-.95,-1.25)}; KN={-1:V3(-.62,-.18,-4.62),1:V3(.56,.02,-4.66)}; AN2={-1:V3(-.90,.28,-5.68),1:V3(.60,.40,-5.72)}; BC=V3(-3.9,-.2,-5.0)',(4,-8,18),0),
 'oops-safiya':('EL={-1:V3(-1.36,-.16,-2.1),1:V3(1.36,-.16,-2.1)}; WR={-1:V3(-1.10,-1.06,-1.40),1:V3(1.10,-1.06,-1.40)}; KN={-1:V3(-.50,-.16,-4.64),1:V3(.56,-.24,-4.62)}; AN2={-1:V3(-.60,.34,-5.66),1:V3(.70,.26,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(6,8,8),0),
 'oops-mei'   :('EL={-1:V3(-1.42,-.12,-2.0),1:V3(1.46,.40,-2.50)}; WR={-1:V3(-1.18,-.95,-1.25),1:V3(.98,-.02,-3.02)}; KN={-1:V3(-.50,.02,-4.66),1:V3(.74,-.18,-4.60)}; AN2={-1:V3(-.56,.40,-5.72),1:V3(1.04,.25,-5.70)}; BC=V3(-3.9,-.2,-5.0)',(4,12,-4),0)},
  # round 2: how each girl waits. Nobody celebrates before the answer
 **{'ready-juno' :('EL={-1:V3(-1.30,-.10,-2.50),1:V3(1.34,-.42,-2.42)}; WR={-1:V3(-1.02,-1.02,-1.98),1:V3(1.62,-1.22,-1.80)}; KN={-1:V3(-.60,-.14,-4.66),1:V3(.76,-.30,-4.60)}; AN2={-1:V3(-.76,.38,-5.72),1:V3(1.06,.24,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(-4,-16,10),0),
 'ready-amara':('EL={-1:V3(-1.44,.38,-2.46),1:V3(1.36,-.30,-2.36)}; WR={-1:V3(-.96,-.04,-3.00),1:V3(1.98,-.86,-1.72)}; KN={-1:V3(-.44,.02,-4.66),1:V3(.84,-.26,-4.58)}; AN2={-1:V3(-.44,.40,-5.72),1:V3(1.24,.20,-5.68)}; BC=V3(-3.9,-.2,-5.0)',(4,-14,14),0),
 'ready-safiya':('EL={-1:V3(-1.18,.10,-2.66),1:V3(1.22,.05,-2.62)}; WR={-1:V3(-.56,-1.02,-2.30),1:V3(.98,-1.20,-2.16)}; KN={-1:V3(-.60,-.30,-4.60),1:V3(.70,-.10,-4.64)}; AN2={-1:V3(-.74,.34,-5.62),1:V3(1.00,.42,-5.66)}; BC=V3(-3.9,-.2,-5.0)',(-6,-10,-8),0),
 'ready-mei'  :('EL={-1:V3(-1.50,.16,-2.10),1:V3(1.44,-.30,-1.20)}; WR={-1:V3(-1.96,-.50,-2.42),1:V3(1.72,-.72,-.20)}; KN={-1:V3(-.66,-.30,-4.56),1:V3(.70,-.66,-4.34)}; AN2={-1:V3(-.90,.50,-5.50),1:V3(.84,.14,-5.34)}; BC=V3(-3.9,-.2,-5.0)',(8,-12,-10),0)},
 leap =('EL={-1:V3(-1.42,-.35,-1.25),1:V3(1.30,-.30,-1.15)}; WR={-1:V3(-.92,-.72,-.02),1:V3(1.02,-.72,.10)}; KN={-1:V3(-.60,-.62,-4.42),1:V3(.66,.30,-4.80)}; AN2={-1:V3(-.62,.38,-5.30),1:V3(.86,1.26,-5.50)}; BC=V3(-.10,-.62,1.60)',(0,-6,0),0))
h=H[WHO]; h['pose']=os.environ.get('POSE',h['pose']); OPEN=h['pose']=='oops' or '-' in h['pose']; R2=os.environ.get('R2'); CUTE=os.environ.get('CUTE'); AIR=h['pose'] in ('leap','shot-juno','shot-amara','shot-mei'); src=open('head.py').read(); body=open('body.py').read()
def sub(s,a,b,n=1):
    assert a in s,(WHO,a[:60]); return s.replace(a,b) if n==0 else s.replace(a,b,n)
# own face: proportions, grin and brows differ for each girl
F=dict(juno=[] if os.environ.get('POSE','oops')!='oops' else [('W,ZC=.365,-.455','W,ZC=.17,-.50'),('.80*x*x','-1.2*x*x'),('.022*np.sqrt(np.clip(1-(x/W)**2,0,1))','.10*np.sqrt(np.clip(1-(x/W)**2,0,1))'),('lift=.06 if s>0 else 0','lift=.13')],
 amina=[('(.93,1.0,.92)','(.90,1.0,.95)'),('(.74,.72,.55)','(.66,.70,.58)'),('(.33,.30,.27)','(.29,.28,.25)'),('EX,EY,EZ,ER=.365,-.555,-.045,.325','EX,EY,EZ,ER=.355,-.555,-.03,.31'),('(.088,.078,.068)','(.074,.082,.064)'),('lift=.06 if s>0 else 0','lift=.02')],
 ruby=[('(.93,1.0,.92)','(.97,1.0,.88)'),('(.74,.72,.55)','(.82,.72,.50)'),('(.33,.30,.27)','(.38,.32,.29)'),('(.088,.078,.068)','(.108,.076,.070)'),('lift=.06 if s>0 else 0','lift=.10 if s<0 else -.01')],
 mei=[('(.93,1.0,.92)','(.95,1.0,.90)'),('(.74,.72,.55)','(.70,.72,.56)'),('d=smin(d,g.cap((0,-.84,.10),(0,-.93,-.20),.03,.05),.14)','d=smin(d,g.cap((0,-.84,.06),(0,-.90,-.20),.02,.04),.14)'),('(.088,.078,.068)','(.072,.066,.058)'),('lift=.06 if s>0 else 0','lift=.03 if s>0 else .05'),('.205 if s>0 else .188','.175 if s>0 else .165')])[WHO]
for a,b in F: src=sub(src,a,b)
if R2:                                                             # round 2: her own face shape, eyes and smile
    if WHO=='ruby': src=sub(src,'(.82,.72,.50)','(.70,.72,.64)'); src=sub(src,'(.97,1.0,.88)','(.90,1.0,.93)')
    if WHO=='mei': src=sub(src,'(.95,1.0,.90)','(.99,1.0,.84)'); src=sub(src,'(.70,.72,.56)','(.74,.72,.55)')
    IR={'ruby':('#8a5a14','#4a2c08','#d9962c'),'amina':('#4f6a24','#26380e','#9dbb48'),'mei':('#4a2414','#22100a','#8a4a24')}.get(WHO)
    if IR: src=sub(src,"(.47,'#6e3510')","(.47,'%s')"%IR[0]); src=sub(src,"(.57,'#3c1a08')","(.57,'%s')"%IR[1]); src=sub(src,"'#b8651c'","'%s'"%IR[2])
    if h['pose'].startswith('ready') and WHO in ('ruby','amina'):
        w_,z_,d_,c_={'ruby':('.27','-.46','.13','.9'),'amina':('.25','-.46','.15','1.1')}[WHO]
        src=sub(src,'W,ZC=.365,-.455','W,ZC=%s,%s'%(w_,z_)); src=sub(src,'.80*x*x',c_+'*x*x+%s*x'%('.16' if WHO=='ruby' else '0')); src=src.replace('.255',d_); src=sub(src,'.022*np.sqrt','.012*np.sqrt')
if h['pose'].startswith('oops-'):                                  # a small soft smile and raised brows: nearly!
    src=sub(src,'W,ZC=.365,-.455','W,ZC=.21,-.49'); src=sub(src,'.80*x*x','1.5*x*x'); src=sub(src,'.022*np.sqrt(np.clip(1-(x/W)**2,0,1))','.006*np.sqrt(np.clip(1-(x/W)**2,0,1))')
    src,n_=re.subn(r'lift=[^;\n]*',"lift=.13",src,count=1); assert n_
if h['pose'].startswith(('shot','ready')) or (R2 and h['pose'] in ('spin','chest')): src=sub(src,'(0,.20,-1.9),.27,.33)','(0,.26,-1.42),.27,.29)')   # looking up: a shorter neck stays inside the jersey
if WHO!='juno':                                                    # only Juno has the gap in her teeth
    src=sub(src,'x0=s*(x+(.012))','x0=s*(x-.004)'); body=sub(body,"'#70422d'","'"+h['skin']+"'")
    src=sub(src,"lin('#70422d')","lin('"+h['skin']+"')")
    if WHO!='ruby':
        src=sub(src,"'#a83f2b'","'#d8664f'"); src=sub(src,"'#a4472f'","'#cf7258'"); src=sub(src,"'#9c4530'","'#cf7a60'"); src=sub(src,"'#5e2f20'","'#a8674a'" if WHO=='amina' else "'#d49a7c'"); src=sub(src,"'#8f3f38'","'#b8504c'"); body=sub(body,"RGB('#9a4a35')","RGB('#cf7a5c')")
if CUTE and WHO!='juno': src=sub(src,"mix(.42*np.exp","mix(.66*np.exp"); src=src.replace('#d8664f','#dd4a3c')     # rosy cheeks
if CUTE: src=cute.face(src,h['pose']); body=cute.body(body)
body=body.replace("'#9c0c22'","'%s'"%h['jersey']).replace("-.020,up),'#e9e5ea'","-.020,up),'%s'"%('#120d17' if WHO=='mei' else '#e9e5ea'))
body=body.replace("np.maximum(-e,up),'#120d17'","np.maximum(-e,up),'%s'"%h['side'])
body=re.sub(r"(def shc\(v\):\n    c=np\.tile\(RGB\()'#120d17'",r"\1'%s'"%h['shorts'],body).replace("'#b3122b'","'%s'"%h['trim']).replace("'#5416b8'","'%s'"%h['shoe'])
if h['hair']=='hijab':                                             # ears stay under the hijab; sleeves and leggings under her kit
    src=sub(src,"for s in (-1,1):                                                                   # ears","for s in ():")
    body=sub(body,"paint(S_,shc)\n","""paint(S_,shc)
LY=M('layer','#d8d2e6',.7,0,sheen=.5,bump=.35,bs=170,spec=.25); ly=None
for s in (-1,1):
    w1=EL[s]+(WR[s]-EL[s])*.82; d1=EL[s]+(WR[s]-EL[s])*.3; a1=AN2[s]-(AN2[s]-KN[s])*.18; d2=KN[s]+(AN2[s]-KN[s])*.32+V3(0,.06,0)
    q=smin(b.sph(SH[s],.265),b.cap(SH[s],EL[s],.232,.195),.1); q=smin(q,smin(b.cap(EL[s],d1,.190,.205),b.cap(d1,w1,.205,.160),.06),.07)
    q=q+.010*np.sin(zb*17+xb*9)*np.exp(-(b.sph(EL[s],0)/.35)**2)
    l=smin(b.cap(HP[s],KN[s],.385,.262),smin(b.cap(KN[s],d2,.252,.262),b.cap(d2,a1,.262,.180),.07),.09); l=smin(l,b.sph(KN[s]+V3(0,-.05,.02),.226),.08)
    l=l+.010*np.sin(zb*19+xb*7)*np.exp(-(b.sph(KN[s],0)/.4)**2); q=np.minimum(q,l); ly=q if ly is None else np.minimum(ly,q)
ly=smax(ly,-(j-.01),.01); smooth(b.mesh(ly,'layer',LY),2)
""")
    if CUTE:                                                       # her sleeves and leggings grow with her chubbier arms and legs
        for a_,b_ in (('SH[s],.265)','SH[s],.325)'),('EL[s],.232,.195)','EL[s],.300,.270)'),('d1,.190,.205)','d1,.270,.270)'),('w1,.205,.160)','w1,.270,.215)'),('KN[s],.385,.262)','KN[s],.405,.335)'),('d2,.252,.262)','d2,.335,.320)'),('a1,.262,.180)','a1,.320,.255)'),('V3(0,-.05,.02),.226)','V3(0,0,.02),.15)')): body=sub(body,a_,b_)
# her pose
pj,(hy,hx,hz),lean=POSE[h['pose']]
if CUTE: hx=max(hx,-7); hy+=cute.TILT.get(h['pose'],0); pj=cute.arms(pj,h['pose'])                                             # her eyes stay on us, not on the sky
body=sub(body,"b=G((-3.1,-1.95,-5.95),(3.1,2.1,1.6),.019) if MODE=='title'",pj+"\nb=G((-3.1,-1.95,-6.1),(3.1,2.1,%s),.019)"%('3.2' if CUTE and AIR else '1.9')+" if MODE=='title'")
if not AIR:                                              # feet flat on the floor, turned out a little
    body=sub(body,"if MODE=='title': place","if False: place"); body=sub(body,"(1,V3(.14,.75,-.6))) if MODE=='title'","(1,V3(.14,.75,-.6))) if False")
if OPEN:                                              # no ball: two open hands at her cheeks
    i=body.index('# hand that grips the ball'); j=body.index('# open, happy hand'); k=body.index("SK=skin.copy()"); hand=body[j:k]
    both='\n'.join(['for s_ in (-1,1):']+['    '+l for l in hand.replace('WR[1]','WR[s_]').replace('EL[1]','EL[s_]').splitlines()])+'\n'
    both=both.replace("add(b.cap(pc+up*.07","pn=pn*s_\n    add(b.cap(pc+up*.07"); body=body[:i]+both+body[k:]
CAP='''CAPM=M('cap','#120b09',.5,0,spec=.3); bx_=np.arcsin(np.clip((np.abs(X)-.03)/.80,0,1))/1.45; YY_=np.broadcast_to(g.y,g.n); tt_=np.clip((YY_+.30)/.75,0,1); thr=(.88-.70*bx_**1.7)*(1-tt_)-.42*tt_
cap=smax(D-.030,(thr-Z)*.8,.03); cap=smax(cap,np.abs(X)-.955,.03); HC=g.mesh(cap,'cap',CAPM); HC.modifiers.new('s','SMOOTH').iterations=3
'''
HAIR=dict(braids='',
hijab='''
def smooth(o,n): o.modifiers.new('s','SMOOTH').iterations=n
CL=M('cloth','#5a1fc4',.82,.05,(.5,.3,1),.04,sheen=.7,bump=.5,bs=150,spec=.25)
kh=G((-1.45,-1.25,-2.15),(1.45,1.5,1.55),.0125); hx_,hy_,hz_=kh.x,kh.y,kh.z
c_=smin(kh.ell((0,.13,.28),(1.05,1.10,1.06)),kh.ell((0,.10,-.62),(.80,.80,.62)),.35); c_=smin(c_,kh.cap((0,.16,-1.0),(0,.20,-1.62),.50,.60),.25)
ang=np.arctan2(hx_,-(hy_-.15)); c_=c_+.016*np.sin(ang*9+hz_*6+1.2*np.sin(hz_*4))*np.clip((-hz_-.35)*2,0,1)+.010*np.sin(hz_*15+np.abs(hx_)*9)*np.exp(-((hz_+.95)/.35)**2)
op=np.sqrt((hx_/.735)**2+((hz_+.05)/np.where(hz_>-.05,.78,.80))**2)-1; c_=smax(c_,-np.maximum(op*.7,hy_-.05),.06)
c_=smax(c_,-(hz_+1.72+.10*hy_),.05); c_=smax(c_,-(kh.ell((0,.13,.28),(.96,1.0,.96))),.02) if False else c_
smooth(kh.mesh(c_,'hijab',CL),3)
TR=M('hem','#ffffff',.7,0,sheen=.5,bump=.3,bs=150); pts=[]; cc=np.broadcast_to(c_,kh.n)
''',
puffs='''
AN=[np.array([s*.62,.42,.98]) for s in (-1,1)]
for s in (-1,1): strands('scalp',scalp(s,26000,.10),.0030,HM,.8)
wisps(260)
def puff(c,R,n):
    u=rng.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1,keepdims=True); k=np.linspace(0,1,44)[None,:,None]; l=R*(.80+.22*rng.random(n))[:,None,None]
    a=np.cross(u,[.3,.5,.8]); a/=np.linalg.norm(a,axis=1,keepdims=True); b_=np.cross(u,a); ph=rng.random(n)[:,None]*6.28; w=np.linspace(0,1,44)[None]*(26+8*rng.random(n))[:,None]+ph; r=(.045*(1+.4*rng.random(n)))[:,None]*np.clip(np.linspace(0,3,44),0,1)[None]
    P=np.array(c)+u[:,None]*k*l*np.array([1,1,.94])+(np.cos(w)*r)[...,None]*a[:,None]+(np.sin(w)*r)[...,None]*b_[:,None]; strands('puff',P,.0052,HM,.7)
for s in (-1,1): puff((s*.84,.46,1.26),.66,15000)
''',
pony='''
AN=[np.array([0,.86,.92]) for s in (-1,1)]
for s in (-1,1): strands('scalp',scalp(s,26000,.075),.0030,HM,.8)
wisps(150)
def tail(n=15000):
    C=np.array([(0,.86,.98),(.16,1.02,1.34),(.58,1.06,1.42),(1.02,1.0,1.02),(1.24,.92,.34),(1.22,.84,-.36),(1.44,.74,-1.02)]) if R2 else np.array([(0,.80,1.02),(.10,.98,1.42),(.55,1.05,1.66),(1.12,1.0,1.42),(1.50,.92,.80),(1.62,.86,.10),(1.95,.84,-.45)]); m=40; t=np.linspace(0,1,m); T=t*(len(C)-1); i=np.clip(T.astype(int),0,len(C)-2); f=(T-i)[:,None]; p=lambda j:C[np.clip(j,0,len(C)-1)]
    B=.5*((2*p(i))+(-p(i-1)+p(i+1))*f+(2*p(i-1)-5*p(i)+4*p(i+1)-p(i+2))*f**2+(-p(i-1)+3*p(i)-3*p(i+1)+p(i+2))*f**3); tg=np.gradient(B,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); u=np.cross(tg,[.1,1,.2]); u/=np.linalg.norm(u,axis=1,keepdims=True); w=np.cross(tg,u)
    R=(.30 if R2 else .40)*np.clip(np.sin(np.pi*(t*.90+.08)),0,1)**.55*(1-.35*t); r=np.sqrt(rng.random(n))[:,None]; th=(rng.random(n)*6.283)[:,None]+t[None]*.8+.10*np.sin(t[None]*9+rng.random(n)[:,None]*2); R=np.maximum(R,.07)
    S=B[None]+(r*np.cos(th)*R)[...,None]*u[None]+(r*np.sin(th)*R*.8)[...,None]*w[None]; strands('tail',S,.0042,HM,.5)
tail()
''')
i=src.index('wisps(260)\n'); j=src.index("for s in (-1,1): strands('scalp'")
if h['hair']!='braids':
    a=src.index("PUR=M('bead'"); z=src.index('for s in (-1,1):\n    c=[(s*.90,.30,.02)'); e=src.index('HEADOBJ=list(')
    extra=(CAP if h['hair'] in ('pony','puffs') else '')+HAIR[h['hair']]
    if h['hair']=='puffs': extra+="for s in (-1,1): torus(Vector((s*.68,.43,1.02)),(s*.25,.05,.35),.27,.075,M('tie','#b3122b',.6,0,sheen=.5))\n"
    if h['hair']=='pony': extra+="torus(Vector((.02,.90,.96)),(.15,.45,.5),.17,.07,M('tie','#6a1fd0',.6,0,sheen=.5))\n"
    src=src[:z]+extra+src[e:]
    src=src.replace("for s in (-1,1): strands('scalp',scalp(s,26000,.105),.0030,HM,.8)\n",'',1).replace('\nwisps(260)\ndef under','\ndef under',1)
if WHO=='mei': src=sub(src,"HM=hairmat('hair')","HM=hairmat('hair',1.,.05,.42)" if R2 else "HM=M('hair','#0b0605',.5,0,spec=.06)")
if CUTE: src=cute.hair(src,WHO)
if CUTE and Q>=.6: src=src.replace('26000','13000').replace('.105),.0030','.105),.0043').replace('.10),.0030','.10),.0043').replace('.075),.0030','.075),.0043')   # fewer, thicker hairs look the same at this size
if Q<.6: src=src.replace('26000','7000').replace('15000','4000').replace('n=2600','n=900')
src=src.replace("open('body.py').read()","BODYSRC"); BODYSRC=body
pose=open('pose.py').read().replace("(9,17,-6) if MODE=='title' else (-5,9,-34)",repr((hy,hx,hz))); pose=re.sub(r"LEAN=.*","LEAN=T((0,0,0))",pose) if not AIR else re.sub(r"LEAN=.*","LEAN=T((0,0,0))@Ro(math.radians(5),4,'Y')",pose)
src=src.replace("open('pose.py').read()","POSESRC"); POSESRC=pose
LT=('#ffd8c4','#cfc0ff',1000) if R2 else ('#ff4a64','#9a5cff',2400)
BUILD={'juno':(1,1,1),'ruby':(.92,.95,1.10),'amina':(.97,1,.95),'mei':(1.0,1,.86)}[WHO] if R2 else (1,1,1)
HEAD=1.
if CUTE: HEAD,BUILD=cute.SIZE[WHO]
SHOT='''
if %s: ball.hide_render=True
sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; sc.render.resolution_y=int(RES*1.6)
W0=sc.world.node_tree.nodes['Background'].inputs; W0[0].default_value=lin('#1a0c2a'); W0[1].default_value=.45
sc.view_settings.exposure=%s; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6%s
area((-5,-11,3.5),(.5,0,-1.2),%s,%d,'#fff0e0'); area((8,7,4),(1.5,0,-1.5),2.6,%d,'%s'); area((-7,7,3),(0,0,-1.5),2.6,%d,'%s')
P_=T((0,.2,-.25))@mathutils.Matrix.Diagonal((%f,%f,%f,1))@T((0,-.2,.25))
BS=ball.matrix_world.to_3x3().copy()
for o in BODY: o.matrix_world=P_@o.matrix_world; area((1,5,9),(1,0,-1),2.5,300 if HEAD>1 else 900,'#ffe0b0'); area((6,-9,-6),(1.5,0,-2),5,400 if HEAD>1 else 420,'#f6e6e0' if HEAD>1 else '#e6d8ff'); HEAD>1 and area((0,-8,-7),(0,0,-1.9),4,130,'#ffe6d6')
if HEAD>1: ball.matrix_world=T(ball.matrix_world.translation)@BS.to_4x4()          # the ball stays round
for o in HEADOBJ: o.matrix_world=T(piv)@mathutils.Matrix.Scale(%f,4)@T(-piv)@o.matrix_world
tz=-1.55 if '%s' in ('spin','leap') or '-' in '%s' else -2.05
cam.lens=58; co.location=(.8,-16.4,-3.0); co.rotation_euler=(Vector((0,0,tz))-co.location).to_track_quat('-Z','Y').to_euler()
'''%(OPEN,os.environ.get('EXP',str(cute.EXPOSURE[WHO]) if CUTE else '-.58') if R2 else '.1',"; sc.view_settings.look='AgX - High Contrast'; bpy.data.materials['skin'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.62; [setattr(q_.node_tree.nodes['Principled BSDF'].inputs['Roughness'],'default_value',.80) for q_ in bpy.data.materials if CUTE and q_.name.startswith('skin')]" if R2 else '','8.0' if R2 else '3.0',2450 if R2 else 2700,LT[2],LT[0],LT[2],LT[1],*BUILD,HEAD,h['pose'],h['pose'])
src=src.replace("exec(open('shot_cut.py' if os.environ.get('WHAT') else 'shot_'+MODE+'.py').read())","exec(SHOT)")
import time; T0=time.time()
exec(compile(src,'head.py','exec'),globals()); print('SECONDS',time.time()-T0)
